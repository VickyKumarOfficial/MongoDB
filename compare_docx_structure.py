from __future__ import annotations

import collections
import json
import sys
import zipfile
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def inspect(path):
    with zipfile.ZipFile(path) as zf:
        doc = etree.fromstring(zf.read("word/document.xml"))
    paras = doc.xpath(".//w:p", namespaces={"w": W})
    texts = ["".join(p.xpath(".//w:t/text()", namespaces={"w": W})) for p in paras]
    styles = []
    for p in paras:
        vals = p.xpath("./w:pPr/w:pStyle/@w:val", namespaces={"w": W})
        styles.append(vals[0] if vals else "(none)")
    return {
        "paragraphs": len(paras),
        "characters": sum(map(len, texts)),
        "styles": collections.Counter(styles),
        "first_nonempty": [t for t in texts if t][:15],
    }


print(json.dumps({p: inspect(p) for p in sys.argv[1:]}, ensure_ascii=False, indent=2, default=dict))
