"""Render the Section 3.3 and 4.1 review-paper diagrams as print-ready PNGs."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
MENLO = "/System/Library/Fonts/Menlo.ttc"
INK = "#172b48"
MUTED = "#52647d"
BLUE = "#175f90"
GREEN = "#20734d"
AMBER = "#97611e"


def font(size, mono=False):
    return ImageFont.truetype(MENLO if mono else ARIAL, size)


def card(draw, box, fill, stroke):
    draw.rounded_rectangle(box, radius=24, fill=fill, outline=stroke, width=4)


def render_order_models():
    im = Image.new("RGB", (1800, 1900), "#ffffff")
    d = ImageDraw.Draw(im)
    d.text((80, 55), "One order, three data models", font=font(76), fill=INK)
    d.text((82, 148), "Illustrative order O-1047 with two items", font=font(42), fill=MUTED)

    card(d, (75, 236, 1725, 710), "#f3f8fc", "#83a9c5")
    d.text((112, 266), "A  MongoDB: embed the items", font=font(52), fill=BLUE)
    a_lines = [
        'orders: {',
        '  _id: "O-1047", customerId: "C-17",',
        '  items: [',
        '    { productId: "P-10", qty: 2 },',
        '    { productId: "P-21", qty: 1 }',
        '  ]',
        '}',
    ]
    for i, line in enumerate(a_lines):
        d.text((118, 345 + i * 41), line, font=font(35, True), fill=INK)
    d.text((112, 644), "One order read can return the items; keep arrays bounded.", font=font(35), fill=BLUE)

    card(d, (75, 735, 1725, 1198), "#fff9ef", "#d3ae72")
    d.text((112, 764), "B  MongoDB: reference separate item documents", font=font(49), fill=AMBER)
    b_lines = [
        'orders: { _id: "O-1047", customerId: "C-17" }',
        'orderItems: { _id: "I-1", orderId: "O-1047", productId: "P-10", qty: 2 }',
        'orderItems: { _id: "I-2", orderId: "O-1047", productId: "P-21", qty: 1 }',
    ]
    for i, line in enumerate(b_lines):
        d.text((118, 867 + i * 55), line, font=font(34, True), fill=INK)
    d.text((112, 1070), "Items can change independently; a full order needs another", font=font(35), fill=AMBER)
    d.text((112, 1114), "read or $lookup. The application manages references.", font=font(35), fill=AMBER)

    card(d, (75, 1222, 1725, 1690), "#f3faf5", "#8ab99c")
    d.text((112, 1252), "C  Relational: normalized tables", font=font(52), fill=GREEN)
    c_lines = [
        'orders(order_id PK, customer_id)',
        '  O-1047    C-17',
        'order_items(item_id PK, order_id FK, product_id, qty)',
        '  I-1    O-1047    P-10    2',
        '  I-2    O-1047    P-21    1',
    ]
    for i, line in enumerate(c_lines):
        d.text((118, 1344 + i * 48), line, font=font(36, True), fill=INK)
    d.text((112, 1615), "A declared foreign key can enforce the link; JOIN combines rows.", font=font(34), fill=GREEN)

    d.text((82, 1734), "No speed ranking is implied. Copying mutable product details into", font=font(34), fill=INK)
    d.text((82, 1780), "many orders would add duplicate copies and update work.", font=font(34), fill=INK)
    d.text((82, 1840), "Author-created example; sources are listed in the proposed caption.", font=font(30), fill=MUTED)
    path = OUT / "figure_3_3_order_models.png"
    im.save(path, optimize=True)
    print(path)


def arrow(draw, x1, y1, x2, y2, color="#5b708a", width=8):
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    if x2 >= x1 and abs(y2-y1) < abs(x2-x1):
        draw.polygon([(x2, y2), (x2-25, y2-15), (x2-25, y2+15)], fill=color)
    elif y2 > y1:
        draw.polygon([(x2, y2), (x2-15, y2-25), (x2+15, y2-25)], fill=color)


def centered(draw, box, lines, colors=None, sizes=None):
    x1, y1, x2, y2 = box
    sizes = sizes or [43] + [35] * (len(lines) - 1)
    fonts = [font(s) for s in sizes]
    heights = [draw.textbbox((0, 0), t, font=f)[3] for t, f in zip(lines, fonts)]
    total = sum(heights) + (len(lines)-1)*18
    y = y1 + (y2-y1-total)/2
    for i, (line, f, h) in enumerate(zip(lines, fonts, heights)):
        w = draw.textlength(line, font=f)
        draw.text((x1 + (x2-x1-w)/2, y), line, font=f, fill=(colors or [INK]*len(lines))[i])
        y += h+18


def render_query_path():
    im = Image.new("RGB", (1800, 1100), "#ffffff")
    d = ImageDraw.Draw(im)
    d.text((75, 52), "MongoDB read-query path", font=font(76), fill=INK)
    d.text((77, 146), "Conceptual path for a find() request", font=font(42), fill=MUTED)
    boxes = [(70, 282, 435, 550), (500, 282, 865, 550),
             (930, 282, 1295, 550), (1360, 282, 1725, 550)]
    fills = ["#f3f8fc", "#f3f8fc", "#fff8ee", "#f3faf5"]
    strokes = ["#83a9c5", "#83a9c5", "#d3ae72", "#8ab99c"]
    contents = [
        ["Application", "MongoDB driver", "find() request"],
        ["Wire protocol", "request / reply", "over TCP"],
        ["Query planner", "candidate plans", "index or collection scan"],
        ["Plan executor", "runs selected plan", "returns results"],
    ]
    for b, fill, stroke, lines in zip(boxes, fills, strokes, contents):
        card(d, b, fill, stroke)
        centered(d, b, lines, [INK, MUTED, MUTED], [42, 34, 31])
    for a, b in zip(boxes, boxes[1:]):
        arrow(d, a[2]+5, 416, b[0]-12, 416)

    arrow(d, 1542, 559, 1542, 642)
    card(d, (600, 653, 1725, 937), "#edf5f1", "#8ab99c")
    d.text((640, 683), "WiredTiger storage engine", font=font(49), fill=GREEN)
    d.text((640, 763), "Records and indexes  •  internal cache", font=font(39), fill=INK)
    d.text((640, 826), "Journal and checkpoints support recovery", font=font(34), fill=MUTED)
    d.text((75, 695), "Selected plan accesses", font=font(34), fill=INK)
    d.text((75, 742), "stored data through", font=font(34), fill=INK)
    d.text((75, 789), "the storage engine.", font=font(34), fill=INK)

    d.text((75, 971), "Simplified read path: some operations bypass query planning; plan", font=font(31), fill=MUTED)
    d.text((75, 1014), "selection and cache behavior vary by MongoDB version and configuration.", font=font(31), fill=MUTED)
    path = OUT / "figure_4_1_query_path.png"
    im.save(path, optimize=True)
    print(path)


if __name__ == "__main__":
    render_order_models()
    render_query_path()
