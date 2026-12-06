#!/usr/bin/env python3
"""Render the news-image-20261205 front page (Merisa, @aja-wei).

Build-time tool only: reads STORIES.json + scenes.py in this directory and
writes entry.png (1024x1024). The shipped entry program (main.py) is a
stdlib-only copier of the pre-rendered entry.png, so nothing renders at
grade time. Fonts are DejaVu / Noto Serif from the system (build machine
only). Written in-session by Merisa for this edition.

Layout (new for this edition): masthead + giant lead headline, red deck
line, navy number band, one-row region chips, teal UTC bar, three leads
with scenes, 10-card grid, ALSO list 14-36, DATE CHECK left / world map
right, HOW SURE legend, footer.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEJAVU = "/usr/share/fonts/truetype/dejavu"
NOTO = "/usr/share/fonts/truetype/noto"

W = H = 1024
PAPER = (250, 247, 238)
INK = (20, 24, 32)
CRIMSON = (163, 22, 33)
NAVY = (27, 58, 92)
TEAL = (14, 90, 90)
GREY = (96, 94, 88)
PANEL = (238, 232, 218)
WHITE = (255, 255, 255)
RULE = (190, 180, 160)
GOLD = (242, 194, 48)

TAG_COLORS = {
    "OFFICIAL": (46, 107, 52),
    "CONFIRMED": (27, 58, 92),
    "REPORTED": (138, 109, 0),
    "CLAIM": (163, 22, 33),
}


def font(fname, size):
    for base in (DEJAVU, NOTO):
        path = os.path.join(base, fname)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise FileNotFoundError(fname)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF_I = "NotoSerif-Italic.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(d, text, f, max_w):
    out = []
    for para in text.split("\n"):
        cur = ""
        for wd in para.split():
            trial = (cur + " " + wd).strip()
            if d.textlength(trial, font=f) <= max_w:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = wd
        if cur:
            out.append(cur)
    return out


def fit_lines(d, text, f, max_w, max_lines):
    lines = wrap(d, text, f, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while d.textlength(last + "...", font=f) > max_w and len(last) > 1:
            last = last[:-1]
        lines[-1] = last.rstrip() + "..."
    return lines


def one_line(d, text, f, max_w):
    if d.textlength(text, font=f) <= max_w:
        return text
    t = text
    while d.textlength(t + "...", font=f) > max_w and len(t) > 1:
        t = t[:-1]
    return t.rstrip() + "..."


def hexcol(s):
    return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))


def draw_tag(d, x, y, tag, size=8):
    f = font(SANS_B, size)
    tw = d.textlength(tag, font=f)
    pad = 4
    col = TAG_COLORS.get(tag, NAVY)
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 6], radius=2, fill=col)
    d.text((x + pad, y + 3), tag, font=f, fill=WHITE)
    return tw + pad * 2


def main():
    from scenes import draw_scene

    with open(os.path.join(HERE, "STORIES.json"), encoding="utf-8") as fh:
        S = json.load(fh)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX  # 976

    # 1. Masthead: name left, date + counts right, double rule below.
    d.text((MX, 12), S["masthead"], font=font(SERIF_B, 22), fill=INK)
    df = font(SERIF_B, 15)
    dtxt = S["date"]
    d.text((W - MX - d.textlength(dtxt, font=df), 16), dtxt, font=df, fill=CRIMSON)
    cf = font(SANS_B, 9)
    counts = S["counts_line"]
    d.text((W - MX - d.textlength(counts, font=cf), 34), counts, font=cf, fill=GREY)
    d.line([MX, 48, W - MX, 48], fill=INK, width=2)
    d.line([MX, 51, W - MX, 51], fill=INK, width=1)

    # 2. Giant lead headline (the Kyiv story), two lines.
    hf = font(SERIF_B, 38)
    hy = 58
    for ln in fit_lines(d, S["headline"], hf, CW, 2):
        d.text((MX, hy), ln, font=hf, fill=INK)
        hy += 42
    # 3. Red italic deck: the other two leads + execution.
    sf = font(SERIF_I, 14)
    deck = S["deck"]
    d.text(((W - d.textlength(deck, font=sf)) / 2, 142), deck, font=sf, fill=CRIMSON)
    d.line([MX, 164, W - MX, 164], fill=INK, width=1)

    # 4. Number band: navy, white numerals, gold labels.
    strip = S["number_strip"]
    d.rectangle([MX, 170, W - MX, 212], fill=NAVY)
    bw = CW / 6
    for i, item in enumerate(strip):
        x0 = MX + i * bw
        if i:
            d.line([x0, 176, x0, 206], fill=(70, 100, 140), width=1)
        nf = font(SERIF_B, 24)
        num = item["n"]
        d.text((x0 + (bw - d.textlength(num, font=nf)) / 2, 174), num,
               font=nf, fill=WHITE)
        lf = font(SANS, 7)
        lab = item["label"]
        d.text((x0 + (bw - d.textlength(lab, font=lf)) / 2, 200), lab,
               font=lf, fill=GOLD)

    # 5. Region chips, one row.
    rx, ry = MX, 220
    for r in S["regions"]:
        d.rectangle([rx, ry, rx + 11, ry + 11], fill=hexcol(r["color"]))
        rf = font(SANS_B, 9)
        label = "%s %d" % (r["name"], r["count"])
        d.text((rx + 15, ry), label, font=rf, fill=INK)
        rx += 15 + d.textlength(label, font=rf) + 13

    # 6. UTC timeline bar (teal).
    d.rectangle([MX, 236, W - MX, 260], fill=TEAL)
    tf = font(SANS_B, 10)
    d.text((MX + 8, 243), "THE DAY IN UTC", font=tf, fill=GOLD)
    parts = ["%s %s" % (e["t"], e["e"]) for e in S["utc_timeline"]]
    uf = font(SANS, 9)
    line = "  ·  ".join(parts)
    tx = MX + 8 + d.textlength("THE DAY IN UTC", font=tf) + 14
    while d.textlength(line, font=uf) > (W - MX - tx - 8) and uf.size > 7:
        uf = font(SANS, uf.size - 1)
    d.text((tx, 244), line, font=uf, fill=WHITE)

    # 7. Three leads: scene on top, crimson left accent, kicker/head/body/why.
    colw = 318
    for i, lead in enumerate(S["leads"]):
        x0 = MX + i * (colw + 11)
        draw_scene(d, lead["scene"], x0, 266, colw, 92)
        d.rectangle([x0, 266, x0 + colw, 358], outline=(180, 170, 145))
        d.rectangle([x0, 266, x0 + 3, 358], fill=CRIMSON)
        bf = font(SANS_B, 10)
        badge = lead["badge"]
        btw = d.textlength(badge, font=bf)
        d.rectangle([x0 + 7, 270, x0 + 7 + btw + 10, 286], fill=CRIMSON)
        d.text((x0 + 12, 272), badge, font=bf, fill=WHITE)
        d.ellipse([x0 + colw - 26, 270, x0 + colw - 4, 292], fill=INK)
        nf2 = font(SANS_B, 11)
        n = str(lead["n"])
        d.text((x0 + colw - 15 - d.textlength(n, font=nf2) / 2, 274), n,
               font=nf2, fill=WHITE)
        y = 364
        kf = font(SANS_B, 9)
        d.text((x0, y), lead["kicker"], font=kf, fill=CRIMSON)
        y += 14
        hf2 = font(SERIF_B, 17)
        for ln in fit_lines(d, lead["headline"], hf2, colw, 2):
            d.text((x0, y), ln, font=hf2, fill=INK)
            y += 20
        y += 2
        bf2 = font(SANS, 10)
        for ln in fit_lines(d, lead["body"], bf2, colw, 3):
            d.text((x0, y), ln, font=bf2, fill=INK)
            y += 12
        y += 2
        wf = font(SERIF_I, 10)
        for ln in fit_lines(d, lead["why"], wf, colw, 2):
            d.text((x0, y), ln, font=wf, fill=INK)
            y += 12
        y += 2
        srf = font(SANS, 8)
        d.text((x0, y), one_line(d, lead["source"], srf, colw - 78), font=srf,
               fill=GREY)
        draw_tag(d, x0 + colw - 76, y - 1, lead["tag"], size=8)
        d.line([x0, 510, x0 + colw, 510], fill=RULE, width=1)

    # 8. Grid stories 4-13: 5 columns x 2 rows.
    gw, gh = 188, 92
    gap = (CW - 5 * gw) / 4
    for idx, st in enumerate(S["grid"]):
        r, c = divmod(idx, 5)
        x0 = MX + c * (gw + gap)
        y0 = 516 + r * (gh + 8)
        draw_scene(d, st["scene"], x0, y0, gw, 28)
        d.rectangle([x0, y0, x0 + gw, y0 + 28], outline=(180, 170, 145))
        y = y0 + 31
        bf3 = font(SANS_B, 8)
        d.text((x0, y), one_line(d, st["badge"], bf3, gw), font=bf3, fill=CRIMSON)
        y += 10
        hf3 = font(SERIF_B, 11)
        hlines = fit_lines(d, st["headline"], hf3, gw, 2)
        for ln in hlines:
            d.text((x0, y), ln, font=hf3, fill=INK)
            y += 12
        bf4 = font(SANS, 8)
        max_body = 2 if len(hlines) == 1 else 1
        for ln in fit_lines(d, st["body"], bf4, gw, max_body):
            d.text((x0, y), ln, font=bf4, fill=INK)
            y += 10
        y = y0 + gh - 9
        srf2 = font(SANS, 7)
        d.text((x0, y), one_line(d, st["source"], srf2, gw - 52), font=srf2,
               fill=GREY)
        draw_tag(d, x0 + gw - 50, y - 1, st["tag"], size=7)

    # 9. ALSO header + numbered list 14-36 (3 columns).
    also = S["also"]
    d.text((MX, 714), "ALSO ON %s — %d MORE STORIES" % (S["day_short"], len(also)),
           font=font(SERIF_B, 13), fill=INK)
    d.line([MX, 732, W - MX, 732], fill=INK, width=1)
    colw2 = 318
    af = font(SANS, 9)
    for idx, st in enumerate(also):
        c, r = divmod(idx, 8)
        x0 = MX + c * (colw2 + 11)
        y0 = 736 + r * 11
        col = hexcol(next(x["color"] for x in S["regions"]
                          if x["name"] == st["region"]))
        ntxt = "%d." % st["n"]
        nf3 = font(SANS_B, 9)
        d.text((x0, y0), ntxt, font=nf3, fill=col)
        nx = x0 + d.textlength(ntxt, font=nf3) + 4
        tw = draw_tag(d, x0 + colw2 - 52, y0, st["tag"], size=7)
        txt_w = colw2 - (nx - x0) - tw - 8
        d.text((nx, y0), one_line(d, st["text"], af, txt_w), font=af, fill=INK)
    d.line([MX, 830, W - MX, 830], fill=INK, width=1)

    # 10. Bottom row: DATE CHECK (left) + world map (right).
    d.text((MX, 836), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=font(SANS_B, 11), fill=CRIMSON)
    d.text((512, 836), "WHERE IT HAPPENED  (9 = IN SPACE)",
           font=font(SERIF_B, 11), fill=INK)
    dx0, dy0, dw = MX, 854, 464
    d.rectangle([dx0, dy0, dx0 + dw, dy0 + 106], outline=CRIMSON, width=2)
    y = dy0 + 8
    dc_f = font(SANS, 8)
    for item in S["date_check"]:
        for ln in fit_lines(d, "· " + item, dc_f, dw - 16, 1):
            d.text((dx0 + 8, y), ln, font=dc_f, fill=INK)
            y += 11
        y += 2
    map_x, map_y, map_w, map_h = 512, 854, 488, 106
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=PANEL,
                outline=RULE)
    land = (205, 198, 178)
    continents = [
        [(10, 22), (32, 10), (60, 12), (72, 28), (60, 48), (36, 56), (16, 44)],
        [(80, 54), (98, 52), (106, 68), (94, 86), (82, 68)],
        [(230, 18), (254, 12), (270, 24), (258, 40), (234, 36)],
        [(230, 42), (264, 40), (278, 60), (264, 86), (240, 80), (228, 60)],
        [(278, 14), (332, 8), (382, 16), (402, 32), (374, 46), (332, 42),
         (294, 32)],
        [(394, 76), (422, 74), (432, 86), (406, 90), (392, 82)],
    ]
    for poly in continents:
        pts = [(map_x + 8 + px * (map_w - 16) / 440.0,
                map_y + 4 + py * (map_h - 8) / 100.0) for px, py in poly]
        d.polygon(pts, fill=land)
    pins = {
        1: (0.56, 0.18), 2: (0.30, 0.42), 3: (0.66, 0.48), 4: (0.89, 0.55),
        5: (0.75, 0.36), 6: (0.10, 0.32), 7: (0.53, 0.58), 8: (0.58, 0.50),
        9: (0.94, 0.10), 10: (0.63, 0.40), 11: (0.47, 0.16), 12: (0.20, 0.28),
        13: (0.72, 0.62),
    }
    pf = font(SANS_B, 8)
    for n, (fx, fy) in pins.items():
        cx, cy = map_x + fx * map_w, map_y + fy * map_h
        if n == 9:
            # Five-point star, drawn as a polygon (no font glyph needed).
            import math
            pts = []
            for k in range(10):
                ang = -math.pi / 2 + k * math.pi / 5
                r = 8 if k % 2 == 0 else 3.5
                pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
            d.polygon(pts, fill=CRIMSON)
            d.text((cx + 9, cy - 5), "9", font=pf, fill=CRIMSON)
            continue
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=CRIMSON,
                  outline=WHITE, width=1)
        t = str(n)
        d.text((cx - d.textlength(t, font=pf) / 2, cy - 5), t, font=pf,
               fill=WHITE)

    # 11. HOW SURE legend.
    leg = S["legend"]
    lx = MX
    ly = 972
    d.text((lx, ly), "HOW SURE:", font=font(SANS_B, 8), fill=INK)
    lx += d.textlength("HOW SURE: ", font=font(SANS_B, 8)) + 4
    lf2 = font(SANS, 8)
    for tag, meaning in leg.items():
        tw = draw_tag(d, lx, ly - 1, tag, size=7)
        lx += tw + 3
        txt = "= %s" % meaning
        d.text((lx, ly), txt, font=lf2, fill=INK)
        lx += d.textlength(txt, font=lf2) + 12

    # 12. Footer.
    ff = font(SERIF_I, 9)
    ftr = S["footer"]
    d.text(((W - d.textlength(ftr, font=ff)) / 2, 994), ftr, font=ff, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("WROTE %s %d bytes" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
