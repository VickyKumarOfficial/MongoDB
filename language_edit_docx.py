from __future__ import annotations

import re
import shutil
import sys
from collections import Counter
from pathlib import Path

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph


SAFE_REPLACEMENTS = {
    "centred": "centered",
    "Centred": "Centered",
    "Modelling": "Modeling",
    "modelling": "modeling",
    "Centre": "Center",
    "centre ": "center ",
    "Acknowledgement": "Acknowledgment",
    "acknowledgement": "acknowledgment",
    "Mongodb": "MongoDB",
    "shops data as documents": "stores data as documents",
    "garage engine": "storage engine",
    "garage layer": "storage layer",
    "report-oriented statistics model": "document-oriented data model",
    "question interface": "query interface",
    "question workload": "query workload",
    "question performance": "query performance",
    "question shapes": "query shapes",
    "question set": "query set",
    "question cost": "query cost",
    "question plan": "query plan",
    "question optimizer": "query optimizer",
    "question latency": "query latency",
    "question semantics": "query semantics",
    "question patterns": "query patterns",
    "question execution": "query execution",
    "facts organization": "data organization",
    "facts representation": "data representation",
    "facts model": "data model",
    "statistics model": "data model",
}


def iter_paragraphs_in_order(document: Document):
    body = document.element.body
    for child in body.iterchildren():
        if child.tag.endswith("}p"):
            yield Paragraph(child, document)
        elif child.tag.endswith("}tbl"):
            table = Table(child, document)
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        yield paragraph


def edit_run_text(text: str, counts: Counter[str]) -> str:
    updated = text
    for old, new in SAFE_REPLACEMENTS.items():
        n = updated.count(old)
        if n:
            updated = updated.replace(old, new)
            counts[f"{old} -> {new}"] += n

    punct_patterns = (
        (re.compile(r"\.\.(?!\.)"), ".", "double full stop"),
        (re.compile(r"(?<=[a-z0-9])[.!?](?=[A-Z])"), None, "missing space after sentence punctuation"),
        (re.compile(r"(?<=[A-Za-z]),(?=[A-Za-z])"), None, "missing space after comma"),
    )
    for pattern, replacement, label in punct_patterns:
        if replacement is not None:
            updated, n = pattern.subn(replacement, updated)
        elif label == "missing space after comma":
            updated, n = pattern.subn(lambda m: m.group(0) + " ", updated)
        else:
            updated, n = pattern.subn(lambda m: m.group(0) + " ", updated)
        counts[label] += n
    return updated


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: language_edit_docx.py INPUT.docx OUTPUT.docx")

    source = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()
    if source == output:
        raise SystemExit("input and output must be different files")

    shutil.copy2(source, output)
    document = Document(output)
    counts: Counter[str] = Counter()
    in_references = False

    for paragraph in iter_paragraphs_in_order(document):
        if paragraph.text.strip() == "References":
            in_references = True
        if in_references:
            continue
        for run in paragraph.runs:
            updated = edit_run_text(run.text, counts)
            if updated != run.text:
                run.text = updated

    document.save(output)
    print(f"output={output}")
    print(f"total_replacements={sum(counts.values())}")
    for label, count in counts.most_common():
        if count:
            print(f"{count}\t{label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
