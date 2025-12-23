from __future__ import annotations
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import json, re

# ---------------------- USER CONFIG ----------------------
CONFIG = {
    "inputs_root": r"Defects4J_experiment/test_procurement/extraction/evorepair_extracted_tests",
    "out_root": r"evorepair_translated_tests_out",
    "mapping_json": r"Defects4J_experiment/artefacts/defect4j_artefacts.json",
    "method_under_test_overrides": {},

    "drop_evosuite_imports": True,
    "drop_evosuite_helper_calls": True,  # FileSystemHandling./NetworkHandling. lines

    "apply_mut_trimming": True,          # uses mapping/overrides if available
}

# EvoSuite → JDK renames (in code text)
EVOSUITE_CLASS_REWRITE = {
    "MockGregorianCalendar": "GregorianCalendar",
    "MockCalendar": "GregorianCalendar",
    "MockDate": "Date",
    "MockRandom": "Random",
    "MockSimpleDateFormat": "SimpleDateFormat",
    "MockDateFormat": "DateFormat",
    "MockInstant": "Instant",
    "MockLocalDate": "LocalDate",
    "MockMinguoDate": "MinguoDate",
    "MockClock": "Clock",
    "MockFile": "File",
    "EvoSuiteFile": "File",
    "EvoSuiteURL": "URL",
}
EVOSUITE_HELPER_PREFIXES = ("FileSystemHandling.", "NetworkHandling.")

DEFAULT_FQN: Dict[str, str] = {
    # java.lang
    "Object":"java.lang.Object","String":"java.lang.String","Number":"java.lang.Number",
    "Double":"java.lang.Double","Float":"java.lang.Float","Integer":"java.lang.Integer",
    "Long":"java.lang.Long","Short":"java.lang.Short","Byte":"java.lang.Byte",
    "Boolean":"java.lang.Boolean","Character":"java.lang.Character","System":"java.lang.System",
    "Comparable":"java.lang.Comparable","Math":"java.lang.Math",

    # collections / util
    "ArrayList":"java.util.ArrayList","LinkedList":"java.util.LinkedList","List":"java.util.List",
    "Map":"java.util.Map","HashMap":"java.util.HashMap","Set":"java.util.Set","HashSet":"java.util.HashSet",
    "Collection":"java.util.Collection","Collections":"java.util.Collections","Date":"java.util.Date",
    "Random":"java.util.Random","Calendar":"java.util.Calendar","GregorianCalendar":"java.util.GregorianCalendar",
    "Stack":"java.util.Stack","TimeZone":"java.util.TimeZone","SimpleTimeZone":"java.util.SimpleTimeZone",

    # io / net
    "File":"java.io.File","URL":"java.net.URL",

    # time
    "Instant":"java.time.Instant","Clock":"java.time.Clock","LocalDate":"java.time.LocalDate",
    "ZonedDateTime":"java.time.ZonedDateTime","ZoneId":"java.time.ZoneId",
    "MinguoDate":"java.time.chrono.MinguoDate","HijrahDate":"java.time.chrono.HijrahDate",

    # text
    "DateFormat":"java.text.DateFormat","SimpleDateFormat":"java.text.SimpleDateFormat",

    # common JFreeChart (kept as simple names; we’ll import their packages as seen in files)
    "XYSeries":"org.jfree.data.xy.XYSeries","XYDataItem":"org.jfree.data.xy.XYDataItem",
    "CategoryTableXYDataset":"org.jfree.data.xy.CategoryTableXYDataset","DefaultTableXYDataset":"org.jfree.data.xy.DefaultTableXYDataset",
    "DefaultXYDataset":"org.jfree.data.xy.DefaultXYDataset","OHLCDataItem":"org.jfree.data.xy.OHLCDataItem",
    "XYDatasetTableModel":"org.jfree.data.xy.XYDatasetTableModel",
    "TimeSeries":"org.jfree.data.time.TimeSeries","TimeSeriesDataItem":"org.jfree.data.time.TimeSeriesDataItem",
    "Year":"org.jfree.data.time.Year","Month":"org.jfree.data.time.Month","Week":"org.jfree.data.time.Week",
    "Day":"org.jfree.data.time.Day","Hour":"org.jfree.data.time.Hour","Minute":"org.jfree.data.time.Minute",
    "Second":"org.jfree.data.time.Second","Millisecond":"org.jfree.data.time.Millisecond",
    "FixedMillisecond":"org.jfree.data.time.FixedMillisecond","SimpleTimePeriod":"org.jfree.data.time.SimpleTimePeriod",
    "SerialDate":"org.jfree.data.time.SerialDate","SpreadsheetDate":"org.jfree.data.time.SpreadsheetDate",
}

