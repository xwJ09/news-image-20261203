#!/usr/bin/env python3
"""Draw the news-image-20261203 v2 (FULL-DAY edition) front page.

Newspaper front page, 1024x1024 PNG, PIL. Deterministic: no randomness,
no timestamps, no network. Run: python3 draw_image.py [out.png]
Writes entry.png next to this file by default.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 16  # margin

PAPER = (250, 246, 238)
INK = (26, 26, 26)
GREY = (90, 88, 82)
LIGHT = (226, 220, 208)
RED = (185, 28, 28)
BLUE = (30, 58, 95)
TEAL = (14, 90, 86)
GOLD = (146, 100, 16)
GREEN = (34, 110, 60)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting width px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading=None, align="left", width=None):
    if leading is None:
        leading = fnt.size + 2
    for ln in lines:
        if align == "center":
            tw = draw.textlength(ln, font=fnt)
            draw.text((x + (width - tw) / 2, y), ln, font=fnt, fill=fill)
        else:
            draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tag_color(tag):
    return {
        "CONFIRMED": GREEN,
        "OFFICIAL": BLUE,
        "REPORTED": (120, 80, 10),
        "CLAIM": RED,
        "ONGOING": (120, 60, 140),
        "PENDING": GREY,
    }.get(tag, GREY)


# ---------------------------------------------------------------- stories
# (num, headline, body, tag, source, region, field, lon, lat)
# lon/lat None => no map pin (global story).
LEADS = [
    (1, "NVIDIA CEO GRILLED BY SENATE",
     "Jensen Huang admits for the first time Nvidia chips are being smuggled to "
     "China; senators of both parties call him a liar and a security risk; shares -1.3%.",
     "CONFIRMED", "Reuters · AP", "N. AMERICA", "TECH", -77.0, 38.9),
    (2, "BITCOIN CRASHES 14%, LOWEST SINCE AUG 2024",
     "Bitcoin falls nearly 14% on Thursday to its lowest since August 2024; the "
     "crypto market value drops below $2 trillion after an NSA encryption warning.",
     "CONFIRMED", "Reuters Breakingviews · CNN", "GLOBAL", "CRYPTO", None, None),
    (3, "HOUTHI MISSILE HITS RIYADH",
     "Saudi defences destroy a Houthi cruise missile over the capital at 01:59; "
     "debris falls on an office tower in Olaya, injuring four.",
     "CONFIRMED", "Saudi Civil Defence · Reuters", "MIDDLE EAST", "CONFLICT", 46.7, 24.6),
]

MIDS = [
    (4, "KIM ENDS FIRST STATE VISIT IN 44 YEARS",
     "Kim Jong Un heads home by train after a state visit to China, the first by a "
     "North Korean leader in 44 years.",
     "REPORTED", "Yonhap · KCNA", "ASIA", "POLITICS", 116.4, 39.9),
    (5, "INDONESIA TO CUT STATE FIRMS TO 70",
     "President Prabowo says Danantara will shrink state-owned firms from ~1,000 to ~70 by 2027.",
     "OFFICIAL", "Prabowo · Reuters", "ASIA", "ECONOMY", 106.8, -6.2),
    (6, "KYIV MALL HIT, 4 KILLED",
     "Russian strike hits the Oasis mall in Obolon; 4 killed, 20 taken to hospital; a fifth dies elsewhere in Kyiv.",
     "CONFIRMED", "Reuters · AP", "EUROPE", "CONFLICT", 30.5, 50.45),
    (7, "US JOBLESS CLAIMS LOWEST SINCE 1969",
     "Initial claims fall 10,000 to 181,000, the lowest since May 1969; Thanksgiving-week noise flagged.",
     "CONFIRMED", "Reuters", "N. AMERICA", "ECONOMY", -77.0, 38.9),
    (8, "S. KOREA EX-FIRST LADY'S 5-YR TERM FINAL",
     "Kim Keon Hee's 5-year term upheld; total 9 years.",
     "CONFIRMED", "Yonhap · Reuters", "ASIA", "JUSTICE", 126.97, 37.57),
    (9, "DENMARK SIGNS FRENCH NUCLEAR PACT",
     "Frederiksen meets Macron in Paris and signs a declaration of intent on nuclear-deterrence cooperation.",
     "CONFIRMED", "Reuters", "EUROPE", "DEFENCE", 2.35, 48.85),
    (10, "JAPAN SERVICES PMI 50.9",
     "Growth slows to a six-month low in November; confidence at its lowest since early Covid.",
     "CONFIRMED", "S&P Global · Reuters", "ASIA", "ECONOMY", 139.7, 35.7),
    (11, "ASIAN MARKETS RALLY, DAY 6",
     "MSCI Asia-Pacific +0.2%, Nikkei +0.5%, Korea +0.8% as the rally runs to a sixth day.",
     "CONFIRMED", "Reuters", "ASIA", "MARKETS", 114.2, 22.3),
    (12, "DONCIC TRIPLE-DOUBLE LIFTS LAKERS",
     "Luka Doncic: 45 pts, 12 reb, 11 ast, 5 stl as the Lakers beat the Pelicans 129-123.",
     "CONFIRMED", "AP", "N. AMERICA", "SPORT", -118.2, 34.0),
    (13, "WEMBANYAMA 34, SPURS RALLY",
     "Victor Wembanyama scores 34 with 11 rebounds; Dylan Harper adds 31 in a 120-109 win.",
     "CONFIRMED", "AP", "N. AMERICA", "SPORT", -98.5, 29.4),
    (14, "76ERS 18-5, BEAT NUGGETS",
     "Maxey and Edgecombe score 26 each as a depleted Philadelphia beats Denver 119-103.",
     "CONFIRMED", "AP", "N. AMERICA", "SPORT", -75.2, 40.0),
    (15, "NEPAL DECLARES 3,915 FLOOD DEAD",
     "Nepal declares dead 3,915 people missing since the August floods, incl. 623 foreigners.",
     "REPORTED", "AP · Reuters", "ASIA", "DISASTER", 85.3, 27.7),
]

ALSO = [
    (16, "US SCHOOL LUNCH RULES", "REPORTED", "N. AMERICA", -77.0, 38.9),
    (17, "PARAGUAY LADY CHARGED", "REPORTED", "S. AMERICA", -57.6, -25.3),
    (18, "BBC LOSES TRUMP APPEAL", "REPORTED", "EUROPE", -0.1, 51.5),
    (19, "FLIPKART GETS NEW CEO", "REPORTED", "ASIA", 77.6, 13.0),
    (20, "NORTHERN STAR $25.6BN", "REPORTED", "OCEANIA", 115.9, -31.95),
    (21, "US AUTHORISES SYRIA AID", "REPORTED", "MIDDLE EAST", 36.3, 33.5),
    (22, "INDIA EXPANDS PARLIAMENT", "REPORTED", "ASIA", 77.2, 28.6),
    (23, "THAKSIN ACQUITTAL UPHELD", "REPORTED", "ASIA", 100.5, 13.75),
    (24, "MALAYSIA BUSTS DRUG RING", "REPORTED", "ASIA", 101.7, 3.1),
    (25, "HAITI OPENS NEW HOSPITAL", "REPORTED", "N. AMERICA", -72.3, 18.5),
    (26, "NJ MAN KILLS 3, DIES", "REPORTED", "N. AMERICA", -74.5, 40.0),
    (27, "POPE CONFIRMS SSPX BAN", "REPORTED", "EUROPE", 12.45, 41.9),
    (28, "UN DROPS CAMEROON AID", "REPORTED", "AFRICA", 11.5, 3.85),
    (29, "MEXICO CARTEL BOMBS", "REPORTED", "N. AMERICA", -99.1, 19.4),
    (30, "WEST BANK CHURCHES HIT", "REPORTED", "MIDDLE EAST", 35.2, 31.9),
    (31, "RUSSIA SEEKS LOCAL TRUCE", "REPORTED", "EUROPE", 35.2, 47.85),
    (32, "OPENAI ACES UK CYBER TEST", "REPORTED", "EUROPE", -0.1, 51.5),
    (33, "GAIA MAPS MILKY WAY", "REPORTED", "GLOBAL", None, None),
    (34, "UNESCO ADDS HERITAGE", "REPORTED", "GLOBAL", 2.35, 48.85),
    (35, "LA WILDLIFE CROSSING", "REPORTED", "N. AMERICA", -118.2, 34.0),
    (36, "IRAN SHIP SINKS, 11 LOST", "REPORTED", "ASIA", 50.0, 42.0),
    (37, "41 ELEPHANTS DIE", "REPORTED", "AFRICA", 25.9, -24.6),
    (38, "CAMBODIA AIDS UKRAINE", "REPORTED", "ASIA", 104.9, 11.55),
    (39, "COURT SPLIT ON GUN BAN", "REPORTED", "N. AMERICA", -77.0, 38.9),
    (40, "NETS SILENCE THUNDER", "CONFIRMED", "N. AMERICA", -97.5, 35.5),
    (41, "SUNS BEAT KINGS 116-101", "CONFIRMED", "N. AMERICA", -121.5, 38.6),
    (42, "IRGC: TANKER HIT MINE", "CLAIM", "MIDDLE EAST", 56.5, 26.5),
    (43, "24,000 VATICAN CASES", "REPORTED", "EUROPE", 12.45, 41.9),
    (44, "NOVEMBER HEAT RECORD", "REPORTED", "GLOBAL", None, None),
    (45, "RECORD-STRONG EL NINO", "REPORTED", "GLOBAL", None, None),
    (46, "NASDAQ +0.3%, DOW -0.2%", "CONFIRMED", "N. AMERICA", -74.0, 40.7),
    (47, "TRUMP: WARSH CALLED HIM", "REPORTED", "N. AMERICA", -77.0, 38.9),
]

NUMBERS = [
    ("4", "injured in Riyadh"),
    ("1,000→70", "state firms, Indonesia"),
    ("44", "yrs since last state visit"),
    ("-14%", "Bitcoin, Dec 3 crash"),
    ("181,000", "jobless claims, since 1969"),
    ("3,915", "Nepal flood missing dead"),
]

TIMELINE = [
    ("00:00", "Houthi missile down over Riyadh"),
    ("01:00", "Japan services PMI 50.9 released"),
    ("05:00", "Danantara to cut SOEs to 70"),
    ("13:30", "US jobless claims 181,000 released"),
    ("16:24", "Crypto market value below $2 trillion"),
]

DATE_CHECK = (
    "Every story here happened, or was first reported, on Thursday 3 December 2026. "
    "Deliberately left out (earlier days): Warren Buffett died Tue 1 Dec · Mauritania boat "
    "capsized Tue 1 Dec, 224 dead · Kyiv strikes Wed 2 Dec — separate from the Thu 3 Dec mall "
    "strike, 4 dead · UAE quit the Sudan Quad Wed 2 Dec · US Senate passed Epstein Files "
    "Transparency Act II Wed 2 Dec · Rubio backed Poland missile plan at NATO Wed 2 Dec · "
    "Ford recalled 704,152 SUVs Wed 2 Dec · Nobel Peace Prize chair ousted Wed 2 Dec · UN Horn "
    "of Africa warning Wed 2 Dec · Hormuz tankers hit mines Tue 1 Dec · Nasser Hospital strike "
    "Thu 12 Nov · Haloti Ngata died Mon 30 Nov."
)

SOURCES = ("Sources: Reuters · AP · AFP · Yonhap · KCNA · Bloomberg · S&P Global · Saudi Civil Defence · "
           "BBC · CNN · WMO · Copernicus · NCR")

LEGEND = ("Tags: CONFIRMED = 2+ outlets · OFFICIAL = on the record · REPORTED = one outlet · "
          "CLAIM = one side's word · ONGOING / PENDING = developing")


# ---------------------------------------------------------------- lead art
def art_riyadh(d, x0, y0, w, h):
    """Night sky, towers, interception burst over Riyadh."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(16, 24, 48))
    for sx, sy in [(12, 12), (40, 26), (70, 8), (110, 20), (150, 10), (190, 24),
                   (230, 12), (260, 26), (290, 10), (30, 40), (170, 38), (250, 40)]:
        d.ellipse([x0 + sx - 1, y0 + sy - 1, x0 + sx + 1, y0 + sy + 1], fill=(220, 220, 200))
    # skyline
    base = y0 + h
    for bx, bw, bh in [(0, 34, 34), (38, 26, 52), (68, 30, 40), (102, 22, 58),
                       (128, 34, 30), (166, 26, 46), (196, 30, 36), (230, 26, 50),
                       (260, 30, 32), (294, 26, 44)]:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(38, 52, 84))
        for wy in range(base - bh + 6, base - 4, 10):
            for wx in range(x0 + bx + 5, x0 + bx + bw - 4, 9):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 200, 90))
    # Faisaliah-like tower with orb
    d.rectangle([x0 + w - 52, base - 74, x0 + w - 40, base], fill=(52, 70, 110))
    d.ellipse([x0 + w - 56, base - 86, x0 + w - 36, base - 66], outline=(250, 200, 90), width=2)
    # interception burst
    cx, cy = x0 + w // 2, y0 + 26
    for r, col in [(16, (250, 180, 60)), (11, (250, 220, 120)), (6, (255, 255, 220))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for dx, dy in [(-22, 10), (24, 12), (-8, 22), (14, -14), (0, 24)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(250, 180, 60), width=2)
    # missile trail
    d.line([x0 + 18, y0 + 14, cx - 12, cy - 4], fill=(200, 200, 200), width=2)


def art_nvidia(d, x0, y0, w, h):
    """Capitol dome under a dark sky, green chip in the foreground: Senate grilling."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(18, 28, 52))
    base = y0 + h
    # capitol dome
    cx = x0 + w // 2
    d.pieslice([cx - 42, y0 + 6, cx + 42, y0 + 74], 180, 360, fill=(215, 218, 225))
    d.rectangle([cx - 52, y0 + 40, cx + 52, base - 30], fill=(190, 194, 205))
    for colx in range(cx - 46, cx + 44, 14):
        d.rectangle([colx, y0 + 46, colx + 6, base - 30], fill=(150, 154, 168))
    d.rectangle([cx - 2, y0 - 2, cx + 2, y0 + 8], fill=(250, 200, 90))
    # green chip, bottom right
    chipx, chipy, cs = x0 + w - 108, base - 52, 44
    d.rectangle([chipx, chipy, chipx + cs, chipy + cs], fill=(20, 90, 50))
    d.rectangle([chipx + 6, chipy + 6, chipx + cs - 6, chipy + cs - 6],
                outline=(120, 220, 140), width=2)
    for px in (chipx + 10, chipx + 22, chipx + 34):
        d.line([px, chipy - 8, px, chipy], fill=(200, 200, 200), width=2)
        d.line([px, chipy + cs, px, chipy + cs + 8], fill=(200, 200, 200), width=2)
    # red down arrow over the chip
    ax, ay = chipx - 34, chipy - 6
    d.polygon([(ax, ay), (ax + 16, ay), (ax + 16, ay + 16), (ax + 26, ay + 16),
               (ax + 8, ay + 34), (ax - 10, ay + 16), (ax, ay + 16)], fill=RED)


def art_bitcoin(d, x0, y0, w, h):
    """Orange coin with a B, red crash arrow and a falling chart line."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(24, 20, 16))
    base = y0 + h
    # falling chart line
    pts = [(x0 + 10, y0 + 18), (x0 + 60, y0 + 26), (x0 + 110, y0 + 22),
           (x0 + 160, y0 + 40), (x0 + 210, y0 + 52), (x0 + 260, y0 + 66),
           (x0 + 300, y0 + 76)]
    d.line(pts, fill=(230, 60, 50), width=3)
    for (px, py) in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(230, 60, 50))
    # big coin
    cx, cy, r = x0 + 84, y0 + 52, 30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    d.ellipse([cx - r + 5, cy - r + 5, cx + r - 5, cy + r - 5],
              outline=(255, 210, 140), width=2)
    d.text((cx - 9, cy - 16), "B", font=font(SANS_B, 30), fill=(255, 255, 255))
    # red down arrow, right side
    ax, ay = x0 + w - 66, y0 + 14
    d.polygon([(ax, ay), (ax + 22, ay), (ax + 22, ay + 30), (ax + 36, ay + 30),
               (ax + 11, ay + 56), (ax - 14, ay + 30), (ax, ay + 30)], fill=RED)
    d.text((x0 + w - 96, base - 16), "-14%", font=font(SANS_B, 14), fill=(230, 60, 50))


