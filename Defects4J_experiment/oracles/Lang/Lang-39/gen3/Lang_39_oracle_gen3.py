# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.NullPointerException": "null input passed to replaceEach method",
    "java.lang.IllegalArgumentException": "search and replacement array lengths do not match",
    "java.lang.IndexOutOfBoundsException": "thrown when accessing invalid array indices",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # *** Manual post-processing: too many args expected ***
    #return receiver_or_class.replaceEach(args[0], args[1], args[2], args[3], args[4])
    return receiver_or_class.replaceEach(*args)


def oracle_replaceEach(receiver_or_class, *args, **kwargs):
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
        if et == "java.lang.IllegalArgumentException" and len(args[1]) != len(args[2]):
            return "FAILING", "Search and replacement array lengths do not match", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check for specific conditions that indicate a failure
    if ret is None and args[0] is not None:
        return "FAILING", "Expected non-null result for non-null input", {"ret": str(ret), "args": args}

    if len(args[1]) != len(args[2]):
        return "FAILING", "Search and replacement arrays must be of the same length", {"ret": str(ret), "args": args}

    # Check if the result is as expected based on the inputs
    if args[0] == "aba" and args[1] == ["a"] and args[2] == [""]:
        if ret != "b":
            return "FAILING", "Expected 'b' when replacing 'a' with '' in 'aba'", {"ret": str(ret), "args": args}

    if args[0] == "abcde" and args[1] == ["ab", "d"] and args[2] == ["w", "t"]:
        if ret != "wcte":
            return "FAILING", "Expected 'wcte' when replacing 'ab' with 'w' and 'd' with 't'", {"ret": str(ret),
                                                                                                "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # No specific pass conditions needed; absence of exceptions implies expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}


# ==============================================================================