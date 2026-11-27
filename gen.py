#!/usr/bin/env python3
"""Render entry.png for news-image-20261126, account b53, layout V51 (DARK THEME).
Fresh build from BUILDER-BRIEF + KANON-20261126 only. 1024x1024, 50 stories.
Palette: deep navy page, lighter navy panels, gold + bright red accents,
white / warm-white text for high contrast. All strings measured with PIL
font metrics; no truncation anywhere.
"""
import hashlib
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette (dark theme) ---
NAVY = (11, 27, 51)        # page background
NAVY2 = (16, 38, 70)       # panel / band
NAVY3 = (22, 48, 90)       # card background
SEA = (8, 20, 38)          # map sea (darker than page)
LAND = (201, 168, 106)     # map land tan/krem
LANDLINE = (150, 122, 74)
GOLD = (242, 193, 78)
GOLD_DK = (214, 164, 40)
RED = (229, 72, 77)        # bright red pins / accents
RED_DK = (142, 31, 36)     # stat strip
WHITE = (245, 241, 230)    # warm white text
MUTED = (185, 198, 218)    # light blue-grey deck text
FAINT = (150, 165, 190)
INK = (11, 27, 51)         # dark text on gold

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)


def tw(font, s):
    return font.getlength(s)


def wrap(font, s, maxw, max_lines=None):
    words = s.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(font, t) <= maxw:
            cur = t
        else:
            assert cur, "single word too wide: %r" % wd
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if max_lines is not None:
        assert len(lines) <= max_lines, "wrap overflow %r -> %d lines: %s" % (s, len(lines), lines)
    for ln in lines:
        assert tw(font, ln) <= maxw, "line too wide: %r" % ln
    assert "\u2026" not in s and "..." not in s, "no ellipsis allowed: %r" % s
    return lines


ASSERTS = []


def check(cond, msg):
    ASSERTS.append((bool(cond), msg))
    assert cond, msg


# --- content: 3 heroes + 10 cards + 37 ALSO = 50 stories ---
HEROES = [
    dict(city="NEW YORK", tag="[C]", kicker="MACY'S THANKSGIVING PARADE",
         head="MACY'S 100TH PARADE POSTPONED BY STORM",
         deck="First weather delay ever; balloons grounded as 60 mph gusts hit New York.",
         why="WHY IT MATTERS: America's most beloved Thanksgiving ritual moves to Saturday, and balloon safety rules face a rethink.",
         stat="100TH EDITION  \u00b7  GUSTS 60 MPH  \u00b7  RESCHEDULED SAT 28 NOV 08:30 ET",
         art="balloon"),
    dict(city="STRAIT OF HORMUZ", tag="[CL]", kicker="IRAN WAR  \u00b7  MINES CLAIMED",
         head="IRGC CLAIMS TWO TANKERS HIT BY MINES",
         deck="Supertanker carrying over 2 million barrels said ablaze near Khasab.",
         why="WHY IT MATTERS: The claim widens the Iran war to the world's key oil chokepoint; Brent rose to $93.8 a barrel.",
         stat="2M BARRELS  \u00b7  BRENT $93.8 (+0.9%)  \u00b7  IRAN WAR DAY 272",
         art="tanker"),
    dict(city="GLOBAL MARKETS", tag="[C]", kicker="TRUMP TARIFFS  \u00b7  MARKET VERDICT",
         head="MARKETS REBOUND AS TARIFF SALVO SOFTENS",
         deck="Europe and Asia rise as the US plan for 14 partners spares existing July duties.",
         why="WHY IT MATTERS: The market verdict softens the biggest trade shock of the year, with China facing the top rate of 20%.",
         stat="14 PARTNERS  \u00b7  CHINA 20%  \u00b7  STOXX +1.6%",
         art="chart"),
]

