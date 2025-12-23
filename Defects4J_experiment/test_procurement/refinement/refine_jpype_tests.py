# refine_jpype_tests.py
from pathlib import Path
import json
import re
from typing import Dict, Tuple, List, Optional

# ------------------------ CONFIG ------------------------
CONFIG = {
    # Input: per-bug translated JPype files produced by your translator
    "in_root": r"Defects4J_experiment/test_procurement/translation/evorepair_translated_tests",
    # Output: refined files with oracle calls + per-file Excel writing
    "out_root": r"refined",
    # Mapping to find class + method-under-test per bug (Defects4J)
    "mapping_json": r"Defects4J_experiment/artefacts/defects4j_artefacts.json",

    # How to detect snippet headers (test number comment)
    "snippet_header_regex": r"^\s*#\s*test\s*(?P<id>\d+)\b",

    # Filenames to process inside each bug folder
    "passing_name": "PassingTests_jpype.py",
    "failing_name": "FailingTests_jpype.py",
}

HEADER_INJECT = """\
# === injected: results collector (lightweight) ======================
# This header is safe to duplicate; guards avoid redefinition.
if "__JPYPE_REFINED_COLLECTOR__" not in globals():
    __JPYPE_REFINED_COLLECTOR__ = True
    try:
        import os
        import pandas as _pd  # pandas is used if available
    except Exception:
        _pd = None

    if "RESULT_ROWS" not in globals():
        RESULT_ROWS = []  # list of dicts: {"test": ..., "expected": ..., "actual": ...}

    def __record_result__(test_id: str, expected: str, actual):
        # Keep string form of actual so Java objects won't break Excel serialization
        try:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": str(actual)})
        except Exception as _e:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": f"__record_error__: {_e}"})
        # Refresh Excel on every record; safe if file is run block-by-block
        try:
            if _pd is not None:
                _xlsx = os.path.splitext(__file__)[0] + "_results.xlsx"
                _pd.DataFrame(RESULT_ROWS).to_excel(_xlsx, index=False)
        except Exception:
            # Silently ignore if writing fails mid-run; later records will retry.
            pass
# ===================================================================
"""

# -------------------- Mapping loader --------------------
def load_mut_mapping(json_path: Path) -> Dict[str, Tuple[str, str]]:
    """
    Returns: key "project_bugId" (e.g., 'chart_5', 'lang_35a') -> (class_under_test, method_under_test)
    """
    with json_path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    out: Dict[str, Tuple[str, str]] = {}
    for row in data:
        proj = str(row.get("project_name", "")).strip()
        bug = str(row.get("bug_id", "")).strip()
        cls = str(row.get("class_under_test", "")).strip()
        mut = str(row.get("method_under_test", "")).strip()
        if proj and bug and mut:
            out[f"{proj}_{bug}".lower()] = (cls, mut)
    return out

# -------------------- Snippet parsing --------------------
SNIPPET_HEADER_RX = re.compile(CONFIG["snippet_header_regex"], re.IGNORECASE)

def split_into_snippets(lines: List[str]) -> List[Tuple[str, List[str]]]:
    """
    Splits a file into [(test_id, snippet_lines)]
    A snippet begins with a header comment like '# test1234'.
    If no header is found, returns a single "(unknown, whole file)" snippet.
    """
    snippets: List[Tuple[str, List[str]]] = []
    cur_id: Optional[str] = None
    cur: List[str] = []

    def flush():
        nonlocal cur_id, cur
        if cur:
            snippets.append((cur_id or "unknown", cur))
            cur = []
            cur_id = None

    for ln in lines:
        m = SNIPPET_HEADER_RX.match(ln)
        if m:
            # start of a new snippet
            flush()
            cur_id = m.group("id")
            cur.append(ln)
        else:
            cur.append(ln)

    flush()
    return snippets

