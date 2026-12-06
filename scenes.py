#!/usr/bin/env python3
"""Drawn scenes for news-image-20261205 (Merisa, @aja-wei).

Build-time helper only: each function draws one small vector-style
illustration inside a box (x, y, w, h) on a Pillow ImageDraw. All art is
code-drawn geometry -- no photos, no external files. Written in-session
for this edition; every scene matches one of the 13 pictured stories.
"""

SKY = (38, 64, 96)
NIGHT = (18, 28, 48)
SEA = (36, 94, 122)
SAND = (214, 196, 150)
GREY = (120, 118, 112)
DARK = (30, 30, 30)
FIRE = (224, 90, 26)
GOLD = (242, 194, 48)
CRIMSON = (163, 22, 33)
WHITE = (255, 255, 255)
GREEN = (46, 107, 52)


def _sky(d, x, y, w, h, top, bot):
    for i in range(h):
        r = top[0] + (bot[0] - top[0]) * i // h
        g = top[1] + (bot[1] - top[1]) * i // h
        b = top[2] + (bot[2] - top[2]) * i // h
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))


def draw_scene(d, name, x, y, w, h):
    fn = SCENES.get(name)
    if fn is None:
        d.rectangle([x, y, x + w, y + h], fill=SAND)
        return
    fn(d, x, y, w, h)


def _kyiv(d, x, y, w, h):
    _sky(d, x, y, w, h, NIGHT, (70, 90, 130))
    d.polygon([(x + w * 0.68, y + h), (x + w * 0.68, y + h * 0.45),
               (x + w * 0.86, y + h * 0.45), (x + w * 0.86, y + h)], fill=(52, 58, 72))
    d.polygon([(x + w * 0.86, y + h * 0.45), (x + w * 0.92, y + h * 0.30),
               (x + w * 0.98, y + h * 0.45)], fill=(52, 58, 72))
    for bx in (0.02, 0.16, 0.30, 0.44):
        d.rectangle([x + w * bx, y + h * 0.62, x + w * (bx + 0.11), y + h], fill=(40, 44, 58))
    for wx in (0.05, 0.19, 0.33, 0.47, 0.71):
        d.rectangle([x + w * wx, y + h * 0.70, x + w * (wx + 0.03), y + h * 0.78],
                    fill=GOLD)
    d.line([(x + w * 0.10, y + h * 0.12), (x + w * 0.55, y + h * 0.55)],
           fill=FIRE, width=3)
    d.line([(x + w * 0.30, y + h * 0.05), (x + w * 0.62, y + h * 0.42)],
           fill=FIRE, width=2)
    d.ellipse([x + w * 0.53, y + h * 0.52, x + w * 0.60, y + h * 0.60],
              fill=FIRE)
    d.ellipse([x + w * 0.60, y + h * 0.39, x + w * 0.65, y + h * 0.45],
              fill=GOLD)


def _bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    pts = [(0.04, 0.30), (0.20, 0.26), (0.34, 0.44), (0.50, 0.40),
           (0.64, 0.62), (0.80, 0.58), (0.96, 0.82)]
    for i in range(len(pts) - 1):
        d.line([(x + w * pts[i][0], y + h * pts[i][1]),
                (x + w * pts[i + 1][0], y + h * pts[i + 1][1])],
               fill=CRIMSON, width=3)
    cx, cy, r = x + w * 0.72, y + h * 0.30, h * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(180, 130, 20))
    d.text((cx - 4, cy - 8), "B", fill=(120, 80, 0))


def _hormuz(d, x, y, w, h):
    _sky(d, x, y, w, h, (90, 130, 160), (200, 215, 225))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=SEA)
    for sx, sy in ((0.12, 0.66), (0.44, 0.70), (0.72, 0.64)):
        d.rectangle([x + w * sx, y + h * sy, x + w * (sx + 0.20), y + h * (sy + 0.10)],
                    fill=(60, 60, 66))
        d.rectangle([x + w * (sx + 0.07), y + h * (sy - 0.07),
                     x + w * (sx + 0.13), y + h * sy], fill=(60, 60, 66))
        d.ellipse([x + w * (sx + 0.16), y + h * (sy - 0.16),
                   x + w * (sx + 0.24), y + h * (sy - 0.06)], fill=FIRE)
    for mx, my in ((0.30, 0.80), (0.60, 0.86), (0.86, 0.80)):
        cx, cy = x + w * mx, y + h * my
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=DARK)
        for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7), (-5, -5), (5, 5)):
            d.line([(cx, cy), (cx + dx, cy + dy)], fill=DARK, width=1)