CARDS = [
    dict(city="GAZA", tag="[C]", head="Hamas education deputy killed in overnight strike",
         deck="Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight.",
         stat="9 KILLED \u00b7 3RD NIGHT"),
    dict(city="KYIV", tag="[C]", head="Ballistic strike hits Desnianskyi mall; 7 hurt",
         deck="Desnianskyi mall struck amid 113 drones; 7 hurt overnight.",
         stat="7 HURT \u00b7 113 DRONES"),
    dict(city="BOGOR", tag="[C]", head="Illegal gold mine flood kills 13; 13 missing",
         deck="Miners trapped 100 m underground after heavy rain in Bogor.",
         stat="13 DEAD \u00b7 13 MISSING"),
    dict(city="JERUSALEM", tag="[C]", head="Judge urges Netanyahu bribery charge dropped",
         deck="Court urges prosecutors to drop Case 4000, the only bribery count.",
         stat="CASE 4000 \u00b7 BRIBERY COUNT"),
    dict(city="PYONGYANG", tag="[C]", head="Kim tours nuclear plant, urges tactical nukes",
         deck="State media Thu: Kim pushes wider use of tactical nuclear arms.",
         stat="TACTICAL NUKES PUSH"),
    dict(city="WASHINGTON", tag="[CL]", head="FCC clears SpaceX orbital data centers",
         deck="Up to 1m orbital compute modules authorised; approved 25 Nov.",
         stat="1M SATELLITES \u00b7 25 NOV"),
    dict(city="LONDON", tag="[C]", head="UK net migration falls to 77,000",
         deck="Lowest since 1997 outside the pandemic, ONS figures show.",
         stat="77,000 \u00b7 LOWEST SINCE 1997"),
    dict(city="MOSCOW", tag="[C]", head="Russia approves record military budget",
         deck="Record post-Soviet military budget approved as the war drags on.",
         stat="RECORD MILITARY BUDGET"),
    dict(city="BANGKOK", tag="[C]", head="Bangkok oil depot blast injures 7",
         deck="Blast at Bangkok oil depot injures 7; fire out in about 30 minutes.",
         stat="7 HURT \u00b7 FIRE OUT ~30 MIN"),
    dict(city="COLOGNE", tag="[C]", head="2 held over German synagogue plot",
         deck="Iraqi suspects held in Cologne and Heidelberg over March plot.",
         stat="2 HELD \u00b7 MARCH PLOT"),
]

ALSO = [
    "Philadelphia's oldest Thanksgiving parade also cancelled [C]",
    "NBC to air the 2025 parade on Thursday morning [C]",
    "NYC bars balloons over 23 mph sustained wind [C]",
    "High wind warning for NYC from 10:00 Thu [C]",
    "UKMTO logs blast 50 nm west of Dubai; crew safe [C]",
    "UKMTO warning covers blast 18 nm east of Khasab - 25 Nov [CL]",
    "Saudi defences down 2 missiles headed for Riyadh - 25 Nov [CL]",
    "Houthis claim Ras Tanura refinery strike - 25 Nov [CL]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "WTI up 0.2% to $83.32 [C]",
    "Brent closed Wed +3.5% at $94.61 [C]",
    "Gold at $3,572 an ounce, down 0.2% [C]",
    "Dollar flat at 103.71 [C]",
    "Nvidia falls 3.91% to $149.30 [C]",
    "Nvidia $2.3tn below October peak [C]",
    "S&P and Nasdaq futures up 0.5% on Thanksgiving [C]",
    "Indonesia faces 18% US levy in new salvo [C]",
    "EU faces 15% tariff; Vietnam 20%, or 35% if talks fail [C]",
    "Tariff hearings set for 25 Jan; rollout likely Feb/Mar [R]",
    "Kushner calls Putin 'grandmaster of politics' [C]",
    "Belarus offers to fly Zelensky to Moscow; he declines [C]",
    "Merz warns Russian ambition goes beyond Ukraine [C]",
    "Estonia decides to close its border [C]",
    "UK on alert over drone threat to air bases [C]",
    "Eisenkot seals first Israel coalition deal [C]",
    "UN rights chief warns of Gaza atrocities [C]",
    "Couple killed in Kharkiv flat; 18 wounded in Kryvyi Rih [C]",
    "Ukraine drones hit Savasleyka airbase; 5 jets damaged [C]",
    "Pump station ablaze in Bashkortostan, 1,300 km from border [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Russia claims Kyiv strikes hit drone-linked sites [CL]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Copernicus confirms longest stretch above 2C warming [C]",
    "US Bitcoin funds hit record $4.94bn [C]",
]

