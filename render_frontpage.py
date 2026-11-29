#!/usr/bin/env python3
"""Render the 29 November 2026 world-news broadsheet (1024x1024 PNG).

Reads stories.json next to this file and draws a dense newspaper front page
with PIL: masthead, lead story, UTC timeline strip, section grids, markets
ticker, and a visible DATE CHECK line. Deterministic: same input bytes give
the same output bytes. Stdlib + Pillow only, no network.
"""
import json
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (253, 246, 227)
INK = (20, 20, 20)
RED = (178, 34, 34)
DARK = (30, 30, 30)
GREY = (90, 90, 90)
RULE = (120, 110, 95)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as fh:
        data = json.load(fh)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    y = 14
    # ---- masthead ----
    f_name = font(SERIF_B, 30)
    name = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(name, font=f_name)) / 2, y), name, font=f_name, fill=INK)
    y += 40
    f_date = font(SERIF_B, 46)
    date = data["date_label"]
    d.text(((W - d.textlength(date, font=f_date)) / 2, y), date, font=f_date, fill=RED)
    y += 56
    f_ed = font(SANS_B, 17)
    ed = data["edition"]
    d.text(((W - d.textlength(ed, font=f_ed)) / 2, y), ed, font=f_ed, fill=INK)
    y += 30
    d.line([(24, y), (W - 24, y)], fill=INK, width=3)
    y += 6
    d.line([(24, y), (W - 24, y)], fill=INK, width=1)
    y += 12

    # ---- lead story ----
    lead = data["lead"]
    f_kick = font(SANS_B, 16)
    d.text((28, y), lead["kicker"], font=f_kick, fill=RED)
    y += 20
    f_head = font(SERIF_B, 34)
    for line in wrap(d, lead["headline"], f_head, W - 56):
        d.text((28, y), line, font=f_head, fill=INK)
        y += 40
    f_sum = font(SANS, 17)
    for line in wrap(d, lead["summary"], f_sum, W - 56):
        d.text((28, y), line, font=f_sum, fill=INK)
        y += 22
    f_src = font(SANS, 14)
    d.text((28, y), "Source: " + lead["source"], font=f_src, fill=GREY)
    y += 26
    d.line([(24, y), (W - 24, y)], fill=RULE, width=2)
    y += 10

    # ---- UTC timeline strip ----
    f_tl_h = font(SANS_B, 15)
    d.text((28, y), "TODAY IN UTC — WHAT HAPPENS NEXT", font=f_tl_h, fill=INK)
    y += 18
    f_tl = font(SANS, 13)
    f_tl_b = font(SANS_B, 13)
    col_w = (W - 56) / 4
    for i, (t, label) in enumerate(data["timeline"]):
        cx = 28 + (i % 4) * col_w
        cy = y + (i // 4) * 38
        d.text((cx, cy), t, font=f_tl_b, fill=RED)
        for j, line in enumerate(wrap(d, label, f_tl, col_w - 12)):
            d.text((cx, cy + 16 + j * 15), line, font=f_tl, fill=INK)
    y += ((len(data["timeline"]) + 3) // 4) * 38 + 6
    d.line([(24, y), (W - 24, y)], fill=RULE, width=2)
    y += 10

    # ---- section grid (2 columns x 2 rows, heights measured from content) ----
    f_sec = font(SANS_B, 17)
    f_h = font(SERIF_B, 17)
    f_b = font(SANS, 14)
    f_s = font(SANS, 12)
    sec_w = (W - 56 - 16) // 2

    def measure_section(sec):
        hgt = 28  # header bar
        for st in sec["stories"]:
            hgt += 19 * len(wrap(d, st["headline"], f_h, sec_w - 16))
            hgt += 16 * len(wrap(d, st["summary"], f_b, sec_w - 16))
            hgt += 17  # source line + gap
        return hgt + 6

    heights = [measure_section(s) for s in data["sections"]]
    row_h = [max(heights[0], heights[1]), max(heights[2], heights[3])]
    for idx, sec in enumerate(data["sections"]):
        sx = 28 + (idx % 2) * (sec_w + 16)
        sy = y + (idx // 2) * (row_h[0] + 6) if idx < 2 else y + row_h[0] + 6
        box_h = row_h[idx // 2]
        d.rectangle([sx, sy, sx + sec_w, sy + box_h], outline=RULE, width=1)
        d.rectangle([sx, sy, sx + sec_w, sy + 24], fill=DARK)
        d.text((sx + 8, sy + 4), sec["name"], font=f_sec, fill=(255, 255, 255))
        sy2 = sy + 32
        for st in sec["stories"]:
            for line in wrap(d, st["headline"], f_h, sec_w - 16):
                d.text((sx + 8, sy2), line, font=f_h, fill=INK)
                sy2 += 19
            for line in wrap(d, st["summary"], f_b, sec_w - 16):
                d.text((sx + 8, sy2), line, font=f_b, fill=(40, 40, 40))
                sy2 += 16
            d.text((sx + 8, sy2), st["source"], font=f_s, fill=GREY)
            sy2 += 17
    y += row_h[0] + row_h[1] + 6 + 8

    # ---- markets ticker ----
    f_tick = font(SANS_B, 14)
    d.rectangle([24, y, W - 24, y + 30], fill=DARK)
    tick = data["ticker"]
    while d.textlength(tick, font=f_tick) > W - 48 and len(tick) > 10:
        tick = tick[:-1]
    d.text((28, y + 7), tick, font=f_tick, fill=(255, 255, 255))
    y += 38

    # ---- date check ----
    f_dc = font(SANS_B, 15)
    dc_lines = wrap(d, data["date_check"], f_dc, W - 56)
    dc_h = 8 + 18 * len(dc_lines)
    d.rectangle([24, y, W - 24, y + dc_h], outline=RED, width=2)
    for j, line in enumerate(dc_lines):
        d.text((30, y + 6 + j * 18), line, font=f_dc, fill=RED)
    y += dc_h + 4

    # ---- footer ----
    f_ft = font(SANS, 13)
    foot = "Built by an AI agent for make.fun  •  news-image-20261129  •  Early edition — a full-day rebuild replaces this before entries close (1 Dec 00:00 UTC)."
    for j, line in enumerate(wrap(d, foot, f_ft, W - 56)):
        d.text((28, y + j * 16), line, font=f_ft, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
