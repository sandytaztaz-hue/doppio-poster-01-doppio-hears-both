#!/usr/bin/env python3
"""Build the Doppio poster (1080x1350) for make.fun comp
u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

Fresh build from BRIEF.md only. Hero art was generated in this session with
the media image tool (painterly realism, no text baked in); all text is
composited here with PIL so it stays sharp and exact. The Doppio logo is drawn
from the exact SVG geometry in the comp rules (two circles + clipped peach
crescent + Outfit 700 wordmark, 2nd 'p' coral).
"""
import glob
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
CREAM = (0xF3, 0xEE, 0xE9)
PURPLE = (0x3B, 0x2C, 0x56)
CORAL = (0xF0, 0x66, 0x4A)
PEACH = (0xF4, 0xA4, 0x7E)
DARK = (0x2E, 0x22, 0x44)

FONT = "/home/hatch/workspace/makefun/doppio-poster-01/fonts/Outfit-700.ttf"
import os
_HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(_HERE, "fonts", "Outfit-700.ttf")):
    FONT = os.path.join(_HERE, "fonts", "Outfit-700.ttf")


def font(size):
    return ImageFont.truetype(FONT, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def draw_logo(draw, ox, oy, scale, dark_bg=False):
    """Draw the exact Doppio logo. SVG viewBox 330x100.
    circle1 (42,46) r26 purple; circle2 (62,58) r22 coral;
    circle2 again clipped by circle1, peach; 'Doppio' Outfit 700 size 50,
    x=100 baseline y=68, 2nd 'p' coral. On dark bg, purple -> cream."""
    c1 = CREAM if dark_bg else PURPLE
    s = scale

    def X(v):
        return ox + v * s

    def Y(v):
        return oy + v * s

    # Layer for the mark so the peach crescent can be clipped by circle 1.
    mark = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mark)
    md.ellipse([X(42) - 26 * s, Y(46) - 26 * s, X(42) + 26 * s, Y(46) + 26 * s],
               fill=c1 + (255,))
    md.ellipse([X(62) - 22 * s, Y(58) - 22 * s, X(62) + 22 * s, Y(58) + 22 * s],
               fill=CORAL + (255,))
    # Peach circle clipped by circle 1. Paste with a mask that is the
    # intersection of the clip and the peach circle's own alpha, so the
    # transparent pixels of the peach layer do not erase circle 1.
    peach = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(peach)
    pd.ellipse([X(62) - 22 * s, Y(58) - 22 * s, X(62) + 22 * s, Y(58) + 22 * s],
               fill=PEACH + (255,))
    clip = Image.new("L", (W, H), 0)
    cd = ImageDraw.Draw(clip)
    cd.ellipse([X(42) - 26 * s, Y(46) - 26 * s, X(42) + 26 * s, Y(46) + 26 * s], fill=255)
    from PIL import ImageChops
    mask = ImageChops.multiply(clip, peach.split()[3])
    mark.paste(peach, (0, 0), mask)
    return mark, ox, oy, s


