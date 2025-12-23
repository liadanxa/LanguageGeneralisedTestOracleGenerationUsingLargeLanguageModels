# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
from jpype import JClass  # needed to call the Java method

EPS = 1e-9  # default numeric tolerance (edit if needed)

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "invalid input for escaping",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE C (static method) ---
    # *** Manual post-processing:
    return JClass("org.apache.commons.lang.StringEscapeUtils").escapeJava(args[0] if len(args) > 0 else None)


def oracle_escapeJava(receiver_or_class, *args, **kwargs):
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
        # if et == "java.lang.IllegalArgumentException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}

        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()

    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the output incorrectly escapes the forward slash
    # *** Manual post-processing: only check condition is args[0] is not null
    # if '/' in args[0] and ret and '\\/' in ret:
    if isinstance(args[0], str) and '/' in args[0] and ret and '\\/' in ret:
        return "FAILING", "Output incorrectly escapes the forward slash", {"ret": str(ret), "args": args}

    # Check if the output is None when input is not None
    if args[0] is not None and ret is None:
        return "FAILING", "Output is None for valid input", {"ret": str(ret), "args": args}

    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # No specific pass checks needed; absence of failure conditions implies expected behavior.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}


# ==============================================================================