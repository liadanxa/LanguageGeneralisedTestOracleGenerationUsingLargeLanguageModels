# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "null input passed to replaceEach method",
    "java.lang.IllegalArgumentException": "search and replacement array lengths do not match",
    "java.lang.IndexOutOfBoundsException": "search or replacement array lengths are invalid",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return receiver_or_class.replaceEach(*args, **kwargs)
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

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    if (searchList is not None and replacementList is not None and
            len(searchList) != len(replacementList)):
        return "FAILING", "search and replacement arrays must be of the same length", {"ret": str(ret), "args": (
        text, searchList, replacementList)}

    # Check for specific cases based on the documentation
    if text is None:
        return "PASSING", "Expected behavior for null text input", {"ret": str(ret),
                                                                    "args": (text, searchList, replacementList)}

    if text == "":
        return "PASSING", "Expected behavior for empty text input", {"ret": str(ret),
                                                                     "args": (text, searchList, replacementList)}

    # Check if the replacement is null and ensure it behaves as expected
    if any(s is None for s in searchList) or any(r is None for r in replacementList):
        if ret == text:
            return "PASSING", "Expected behavior when search or replacement contains null", {"ret": str(ret), "args": (
            text, searchList, replacementList)}

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (text, searchList, replacementList)}


# ==============================================================================