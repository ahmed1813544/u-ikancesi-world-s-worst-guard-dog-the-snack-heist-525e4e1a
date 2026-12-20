#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

A wordless comedy image, drawn entirely in code with the Python standard
library. A big friendly golden dog stands on its hind legs, paws on the
kitchen counter, beaming with dopey pride while it helps a tiny raccoon
raid the snacks: the raccoon stands on the counter stuffing its cheeks,
clutching a frosted donut, next to a cookie jar and a box of donuts.

Writes one image to /output/entry.png (1024x1024, under 1 MiB).
"""
import math
import os
import struct
import sys
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
WALL = (251, 239, 210)
WALL_SHADE = (243, 226, 188)
FLOOR = (217, 160, 91)
FLOOR_LINE = (196, 138, 70)
COUNTER_TOP = (238, 199, 143)
COUNTER_FACE = (183, 122, 69)
COUNTER_EDGE = (160, 100, 52)
OUTLINE = (58, 42, 32)

DOG = (232, 169, 79)
DOG_DARK = (201, 131, 47)
DOG_LIGHT = (251, 227, 176)
NOSE = (58, 42, 32)
TONGUE = (242, 125, 138)
MOUTH = (122, 52, 44)
COLLAR = (217, 58, 58)

RAC = (154, 160, 166)
RAC_DARK = (90, 96, 102)
RAC_MASK = (62, 68, 74)
RAC_CREAM = (237, 230, 218)

DOUGH = (224, 164, 92)
FROST = (242, 125, 156)
JAR_GLASS = (191, 227, 234)
JAR_LID = (201, 131, 47)
COOKIE = (176, 122, 62)
CHIP = (90, 58, 26)
BOX = (245, 178, 198)

# ---------------------------------------------------------------- canvas
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i] = c[0]
        px[i + 1] = c[1]
        px[i + 2] = c[2]


def fill_rect(x0, y0, x1, y1, c):
    x0 = max(0, x0)
    y0 = max(0, y0)
    x1 = min(W, x1)
    y1 = min(H, y1)
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        for x in range(x0, x1):
            px[i] = c[0]
            px[i + 1] = c[1]
            px[i + 2] = c[2]
            i += 3


def disc(cx, cy, r, c):
    r = int(r)
    for y in range(cy - r, cy + r + 1):
        dy = y - cy
        dx = int(math.sqrt(max(0, r * r - dy * dy)))
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    rx = int(rx)
    ry = int(ry)
    for y in range(cy - ry, cy + ry + 1):
        dy = (y - cy) / ry
        dx = int(rx * math.sqrt(max(0.0, 1.0 - dy * dy)))
        for x in range(cx - dx, cx + dx + 1):
            put(x, y, c)


def poly(points, c):
    # Scanline polygon fill.
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                t = (y - y0) / (y1 - y0)
                xs.append(x0 + t * (x1 - x0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                put(x, y, c)


def thick_line(x0, y0, x1, y1, w, c):
    dist = math.hypot(x1 - x0, y1 - y0)
    steps = max(1, int(dist))
    for i in range(steps + 1):
        t = i / steps
        disc(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), w // 2, c)


def arc(cx, cy, r, a0, a1, w, c):
    a = a0
    while a <= a1:
        disc(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), w // 2, c)
        a += 0.02


def round_rect(x, y, w, h, r, c):
    fill_rect(x + r, y, x + w - r, y + h, c)
    fill_rect(x, y + r, x + w, y + h - r, c)
    disc(x + r, y + r, r, c)
    disc(x + w - r, y + r, r, c)
    disc(x + r, y + h - r, r, c)
    disc(x + w - r, y + h - r, r, c)


def outline_ellipse(cx, cy, rx, ry, w, c):
    a = 0.0
    while a < 2 * math.pi:
        disc(int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)), w // 2, c)
        a += 0.01


# ---------------------------------------------------------------- scene
def draw():
    # Wall and floor.
    fill_rect(0, 0, W, 620, WALL)
    fill_rect(0, 620, W, H, FLOOR)
    # Floor plank lines.
    for y in (700, 800, 900, 990):
        fill_rect(0, y, W, y + 5, FLOOR_LINE)
    # Soft sun patch on the wall.
    ellipse(860, 140, 190, 105, WALL_SHADE)

    # Kitchen counter: top surface and front face.
    fill_rect(0, 600, W, 645, COUNTER_TOP)
    fill_rect(0, 645, W, 760, COUNTER_FACE)
    fill_rect(0, 640, W, 648, COUNTER_EDGE)
    # Counter front panels.
    fill_rect(120, 670, 124, 740, (168, 108, 58))
    fill_rect(880, 670, 884, 740, (168, 108, 58))

    # ---------------------------------------------------------- the dog
    # Wagging tail sticking out to the left, mid-body, with motion lines.
    thick_line(160, 820, 70, 800, 40, DOG_DARK)
    thick_line(70, 800, 45, 750, 40, DOG_DARK)
    disc(45, 745, 26, DOG)
    arc(20, 730, 42, 2.4, 4.2, 7, OUTLINE)
    arc(95, 700, 38, 2.8, 4.4, 7, OUTLINE)

    # Body, standing on hind legs, leaning on the counter.
    ellipse(280, 790, 160, 245, DOG)
    ellipse(300, 830, 105, 195, DOG_LIGHT)  # chest / belly
    # Hind feet.
    ellipse(185, 985, 62, 34, DOG_DARK)
    ellipse(360, 985, 62, 34, DOG_DARK)
    disc(185, 990, 12, NOSE)
    disc(360, 990, 12, NOSE)

    # Front legs reaching up to the counter, paws resting on it.
    thick_line(200, 700, 300, 612, 64, DOG_DARK)
    thick_line(365, 700, 425, 612, 64, DOG_DARK)
    thick_line(200, 700, 300, 612, 52, DOG)
    thick_line(365, 700, 425, 612, 52, DOG)
    ellipse(300, 612, 46, 26, DOG_LIGHT)
    ellipse(425, 612, 46, 26, DOG_LIGHT)

    # Red collar, proud and visible.
    arc(280, 640, 150, 0.35, math.pi - 0.35, 26, COLLAR)

    # Floppy ears.
    ellipse(160, 430, 48, 100, DOG_DARK)
    ellipse(440, 430, 48, 100, DOG_DARK)
    ellipse(168, 445, 26, 70, DOG)
    ellipse(432, 445, 26, 70, DOG)

    # Head.
    disc(300, 400, 150, DOG)
    # Cream muzzle.
    ellipse(300, 472, 98, 72, DOG_LIGHT)
    # Big black nose.
    ellipse(300, 438, 40, 28, NOSE)
    disc(288, 430, 8, (230, 230, 230))
    # Closed happy eyes (upside-down U arcs) + raised happy brows.
    arc(228, 392, 30, math.pi, 2 * math.pi, 11, OUTLINE)
    arc(372, 392, 30, math.pi, 2 * math.pi, 11, OUTLINE)
    arc(228, 352, 34, math.pi * 1.15, math.pi * 1.85, 8, DOG_DARK)
    arc(372, 352, 34, math.pi * 1.15, math.pi * 1.85, 8, DOG_DARK)
    # Huge open grin: dark open mouth, cream muzzle overlapping its top
    # edge so it reads as a smile, tongue lolling out of it.
    ellipse(300, 520, 78, 48, MOUTH)
    ellipse(300, 488, 82, 40, DOG_LIGHT)
    ellipse(300, 556, 40, 46, TONGUE)
    thick_line(300, 542, 300, 582, 5, (196, 84, 100))
    # Freckle dots on the muzzle.
    disc(240, 500, 5, DOG_DARK)
    disc(258, 515, 5, DOG_DARK)
    disc(360, 500, 5, DOG_DARK)
    disc(342, 515, 5, DOG_DARK)

    # ------------------------------------------------------ snacks, left
    # Scattered cookies on the counter by the dog's paws.
    for (cx, cy) in ((500, 622), (545, 630)):
        disc(cx, cy, 20, COOKIE)
        disc(cx - 6, cy - 4, 4, CHIP)
        disc(cx + 7, cy + 3, 4, CHIP)
        disc(cx + 2, cy - 8, 4, CHIP)

    # Cookie jar (glass, cookies inside) between dog and raccoon.
    round_rect(585, 420, 110, 185, 22, JAR_GLASS)
    round_rect(585, 420, 110, 185, 22, (255, 255, 255))
    # redraw glass slightly inset so the white edge reads as rim
    round_rect(592, 427, 96, 171, 18, JAR_GLASS)
    disc(620, 555, 26, COOKIE)
    disc(655, 570, 24, COOKIE)
    disc(640, 520, 24, COOKIE)
    disc(615, 552, 5, CHIP)
    disc(658, 566, 5, CHIP)
    disc(640, 516, 5, CHIP)
    round_rect(578, 398, 124, 34, 14, JAR_LID)
    fill_rect(592, 440, 600, 590, (255, 255, 255))  # glass shine

    # ------------------------------------------------------- the raccoon
    # Striped tail curling up behind it.
    arc(905, 540, 92, math.pi * 1.15, math.pi * 1.95, 46, RAC)
    arc(905, 540, 92, math.pi * 1.3, math.pi * 1.5, 50, RAC_DARK)
    arc(905, 540, 92, math.pi * 1.7, math.pi * 1.9, 50, RAC_DARK)
    disc(838, 468, 24, RAC)

    # Body and cream belly.
    ellipse(775, 520, 82, 96, RAC)
    ellipse(775, 545, 52, 70, RAC_CREAM)
    # Little feet on the counter.
    ellipse(735, 600, 30, 16, RAC_DARK)
    ellipse(818, 600, 30, 16, RAC_DARK)

    # Ears.
    poly([(712, 330), (700, 268), (748, 300)], RAC_DARK)
    poly([(838, 330), (850, 268), (802, 300)], RAC_DARK)
    poly([(718, 318), (712, 282), (738, 302)], RAC_CREAM)
    poly([(832, 318), (838, 282), (812, 302)], RAC_CREAM)

    # Head.
    disc(775, 380, 82, RAC)
    # Black bandit mask.
    ellipse(775, 372, 80, 32, RAC_MASK)
    # Smug half-closed eyes: white with a sly sideways glance.
    ellipse(738, 372, 18, 13, (255, 255, 255))
    ellipse(812, 372, 18, 13, (255, 255, 255))
    disc(742, 374, 8, NOSE)
    disc(816, 374, 8, NOSE)
    arc(738, 356, 22, math.pi * 1.1, math.pi * 1.9, 6, RAC_DARK)
    arc(812, 356, 22, math.pi * 1.1, math.pi * 1.9, 6, RAC_DARK)
    # Stuffed cheeks, bulging with stolen snacks.
    disc(712, 448, 40, RAC_CREAM)
    disc(838, 448, 40, RAC_CREAM)
    outline_ellipse(712, 448, 40, 40, 5, RAC_DARK)
    outline_ellipse(838, 448, 40, 40, 5, RAC_DARK)
    disc(700, 430, 5, CHIP)  # cookie crumbs on the cheek
    disc(852, 436, 5, CHIP)
    # Little nose and smug smile.
    disc(775, 414, 12, NOSE)
    arc(775, 424, 22, 0.15, math.pi - 0.15, 7, OUTLINE)

    # Frosted donut clutched in both paws at its chest.
    disc(775, 540, 56, DOUGH)
    disc(775, 540, 46, FROST)
    disc(775, 540, 17, RAC)  # hole shows the raccoon behind it
    for (sx, sy, col) in ((748, 512, (255, 255, 255)), (800, 508, (60, 180, 120)),
                          (806, 556, (255, 214, 64)), (744, 556, (90, 140, 240)),
                          (775, 500, (255, 120, 120)), (790, 578, (255, 255, 255))):
        thick_line(sx - 6, sy, sx + 6, sy + 3, 6, col)
    # Paws gripping the donut.
    ellipse(724, 545, 20, 14, RAC_DARK)
    ellipse(826, 545, 20, 14, RAC_DARK)

    # ------------------------------------------------------ snacks, right
    # Open box of donuts at the far right of the counter.
    round_rect(920, 545, 104, 60, 10, BOX)
    disc(950, 578, 24, DOUGH)
    disc(950, 578, 19, FROST)
    disc(950, 578, 7, BOX)
    disc(992, 578, 24, DOUGH)
    disc(992, 578, 19, (242, 178, 90))
    disc(992, 578, 7, BOX)
    disc(946, 572, 3, (255, 255, 255))
    disc(996, 572, 3, (255, 255, 255))

    # A bone the dog has completely ignored, on the floor.
    thick_line(520, 950, 600, 950, 22, DOG_LIGHT)
    disc(520, 950, 20, DOG_LIGHT)
    disc(520, 930, 12, DOG_LIGHT)
    disc(520, 970, 12, DOG_LIGHT)
    disc(600, 950, 20, DOG_LIGHT)
    disc(600, 930, 12, DOG_LIGHT)
    disc(600, 970, 12, DOG_LIGHT)


# ---------------------------------------------------------------- png out
def chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def save_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n"
    data += chunk(b"IHDR", ihdr)
    data += chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    data += chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    return len(data)


def main():
    draw()
    out = "/output/entry.png"
    size = save_png(out)
    print("wrote %s (%d bytes)" % (out, size))


if __name__ == "__main__":
    main()
