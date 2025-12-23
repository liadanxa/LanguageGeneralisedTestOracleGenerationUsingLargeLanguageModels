# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble, JInt  # uncomment if you need primitives
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "invalid argument passed to cumulativeProbability",
    "java.lang.ArrayIndexOutOfBoundsException": "domain array access out of bounds",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    return receiver_or_class.cumulativeProbability(JInt(args[0]))


def oracle_cumulativeProbability(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    population_size = args[0] if len(args) > 0 else 0
    number_of_successes = args[1] if len(args) > 1 else 0
    sample_size = args[2] if len(args) > 2 else 0

    # Get the domain for the hypergeometric distribution
    domain = receiver_or_class.getDomain(population_size, number_of_successes, sample_size)


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    if ret < 0.0 or ret > 1.0:
        return "FAILING", "cumulativeProbability returned an out-of-bounds value", {"ret": str(ret), "args": args}
    elif domain[0] > domain[1]:
        return "FAILING", "invalid domain: lower bound is greater than upper bound", {"domain": domain, "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; valid return values are already checked.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================