PRIM_TO_JTYPE = {"int":"JInt","long":"JLong","double":"JDouble","float":"JFloat","short":"JShort","byte":"JByte","boolean":"JBoolean"}
FAIL_MARKER = re.compile(r"(Defects4J_BugReport_Violation|Undeclared exception)", re.I)

# ---------------------- small helpers ----------------------
def load_json(path: Path) -> Optional[List[dict]]:
    try:
        with path.open(encoding="utf-8") as fh: return json.load(fh)
    except Exception: return None

def infer_bug_key(java_file: Path) -> str:
    try: return java_file.parent.name  # e.g., Chart_5
    except Exception: return ""

def build_bug_to_mut(rows: Optional[List[dict]]) -> Dict[str, Tuple[str,str]]:
    out: Dict[str,Tuple[str,str]] = {}
    if not rows: return out
    for r in rows:
        proj=str(r.get("project_name","")).strip()
        bug=str(r.get("bug_id","")).strip()
        cls=str(r.get("class_under_test","")).strip()
        mut=str(r.get("method_under_test","")).strip()
        if proj and bug and mut: out[f"{proj}_{bug}"]=(cls,mut)
    return out

def discover_java_files(root: Path) -> List[Path]:
    files=[p for p in root.rglob("*.java") if p.name in ("PassingTests.java","FailingTests.java")]
    files.sort(); return files

# ---------------------- converters (balanced / robust) ----------------------
def balanced_span(s: str, start_idx: int) -> int:
    """Given s[start_idx] == '(', return index of matching ')' or -1."""
    depth=0
    for i in range(start_idx, len(s)):
        c=s[i]
        if c=='(': depth+=1
        elif c==')':
            depth-=1
            if depth==0: return i
    return -1

def convert_numeric_suffixes(expr: str) -> str:
    expr = re.sub(r"(?<![\w$])(-?\d+)L(?![\w$])", r"JLong(\1)", expr)
    expr = re.sub(r"(?<![\w$])(-?\d+(?:\.\d+)?)f(?![\w$])", r"JFloat(\1)", expr, flags=re.I)
    return expr

def convert_literals(expr: str) -> str:
    expr = convert_numeric_suffixes(expr)
    expr = re.sub(r"\btrue\b", "True", expr)
    expr = re.sub(r"\bfalse\b", "False", expr)
    expr = re.sub(r"\bnull\b", "None", expr)
    return expr

def convert_class_literals(expr: str, import_map: Dict[str,str]) -> str:
    def repl(m):
        name=m.group(1)
        fq = import_map.get(name, DEFAULT_FQN.get(name, name))
        return f'JClass("{fq}")'
    return re.sub(r"\b([A-Z][\w$]*)\.class\b", repl, expr)

# --- replace your convert_new_balanced with this version ---

def convert_new_balanced(expr: str, ensure_import) -> str:
    """new Type<A,B>(args) → Type(args); strips generics, keeps args balanced."""
    i = 0
    n = len(expr)
    out = []
    while i < n:
        m = re.search(r"\bnew\s+([A-Z][\w$.]*)(?:\s*<[^>]*>)?\s*\(", expr[i:])
        if not m:
            out.append(expr[i:])
            break
        type_with_pkg = m.group(1)
        base = type_with_pkg.split(".")[-1]
        open_idx = i + m.end() - 1  # points to '('
        # find matching ')' for the arg list
        depth = 0
        j = open_idx
        while j < n:
            c = expr[j]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j >= n:
            out.append(expr[i:])  # give up gracefully
            break
        args = expr[open_idx+1:j]
        ensure_import(base)
        out.append(expr[i:i+m.start()])      # text before 'new ... ('
        out.append(f"{base}({args})")        # converted constructor
        i = j + 1
    return "".join(out)

