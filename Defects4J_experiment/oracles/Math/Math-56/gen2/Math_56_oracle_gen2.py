# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject  # uncomment if you need Number casting

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.OutOfRangeException": "thrown when index is out of valid range",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    return receiver_or_class.getCounts(args[0])  # assuming args[0] is the index


def oracle_getCounts(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''

    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # total_size = receiver_or_class.getSize()  # example

    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if et == "java.lang.OutOfRangeException" and (args[0] < 0 or args[0] >= receiver_or_class.getSize()):
            return "FAILING", "OutOfRangeException for invalid index", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned counts are as expected based on the index provided.
    # *** Manual post-processing: incorrect expected counts calculation, replaced below
    # expected_counts = [0] * receiver_or_class.getDimension()  # Placeholder for expected counts
    index = args[0]

    # Calculate expected counts based on the index
    total_size = receiver_or_class.getSize()
    if index < 0 or index >= total_size:
        return "FAILING", "Index out of bounds for expected counts", {"ret": str(ret), "args": args}

    # Logic to compute expected counts based on the index
    # This is a simplified version; actual logic may depend on the specific implementation
    # *** Manual Post - Processing: simplified version does not use a correct formula for the complexity of the arguments
    # count = 0
    # for i in range(receiver_or_class.getDimension()):
    #     if count <= index:
    #         expected_counts[i] += 1  # Increment expected count for this dimension
    #         count += 1  # Increment the count

    # *** Manual post-processing: corrected expected counts calculation
    # Get per-dimension sizes, e.g. for new MultidimensionalCounter(2, 4)
    # this would be [2, 4].
    sizes = list(receiver_or_class.getSizes())
    n = len(sizes)
    expected_counts = [0] * n
    idx = int(index)
    # Mixed-radix decomposition:
    # for sizes [s0, s1, ..., s_{n-1}], we want
    #   idx = (((c0 * s1 + c1) * s2 + c2) * ... * s_{n-1} + c_{n-1})
    # which we recover by working backwards from the last dimension.
    for dim in range(n - 1, -1, -1):
        size_d = int(sizes[dim])
        expected_counts[dim] = idx % size_d
        idx //= size_d

    if list(ret) != expected_counts:
        return "FAILING", f"Expected counts {expected_counts} but got {list(ret)}", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================