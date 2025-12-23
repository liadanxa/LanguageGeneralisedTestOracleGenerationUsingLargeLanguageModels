# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations

import sys
from typing import Any, Callable, Dict, Tuple
import pycompat  # Assuming this is a valid import in the context of PySnooper
import utils  # Assuming this is a valid import in the context of PySnooper

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    NameError: "Attempted to use an undefined variable (output_path) in file opening logic",
}

# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from pysnooper import get_write_function
    return get_write_function(*args, **kwargs)

def oracle_get_write_function(*args, **kwargs) -> Tuple[str, str, Dict[str, Any]]:
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_output = args[0] if args else None

    try:
        ret = CALL_MUT(*args, **kwargs)

    except Exception as e:
        etype = type(e)
        ename = etype.__name__
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if etype in FAIL_EXCEPTIONS:
            if isinstance(pre_output, str) and pre_output == "output_path":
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
    if isinstance(pre_output, str):
        # Check if the output is a valid path or None
        if pre_output == "output_path":
            return (
                "FAILING",
                "The output path is incorrectly referenced as 'output_path' instead of 'output'",
                {"ret": repr(ret), "args": args, "kwargs": kwargs},
            )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    if not callable(ret):
        return (
            "FAILING",
            "The returned write function is not callable",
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