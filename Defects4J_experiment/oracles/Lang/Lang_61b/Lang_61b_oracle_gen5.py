# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass                        # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.ArrayIndexOutOfBoundsException": "thrown during replacement due to invalid indices",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, String overload) ---
    return receiver_or_class.replaceAll(args[0], args[1])


def oracle_replaceAll(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.length()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.ArrayIndexOutOfBoundsException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.length()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the output is as expected based on the input strings
    search_str, replace_str = args
    if search_str is not None and search_str in str(ret):
        if str(ret).count(search_str) != 0 and str(ret).count(replace_str) == 0:
            return "FAILING", "Replacement did not occur as expected", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (len(str(ret)) >= 0):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================