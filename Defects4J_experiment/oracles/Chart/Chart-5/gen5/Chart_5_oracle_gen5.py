# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject  # uncomment if you need Number casting

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IndexOutOfBoundsException": "thrown when trying to add at an invalid index due to autoSort and allowDuplicateXValues both being true",
    "java.lang.IllegalArgumentException": "thrown when x is null",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE B (instance, Number,Number overload) ---
    Number = JClass("java.lang.Number")
    x = JObject(args[0], Number)
    y = JObject(args[1], Number)
    return receiver_or_class.addOrUpdate(x, y)


def oracle_addOrUpdate(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.getItemCount()  # example

    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.IndexOutOfBoundsException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.getItemCount()

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the return value is as expected based on the input conditions
    # *** Manual post-processing to get private JFreeChart field XYSeries.allowDuplicateXValues ***
    # if index == 0 and receiver_or_class.autoSort and receiver_or_class.allowDuplicateXValues:
    if ret is None and receiver_or_class.indexOf(args[0]) >= 0 and not receiver_or_class.getAllowDuplicateXValues():
        return "FAILING", "Expected an overwritten item but got None", {"ret": str(ret), "args": args}

    # Check if the item count exceeds the maximum item count after addition
    # *** Manual post-processing to get private JFreeChart field XYSeries.maximumItemCount ***
    if receiver_or_class.getItemCount() > receiver_or_class.maximumItemCount:
    #if receiver_or_class.getItemCount() > receiver_or_class.getMaximumItemCount():
        return "FAILING", "Item count exceeded maximum after addition", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}


# ==============================================================================