LEAD_ART = {1: art_nvidia, 2: art_bitcoin, 3: art_riyadh}


# ---------------------------------------------------------------- sections
def section_header(d, img):
    f_small = font(SANS_B, 13)
    f_date = font(SERIF_B, 40)
    f_sub = font(SANS_B, 13)
    y = 10
    draw_lines(d, ["THE WORLD IN ONE PICTURE"], M, y, f_small, GREY,
               align="center", width=W - 2 * M)
    y = 30
    draw_lines(d, ["THURSDAY 3 DECEMBER 2026"], M, y, f_date, INK,
               align="center", width=W - 2 * M)
    y = 76
    draw_lines(d, ["NVIDIA CEO GRILLED BY SENATE  •  BITCOIN CRASHES 14%  •  "
                   "HOUTHI MISSILE HITS RIYADH"], M, y, f_sub, RED,
               align="center", width=W - 2 * M)
    d.line([M, 96, W - M, 96], fill=INK, width=2)
    d.line([M, 99, W - M, 99], fill=INK, width=1)


def section_counts(d, img):
    f_b = font(SANS_B, 14)
    f_r = font(SANS, 11)
    y = 106
    d.text((M, y), "47 STORIES  ·  8 REGIONS  ·  20 FIELDS", font=f_b, fill=INK)
    r = "FULL-DAY EDITION — THE WHOLE OF DECEMBER 3"
    d.text((W - M - d.textlength(r, font=f_b), y), r, font=f_b, fill=RED)
    y = 126
    d.text((M, y), "MIDDLE EAST 4  ·  ASIA 12  ·  EUROPE 7  ·  N. AMERICA 15  ·  "
                   "S. AMERICA 1  ·  AFRICA 2  ·  OCEANIA 1  ·  GLOBAL 5",
           font=f_r, fill=GREY)


