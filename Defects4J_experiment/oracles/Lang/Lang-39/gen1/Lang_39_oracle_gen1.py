# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "null input passed to replaceEach method",
    "java.lang.IllegalArgumentException": "search and replacement array lengths do not match",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return JClass("org.apache.commons.lang3.StringUtils").replaceEach(*args)
# *** Manual post-processing: too many args expected ***
#def oracle_replaceEach(receiver_or_class, text, searchList, replacementList, repeat, timeToLive):
def oracle_replaceEach(receiver_or_class, text, searchList, replacementList):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example

    try:
        # *** Manual post-processing: too many args expected ***
        #ret = CALL_MUT(receiver_or_class, text, searchList, replacementList, repeat, timeToLive)
        ret = CALL_MUT(receiver_or_class, text, searchList, replacementList)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.IllegalArgumentException" and len(searchList) != len(replacementList):
        #     return "FAILING", "search and replacement arrays must be of the same length", {"exception": et, "args": (text, searchList, replacementList)}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et,
                                                               "args": (text, searchList, replacementList)}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": (text, searchList, replacementList)}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the output is as expected based on the input conditions
    # if timeToLive < 0:
    #     return "FAILING", "TimeToLive must not be negative", {"ret": str(ret), "args": (
    #     text, searchList, replacementList, repeat, timeToLive)}

    if len(searchList) != len(replacementList):
        return "FAILING", "search and replacement array lengths do not match", {"ret": str(ret), "args": (
        text, searchList, replacementList)}

    # Check for specific cases based on the documentation
    if text is None:
        return "PASSING", "Expected null return for null input", {"ret": str(ret),
                                                                  "args": (text, searchList, replacementList)}

    if text == "":
        return "PASSING", "Expected empty return for empty input", {"ret": str(ret),
                                                                    "args": (text, searchList, replacementList)}

    # *** Manual post-processing: failing conditions too strict, incorrectly hardcoded from bug report example ***
    # # Check if the replacement works correctly
    # if "Hello World!" in text and searchList == ["Hello", "World"] and replacementList == ["Greetings", None]:
    #     if ret != "Greetings !":
    #         return "FAILING", "Replacement did not work as expected", {"ret": str(ret),
    #                                                                    "args": (text, searchList, replacementList)}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": (text, searchList, replacementList)}

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (text, searchList, replacementList)}


# ==============================================================================