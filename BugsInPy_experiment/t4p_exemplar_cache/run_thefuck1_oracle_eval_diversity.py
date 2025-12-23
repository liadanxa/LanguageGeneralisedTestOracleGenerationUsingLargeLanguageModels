from __future__ import annotations

import argparse
import ast
import csv
import importlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Tuple

@dataclass
class Case:
    test_name: str
    label: str              # "FAILING" for TestsFailing, "PASSING" for TestsPassing
    expected: str           # expected string in assertEqual(...)
    command_args: List[Any] # args used to construct Command(...)


def load_oracle(spec: str) -> Callable[..., Tuple[str, str, Dict[str, Any]]]:
    """
    spec format: "module:function"
    Example: "thefuck_1_oracle:oracle_get_new_command"
    """
    if ":" not in spec:
        raise ValueError(f"--oracle must be in 'module:function' format, got: {spec}")
    mod_name, fn_name = spec.split(":", 1)
    mod = importlib.import_module(mod_name)
    fn = getattr(mod, fn_name, None)
    if fn is None or not callable(fn):
        raise ValueError(f"Oracle function not found/callable: {spec}")
    return fn


def _is_assert_equal(call: ast.Call) -> bool:
    return (
        isinstance(call.func, ast.Attribute)
        and call.func.attr == "assertEqual"
        and len(call.args) == 2
    )


def _extract_case_from_test(fn: ast.FunctionDef, label: str) -> Case | None:
    """
    Extract from:
      self.assertEqual('<expected>', get_new_command(Command(<...>)))
    """
    # Find the first expression-call in the body
    call_exprs = [
        stmt.value
        for stmt in fn.body
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call)
    ]
    if not call_exprs:
        return None

    call = call_exprs[0]
    if not _is_assert_equal(call):
        return None

    expected = ast.literal_eval(call.args[0])

    rhs = call.args[1]  # get_new_command(Command(...))
    if not (isinstance(rhs, ast.Call) and len(rhs.args) == 1):
        return None

    inner = rhs.args[0]  # Command(...)
    if not (isinstance(inner, ast.Call) and getattr(inner.func, "id", None) == "Command"):
        return None

    command_args = [ast.literal_eval(a) for a in inner.args]

    return Case(
        test_name=fn.name,
        label=label,
        expected=expected,
        command_args=command_args,
    )


def load_cases(diversity_path: Path) -> List[Case]:
    """
    Parse tests4py_unittests_diversity.py.

    Class-level ground truth:
      - TestsFailing -> label "FAILING"
      - TestsPassing -> label "PASSING"
    """
    src = diversity_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(diversity_path))

    cases: List[Case] = []

    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue

        if node.name == "TestsFailing":
            label = "FAILING"
        elif node.name == "TestsPassing":
            label = "PASSING"
        else:
            continue

        for fn in node.body:
            if not isinstance(fn, ast.FunctionDef):
                continue
            if not fn.name.startswith("test_"):
                continue

            c = _extract_case_from_test(fn, label)
            if c is not None:
                cases.append(c)

    if not cases:
        raise RuntimeError(f"No cases extracted from {diversity_path}. Structure changed?")
    return cases


def safe_call_oracle(oracle_fn: Callable, command_obj: Any) -> Tuple[str, str, Dict[str, Any]]:
    """
    Oracle should not raise. If it does, convert to UNDEFINED.
    """
    try:
        res = oracle_fn(command_obj)
    except Exception as e:
        etype = type(e)
        return (
            "UNDEFINED",
            f"{etype.__module__}.{etype.__name__}: {str(e)}",
            {"exception": repr(e)},
        )

    if not (isinstance(res, tuple) and len(res) == 3):
        return (
            "UNDEFINED",
            "Oracle returned non-(verdict,message,details) tuple",
            {"ret": repr(res)},
        )

    verdict, msg, details = res
    if verdict not in {"PASSING", "FAILING", "UNDEFINED"}:
        return (
            "UNDEFINED",
            f"Oracle returned invalid verdict: {verdict!r}",
            {"ret": repr(res)},
        )
    if not isinstance(details, dict):
        details = {"details": repr(details)}

    return verdict, msg, details


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--tests",
        default="tests4py_unittests_diversity.py",
        help="Path to diversity unittest file",
    )
    ap.add_argument(
        "--oracle",
        required=True,
        help="Oracle entrypoint in module:function format",
    )
    ap.add_argument(
        "--out",
        default="thefuck1_oracle_results_diversity.csv",
        help="Output CSV path",
    )
    args = ap.parse_args()

    tests_path = Path(args.tests).resolve()
    oracle_fn = load_oracle(args.oracle)

    # Import Command from installed/checked-out thefuck
    from thefuck.types import Command  # type: ignore

    cases = load_cases(tests_path)

    rows = []
    correct = 0
    undefined = 0

    for c in cases:
        cmd = Command(*c.command_args)
        verdict, msg, details = safe_call_oracle(oracle_fn, cmd)

        if verdict == "UNDEFINED":
            undefined += 1
        if verdict == c.label:
            correct += 1

        rows.append({
            "test_name": c.test_name,
            "ground_truth": c.label,
            "oracle_verdict": verdict,
            "oracle_message": msg,
            "expected": c.expected,
            "command_args": repr(c.command_args),
        })

    out_path = Path(args.out).resolve()
    with out_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    total = len(cases)
    print(f"Wrote: {out_path}")
    print(f"Total tests:            {total}")
    print(f"Correct labels:         {correct}")
    print(f"UNDEFINED verdicts:     {undefined}")
    print(f"Accuracy (UNDEFINED incorrect): {correct / total:.3f}")

    # Print up to 10 misclassifications for quick inspection
    shown = 0
    for r in rows:
        if r["oracle_verdict"] != r["ground_truth"] and shown < 10:
            print(f"- {r['test_name']}: expected {r['ground_truth']}, got {r['oracle_verdict']} | {r['oracle_message']}")
            shown += 1


if __name__ == "__main__":
    main()
