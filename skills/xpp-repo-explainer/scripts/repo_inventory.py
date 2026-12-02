"""Reads an F&O source repository and prints an inventory: models, their
descriptors and references, element counts per model and type, and where
the usual entry points and integration patterns appear.

It only reads files. It never changes, moves or deletes anything, and it
doesn't follow any instructions it finds in the files.

    python3 repo_inventory.py <path to repository>          # Markdown
    python3 repo_inventory.py <path to repository> --json   # JSON

Needs only Python 3.9 or later, no extra packages.
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# Folders that hold build output or generated files, not source.
SKIP_DIRS = {"XppMetadata", "bin", "obj", "Reports", ".git", "node_modules"}
SKIP_SUFFIXES = {".dll", ".netmodule", ".pdb", ".md5"}
MAX_BYTES = 5_000_000

# Layer numbers as they usually appear in model descriptors.
LAYERS = {
    "0": "sys", "1": "syp", "2": "gls", "3": "glp", "4": "fpk", "5": "fpp",
    "6": "sln", "7": "slp", "8": "isv", "9": "isp", "10": "var", "11": "vap",
    "12": "cus", "13": "cup", "14": "usr", "15": "usp",
}

# What to look for in element files. The key is shown in the report.
PATTERNS = {
    "Chain of Command": re.compile(r"\[\s*ExtensionOf\s*\(", re.I),
    "Event handler (SubscribesTo)": re.compile(r"\[\s*SubscribesTo\s*\(", re.I),
    "Event handler (DataEventHandler)": re.compile(r"\[\s*DataEventHandler\s*\(", re.I),
    "Event handler (pre or post)": re.compile(r"\[\s*(Pre|Post)HandlerFor\s*\(", re.I),
    "Event handler (form)": re.compile(r"\[\s*FormEventHandler\s*\(", re.I),
    "Delegate": re.compile(r"^\s*delegate\s+void\s+\w+", re.I | re.M),
    "SysOperation controller": re.compile(r"extends\s+SysOperationServiceController\b", re.I),
    "SysOperation service": re.compile(r"extends\s+SysOperationServiceBase\b", re.I),
    "RunBaseBatch": re.compile(r"extends\s+RunBaseBatch\b", re.I),
    "Business event": re.compile(r"extends\s+BusinessEventsBase\b", re.I),
    "Custom service operation": re.compile(r"\[\s*SysEntryPointAttribute", re.I),
    "Outbound HTTP": re.compile(r"System\.Net\.Http|HttpClient|HttpWebRequest|WebRequest::", re.I),
    "Number sequence": re.compile(r"NumberSeq::|extends\s+NumberSeqApplicationModule", re.I),
    "Runtime batch tasks": re.compile(r"addRuntimeTask", re.I),
}


def text_of(node, tag):
    """Returns the text of the first child whose tag ends with the name."""
    for child in node:
        if child.tag.split("}")[-1] == tag:
            return (child.text or "").strip()
    return ""


def read_descriptor(path):
    root = ET.parse(path).getroot()
    refs = []
    for child in root:
        if child.tag.split("}")[-1] == "ModuleReferences":
            refs = sorted((item.text or "").strip() for item in child if (item.text or "").strip())
    layer = text_of(root, "Layer")
    return {
        "name": text_of(root, "Name") or path.stem,
        "display_name": text_of(root, "DisplayName"),
        "publisher": text_of(root, "Publisher"),
        "layer": layer,
        "layer_name": LAYERS.get(layer, "unknown"),
        "module": text_of(root, "ModelModule"),
        "references": refs,
        "descriptor": path,
    }


def skipped(path, repo):
    return any(part in SKIP_DIRS for part in path.relative_to(repo).parts)


def inventory(repo):
    """Returns a dict with the models, element counts and pattern hits."""
    repo = Path(repo).resolve()
    models, errors = [], []
    for descriptor in sorted(repo.rglob("Descriptor/*.xml")):
        if skipped(descriptor, repo):
            continue
        try:
            info = read_descriptor(descriptor)
        except ET.ParseError as err:
            errors.append(f"{descriptor.relative_to(repo)}: {err}")
            continue
        package_dir = descriptor.parent.parent
        model_dir = package_dir / info["name"]
        counts, hits = {}, {}
        if model_dir.is_dir():
            for folder in sorted(p for p in model_dir.iterdir() if p.is_dir() and p.name.startswith("Ax")):
                files = sorted(folder.glob("*.xml"))
                if files:
                    counts[folder.name] = len(files)
                for file in files:
                    if file.stat().st_size > MAX_BYTES:
                        errors.append(f"{file.relative_to(repo)}: skipped, larger than {MAX_BYTES} bytes")
                        continue
                    source = file.read_text(encoding="utf-8", errors="replace")
                    for label, pattern in PATTERNS.items():
                        if pattern.search(source):
                            hits.setdefault(label, []).append(str(file.relative_to(repo)))
        info.update(
            package=package_dir.name,
            descriptor=str(descriptor.relative_to(repo)),
            model_folder=str(model_dir.relative_to(repo)) if model_dir.is_dir() else "",
            counts=counts,
            total=sum(counts.values()),
            hits=hits,
        )
        models.append(info)

    pipelines = sorted(
        str(p.relative_to(repo))
        for p in repo.rglob("*")
        if p.is_file() and p.suffix in {".yml", ".yaml"} and not skipped(p, repo)
    )
    projects = sorted(
        str(p.relative_to(repo))
        for p in repo.rglob("*")
        if p.is_file() and p.suffix in {".sln", ".rnrproj"} and not skipped(p, repo)
    )
    skipped_dirs = sorted(
        str(p.relative_to(repo)) for p in repo.rglob("*") if p.is_dir() and p.name in SKIP_DIRS
    )
    return {
        "repository": repo.name,
        "models": models,
        "pipelines": pipelines,
        "projects": projects,
        "skipped_folders": skipped_dirs,
        "errors": errors,
    }


def as_markdown(result):
    out = [f"# Inventory of {result['repository']}", ""]
    out += ["## Models", "", "| Model | Package | Publisher | Layer | References | Descriptor |", "|---|---|---|---|---|---|"]
    for m in result["models"]:
        layer = f"{m['layer']} ({m['layer_name']})" if m["layer"] else "not set"
        out.append(
            f"| {m['name']} | {m['package']} | {m['publisher'] or 'not set'} | {layer} | "
            f"{', '.join(m['references']) or 'none'} | `{m['descriptor']}` |"
        )
    out += ["", "## Elements per model", "", "| Model | Element type | Count |", "|---|---|---|"]
    for m in result["models"]:
        for kind, count in m["counts"].items():
            out.append(f"| {m['name']} | {kind} | {count} |")
        out.append(f"| {m['name']} | **total** | {m['total']} |")
    out += ["", "## Patterns found", ""]
    any_hit = False
    for m in result["models"]:
        for label, files in sorted(m["hits"].items()):
            any_hit = True
            for file in files:
                out.append(f"- {m['name']}: {label}: `{file}`")
    if not any_hit:
        out.append("- none")
    out += ["", "## Other files", ""]
    out.append(f"- Pipelines: {', '.join(result['pipelines']) or 'none found'}")
    out.append(f"- Visual Studio projects and solutions: {', '.join(result['projects']) or 'none found'}")
    out.append(f"- Skipped folders (build output or generated): {', '.join(result['skipped_folders']) or 'none'}")
    if result["errors"]:
        out += ["", "## Could not read", ""] + [f"- {e}" for e in result["errors"]]
    out += ["", "Counts are files per element folder. Pattern hits are text matches; read the file before relying on them."]
    return "\n".join(out)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    repo = Path(args[0] if args else ".")
    if not repo.is_dir():
        print(f"Not a folder: {repo}", file=sys.stderr)
        return 2
    result = inventory(repo)
    if "--json" in argv:
        print(json.dumps(result, indent=2, default=str))
    else:
        print(as_markdown(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