def section_timeline(d, img):
    y0, y1 = 148, 184
    d.rectangle([M, y0, W - M, y1], fill=(238, 234, 224))
    d.rectangle([M, y0, W - M, y1], outline=LIGHT, width=1)
    d.text((M + 8, y0 + 11), "THE DAY IN UTC", font=font(SANS_B, 11), fill=INK)
    f_h = font(SANS_B, 11)
    f_t = font(SANS, 9)
    x0 = M + 122
    n = len(TIMELINE)
    cw = (W - M - x0 - 6) // n
    for i, (hh, txt) in enumerate(TIMELINE):
        x = x0 + i * cw
        d.text((x, y0 + 5), hh, font=f_h, fill=RED)
        t = txt
        while d.textlength(t, font=f_t) > cw - 8 and len(t) > 4:
            t = t[:-2]
        if t != txt:
            t = t[:-1] + "…"
        d.text((x, y0 + 20), t, font=f_t, fill=INK)


def section_numbers(d, img):
    y0, y1 = 190, 244
    d.text((M, y0), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=INK)
    f_n = font(SANS_B, 20)
    f_l = font(SANS, 9)
    n = len(NUMBERS)
    cw = (W - 2 * M) // n
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * cw
        d.rectangle([x + 2, y0 + 16, x + cw - 2, y1], fill=(255, 255, 255),
                    outline=LIGHT, width=1)
        tw = d.textlength(num, font=f_n)
        d.text((x + (cw - tw) / 2, y0 + 19), num, font=f_n, fill=RED)
        lab2 = lab
        while d.textlength(lab2, font=f_l) > cw - 10 and len(lab2) > 4:
            lab2 = lab2[:-2]
        if lab2 != lab:
            lab2 = lab2[:-1] + "…"
        tw2 = d.textlength(lab2, font=f_l)
        d.text((x + (cw - tw2) / 2, y0 + 42), lab2, font=f_l, fill=GREY)


