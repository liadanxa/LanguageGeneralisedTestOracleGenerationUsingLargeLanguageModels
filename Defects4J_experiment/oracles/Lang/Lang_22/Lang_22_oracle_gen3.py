# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JInt  # Importing JInt for integer parameters
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.ArithmeticException": "overflow: gcd is 2^31",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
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
        # if et == "java.lang.ArithmeticException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific cases that indicate a bug
    if (args[0] == -2147483648 and args[1] == 2) or (args[0] == 2 and args[1] == -2147483648):
        return "FAILING", "gcd calculation for Integer.MIN_VALUE and 2^k failed", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No specific pass checks needed; absence of exceptions implies expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================