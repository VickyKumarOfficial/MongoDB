"""Render a monochrome, publication-style replication/sharding schematic."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "figure_4_3_replication_sharding_diagram.png"
REGULAR = "/System/Library/Fonts/Supplemental/Times New Roman.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REGULAR, size)

im = Image.new("RGB", (1800, 760), "white")
d = ImageDraw.Draw(im)

def centered(value, x, y, ft):
    bounds = d.textbbox((0, 0), value, font=ft)
    d.text((x - (bounds[2] - bounds[0]) / 2, y), value, font=ft, fill="black")

def rectangle(xy):
    d.rectangle(xy, outline="black", width=3)

def dashed_line(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    dx, dy = (x2 - x1) / length, (y2 - y1) / length
    pos = 0
    while pos < length:
        end = min(pos + 12, length)
        d.line((x1 + dx * pos, y1 + dy * pos, x1 + dx * end, y1 + dy * end), fill="black", width=2)
        pos += 21

centered("(a) Replication", 465, 45, font(48, True))
centered("(b) Sharding", 1335, 45, font(48, True))
d.line((90, 120, 840, 120), fill="black", width=2)
d.line((960, 120, 1710, 120), fill="black", width=2)

# Each replica-set member holds the same schematic data groups.
rectangle((302, 180, 628, 276))
centered("Primary", 465, 187, font(35, True))
centered("A   B   C", 465, 230, font(35))
rectangle((125, 420, 445, 516))
rectangle((485, 420, 805, 516))
centered("Secondary 1", 285, 427, font(34, True))
centered("A   B   C", 285, 470, font(35))
centered("Secondary 2", 645, 427, font(34, True))
centered("A   B   C", 645, 470, font(35))
dashed_line((465, 278), (465, 343))
dashed_line((285, 343), (645, 343))
dashed_line((285, 343), (285, 418))
dashed_line((645, 343), (645, 418))
centered("oplog synchronization*", 465, 356, font(29))
centered("Same logical data set on each member", 465, 551, font(31))

# Shard-key routing selects a partition; each shard is a replica set.
rectangle((1172, 180, 1498, 276))
centered("mongos router", 1335, 207, font(36, True))
for cx in (1075, 1335, 1595):
    d.line((1335, 278, cx, 372), fill="black", width=3)
    d.polygon([(cx, 380), (cx - 11, 357), (cx + 11, 357)], fill="black")
for cx, number, group in ((1075, 1, "A"), (1335, 2, "B"), (1595, 3, "C")):
    rectangle((cx - 115, 400, cx + 115, 516))
    centered(f"Shard {number}", cx, 406, font(33, True))
    centered(f"Partition {group}", cx, 453, font(31))
centered("Different subsets of the sharded collection", 1335, 551, font(31))
centered("Each shard is a replica set", 1335, 594, font(29))

d.line((90, 650, 1710, 650), fill="black", width=2)
d.text((92, 671), "A, B, and C are schematic data groups. *A secondary may sync from a primary or another secondary.", font=font(29), fill="black")
d.text((92, 709), "Read and write concerns specify visibility and acknowledgment; they do not determine data placement.", font=font(29), fill="black")

im.save(OUT, dpi=(300, 300), optimize=True)
print(OUT)
