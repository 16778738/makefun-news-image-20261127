#!/usr/bin/env python3
"""Render entry.png: a one-image summary of 27 November 2026 world news.

Pillow only, no network. Deterministic: the same code always produces
the same PNG bytes (fixed canvas, fixed fonts, no timestamps).
Canvas: 1024x820 RGB on a dark-navy background, gold header, a 3x2 grid
of six story panels, and a footer with the six topics plus a credit.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 820

NAVY = (13, 27, 54)
PANEL_BG = (25, 46, 84)
PANEL_LINE = (59, 97, 149)
GOLD = (212, 175, 105)
GOLD_PALE = (233, 206, 151)
WHITE = (246, 246, 241)
MUTED = (176, 190, 209)
RED = (226, 86, 74)
TEAL = (74, 192, 180)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD_PATH = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG_PATH = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Split text into lines that each fit max_w pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centered_block(draw, cx, y, lines, fnt, fill, leading):
    """Draw lines centred on cx, starting at y; return the next y."""
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += leading
    return y


# --- icons: plain Pillow shapes, one per story -----------------------

def icon_ship(d, cx, cy, s, color):
    # Tanker hull, mast and sail, with two wave arcs below.
    d.polygon([(cx - s, cy), (cx + s, cy),
               (cx + s * 0.68, cy + s * 0.55),
               (cx - s * 0.68, cy + s * 0.55)], fill=color)
    d.rectangle([cx - 2, cy - s * 1.1, cx + 2, cy], fill=color)
    d.polygon([(cx + 3, cy - s * 1.1), (cx + s * 0.62, cy - s * 0.5),
               (cx + 3, cy - s * 0.5)], fill=color)
    for yy in (cy + s * 0.85, cy + s * 1.1):
        d.arc([cx - s * 1.15, yy - 6, cx - s * 0.15, yy + 6],
              0, 180, fill=color, width=3)
        d.arc([cx + s * 0.15, yy - 6, cx + s * 1.15, yy + 6],
              0, 180, fill=color, width=3)


def icon_shield(d, cx, cy, s, color):
    # Shield outline with a check mark: warning / defence.
    d.polygon([(cx - s, cy - s * 0.7), (cx + s, cy - s * 0.7),
               (cx + s, cy + s * 0.1), (cx, cy + s),
               (cx - s, cy + s * 0.1)], fill=color)
    d.line([cx - s * 0.45, cy, cx - s * 0.08, cy + s * 0.38,
            cx + s * 0.5, cy - s * 0.42], fill=PANEL_BG, width=4)


def icon_chart(d, cx, cy, s, color):
    # Falling bars with a red trend line: numbers going down.
    heights = [0.95, 0.72, 0.8, 0.46, 0.56, 0.26]
    step = s * 2 / len(heights)
    bar_w = step * 0.6
    for i, h in enumerate(heights):
        x0 = cx - s + i * step + 2
        d.rectangle([x0, cy + s - h * s * 1.6, x0 + bar_w, cy + s],
                    fill=color)
    d.line([cx - s, cy - s * 1.05, cx + s, cy + s * 0.5],
           fill=RED, width=4)


def icon_storm(d, cx, cy, s, color):
    # Cloud made of three ellipses, rain lines underneath.
    d.ellipse([cx - s, cy - s * 0.55, cx - s * 0.08, cy + s * 0.3],
              fill=color)
    d.ellipse([cx - s * 0.52, cy - s * 0.9, cx + s * 0.58, cy + s * 0.3],
              fill=color)
    d.ellipse([cx + s * 0.08, cy - s * 0.5, cx + s, cy + s * 0.3],
              fill=color)
    for dx in (-s * 0.6, 0.0, s * 0.6):
        d.line([cx + dx, cy + s * 0.55, cx + dx, cy + s * 1.0],
               fill=color, width=4)


def icon_flame(d, cx, cy, s, color):
    # Flame silhouette with a pale inner core.
    d.polygon([(cx, cy - s), (cx + s * 0.74, cy - s * 0.08),
               (cx + s * 0.54, cy + s * 0.6), (cx + s * 0.14, cy + s * 0.85),
               (cx - s * 0.14, cy + s * 0.85), (cx - s * 0.54, cy + s * 0.6),
               (cx - s * 0.74, cy - s * 0.08)], fill=color)
    d.ellipse([cx - s * 0.3, cy - s * 0.08, cx + s * 0.3, cy + s * 0.66],
              fill=GOLD_PALE)


def icon_planet(d, cx, cy, s, color):
    # Ringed planet with a small crater.
    d.ellipse([cx - s * 0.7, cy - s * 0.7, cx + s * 0.7, cy + s * 0.7],
              fill=color)
    d.ellipse([cx - s * 1.15, cy - s * 0.18, cx + s * 1.15, cy + s * 0.18],
              outline=GOLD_PALE, width=4)
    d.ellipse([cx - s * 0.26, cy - s * 0.36, cx + s * 0.1, cy],
              fill=PANEL_BG)


ICONS = [icon_ship, icon_shield, icon_chart, icon_storm, icon_flame,
         icon_planet]
ICON_COLORS = [TEAL, GOLD, RED, TEAL, RED, GOLD]

STORIES = [
    ("GULF",
     "Saudis Down Missiles Aimed at Riyadh",
     "Iran strikes three tankers as Gulf attacks spread."),
    ("UKRAINE",
     "Zelenskyy Warns of Major Attack on Power Grid",
     "Kyiv braces as Russia is said to target energy."),
    ("UNITED KINGDOM",
     "Net Migration Falls to 77,000",
     "Lowest since 1997 as tougher rules bite."),
    ("UNITED STATES",
     "Thanksgiving Parade Postponed by Storm",
     "First delay in 100 years as floods hit the coast."),
    ("THAILAND",
     "Blast Rocks Bangkok Oil Depot",
     "Thick smoke rises as residents are told to leave."),
    ("SPACE",
     "SpaceX Cleared for 1 Million Satellites",
     "U.S. approves an orbital data-centre constellation."),
]


def render():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # thin gold rule across the very top
    d.rectangle([0, 0, W, 6], fill=GOLD)

    # header
    title_f = load_font(BOLD_PATH, 34)
    sub_f = load_font(BOLD_PATH, 17)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 22), title, font=title_f, fill=GOLD_PALE)
    sub = "27 NOVEMBER 2026 \u2014 FRIDAY"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 66), sub, font=sub_f, fill=MUTED)

    # 3x2 panel grid
    margin, gap = 26, 16
    grid_top, grid_bottom = 108, 706
    pw = (W - 2 * margin - 2 * gap) // 3
    ph = (grid_bottom - grid_top - gap) // 2

    kick_f = load_font(BOLD_PATH, 13)
    head_f = load_font(BOLD_PATH, 22)
    cap_f = load_font(REG_PATH, 15)

    for i, (kicker, headline, caption) in enumerate(STORIES):
        row, col = divmod(i, 3)
        x0 = margin + col * (pw + gap)
        y0 = grid_top + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rounded_rectangle([x0, y0, x1, y1], radius=12,
                            fill=PANEL_BG, outline=PANEL_LINE, width=2)
        cx = (x0 + x1) / 2

        ICONS[i](d, cx, y0 + 42, 20, ICON_COLORS[i])

        y = y0 + 82
        kw = d.textlength(kicker, font=kick_f)
        d.text((cx - kw / 2, y), kicker, font=kick_f, fill=GOLD)
        y += 24

        head_lines = wrap_text(d, headline, head_f, pw - 28)
        assert len(head_lines) <= 3, "headline too long: %r" % headline
        y = centered_block(d, cx, y, head_lines, head_f, WHITE, 28)

        cap_lines = wrap_text(d, caption, cap_f, pw - 28)
        assert len(cap_lines) <= 3, "caption too long: %r" % caption
        y = centered_block(d, cx, y + 8, cap_lines, cap_f, MUTED, 20)
        assert y <= y1 - 8, "panel %d text overflows" % i

    # a thin divider separates the panels from the footer
    d.line([margin, 722, W - margin, 722], fill=PANEL_LINE, width=1)

    # footer: topics line, then the gold credit line
    foot_f = load_font(REG_PATH, 14)
    footer = ("Gulf  \u2022  Ukraine  \u2022  UK migration  \u2022  "
              "Thanksgiving storm  \u2022  Bangkok blast  \u2022  SpaceX")
    fw = d.textlength(footer, font=foot_f)
    assert fw <= W - 2 * margin, "footer too wide"
    d.text(((W - fw) / 2, 736), footer, font=foot_f, fill=MUTED)

    credit_f = load_font(BOLD_PATH, 12)
    credit = "SUMMARY OF 27 NOVEMBER 2026 WORLD NEWS"
    cw = d.textlength(credit, font=credit_f)
    d.text(((W - cw) / 2, 764), credit, font=credit_f, fill=GOLD)

    return img


def main():
    img = render()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote %s (%dx%d)" % (out, W, H))


if __name__ == "__main__":
    main()