# --- NEW: chained primitive cast converter ---

_PRIM_TO_CTOR = {
    "double": "JDouble",
    "float":  "JFloat",
    "int":    "JInt",
    "long":   "JLong",
    "short":  "JShort",
    "byte":   "JByte",
    "boolean":"JBoolean",
}

def _read_balanced_paren(s: str, start: int) -> int:
    depth = 0
    i = start
    n = len(s)
    while i < n:
        c = s[i]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1

def convert_primitive_casts(expr: str) -> str:
    """
    Convert one-or-more consecutive Java primitive casts as a unit:
      (double)(short)10  -> JDouble(JShort(10))
      (short)10          -> JShort(10)

    Always advances at least one character when no cast is present,
    preventing infinite loops on '(' that are not casts.
    """
    i, n = 0, len(expr)
    out = []

    while i < n:
        j = i
        casts = []
        # Try to read a chain of primitive casts at position j
        while True:
            m = re.match(r"\(\s*(int|long|double|float|short|byte|boolean)\s*\)\s*", expr[j:])
            if not m:
                break
            casts.append(m.group(1).lower())
            j += m.end()

        if not casts:
            # Not a primitive cast here → emit one char and move on (crucial!)
            out.append(expr[i])
            i += 1
            continue

        # We have a cast chain; capture the target to wrap
        if j >= n:
            out.append(expr[i:])
            break

        # If target starts with '(', read it balanced; else read until ',', ';', or an unmatched ')'
        if expr[j] == '(':
            end = _read_balanced_paren(expr, j)
            if end == -1:
                out.append(expr[i:])
                break
            target = expr[j:end+1]   # include parentheses
            rest = end + 1
        else:
            depth = 0
            k = j
            while k < n:
                c = expr[k]
                if c == '(':
                    depth += 1
                elif c == ')':
                    if depth == 0:
                        break
                    depth -= 1
                elif depth == 0 and c in ',;':
                    break
                k += 1
            target = expr[j:k].strip()
            rest = k

        if not target:
            # Defensive fallback: don’t stall
            out.append(expr[i])
            i += 1
            continue

        # Apply casts right-to-left (last cast is innermost)
        wrapped = target
        for ctype in reversed(casts):
            wrapped = f"{_PRIM_TO_CTOR[ctype]}({wrapped})"

        out.append(wrapped)
        i = rest

    return "".join(out)





def convert_arrays(expr: str, fqn_of) -> str:
    # primitive arrays
    def prim_init(m):
        prim, elems=m.group(1), m.group(2).strip()
        jt=PRIM_TO_JTYPE.get(prim);
        return f"JArray({jt})([{elems}])" if jt else m.group(0)
    expr=re.sub(r"new\s+(int|long|double|float|short|byte|boolean)\s*\[\s*\]\s*\{\s*([^}]*)\s*\}", prim_init, expr)
    def prim_size(m):
        prim,size=m.group(1),m.group(2).strip()
        jt=PRIM_TO_JTYPE.get(prim)
        return f"JArray({jt})({size})" if jt else m.group(0)
    expr=re.sub(r"new\s+(int|long|double|float|short|byte|boolean)\s*\[\s*([^\]]+)\s*\]", prim_size, expr)

    # object arrays
    def obj_init(m):
        typ, elems=m.group(1), m.group(2).strip()
        base=typ.split('.')[-1]; fq=fqn_of(base)
        return f'JArray(JClass("{fq}"))([{elems}])'
    expr=re.sub(r"new\s+([A-Z][\w$.]*)\s*\[\s*\]\s*\{\s*([^}]*)\s*\}", obj_init, expr)
    def obj_size(m):
        typ,size=m.group(1), m.group(2).strip()
        base=typ.split('.')[-1]; fq=fqn_of(base)
        return f'JArray(JClass("{fq}"))({size})'
    expr=re.sub(r"new\s+([A-Z][\w$.]*)\s*\[\s*([^\]]+)\s*\]", obj_size, expr)
    return expr

# --- replace your convert_casts_balanced with this strict version ---

