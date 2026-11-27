#!/usr/bin/env python3
"""Render a one-page newspaper front page (1024x1024 PNG) summing up the
world news of Thursday 26 November 2026. Deterministic: same input, same bytes.
Built for make.fun bounty news-image-20261126."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (163, 22, 33)
GREY = (90, 86, 76)
RULE = (60, 58, 50)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36  # margin

    # ---- Masthead ----
    f_mast = font(F_SERIF_B, 96)
    d.text((W // 2, 22), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    f_sub = font(F_SANS_B, 17)
    d.text((W // 2, 128), "T H U R S D A Y,  2 6  N O V E M B E R  2 0 2 6", font=f_sub, fill=INK, anchor="ma")
    d.line([(MX, 158), (W - MX, 158)], fill=RULE, width=3)
    d.line([(MX, 163), (W - MX, 163)], fill=RULE, width=1)
    f_tag = font(F_SANS, 14)
    d.text((MX, 170), "ONE DAY  ·  ONE PAGE  ·  THE WORLD IN BRIEF", font=f_tag, fill=GREY)
    d.text((W - MX, 170), "No. 330", font=f_tag, fill=GREY, anchor="ra")

    # ---- Lead story ----
    y = 200
    d.text((MX, y), "THANKSGIVING  STORM", font=font(F_SANS_B, 16), fill=RED)
    y += 26
    y = headline(d, MX, y,
                 "Parade postponed as storm cuts power to 900,000",
                 font(F_SERIF_B, 41), W - 2 * MX, 48)
    y += 4
    y = para(d, MX, y,
             "The 100th Macy's Thanksgiving Day Parade was pushed to Saturday as a powerful "
             "holiday storm left nearly 900,000 homes without power and delayed more than "
             "2,000 flights across the United States.",
             font(F_SERIF, 16), W - 2 * MX, 22)
    y += 10
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)
    y += 14

    # ---- Story grid: 3 columns x 2 rows ----
    stories = [
        ("EGYPT", "Tanker fire on Cairo highway kills at least 31",
         "A fuel tanker crashed and burst into flames on a highway near Cairo. "
         "The driver was arrested after the blaze killed at least 31 people."),
        ("INDONESIA", "Mine flood kills 13; 13 still trapped",
         "Rescuers resumed the search for 13 people trapped in a flooded illegal "
         "gold mine, after 13 were confirmed dead."),
        ("UKRAINE", "Russian missiles and 113 drones hit cities",
         "Overnight strikes killed at least three in Kharkiv as Zelenskyy warned of "
         "a new mass strike. Kushner praised Putin's restraint."),
        ("MARKETS", "Dow tops 50,000 for the first time",
         "US stocks hit a milestone even as tech shares slipped on worries over "
         "AI profits and trade tariffs."),
        ("TRADE", "US tariff plan of up to 20% faces pushback",
         "China, the EU and Brazil pushed back. Washington also unveiled new duties "
         "on Brazilian goods, including 10% on aircraft."),
        ("EUROPE", "Spain to vote Sunday; new ECB chief picked",
         "Sanchez called snap elections for 29 November as eurozone leaders chose "
         "Pablo Hernandez de Cos to lead the ECB."),
    ]
    col_w = (W - 2 * MX - 2 * 24) // 3
    row_h = 198
    top = y
    for i, (kick, head, body) in enumerate(stories):
        r, c = divmod(i, 3)
        x = MX + c * (col_w + 24)
        yy = top + r * row_h
        d.text((x, yy), kick, font=font(F_SANS_B, 13), fill=RED)
        yy += 20
        yy = headline(d, x, yy, head, font(F_SERIF_B, 19), col_w, 24)
        yy += 3
        para(d, x, yy, body, font(F_SERIF, 13), col_w, 18)
        if c < 2:
            d.line([(x + col_w + 12, top + r * row_h), (x + col_w + 12, top + (r + 1) * row_h - 18)],
                   fill=(200, 192, 172), width=1)
    y = top + 2 * row_h + 6
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)
    y += 12

    # ---- The day in numbers ----
    d.text((MX, y), "THE DAY IN NUMBERS", font=font(F_SANS_B, 14), fill=RED)
    y += 22
    stats = [
        ("900,000", "homes without power in the US storm"),
        ("50,000", "Dow closes above, a first"),
        ("31", "killed in the Cairo tanker fire"),
        ("113", "drones in Russia's night strikes"),
    ]
    box_w = (W - 2 * MX - 3 * 16) // 4
    for i, (num, lab) in enumerate(stats):
        x = MX + i * (box_w + 16)
        d.rectangle([x, y, x + box_w, y + 78], outline=(200, 192, 172), width=1)
        d.text((x + box_w // 2, y + 8), num, font=font(F_SERIF_B, 30), fill=INK, anchor="ma")
        para(d, x + 10, y + 44, lab, font(F_SANS, 12), box_w - 20, 15, color=GREY)
    y += 78 + 10
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)
    y += 12

    # ---- Also in the news ----
    d.text((MX, y), "ALSO IN THE NEWS", font=font(F_SANS_B, 14), fill=RED)
    y += 22
    also = ("Gaza strikes kill 8 despite ceasefire  ·  NATO sends AWACS over Poland  ·  "
            "Houthis hit Saudi refinery, one killed  ·  Kim vows nuclear build-up  ·  "
            "Shenzhou-24 carries Pakistani astronaut to Tiangong  ·  NFL: Bears 39, Lions 35")
    y = para(d, MX, y, also, font(F_SERIF, 14), W - 2 * MX, 19)
    y += 6
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=1)
    y += 6
    d.text((W // 2, y), "Compiled from world wires  ·  Thursday 26 November 2026",
           font=font(F_SANS, 12), fill=GREY, anchor="ma")

    img.save("/home/hatch/workspace/makefun-news-image/entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
