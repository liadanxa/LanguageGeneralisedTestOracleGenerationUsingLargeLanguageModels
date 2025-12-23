# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble  # needed for primitive double overload


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.apache.commons.math.MathException": "thrown when the algorithm fails to converge",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.cumulativeProbability(JDouble(args[0]))


def oracle_cumulativeProbability(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # mean = receiver_or_class.getMean()  # example
    # sd = receiver_or_class.getStandardDeviation()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "org.apache.commons.math.MathException" and abs(args[0]) > 20:
        #     return "FAILING", "ConvergenceException for extreme values", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for extreme values that should trigger a convergence exception
    if abs(args[0]) > 20:  # based on the bug report
        if ret not in [0.0, 1.0]:  # expected behavior for extreme values
            return "FAILING", "Expected CDF to be 0 or 1 for extreme x values", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and correct return values imply passing.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================