def convert_casts_balanced(expr: str, fqn_of) -> str:
    """
    Rewrites Java-style casts (Type) target  →  JObject(target, TypeAlias)
    *only* when there was an explicit cast in the source.
    It does not touch method names and does not invent casts.
    """
    i = 0
    out = []
    n = len(expr)

    def read_balanced_paren(start_idx: int) -> int:
        depth = 0
        j = start_idx
        while j < n:
            c = expr[j]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    return j
            j += 1
        return -1

    while i < n:
        m = re.search(r"\(\s*([A-Z][\w$\.]*)\s*\)\s*", expr[i:])
        if not m:
            out.append(expr[i:])
            break

        cast_type = m.group(1)
        cast_start = i + m.start()
        after = i + m.end()

        # Heuristic: if this looks like a *real* Java type (starts with uppercase),
        # we will cast only the *next balanced unit* (identifier/chain or (...) call).
        j = after
        if j >= n:
            out.append(expr[i:])  # nothing to cast
            break

        # Determine the target to cast: either parenthesized, a call, or an identifier chain.
        if expr[j] == '(':
            end = read_balanced_paren(j)
            if end == -1:
                out.append(expr[i:])
                break
            target = expr[j:end+1]
            rest = end + 1
        else:
            # scan identifier/chain until comma/semicolon/close-paren while respecting nested parens
            depth = 0
            end = j
            while end < n:
                c = expr[end]
                if c == '(':
                    depth += 1
                elif c == ')':
                    if depth == 0:
                        break
                    depth -= 1
                elif depth == 0 and c in ',;':
                    break
                end += 1
            target = expr[j:end].strip()
            rest = end

        # Guard rails: do NOT cast if we somehow failed to capture a target
        # or if the "target" is empty / only punctuation.
        if not target or target in (")", "("):
            out.append(expr[i:after])  # keep original text
            i = after
            continue

        fq = fqn_of(cast_type.split(".")[-1])

        out.append(expr[i:cast_start])
        out.append(f'JObject({target}, JClass("{fq}"))')
        i = rest

    return "".join(out)

def convert_from_methods(expr: str) -> str:
    """
    Rewrite Java static/instance factory calls '.from(' to JPype's '.from_('.
    Safe because 'from ' (import statements) don't match '.from('.
    Examples:
      Instant.from(zdt)     -> Instant.from_(zdt)
      Date.from(instant)    -> Date.from_(instant)
      MinguoDate.from(ch)   -> MinguoDate.from_(ch)
    """
    return re.sub(r"\.from\s*\(", ".from_(", expr)


def convert_static_refs(expr: str, ensure_import) -> str:
    for cls in re.findall(r"\b([A-Z][\w$]*)\s*\.\s*[A-Z0-9_]+\b", expr):
        ensure_import(cls)
    return expr

