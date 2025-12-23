# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble, JObject  # uncomment if you need primitives
from jpype import JClass                  # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.apache.commons.math4.exception.MathIllegalStateException": "Invalid state for integration",
    "org.apache.commons.math4.exception.MathIllegalArgumentException": "Invalid argument provided for integration",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.integrate(args[0], JDouble(args[1]))


def oracle_integrate(receiver_or_class, *args, **kwargs):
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
        # if et == "org.apache.commons.math4.exception.MathIllegalArgumentException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned state is valid or if it indicates a bug
    # if <COND_1 on ret or receiver_or_class or args>:
    #     return "FAILING", "Integration result is invalid", {"ret": str(ret), "args": args}
    # elif <COND_2>:
    #     return "FAILING", "Another bug reason", {"ret": str(ret), "args": args}

    # Example condition: Check if the result is NaN or out of expected bounds
    if ret is None or any(isinstance(x, float) and (x != x or x < 0) for x in ret):  # NaN or negative values
        return "FAILING", "Integration result is invalid (NaN or negative)", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================