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
    if pre_output is not None and not isinstance(pre_output, (pycompat.PathLike, str, utils.WritableStream)):
        return (
            "FAILING",
            "Output must be None, a path-like object, or a writable stream",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    # Check if the returned write function behaves correctly for different output types
    if isinstance(pre_output, (pycompat.PathLike, str)):
        # Simulate writing to the file to check if it works correctly
        try:
            write_function = ret
            write_function("test")
            # If we reach here, it means the function did not raise an error
        except Exception as e:
            return (
                "FAILING",
                "Write function raised an exception when writing to a file",
                {"exception": repr(e), "args": args, "kwargs": kwargs},
            )

    elif pre_output is None:
        # Check if the returned function writes to stderr correctly
        write_function = ret
        try:
            write_function("test")
            # If we reach here, it means the function did not raise an error
        except Exception as e:
            return (
                "FAILING",
                "Write function raised an exception when writing to stderr",
                {"exception": repr(e), "args": args, "kwargs": kwargs},
            )

    elif isinstance(pre_output, utils.WritableStream):
        # Check if the returned function writes to the writable stream correctly
        write_function = ret
        try:
            write_function("test")
            # If we reach here, it means the function did not raise an error
        except Exception as e:
            return (
                "FAILING",
                "Write function raised an exception when writing to a writable stream",
                {"exception": repr(e), "args": args, "kwargs": kwargs},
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