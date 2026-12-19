"""Check the manuscript index, Palomar comparison list and axiom audit imports."""

import csv
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PALOMAR = ROOT / "Palomar"
LIBRARY = ROOT / "QuadraticProbing"
DOCS = ROOT / "docs"
PAPER = DOCS / "paper"


def manuscript():
    """Read the manuscript in typesetting order and retain source locations."""
    main = PAPER / "main.tex"
    inputs = set()
    for i, line in enumerate(main.read_text().splitlines(), 1):
        match = re.fullmatch(r"\\input\{([^}]+)\}", line)
        if not match:
            yield f"paper/main.tex#L{i}", line
            continue
        path = PAPER / (match[1] + ".tex")
        if path in inputs:
            raise SystemExit(f"Repeated manuscript input {path}")
        inputs.add(path)
        for j, content in enumerate(path.read_text().splitlines(), 1):
            yield f"{path.relative_to(DOCS)}#L{j}", content
    unused = set(PAPER.rglob("*.tex")) - inputs - {main}
    if unused:
        raise SystemExit(f"Unreferenced manuscript sources {unused}")


def check_index() -> None:
    index = (DOCS / "results.md").read_text()
    lines = list(manuscript())
    locations = {}
    for location, line in lines:
        for label in re.findall(r"\\label\{([^}]+)\}", line):
            if label in locations:
                raise SystemExit(f"Duplicate TeX label {label}")
            locations[label] = location
    for label in set(re.findall(r"\]\[([\w:]+)\]", index)):
        link = f"[{label}]: {locations[label]}"
        if link not in index.splitlines():
            raise SystemExit(f"Missing or stale index link, expected {link}")
    section = number = question = 0
    appendix = False
    for _, line in lines:
        if line.startswith(r"\appendix"):
            appendix = True
            section = 0
        if line.startswith(r"\section{"):
            section += 1
            number = 0
        match = re.match(r"\\begin\{(theorem|lemma|corollary|proposition|question)\}", line)
        if not match:
            continue
        kind = match[1].capitalize()
        if kind == "Question":
            question += 1
            tag = str(question)
        else:
            number += 1
            prefix = chr(64 + section) if appendix else str(section)
            tag = f"{prefix}.{number}"
        label = re.search(r"\\label\{([^}]+)\}", line)
        if not label or f"[{kind} {tag}][{label[1]}]" not in index:
            raise SystemExit(f"Unindexed or misnumbered {kind} {tag}")


def check_measurements() -> None:
    """Check the published rows for the methods and loads selected in Table 2."""
    methods = ("linear", "triangular", "jitter16")
    means = {}
    with (DOCS / "research/locality/results.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            key = (row["capacity"], row["inverse_slack"], row["method"])
            if key in means:
                raise SystemExit(f"Duplicate measurement {key}")
            means[key] = row["mean_probes"]

    tex = (PAPER / "appendices/variants.tex").read_text()
    table = tex.split(r"\label{tab:diagnostics}")[1].split(r"\bottomrule")[0]
    rows = table.split(r"\midrule")[1].replace(r"\addlinespace", "").strip()
    seen = set()
    for line in rows.splitlines():
        if not line.strip():
            continue
        capacity, load, *observed = [
            cell.strip() for cell in line.strip().removesuffix(r"\\").split("&")
        ]
        numerator, slack = load.strip("$").split("/")
        if int(numerator) + 1 != int(slack) or (capacity, slack) in seen:
            raise SystemExit(f"Invalid or repeated row {line}")
        expected = [means[capacity, slack, method] for method in methods]
        if observed != expected:
            raise SystemExit(f"Table row {line} differs from CSV means {expected}")
        seen.add((capacity, slack))
    if not seen:
        raise SystemExit("Missing measurement rows")


def shared(text: str) -> str:
    start, end = "-- BEGIN SHARED DEFINITIONS", "-- END SHARED DEFINITIONS"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise SystemExit("Missing or ambiguous shared definition markers")
    return text.split(start)[1].split(end)[0]


def check_comparison() -> None:
    config = json.loads((PALOMAR / "comparator.json").read_text())
    metadata = yaml.safe_load((PALOMAR / "formalization.yaml").read_text())
    names = config["theorem_names"]
    alignment = metadata["alignment"]
    rows = alignment["statements"]
    if [row["lean"] for row in rows] != names:
        raise SystemExit("Alignment differs from the Comparator theorem list")
    if any(row["module"] != config["solution_module"] for row in rows):
        raise SystemExit("Alignment names the wrong Solution module")
    for role in ("challenge", "solution"):
        module = config[f"{role}_module"]
        path = ROOT / (module.replace(".", "/") + ".lean")
        text = path.read_text()
        if role == "challenge" and shared(text) != shared((LIBRARY / "Defs.lean").read_text()):
            raise SystemExit("Challenge definitions differ from the library")
        theorems = re.findall(r"^theorem (\w+)", text, re.MULTILINE)
        if [alignment["namespace"] + "." + t for t in theorems] != names:
            raise SystemExit(f"Comparator list differs from {module}")
    audit = (ROOT / "scripts/Audit.lean").read_text()
    imports = set(re.findall(r"^import all (\S+)", audit, re.MULTILINE))
    modules = {".".join(p.relative_to(ROOT).with_suffix("").parts)
               for p in LIBRARY.rglob("*.lean")}
    exports = set(re.findall(r"^public import (\S+)", (ROOT / "QuadraticProbing.lean").read_text(),
                             re.MULTILINE))
    if exports != modules:
        raise SystemExit(f"Library exports differ from proof modules by {exports ^ modules}")
    modules.add("QuadraticProbing")
    modules.add(config["solution_module"])
    if imports != modules:
        raise SystemExit(f"Audit imports differ from proof modules by {imports ^ modules}")


if __name__ == "__main__":
    check_index()
    check_measurements()
    check_comparison()
    print("Manuscript index, measurements and Palomar package checks passed")