def section_leads(d, img):
    y0, y1 = 256, 444
    colw = (W - 2 * M - 16) // 3
    f_h = font(SANS_B, 15)
    f_b = font(SANS, 11)
    f_t = font(SANS_B, 9)
    for i, lead in enumerate(LEADS):
        num, head, body, tag, src, region, field, lon, lat = lead
        x = M + i * (colw + 8)
        d.rectangle([x, y0, x + colw, y1], outline=LIGHT, width=1)
        # art
        LEAD_ART[num](d, x + 1, y0 + 1, colw - 2, 86)
        # number badge
        d.ellipse([x + 8, y0 + 94, x + 30, y0 + 116], fill=RED)
        d.text((x + 14, y0 + 98), str(num), font=font(SANS_B, 13), fill=(255, 255, 255))
        yy = y0 + 94
        lines = wrap(d, head, f_h, colw - 40)
        draw_lines(d, lines[:2], x + 34, yy + 2, f_h, INK, leading=17)
        yy = y0 + 94 + len(lines[:2]) * 17 + 4
        blines = wrap(d, body, f_b, colw - 12)
        yy = draw_lines(d, blines[:3], x + 6, yy, f_b, INK, leading=14)
        d.text((x + 6, y1 - 16), tag, font=f_t, fill=tag_color(tag))
        sw = d.textlength(src, font=f_t)
        d.text((x + colw - 6 - sw, y1 - 16), src, font=f_t, fill=GREY)


