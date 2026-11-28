#!/usr/bin/env python3
"""Render the news-image entry for 28 November 2026.

Draws a 1024x1024 front-page-style editorial poster with PIL, using only
system fonts (Noto Serif / Noto Sans). Deterministic: no randomness, no
network, no timestamps. Writes entry.png next to this script (repo root).

Stories (all verified against reporting of Saturday 28 November 2026):
  1. Kunar, Afghanistan - AP: blast at a school kills 10, wounds 110.
  2. Taiwan - Reuters: KMT holds Taipei in local elections; China sends
     33 warplanes and 8 warships around the island.
  3. Ukraine - Reuters: Russia claims 1,246 drones downed in one night;
     nine civilians killed in Ukraine; Kyiv proposes a Black Sea ceasefire.
  4. Gulf of Oman - US Central Command via Reuters: US aircraft disable
     the Palau-flagged Pacific Archer for breaching the Iran blockade.
  5. Spain - Reuters: snap election on Sunday; final polls put the PP
     ahead of Sanchez; PP and Vox could win a majority together.
  6. Australia - Reuters: Liberal-National Coalition wins a landslide in
     Victoria, ending 12 years of Labor; Jess Wilson to become premier.
Markets: S&P 500 +1.6%, Shanghai +3.7%, FTSE +0.8%, Brent crude $91.
Also: Myanmar wedding airstrike kills about 20; tribunal rejects
Argentina's Falklands oil bid; Kenya cult leader convicted over 123 deaths.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

W = H = 1024
M = 36  # outer margin
CW = W - 2 * M  # content width: 952

PAPER = (247, 242, 230)
INK = (27, 24, 21)
RED = (179, 39, 30)
NAVY = (31, 58, 95)
GREY = (110, 103, 92)
RULE = (201, 192, 172)
SKY = (220, 232, 240)
SEA = (46, 110, 142)
NIGHT = (22, 35, 58)

NOTO = "/usr/share/fonts/truetype/noto"
SERIF = os.path.join(NOTO, "NotoSerif-Bold.ttf")
SERIF_REG = os.path.join(NOTO, "NotoSerif-Regular.ttf")
SERIF_IT = os.path.join(NOTO, "NotoSerif-Italic.ttf")
SANS = os.path.join(NOTO, "NotoSans-Bold.ttf")
SANS_REG = os.path.join(NOTO, "NotoSans-Regular.ttf")
SANS_BLACK = os.path.join(NOTO, "NotoSans-Black.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Word-wrap text to lines fitting max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- illustrations

def draw_school(draw, x0, y0, x1, y1):
    """Lead illustration: a school with a smoke plume, mountains behind."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # mountains
    draw.polygon([(x0, y1), (x0 + 130, y0 + 78), (x0 + 250, y1)], fill=(122, 139, 153))
    draw.polygon([(x0 + 180, y1), (x0 + 330, y0 + 55), (x0 + 470, y1)], fill=(98, 116, 132))
    draw.polygon([(x0 + 380, y1), (x0 + 470, y0 + 88), (x1, y1)], fill=(122, 139, 153))
    # ground
    draw.rectangle([x0, y1 - 52, x1, y1], fill=(201, 177, 140))
    # school building
    bx0, bx1 = x0 + 92, x0 + 372
    by1 = y1 - 52
    by0 = by1 - 100
    draw.rectangle([bx0, by0, bx1, by1], fill=(242, 232, 213))
    draw.rectangle([bx0, by0, bx1, by0 + 8], fill=(180, 85, 45))
    # roof
    draw.polygon([(bx0 - 14, by0 + 8), ((bx0 + bx1) // 2, by0 - 30), (bx1 + 14, by0 + 8)],
                 fill=(180, 85, 45))
    # door and windows
    draw.rectangle([(bx0 + bx1) // 2 - 16, by1 - 46, (bx0 + bx1) // 2 + 16, by1],
                   fill=(64, 48, 36))
    for wx in (bx0 + 26, bx0 + 118, bx0 + 210):
        draw.rectangle([wx, by0 + 34, wx + 44, by0 + 74], fill=(47, 58, 74))
        draw.line([(wx + 22, by0 + 34), (wx + 22, by0 + 74)], fill=(242, 232, 213), width=2)
        draw.line([(wx, by0 + 54), (wx + 44, by0 + 54)], fill=(242, 232, 213), width=2)
    # flag pole and flag
    px = bx1 + 44
    draw.line([(px, by0 - 6), (px, by1)], fill=INK, width=3)
    draw.polygon([(px, by0 - 6), (px + 34, by0 + 4), (px, by0 + 14)], fill=RED)
    # smoke plume (grey puffs rising from the roof peak into the sky)
    smoke = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)
    puffs = [(238, 36, 30), (254, 20, 36), (272, 6, 38)]
    for cx, cy, r in puffs:
        sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(122, 122, 120, 205))
    # dark core where the plume leaves the roof
    sd.ellipse([228 - 22, 52 - 20, 228 + 22, 52 + 20], fill=(86, 84, 82, 230))
    return smoke


def draw_ballot(draw, x0, y0, x1, y1, bg, accent):
    """Ballot box with a paper going in and a sun disc behind."""
    draw.rectangle([x0, y0, x1, y1], fill=bg)
    cx = (x0 + x1) // 2
    draw.ellipse([cx - 52, y0 + 8, cx + 52, y0 + 112], fill=accent)
    # ballot box
    bx0, bx1 = x0 + 62, x1 - 62
    by0, by1 = y0 + 46, y1 - 12
    draw.polygon([(bx0 - 10, by0), (bx1 + 10, by0), (bx1 - 6, by0 - 18), (bx0 + 6, by0 - 18)],
                 fill=(24, 45, 76))
    draw.rectangle([bx0, by0, bx1, by1], fill=(31, 58, 95))
    draw.rectangle([cx - 34, by0 - 10, cx + 34, by0 - 4], fill=(20, 20, 20))
    # paper with a check mark
    draw.rectangle([cx - 26, y0 + 6, cx + 26, by0 - 2], fill=(255, 255, 255))
    draw.line([(cx - 16, y0 + 22), (cx - 6, y0 + 32), (cx + 16, y0 + 12)],
              fill=RED, width=5)
    # box label line
    draw.rectangle([bx0 + 18, by1 - 26, bx1 - 18, by1 - 18], fill=(255, 255, 255))


def draw_drones(draw, x0, y0, x1, y1):
    """Night sky with drone silhouettes and interception bursts."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    import random
    rng = random.Random(28)
    for _ in range(26):
        sx = rng.randint(x0 + 6, x1 - 6)
        sy = rng.randint(y0 + 6, y1 - 30)
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(235, 235, 220))
    # searchlight beams
    draw.polygon([(x0 + 40, y1), (x0 + 120, y0 + 8), (x0 + 150, y0 + 8), (x0 + 110, y1)],
                 fill=(70, 90, 130))
    draw.polygon([(x1 - 60, y1), (x1 - 150, y0 + 20), (x1 - 120, y0 + 20), (x1 - 10, y1)],
                 fill=(70, 90, 130))
    # drones: small quadcopter silhouettes
    def drone(cx, cy, s):
        draw.ellipse([cx - 3 * s, cy - s, cx + 3 * s, cy + s], fill=(10, 12, 18))
        draw.line([(cx - 4 * s, cy - 2 * s), (cx + 4 * s, cy - 2 * s)], fill=(10, 12, 18), width=2)
        draw.ellipse([cx - 6 * s, cy - 3 * s, cx - 2 * s, cy - s], fill=(160, 160, 150))
        draw.ellipse([cx + 2 * s, cy - 3 * s, cx + 6 * s, cy - s], fill=(160, 160, 150))
    drone(x0 + 70, y0 + 42, 3)
    drone(x0 + 165, y0 + 26, 2)
    drone(x0 + 240, y0 + 52, 3)
    # interception bursts
    def burst(cx, cy, r, col):
        for dx, dy in [(0, -r), (r, 0), (0, r), (-r, 0), (int(r * 0.7), -int(r * 0.7)),
                       (int(r * 0.7), int(r * 0.7)), (-int(r * 0.7), int(r * 0.7)),
                       (-int(r * 0.7), -int(r * 0.7))]:
            draw.line([(cx, cy), (cx + dx, cy + dy)], fill=col, width=3)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)
    burst(x0 + 120, y0 + 62, 12, (240, 138, 36))
    burst(x0 + 252, y0 + 30, 9, (240, 138, 36))


def draw_ship(draw, x0, y0, x1, y1):
    """A cargo ship at sea with a small aircraft above."""
    draw.rectangle([x0, y0, x1, y1], fill=(216, 228, 236))
    # sea
    draw.rectangle([x0, y0 + 58, x1, y1], fill=SEA)
    draw.line([(x0, y0 + 58), (x1, y0 + 58)], fill=(255, 255, 255), width=2)
    for wx, wy in [(x0 + 30, y0 + 76), (x0 + 120, y0 + 88), (x0 + 210, y0 + 78), (x0 + 260, y0 + 90)]:
        draw.arc([wx, wy, wx + 34, wy + 10], 180, 360, fill=(255, 255, 255), width=2)
    # ship hull
    draw.polygon([(x0 + 30, y0 + 62), (x0 + 274, y0 + 62), (x0 + 258, y0 + 86), (x0 + 48, y0 + 86)],
                 fill=(34, 48, 60))
    # containers
    cols = [(179, 39, 30), (232, 163, 61), (31, 58, 95), (201, 177, 140)]
    cx = x0 + 56
    for i, col in enumerate(cols):
        draw.rectangle([cx, y0 + 40, cx + 44, y0 + 60], fill=col)
        cx += 48
    # bridge
    draw.rectangle([x0 + 248, y0 + 30, x0 + 272, y0 + 62], fill=(240, 240, 235))
    # aircraft
    ax, ay = x0 + 210, y0 + 16
    draw.ellipse([ax - 14, ay - 3, ax + 14, ay + 3], fill=(27, 24, 21))
    draw.polygon([(ax + 2, ay), (ax + 12, ay - 8), (ax + 16, ay - 8), (ax + 8, ay)], fill=(27, 24, 21))
    draw.polygon([(ax - 2, ay), (ax - 10, ay + 7), (ax - 6, ay + 7), (ax + 2, ay)], fill=(27, 24, 21))


def draw_spain_icon(draw, x0, y0, x1, y1):
    """Ballot paper on a red-yellow-red striped panel (Spain)."""
    draw.rectangle([x0, y0, x1, y1], fill=(179, 39, 30))
    draw.rectangle([x0, y0 + 28, x1, y1 - 28], fill=(232, 196, 61))
    # ballot paper
    draw.rectangle([x0 + 22, y0 + 14, x1 - 22, y1 - 14], fill=(255, 255, 255))
    draw.line([(x0 + 32, y0 + 44), (x0 + 40, y0 + 54), (x0 + 58, y0 + 28)],
              fill=RED, width=5)
    draw.line([(x0 + 30, y0 + 66), (x1 - 30, y0 + 66)], fill=(180, 180, 170), width=3)


def draw_parliament_icon(draw, x0, y0, x1, y1):
    """Parliament house silhouette on a green panel (Australia)."""
    draw.rectangle([x0, y0, x1, y1], fill=(58, 110, 72))
    # building
    draw.rectangle([x0 + 12, y0 + 52, x1 - 12, y1 - 10], fill=(240, 238, 230))
    draw.polygon([(x0 + 6, y0 + 52), ((x0 + x1) // 2, y0 + 34), (x1 - 6, y0 + 52)],
                 fill=(240, 238, 230))
    # flagpole
    fx = (x0 + x1) // 2
    draw.line([(fx, y0 + 34), (fx, y0 + 10)], fill=(240, 238, 230), width=3)
    draw.polygon([(fx, y0 + 10), (fx + 18, y0 + 15), (fx, y0 + 20)], fill=(232, 196, 61))
    # columns
    for cx in (x0 + 22, x0 + 38, x0 + 54, x0 + 70):
        draw.rectangle([cx, y0 + 58, cx + 6, y1 - 10], fill=(58, 110, 72))


# ---------------------------------------------------------------- page

def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead ---
    rule(draw, M, 22, W - M, 2)
    mast = font(SERIF, 60)
    draw.text((W // 2, 27), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    rule(draw, M, 96, W - M, 3)
    rule(draw, M, 101, W - M, 1)
    date_f = font(SANS, 24)
    draw.text((W // 2, 108), "SATURDAY, 28 NOVEMBER 2026", font=date_f, fill=INK, anchor="ma")
    rule(draw, M, 140, W - M, 2, fill=RED)

    # --- lead story: Kunar ---
    y = 152
    kick = font(SANS, 20)
    draw.text((M, y), "DISASTER  ·  KUNAR, AFGHANISTAN", font=kick, fill=RED)
    y += 28
    head = font(SERIF, 52)
    draw.text((M, y), "Blast at Afghan school", font=head, fill=INK)
    y += 58
    draw.text((M, y), "kills 10, wounds 110", font=head, fill=INK)
    y += 62
    # illustration (left) + deck (right)
    ix0, ix1, iy0, iy1 = M, M + 524, y, y + 222
    smoke = draw_school(draw, ix0, iy0, ix1, iy1)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    overlay.paste(smoke, (ix0, iy0), smoke)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)
    dx = ix1 + 24
    dw = W - M - dx
    deck_f = font(SERIF_REG, 22)
    deck = ("An explosion at a depot storing mining explosives beside a school "
            "in Asadabad killed 10 people and wounded 110 more \u2014 most of "
            "them children. Officials blame negligence.")
    lines = wrap(deck, deck_f, dw)
    ty = iy0 + 4
    ty = text_block(draw, dx, ty, lines, deck_f, INK, 30)
    ty += 12
    rule(draw, dx, ty, W - M, 1, fill=RULE)
    ty += 10
    stat_f = font(SANS, 19)
    draw.text((dx, ty), "10 KILLED  ·  110 WOUNDED", font=stat_f, fill=RED)
    ty += 26
    draw.text((dx, ty), "10 A.M. LOCAL TIME", font=stat_f, fill=INK)
    lead_bottom = iy1

    # --- divider ---
    rule(draw, M, lead_bottom + 10, W - M, 2)
    mid_y = lead_bottom + 22

    # --- middle row: three stories ---
    col_w = 304
    gap = 20
    stories = [
        ("POLITICS  ·  TAIWAN", "Taiwan votes: opposition holds Taipei",
         "The Kuomintang keeps Taipei and New Taipei, as China sends "
         "33 warplanes around the island.",
         lambda d, a, b, c, e: draw_ballot(d, a, b, c, e, (232, 228, 216), (232, 163, 61))),
        ("CONFLICT  ·  UKRAINE", "Russia says it downed 1,246 drones",
         "Moscow claims a record night of interceptions; nine die in Ukraine. "
         "Kyiv seeks a Black Sea ceasefire.",
         draw_drones),
        ("CONFLICT  ·  GULF OF OMAN", "US disables ship over Iran blockade",
         "US aircraft disable the Pacific Archer after warnings, as Iran steps "
         "up Hormuz attacks.",
         draw_ship),
    ]
    mid_bottom = mid_y
    for i, (kicker, headline, deck_text, painter) in enumerate(stories):
        cx0 = M + i * (col_w + gap)
        cx1 = cx0 + col_w
        painter(draw, cx0, mid_y, cx1, mid_y + 92)
        ky = mid_y + 100
        draw.text((cx0, ky), kicker, font=font(SANS, 15), fill=RED)
        hy = ky + 22
        hlines = wrap(headline, font(SERIF, 25), col_w)
        hy = text_block(draw, cx0, hy, hlines[:2], font(SERIF, 25), INK, 30)
        dy = hy + 6
        dlines = wrap(deck_text, font(SERIF_REG, 16), col_w)
        dy = text_block(draw, cx0, dy, dlines[:3], font(SERIF_REG, 16), INK, 21)
        mid_bottom = max(mid_bottom, dy)

    # --- divider ---
    rule(draw, M, mid_bottom + 10, W - M, 2)
    bot_y = mid_bottom + 20

    # --- bottom row: two stories ---
    half = (CW - gap) // 2
    bottoms = [
        ("POLITICS  ·  SPAIN", "Spain votes tomorrow as the right leads the polls",
         "Final polls put the PP ahead of S\u00e1nchez; with Vox it could win a majority.",
         draw_spain_icon),
        ("POLITICS  ·  AUSTRALIA", "Victoria turns: 12 years of Labor end",
         "The Coalition wins a landslide; Jess Wilson is set to become premier.",
         draw_parliament_icon),
    ]
    bot_bottom = bot_y
    for i, (kicker, headline, deck_text, painter) in enumerate(bottoms):
        bx0 = M + i * (half + gap)
        painter(draw, bx0, bot_y, bx0 + 76, bot_y + 76)
        tx = bx0 + 88
        tw = bx0 + half - tx
        draw.text((tx, bot_y), kicker, font=font(SANS, 15), fill=RED)
        hy = bot_y + 22
        hlines = wrap(headline, font(SERIF, 24), tw)
        hy = text_block(draw, tx, hy, hlines[:2], font(SERIF, 24), INK, 29)
        dy = hy + 4
        dlines = wrap(deck_text, font(SERIF_REG, 16), tw)
        dy = text_block(draw, tx, dy, dlines[:2], font(SERIF_REG, 16), INK, 20)
        bot_bottom = max(bot_bottom, dy)

    # --- footer ---
    fy = bot_bottom + 10
    rule(draw, M, fy, W - M, 2)
    fy += 9
    mkt = font(SANS, 16)
    draw.text((M, fy), "MARKETS:  S&P 500 +1.6%  ·  Shanghai +3.7%  ·  FTSE +0.8%  ·  Brent crude $91 a barrel",
              font=mkt, fill=INK)
    fy += 24
    also = font(SANS_REG, 14)
    draw.text((M, fy), "ALSO:  Myanmar wedding airstrike kills about 20  ·  Tribunal rejects Argentina\u2019s Falklands oil bid  ·  "
                       "Kenya cult leader convicted over 123 deaths",
              font=also, fill=GREY)
    fy += 20
    src = font(SERIF_IT, 13)
    draw.text((M, fy), "Compiled from AP, Reuters and other reporting, 28 November 2026.",
              font=src, fill=GREY)

    out = os.path.join(ROOT, "entry.png")
    img.save(out, format="PNG", optimize=True)
    return out


if __name__ == "__main__":
    path = render()
    print("wrote", path)