# ---------------------- main translator ----------------------
def translate_java_to_jpype(java_text: str, java_path: Path, bug_to_mut: Dict[str,Tuple[str,str]]) -> str:
    # 0) import map (collect throughout)
    import_map: Dict[str,str] = {}

    # 1) harvest explicit imports
    for m in re.finditer(r"^\s*import\s+((?:[a-z_]\w*\.)*[A-Z][\w$]*);\s*$", java_text, re.M):
        fqn=m.group(1)
        if fqn.startswith("static "): continue
        if CONFIG["drop_evosuite_imports"] and fqn.startswith("org.evosuite."):
            continue
        simple=fqn.split(".")[-1]
        import_map[simple]=fqn

    # 2) seed defaults
    for k,v in DEFAULT_FQN.items():
        import_map.setdefault(k,v)

    # 3) rewrite EvoSuite names in source so later steps see JDK classes
    def ensure_import(simple: str, fqn_opt: Optional[str]=None):
        if fqn_opt: import_map.setdefault(simple, fqn_opt)
        else: import_map.setdefault(simple, DEFAULT_FQN.get(simple, simple))
    def fqn_of(simple: str) -> str:
        return import_map.get(simple, DEFAULT_FQN.get(simple, simple))

    for ev,rep in EVOSUITE_CLASS_REWRITE.items():
        java_text = re.sub(rf"\b{re.escape(ev)}\b", rep, java_text)
        ensure_import(rep)

    # 4) translate class body → list of python lines (body_lines)
    body_lines: List[str] = []
    bug_key = infer_bug_key(java_path)
    mut: Optional[str] = None
    if CONFIG["method_under_test_overrides"]:
        mut = CONFIG["method_under_test_overrides"].get(bug_key)
    if not mut and bug_key in bug_to_mut:
        mut = bug_to_mut[bug_key][1]

    failing_file = java_path.name.lower().startswith("failing")
    passing_file = java_path.name.lower().startswith("passing")

    in_class=False; brace_depth=0; pending_test=False
    cur_name: Optional[str]=None
    cur_lines: List[str]=[]

    def flush_method():
        nonlocal cur_name, cur_lines
        if not cur_name: return
        # clean & convert each statement
        cleaned: List[str]=[]
        for raw in cur_lines:
            s = raw.strip()
            if not s: continue
            if s.startswith("//"):
                cleaned.append("# "+s[2:].strip()); continue
            if re.match(r"^(try\b|catch\b|finally\b)", s):  # drop scaffolding
                continue
            if s in ("{","}"): continue
            if s.endswith(";"): s = s[:-1].rstrip()
            if CONFIG["drop_evosuite_helper_calls"] and any(s.startswith(p) for p in EVOSUITE_HELPER_PREFIXES):
                continue

            # --- expression conversions (order matters) ---
            s = convert_literals(s)
            s = convert_class_literals(s, import_map)
            s = convert_arrays(s, fqn_of)
            s = convert_new_balanced(s, ensure_import)

            # do this early so we don’t miss it later
            s = convert_from_methods(s)

            # then primitive casts (new chained version)
            s = convert_primitive_casts(s)

            # then reference-type casts like (XYSeries) obj → JObject(obj, JClass("..."))
            s = convert_casts_balanced(s, fqn_of)

            s = convert_static_refs(s, ensure_import)


            # --- declaration to assignment ---
            # e.g., "LinkedList<Object> list0 = LinkedList()" -> "list0 = LinkedList()"
            m_decl = re.match(r"^(?:final\s+)?([A-Za-z_][\w$<>\[\]\.]+)\s+([A-Za-z_]\w*)\s*=\s*(.+)$", s)
            if m_decl:
                var = m_decl.group(2)
                rhs = m_decl.group(3).strip()
                # special: Class<T> x = T.class
                m_cls = re.match(r"^([A-Z][\w$]*)\.class$", rhs)
                if m_cls:
                    fq = fqn_of(m_cls.group(1))
                    rhs = f'JClass("{fq}")'
                s = f"{var} = {rhs}"
            else:
                # bare declaration like "int i"
                m_bare = re.match(r"^(?:final\s+)?([A-Za-z_][\w$<>\[\]\.]+)\s+([A-Za-z_]\w*)$", s)
                if m_bare:
                    s = f"{m_bare.group(2)} = None"

            cleaned.append(s)

        # MuT-aware trimming
        if CONFIG["apply_mut_trimming"] and mut:
            if failing_file:
                idx_marker=-1
                for i,ln in enumerate(cleaned):
                    if ln.startswith("# ") and FAIL_MARKER.search(ln):
                        idx_marker=i
                if idx_marker>=0:
                    pat=re.compile(rf"\b{re.escape(mut)}\s*\(")
                    idx_call=-1
                    for j in range(idx_marker+1, len(cleaned)):
                        if pat.search(cleaned[j]):
                            idx_call=j; break
                    if idx_call>=0:
                        cleaned = cleaned[:idx_call+1]
            elif passing_file:
                pat=re.compile(rf"\b{re.escape(mut)}\s*\(")
                last=-1
                for i,ln in enumerate(cleaned):
                    if pat.search(ln): last=i
                if last>=0:
                    cleaned = cleaned[:last+1]

        # emit
        mtn = re.match(r"test(\d+)", cur_name or "")
        if mtn: body_lines.append(f"# Test {mtn.group(1)}")
        body_lines.append(f"# --- translated method: {cur_name} ---")
        body_lines.extend(cleaned)
        body_lines.append("")
        cur_name=None; cur_lines=[]

    # scan source
    for raw in java_text.splitlines():
        line = raw.rstrip("\n")
        if line.strip().startswith("package "): continue
        if CONFIG["drop_evosuite_imports"] and line.strip().startswith("import org.evosuite."):
            continue

        # detect class start
        if re.match(r"\s*(public\s+)?(final\s+)?(abstract\s+)?class\s+[A-Za-z_]\w*\b", line):
            in_class=True
        brace_depth += line.count("{") - line.count("}")

        if not in_class: continue

        if line.strip().startswith("@Test"):
            pending_test=True; continue

        m_sig = re.match(
            r"\s*(public|protected|private)?\s*(static\s+)?(final\s+)?([\w$<>\[\]]+)\s+([A-Za-z_]\w*)\s*\(([^)]*)\)\s*(?:throws [^{]+)?\s*\{?", line)
        if m_sig and line.strip().endswith("{"):
            ret=m_sig.group(4); name=m_sig.group(5); is_void=(ret.strip()=="void")
            is_test = name.lower().startswith("test") or pending_test or (m_sig.group(1)=="public")
            pending_test=False
            if is_void and is_test:
                cur_name=name; cur_lines=[]
            continue

        if cur_name is not None:
            if line.strip()=="}":
                flush_method(); continue
            cur_lines.append(line)

    # ---------------------- build final output ----------------------
    # header + imports + aliases first
    header = [
        "# Auto-generated JPype lines translated from Java test",
        "import jpype, jpype.imports",
        "from jpype import JClass, JObject, JArray",
        "from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean",
        "",
        f"# Source: {java_path}",
        "",
    ]

    # Import block (after we’ve collected during translation)
    imports: List[str] = []
    seen=set()
    for simple,fqn in sorted(import_map.items(), key=lambda kv: (kv[1], kv[0])):
        if "." in fqn:
            pkg=".".join(fqn.split(".")[:-1])
            key=(pkg,simple)
            if key in seen: continue
            imports.append(f"from {pkg} import {simple}")
            seen.add(key)

    aliases = [
        "",
        "# Handy aliases for casting with JObject",
        'Object = JClass("java.lang.Object")',
        'String = JClass("java.lang.String")',
        'Number = JClass("java.lang.Number")',
        'Double = JClass("java.lang.Double")',
        'Float  = JClass("java.lang.Float")',
        'Integer= JClass("java.lang.Integer")',
        'Long   = JClass("java.lang.Long")',
        'Short  = JClass("java.lang.Short")',
        'Byte   = JClass("java.lang.Byte")',
        'Boolean= JClass("java.lang.Boolean")',
        'Character = JClass("java.lang.Character")',
        'Comparable = JClass("java.lang.Comparable")',
        "",
    ]

    return "\n".join(header + imports + aliases + body_lines).rstrip() + "\n"

