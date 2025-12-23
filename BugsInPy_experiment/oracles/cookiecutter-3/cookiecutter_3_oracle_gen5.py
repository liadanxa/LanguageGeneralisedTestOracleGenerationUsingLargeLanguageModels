# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations
from collections import OrderedDict
from typing import Any, Dict, Tuple
import click

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    TypeError: "Expected options to be a list, but received a different type",
    ValueError: "Options list is empty, which is not allowed",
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
    # Check if the prompt shows redundant choices
    if isinstance(pre_options, list) and len(pre_options) > 0:
        # Check if the prompt correctly reflects the choices
        expected_choices = [str(i + 1) for i in range(len(pre_options))]
        if not all(choice in expected_choices for choice in ret):
            return (
                "FAILING",
                "Returned choice does not match expected choices",
                {"ret": repr(ret), "expected_choices": expected_choices, "args": args, "kwargs": kwargs},
            )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    if not isinstance(pre_var_name, str) or not isinstance(pre_options, list):
        return (
            "UNDEFINED",
            "Invalid input types: var_name must be str and options must be list",
            {"args": args, "kwargs": kwargs},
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