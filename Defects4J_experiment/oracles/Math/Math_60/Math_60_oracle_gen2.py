# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble  # uncomment if you need primitives
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.apache.commons.math.MathException": "algorithm failed to converge",
    "org.apache.commons.math.exception.ConvergenceException": "convergence exception for extreme values",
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
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "org.apache.commons.math.exception.ConvergenceException" and (args[0] == float('inf') or args[0] == float('-inf')):
            return "FAILING", "ConvergenceException for extreme values (Infinity or -Infinity)", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for extreme values that should return 0 or 1
    if args[0] < (receiver_or_class.mean - 20 * receiver_or_class.standardDeviation):
        if not (abs(ret - 0) < EPS):
            return "FAILING", "Expected return value close to 0 for very small x", {"ret": str(ret), "args": args}
    elif args[0] > (receiver_or_class.mean + 20 * receiver_or_class.standardDeviation):
        if not (abs(ret - 1) < EPS):
            return "FAILING", "Expected return value close to 1 for very large x", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and correct return values imply expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================