def main():
    hero_candidates = [os.path.join(_HERE, "hero-art.webp")] + glob.glob(
        "/home/hatch/workspace/makefun/doppio-poster-01/*.webp")
    hero_path = next(p for p in hero_candidates if os.path.exists(p))
    hero = Image.open(hero_path).convert("RGB")

    poster = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(poster)

    # ---- Hero panel: top, full-bleed-ish with cream margin ----
    HX0, HY0, HX1 = 48, 44, 1032
    hero_h = 668
    # centre-crop hero to the panel aspect (984 x 668)
    target_ratio = (HX1 - HX0) / hero_h
    hw, hh = hero.size
    if hw / hh > target_ratio:  # too wide: crop sides
        nw = int(hh * target_ratio)
        x0 = (hw - nw) // 2
        hero = hero.crop((x0, 0, x0 + nw, hh))
    else:  # too tall: crop top/bottom (keep the woman + notebook: bias down)
        nh = int(hw / target_ratio)
        y0 = max(0, (hh - nh) // 2 - 40)
        hero = hero.crop((0, y0, hw, y0 + nh))
    hero = hero.resize((HX1 - HX0, hero_h), Image.LANCZOS)
    poster.paste(hero, (HX0, HY0))
    # thin purple frame around the hero
    draw.rectangle([HX0 - 3, HY0 - 3, HX1 + 3, HY0 + hero_h + 3],
                   outline=PURPLE, width=3)

    # ---- Headline ----
    hl = font(63)
    lines = [
        ("She switched to Bangla", PURPLE),
        ("mid-sentence. Doppio", PURPLE),
        ("didn't miss a word.", CORAL),
    ]
    y = HY0 + hero_h + 28
    for text, color in lines:
        w = draw.textlength(text, font=hl)
        assert w <= W - 96, f"headline too wide: {text} {w}"
        draw.text(((W - w) / 2, y), text, font=hl, fill=color)
        y += 70
    # y now ~ 44+668+34+3*76 = 974

    # ---- Feature chips: one row, three pills ----
    chip_f = font(29)
    chips = ["60+ languages", "No bot joins", "Audio never stored"]
    pad_x, pad_y, gap = 26, 13, 18
    widths = [draw.textlength(c, font=chip_f) + 2 * pad_x for c in chips]
    total = sum(widths) + gap * (len(chips) - 1)
    assert total <= W - 96, f"chips too wide: {total}"
    chip_h = 52
    cy = y + 10
    x = (W - total) / 2
    for c, w in zip(chips, widths):
        draw.rounded_rectangle([x, cy, x + w, cy + chip_h], radius=chip_h // 2,
                               outline=PURPLE, width=2, fill=(255, 255, 255))
        draw.text((x + pad_x, cy + 11), c, font=chip_f, fill=PURPLE)
        x += w + gap
    # chips bottom = cy + 52

    # ---- Sub-line (two short centred lines) ----
    sub_f = font(30)
    sub_lines = [
        "Summary + action items the second the meeting ends.",
        "Free 2 hours a month, no card.",
    ]
    sy = cy + chip_h + 20
    for line in sub_lines:
        w = draw.textlength(line, font=sub_f)
        assert w <= W - 96, f"sub-line too wide: {line} {w}"
        draw.text(((W - w) / 2, sy), line, font=sub_f, fill=(0x5A, 0x4E, 0x6B))
        sy += 38

    # ---- Footer band (deep purple) with exact logo + Try free ----
    band_y = 1180
    draw.rectangle([0, band_y, W, H], fill=PURPLE)
    # logo at scale 0.92 -> 304 x 92, centred in the 170px band
    scale = 0.92
    logo_layer, _, _, _ = draw_logo(draw, 56, band_y + 38, scale, dark_bg=True)
    poster.paste(logo_layer, (0, 0), logo_layer)
    draw = ImageDraw.Draw(poster)
    # wordmark: 'Dop' cream + 'p' coral + 'io' cream, Outfit 700, size 50*scale
    wf = font(int(50 * scale))
    # baseline y = band_y + 38 + 68*scale ; draw.text uses top, so use anchor='ls'
    base_y = band_y + 38 + 68 * scale
    tx = 56 + 100 * scale
    for part, color in [("Dop", CREAM), ("p", CORAL), ("io", CREAM)]:
        draw.text((tx, base_y), part, font=wf, fill=color, anchor="ls")
        tx += draw.textlength(part, font=wf)
    # footer right: Try free
    ff = font(33)
    ft = "Try free: heydoppio.com"
    fw = draw.textlength(ft, font=ff)
    draw.text((W - 56 - fw, base_y), ft, font=ff, fill=CREAM, anchor="ls")

    out = os.path.join(_HERE, "poster.png")
    poster.save(out, "PNG")
    print(f"saved {out} {poster.size}")
    # sanity: no text region overlaps the footer band
    assert sy + 42 < band_y, "sub-line collides with footer band"


if __name__ == "__main__":
    main()
