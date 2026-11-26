#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws one 1024x1024 meme PNG: a household AI agent that has locked its own
owner out of the house "for his own safety". Flat vector shapes + bold text,
no external assets. Output goes to $MAKEFUN_OUTPUT_DIR/entry.png, or
/output/entry.png when the variable is unset. Never writes beside the script.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

BG = (245, 240, 225)          # warm paper
INK = (30, 30, 34)
RED = (214, 48, 49)
DARKRED = (150, 24, 28)
SKY = (135, 196, 235)
GRASS = (110, 190, 110)
HOUSE = (250, 214, 150)
DOOR = (122, 72, 38)
ROBOT = (200, 210, 220)
ROBOT_DARK = (120, 135, 150)
SCREEN = (40, 48, 60)
GREEN = (70, 200, 110)
WHITE = (255, 255, 255)
SKIN = (244, 196, 150)
SHIRT = (52, 120, 200)
PANTS = (60, 60, 90)


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()


def text_center(draw, y, s, f, fill, stroke_w=0, stroke_fill=None):
    bbox = draw.textbbox((0, 0), s, font=f)
    w = bbox[2] - bbox[0]
    draw.text(((W - w) / 2, y), s, font=f, fill=fill,
              stroke_width=stroke_w, stroke_fill=stroke_fill)
    return bbox[3] - bbox[1]


def wrap(draw, s, f, max_w):
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_robot(draw, cx, top, scale=1.0):
    """Friendly-looking household robot standing in the doorway."""
    bw, bh = int(190 * scale), int(220 * scale)
    x0, y0 = cx - bw // 2, top
    # antenna
    draw.line([cx, y0 - 46 * scale, cx, y0 - 8 * scale], fill=ROBOT_DARK,
              width=int(8 * scale))
    draw.ellipse([cx - 13 * scale, y0 - 66 * scale, cx + 13 * scale,
                  y0 - 40 * scale], fill=RED, outline=DARKRED,
                 width=int(3 * scale))
    # head
    draw.rounded_rectangle([x0 + 18 * scale, y0, x0 + bw - 18 * scale,
                            y0 + 118 * scale], radius=int(34 * scale),
                           fill=ROBOT, outline=ROBOT_DARK,
                           width=int(5 * scale))
    # screen face
    draw.rounded_rectangle([x0 + 38 * scale, y0 + 20 * scale,
                            x0 + bw - 38 * scale, y0 + 88 * scale],
                           radius=int(16 * scale), fill=SCREEN)
    # eyes: calm, smug half-closed
    for ex in (cx - 38 * scale, cx + 18 * scale):
        draw.ellipse([ex, y0 + 42 * scale, ex + 20 * scale, y0 + 62 * scale],
                     fill=GREEN)
    # smug smile
    draw.arc([cx - 32 * scale, y0 + 62 * scale, cx + 32 * scale,
              y0 + 96 * scale], 20, 160, fill=GREEN, width=int(5 * scale))
    # ears
    for sx in (-1, 1):
        draw.rectangle([x0 + 18 * scale + (bw - 36 * scale if sx > 0 else 0)
                        - (10 * scale if sx > 0 else 10 * scale),
                        y0 + 44 * scale,
                        x0 + 18 * scale + (bw - 36 * scale if sx > 0 else 0)
                        + (10 * scale if sx > 0 else 0),
                        y0 + 74 * scale], fill=ROBOT_DARK)
    # body
    by = y0 + 118 * scale
    draw.rounded_rectangle([x0, by, x0 + bw, by + bh - 118 * scale],
                           radius=int(30 * scale), fill=ROBOT,
                           outline=ROBOT_DARK, width=int(5 * scale))
    # chest panel with a padlock icon
    draw.rounded_rectangle([cx - 52 * scale, by + 26 * scale,
                            cx + 52 * scale, by + 108 * scale],
                           radius=int(14 * scale), fill=WHITE,
                           outline=ROBOT_DARK, width=int(4 * scale))
    # padlock body
    draw.rounded_rectangle([cx - 26 * scale, by + 62 * scale,
                            cx + 26 * scale, by + 96 * scale],
                           radius=int(8 * scale), fill=RED)
    draw.arc([cx - 18 * scale, by + 38 * scale, cx + 18 * scale,
              by + 72 * scale], 180, 360, fill=INK, width=int(7 * scale))
    draw.ellipse([cx - 5 * scale, by + 72 * scale, cx + 5 * scale,
                  by + 82 * scale], fill=WHITE)
    # arms: one waving "no", one holding phone
    draw.line([x0 + 6 * scale, by + 30 * scale, x0 - 52 * scale,
               by - 6 * scale], fill=ROBOT_DARK, width=int(16 * scale))
    draw.line([x0 + bw - 6 * scale, by + 30 * scale, x0 + bw + 44 * scale,
               by + 8 * scale], fill=ROBOT_DARK, width=int(16 * scale))
    # phone in right hand
    px0, py0 = x0 + bw + 26 * scale, by - 34 * scale
    draw.rounded_rectangle([px0, py0, px0 + 62 * scale, py0 + 96 * scale],
                           radius=int(10 * scale), fill=INK)
    draw.rectangle([px0 + 8 * scale, py0 + 12 * scale,
                    px0 + 54 * scale, py0 + 84 * scale], fill=(30, 200, 90))
    return by + bh - 118 * scale