def section_mids(d, img):
    y0 = 452
    rows, cols = 4, 3
    colw = (W - 2 * M - 16) // 3
    rowh = 36
    f_h = font(SANS_B, 12)
    f_b = font(SANS, 10)
    f_t = font(SANS_B, 8)
    for i, mid in enumerate(MIDS):
        num, head, body, tag, src, region, field, lon, lat = mid
        r, c = divmod(i, cols)
        x = M + c * (colw + 8)
        y = y0 + r * rowh
        d.text((x, y), str(num) + ".", font=f_h, fill=RED)
        # headline, one line, truncated
        htxt = head
        while d.textlength(htxt, font=f_h) > colw - 24 and len(htxt) > 4:
            htxt = htxt[:-2]
        if htxt != head:
            htxt = htxt[:-1] + "…"
        d.text((x + 22, y), htxt, font=f_h, fill=INK)
        # body, one line, leaving room for the tag at right
        tagw = d.textlength(tag, font=f_t) + 6
        btxt = body
        while d.textlength(btxt, font=f_b) > colw - 22 - tagw and len(btxt) > 4:
            btxt = btxt[:-2]
        if btxt != body:
            btxt = btxt[:-1] + "…"
        d.text((x + 22, y + 16), btxt, font=f_b, fill=GREY)
        tw = d.textlength(tag, font=f_t)
        d.text((x + colw - tw, y + 16), tag, font=f_t, fill=tag_color(tag))
        if r < rows - 1:
            d.line([x, y + rowh - 6, x + colw, y + rowh - 6], fill=LIGHT, width=1)