DATECHECK = [
    "DATE CHECK \u2014 Today is Thursday 26 November 2026. Every story below happened or was first reported that day.",
    "NOT 26 NOV: COP31 collapse (22 Nov) \u00b7 Shenzhou-24 (25 Nov) \u00b7 Cairo tanker fire (25 Nov) \u00b7 Cartagena hostages (25 Nov) \u00b7 UK energy +26% (25 Nov) \u00b7 Huawei verdict (24 Nov).",
]
TIMELINE = "THU 26 NOV \u2014 10:00 NYC wind warning begins \u00b7 Macy's moves to Sat 08:30 \u00b7 IRGC mine claim \u00b7 Markets rebound \u00b7 Gaza strike overnight \u00b7 Kyiv mall hit"
FOOTER1 = "[C] CONFIRMED  \u00b7  [R] REPORTED  \u00b7  [CL] CLAIM / 25 NOV EVENT"
FOOTER2 = "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA  \u2014  All stories 26 Nov 2026 unless noted  \u00b7  50 STORIES"

# map pins: (label, lon, lat, dot dx, dot dy) — dot dx/dy stagger the drawn
# dot from its true projection. Label boxes are placed greedily from a
# candidate list (first offset passing every final-box assert wins).
PINS = [
    ("1 NEW YORK", -74.0, 40.7, -10, -14),
    ("2 WASHINGTON", -77.0, 38.9, 12, 12),
    ("3 LONDON", -0.1, 51.5, 0, 0),
    ("4 COLOGNE", 7.0, 50.9, 0, 0),
    ("5 KYIV", 30.5, 50.4, 0, 0),
    ("6 MOSCOW", 37.6, 55.7, 0, 0),
    ("7 GAZA", 34.5, 31.5, -24, 14),
    ("8 JERUSALEM", 35.2, 31.8, 24, -12),
    ("9 HORMUZ", 56.5, 26.6, 0, 0),
    ("10 BANGKOK", 100.5, 13.75, 0, 0),
    ("11 PYONGYANG", 125.75, 39.0, 0, 0),
    ("12 BOGOR", 106.8, -6.6, 0, 0),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-80, 73), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35), (-80, 32), (-85, 29), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20), (-45, -25), (-55, -35), (-65, -45), (-70, -55), (-75, -40), (-80, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 70), (40, 68), (45, 60), (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (19, 42), (12, 44), (8, 44), (3, 42), (0, 38), (-6, 36)],
    [(30, 70), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 66), (162, 60), (158, 52), (150, 59), (142, 55), (140, 45), (135, 43), (130, 38), (127, 35), (122, 32), (120, 28), (115, 22), (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (92, 21), (88, 22), (85, 19), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (65, 25), (60, 25), (57, 26), (54, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 28), (38, 25), (35, 29), (34, 31), (30, 36), (27, 37), (26, 38), (30, 40), (35, 42), (40, 45), (42, 50), (45, 55), (48, 60), (50, 65), (45, 68), (40, 70)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -19), (142, -15), (140, -17), (135, -12), (130, -13), (125, -14), (120, -20), (114, -21)],
]


