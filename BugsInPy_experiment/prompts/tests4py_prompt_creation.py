import os
import json
import re
from collections import defaultdict
from string import Template
from typing import Any

# === Prompt Templates ===

SYSTEM_TMPL = """[TASK]
You are a software testing engineer.
Your task is to generate a Python test oracle for the method-under-test (MuT) described in the prompt.
. The oracle must follow the provided micro-skeleton: it calls the MuT once, then returns exactly one of:
- TestResult.FAILING
- TestResult.PASSING
- TestResult.UNDEFINED

Use the provided documentation and method source code to reason about what constitutes correct behaviour. Use the provided bug report to aid in determining what incorrect behaviour may look like.
Treat any values shown in the bug report as illustrative only. Use the structure to generate the oracle in a standardised format. The oracle should be able to classify any range of inputs as PASSING, FAILING, or UNDEFINED. 
Derive a general predicate for the bug signature from the report/spec and compute it from the inputs at runtime.

[WHAT “FAILING / UNDEFINED / PASSING” MEAN]
- FAILING: The bug report’s conditions for a failure are observed (by exception type for specific inputs, or by value/state conditions). This is a **bug-signature**.
- UNDEFINED: An unexpected Python exception occurred (not listed as a bug-signature), or required pass checks cannot be confirmed.
- PASSING: No failure condition triggered and no unexpected exception.

[STYLE & SCOPE]
- Keep the oracle lean. Only fill the marked “LLM-FILL” spots in the skeleton.
- Use **fully qualified** exception names.
"""


USER_TMPL = Template("""Generate a Python test oracle for the method-under-test (MuT) described in the prompt, taken from the '$method_under_test' method from the '$class_under_test' module in the Python '$project_name' package library.
[STRUCTURE]
```python
# === PYTHON ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) ==========
# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
   # ValueError: "bug-specific error condition",
   # KeyError: "wrong key path triggered by bug",
}

# LLM-FILL (ONE line): actually call the Python function-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(*args, **kwargs) -> Any:
   # Example A: module-level function
   # from <package.module> import <MUT_NAME>
   # return <MUT_NAME>(*args, **kwargs)

   # Example B: bound method on an object passed as first arg
   # obj = args[0]
   # real_args = args[1:]
   # return obj.<MUT_NAME>(*real_args, **kwargs)

   raise NotImplementedError("LLM: implement the single call to the MuT here")

def oracle_<MUT_NAME>(*args, **kwargs):
   '''
   Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
   Keep this signature and the overall structure unchanged.
   '''

   # (optional) LLM-FILL:
   # Read any PRE-STATE you care about from args or global state *before* the call.
   # For example, length of a list, file existence, environment flags, etc.
   # pre_len = len(args[0]) if args else None

   try:
       ret = CALL_MUT(*args, **kwargs)

   except Exception as e:
       etype = type(e)

       # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
       # For example:
       # if etype is ValueError and <COND on args/kwargs>:
       #     return "FAILING", "bug-signature exception for these args", { "exception": repr(e), "args": args, "kwargs": kwargs }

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

   # (optional) LLM-FILL: tiny post-state reads for side-effect rules
   # For example,
   # post_len = len(args[0]) if args else None

   # --------------- LLM-FILL: FAILING rules (no-exception path) ---------------
   # Express the bug’s conditions as simple if/elif checks on ret / args / state.
   # Example shape:
   # if <COND_1 involving ret/args/kwargs/pre/post-state>:
   #     return "FAILING", "why this indicates the bug", {
   #         "ret": repr(ret),
   #         "args": args,
   #         "kwargs": kwargs,
   #     }
   #
   # elif <COND_2>:
   #     return "FAILING", "another bug reason", {
   #         "ret": repr(ret),
   #         "args": args,
   #         "kwargs": kwargs,
   #     }

   # --------------- (optional) LLM-FILL: explicit PASS checks -----------------
   # If you need explicit confirmations (else default PASSING), require them here:
   # Example shape:
   # if not (<PASS_COND_1> and <PASS_COND_2>):
   #     return "UNDEFINED", "pass requirements not fully met", {
   #         "ret": repr(ret),
   #         "args": args,
   #         "kwargs": kwargs,
   #     }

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
´´´

[DOCUMENTATION]

METHOD DOCUMENTATION:
$method_doc

CLASS / FILE DOCUMENTATION:
$module_doc

HELPER METHOD(S) DOCUMENTATION:
$helper_doc

[BUG REPORT]
$bug_report

[METHOD UNDER TEST]
```python
$method_source
```

[FINAL INSTRUCTION]
Generate the Python-based test oracle for the Method Under Test, following the structure provided and using the documentation and source code for guidance. Do NOT hard-code any numeric values or specific parameters. Your oracle should accept **any** valid input, compute the expected bounds on the fly, and only then decide PASSING, FAILING or UNDEFINED.
""")



def normalize_method_name(snippet: str) -> str:
    """
    From the snippet's first line, strip modifiers and braces to get a concise name+signature.
    """
    first = snippet.strip().splitlines()[0]
    # remove common Java modifiers
    no_mod = re.sub(r'^(public|protected|private|static|final|synchronized)\s+', '', first)
    # remove trailing brace
    no_brace = no_mod.rstrip().rstrip('{').strip()
    return no_brace

def main():
    # Load the enriched docs JSON
    with open("tests4py_artefacts.json", encoding="utf-8") as f:
        entries = json.load(f)

    prompts = []
    for entry in entries:
        proj = entry["project_name"]
        bug = entry["bug_id"]
        snippet = entry["method_snippet"]
        method_name = normalize_method_name(snippet)

        # Build a small block of helper‐method docs (if any)
        helper_docs = entry.get("helper_doc", {})
        helper_block = ""
        for hname, hdoc in helper_docs.items():
            helper_block += f"/**\n{hdoc.strip()}\n*/\n\n"

        # Fill in system prompt (TASK)
        system_prompt = SYSTEM_TMPL.format(
            method_under_test=method_name,
            project_name=proj
        )

        # Fill in user prompt (STRUCTURE + docs + code)
        user_prompt = USER_TMPL.safe_substitute(
            method_under_test=entry["method_under_test"],
            module_under_test=entry["class_under_test"],
            project_name=proj,
            class_javadoc=entry["module_doc"],
            method_javadoc=entry["method_doc"],
            helper_methods=helper_block,
            bug_report = entry["bug_report"],
            method_source=snippet
        )

        prompts.append({
            "project_name": proj,
            "bug_id": bug,
            "method_under_test": entry["method_under_test"],
            "system_prompt": system_prompt,
            "user_prompt": user_prompt
        })

    groups = defaultdict(list)
    for idx, p in enumerate(prompts):
        groups[(p["project_name"], p["bug_id"])].append(idx)

    for (proj, bug), idxs in groups.items():
        if len(idxs) > 1:
            for i, entry_idx in enumerate(idxs):
                suffix = chr(ord('a') + i)
                prompts[entry_idx]["bug_id"] = f"{bug}{suffix}"

    # Write prompts to JSON
    with open(r"BugsInPy_experiment/prompts/tests4py_llm_prompts.json", "w", encoding="utf-8") as out:
        json.dump(prompts, out, indent=2)

    print(f"Built {len(prompts)} prompts → tests4py_llm_prompts.json")

if __name__ == "__main__":
    main()