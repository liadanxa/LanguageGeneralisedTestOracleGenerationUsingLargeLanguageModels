import os
import json
import re
from collections import defaultdict
from string import Template
from typing import Any

# === Prompt Templates ===

SYSTEM_TMPL = """[TASK]
You are a software testing engineer.
Your task is to generate a Python JPype-based-based test oracle for the method-under-test (MuT) described in the prompt.
. The oracle must follow the provided micro-skeleton: it calls the MuT once, then returns exactly one of:
- TestResult.FAILING
- TestResult.PASSING
- TestResult.UNDEFINED

Use the provided documentation and method source code to reason about what constitutes correct behaviour. Use the provided bug report to aid in determining what incorrect behaviour may look like.
Treat any values shown in the bug report as illustrative only. Use the structure to generate the oracle in a standardised format. The oracle should be able to classify any range of inputs as PASSING, FAILING, or UNDEFINED. 
Derive a general predicate for the bug signature from the report/spec and compute it from the inputs at runtime.

[WHAT “FAILING / UNDEFINED / PASSING” MEAN]
- FAILING: The bug report’s conditions for a failure are observed (by exception type for specific inputs, or by value/state conditions). This is a **bug-signature**.
- UNDEFINED: An unexpected Java exception occurred (not listed as a bug-signature), or required pass checks cannot be confirmed.
- PASSING: No failure condition triggered and no unexpected exception.

[STYLE & SCOPE]
- Keep the oracle lean. Only fill the marked “LLM-FILL” spots in the skeleton.
- Use **fully qualified** exception names.
- Choose the right overload with either `jpype.types` primitives (e.g., `JDouble`) or `JClass+JObject` casts to `java.lang.Number`.
- Do not re-implement Java helpers; if needed, call them via the same JPype mechanism.
"""


USER_TMPL = Template("""Generate a Python JPype-based-based test oracle for the method-under-test (MuT) described in the prompt, taken from the '$method_under_test' method from the '$class_under_test' in the Java '$project_name' library.
[STRUCTURE]
```python
# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================
import jpype
# from jpype.types import JDouble, JInt, JLong  # uncomment if you need primitives
# from jpype import JClass, JObject             # uncomment if you need Number casting


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    # "java.lang.IndexOutOfBoundsException": "thrown under buggy path",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    # return receiver_or_class.<MUT_NAME>(JDouble(args[0]), JDouble(args[1]))


    # --- EXAMPLE B (instance, Number,Number overload) ---
    # Number = JClass("java.lang.Number"); Double = JClass("java.lang.Double")
    # nx = JObject(Double(float(args[0])), Number)
    # ny = JObject(Double(float(args[1])), Number)
    # return receiver_or_class.<MUT_NAME>(nx, ny)


    # --- EXAMPLE C (static method) ---
    # from <PKG.FQN> import <ClassName>
    # return ClassName.<MUT_NAME>(*args, **kwargs)


    raise NotImplementedError("LLM: implement the single call to the MuT here")


def oracle_<MUT_NAME>(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.NumberFormatException" and <COND on args>:
        #     return "FAILING", "bug-signature exception for these args", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Express the bug’s conditions as simple if/elif checks on ret/args/state.
    # if <COND_1 on ret or receiver_or_class or args>:
    #     return "FAILING", "why this indicates the bug", {"ret": str(ret), "args": args}
    # elif <COND_2>:
    #     return "FAILING", "another bug reason", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # if not (<PASS_COND_1> and <PASS_COND_2>):
    #     return "UNDEFINED", "pass requirement not met", {"ret": str(ret), "args": args}


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
# ==============================================================================


# -------- HOW TO INSTRUCT THE LLM --------
# - Fill ONLY: FAIL_EXCEPTIONS (if any), CALL_MUT (one line), and the IF blocks in the oracle.
# - Use fully-qualified Java exception names in FAIL_EXCEPTIONS.
# - If the bug is exception-driven AND only for certain inputs, gate the failure by arg predicates.
# - If the bug is value/state-driven, add those checks in the FAILING rules after the try.
# - Keep the return shape exactly: (verdict, message, details).
# - For overloads:
#   * Use jpype.types (e.g., JDouble) to pick primitive signatures like (double,double), OR
#   * Use JClass + JObject to cast to java.lang.Number to pick (Number,Number).
```


[DOCUMENTATION]
CLASS DOCUMENTATION:
$class_javadoc


METHOD DOCUMENTATION:
$method_javadoc


HELPER METHOD(S) DOCUMENTATION:
$helper_methods


[BUG REPORT]
$bug_report


[METHOD UNDER TEST]
```java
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
    with open("Defects4J_experiment/artefacts/defects4j_artefacts.json", encoding="utf-8") as f:
        entries = json.load(f)

    prompts = []
    for entry in entries:
        proj = entry["project_name"]
        bug = entry["bug_id"]
        snippet = entry["method_snippet"]
        method_name = normalize_method_name(snippet)

        # Build a small block of helper‐method Javadoc (if any)
        helper_docs = entry.get("helper_javadoc", {})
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
            class_under_test=entry["class_under_test"],
            project_name=proj,
            class_javadoc=entry["class_javadoc"],
            method_javadoc=entry["method_javadoc"],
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
    with open("defects4j_llm_prompts.json", "w", encoding="utf-8") as out:
        json.dump(prompts, out, indent=2)

    print(f"Built {len(prompts)} prompts → defects4j_llm_prompts.json")

if __name__ == "__main__":
    main()

