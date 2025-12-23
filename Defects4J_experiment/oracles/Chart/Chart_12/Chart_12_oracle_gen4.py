# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "dataset is not wired to a listener",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    # return receiver_or_class.<MUT_NAME>(JDouble(args[0]), JDouble(args[1]))


    # --- EXAMPLE B (instance, Number,Number overload) ---
    # Number = JClass("java.lang.Number"); Double = JClass("java.lang.Double")
    # nx = JObject(Double(float(args[0])), Number)
    # ny = JObject(Double(float(args[1])), Number)
    # return receiver_or_class.<MUT_NAME>(nx, ny)


    # --- EXAMPLE C (static method) ---
    # from <PKG.FQN> import <ClassName>
    # return ClassName.<MUT_NAME>(*args, **kwargs)

    # Call the constructor of MultiplePiePlot with the provided dataset
    CategoryDataset = JClass("org.jfree.data.category.CategoryDataset")
    dataset = JObject(args[0], CategoryDataset)  # Assuming args[0] is a valid dataset
    return receiver_or_class(dataset)


def oracle_MultiplePiePlot(receiver_or_class, *args, **kwargs):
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
        # if et == "java.lang.NullPointerException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the dataset is wired to a listener
    if args[0] is None:
        return "FAILING", "Dataset is null, cannot wire to listener", {"args": args}
    
    # Additional checks can be added here based on the expected behavior of the plot


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================