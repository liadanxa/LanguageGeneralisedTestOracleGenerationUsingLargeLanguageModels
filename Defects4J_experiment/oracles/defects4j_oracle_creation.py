import os
import json
import re
import ast
from typing import Any, List, Tuple, Optional
from openai import OpenAI

# ===== LLM config =====
API_KEY = ""
MODEL   = "gpt-4o-mini"   # keep or upgrade as you like

# Path to working Chart-5 oracle (the exemplar)
EXEMPLAR_CODE_PATH = r"d4j_exemplar_cache\exemplar_oracle.py"
EXEMPLAR_USER_PROMPT_PATH = r"d4j_exemplar_cache\exemplar_user_prompt.txt"

def read_text(path: str) -> Optional[str]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return None

def prompt_llm(api_key: str,
               model: str,
               system_prompt: str,
               user_prompt: str,
               exemplar_code: str,
               exemplar_user_prompt: str) -> str:
    """
    Sends 1-shot example by inserting exemplar as 'assistant' message.
    """
    client = OpenAI(api_key=api_key)

    messages = []

    messages.append({"role": "system", "content": system_prompt})

    messages.append({"role": "user", "content": exemplar_user_prompt})

    messages.append({"role": "assistant", "content": f"```python\n{exemplar_code}\n```"})

    messages.append({"role": "user", "content": user_prompt})

    completion = client.chat.completions.create(model=model, messages=messages, temperature=0)
    return completion.choices[0].message.content

# ===== Code extraction helpers =====

def extract_all_code_blocks(text: str):
    pattern = r"```(\w*)\s*\n(.*?)```"
    matches = re.findall(pattern, text, re.DOTALL)
    return [(lang.lower() or "plain", code.strip()) for lang, code in matches]

def is_valid_python(code: str) -> bool:
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False

def save_code_to_file(code: str, directory: str, filename: str) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(code)
    return path

# ===== Main pipeline =====

def main():
    if not API_KEY:
        raise SystemExit("Set OPENAI_API_KEY in your environment.")

    # Load prepared prompts from defects4j_llm_prompts4.json
    with open("defects4j_llm_prompts.json", encoding="utf-8") as f:
        entries: Any = json.load(f)

    # Load 1-shot exemplar once
    exemplar_code = read_text(EXEMPLAR_CODE_PATH)
    ex_usr_p = read_text(EXEMPLAR_USER_PROMPT_PATH)

    output_dir = "oracles_d4j_oneshot_4"
    for entry in entries:
        proj = entry["project_name"]
        bug  = entry["bug_id"]
        sys_p = entry["system_prompt"]
        usr_p = entry["user_prompt"]

        print(f"→ Generating oracle for {proj} bug {bug}…")
        llm_reply = prompt_llm(api_key=API_KEY, model=MODEL, system_prompt=sys_p, user_prompt=usr_p, exemplar_code=exemplar_code, exemplar_user_prompt=ex_usr_p)

        saved_any = False
        for lang, code in extract_all_code_blocks(llm_reply):
            if lang == "python" and is_valid_python(code):
                filename = f"{proj}_{bug}_oracle.py"
                saved = save_code_to_file(code, output_dir, filename)
                print(f"   ✔ Saved oracle to {saved}")
                saved_any = True
                break
        if not saved_any:
            print(f"   ⚠️  No valid Python code block found for {proj} {bug}")

if __name__ == "__main__":
    main()
