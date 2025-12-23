# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble, JArray  # uncomment if you need primitives
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.apache.commons.math4.exception.DerivativeException": "thrown when derivatives cannot be computed",
    "org.apache.commons.math4.exception.IntegratorException": "thrown when integration fails due to invalid parameters",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.integrate(args[0], JDouble(args[1]), JArray(JDouble, args[2]), JDouble(args[3]), JArray(JDouble, args[4]))


def oracle_integrate(receiver_or_class, equations, t0, y0, t, y):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, equations, t0, y0, t, y)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "org.apache.commons.math4.exception.DerivativeException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": (equations, t0, y0, t, y)}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": (equations, t0, y0, t, y)}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned value is within expected bounds or conditions
    if ret < 0:  # Assuming negative return indicates an error in integration
        return "FAILING", "Integration returned a negative time", {"ret": ret, "args": (equations, t0, y0, t, y)}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": (equations, t0, y0, t, y)}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (equations, t0, y0, t, y)}
# ==============================================================================