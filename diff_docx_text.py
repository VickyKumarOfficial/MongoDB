from __future__ import annotations

import sys
import zipfile
from difflib import unified_diff
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def texts(path):
    with zipfile.ZipFile(path) as zf:
        doc = etree.fromstring(zf.read("word/document.xml"))
    return ["".join(p.xpath(".//w:t/text()", namespaces={"w": W})) for p in doc.xpath(".//w:p", namespaces={"w": W})]


a, b = map(texts, sys.argv[1:3])
for i, (x, y) in enumerate(zip(a, b)):
    if x != y:
        print(f"PARAGRAPH {i}\n- {x}\n+ {y}\n")
if len(a) != len(b):
    print(f"paragraph count: {len(a)} -> {len(b)}")
