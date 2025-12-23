```python
# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
from __future__ import annotations

import re
from typing import Any, Dict, Tuple

try:
    # Available in the real project; keep optional for “dummy” exemplar robustness.
    from thefuck.types import Command
except Exception:  # pragma: no cover
    Command = None  # type: ignore


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    # Bug signature: old regexes return [] for certain pip outputs, then [0] raises IndexError.
    IndexError: "Regex did not match pip output; empty match list indexed at [0] while extracting tokens",
}


# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
    # Example A: module-level function
    from thefuck.rules.pip_unknown_command import get_new_command
    return get_new_command(*args, **kwargs)


def oracle_get_new_command(*args, **kwargs):
    """
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    """

    # (optional) LLM-FILL:
    # Read any PRE-STATE you care about from args or global state *before* the call.
    # For this MuT, we care about command.script and command.output (pip error text).
    cmd_obj = None
    if args:
        cmd_obj = args[0]

    # Allow a convenient “dummy exemplar” calling convention:
    # oracle_get_new_command(script: str, output: str) -> internally build Command(script, output)
    if Command is not None:
        if cmd_obj is not None and isinstance(cmd_obj, Command):
            pass
        elif len(args) >= 2 and isinstance(args[0], str) and isinstance(args[1], str):
            cmd_obj = Command(args[0], args[1])
            args = (cmd_obj,) + args[2:]
        elif "command" in kwargs and isinstance(kwargs["command"], Command):
            cmd_obj = kwargs["command"]
        else:
            return (
                "UNDEFINED",
                "Invalid arguments: expected Command or (script:str, output:str)",
                {"args": args, "kwargs": kwargs},
            )

    pre_script = getattr(cmd_obj, "script", None)
    pre_output = getattr(cmd_obj, "output", None)

    try:
        ret = CALL_MUT(*args, **kwargs)

    except Exception as e:
        etype = type(e)
        ename = etype.__name__
        msg = str(e)

        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # Here: treat IndexError as FAILING only when the output *looks like* pip’s
        # “unknown command / maybe you meant” message (i.e., the regex SHOULD have matched).
        if etype in FAIL_EXCEPTIONS:
            if isinstance(pre_output, str) and ("ERROR: unknown command" in pre_output) and (
                "maybe you meant" in pre_output
            ):
                return (
                    "FAILING",
                    f"{ename}: {FAIL_EXCEPTIONS[etype]}",
                    {
                        "exception": repr(e),
                        "script": pre_script,
                        "output": pre_output,
                        "args": args,
                        "kwargs": kwargs,
                    },
                )

        return (
            "UNDEFINED",
            f"{ename}: {msg}",
            {"exception": repr(e), "args": args, "kwargs": kwargs},
        )

    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # (none needed; function returns a corrected command string)

    # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
    # Express the bug’s conditions as simple if/elif checks on ret / args / state.
    #
    # Spec (derived from issue + intended rule behavior):
    # - Parse broken token from:  ERROR: unknown command "…"
    # - Parse suggested token from: maybe you meant "…"
    # - Return script with broken token replaced by suggested token (first relevant occurrence)
    if isinstance(pre_output, str) and ("ERROR: unknown command" in pre_output) and ("maybe you meant" in pre_output):
        m_broken = re.search(r'ERROR:\s+unknown command\s+"([^"]+)"', pre_output)
        m_new = re.search(r'maybe you meant\s+"([^"]+)"', pre_output)

        if not (m_broken and m_new):
            # The output claims the structure exists, but we cannot parse it robustly.
            return (
                "UNDEFINED",
                "Could not parse tokens from pip output; cannot validate behavior",
                {"ret": repr(ret), "script": pre_script, "output": pre_output},
            )

        broken_cmd = m_broken.group(1)
        new_cmd = m_new.group(1)

        # Minimal, specification-driven replacement (avoids depending on helper correctness).
        expected = pre_script
        if isinstance(expected, str):
            # Try “end-argument” replacement first (mirrors helper intent).
            end_pat = re.compile(rf"(\s|^){re.escape(broken_cmd)}$")
            expected2 = end_pat.sub(rf"\1{new_cmd}", expected, count=1)
            if expected2 == expected:
                # Otherwise replace first space-delimited exact argument occurrence.
                parts = expected.split(" ")
                for i, p in enumerate(parts):
                    if p == broken_cmd:
                        parts[i] = new_cmd
                        expected2 = " ".join(parts)
                        break
            expected = expected2

        if ret != expected:
            return (
                "FAILING",
                "Returned corrected command does not match pip output-derived suggestion",
                {
                    "ret": repr(ret),
                    "expected": expected,
                    "broken_cmd": broken_cmd,
                    "new_cmd": new_cmd,
                    "script": pre_script,
                    "output": pre_output,
                },
            )

    # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
    # None required here; if we could validate, mismatch would have FAILED above.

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

```