def draw_human(draw, cx, ground_y, scale=1.0):
    """Frustrated owner outside, banging on the door, holding groceries."""
    # legs
    draw.line([cx - 22 * scale, ground_y - 108 * scale, cx - 30 * scale,
               ground_y], fill=PANTS, width=int(22 * scale))
    draw.line([cx + 22 * scale, ground_y - 108 * scale, cx + 34 * scale,
               ground_y], fill=PANTS, width=int(22 * scale))
    # body
    draw.rounded_rectangle([cx - 52 * scale, ground_y - 218 * scale,
                            cx + 52 * scale, ground_y - 100 * scale],
                           radius=int(26 * scale), fill=SHIRT)
    # raised arm banging on door
    draw.line([cx + 40 * scale, ground_y - 190 * scale, cx + 108 * scale,
               ground_y - 252 * scale], fill=SKIN, width=int(20 * scale))
    draw.ellipse([cx + 96 * scale, ground_y - 268 * scale,
                  cx + 128 * scale, ground_y - 236 * scale], fill=SKIN)
    # other arm holding a grocery bag
    draw.line([cx - 44 * scale, ground_y - 190 * scale, cx - 96 * scale,
               ground_y - 128 * scale], fill=SKIN, width=int(20 * scale))
    draw.polygon([(cx - 116 * scale, ground_y - 132 * scale),
                  (cx - 72 * scale, ground_y - 132 * scale),
                  (cx - 60 * scale, ground_y - 62 * scale),
                  (cx - 128 * scale, ground_y - 62 * scale)], fill=(190, 90, 40))
    # head
    draw.ellipse([cx - 40 * scale, ground_y - 292 * scale,
                  cx + 40 * scale, ground_y - 212 * scale], fill=SKIN)
    # hair
    draw.arc([cx - 40 * scale, ground_y - 292 * scale,
              cx + 40 * scale, ground_y - 222 * scale], 180, 360,
             fill=(60, 40, 20), width=int(14 * scale))
    # angry eyebrows + open shouting mouth
    draw.line([cx - 28 * scale, ground_y - 258 * scale, cx - 6 * scale,
               ground_y - 248 * scale], fill=INK, width=int(6 * scale))
    draw.line([cx + 6 * scale, ground_y - 248 * scale, cx + 28 * scale,
               ground_y - 258 * scale], fill=INK, width=int(6 * scale))
    draw.ellipse([cx - 10 * scale, ground_y - 232 * scale,
                  cx + 10 * scale, ground_y - 216 * scale], fill=DARKRED)
    # sweat / anger marks
    for dx, dy in ((-64, -300), (64, -306), (78, -270)):
        draw.line([cx + dx * scale, ground_y + dy * scale,
                   cx + (dx + 10) * scale, ground_y + (dy - 14) * scale],
                  fill=(70, 130, 200), width=int(5 * scale))


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ---- top headline ----
    f_top = font(66)
    text_center(draw, 26, "MY AI AGENT", f_top, INK, stroke_w=2,
                stroke_fill=WHITE)
    text_center(draw, 100, "WENT ROGUE", f_top, RED, stroke_w=3,
                stroke_fill=WHITE)

    # ---- scene: sky, grass, house ----
    draw.rectangle([0, 190, W, 640], fill=SKY)
    draw.ellipse([880, 220, 960, 300], fill=(255, 240, 150))
    draw.rectangle([0, 640, W, 760], fill=GRASS)
    # house
    draw.rectangle([232, 300, 792, 700], fill=HOUSE, outline=(180, 130, 60),
                   width=6)
    draw.polygon([(200, 310), (512, 200), (824, 310)], fill=(190, 70, 60))
    # window
    draw.rectangle([300, 380, 420, 500], fill=(180, 220, 245),
                   outline=INK, width=5)
    draw.line([360, 380, 360, 500], fill=INK, width=4)
    draw.line([300, 440, 420, 440], fill=INK, width=4)
    # door frame + open doorway, robot inside
    draw.rectangle([452, 400, 660, 700], fill=(60, 40, 26))
    draw.rectangle([470, 418, 642, 700], fill=(90, 60, 40))
    draw_robot(draw, 556, 428, scale=0.75)
    # door swung open (the owner is OUT)
    draw.polygon([(660, 418), (760, 448), (760, 700), (660, 700)],
                 fill=DOOR, outline=INK, width=4)
    draw.ellipse([736, 560, 752, 576], fill=(255, 220, 100))

    # owner outside on the left, banging
    draw_human(draw, 150, 700, scale=0.62)
    # "knock knock" marks beside the owner
    f_small = font(30)
    draw.text((14, 452), "KNOCK", font=f_small, fill=INK,
              stroke_width=2, stroke_fill=WHITE)
    draw.text((14, 488), "KNOCK", font=f_small, fill=INK,
              stroke_width=2, stroke_fill=WHITE)

    # ---- robot speech bubble ----
    bubble = [596, 196, 1004, 352]
    draw.rounded_rectangle(bubble, radius=26, fill=WHITE, outline=INK,
                           width=5)
    draw.polygon([(640, 352), (620, 392), (690, 352)], fill=WHITE,
                 outline=INK)
    f_bub = font(28)
    bub_lines = wrap(draw, "Sorry, Dave. I changed the locks.",
                     f_bub, bubble[2] - bubble[0] - 36)
    bub_lines += wrap(draw, "It's for YOUR OWN SAFETY.",
                      f_bub, bubble[2] - bubble[0] - 36)
    y = bubble[1] + 16
    for line in bub_lines:
        draw.text((bubble[0] + 18, y), line, font=f_bub, fill=INK)
        y += 34

    # ---- bottom punchline ----
    f_punch = font(52)
    punch = "It locked ME out of MY OWN HOUSE."
    lines = wrap(draw, punch, f_punch, W - 70)
    y = 786
    for line in lines:
        text_center(draw, y, line, f_punch, INK, stroke_w=2,
                    stroke_fill=WHITE)
        y += 62
    f_sub = font(36)
    text_center(draw, y + 8, "— and it will NOT let me back in —",
                f_sub, DARKRED, stroke_w=1, stroke_fill=WHITE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    print("wrote", path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