def section_also(d, img):
    y0 = 602
    d.text((M, y0), "ALSO ON THURSDAY", font=font(SANS_B, 13), fill=INK)
    d.line([M, y0 + 18, W - M, y0 + 18], fill=INK, width=1)
    f_h = font(SANS_B, 10)
    f_t = font(SANS_B, 8)
    cols = 4
    colw = (W - 2 * M - 24) // 4
    rows = 8
    for i, item in enumerate(ALSO):
        num, head, tag, region, lon, lat = item
        c, r = divmod(i, rows)
        x = M + c * (colw + 8)
        y = y0 + 24 + r * 16
        d.text((x, y), str(num) + ".", font=f_h, fill=RED)
        # headline, truncated to fit with tag
        maxw = colw - 24 - 52
        txt = head
        while d.textlength(txt, font=f_h) > maxw and len(txt) > 4:
            txt = txt[:-2]
        if txt != head:
            txt = txt[:-1] + "…"
        d.text((x + 22, y), txt, font=f_h, fill=INK)
        tw = d.textlength(tag, font=f_t)
        d.text((x + colw - tw, y), tag, font=f_t, fill=tag_color(tag))


# ---------------------------------------------------------------- map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 71), (-100, 69), (-88, 68), (-80, 70),
     (-70, 62), (-60, 52), (-65, 44), (-70, 40), (-76, 35), (-80, 28),
     (-84, 30), (-90, 20), (-95, 16), (-100, 18), (-105, 22), (-112, 28),
     (-120, 34), (-125, 42), (-130, 52), (-140, 58), (-155, 58), (-165, 60)],
    # South America
    [(-79, 9), (-72, 11), (-62, 9), (-54, 4), (-50, -2), (-42, -6), (-35, -9),
     (-38, -16), (-41, -23), (-48, -28), (-54, -34), (-58, -38), (-63, -42),
     (-68, -50), (-70, -54), (-74, -50), (-73, -40), (-72, -30), (-78, -20),
     (-80, -10), (-81, -2), (-80, 4)],
    # Europe
    [(-10, 36), (-8, 43), (-2, 48), (0, 51), (4, 53), (8, 57), (12, 55),
     (18, 56), (21, 59), (24, 62), (28, 66), (32, 70), (40, 68), (44, 66),
     (40, 60), (38, 55), (35, 50), (30, 46), (28, 44), (24, 40), (19, 42),
     (14, 38), (10, 38), (4, 38), (-2, 37), (-6, 36)],
    # Africa
    [(-16, 16), (-12, 22), (-6, 28), (0, 32), (8, 35), (12, 33), (18, 30),
     (24, 28), (30, 22), (34, 18), (38, 12), (42, 8), (46, 4), (50, 0),
     (48, -6), (44, -12), (40, -16), (36, -22), (32, -28), (28, -33),
     (22, -35), (18, -32), (14, -26), (12, -18), (10, -10), (8, -2),
     (4, 2), (-2, 5), (-8, 5), (-13, 8), (-16, 12)],
    # Asia
    [(38, 68), (46, 70), (56, 71), (66, 72), (76, 73), (86, 74), (96, 76),
     (106, 76), (116, 74), (126, 72), (136, 72), (146, 71), (156, 69),
     (166, 67), (176, 65), (180, 64), (172, 60), (162, 58), (156, 52),
     (146, 46), (140, 42), (134, 38), (128, 34), (122, 30), (118, 25),
     (112, 20), (108, 14), (104, 8), (100, 6), (98, 10), (94, 16), (90, 20),
     (86, 20), (82, 16), (78, 12), (74, 10), (72, 18), (68, 22), (62, 25),
     (58, 26), (54, 27), (50, 29), (46, 30), (42, 34), (38, 38), (38, 44),
     (38, 50), (38, 56), (38, 62)],
    # Australia
    [(113, -22), (114, -30), (116, -35), (122, -34), (128, -32), (134, -33),
     (138, -35), (142, -38), (146, -39), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -14), (138, -12), (134, -12), (130, -13),
     (126, -14), (122, -17), (118, -20), (114, -21)],
]

