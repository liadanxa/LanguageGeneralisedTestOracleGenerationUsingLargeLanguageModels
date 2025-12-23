# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.joda.time.IllegalFieldValueException": "thrown when trying to add days to February 29th",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    return receiver_or_class.plusDays(args[0])  # Call the plusDays method


def oracle_plusDays(receiver_or_class, *args, **kwargs):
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
        if et == "org.joda.time.IllegalFieldValueException" and args[0] > 0:
            # Check if the MonthDay is set to February 29th
            if receiver_or_class.getMonthOfYear() == 2 and receiver_or_class.getDayOfMonth() == 29:
                return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned MonthDay is valid after adding days
    if receiver_or_class.getMonthOfYear() == 2 and receiver_or_class.getDayOfMonth() == 29:
        # If we add days to February 29, it should not exceed the valid range
        if ret.getDayOfMonth() > 28:
            return "FAILING", "Resulting day exceeds valid range for February", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions implies expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================