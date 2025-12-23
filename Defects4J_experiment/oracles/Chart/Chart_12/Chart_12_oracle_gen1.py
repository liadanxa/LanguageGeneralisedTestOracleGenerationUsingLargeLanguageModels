# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass, JObject  # uncommented to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "dataset is not wired to a listener",
}

# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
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

    # Call the constructor for MultiplePiePlot
    CategoryDataset = JClass("org.jfree.data.category.CategoryDataset")
    dataset = args[0] if len(args) > 0 else None
    return receiver_or_class.MultiplePiePlot(dataset)

def oracle_MultiplePiePlot(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)

    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the dataset is wired to a listener
    if args[0] is None:
        return "FAILING", "The dataset is null, which indicates a bug", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No specific pass checks needed; absence of exceptions implies expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================