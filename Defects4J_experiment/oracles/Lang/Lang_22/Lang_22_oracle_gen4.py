# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JInt  # using JInt for integer parameters
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.ArithmeticException": "overflow: gcd is 2^31",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive int overload) ---
    return receiver_or_class.greatestCommonDivisor(JInt(args[0]), JInt(args[1]))


def oracle_greatestCommonDivisor(receiver_or_class, *args, **kwargs):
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
        # if et == "java.lang.ArithmeticException" and (args[0] == Integer.MIN_VALUE and args[1] == 2):
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific known cases that should return a specific gcd
    if args[0] == -2147483648 and args[1] == 2:  # Integer.MIN_VALUE
        if ret != -1073741824:  # Expected gcd for Integer.MIN_VALUE and 2
            return "FAILING", "Unexpected GCD result for Integer.MIN_VALUE and 2", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions implies expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================