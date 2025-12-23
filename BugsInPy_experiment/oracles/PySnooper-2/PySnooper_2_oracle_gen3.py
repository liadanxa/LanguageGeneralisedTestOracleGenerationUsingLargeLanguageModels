# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations

import threading
from typing import Any, Tuple

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    TypeError: "TypeError due to unpacking issues with custom_repr when a single tuple is provided",
}


# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from pysnooper import Tracer
    return Tracer(*args, **kwargs)


def oracle___init__(self, *args, **kwargs):
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_depth = kwargs.get('depth', 1)

    try:
        ret = CALL_MUT(*args, **kwargs)

    except Exception as e:
        etype = type(e)
        ename = etype.__name__
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if etype in FAIL_EXCEPTIONS:
            if 'custom_repr' in kwargs and isinstance(kwargs['custom_repr'], tuple) and len(kwargs['custom_repr']) == 1:
                return (
                    "FAILING",
                    f"{ename}: {FAIL_EXCEPTIONS[etype]}",
                    {"exception": ename, "args": args, "kwargs": kwargs},
                )

        return (
            "UNDEFINED",
            f"{ename}: {msg}",
            {"exception": ename, "args": args, "kwargs": kwargs},
        )

    # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
    # Express the bug’s conditions as simple if/elif checks on ret / args / state.
    # Check if the instance variables are set correctly after initialization.
    if not hasattr(ret, '_write'):
        return (
            "FAILING",
            "Tracer instance did not initialize _write attribute correctly",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    if not hasattr(ret, 'watch'):
        return (
            "FAILING",
            "Tracer instance did not initialize watch attribute correctly",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    if pre_depth < 1 and ret.depth < 1:
        return (
            "FAILING",
            "Tracer instance depth must be at least 1",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    if not isinstance(ret.depth, int) or ret.depth < 1:
        return (
            "UNDEFINED",
            "Depth must be an integer and at least 1",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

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