# --- art: each drawn on its own layer sized to its box, then pasted (clamped) ---
def art_balloon(w, h):
    im = Image.new("RGB", (w, h), (14, 34, 66))
    d = ImageDraw.Draw(im)
    d.ellipse([8, h - 26, w - 8, h - 8], fill=(30, 58, 100))
    for cx, cy, rx, ry, col in [(70, 62, 34, 44, (229, 72, 77)),
                                (150, 48, 30, 52, (242, 193, 78)),
                                (215, 66, 28, 40, (90, 160, 220))]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)
        d.ellipse([cx - rx // 2, cy - ry + 8, cx + rx // 2, cy + ry - 8], fill=(245, 241, 230))
        d.line([cx - 8, cy + ry, cx - 4, cy + ry + 12], fill=col, width=2)
        d.line([cx + 8, cy + ry, cx + 4, cy + ry + 12], fill=col, width=2)
    d.rectangle([0, h - 14, w, h], fill=(245, 241, 230))
    for x in range(20, w, 44):
        d.line([x, h - 14, x, h - 4], fill=(150, 165, 190), width=2)
    return im


def art_tanker(w, h):
    im = Image.new("RGB", (w, h), (8, 20, 38))
    d = ImageDraw.Draw(im)
    for y in range(0, h, 9):
        d.line([0, y, w, y], fill=(12, 30, 56), width=2)
    d.polygon([(18, 78), (w - 18, 78), (w - 40, 104), (40, 104)], fill=(24, 24, 30))
    d.rectangle([18, 78, w - 18, 86], fill=(229, 72, 77))
    d.rectangle([w - 92, 52, w - 58, 78], fill=(200, 200, 210))
    d.rectangle([w - 86, 40, w - 64, 52], fill=(200, 200, 210))
    for cx, cy, r, col in [(86, 46, 26, (255, 140, 40)), (118, 56, 18, (255, 90, 30)),
                           (64, 62, 14, (255, 190, 60)), (140, 66, 10, (255, 120, 40))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([176, 92, 196, 112], fill=(60, 60, 70))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([186 + 9 * math.cos(a), 102 + 9 * math.sin(a),
                186 + 15 * math.cos(a), 102 + 15 * math.sin(a)], fill=(242, 193, 78), width=2)
    return im


def art_chart(w, h):
    im = Image.new("RGB", (w, h), (14, 34, 66))
    d = ImageDraw.Draw(im)
    for x in range(0, w, 28):
        d.line([x, 0, x, h], fill=(22, 48, 90), width=1)
    for y in range(0, h, 22):
        d.line([0, y, w, y], fill=(22, 48, 90), width=1)
    pts = [(12, 96), (52, 88), (92, 92), (132, 70), (172, 74), (212, 46), (238, 30)]
    d.line(pts, fill=GOLD, width=4)
    d.polygon([(238, 30), (224, 34), (236, 44)], fill=GOLD)
    for x, y in pts:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(245, 241, 230))
    for i, bh in enumerate([18, 26, 22, 34, 44]):
        x0 = 30 + i * 42
        d.rectangle([x0, h - 8 - bh, x0 + 22, h - 8], fill=(90, 160, 220))
    return im


ART = {"balloon": art_balloon, "tanker": art_tanker, "chart": art_chart}


def draw_hero(d, img, hero, y0, hgt):
    x0, x1 = 8, 1016
    d.rectangle([x0, y0, x1, y0 + hgt], fill=NAVY3, outline=GOLD_DK, width=1)
    aw, ah = 250, hgt
    img.paste(ART[hero["art"]](aw, ah), (x0, y0))
    d.line([x0 + aw, y0, x0 + aw, y0 + hgt], fill=GOLD_DK, width=2)
    tx = x0 + aw + 12
    twd = x1 - tx - 10
    fk, fh, fd, fw, fs = f(11, True), f(18, True), f(11), f(11), f(12, True)
    kick = "%s \u00b7 %s \u00b7 %s" % (hero["city"], hero["kicker"], hero["tag"])
    check(tw(fk, kick) <= twd, "hero kicker wide: %s" % kick)
    d.text((tx, y0 + 7), kick, font=fk, fill=GOLD)
    hl = wrap(fh, hero["head"], twd, max_lines=1)
    d.text((tx, y0 + 25), hl[0], font=fh, fill=WHITE)
    deck = wrap(fd, hero["deck"], twd, max_lines=2)
    yy = y0 + 48
    for ln in deck:
        d.text((tx, yy), ln, font=fd, fill=MUTED)
        yy += 13
    why = wrap(fw, hero["why"], twd, max_lines=2)
    check(hero["why"].endswith("."), "WHY must end with period")
    check(1 <= len(why) <= 2, "WHY must be 1-2 lines: %s" % hero["why"])
    wy = y0 + 76
    for ln in why:
        d.text((tx, wy), ln, font=fw, fill=WHITE)
        wy += 13
    why_bottom = wy - 1
    stat_top = y0 + hgt - 18
    check(stat_top - why_bottom >= 6,
          "WHY/stat gap %d in hero %s" % (stat_top - why_bottom, hero["city"]))
    d.rectangle([tx, stat_top, x1 - 2, y0 + hgt - 2], fill=GOLD)
    st = hero["stat"]
    check(tw(fs, st) <= twd, "hero stat wide: %s" % st)
    d.text((tx + 6, stat_top + 2), st, font=fs, fill=INK)
    return why_bottom, stat_top


def draw_card(d, card, num, x0, y0, cw, ch):
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=NAVY3, outline=(60, 90, 140), width=1)
    d.rectangle([x0, y0, x0 + cw, y0 + 3], fill=GOLD)
    fk, fh, fd, fs = f(10, True), f(12, True), f(10), f(10, True)
    pad = 8
    iw = cw - 2 * pad
    kick = "%02d  %s \u00b7 %s" % (num, card["city"], card["tag"])
    check(tw(fk, kick) <= iw, "card kicker wide: %s" % kick)
    d.text((x0 + pad, y0 + 8), kick, font=fk, fill=GOLD)
    head = wrap(fh, card["head"], iw, max_lines=2)
    yy = y0 + 24
    for ln in head:
        d.text((x0 + pad, yy), ln, font=fh, fill=WHITE)
        yy += 14
    deck = wrap(fd, card["deck"], iw, max_lines=2)
    dy = yy + 2
    for ln in deck:
        d.text((x0 + pad, dy), ln, font=fd, fill=MUTED)
        dy += 12
    deck_bottom = dy - 1
    stat_top = y0 + ch - 17
    check(deck_bottom + 3 <= stat_top,
          "card %d deck/stat gap %d" % (num, stat_top - deck_bottom))
    d.rectangle([x0 + 1, stat_top, x0 + cw - 1, y0 + ch - 1], fill=RED_DK)
    check(tw(fs, card["stat"]) <= iw, "card stat wide: %s" % card["stat"])
    d.text((x0 + pad, stat_top + 2), card["stat"], font=fs, fill=WHITE)
    return deck_bottom, stat_top


# --- map ---
MAP_Y0, MAP_Y1 = 680, 800
HDR_H = 18


def proj(lon, lat):
    x = 16 + (lon + 170.0) / 360.0 * 992.0
    y = MAP_Y0 + HDR_H + (75.0 - lat) / 130.0 * (MAP_Y1 - MAP_Y0 - HDR_H)
    return x, y


def rect_dist(px, py, box):
    dx = max(box[0] - px, 0, px - box[2])
    dy = max(box[1] - py, 0, py - box[3])
    return math.hypot(dx, dy)


def boxes_disjoint(a, b, gap=2):
    return a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1]


