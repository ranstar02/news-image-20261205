#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

All pictograms are drawn from basic shapes. No photos, no logos, no
downloaded assets. Stories verified against Reuters/AP/UN News reports
of 4-5 December 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (20, 20, 20)
RED = (176, 30, 36)
BLUE = (27, 58, 92)
GOLD = (201, 141, 28)
TEAL = (18, 110, 105)
ORANGE = (242, 135, 5)
WHITE = (255, 255, 255)
GREY = (90, 86, 78)
CARD = (255, 255, 255)

DJ = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = DJ + "DejaVuSerif-Bold.ttf"
SANS_B = DJ + "DejaVuSans-Bold.ttf"
SANS = DJ + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    """Greedy word wrap; returns list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill, leading=None):
    if leading is None:
        leading = int(f.size * 1.18)
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def kicker(d, x, y, label, color):
    f = font(SANS_B, 17)
    w = int(d.textlength(label, font=f)) + 18
    d.rounded_rectangle([x, y, x + w, y + 26], radius=4, fill=color)
    d.text((x + 9, y + 4), label, font=f, fill=WHITE)
    return w


def coin(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE,
              outline=(180, 90, 0), width=4)
    d.ellipse([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12],
              outline=(255, 255, 255), width=3)
    d.text((cx - 26, cy - 42), "B", font=font(SANS_B, 84), fill=WHITE)


def chart_down(d, x0, y0, x1, y1):
    pts = [(x0, y0 + 8), (x0 + 45, y0 + 22), (x0 + 90, y0 + 16),
           (x0 + 135, y0 + 44), (x0 + 180, y0 + 66)]
    d.line(pts, fill=RED, width=7, joint="curve")
    ex, ey = pts[-1]
    d.polygon([(ex - 12, ey - 12), (ex + 13, ey - 1), (ex - 1, ey + 13)],
              fill=RED)
    d.line([x0, y1, x1, y1], fill=GREY, width=2)


def courthouse(d, x, y, s, color):
    # pediment + 3 columns + base
    d.polygon([(x, y), (x + s, y), (x + s / 2, y - s * 0.35)], fill=color)
    for i in range(3):
        cx = x + s * (0.18 + i * 0.32)
        d.rectangle([cx - 6, y + 6, cx + 6, y + s * 0.62], fill=color)
    d.rectangle([x - 6, y + s * 0.62, x + s + 6, y + s * 0.72], fill=color)
    d.rectangle([x - 12, y + s * 0.72, x + s + 12, y + s * 0.82], fill=color)


def train(d, x, y, s, color):
    d.rounded_rectangle([x, y, x + s, y + s * 0.72], radius=10, fill=color)
    d.rectangle([x + s * 0.12, y + s * 0.14, x + s * 0.42, y + s * 0.38],
                fill=WHITE)
    d.rectangle([x + s * 0.58, y + s * 0.14, x + s * 0.88, y + s * 0.38],
                fill=WHITE)
    d.ellipse([x + s * 0.38, y + s * 0.46, x + s * 0.62, y + s * 0.60],
              fill=(255, 214, 64))
    d.rectangle([x, y + s * 0.78, x + s, y + s * 0.86], fill=INK)
    for i in range(3):
        cx = x + s * (0.2 + i * 0.3)
        d.ellipse([cx - 8, y + s * 0.86, cx + 8, y + s * 0.86 + 16],
                  fill=INK)


def tent_rain(d, x, y, s, color):
    d.polygon([(x, y + s * 0.7), (x + s / 2, y), (x + s, y + s * 0.7)],
              fill=color)
    d.polygon([(x + s * 0.38, y + s * 0.7), (x + s / 2, y + s * 0.34),
               (x + s * 0.62, y + s * 0.7)], fill=(60, 60, 60))
    for i in range(4):
        rx = x + s * (0.08 + i * 0.28)
        d.line([rx, y - 14, rx - 8, y + 6], fill=BLUE, width=5)
    d.rectangle([x - 6, y + s * 0.7, x + s + 6, y + s * 0.78], fill=BLUE)


def flame(d, x, y, s, color):
    d.polygon([
        (x + s * 0.5, y),
        (x + s * 0.78, y + s * 0.32),
        (x + s * 0.92, y + s * 0.62),
        (x + s * 0.68, y + s * 0.86),
        (x + s * 0.32, y + s * 0.86),
        (x + s * 0.08, y + s * 0.62),
        (x + s * 0.22, y + s * 0.32),
    ], fill=color)
    d.ellipse([x + s * 0.32, y + s * 0.52, x + s * 0.68, y + s * 0.86],
              fill=(255, 214, 64))


def medal(d, x, y, s):
    d.polygon([(x + s * 0.2, y), (x + s * 0.45, y),
               (x + s * 0.38, y + s * 0.4), (x + s * 0.13, y + s * 0.4)],
              fill=RED)
    d.polygon([(x + s * 0.55, y), (x + s * 0.8, y),
               (x + s * 0.87, y + s * 0.4), (x + s * 0.62, y + s * 0.4)],
              fill=BLUE)
    d.ellipse([x + s * 0.08, y + s * 0.34, x + s * 0.92, y + s * 1.06],
              fill=GOLD, outline=(150, 100, 10), width=4)
    d.text((x + s * 0.36, y + s * 0.48), "1", font=font(SANS_B, int(s * 0.42)),
           fill=WHITE)


def card(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD,
                        outline=(210, 204, 190), width=2)


def story_card(d, x, y, w, h, tag, tag_color, headline, deck, draw_pic):
    card(d, x, y, w, h)
    pic_x, pic_y, pic_s = x + 16, y + 18, 92
    d.rounded_rectangle([pic_x - 6, pic_y - 6, pic_x + pic_s + 6,
                         pic_y + pic_s + 6], radius=8, fill=(238, 234, 222))
    draw_pic(d, pic_x, pic_y + 4, pic_s - 8)
    tx = x + 128
    kicker(d, tx, y + 14, tag, tag_color)
    hf = font(SANS_B, 25)
    lines = wrap(d, headline, hf, w - 144)
    text_block(d, tx, y + 48, lines[:2], hf, INK, leading=29)
    df = font(SANS, 18)
    dlines = wrap(d, deck, df, w - 144)
    text_block(d, tx, y + 48 + 29 * min(2, len(lines)) + 4, dlines[:2], df,
               GREY, leading=22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 128], fill=INK)
    d.text((28, 12), "THE WORLD IN ONE DAY", font=font(SANS_B, 20),
           fill=(255, 214, 64))
    d.text((28, 40), "SATURDAY, 5 DECEMBER 2026",
           font=font(SERIF_B, 46), fill=WHITE)
    d.rectangle([28, 116, W - 28, 120], fill=RED)
    d.text((28, 134), "One day's world news — in one picture",
           font=font(SANS, 20), fill=GREY)

    # ---- Lead story: Bitcoin ----
    lx, ly, lw, lh = 28, 168, 968, 216
    card(d, lx, ly, lw, lh)
    d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
    kicker(d, lx + 30, ly + 16, "LEAD  •  MARKETS", RED)
    hf = font(SANS_B, 40)
    lines = wrap(d, "BITCOIN SINKS BELOW $50,000", hf, 560)
    text_block(d, lx + 30, ly + 52, lines, hf, INK, leading=46)
    df = font(SANS, 21)
    deck = ("Quantum-encryption fears shake crypto markets; "
            "lowest since August 2024.")
    text_block(d, lx + 30, ly + 52 + 46 * len(lines) + 8,
               wrap(d, deck, df, 560), df, GREY, leading=26)
    coin(d, 850, ly + 78, 54)
    chart_down(d, 700, ly + 128, 950, ly + 202)

    # ---- 2x2 grid ----
    gy, gh, gw, gap = 400, 178, 476, 16
    story_card(d, 28, gy, gw, gh, "USA", BLUE,
               "COURT CLEARS FORT HOOD FIRING SQUAD",
               "Execution set for today — first U.S. military "
               "execution since 1961.",
               lambda dd, x, y, s: courthouse(dd, x, y + 8, s - 16, BLUE))
    story_card(d, 28 + gw + gap, gy, gw, gh, "ASIA", TEAL,
               "KIM ENDS FIRST STATE VISIT TO CHINA",
               "North Korea's leader returns home by train "
               "after talks with Xi Jinping.",
               lambda dd, x, y, s: train(dd, x, y + 8, s - 8, TEAL))
    story_card(d, 28, gy + gh + gap, gw, gh, "MIDDLE EAST", (90, 60, 140),
               "FLOODS SWAMP GAZA CAMPS",
               "22,500 tents damaged, 5,000 families hit; "
               "a five-year-old boy dies.",
               lambda dd, x, y, s: tent_rain(dd, x, y + 14, s - 16, (90, 60, 140)))
    story_card(d, 28 + gw + gap, gy + gh + gap, gw, gh, "RUSSIA", RED,
               "FIVE DIE IN FIRE AT NUCLEAR CENTRE",
               "Blast at the Sarov arms research site; "
               "officials say no radiation risk.",
               lambda dd, x, y, s: flame(dd, x + 14, y + 6, s - 16, RED))

    # ---- Nobel strip ----
    ny, nh = 788, 108
    card(d, 28, ny, 968, nh)
    medal(d, 48, ny + 12, 62)
    kicker(d, 140, ny + 14, "NORWAY", GOLD)
    hf2 = font(SANS_B, 26)
    d.text((140, ny + 46), "NOBEL PEACE CHAIR OUSTED — A FIRST IN 125 YEARS",
           font=hf2, fill=INK)
    d.text((140, ny + 78),
           "Labour Party declines to renew Jorgen Watne Frydnes; "
           "prize awarded 10 Dec.",
           font=font(SANS, 18), fill=GREY)

    # ---- Footer: more of the day ----
    fy = 912
    d.rectangle([28, fy, 996, fy + 2], fill=INK)
    ff = font(SANS_B, 18)
    items = [
        ("GERMANY", "summons Russia's envoy after a drone damages its Kyiv embassy."),
        ("UN", "warns of famine risk in the Horn of Africa; $2.8bn aid gap."),
        ("VENEZUELA", "Gonzalez returns after two years in exile."),
    ]
    yy = fy + 10
    for tag, rest in items:
        d.text((28, yy), "•  " + tag + " — " + rest, font=ff, fill=INK)
        yy += 24
    d.text((28, 994), "Also: World Soil Day  •  Sources: Reuters, AP, UN News — 5 Dec 2026",
           font=font(SANS, 16), fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
