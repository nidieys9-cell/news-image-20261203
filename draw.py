#!/usr/bin/env python3
"""Draw the news-image-20261203 front page: one image summing up the world
news of Thursday 3 December 2026. 33 verified stories, 7 regions.

Renders a 1024x1024 newspaper front page with PIL only, no network, no
external images. Run: python3 draw.py  (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 227)      # warm newsprint
INK = (22, 21, 18)
RED = (143, 29, 29)
BAND = (34, 48, 62)          # region header band
BAND_TEXT = (247, 242, 227)
MUTED = (90, 84, 72)
RULE = (120, 110, 90)
BOX_BG = (255, 253, 245)
GOLD = (146, 110, 20)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    x = (W - draw.textlength(text, font=fnt)) / 2
    draw.text((x, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


# ---- content: 33 stories verified for 3 Dec 2026 (see NEWS.md) ----
COLUMNS = [
    [("NORTH AMERICA", "8 stories", [
        "Senate passes Epstein files bill; it goes to Trump",
        "Nvidia chief Huang grilled on chips reaching China",
        "Supreme Court split over assault-weapons bans",
        "Ford recalls 700,000+ SUVs in carbon-monoxide risk",
        "Canada export-permit system offline after AI attack",
        "Trump opens Syria to US military assistance",
        "Google launches Gemini 4 Live, 'three times faster'",
        "Spotify Wrapped: Bad Bunny top artist a 5th time",
    ]),
     ("EUROPE", "7 stories", [
        "Russian strikes kill 25 in Ukraine; Kyiv embassy hit",
        "UK net migration falls to 77,000",
        "UK petrol down 16p a litre, biggest drop on record",
        "Ford to end Cologne car production in June 2028",
        "Germany plans \u20ac6.7bn offensive space package",
        "UK sanctions 17 Russian tech, intelligence groups",
        "Norway's ruling party ousts Nobel Peace Prize chair",
    ]),
     ("MIDDLE EAST", "5 stories", [
        "Houthi missile debris injures 4 in Riyadh",
        "Gaza storms flood 20,000 shelters for displaced",
        "Six Israeli MPs quit Bennett party, eye Eisenkot",
        "UAE quits Sudan Quad over conflict-resolution split",
        "UN: drone strike hits charity lodging in S. Darfur",
    ])],
    [("ASIA", "5 stories", [
        "Xi hosts Kim on 'historic' visit; closer ties vowed",
        "Nepal raises Aug. flood death toll to 5,366",
        "S. Korea court upholds ex-first lady's prison term",
        "S. Korea extends exam-cheating ban to 10 years",
        "Japanese robot solves Rubik's Cube in 0.08 seconds",
    ]),
     ("AFRICA", "3 stories", [
        "100+ feared dead as migrant boat sinks off Mauritania",
        "Gambia votes with marbles, not ballots, on Saturday",
        "97 killed in bombing near Eritrea border, forces claim",
    ]),
     ("LATIN AMERICA", "4 stories", [
        "Colombia police free 76 hostages after 17-hour siege",
        "Pope Leo returns to Chiclayo after cancer surgery",
        "Chile frees 14 French athletes in geoglyph stunt case",
        "Lula likely to keep Vieira as foreign minister",
    ]),
     ("OCEANIA", "1 story", [
        "Papua New Guinea votes down Bougainville independence",
    ])],
]

HEADLINERS = [
    ("25 KILLED", "Russian strikes hit Kyiv; German embassy damaged"),
    ("EPSTEIN BILL PASSES", "US Senate votes unanimously; bill goes to Trump"),
    ("HUANG GRILLED", "Nvidia chief faces Senate over chips reaching China"),
]

NUMBERS = [
    ("25", "killed in Russian strikes on Ukraine"),
    ("5,366", "dead in Nepal's August floods"),
    ("77,000", "UK net migration"),
    ("700,000+", "SUVs recalled by Ford"),
    ("76", "hostages freed in Cartagena"),
    ("0.08s", "robot Rubik's Cube record"),
]

TITLE = "Thursday 3 December 2026: 33 stories, 7 regions"


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # ---------- masthead ----------
    y = 22
    y = draw_center(d, y, "THE WORLD IN ONE PAGE", font(SERIF, 21), MUTED)
    y += 2
    y = draw_center(d, y, "THURSDAY 3 DECEMBER 2026", font(SERIF, 42))
    y += 1
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 8
    y = draw_center(d, y, "33 STORIES  \u00b7  7 REGIONS", font(SANS_B, 23), RED)
    y += 4

    # ---------- headliner strip: three boxes ----------
    gap = 12
    bw = (W - 2 * mx - 2 * gap) // 3
    bh = 88
    top = y
    for i, (big, small) in enumerate(HEADLINERS):
        x0 = mx + i * (bw + gap)
        x1 = x0 + bw
        d.rectangle([x0, top, x1, top + bh], fill=BOX_BG, outline=RULE, width=1)
        d.rectangle([x0, top, x1, top + 4], fill=RED)
        f_big = font(SANS_B, 21)
        f_small = font(SANS, 15)
        tw = d.textlength(big, font=f_big)
        d.text(((x0 + x1 - tw) / 2, top + 12), big, font=f_big, fill=RED)
        for j, ln in enumerate(wrap(d, small, f_small, bw - 20)):
            d.text((x0 + 10, top + 44 + j * 19), ln, font=f_small, fill=INK)
    y = top + bh + 12
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 10

    # ---------- body: two columns ----------
    col_w = (W - 2 * mx - 24) // 2
    f_head = font(SANS_B, 16)
    f_story = font(SANS, 15)
    line_h = 22
    head_h = 26
    body_top = y
    col_ys = []
    for ci, sections in enumerate(COLUMNS):
        x0 = mx + ci * (col_w + 24)
        cy = body_top
        for name, count, stories in sections:
            # region header band
            d.rectangle([x0, cy, x0 + col_w, cy + head_h], fill=BAND)
            d.text((x0 + 10, cy + 5), name, font=f_head, fill=BAND_TEXT)
            cw = d.textlength(count, font=font(SANS, 13))
            d.text((x0 + col_w - cw - 10, cy + 7), count,
                   font=font(SANS, 13), fill=(200, 205, 210))
            cy += head_h + 6
            for s in stories:
                lines = wrap(d, s, f_story, col_w - 18)
                d.text((x0 + 2, cy), "\u25aa", font=f_story, fill=RED)
                for ln in lines:
                    d.text((x0 + 18, cy), ln, font=f_story, fill=INK)
                    cy += line_h
                cy += 2
            cy += 6
        col_ys.append(cy)

    # ---------- by the numbers box (fills right column) ----------
    x0 = mx + col_w + 24
    ny = col_ys[1] + 4
    d.rectangle([x0, ny, x0 + col_w, ny + 6], fill=GOLD)
    d.text((x0 + 2, ny + 12), "BY THE NUMBERS", font=font(SANS_B, 17), fill=INK)
    ny += 40
    f_num = font(SANS_B, 17)
    f_lab = font(SANS, 14)
    for num, lab in NUMBERS:
        d.text((x0 + 2, ny), num, font=f_num, fill=RED)
        nw = d.textlength(num, font=f_num)
        d.text((x0 + 12 + nw, ny + 2), lab, font=f_lab, fill=INK)
        ny += 24
    bottom = max(col_ys[0], ny + 6)

    # ---------- the day in one line (full-width strip) ----------
    sy = bottom + 8
    d.rectangle([mx, sy, W - mx, sy + 56], fill=BOX_BG, outline=RULE, width=1)
    d.rectangle([mx, sy, W - mx, sy + 4], fill=RED)
    f_sum = font(SERIF, 15)
    summary = ("The day in one line: Russia's strikes killed 25 in Ukraine as the US "
               "Senate sent the Epstein files bill to Trump, Nvidia's chief was "
               "grilled over China chips, and Canada's export system went dark "
               "after an AI attack.")
    slines = wrap(d, summary, f_sum, W - 2 * mx - 36)
    for j, ln in enumerate(slines):
        tw = d.textlength(ln, font=f_sum)
        d.text(((W - tw) / 2, sy + 10 + j * 20), ln, font=f_sum, fill=INK)
    bottom = sy + 56

    # ---------- footer ----------
    fy = bottom + 12
    d.line([(mx, fy), (W - mx, fy)], fill=RULE, width=1)
    fy += 8
    f_foot = font(SANS, 13)
    foot = ("All 33 stories happened on, or were first reported on, "
            "3 December 2026.  make.fun \u00b7 news-image-20261203")
    draw_center(d, fy, foot, f_foot, MUTED)

    assert bottom + 40 <= H, f"layout overflow: bottom={bottom}"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}  {W}x{H}  {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
