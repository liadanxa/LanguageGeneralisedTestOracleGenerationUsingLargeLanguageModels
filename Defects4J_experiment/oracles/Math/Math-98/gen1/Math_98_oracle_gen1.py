# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "thrown when vector length does not match column dimension",
    # *** Manual Post Processing: failing argument not fully added.
    "java.lang.ArrayIndexOutOfBoundsException": "thrown when vector length does not match column dimension",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.operate(args[0])  # args[0] should be a double array


def oracle_operate(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    nCols = receiver_or_class.getColumnDimension()  # Get the number of columns in the matrix


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "java.lang.IllegalArgumentException" and len(args) > 0 and len(args[0]) != nCols:
            return "FAILING", "bug-signature exception for mismatched vector length", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the output length matches the expected row dimension
    # *** Manual Post Processing: failing conditions too strict
    # nRows = receiver_or_class.getRowDimension()  # Get the number of rows in the matrix
    # if len(ret) != nRows:
    #     return "FAILING", "result vector length does not match row dimension", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; if no exceptions and output length is correct, it's passing.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================