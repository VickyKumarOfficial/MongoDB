"""Render the illustrative student-document figure for Section 3.2."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "figure_3_2_student_documents.png"

W, H = 1600, 1190
im = Image.new("RGB", (W, H), "#ffffff")
d = ImageDraw.Draw(im)
sans = "/System/Library/Fonts/Supplemental/Arial.ttf"
mono = "/System/Library/Fonts/Menlo.ttc"
title = ImageFont.truetype(sans, 57)
subtitle = ImageFont.truetype(sans, 36)
label = ImageFont.truetype(sans, 39)
code = ImageFont.truetype(mono, 39)
note = ImageFont.truetype(sans, 31)

ink = "#172a46"
muted = "#52647c"
border = "#6f91b8"
field_colors = {
    "_id": "#86521c",
    "name": "#16699b",
    "courses": "#287346",
    "enrolledAt": "#a04436",
    "preferredName": "#7553a2",
}

d.text((70, 38), "Example: two documents in one collection", font=title, fill=ink)
d.rounded_rectangle((68, 135, 1532, 1037), radius=25, fill="#f4f8fc", outline=border, width=4)
d.text((108, 164), "students collection", font=label, fill=ink)
d.text((108, 213), "Each record is stored as a BSON document", font=subtitle, fill=muted)


def draw_document(top, heading, rows):
    height = 365 if len(rows) == 7 else 323
    d.rounded_rectangle((108, top, 1492, top + height), radius=20, fill="#ffffff", outline="#c5d4e4", width=3)
    d.rounded_rectangle((108, top, 1492, top + 53), radius=19, fill="#e5eef8")
    d.rectangle((108, top + 34, 1492, top + 53), fill="#e5eef8")
    d.text((137, top + 5), heading, font=subtitle, fill=ink)
    y = top + 68
    for row in rows:
        if isinstance(row, tuple):
            prefix, key, rest = row
            x = 145
            d.text((x, y), prefix, font=code, fill=ink)
            x += d.textlength(prefix, font=code)
            d.text((x, y), key, font=code, fill=field_colors[key])
            x += d.textlength(key, font=code)
            d.text((x, y), rest, font=code, fill=ink)
        else:
            d.text((145, y), row, font=code, fill=ink)
        y += 39


draw_document(281, "Document A", [
    "{",
    ("  ", "_id", ': ObjectId("65f000000000000000000001"),'),
    ("  ", "name", ': { first: "Asha", last: "Rao" },'),
    ("  ", "courses", ': ["DBMS", "Networks"],'),
    ("  ", "enrolledAt", ': ISODate("2026-08-01"),'),
    ("  ", "preferredName", ': "Ash"'),
    "}",
])

draw_document(666, "Document B", [
    "{",
    ("  ", "_id", ': ObjectId("65f000000000000000000002"),'),
    ("  ", "name", ': { first: "Ravi", last: "Sen" },'),
    ("  ", "courses", ': ["DBMS"],'),
    ("  ", "enrolledAt", ': ISODate("2026-08-03")'),
    "}",
])

d.text((74, 1064), "_id: unique key   name: nested document   courses: array", font=note, fill=ink)
d.text((74, 1104), "enrolledAt: BSON Date   preferredName: optional field", font=note, fill=ink)
d.text((74, 1145), "Illustrative MongoDB shell notation; not a byte-level BSON dump.", font=note, fill=muted)

im.save(OUT, optimize=True)
print(OUT)