def _tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 54, 48))
    d.pieslice([x + w * 0.10, y + h * 0.05, x + w * 0.90, y + h * 1.15],
               180, 360, fill=(30, 28, 26))
    d.rectangle([x + w * 0.30, y + h * 0.62, x + w * 0.70, y + h * 0.82],
                fill=(150, 40, 30))
    d.rectangle([x + w * 0.33, y + h * 0.66, x + w * 0.42, y + h * 0.72],
                fill=(200, 220, 235))
    for fx, fh in ((0.36, 0.30), (0.46, 0.42), (0.56, 0.30), (0.62, 0.22)):
        d.polygon([(x + w * fx, y + h * 0.62),
                   (x + w * (fx + 0.05), y + h * (0.62 - fh)),
                   (x + w * (fx + 0.10), y + h * 0.62)], fill=FIRE)
    d.ellipse([x + w * 0.40, y + h * 0.10, x + w * 0.60, y + h * 0.30],
              fill=(120, 118, 112))


def _minecamp(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 180, 205), (225, 215, 190))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(196, 164, 110))
    d.polygon([(x + w * 0.42, y + h * 0.68), (x + w * 0.50, y + h * 0.18),
               (x + w * 0.58, y + h * 0.68)], fill=(90, 80, 66))
    d.rectangle([x + w * 0.47, y + h * 0.30, x + w * 0.53, y + h * 0.42],
                fill=(60, 54, 46))
    d.rectangle([x + w * 0.08, y + h * 0.55, x + w * 0.30, y + h * 0.68],
                fill=(120, 110, 96))
    d.rectangle([x + w * 0.70, y + h * 0.55, x + w * 0.92, y + h * 0.68],
                fill=(120, 110, 96))
    d.line([(x, y + h * 0.50), (x + w, y + h * 0.50)], fill=DARK, width=1)
    for fx in (0.10, 0.30, 0.50, 0.70, 0.90):
        d.line([(x + w * fx, y + h * 0.42), (x + w * fx, y + h * 0.58)],
               fill=DARK, width=2)


def _flag(d, x, y, w, h):
    _sky(d, x, y, w, h, (140, 175, 210), (220, 228, 235))
    d.rectangle([x + w * 0.10, y + h * 0.08, x + w * 0.12, y + h], fill=(70, 66, 60))
    fx0, fy0 = x + w * 0.12, y + h * 0.12
    fw, fh = w * 0.62, h * 0.34
    for i in range(7):
        col = CRIMSON if i % 2 == 0 else WHITE
        d.rectangle([fx0, fy0 + i * fh / 7, fx0 + fw, fy0 + (i + 1) * fh / 7],
                    fill=col)
    d.rectangle([fx0, fy0, fx0 + fw * 0.42, fy0 + fh * 0.55], fill=(24, 48, 96))
    d.polygon([(x + w * 0.78, y + h * 0.55), (x + w * 0.86, y + h * 0.55),
               (x + w * 0.86, y + h * 0.78), (x + w * 0.78, y + h * 0.78)],
              fill=(120, 118, 112))
    d.polygon([(x + w * 0.74, y + h * 0.78), (x + w * 0.90, y + h * 0.78),
               (x + w * 0.82, y + h * 0.92)], fill=(90, 88, 84))