def draw_map(d, img):
    d.rectangle([8, MAP_Y0, 1016, MAP_Y1], fill=SEA, outline=GOLD_DK, width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LANDLINE)
    # header LAST, on a solid band above the land (b31/b41/b48 lesson)
    d.rectangle([8, MAP_Y0, 1016, MAP_Y0 + HDR_H], fill=NAVY)
    d.line([8, MAP_Y0 + HDR_H, 1016, MAP_Y0 + HDR_H], fill=GOLD_DK, width=1)
    fh = f(11, True)
    hdr = "WHERE IT HAPPENED \u00b7 12 PINS"
    check(tw(fh, hdr) <= 500, "map header wide")
    d.text((14, MAP_Y0 + 3), hdr, font=fh, fill=GOLD)
    leg = "RED DOT = STORY SITE"
    fl = f(10)
    check(tw(fl, leg) <= 300, "map legend wide")
    d.text((1016 - tw(fl, leg) - 10, MAP_Y0 + 4), leg, font=fl, fill=MUTED)
    fl2 = f(9, True)
    dots = []
    for label, lon, lat, ddx, ddy in PINS:
        tx, ty = proj(lon, lat)
        dots.append((label, tx + ddx, ty + ddy, tx, ty))
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            dd = math.hypot(dots[i][1] - dots[j][1], dots[i][2] - dots[j][2])
            check(dd >= 18, "dots too close: %s vs %s %.1f" % (dots[i][0], dots[j][0], dd))
    # greedy label placement over candidate offsets (b50 lesson: the FINAL
    # boxes must pass; the search below only accepts a passing placement)
    cands = []
    for dy in (-30, -16, 16, 30, -44, 44):
        for dx in (6, -14, 26, -34, 46, -54, 66, -74, 86, -94, 106, -114):
            cands.append((dx, dy))
    cands.sort(key=lambda c: (max(abs(c[0]), abs(c[1])), abs(c[0]) + abs(c[1])))
    boxes = []
    for label, cx, cy, tx, ty in dots:
        lw = tw(fl2, label)
        placed = None
        for dx, dy in cands:
            bx, by = cx + dx, cy + dy
            box = (bx - 2, by - 2, bx + lw + 2, by + 11)
            if not (8 <= box[0] and box[2] <= 1016 and MAP_Y0 <= box[1] and box[3] <= MAP_Y1):
                continue
            if any(not boxes_disjoint(box, b[1]) for b in boxes):
                continue
            if any(rect_dist(dx2, dy2, box) < 17 for _, dx2, dy2, _, _ in dots):
                continue
            placed = box
            break
        check(placed is not None, "no label placement found for %s" % label)
        boxes.append((label, placed))
    for label, cx, cy, tx, ty in dots:
        if cx != tx or cy != ty:
            d.line([tx, ty, cx, cy], fill=GOLD, width=1)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=1)
        num = label.split()[0]
        nf = f(8, True)
        d.text((cx - tw(nf, num) / 2, cy - 5), num, font=nf, fill=WHITE)
    for (label, box), (_, cx, cy, _, _) in zip(boxes, dots):
        # short leader from dot edge to the label box
        ex = min(max(cx, box[0]), box[2])
        ey = min(max(cy, box[1]), box[3])
        d.line([cx, cy, ex, ey], fill=GOLD, width=1)
        d.rectangle(box, fill=NAVY)
        d.text((box[0] + 2, box[1] + 2), label, font=fl2, fill=WHITE)
    # pixel scan: no red dot pixels inside any final label box
    px = img.load()
    for label, box in boxes:
        for x in range(int(box[0]), int(box[2]) + 1):
            for y in range(int(box[1]), int(box[3]) + 1):
                r, g, b = px[x, y][:3]
                check(not (r > 180 and g < 110 and b < 110),
                      "red pixel inside label %s at (%d,%d)" % (label, x, y))
    return dots, boxes