# ---------------------- runner ----------------------
def run() -> None:
    inputs_root = Path(CONFIG["inputs_root"]).resolve()
    out_root = Path(CONFIG["out_root"]).resolve()
    out_root.mkdir(parents=True, exist_ok=True)

    mapping_rows = load_json(Path(CONFIG["mapping_json"])) if CONFIG.get("mapping_json") else None
    bug_to_mut = build_bug_to_mut(mapping_rows)
    for k,v in CONFIG.get("method_under_test_overrides", {}).items():
        bug_to_mut[k]=(bug_to_mut.get(k,("",""))[0], v)

    java_files = discover_java_files(inputs_root)
    if not java_files:
        print(f"[error] no Java test files under {inputs_root}")
        return

    for jf in java_files:
        rel = jf.relative_to(inputs_root)
        out_dir = out_root / rel.parent
        out_dir.mkdir(parents=True, exist_ok=True)
        try:
            txt = jf.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            txt = jf.read_text(encoding="latin-1")
        out_txt = translate_java_to_jpype(txt, jf, bug_to_mut)
        out_path = out_dir / (jf.stem + "_jpype.py")
        out_path.write_text(out_txt, encoding="utf-8")
        print(f"[ok] wrote {out_path}")

if __name__ == "__main__":
    run()


