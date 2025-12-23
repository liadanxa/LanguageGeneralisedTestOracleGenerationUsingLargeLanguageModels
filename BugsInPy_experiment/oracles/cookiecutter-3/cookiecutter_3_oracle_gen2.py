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

def oracle_read_user_choice(var_name: str, options: list) -> Tuple[str, str, Dict[str, Any]]:
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_options = options

    try:
        ret = CALL_MUT(var_name, options)

    except Exception as e:
        etype = type(e)
        ename = etype.__name__
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        if etype in FAIL_EXCEPTIONS:
            return (
                "FAILING",
                f"{ename}: {FAIL_EXCEPTIONS[etype]}",
                {"exception": ename, "args": (var_name, options)},
            )
        return (
            "UNDEFINED",
            f"{ename}: {msg}",
            {"exception": ename, "args": (var_name, options)},
        )

    # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
    # Express the bug’s conditions as simple if/elif checks on ret / args / state.
    if not isinstance(pre_options, list):
        return (
            "FAILING",
            "Expected options to be a list",
            {"ret": repr(ret), "var_name": var_name, "options": pre_options},
        )

    if not pre_options:
        return (
            "FAILING",
            "Options list should not be empty",
            {"ret": repr(ret), "var_name": var_name, "options": pre_options},
        )

    # Check if the returned choice is in the options
    if ret not in pre_options:
        return (
            "FAILING",
            "Returned choice is not in the provided options",
            {"ret": repr(ret), "var_name": var_name, "options": pre_options},
        )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # None required here; if we could validate, mismatch would have FAILED above.

    # Default: behaved as expected
    return "PASSING", "OK", {"ret": repr(ret), "var_name": var_name, "options": pre_options}

# ==============================================================================
# -------- HOW TO INSTRUCT THE LLM --------
# - Fill ONLY: FAIL_EXCEPTIONS (if any), CALL_MUT (one line), and the IF blocks in the oracle.
# - Use fully-qualified Python exception names in FAIL_EXCEPTIONS.
# - If the bug is exception-driven AND only for certain inputs, gate the failure by arg predicates.
# - If the bug is value/state-driven, add those checks in the FAILING rules after the try.
# - Keep the return shape exactly: (verdict, message, details).
# - Do NOT raise exceptions from the oracle itself.