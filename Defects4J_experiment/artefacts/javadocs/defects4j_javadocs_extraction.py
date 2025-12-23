import os
import json
import javalang
import re

def parse_signature(snippet: str):
    """
    From the first line of the snippet, extract (name, [simple param type names]).
    """
    first = snippet.strip().splitlines()[0]
    prefix, rest = first.split("(", 1)
    method_name = prefix.strip().split()[-1]
    params = rest.split(")", 1)[0].strip()
    if not params:
        return method_name, []
    parts = [p.strip() for p in params.split(",")]
    type_names = []
    for p in parts:
        p = p.replace("...", "")
        typ = p.rsplit(" ", 1)[0] if " " in p else p
        simple = re.split(r"[<\s]", typ)[0]
        type_names.append(simple)
    return method_name, type_names

def extract_docs(java_file_path: str, snippets: list):
    """
    Parse the Java file once, extract class Javadoc, then for each snippet
    find the matching MethodDeclaration to get its Javadoc.
    Returns (class_javadoc, {snippet: method_javadoc, ...}).
    """
    source = open(java_file_path, encoding='utf-8').read()
    tree = javalang.parse.parse(source)

    # Get class name from file path
    class_name = os.path.splitext(os.path.basename(java_file_path))[0]

    # Extract class Javadoc
    class_javadoc = ""
    for _, node in tree.filter(javalang.tree.ClassDeclaration):
        if node.name == class_name:
            class_javadoc = node.documentation or ""
            break

    # Extract method Javadocs
    method_javadocs = {}
    for snippet in snippets:
        name, param_types = parse_signature(snippet)
        for _, node in tree.filter(javalang.tree.MethodDeclaration):
            if node.name != name:
                continue
            if len(node.parameters) != len(param_types):
                continue
            # optional type-by-type match
            ok = True
            for p_node, p_sig in zip(node.parameters, param_types):
                if p_node.type.name != p_sig:
                    ok = False
                    break
            if not ok:
                continue
            method_javadocs[snippet] = node.documentation or ""
            break
        else:
            method_javadocs[snippet] = ""  # not found

    return class_javadoc, method_javadocs

def find_called_helpers(snippet: str, method_name: str) -> set[str]:
    """
    Scan the method-under-test snippet for any helper METHOD() invocations
    (excluding language keywords and the method itself).
    """
    # find all words followed by '('
    tokens = re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\(", snippet)
    exclude = {
        method_name,
        'if','for','while','switch','return','new','catch','else','throw','try'
    }
    return {t for t in tokens if t not in exclude}


def extract_helpers_javadoc(java_source: str, helper_names: set):
    """
    From java_source, return a dict mapping each helper name to its Javadoc (empty if none).
    """
    tree = javalang.parse.parse(java_source)
    docs = {}
    for _, node in tree.filter(javalang.tree.MethodDeclaration):
        if node.name in helper_names:
            docs[node.name] = (node.documentation or "").strip()
    return docs


def extract_docs(java_file_path: str, snippets: list):
    """
    Parse the Java file once, extract class Javadoc, then for each snippet
    find the matching MethodDeclaration to get its Javadoc.
    Returns (class_javadoc, method_javadocs_dict).
    """
    source = open(java_file_path, encoding='utf-8').read()
    tree = javalang.parse.parse(source)

    # Extract class Javadoc
    class_name = os.path.splitext(os.path.basename(java_file_path))[0]
    class_javadoc = ""
    for _, node in tree.filter(javalang.tree.ClassDeclaration):
        if node.name == class_name:
            class_javadoc = node.documentation or ""
            break

    # Extract method Javadocs
    method_javadocs = {}
    for snippet in snippets:
        name, param_types = parse_signature(snippet)
        for _, node in tree.filter(javalang.tree.MethodDeclaration):
            if node.name != name:
                continue
            if len(node.parameters) != len(param_types):
                continue
            ok = True
            for p_node, p_sig in zip(node.parameters, param_types):
                if p_node.type.name != p_sig:
                    ok = False
                    break
            if not ok:
                continue
            method_javadocs[snippet] = node.documentation or ""
            break
        else:
            method_javadocs[snippet] = ""

    return class_javadoc, method_javadocs

def main():
    with open("extracted_buggy_methods.json", encoding='utf-8') as f:
        entries = json.load(f)

    base = r"Defects4J\buggy_checkouts"
    enriched = []

    for entry in entries:
        proj = entry["project_name"].lower()
        bug  = entry["bug_id"]
        java_rel  = entry["java_path"].lstrip("/").replace("/", os.sep)
        java_rel = java_rel.replace(f"{os.sep}dat{os.sep}", f"{os.sep}data{os.sep}")
        java_rel = java_rel.replace(f"{os.sep}jav{os.sep}", f"{os.sep}java{os.sep}")
        java_rel = java_rel.replace(f"{os.sep}jod{os.sep}", f"{os.sep}joda{os.sep}")
        dir_ = os.path.join(base, f"{proj}_{bug}_buggy")
        java_file = os.path.normpath(os.path.join(dir_, java_rel))
        if not os.path.isfile(java_file):
            print(f"[!] Missing file: {java_file}")
            continue

        snippets = entry["extracted_methods"]
  # grab raw docs
        class_doc, method_docs = extract_docs(java_file, snippets)
  # also recover the class name
        class_name = os.path.splitext(os.path.basename(java_file))[0]

        # auto-gather helper javadocs *from snippet text*, not by re-parsing it
        helper_doc = {}
        class_src = open(java_file, encoding='utf-8').read()
        for snippet in snippets:
            name, _ = parse_signature(snippet)
            helpers = find_called_helpers(snippet, name)
            helper_doc.update(extract_helpers_javadoc(class_src, helpers))

        for snippet in snippets:
            # get the method's simple name
            method_name, _ = parse_signature(snippet)
            # prefix the docs with the names
            full_class_doc = f"{class_name}\n{class_doc.strip()}"
            raw_method_doc = method_docs.get(snippet, "")
            full_method_doc = f"{method_name}\n{raw_method_doc}"
            # include helper names in their docs
            full_helper_doc = {h: f"{h}\n{d}" for h, d in helper_doc.items()}
            enriched.append({
                "project_name": entry["project_name"],
                "bug_id":       bug,
                "java_path":    entry["java_path"],
                "class_javadoc": class_doc.strip(),
                "class_javadoc": full_class_doc,
                "helper_javadoc": full_helper_doc,
                "method_javadoc": full_method_doc,
                "method_snippet": snippet
            })

    with open("extracted_javadocs_methods.json", "w", encoding="utf-8") as out:
        json.dump(enriched, out, indent=2)

    print(f"Enriched {len(enriched)} methods → extracted_javadocs_methods.json")

if __name__ == "__main__":
    main()

