# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
from jpype.types import JDouble, JObject  # uncomment if you need primitives
from jpype import JClass                  # uncommented to call the Java method


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "org.apache.commons.lang3.exception.NullArgumentException": "thrown when rhs is null",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, Number overload) ---
    return receiver_or_class.add(args[0])  # args[0] should be a Complex instance


def oracle_add(receiver_or_class, *args, **kwargs):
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
        # if et == "org.apache.commons.lang3.exception.NullArgumentException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if either complex number has NaN in real or imaginary parts
    if (args[0].getReal() != args[0].getReal() or args[0].getImaginary() != args[0].getImaginary() or
        receiver_or_class.getReal() != receiver_or_class.getReal() or receiver_or_class.getImaginary() != receiver_or_class.getImaginary()):
        return "FAILING", "One of the complex numbers has NaN in either part", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # No additional pass checks needed; absence of exceptions and NaN checks imply expected behavior.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================