# -------------------- MuT-call rewriting --------------------
def rewrite_last_mut_call(snippet: List[str], mut: str, expected_label: str, test_id: str) -> List[str]:
    """
    Finds the LAST occurrence of a call to the MuT (instance or bare/static),
    ignoring any existing '*_original' or 'oracle_*' variants,
    and replaces that whole line with:
       result = oracle_<mut>(receiver, <args>)  # instance
       result = oracle_<mut>(<args>)            # static/bare
    Then appends a one-liner to record the result into the Excel buffer.
    """
    # Patterns:
    #   [lhs = ] receiver . mut ( args )
    recv_pat = re.compile(
        rf"""^\s*
             (?:[\w\.\[\]]+\s*=\s*)?       # optional LHS
             (?P<recv>[\w\.\[\]]+)         # receiver
             \s*\.\s*
             (?P<meth>{re.escape(mut)})    # method name
             (?!_original|_oracle)         # not suffixed
             \s*\(
             (?P<args>.*)
             \)\s*$
        """, re.VERBOSE)

    #   [lhs = ] mut ( args )   -- bare/static call
    bare_pat = re.compile(
        rf"""^\s*
             (?:[\w\.\[\]]+\s*=\s*)?       # optional LHS
             (?P<meth>{re.escape(mut)})    # method name
             (?!_original|_oracle)         # not suffixed
             \s*\(
             (?P<args>.*)
             \)\s*$
        """, re.VERBOSE)

    # Scan from bottom to top to find the LAST occurrence
    for idx in range(len(snippet) - 1, -1, -1):
        line = snippet[idx].rstrip("\n")
        m = recv_pat.match(line)
        if m:
            recv = m.group("recv")
            args = m.group("args")
            new_line = f"result = oracle_{mut}({recv}, {args})"
            record = f"__record_result__('test{test_id}', '{expected_label}', result)"
            snippet[idx] = new_line + "\n"
            snippet.insert(idx + 1, record + "\n")
            return snippet

        m = bare_pat.match(line)
        if m:
            args = m.group("args")
            new_line = f"result = oracle_{mut}({args})"
            record = f"__record_result__('test{test_id}', '{expected_label}', result)"
            snippet[idx] = new_line + "\n"
            snippet.insert(idx + 1, record + "\n")
            return snippet

    # If we get here, we didn't find a MuT call; leave snippet as-is.
    # Still try to record something so you can see the miss.
    snippet.append(f"__record_result__('test{test_id}', '{expected_label}', '__no_mut_call_found__')\n")
    return snippet

# -------------------- File processor --------------------
def process_file(src: Path, dst: Path, mut: str, expected_label: str) -> None:
    txt = src.read_text(encoding="utf-8", errors="ignore")
    lines = txt.splitlines(keepends=True)

    # Split into snippets by '# test<id>' headers
    snippets = split_into_snippets(lines)

    # Rebuild file with injected collector header at top (once)
    out_lines: List[str] = []
    out_lines.append(HEADER_INJECT)

    for test_id, snippet in snippets:
        # Always keep the original snippet header/comment lines intact
        # Then rewrite the LAST MuT call in this snippet
        rewritten = rewrite_last_mut_call(snippet[:], mut, expected_label, test_id)
        out_lines.extend(rewritten)

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("".join(out_lines), encoding="utf-8")
    print(f"   [ok] wrote {dst}")

# ------------------------------ Main ------------------------------
def run() -> None:
    in_root = Path(CONFIG["in_root"])
    out_root = Path(CONFIG["out_root"])
    mapping = load_mut_mapping(Path(CONFIG["mapping_json"]))

    if not in_root.exists():
        print(f"[error] Input root does not exist: {in_root}")
        return

    bug_dirs = [p for p in in_root.glob("*_*") if p.is_dir()]
    if not bug_dirs:
        print(f"[warn] No per-bug folders under: {in_root}")
        return

    print(f"[info] Loaded {len(mapping)} bug mappings.")
    for bug_dir in sorted(bug_dirs):
        bug_key = bug_dir.name.lower()  # e.g., 'chart_1'
        if bug_key not in mapping:
            print(f"[skip] No MuT mapping for '{bug_dir.name}'")
            continue

        cls, mut = mapping[bug_key]
        print(f"[bug] {bug_dir.name}: MuT = {cls}.{mut}")

        passing_src = bug_dir / CONFIG["passing_name"]
        failing_src = bug_dir / CONFIG["failing_name"]

        out_bug = out_root / bug_dir.name

        if passing_src.exists():
            process_file(
                passing_src,
                out_bug / CONFIG["passing_name"].replace("_jpype.py", "_refined.py"),
                mut,
                expected_label="PASSING",
            )
        else:
            print("   [info] no PassingTests_jpype.py")

        if failing_src.exists():
            process_file(
                failing_src,
                out_bug / CONFIG["failing_name"].replace("_jpype.py", "_refined.py"),
                mut,
                expected_label="FAILING",
            )
        else:
            print("   [info] no FailingTests_jpype.py")

if __name__ == "__main__":
    run()
