# -*- coding: utf-8 -*-
import os
import re
import json
from pathlib import Path
from dataclasses import dataclass, field


# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

DEFAULT_ITERATION_ROOT_TEMPLATE = (
    r"EvoRepair\experimental-results\evorepair\iteration-{i}.tar\iteration-{i}"
)
DEFAULT_JSON = r"Defects4J_experiment/artefacts/defects4j_artefacts.json"
DEFAULT_OUT_DIR = r"evorepair_extracted_tests"
DEFAULT_ITERATIONS = list(range(1, 11))


@dataclass
class ExtractionConfig:
    iteration_root_template: str = DEFAULT_ITERATION_ROOT_TEMPLATE
    iterations: list = field(default_factory=lambda: DEFAULT_ITERATIONS)
    json_path: str = DEFAULT_JSON
    out_dir: str = DEFAULT_OUT_DIR
    debug: bool = True


# =====================================================================
# Utility functions
# =====================================================================

def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def write_text(path: str, text: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def debug_print(cfg, *msg):
    if cfg.debug:
        print("[DEBUG]", *msg)


# =====================================================================
# Extract MuT name + argument count from method_snippet in JSON
# =====================================================================

METHOD_SIG_RE = re.compile(r'\b([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)')


def extract_mut_info(item):
    """
    From the json item:
    - parse method_snippet signature
    - extract mut_name
    - count args
    """
    snippet = item.get("method_snippet", "")
    lines = [l.strip() for l in snippet.splitlines() if "(" in l and ")" in l]
    if not lines:
        return None, None

    sig_line = lines[0]
    m = METHOD_SIG_RE.search(sig_line)
    if not m:
        return None, None

    mut_name = m.group(1)
    params = m.group(2).strip()
    if params == "":
        arg_count = 0
    else:
        arg_count = len([p for p in params.split(",") if p.strip()])

    return mut_name, arg_count


# =====================================================================
# Test method extraction logic
# =====================================================================

TEST_METHOD_RE = re.compile(r'public\s+void\s+([A-Za-z_]\w*)\s*\([^)]*\)\s*\{')


def find_test_methods(java_src):
    """
    Return a list of (method_name, full_text_of_method)
    """
    methods = []
    for match in TEST_METHOD_RE.finditer(java_src):
        name = match.group(1)
        start = match.start()
        brace_start = java_src.find("{", start)
        if brace_start == -1:
            continue

        # Locate matching brace
        depth = 0
        for i in range(brace_start, len(java_src)):
            if java_src[i] == "{":
                depth += 1
            elif java_src[i] == "}":
                depth -= 1
                if depth == 0:
                    methods.append((name, java_src[start:i+1]))
                    break

    return methods


# =====================================================================
# MuT call + violation detection
# =====================================================================

def extract_calls(method_text, mut_name):
    """
    Return a list of tuples:
        (line_number, line_text)
    where the line calls mut_name(
    """
    calls = []
    lines = method_text.splitlines()
    for i, ln in enumerate(lines):
        if mut_name + "(" in ln:
            calls.append((i, ln.strip()))
    return calls


def count_call_args(call_line):
    """
    Extract arguments inside mutName(...)
    Return number of arguments.
    """
    m = re.search(r'\((.*)\)', call_line)
    if not m:
        return None
    inside = m.group(1).strip()
    if inside == "":
        return 0
    # naive split by commas is fine because EvoSuite lines are simple
    return len([p for p in inside.split(",") if p.strip()])


def has_defects4j_violation_marker(lines, call_line_index):
    """
    Check preceding non-empty lines until we reach 2 lines or start:
    Return True if one contains:
        // [Defects4J_BugReport_Violation]
    """
    k = 1
    non_empty_seen = 0
    while k <= 6 and non_empty_seen < 2:
        idx = call_line_index - k
        if idx < 0:
            break
        txt = lines[idx].strip()
        if txt == "":
            k += 1
            continue
        non_empty_seen += 1
        if "[Defects4J_BugReport_Violation]" in txt:
            return True
        k += 1
    return False


# =====================================================================
# Iteration and file traversal
# =====================================================================

def find_iteration_root(cfg, project, bug_id_numeric):
    prefix = f"{project.lower()}_{bug_id_numeric}_"
    for i in cfg.iterations:
        root = cfg.iteration_root_template.format(i=i)
        if not os.path.isdir(root):
            continue
        for folder in os.listdir(root):
            if folder.startswith(prefix):
                return os.path.join(root, folder)
    return None


def collect_test_files(iter_root, class_name):
    """
    return list of full paths to *ESTest.java for the correct class
    under test-gen/gen*/evosuite-tests
    """
    out = []
    testgen = os.path.join(iter_root, "test-gen")
    if not os.path.isdir(testgen):
        return out

    for gen in os.listdir(testgen):
        if not gen.startswith("gen"):
            continue
        gen_dir = os.path.join(testgen, gen)
        for root, _, files in os.walk(gen_dir):
            for fn in files:
                if fn.startswith(class_name) and fn.endswith("_ESTest.java") and "scaffolding" not in fn:
                    out.append(os.path.join(root, fn))
    return out


# =====================================================================
# Main extraction per bug
# =====================================================================

def extract_bug(cfg, item, bug_label):
    project = item["project_name"]
    bug_id = item["bug_id"]
    class_name = Path(item["java_path"]).stem

    mut_name, expected_args = extract_mut_info(item)
    if not mut_name:
        print(f"[WARN] Could not parse MuT for {project}-{bug_id}")
        return

    print(f"\n=== {project}-{bug_label}: class={class_name}, MuT={mut_name}, args={expected_args}")

    iter_root = find_iteration_root(cfg, project, str(int(bug_id)))
    if not iter_root:
        print("  No iteration root found")
        return

    test_files = collect_test_files(iter_root, class_name)
    if not test_files:
        print("  No matching ESTest files found")
        return

    violation_methods = []
    imports = set()

    for tf in test_files:
        try:
            src = read_text(tf)
        except:
            continue

        # collect imports for merged output
        for line in src.splitlines():
            if line.strip().startswith("import "):
                imports.add(line.strip())

        methods = find_test_methods(src)
        for name, text in methods:
            lines = text.splitlines()
            calls = extract_calls(text, mut_name)
            if not calls:
                continue

            for call_index, call_line in calls:
                # Must have Defects4J violation marker above call
                if not has_defects4j_violation_marker(lines, call_index):
                    continue

                # Check argument count matches MuT signature
                arg_count = count_call_args(call_line)
                if arg_count != expected_args:
                    continue

                # If we reach here: test is VALID bug-triggering test
                violation_methods.append(text)
                break  # don't duplicate method if multiple calls

    # -----------------------------------------------------------------
    # Write output
    # -----------------------------------------------------------------
    if violation_methods:
        out_folder = os.path.join(cfg.out_dir, f"{project}_{bug_label}")
        Path(out_folder).mkdir(parents=True, exist_ok=True)

        merged = (
            "// Extracted violation tests\n\n"
            + "\n".join(sorted(imports))
            + "\n\npublic class ViolationTests {\n\n"
            + "\n\n".join(violation_methods)
            + "\n\n}\n"
        )

        outfile = os.path.join(out_folder, "ViolationTests.java")
        write_text(outfile, merged)
        print(f"  Wrote: {outfile}, count={len(violation_methods)}")
    else:
        print("  No violation tests extracted.")


# =====================================================================
# Main driver
# =====================================================================

def run(cfg: ExtractionConfig):
    with open(cfg.json_path, "r", encoding="utf-8") as f:
        items = json.load(f)

    for item in items:
        bug_label = str(item["bug_id"])
        extract_bug(cfg, item, bug_label)


if __name__ == "__main__":
    cfg = ExtractionConfig()
    run(cfg)
