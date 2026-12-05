#!/usr/bin/env python3
"""Render Saturday 5 December 2026 as one dense news page (family A breadth)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
INK = (24, 16, 38); PLUM = (43, 24, 66); RED = (198, 40, 40)
CREAM = (250, 243, 226); PAPER = (255, 250, 238); AMBER = (245, 176, 65)
TEAL = (13, 84, 84); NAVY = (16, 42, 74); MINT = (214, 238, 220)
PEACH = (252, 226, 196); GREY = (92, 86, 96); WHITE = (255, 255, 255)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(path, size): return ImageFont.truetype(path, size)
def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)
def block(d, x, y, s, font, width, fill=INK, leading=None, max_lines=4):
    leading = leading or font.size + 3
    for i, line in enumerate(wrap(d, s, font, width)[:max_lines]):
        text(d, (x, y + i * leading), line, font, fill)
    return y + min(len(wrap(d, s, font, width)), max_lines) * leading
def pill(d, x, y, s, fill):
    f = F(SANSB, 10); w = d.textlength(s, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=fill)
    text(d, (x + w / 2, y + 3), s, f, WHITE, "ma"); return w
def num(d, x, y, n, fill=RED, r=14):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
    text(d, (x, y), str(n), F(SANSB, 13 if n < 10 else 11), WHITE, "mm")

def scene(d, kind, x, y, w, h):
    """Small flat pictogram scenes; drawn on a 300x82 tile, scaled to fit."""
    tile = Image.new("RGB", (300, 82)); td = ImageDraw.Draw(tile)
    _scene_tile(td, kind, 0, 0, 300, 82)
    d._image.paste(tile.resize((w, h), Image.LANCZOS), (x, y))

def _scene_tile(d, kind, x, y, w, h):
    sky = {"fire": (70, 30, 34), "vote": (36, 92, 70), "clock": (52, 58, 96),
           "drone": (30, 44, 78), "shield": (88, 62, 30), "jet": (24, 78, 104),
           "mine": (84, 58, 36), "coin": (96, 66, 16), "forum": (54, 70, 96),
           "ship": (20, 70, 92), "atom": (44, 44, 84), "power": (66, 54, 24),
           "pier": (18, 84, 86)}[kind]
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=sky)
    cx, cy = x + w // 2, y + h // 2
    if kind == "fire":
        d.arc([cx - 52, y + 8, cx + 52, y + h + 34], 180, 360, fill=(220, 220, 220), width=9)
        for dx, s, c in [(-30, 34, RED), (0, 48, (245, 120, 30)), (30, 36, AMBER)]:
            d.polygon([(cx + dx - 15, y + h - 8), (cx + dx, y + h - 8 - s), (cx + dx + 15, y + h - 8)], fill=c)
        d.rectangle([cx - 58, y + h - 12, cx + 58, y + h - 6], fill=(30, 30, 30))
    elif kind == "vote":
        d.rectangle([cx - 46, cy - 2, cx + 46, cy + 38], fill=PAPER)
        d.rectangle([cx - 30, cy - 8, cx + 30, cy - 2], fill=INK)
        for dx, c in [(-24, RED), (0, AMBER), (24, TEAL)]:
            d.ellipse([cx + dx - 11, y + 10, cx + dx + 11, y + 32], fill=c)
    elif kind == "clock":
        d.ellipse([cx - 34, y + 8, cx + 34, y + h - 8], fill=PAPER, outline=AMBER, width=5)
        d.line([cx, cy, cx, y + 18], fill=INK, width=5); d.line([cx, cy, cx + 22, cy + 8], fill=RED, width=5)
        d.rectangle([x + 12, y + 10, x + 34, y + 26], fill=(40, 70, 160))
        d.rectangle([x + w - 34, y + 10, x + w - 12, y + 26], fill=RED)
    elif kind in ("drone", "jet"):
        d.polygon([(cx - 58, cy + 12), (cx + 34, cy - 16), (cx + 62, cy - 4), (cx + 20, cy + 14)], fill=(210, 220, 230))
        d.polygon([(cx - 8, cy), (cx - 30, cy - 30), (cx + 8, cy - 8)], fill=AMBER)
        d.line([x + 14, y + h - 14, cx - 44, cy + 16], fill=(255, 180, 80), width=4)
        for dx in (-46, -30, -14): d.ellipse([cx + dx, cy + 22, cx + dx + 7, cy + 29], fill=WHITE)
    elif kind == "shield":
        d.polygon([(cx, y + 8), (cx + 36, y + 20), (cx + 30, cy + 26), (cx, y + h - 8), (cx - 30, cy + 26), (cx - 36, y + 20)], fill=AMBER)
        d.line([cx - 16, cy, cx - 4, cy + 14, cx + 20, cy - 18], fill=INK, width=6)
    elif kind == "mine":
        d.polygon([(x + 10, y + h - 8), (cx - 18, y + 16), (cx + 26, y + h - 8)], fill=(120, 92, 60))
        d.polygon([(cx + 4, y + h - 8), (cx + 44, y + 28), (x + w - 10, y + h - 8)], fill=(96, 72, 46))
        d.rectangle([cx - 14, cy + 8, cx + 14, y + h - 8], fill=(24, 18, 14))
        d.line([cx - 40, y + 18, cx + 40, y + 18], fill=AMBER, width=4)
    elif kind == "coin":
        d.ellipse([cx - 36, y + 8, cx + 36, y + h - 8], fill=AMBER, outline=(160, 104, 10), width=5)
        text(d, (cx, cy), "B", F(SERIF, 44), (120, 74, 4), "mm")
        d.line([x + 14, y + 16, cx - 44, cy + 18], fill=RED, width=5)
        d.polygon([(cx - 44, cy + 26), (cx - 58, cy + 10), (cx - 34, cy + 8)], fill=RED)
    elif kind == "forum":
        d.polygon([(cx - 58, y + 24), (cx, y + 8), (cx + 58, y + 24)], fill=PAPER)
        for dx in (-44, -22, 0, 22, 44): d.rectangle([cx + dx - 5, y + 28, cx + dx + 5, y + h - 18], fill=PAPER)
        d.rectangle([cx - 58, y + h - 16, cx + 58, y + h - 8], fill=AMBER)
    elif kind in ("ship", "pier"):
        d.rectangle([x + 8, y + h - 24, x + w - 8, y + h - 8], fill=(24, 96, 130))
        d.polygon([(cx - 52, cy + 16), (cx + 52, cy + 16), (cx + 36, cy + 30), (cx - 36, cy + 30)], fill=(40, 40, 48))
        d.rectangle([cx - 34, cy - 8, cx + 30, cy + 16], fill=(200, 84, 44))
        d.rectangle([cx + 8, cy - 26, cx + 24, cy - 8], fill=PAPER)
        if kind == "ship":
            d.polygon([(cx - 8, cy - 8), (cx + 4, cy - 34), (cx + 16, cy - 8)], fill=(245, 120, 30))
        else:
            for dx in (-48, -24, 24, 48): d.line([cx + dx, cy + 18, cx + dx, y + h - 8], fill=(120, 84, 50), width=5)
    elif kind == "atom":
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=AMBER)
        for a in (0, 60, 120):
            pts = [(cx + 52 * math.cos(math.radians(t + a)), cy + 24 * math.sin(math.radians(t + a))) for t in range(0, 361, 12)]
            d.line(pts, fill=(170, 220, 255), width=3)
    elif kind == "power":
        d.line([cx, y + 8, cx - 34, y + h - 8], fill=PAPER, width=5)
        d.line([cx, y + 8, cx + 34, y + h - 8], fill=PAPER, width=5)
        d.line([cx - 44, y + 24, cx + 44, y + 24], fill=AMBER, width=5)
        d.polygon([(cx + 6, y + 28), (cx - 12, cy + 16), (cx + 2, cy + 16), (cx - 8, y + h - 12), (cx + 18, cy + 4), (cx + 4, cy + 4)], fill=AMBER)

HEROES = [
    (1, "fire", "ASIA · DISASTER", "Fujian tunnel truck fire kills 26",
     "WHY: the day's deadliest confirmed disaster, in a road tunnel.", "CONFIRMED", RED),
    (2, "vote", "AFRICA · ELECTION", "Gambia votes; Barrow seeks a 3rd term",
     "WHY: 1.15M voters, 7 candidates, marbles cast the ballots.", "CONFIRMED", TEAL),
    (3, "clock", "AMERICAS · JUSTICE", "Fort Hood firing squad set for 1pm CST",
     "WHY: first since 1961 — scheduled, not yet carried out.", "CONFIRMED", PLUM),
]
CARDS = [
    (4, "drone", "EUROPE · WAR", "Kyiv + Kaniv barrage: 4 killed", "123 drones, 25 missiles overnight.", "CONFIRMED"),
    (5, "shield", "MIDEAST · DEFENCE", "Missile downed over Riyadh", "Houthi attack, 3rd straight night.", "REPORTED"),
    (6, "jet", "HORMUZ · MILITARY", "US F-16 down off Oman", "Pilot rescued; cause disputed.", "CLAIM"),
    (7, "mine", "ASIA · ATTACK", "Reko Diq mine attack: 5 killed", "~24–30 hostages held.", "REPORTED"),
    (8, "coin", "GLOBAL · MARKETS", "Bitcoin below $50k", "~$41–45k intraday range.", "REPORTED"),
    (9, "forum", "MIDEAST · TALKS", "Doha Forum opens", "Iran/US stalemate; Araghchi in focus.", "REPORTED"),
    (10, "ship", "HORMUZ · SEA", "Tankers hit, on fire off Fujairah", "UAE coast near the strait.", "REPORTED"),
    (11, "atom", "EUROPE · INCIDENT", "Sarov explosion: 5 dead", "Radiation reported normal.", "REPORTED"),
    (12, "power", "EUROPE · ENERGY", "Ukraine all-day power cuts", "After strikes on the grid.", "CONFIRMED"),
    (13, "pier", "RED SEA · ATTACK", "Farasan pier hit", "Limited damage reported.", "REPORTED"),
]
ALSO = [
    (14, "Gambia roll: 1.15M voters", "CONF"), (15, "Gambia: 7 candidates", "CONF"),
    (16, "Gambia ballots: marbles", "CONF"), (17, "Kaniv dam claim; road shut", "CLAI"),
    (18, "25 cruise missiles fired", "CONF"), (19, "123 drones overnight", "CONF"),
    (20, "F-16 pilot saved by boat", "REPO"), (21, "Iran friendly-fire claim", "CLAI"),
    (22, "US SAM belief on F-16", "CLAI"), (23, "Reko Diq: 950+ secured", "REPO"),
    (24, "Hostages incl. foreigners", "REPO"), (25, "Quantum/AI crypto fears", "REPO"),
    (26, "Araghchi: Iran/US impasse", "REPO"), (27, "Qassem protest campaign", "REPO"),
    (28, "Waltz: WH press secretary", "REPO"), (29, "Artex claim; China denies", "CLAI"),
    (30, "Tanker fires off UAE", "REPO"), (31, "Sarov radiation normal", "REPO"),
    (32, "Grid strikes, then cuts", "CONF"), (33, "Riyadh threat: night 3", "REPO"),
    (34, "2009 Fort Hood: 13 killed", "CONF"), (35, "Execution set, not done", "CONF"),
    (36, "Fujian toll: 26 dead", "CONF"),
]
KPIS = [("26", "Fujian dead"), ("1.15M", "Gambia voters"), ("1961", "last US military\nexecution"), ("123", "drones at\nKyiv/Kaniv"),
        ("4", "killed in\nbarrage"), ("5 + ~30", "Reko Diq dead\n+ hostages"), ("3rd", "night over\nRiyadh")]

def main():
    img = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(img)
    # Masthead: dark plum, date huge and right-weighted (unique luminance profile).
    d.rectangle([0, 0, W, 112], fill=PLUM); d.rectangle([0, 0, 14, 112], fill=RED)
    text(d, (30, 14), "THE DAY IN ONE PAGE", F(SANSB, 17), AMBER)
    text(d, (30, 40), "36 STORIES · 14 PICTURED", F(SANSB, 14), WHITE)
    text(d, (30, 64), "6 REGIONS · STATUS ON EVERY ITEM", F(SANS, 12), (220, 210, 235))
    text(d, (1006, 10), "Saturday", F(SERIF, 44), WHITE, "ra")
    text(d, (1006, 58), "5 December 2026", F(SERIF, 40), AMBER, "ra")
    # Red ticker.
    d.rectangle([0, 112, W, 138], fill=RED)
    text(d, (512, 117), "TUNNEL FIRE 26 DEAD  ·  GAMBIA VOTES WITH MARBLES  ·  KYIV BARRAGE  ·  F-16 DOWN OFF OMAN  ·  BITCOIN <$50K",
         F(SANSB, 14), WHITE, "ma")
    # KPI strip.
    x = 16
    for i, (big, small) in enumerate(KPIS):
        w = 138 if i < 6 else 140
        d.rounded_rectangle([x, 146, x + w, 204], 9, fill=AMBER if i % 2 == 0 else PAPER, outline=INK, width=2)
        text(d, (x + w / 2, 149), big, F(SERIF, 24), INK, "ma")
        for j, line in enumerate(small.split("\n")):
            text(d, (x + w / 2, 178 + j * 11), line, F(SANSB, 10), GREY, "ma")
        x += w + 7
    # Heroes on a deep-teal band.
    d.rectangle([0, 212, W, 448], fill=TEAL)
    text(d, (18, 218), "THE THREE LEADS", F(SANSB, 15), AMBER)
    for i, (n, kind, kick, head, why, status, accent) in enumerate(HEROES):
        x = 16 + i * 336; y = 240
        d.rounded_rectangle([x, y, x + 320, y + 196], 12, fill=PAPER)
        scene(d, kind, x + 10, y + 10, 300, 82); num(d, x + 30, y + 30, n, accent, 16)
        text(d, (x + 12, y + 98), kick, F(SANSB, 11), accent)
        pill(d, x + 216, y + 94, status, accent)
        yy = block(d, x + 12, y + 114, head, F(SERIF, 20), 296, INK, 23, 2)
        block(d, x + 12, yy + 3, why, F(SANS, 12), 296, GREY, 15, 2)
    # Ten pictured cards, alternating tints.
    for i, (n, kind, kick, head, deck, status) in enumerate(CARDS):
        col, row = i % 5, i // 5; x = 16 + col * 200; y = 456 + row * 120
        d.rounded_rectangle([x, y, x + 188, y + 114], 10, fill=PEACH if i % 2 == 0 else MINT, outline=(190, 175, 150), width=1)
        scene(d, kind, x + 8, y + 8, 172, 40); num(d, x + 24, y + 24, n, RED if n % 3 == 0 else TEAL, 12)
        text(d, (x + 8, y + 52), kick, F(SANSB, 8), GREY)
        text(d, (x + 180, y + 52), status, F(SANSB, 8), RED, "ra")
        yy = block(d, x + 8, y + 63, head, F(SANSB, 12), 172, INK, 14, 2)
        block(d, x + 8, yy + 1, deck, F(SANS, 10), 172, GREY, 12, 2)
    # Map (bottom-left, navy) + ALSO (right, two columns).
    my = 700
    d.rounded_rectangle([16, my, 516, my + 196], 12, fill=NAVY)
    text(d, (30, my + 8), "WHERE IT HAPPENED — pins match story numbers", F(SANSB, 12), AMBER)
    # Simplified continents as soft polygons.
    land = (86, 150, 140)
    d.polygon([(44, my + 66), (92, my + 42), (150, my + 44), (172, my + 62), (148, my + 86), (128, my + 104), (104, my + 100), (88, my + 118), (66, my + 98), (42, my + 88)], fill=land)  # N America
    d.polygon([(112, my + 122), (146, my + 120), (152, my + 146), (134, my + 182), (118, my + 176), (106, my + 142)], fill=land)  # S America
    d.polygon([(226, my + 78), (252, my + 62), (292, my + 66), (306, my + 92), (290, my + 140), (266, my + 162), (248, my + 132), (230, my + 108)], fill=land)  # Africa
    d.polygon([(240, my + 52), (292, my + 38), (392, my + 36), (466, my + 48), (486, my + 70), (452, my + 92), (438, my + 118), (420, my + 96), (392, my + 104), (378, my + 132), (362, my + 102), (330, my + 104), (314, my + 84), (282, my + 78), (250, my + 68)], fill=land)  # Eurasia
    d.polygon([(424, my + 140), (474, my + 134), (488, my + 160), (444, my + 174), (424, my + 160)], fill=land)  # Australia
    pins = {1: (440, my + 96), 2: (234, my + 92), 3: (108, my + 88), 4: (304, my + 56), 5: (332, my + 96),
            6: (384, my + 112), 7: (396, my + 84), 8: (196, my + 140), 9: (352, my + 88), 10: (368, my + 100),
            11: (358, my + 52), 12: (290, my + 66), 13: (318, my + 116)}
    for n, (px, py) in pins.items(): num(d, px, py, n, RED, 10)
    text(d, (30, my + 176), "8 = global markets (no single place)", F(SANS, 10), (200, 220, 240))
    ax = 528
    d.rounded_rectangle([ax, my, 1008, my + 196], 12, fill=PAPER, outline=INK, width=2)
    text(d, (ax + 14, my + 8), "ALSO ON SATURDAY — 14–36, each with its status", F(SANSB, 13), INK)
    for i, (n, s, status) in enumerate(ALSO):
        col, row = i // 12, i % 12; x = ax + 12 + col * 236; y = my + 32 + row * 13
        text(d, (x, y), f"{n}.", F(SANSB, 10), RED)
        block(d, x + 26, y, s, F(SANS, 10), 166, INK, 12, 1)
        text(d, (x + 224, y), status, F(SANSB, 8), GREY, "ra")
    # Date check + footer.
    d.rounded_rectangle([16, 904, 640, 962], 10, fill=(255, 236, 190), outline=AMBER, width=2)
    text(d, (30, 910), "DATE CHECK — deliberately left out of the leads:", F(SANSB, 13), INK)
    text(d, (30, 930), "Bolton 6-month sentence, US jobs −6,000, Tunisia 23 dead = 4 Dec finals.", F(SANS, 12), INK)
    text(d, (30, 946), "Hormuz F-16 cause + Kaniv dam = CLAIM, not settled fact.", F(SANS, 12), INK)
    d.rounded_rectangle([652, 904, 1008, 962], 10, fill=PLUM)
    text(d, (666, 910), "HOW TO READ STATUS", F(SANSB, 13), AMBER)
    text(d, (666, 930), "CONFIRMED = established · REPORTED = as reported", F(SANS, 11), WHITE)
    text(d, (666, 946), "CLAIM = disputed / unverified. Scheduled ≠ done.", F(SANS, 11), WHITE)
    text(d, (16, 972), "Sources cross-checked across wire/agency reporting and same-day consensus; numbers shown exactly as reported, ranges kept as ranges.",
         F(SANS, 11), GREY)
    text(d, (16, 990), "One page, one day: Saturday 5 December 2026. Pictures are editorial pictograms, not photographs.", F(SANSB, 12), INK)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True); print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