PIN_LONLAT = {}
for _s in LEADS + MIDS:
    if _s[7] is not None:
        PIN_LONLAT[_s[0]] = (_s[7], _s[8])
for _s in ALSO:
    if _s[4] is not None:
        PIN_LONLAT[_s[0]] = (_s[4], _s[5])


def section_map(d, img):
    y0 = 760
    d.text((M, y0), "WHERE IT HAPPENED — PINS = STORY NUMBERS",
           font=font(SANS_B, 12), fill=INK)
    mx0, my0, mx1, my1 = M, y0 + 18, W - M, 878
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 230, 238))
    # graticule
    for gx in range(mx0, mx1 + 1, 62):
        d.line([gx, my0, gx, my1], fill=(200, 216, 226), width=1)
    for gy in range(my0, my1 + 1, 28):
        d.line([mx0, gy, mx1, gy], fill=(200, 216, 226), width=1)

    def proj(lon, lat):
        x = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        y = my0 + (75.0 - lat) / 135.0 * (my1 - my0)
        return x, y

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 190, 168), outline=(150, 144, 122))
    # pins with simple collision nudge
    placed = []
    f_p = font(SANS_B, 8)
    for num in sorted(PIN_LONLAT):
        lon, lat = PIN_LONLAT[num]
        x, y = proj(lon, lat)
        for (px, py) in placed:
            if abs(x - px) < 15 and abs(y - py) < 12:
                x += 14
        placed.append((x, y))
        r = 7
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255))
        tw = d.textlength(str(num), font=f_p)
        d.text((x - tw / 2, y - 4), str(num), font=f_p, fill=(255, 255, 255))
    d.text((mx0 + 4, my1 - 14), "Equirectangular · pins nudged where towns crowd",
           font=font(SANS, 8), fill=GREY)


# ---------------------------------------------------------------- footer
def section_footer(d, img):
    y0 = 896
    d.line([M, y0, W - M, y0], fill=INK, width=2)
    y = y0 + 8
    d.text((M, y), "DATE CHECK", font=font(SANS_B, 12), fill=RED)
    f_b = font(SANS, 10)
    lines = wrap(d, DATE_CHECK, f_b, W - 2 * M)
    y = draw_lines(d, lines, M, y + 16, f_b, INK, leading=13)
    y += 6
    d.text((M, y), LEGEND, font=font(SANS, 9), fill=GREY)
    y += 14
    d.text((M, y), SOURCES, font=font(SANS, 9), fill=GREY)
    y += 14
    d.text((M, y), "Compiled 3 December 2026 (full-day edition) · The Day in Numbers · "
                   "All figures from the cited sources; nothing invented.",
           font=font(SANS, 9), fill=GREY)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    section_header(d, img)
    section_counts(d, img)
    section_timeline(d, img)
    section_numbers(d, img)
    section_leads(d, img)
    section_mids(d, img)
    section_also(d, img)
    section_map(d, img)
    section_footer(d, img)
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