def dup_scan():
    def toks(s):
        out = set()
        for w in s.lower().replace("'", "").split():
            w = w.strip(".,;:!?()")
            if len(w) >= 4 and w not in ("with", "from", "that", "this", "over", "into", "after", "before"):
                out.add(w)
        return out
    hero_txt = []
    for hh in HEROES:
        hero_txt.append((hh["city"] + " hero", toks(hh["head"] + " " + hh["deck"] + " " + hh["why"] + " " + hh["stat"])))
    card_txt = [(c["city"] + " card", toks(c["head"] + " " + c["deck"] + " " + c["stat"])) for c in CARDS]
    also_toks = [toks(a) for a in ALSO]
    flags = []
    for i, a in enumerate(ALSO):
        for name, t in hero_txt + card_txt:
            shared = also_toks[i] & t
            if len(shared) >= 3:
                flags.append("ALSO %d vs %s: %s" % (i + 1, name, sorted(shared)))
        for j in range(i):
            shared = also_toks[i] & also_toks[j]
            if len(shared) >= 3:
                flags.append("ALSO %d vs ALSO %d: %s" % (i + 1, j + 1, sorted(shared)))
    check(not flags, "dup-scan flags: %s" % flags)
    blob = " ".join([h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"] for h in HEROES]
                    + [c["head"] + " " + c["deck"] for c in CARDS] + ALSO).lower()
    check("third senior" not in blob, "banned phrase: third senior")
    check("bangchak" not in blob, "banned word: Bangchak")
    check(blob.count("ras tanura") == 1, "Ras Tanura count %d" % blob.count("ras tanura"))
    check(blob.count("philadelphia") == 1, "Philadelphia count %d" % blob.count("philadelphia"))
    check("savasleyka" not in (CARDS[1]["head"] + " " + CARDS[1]["deck"]).lower(),
          "Savasleyka leaked into KYIV card")
    check(blob.count("savasleyka") == 1, "Savasleyka count %d" % blob.count("savasleyka"))
    check(HEROES[0]["tag"] == "[C]" and HEROES[1]["tag"] == "[CL]" and HEROES[2]["tag"] == "[C]",
          "hero tags wrong")
    check(len(HEROES) + len(CARDS) + len(ALSO) == 50, "story count != 50")


def render():
    check(len(ALSO) == 37, "ALSO count %d" % len(ALSO))
    dup_scan()
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # masthead — divider must clear the date text (b53 zoom-check defect:
    # old divider at y=56 cut through date text drawn at y=46). Geometry is
    # measured, not eyeballed: date bbox bottom 55, divider 60, band 62-90,
    # datecheck lines at y=63/76 (bboxes 65-76 / 78-89, inside the band and
    # clear of hero top y=92). The task's suggested 66/80 was checked first
    # and REJECTED: line 2 bbox bottom lands at y=93, crossing hero top 92.
    ft, fd1, fd2 = f(32, True), f(14, True), f(11, True)
    title = "THE WORLD IN ONE DAY"
    check(tw(ft, title) <= 640, "masthead title wide")
    d.text((8, 8), title, font=ft, fill=GOLD)
    title_bbox = d.textbbox((8, 8), title, font=ft)
    date_str = "THURSDAY 26 NOVEMBER 2026"
    date_y, divider_y = 42, 60
    band_y0, band_y1 = 62, 90
    hero_top = 92
    date_bbox = d.textbbox((8, date_y), date_str, font=fd1)
    check(date_bbox[1] > title_bbox[3] + 2,
          "date text top %d must clear title bottom %d" % (date_bbox[1], title_bbox[3]))
    check(date_bbox[3] < divider_y - 2,
          "date text bottom %d must clear divider %d by >=2px" % (date_bbox[3], divider_y))
    check(divider_y < band_y0,
          "divider y %d must be above DATE CHECK band top %d" % (divider_y, band_y0))
    d.text((8, date_y), date_str, font=fd1, fill=WHITE)
    r1 = "50 STORIES \u00b7 10 REGIONS"
    r2 = "NEWS-IMAGE-20261126"
    d.text((1016 - tw(fd1, r1), 10), r1, font=fd1, fill=GOLD)
    d.text((1016 - tw(fd2, r2), 30), r2, font=fd2, fill=MUTED)
    d.line([8, divider_y, 1016, divider_y], fill=GOLD_DK, width=1)
    # date check band
    d.rectangle([8, band_y0, 1016, band_y1], fill=NAVY2)
    fdc = f(11)
    dc_ys = [63, 76]
    for i, line in enumerate(DATECHECK):
        check(tw(fdc, line) <= 1000, "datecheck line %d wide: %.1f" % (i, tw(fdc, line)))
        dc_bbox = d.textbbox((12, dc_ys[i]), line, font=fdc)
        check(dc_bbox[1] >= band_y0 and dc_bbox[3] <= band_y1,
              "datecheck line %d bbox %s must fit band [%d,%d]" % (i, dc_bbox, band_y0, band_y1))
        check(dc_bbox[3] < hero_top,
              "datecheck line %d bottom %d must clear hero top %d" % (i, dc_bbox[3], hero_top))
        d.text((12, dc_ys[i]), line, font=fdc, fill=WHITE if i == 0 else MUTED)
    # heroes: 3 stacked full-width bands
    ys = [92, 219, 346]
    for hero, y0 in zip(HEROES, ys):
        draw_hero(d, img, hero, y0, 124)
    # cards 2x5
    for idx, card in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x0 = 8 + col * 203
        y0 = 474 + row * 103
        draw_card(d, card, idx + 1, x0, y0, 197, 99)
    # map
    draw_map(d, img)
    # ALSO 3 columns
    fa, fh2 = f(9), f(11, True)
    d.text((8, 806), "MORE BRIEFS \u00b7 37", font=fh2, fill=GOLD)
    d.line([180, 811, 1016, 811], fill=GOLD_DK, width=1)
    cols = [ALSO[i::3] for i in range(3)]
    # re-split as contiguous chunks 13/12/12 for column reading order
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    for ci, col in enumerate(cols):
        x = 8 + ci * 340
        for ri, item in enumerate(col):
            n = 13 * 0 + (sum(len(c) for c in cols[:ci]) + ri + 1)
            num = "%02d  " % n
            check(tw(fa, num + item) <= 324, "ALSO item wide: %s" % item)
            d.text((x, 822 + ri * 10.4), num, font=fa, fill=GOLD)
            d.text((x + tw(fa, num), 822 + ri * 10.4), item, font=fa, fill=WHITE)
    # timeline + footer
    ftl, fft = f(10), f(10)
    check(tw(ftl, TIMELINE) <= 1000, "timeline wide")
    d.text((12, 962), TIMELINE, font=ftl, fill=MUTED)
    d.line([8, 978, 1016, 978], fill=GOLD_DK, width=1)
    check(tw(fft, FOOTER1) <= 1000 and tw(fft, FOOTER2) <= 1000, "footer wide")
    d.text((12, 984), FOOTER1, font=fft, fill=GOLD)
    d.text((12, 1000), FOOTER2, font=fft, fill=MUTED)
    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    check(img.size == (1024, 1024), "size wrong")
    check(len(data) <= 1048576, "file too big: %d" % len(data))
    print("sha256=%s" % hashlib.sha256(data).hexdigest())
    print("bytes=%d" % len(data))
    print("asserts=%d passed" % len(ASSERTS))
    print("stories=%d (3 heroes + 10 cards + 37 ALSO)" % (len(HEROES) + len(CARDS) + len(ALSO)))


if __name__ == "__main__":
    render()