def _marble(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 180, 205), (232, 226, 210))
    d.ellipse([x + w * 0.30, y + h * 0.30, x + w * 0.70, y + h * 0.42],
              fill=(120, 120, 126))
    d.rectangle([x + w * 0.30, y + h * 0.36, x + w * 0.70, y + h * 0.92],
                fill=(90, 110, 140))
    d.rectangle([x + w * 0.30, y + h * 0.36, x + w * 0.70, y + h * 0.46],
                fill=(70, 88, 116))
    d.ellipse([x + w * 0.46, y + h * 0.06, x + w * 0.54, y + h * 0.16],
              fill=GOLD, outline=(180, 130, 20))
    d.line([(x + w * 0.50, y + h * 0.16), (x + w * 0.50, y + h * 0.30)],
           fill=GOLD, width=2)
    d.ellipse([x + w * 0.16, y + h * 0.78, x + w * 0.26, y + h * 0.90],
              fill=(200, 60, 60))
    d.ellipse([x + w * 0.76, y + h * 0.82, x + w * 0.84, y + h * 0.92],
              fill=(40, 90, 160))


def _jets(d, x, y, w, h):
    _sky(d, x, y, w, h, (110, 150, 190), (215, 225, 235))
    for cx, cy, r in ((0.20, 0.75, 0.12), (0.55, 0.85, 0.14), (0.85, 0.70, 0.10)):
        d.ellipse([x + w * (cx - r), y + h * (cy - r * 0.5),
                   x + w * (cx + r), y + h * (cy + r * 0.5)], fill=WHITE)
    for jx, jy in ((0.25, 0.28), (0.55, 0.18)):
        d.polygon([(x + w * jx, y + h * jy),
                   (x + w * (jx + 0.16), y + h * (jy + 0.05)),
                   (x + w * (jx + 0.02), y + h * (jy + 0.08))], fill=(70, 76, 84))
        d.line([(x + w * jx, y + h * (jy + 0.05)),
                (x + w * (jx - 0.10), y + h * (jy + 0.05))], fill=(180, 180, 180), width=2)
    d.ellipse([x + w * 0.78, y + h * 0.30, x + w * 0.94, y + h * 0.52],
              fill=FIRE)
    d.ellipse([x + w * 0.82, y + h * 0.36, x + w * 0.90, y + h * 0.46],
              fill=GOLD)


def _asteroid(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 12, 24))
    for sx, sy in ((0.08, 0.15), (0.22, 0.08), (0.40, 0.20), (0.62, 0.10),
                   (0.80, 0.22), (0.92, 0.08), (0.15, 0.35), (0.88, 0.40)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=WHITE)
    cx, cy, r = x + w * 0.58, y + h * 0.58, h * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 145, 135))
    d.ellipse([cx - r * 0.5, cy - r * 0.4, cx - r * 0.1, cy - r * 0.05],
              fill=(120, 115, 108))
    d.ellipse([cx + r * 0.2, cy + r * 0.2, cx + r * 0.55, cy + r * 0.5],
              fill=(120, 115, 108))
    d.rectangle([x + w * 0.10, y + h * 0.22, x + w * 0.22, y + h * 0.34],
                fill=(190, 195, 205))
    d.line([(x + w * 0.22, y + h * 0.28), (x + w * 0.36, y + h * 0.44)],
           fill=(190, 195, 205), width=3)
    d.line([(x + w * 0.36, y + h * 0.44), (cx - r * 0.6, cy - r * 0.3)],
           fill=GOLD, width=2)


def _forum(d, x, y, w, h):
    _sky(d, x, y, w, h, (120, 150, 185), (220, 222, 225))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(140, 130, 115))
    d.rectangle([x + w * 0.38, y + h * 0.45, x + w * 0.62, y + h * 0.72],
                fill=(90, 60, 50))
    d.rectangle([x + w * 0.36, y + h * 0.42, x + w * 0.64, y + h * 0.48],
                fill=(70, 46, 38))
    for mx in (0.44, 0.50, 0.56):
        d.line([(x + w * mx, y + h * 0.42), (x + w * mx, y + h * 0.30)],
               fill=DARK, width=2)
        d.ellipse([x + w * mx - 3, y + h * 0.28, x + w * mx + 3, y + h * 0.34],
                  fill=DARK)
    for fx, col in ((0.10, CRIMSON), (0.22, GREEN), (0.78, (31, 78, 121)),
                    (0.88, GOLD)):
        d.rectangle([x + w * fx, y + h * 0.08, x + w * (fx + 0.01), y + h * 0.72],
                    fill=(70, 66, 60))
        d.rectangle([x + w * fx, y + h * 0.08, x + w * (fx + 0.07), y + h * 0.20],
                    fill=col)


