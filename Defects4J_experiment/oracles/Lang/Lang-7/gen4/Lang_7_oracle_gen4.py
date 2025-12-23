# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NumberFormatException": "thrown for invalid number format",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return JClass("org.apache.commons.lang3.math.NumberUtils").createNumber(args[0] if len(args) > 0 else None)


def oracle_createNumber(receiver_or_class, *args, **kwargs):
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
        if et == "java.lang.NumberFormatException" and args[0] is not None:
            # Check if the input string is invalid based on the method's behavior
            if args[0].startswith("--") or args[0].strip() == "":
                return "FAILING", "Invalid input string format", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific return values that indicate failure
    if ret is None and args[0] is not None and args[0].startswith("--"):
        return "FAILING", "Returned null for invalid input with leading '--'", {"ret": str(ret), "args": args}

    if isinstance(ret, jpype.JClass("java.lang.Number")):
        # Additional checks can be added here based on expected behavior
        pass  # No specific failing conditions for valid number creation

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    if ret is None and args[0] is None:
        return "PASSING", "Correctly returned null for null input", {"ret": str(ret), "args": args}

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================