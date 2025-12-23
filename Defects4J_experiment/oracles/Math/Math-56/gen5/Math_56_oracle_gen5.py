# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass, JObject             # uncomment if you need Number casting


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
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.OutOfRangeException" and args[0] < 0:
        #     return "FAILING", "index is negative", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned counts are as expected based on the index provided.
    index = args[0]
    expected_counts = compute_expected_counts(receiver_or_class, index)  # Compute expected counts based on the index
    # *** Manual Post Processing: convert ret to type py list for comparison
    # if not validate_counts(ret, expected_counts):
    if not validate_counts(list(ret), expected_counts):
        return "FAILING", "Returned counts do not match expected counts", {"ret": str(ret), "expected": expected_counts, "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No additional pass checks needed; absence of exceptions and correct counts imply passing.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}

# *** Manual Post Processing: placeholder implementation
# current oracle tries to check if the entire mapping is mathematically correct for all inputs, without a correct formula
# LLM reprompted with bug report "could you please rewrite the compute_expected_counts function so that it correctly computes the expected count"
# def compute_expected_counts(receiver_or_class, index):
#     # This function should compute the expected counts based on the index
#     # For simplicity, we assume a 2D counter with dimensions defined in the receiver
#     total_size = receiver_or_class.getSize()  # Get the total size from the receiver
#     dimension = receiver_or_class.getDimension()  # Get the dimension from the receiver
#
#     if index < 0 or index >= total_size:
#         return None  # Out of range
#
#     counts = [0] * dimension
#     # Logic to compute expected counts based on the index
#     # This is a placeholder; actual logic will depend on the specific implementation of the counter
#     for i in range(dimension):
#         counts[i] = index // (total_size // dimension)  # Simplified logic for expected counts
#
#     return counts
# The reprompted LLM's solution for compute_expected_counts:
def compute_expected_counts(receiver_or_class, index):
    """
    Compute the expected multidimensional counts for a given unidimensional
    index, according to the semantics of
    org.apache.commons.math.util.MultidimensionalCounter.getCounts(int).

    The mapping is row-major: the first dimension is the slowest-varying,
    the last dimension is the fastest-varying, as in the Commons Math
    javadoc example.
    """
    # Total number of elements (unidimensional size)
    total_size = receiver_or_class.getSize()

    # For out-of-range indices the real getCounts throws OutOfRangeException.
    # Here we just signal "no expected value" so the exception path in the
    # oracle can handle it instead.
    if index < 0 or index >= total_size:
        return None

    # Get per-dimension sizes, e.g. for new MultidimensionalCounter(2, 4)
    # this would be [2, 4].
    sizes = list(receiver_or_class.getSizes())
    n = len(sizes)

    counts = [0] * n
    idx = int(index)

    # Mixed-radix decomposition:
    # for sizes [s0, s1, ..., s_{n-1}], we want
    #   idx = (((c0 * s1 + c1) * s2 + c2) * ... * s_{n-1} + c_{n-1})
    # which we recover by working backwards from the last dimension.
    for dim in range(n - 1, -1, -1):
        size_d = int(sizes[dim])
        counts[dim] = idx % size_d
        idx //= size_d

    return counts


def validate_counts(actual_counts, expected_counts):
    # Validate that the actual counts match the expected counts
    if expected_counts is None:
        return False
    return actual_counts == expected_counts
# ==============================================================================