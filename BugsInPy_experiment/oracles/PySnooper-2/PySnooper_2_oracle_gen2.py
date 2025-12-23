# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations

import threading
from typing import Any, Dict, Tuple

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    TypeError: "TypeError due to unpacking issues with custom_repr when a single tuple is provided",
}


# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from pysnooper import Tracer
    return Tracer.__init__(*args, **kwargs)


def oracle_init(*args, **kwargs):
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_custom_repr = kwargs.get('custom_repr', ())
    
    try:
        ret = CALL_MUT(*args, **kwargs)

    except Exception as e:
        etype = type(e)
        ename = etype.__name__
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if etype in FAIL_EXCEPTIONS:
            if isinstance(pre_custom_repr, tuple) and len(pre_custom_repr) == 1:
                return (
                    "FAILING",
                    f"{ename}: {FAIL_EXCEPTIONS[etype]}",
                    {"exception": repr(e), "args": args, "kwargs": kwargs},
                )

        return (
            "UNDEFINED",
            f"{ename}: {msg}",
            {"exception": repr(e), "args": args, "kwargs": kwargs},
        )

    # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
    # Express the bug’s conditions as simple if/elif checks on ret / args / state.
    # In this case, we are not expecting any specific return value from __init__.
    # Instead, we will check if the instance variables are set correctly.

    # Check if depth is set correctly
    depth = kwargs.get('depth', 1)
    if depth < 1:
        return (
            "FAILING",
            "Depth must be at least 1",
            {"args": args, "kwargs": kwargs},
        )

    # Check if custom_repr is a tuple of tuples
    custom_repr = kwargs.get('custom_repr', ())
    if isinstance(custom_repr, tuple) and len(custom_repr) == 1 and not isinstance(custom_repr[0], tuple):
        return (
            "FAILING",
            "custom_repr should be a tuple of tuples; provide an extra comma for single tuple",
            {"args": args, "kwargs": kwargs},
        )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # No explicit pass checks needed; if we could validate, mismatch would have FAILED above.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": repr(ret), "args": args, "kwargs": kwargs}


# ==============================================================================
# -------- HOW TO INSTRUCT THE LLM --------
# - Fill ONLY: FAIL_EXCEPTIONS (if any), CALL_MUT (one line), and the IF blocks in the oracle.
# - Use fully-qualified Python exception names in FAIL_EXCEPTIONS.
# - If the bug is exception-driven AND only for certain inputs, gate the failure by arg predicates.
# - If the bug is value/state-driven, add those checks in the FAILING rules after the try.
# - Keep the return shape exactly: (verdict, message, details).
# - Do NOT raise exceptions from the oracle itself.