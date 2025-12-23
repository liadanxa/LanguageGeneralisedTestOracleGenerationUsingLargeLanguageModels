# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass                        # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "thrown when search and replacement array lengths do not match",
    "java.lang.NullPointerException": "thrown when a null reference is passed",
    "java.lang.IndexOutOfBoundsException": "thrown when the lengths of the arrays are not the same",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    return receiver_or_class.replaceEach(*args, **kwargs)
# *** Manual post-processing: too many args expected ***
#def oracle_replaceEach(receiver_or_class, text, searchList, replacementList, repeat, timeToLive):
def oracle_replaceEach(receiver_or_class, text, searchList, replacementList,):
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
        #     return "FAILING", "search and replacement lengths do not match", {"exception": et, "args": (text, searchList, replacementList)}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": (text, searchList, replacementList)}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": (text, searchList, replacementList)}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    if (searchList is not None and replacementList is not None and
        len(searchList) != len(replacementList)):
        return "FAILING", "search and replacement array lengths do not match", {"ret": str(ret), "args": (text, searchList, replacementList)}

    if text is None:
        return "PASSING", "OK, input text is None, returning None", {"ret": str(ret), "args": (text, searchList, replacementList)}

    if any(s is None for s in searchList) or any(r is None for r in replacementList):
        return "PASSING", "OK, null values in search or replacement lists are ignored", {"ret": str(ret), "args": (text, searchList, replacementList)}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": (text, searchList, replacementList)}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": (text, searchList, replacementList)}
# ==============================================================================