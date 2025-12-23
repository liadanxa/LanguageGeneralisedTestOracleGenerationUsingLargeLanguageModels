# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass                        # needed to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.ArrayIndexOutOfBoundsException": "thrown during invalid array access in replaceAll",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    return receiver_or_class.replaceAll(args[0], args[1])  # calling replaceAll with search and replace strings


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
    search_str = args[0]
    replace_str = args[1]
    
    if search_str is not None and len(search_str) > 0:
        # If the search string is present in the original string, it should be replaced
        original_string = receiver_or_class.toString()  # Get the original string
        expected_string = original_string.replace(search_str, replace_str if replace_str is not None else "")
        
        if ret.toString() != expected_string:
            return "FAILING", "Output does not match expected result after replacement", {"ret": str(ret), "expected": expected_string, "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # No additional pass checks needed; absence of exceptions and correct output implies passing.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================