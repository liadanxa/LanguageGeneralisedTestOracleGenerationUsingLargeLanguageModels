# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.StringIndexOutOfBoundsException": "lower limit exceeds string length",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    # *** Manual post-processing: TypeError: Class org.apache.commons.lang3.WordUtils is not found ***
    # return JClass("org.apache.commons.lang3.WordUtils").abbreviate(*args)
    return JClass("org.apache.commons.lang.WordUtils").abbreviate(*args)


def oracle_abbreviate(receiver_or_class, str_input, lower, upper, appendToEnd):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example

    try:
        ret = CALL_MUT(receiver_or_class, str_input, lower, upper, appendToEnd)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.StringIndexOutOfBoundsException" and lower > len(str_input):
        #     return "FAILING", "lower limit exceeds string length", {"exception": et, "args": (str_input, lower, upper, appendToEnd)}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et,
                                                               "args": (str_input, lower, upper, appendToEnd)}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": (str_input, lower, upper, appendToEnd)}

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if lower exceeds the length of the string
    # *** Manual post-processing: the string to be abbreviated should return null/an empty String null if null/an empty String null is passed ***
    #if lower > len(str_input):
        # return "FAILING", "lower limit exceeds string length", {"ret": str(ret),
        #                                                         "args": (str_input, lower, upper, appendToEnd)}

    # Check if upper is less than lower after adjustments
    if upper < lower:
        return "FAILING", "upper limit is less than lower limit after adjustments", {"ret": str(ret), "args": (
            str_input, lower, upper, appendToEnd)}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and failing conditions implies expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (str_input, lower, upper, appendToEnd)}


# ==============================================================================