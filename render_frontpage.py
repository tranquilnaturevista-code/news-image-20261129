#!/usr/bin/env python3
"""Render the front page for Sunday 29 November 2026 as entry.png.

A one-page newspaper front page, drawn from scratch with Pillow. It
summarises six verified stories from Sunday 29 November 2026 plus a
short ticker of three more. No network, no randomness, no timestamps:
running it twice produces byte-identical output.

Run:  python3 render_frontpage.py   (writes entry.png next to this file)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 242, 230)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY_LIGHT = (36, 58, 102)
RED = (176, 42, 48)
GOLD = (201, 151, 31)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
RULE = (180, 172, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(19), fill=color)
    return y + 26


def headline(draw, x, y, width, text, size=34):
    fnt = SERIF_B(size)
    return para(draw, x, y, width, text, fnt, leading=int(size * 1.12))


def card(draw, x, y, w, h, accent=NAVY):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=CARD, outline=RULE, width=2)
    draw.rectangle([x, y + 8, x + 6, y + h - 8], fill=accent)


def flag_es(draw, x, y, w, h):
    """Small Spanish flag: red-yellow-red horizontal bands."""
    draw.rectangle([x, y, x + w, y + h], fill=(170, 30, 30))
    draw.rectangle([x, y + h // 4, x + w, y + 3 * h // 4], fill=(255, 196, 0))


def ballot_box(draw, cx, cy, s=1.0):
    """A ballot box with a ballot paper and a tick. Centred near (cx, cy)."""
    bx, by = cx - int(62 * s), cy - int(30 * s)
    bw, bh = int(124 * s), int(92 * s)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=NAVY,
                   outline=(10, 20, 44), width=3)
    draw.rectangle([bx + int(18 * s), by - int(14 * s),
                    bx + bw - int(18 * s), by + int(6 * s)],
                   fill=(10, 20, 44))
    # ballot paper sliding into the slot
    px, py = cx - int(30 * s), by - int(58 * s)
    pw, ph = int(60 * s), int(58 * s)
    draw.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255),
                   outline=GREY, width=2)
    draw.line([px + int(12 * s), py + int(34 * s),
               px + int(24 * s), py + int(46 * s)], fill=RED, width=5)
    draw.line([px + int(24 * s), py + int(46 * s),
               px + int(48 * s), py + int(14 * s)], fill=RED, width=5)
    draw.text((cx - int(34 * s), by + int(30 * s)), "VOTE",
              font=SANS_B(int(26 * s)), fill=(255, 255, 255))


def olive_branch(draw, x, y, s=1.0):
    """Two crossed olive branches in a circle."""
    draw.ellipse([x, y, x + int(96 * s), y + int(96 * s)],
                 outline=(60, 110, 60), width=4)
    for i in range(5):
        lx = x + int((14 + i * 15) * s)
        ly = y + int((70 - i * 9) * s)
        draw.ellipse([lx, ly, lx + int(16 * s), ly + int(9 * s)],
                     fill=(74, 124, 74))
        rx = x + int((82 - i * 15) * s)
        ry = y + int((70 - i * 9) * s)
        draw.ellipse([rx, ry, rx + int(16 * s), ry + int(9 * s)],
                     fill=(74, 124, 74))
    draw.line([x + int(12 * s), y + int(80 * s),
               x + int(84 * s), y + int(16 * s)], fill=(60, 110, 60), width=3)
    draw.line([x + int(84 * s), y + int(80 * s),
               x + int(12 * s), y + int(16 * s)], fill=(60, 110, 60), width=3)


def strait(draw, x, y, s=1.0):
    """Two shores with a dashed strait between them."""
    draw.polygon([(x, y + int(90 * s)), (x + int(34 * s), y),
                  (x + int(44 * s), y + int(90 * s))], fill=RED)
    draw.polygon([(x + int(66 * s), y), (x + int(96 * s), y + int(10 * s)),
                  (x + int(96 * s), y + int(90 * s)),
                  (x + int(76 * s), y + int(90 * s))], fill=NAVY)
    for i in range(6):
        yy = y + int((8 + i * 14) * s)
        draw.line([x + int(50 * s), yy, x + int(60 * s), yy],
                  fill=GOLD, width=4)


def bus_crash(draw, x, y, s=1.0):
    """A bus on a road above a ravine zig-zag."""
    draw.rectangle([x, y, x + int(110 * s), y + int(34 * s)],
                   fill=(200, 120, 20), outline=(120, 60, 0), width=2)
    for i in range(4):
        wx = x + int((8 + i * 26) * s)
        draw.rectangle([wx, y + int(6 * s), wx + int(18 * s),
                        y + int(20 * s)], fill=(220, 235, 245))
    for wx in (x + int(18 * s), x + int(82 * s)):
        draw.ellipse([wx, y + int(34 * s), wx + int(16 * s),
                      y + int(50 * s)], fill=(30, 30, 30))
    for i in range(5):
        xx = x + int(i * 24 * s)
        draw.line([xx, y + int(66 * s), xx + int(12 * s),
                   y + int(88 * s)], fill=RED, width=4)


def rising_sun(draw, x, y, s=1.0):
    """Red sun disc with rays over a small cradle."""
    cx, cy = x + int(48 * s), y + int(34 * s)
    draw.ellipse([cx - int(26 * s), cy - int(26 * s),
                  cx + int(26 * s), cy + int(26 * s)], fill=(188, 0, 45))
    for a in range(8):
        import math
        ang = a * math.pi / 4
        x1 = cx + int(34 * s * math.cos(ang))
        y1 = cy + int(34 * s * math.sin(ang))
        x2 = cx + int(46 * s * math.cos(ang))
        y2 = cy + int(46 * s * math.sin(ang))
        draw.line([x1, y1, x2, y2], fill=(188, 0, 45), width=3)
    draw.arc([x, y + int(56 * s), x + int(96 * s), y + int(96 * s)],
             start=0, end=180, fill=NAVY, width=4)
    draw.line([x + int(10 * s), y + int(76 * s),
               x + int(86 * s), y + int(76 * s)], fill=NAVY, width=4)


def parliament(draw, x, y, s=1.0):
    """A small parliament house: pediment, columns, steps."""
    draw.polygon([(x, y), (x + int(55 * s), y + int(30 * s)),
                  (x + int(110 * s), y)], fill=NAVY)
    draw.rectangle([x + int(4 * s), y + int(30 * s),
                    x + int(106 * s), y + int(36 * s)], fill=NAVY)
    for i in range(4):
        cx0 = x + int((12 + i * 26) * s)
        draw.rectangle([cx0, y + int(36 * s), cx0 + int(10 * s),
                        y + int(72 * s)], fill=NAVY)
    draw.rectangle([x, y + int(72 * s), x + int(110 * s),
                    y + int(80 * s)], fill=NAVY)
    draw.rectangle([x - int(6 * s), y + int(80 * s),
                    x + int(116 * s), y + int(88 * s)], fill=NAVY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -----------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(60)
    d.text(((W - d.textlength(title, font=tf)) / 2, 18), title,
           font=tf, fill=(255, 255, 255))
    sub = "SUNDAY, 29 NOVEMBER 2026"
    sf = SANS_B(30)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 96), sub,
           font=sf, fill=(232, 184, 75))

    # ---- Lead story: Spain's right wins --------------------------------
    card(d, 24, 168, 976, 280, accent=RED)
    y = kicker(d, 48, 186, "SPAIN  •  ELECTION RESULT")
    y = headline(d, 48, y, 600, "SPAIN'S RIGHT WINS SNAP ELECTION", size=42)
    y = para(d, 48, y + 8, 600,
             "The People's Party took 134 of 350 seats and Vox 52 — "
             "together 186, past the 176 needed for a majority. The "
             "Socialists fell to 116 seats and Sánchez conceded defeat. "
             "Turnout hit 79.5%, the highest since 1982.",
             SANS(20))
    # ballot-box art + Spanish flag + "29N" badge on the right
    ballot_box(d, 800, 330, s=1.15)
    flag_es(d, 700, 196, 66, 44)
    d.ellipse([884, 186, 964, 266], fill=RED, outline=(255, 255, 255), width=3)
    _badge = SANS_B(30)
    _bw = d.textlength("29N", font=_badge)
    d.text((924 - _bw / 2, 208), "29N", font=_badge, fill=(255, 255, 255))

    # ---- Middle row: Israel + Taiwan ----------------------------------
    # Israel
    card(d, 24, 460, 478, 232, accent=NAVY)
    y = kicker(d, 48, 476, "ISRAEL  •  UNITY TALKS FAIL")
    y = headline(d, 48, y, 320, "UNITY TALKS COLLAPSE IN ISRAEL", size=26)
    para(d, 48, y + 6, 320,
         "Netanyahu and Eisenkot met for two hours in Tel Aviv on Sunday "
         "but ended without a deal. No further talks are planned.",
         SANS(17))
    olive_branch(d, 396, 480, s=0.8)
    # Taiwan / China
    card(d, 522, 460, 478, 232, accent=RED)
    y = kicker(d, 546, 476, "TAIWAN  •  CHINA", color=RED)
    y = headline(d, 546, y, 320, "BEIJING RENEWS REUNIFICATION PUSH",
                 size=26)
    para(d, 546, y + 6, 320,
         "A day after the KMT won Taiwan's local elections — 11 of 22 "
         "posts — China said reunification 'cannot be stopped'.",
         SANS(17))
    strait(d, 892, 480, s=0.8)

    # ---- Bottom row: Honduras, Japan, Victoria ------------------------
    # Honduras
    card(d, 24, 708, 314, 212, accent=RED)
    y = kicker(d, 44, 722, "HONDURAS", color=RED)
    y = headline(d, 44, y, 274, "NINE DEAD IN BUS CRASH", size=24)
    para(d, 44, y + 6, 274,
         "At least nine people died in Comayagua after a bus collided "
         "and fell into a ravine.",
         SANS(17))
    # Mike Love (music obituary)
    card(d, 355, 708, 314, 212, accent=NAVY)
    y = kicker(d, 375, 722, "MUSIC  •  OBITUARY", color=NAVY)
    y = headline(d, 375, y, 274, "BEACH BOYS' MIKE LOVE DIES AT 85",
                 size=24)
    para(d, 375, y + 6, 274,
         "Beach Boys co-founder Mike Love died on Saturday night, aged "
         "85. He co-wrote 'I Get Around' and 'Help Me Rhonda'.",
         SANS(17))
    # Victoria
    card(d, 686, 708, 314, 212, accent=NAVY)
    y = kicker(d, 706, 722, "AUSTRALIA  •  VICTORIA", color=NAVY)
    y = headline(d, 706, y, 274, "LABOR CRUSHED IN VICTORIA", size=24)
    para(d, 706, y + 6, 274,
         "Sunday's count put the Coalition on 58 of 88 seats, ending 12 "
         "years of Labor rule. Jess Wilson, 36, will be the first woman "
         "elected premier.",
         SANS(17))

    # ---- Ticker --------------------------------------------------------
    d.rectangle([0, 928, W, 984], fill=NAVY)
    tick = ("ALSO TODAY:  Magnitude 5 quake shakes California   •   "
            "Driver detained over Cairo tanker fire that killed 31   •   "
            "Israeli strike kills two MSF workers in Gaza")
    _ts = 17
    while _ts > 10 and d.textlength(tick, font=SANS_B(_ts)) > W - 48:
        _ts -= 1
    d.text((24, 928 + (56 - SANS_B(_ts).size) // 2), tick,
           font=SANS_B(_ts), fill=(255, 255, 255))

    # ---- Footer --------------------------------------------------------
    foot = ("Drawn from wire and press reports — Reuters  •  BBC  •  "
            "Euronews  •  ABC  •  AP  •  One Turn      Sunday 29 November 2026")
    ff = SANS(16)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 996), foot,
           font=ff, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    build()
