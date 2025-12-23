# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "null input passed to replaceEach method",
    "java.lang.IllegalArgumentException": "search and replacement array lengths do not match",
    "java.lang.IndexOutOfBoundsException": "thrown when accessing invalid array indices",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
def CALL_MUT(receiver_or_class, *args, **kwargs):
    return receiver_or_class.replaceEach(*args, **kwargs)
# *** Manual post-processing: too many args expected ***
#def oracle_replaceEach(receiver_or_class, text, searchList, replacementList, repeat, timeToLive):
def oracle_replaceEach(receiver_or_class, text, searchList, replacementList):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    try:
        # *** Manual post-processing: too many args expected ***
        #ret = CALL_MUT(receiver_or_class, text, searchList, replacementList, repeat, timeToLive)
        ret = CALL_MUT(receiver_or_class, text, searchList, replacementList)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "java.lang.IllegalArgumentException" and (len(searchList) != len(replacementList)):
            return "FAILING", "Search and replacement array lengths do not match", {"exception": et, "args": (
            text, searchList, replacementList)}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et,
                                                               "args": (text, searchList, replacementList)}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": (text, searchList, replacementList)}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific conditions that indicate a failure
    if text is None:
        return "FAILING", "Expected null input to return null", {"ret": str(ret),
                                                                 "args": (text, searchList, replacementList)}

    if searchList is None or replacementList is None:
        return "FAILING", "Expected null search or replacement to be ignored", {"ret": str(ret), "args": (
        text, searchList, replacementList)}

    if len(searchList) != len(replacementList):
        return "FAILING", "Search and replacement array lengths do not match", {"ret": str(ret), "args": (
        text, searchList, replacementList)}

    # Check if the result is as expected based on the inputs
    for i in range(len(searchList)):
        if searchList[i] is None or replacementList[i] is None:
            continue  # Ignore nulls as per the method's behavior

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (text, searchList, replacementList)}


# ==============================================================================