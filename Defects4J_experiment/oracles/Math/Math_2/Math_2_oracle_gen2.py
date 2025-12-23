# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble, JInt  # uncomment if you need primitives
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "thrown for invalid input parameters",
    "java.lang.ArrayIndexOutOfBoundsException": "thrown due to invalid domain access",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.cumulativeProbability(JInt(args[0]))


def oracle_cumulativeProbability(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # domain = receiver_or_class.getDomain()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.IllegalArgumentException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # domain_after = receiver_or_class.getDomain()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    domain = receiver_or_class.getDomain()  # Get the valid domain for the distribution
    lower_bound = domain[0]
    upper_bound = domain[1]

    if args[0] < lower_bound:
        if not (ret == 0.0):
            return "FAILING", "Expected cumulative probability to be 0.0 for x < lower bound", {"ret": str(ret), "args": args}
    elif args[0] >= upper_bound:
        if not (ret == 1.0):
            return "FAILING", "Expected cumulative probability to be 1.0 for x >= upper bound", {"ret": str(ret), "args": args}
    else:
        # Check if ret is within the expected range for valid x
        if not (0.0 <= ret <= 1.0):
            return "FAILING", "Cumulative probability out of bounds for valid x", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; the above conditions cover the expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================