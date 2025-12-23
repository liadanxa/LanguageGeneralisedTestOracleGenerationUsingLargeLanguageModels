# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass                        # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "null object passed, should return valueIfNull",
    "java.lang.ClassNotFoundException": "class not found for the given object",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return JClass("org.apache.commons.lang3.ClassUtils").getShortClassName(args[0], args[1] if len(args) > 1 else None)


def oracle_getShortClassName(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "java.lang.NullPointerException" and len(args) == 1 and args[0] is None:
            return "FAILING", "NullPointerException for null object input", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for the specific bug condition regarding array class names
    if isinstance(args[0], list):  # Assuming arrays are passed as lists in Python
        expected_class_name = f"{args[0][0].__class__.__name__};"  # Expecting a semicolon for array types
        if ret != expected_class_name:
            return "FAILING", f"Expected '{expected_class_name}' but got '{ret}'", {"ret": str(ret), "args": args}

    # Check for non-array objects
    if ret == "null" and args[0] is None:
        return "FAILING", "Expected valueIfNull for null input", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # None needed; absence of exceptions and correct return values imply expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================