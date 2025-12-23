# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass, JObject  # uncomment if you need Number casting

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NumberFormatException": "Invalid number format due to leading '--'",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return receiver_or_class.createNumber(args[0] if len(args) > 0 else None)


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
        if et == "java.lang.NumberFormatException" and args[0] is not None and args[0].startswith("--"):
            return "FAILING", "Leading '--' should not return null", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the return value is None for invalid inputs
    if args[0] is not None and args[0].startswith("--"):
        return "FAILING", "Leading '--' should not return null", {"ret": str(ret), "args": args}

    # Check for other invalid formats that should throw NumberFormatException
    if isinstance(ret, str) and "is not a valid number." in ret:
        return "FAILING", f"Returned invalid number message: {ret}", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # No specific pass checks needed; absence of exceptions implies expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================