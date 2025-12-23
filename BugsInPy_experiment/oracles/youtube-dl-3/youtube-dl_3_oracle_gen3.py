# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations

import re
from typing import Any, Dict, Tuple

# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    AssertionError: "Input is not of type compat_str",
    ValueError: "Invalid HTML entity encountered during transformation",
}


# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from youtube_dl.utils import unescapeHTML
    return unescapeHTML(*args, **kwargs)


def oracle_unescapeHTML(*args, **kwargs):
    ''' Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}. Keep this signature and the overall structure unchanged. '''

    # (optional) LLM-FILL: Read any PRE-STATE you care about from args or global state *before* the call.
    pre_input = args[0] if args else None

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
    if pre_input is not None and not isinstance(pre_input, str):
        return (
            "FAILING",
            "Input is not a string, which is required for unescaping HTML",
            {"ret": repr(ret), "input": pre_input, "args": args, "kwargs": kwargs},
        )

    # Check if the output is as expected for known HTML entities
    if isinstance(pre_input, str):
        # Example check for common HTML entities
        expected_output = pre_input.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        if ret != expected_output:
            return (
                "FAILING",
                "Output does not match expected unescaped string",
                {
                    "ret": repr(ret),
                    "expected": expected_output,
                    "input": pre_input,
                    "args": args,
                    "kwargs": kwargs,
                },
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