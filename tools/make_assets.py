#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Mirrors the web UI: dark premium sky, amber (#fbbf24) falling streaks,
glass cards and big numbers for the Geminids demo night (2026-12-13).
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (251, 191, 36)
ACCENT2 = (249, 115, 22)


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (8, 7, 20))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(8 + 10 * y / H), int(7 + 8 * y / H), int(20 + 22 * y / H)))
    d.ellipse([760, -260, 1340, 320], fill=ACCENT + (42,))
    d.ellipse([-220, 430, 380, 950], fill=(79, 70, 229, 40))
    # top bar pills
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255, 255, 255, 18),
                        outline=ACCENT + (90,))
    d.text((72, 50), "ARA 1402 · Meteor Shower Watch", font=font(25, True),
           fill=(255, 247, 224))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=ACCENT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(42, 21, 3) if i == 0 else (253, 230, 138))
    d.text((52, 118), "Falling-streak field · Geminids peak eve",
           font=font(30, True), fill=(255, 247, 224))
    # hero sky panel with falling streaks
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(10, 8, 30, 235),
                        outline=ACCENT + (80,), width=2)
    rng = random.Random(1402)
    for _ in range(110):
        x, y = rng.uniform(70, 680), rng.uniform(200, 620)
        r = rng.uniform(1, 2.4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rng.randint(90, 220)))
    for i in range(18):
        rng2 = random.Random(1402 + i * 37)
        x0 = rng2.uniform(180, 680)
        y0 = rng2.uniform(210, 520)
        length = rng2.uniform(90, 220)
        prog = (t * 1.4 + rng2.uniform(0, 1)) % 1.0
        hx = x0 - prog * 260
        hy = y0 + prog * 160
        alpha = int(255 * math.sin(math.pi * prog))
        dx, dy = length * 0.85, -length * 0.53
        for k in range(10):
            a = int(alpha * k / 10)
            d.line([(hx + dx * k / 10, hy + dy * k / 10),
                    (hx + dx * (k + 1) / 10, hy + dy * (k + 1) / 10)],
                   fill=ACCENT + (a,), width=4)
        d.ellipse([hx - 5, hy - 5, hx + 5, hy + 5], fill=(255, 247, 224, alpha))
    d.rounded_rectangle([72, 612, 430, 666], 27, fill=(0, 0, 0, 150),
                        outline=ACCENT + (140,))
    d.text((94, 626), "Geminids · 37.8 /h · good", font=font(23, True),
           fill=(253, 230, 138))
    # side KPI cards
    cards = [("EST. VISIBLE / HOUR", "37.8"), ("BEST ZHR (IDEAL)", "150"),
             ("DAYS TO NEXT PEAK", "1")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28,
                            fill=(255, 255, 255, 16), outline=ACCENT + (70,))
        d.text((762, y + 18), lab, font=font(19, True), fill=ACCENT)
        d.text((762, y + 46), val, font=font(40, True), fill=(255, 255, 255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=(255, 255, 255, 12),
                        outline=(255, 255, 255, 45))
    d.text((762, 594), "After midnight · radiant north", font=font(21, True),
           fill=(243, 232, 200))
    d.text((762, 630), "Look 45° away from Gemini", font=font(21),
           fill=(214, 201, 168))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
