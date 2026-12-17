#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real light-indigo UI: shelf-label strip with barcode ticks,
stock pills and KPI cards.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#6366f1"
ACCENT2 = "#38bdf8"


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


ROWS = [("DET-1L  Laundry detergent 1 L", "OUT 0/8", "14.90", (225, 29, 72)),
        ("CAF-250  Ground coffee 250 g", "LOW 4/12", "18.90", (245, 158, 11)),
        ("CHO-100  Chocolate bar 100 g", "OK 60/20", "7.12", hx(ACCENT)),
        ("SAB-90  Bar soap 90 g", "OK 140/30", "3.50", hx(ACCENT))]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (238, 242, 255))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(238 - int(10 * y / H), 242 - int(8 * y / H), 255))
    d.ellipse([-180, -240, 440, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 440, 1380, 920], fill=hx(ACCENT2) + (48,))
    # top bar pills
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 185), outline=(199, 210, 254))
    d.text((72, 50), "ARA 1298 · Small Shop Assistant", font=font(25, True), fill=(49, 46, 129))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 190))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(255, 255, 255) if i == 0 else (67, 56, 202))
    d.text((52, 118), "Shelf-label strip · task queue", font=font(30, True), fill=(49, 46, 129))
    # hero: perforated label strip
    d.rounded_rectangle([48, 180, 700, 690], 28, fill=(255, 255, 255, 235), outline=(165, 180, 252), width=3)
    for i, (name, badge, price, col) in enumerate(ROWS):
        y = 196 + i * 122
        if i:
            for x in range(64, 690, 22):
                d.line([(x, y - 8), (x + 11, y - 8)], fill=(199, 210, 254), width=3)
        d.text((76, y + 8), name, font=font(22, True), fill=(30, 27, 75))
        # barcode ticks, pulse on the selected row
        sel = i == 1
        for j in range(16):
            x = 76 + j * 14
            h = 30 + ((j * 7 + i * 3) % 5) * 5 + (int(6 * t) if sel else 0)
            d.rectangle([x, y + 78 - h, x + (3 + (j % 3) * 2), y + 78], fill=(49, 46, 129))
        d.rounded_rectangle([330, y + 42, 500, y + 84], 21, fill=col)
        d.text((348, y + 51), badge, font=font(20, True), fill=(255, 255, 255))
        d.text((560, y + 36), price, font=font(36, True), fill=(49, 46, 129))
    # side KPI cards
    cards = [("SKUS", "8"), ("LABELS TO PRINT", "3"), ("REORDER COST", "980.00")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28, fill=(255, 255, 255, 225), outline=(199, 210, 254))
        d.text((762, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 48), val, font=font(38, True), fill=(49, 46, 129))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT))
    d.text((762, 596), "1. restock DET-1L", font=font(24, True), fill=(255, 255, 255))
    d.text((762, 634), "order 28 units", font=font(21), fill=(224, 231, 255))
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
