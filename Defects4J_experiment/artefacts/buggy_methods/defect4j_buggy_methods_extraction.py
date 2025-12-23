import os
import json
import re

def normalize_ws(s: str) -> str:
    # collapse all whitespace (spaces, newlines, tabs) to single spaces
    return re.sub(r"\s+", " ", s).strip()

def extract_method_from_java(java_file_path: str, signature_pattern: str) -> str:
    """
    Locate and extract a Java method body even if its signature is split across lines.
    """
    sig_norm = normalize_ws(signature_pattern)
    with open(java_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 1) Try the easy case: signature all on one line
    for i, line in enumerate(lines):
        if sig_norm in normalize_ws(line):
            start_idx = i
            break
    else:
        # 2) Fallback: find the method name, then accumulate until '{'
        method_name = signature_pattern.split("(")[0].strip()
        start_idx = None
        for i, line in enumerate(lines):
            if method_name in line:
                # candidate start
                buf = [lines[i].strip()]
                j = i + 1
                while j < len(lines) and "{" not in lines[j]:
                    buf.append(lines[j].strip())
                    j += 1
                if j < len(lines):
                    buf.append(lines[j].strip())  # include the line with '{'
                full_sig = normalize_ws(" ".join(buf))
                if sig_norm in full_sig:
                    start_idx = i
                    break

    if start_idx is None:
        return None  # still not found

    # now extract the full method by brace‐counting
    method_lines = []
    brace_count = 0
    for line in lines[start_idx:]:
        method_lines.append(line.rstrip('\n'))
        brace_count += line.count('{')
        brace_count -= line.count('}')
        if brace_count == 0:
            break

    return "\n".join(method_lines)


def main():
    # Path to your JSON metadata
    json_path = 'extracted_evorepair_diffs.json'
    if not os.path.isfile(json_path):
        print(f"[ERROR] JSON file not found: {json_path}")
        return

    with open(json_path, 'r', encoding='utf-8') as fj:
        entries = json.load(fj)

    # Base directory of your buggy checkouts
    base_dir = r"Defects4J\buggy_checkouts"
    extracted = []

    for entry in entries:
        project = entry['project_name'].lower()
        bug_id = entry['bug_id']

        java_rel = entry['java_path'].lstrip('/').replace('/', os.sep)
        # ===== NEW: fix "dat"→"data" folder typo =====
        java_rel = java_rel.replace(f"{os.sep}dat{os.sep}", f"{os.sep}data{os.sep}")
        java_rel = java_rel.replace(f"{os.sep}jav{os.sep}", f"{os.sep}java{os.sep}")
        java_rel = java_rel.replace(f"{os.sep}jod{os.sep}", f"{os.sep}joda{os.sep}")
        # ==============================================
        checkout_dir = os.path.join(base_dir, f"{project}_{bug_id}_buggy")
        java_file = os.path.normpath(os.path.join(checkout_dir, java_rel))

        if not os.path.isfile(java_file):
            print(f"[!] Java file not found: {java_file}")
            continue

        methods_bodies = []
        for signature in entry['method_under_test']:
            body = extract_method_from_java(java_file, signature)
            if body:
                methods_bodies.append(body)
            else:
                # *** fallback to raw snippet so nothing is lost ***
                snippet = signature.rstrip()
                print(f"[i] Fallback snippet for {java_file}:\n{snippet}\n")
                methods_bodies.append(snippet)

        if methods_bodies:
            extracted.append({
                'project_name': entry['project_name'],
                'bug_id': bug_id,
                'java_path': entry['java_path'],
                'extracted_methods': methods_bodies
            })

    output_path = 'extracted_buggy_methods.json'
    with open(output_path, 'w', encoding='utf-8') as fout:
        json.dump(extracted, fout, indent=4)

    print(f"Extracted methods from {len(extracted)} entries; saved to {output_path}")


if __name__ == "__main__":
    main()