def _aiwarn(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    ex, ey = x + w * 0.50, y + h * 0.45
    d.ellipse([ex - w * 0.30, ey - h * 0.22, ex + w * 0.30, ey + h * 0.22],
              outline=WHITE, width=2)
    d.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=GOLD)
    d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=DARK)
    for lx, ly in ((0.08, 0.15), (0.85, 0.12), (0.10, 0.80), (0.88, 0.82)):
        d.line([(x + w * lx, y + h * ly), (ex, ey)], fill=(90, 140, 180), width=1)
        d.ellipse([x + w * lx - 3, y + h * ly - 3, x + w * lx + 3, y + h * ly + 3],
                  fill=(90, 140, 180))
    d.polygon([(x + w * 0.78, y + h * 0.62), (x + w * 0.88, y + h * 0.62),
               (x + w * 0.83, y + h * 0.48)], outline=GOLD, width=2)
    d.text((x + w * 0.815, y + h * 0.53), "!", fill=GOLD)


def _statement(d, x, y, w, h):
    _sky(d, x, y, w, h, (60, 90, 130), (180, 200, 220))
    for sx, col in ((0.18, (31, 78, 121)), (0.58, (46, 107, 52))):
        px0, py0 = x + w * sx, y + h * 0.22
        pw, ph = w * 0.24, h * 0.55
        d.polygon([(px0, py0), (px0 + pw, py0), (px0 + pw, py0 + ph * 0.6),
                   (px0 + pw / 2, py0 + ph), (px0, py0 + ph * 0.6)], fill=col)
        cx, cy = px0 + pw / 2, py0 + ph * 0.32
        d.line([(cx - 5, cy), (cx - 1, cy + 5), (cx + 6, cy - 5)],
               fill=WHITE, width=2)
    d.ellipse([x + w * 0.42, y + h * 0.55, x + w * 0.58, y + h * 0.75],
              fill=GOLD, outline=(150, 110, 10))
    d.rectangle([x + w * 0.46, y + h * 0.48, x + w * 0.54, y + h * 0.58],
                outline=GOLD, width=2)


def _racecar(d, x, y, w, h):
    _sky(d, x, y, w, h, (150, 180, 210), (225, 225, 228))
    d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(90, 90, 92))
    for i in range(8):
        col = DARK if i % 2 == 0 else WHITE
        d.rectangle([x + i * w / 8, y + h * 0.70, x + (i + 1) * w / 8,
                     y + h * 0.78], fill=col)
    d.polygon([(x + w * 0.10, y + h * 0.55), (x + w * 0.55, y + h * 0.50),
               (x + w * 0.75, y + h * 0.55), (x + w * 0.90, y + h * 0.62),
               (x + w * 0.88, y + h * 0.68), (x + w * 0.10, y + h * 0.68)],
              fill=CRIMSON)
    d.polygon([(x + w * 0.42, y + h * 0.50), (x + w * 0.52, y + h * 0.38),
               (x + w * 0.62, y + h * 0.50)], fill=(30, 30, 34))
    d.rectangle([x + w * 0.86, y + h * 0.42, x + w * 0.90, y + h * 0.60],
                fill=DARK)
    for wx in (0.28, 0.68):
        d.ellipse([x + w * wx - 7, y + h * 0.62, x + w * wx + 7, y + h * 0.76],
                  fill=DARK)
        d.ellipse([x + w * wx - 3, y + h * 0.66, x + w * wx + 3, y + h * 0.72],
                  fill=(160, 160, 165))


SCENES = {
    "kyiv": _kyiv,
    "bitcoin": _bitcoin,
    "hormuz": _hormuz,
    "tunnel": _tunnel,
    "minecamp": _minecamp,
    "flag": _flag,
    "marble": _marble,
    "jets": _jets,
    "asteroid": _asteroid,
    "forum": _forum,
    "aiwarn": _aiwarn,
    "statement": _statement,
    "racecar": _racecar,
}
