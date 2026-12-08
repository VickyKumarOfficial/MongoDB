from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"


def text_of(node):
    return "".join(node.xpath(".//w:t/text()", namespaces={"w": W}))


path = Path(sys.argv[1])
with zipfile.ZipFile(path) as zf:
    doc = etree.fromstring(zf.read("word/document.xml"))
    rels = etree.fromstring(zf.read("word/_rels/document.xml.rels"))

targets = {
    rel.get("Id"): rel.get("Target")
    for rel in rels.findall(f"{{{PR}}}Relationship")
}

rows = []
for para_index, para in enumerate(doc.xpath(".//w:p", namespaces={"w": W})):
    para_text = text_of(para)
    for link in para.xpath(".//w:hyperlink", namespaces={"w": W}):
        rid = link.get(f"{{{R}}}id")
        anchor = link.get(f"{{{W}}}anchor")
        rows.append(
            {
                "paragraph": para_index,
                "text": text_of(link),
                "target": targets.get(rid),
                "anchor": anchor,
                "context": para_text,
            }
        )

if len(sys.argv) > 2 and sys.argv[2] == "citations":
    citation_re = re.compile(r"^(?:\d+|\[\d+(?:\s*[–-]\s*\d+)?\]|.+\[\d+(?:\s*[–-]\s*\d+)?\])$")
    rows = [row for row in rows if citation_re.match(row["text"].strip())]

print(json.dumps(rows, ensure_ascii=False, indent=2))
