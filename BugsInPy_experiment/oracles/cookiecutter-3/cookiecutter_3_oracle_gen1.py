# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations
from collections import OrderedDict
from typing import Any, Dict, Tuple
import click

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    TypeError: "Options provided are not a list",
    ValueError: "Options list is empty",
}

# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from cookiecutter.prompt import read_user_choice
    return read_user_choice(*args, **kwargs)

def oracle_read_user_choice(*args, **kwargs) -> Tuple[str, str, Dict[str, Any]]:
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_var_name = args[0] if args else None
    pre_options = args[1] if len(args) > 1 else None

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
                {"exception": ename, "args": args, "kwargs": kwargs},
            )
        return (
            "UNDEFINED",
            f"{ename}: {msg}",
            {"exception": ename, "args": args, "kwargs": kwargs},
        )

    # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
    # Express the bug’s conditions as simple if/elif checks on ret / args / state.
    if not isinstance(pre_options, list):
        return (
            "FAILING",
            "Expected options to be a list",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )
    
    if len(pre_options) == 0:
        return (
            "FAILING",
            "Options list should not be empty",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    # Check if the returned choice is in the options
    if ret not in pre_options:
        return (
            "FAILING",
            "Returned choice is not in the provided options",
            {"ret": repr(ret), "args": args, "kwargs": kwargs},
        )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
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