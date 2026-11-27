#!/usr/bin/env python3
"""Draw the news-image-20261127 entry: one 1024x820 PNG summarising
27 November 2026 world news. Pillow only, no network, deterministic:
same input always produces the same bytes."""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 820

NAVY = (13, 27, 54)
NAVY_PANEL = (24, 45, 82)
NAVY_PANEL_EDGE = (58, 96, 148)
GOLD = (212, 175, 105)
GOLD_LIGHT = (232, 205, 150)
WHITE = (245, 245, 240)
MUTED = (178, 192, 210)
RED = (224, 84, 72)
TEAL = (72, 190, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that all fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        assert draw.textlength(line, font=fnt) <= max_w, (
            "line too wide: %r" % line
        )
    return lines


def draw_centered(draw, cx, y, lines, fnt, fill, leading):
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += leading
    return y


# --- icons, drawn with plain Pillow shapes (no external assets) ---

def icon_ship(d, cx, cy, s, color):
    # hull + mast + waves: Strait of Hormuz
    d.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 0.7, cy + s * 0.55),
               (cx - s * 0.7, cy + s * 0.55)], fill=color)
    d.rectangle([cx - 2, cy - s * 1.1, cx + 2, cy], fill=color)
    d.polygon([(cx + 2, cy - s * 1.1), (cx + s * 0.6, cy - s * 0.55),
               (cx + 2, cy - s * 0.55)], fill=color)
    for k, yy in enumerate((cy + s * 0.8, cy + s * 1.05)):
        d.arc([cx - s * 1.2, yy - 6, cx - s * 0.2, yy + 6], 0, 180, fill=color, width=3)
        d.arc([cx + s * 0.2, yy - 6, cx + s * 1.2, yy + 6], 0, 180, fill=color, width=3)


def icon_percent(d, cx, cy, s, color):
    # tariff tag: a "%" built from two dots and a slash
    d.ellipse([cx - s * 0.7, cy - s * 0.9, cx - s * 0.2, cy - s * 0.4], fill=color)
    d.ellipse([cx + s * 0.2, cy + s * 0.4, cx + s * 0.7, cy + s * 0.9], fill=color)
    d.line([cx + s * 0.7, cy - s * 0.9, cx - s * 0.7, cy + s * 0.9],
           fill=color, width=5)


def icon_chart(d, cx, cy, s, color):
    # falling bars: markets
    bars = [0.95, 0.7, 0.8, 0.45, 0.55, 0.25]
    bw = s * 2 / len(bars) * 0.62
    for i, h in enumerate(bars):
        x0 = cx - s + i * (s * 2 / len(bars)) + 2
        d.rectangle([x0, cy + s - h * s * 1.6, x0 + bw, cy + s], fill=color)
    d.line([cx - s, cy - s * 1.05, cx + s, cy + s * 0.5], fill=RED, width=4)


def icon_shield(d, cx, cy, s, color):
    # shield: rescue
    d.polygon([(cx - s, cy - s * 0.7), (cx + s, cy - s * 0.7),
               (cx + s, cy + s * 0.1), (cx, cy + s),
               (cx - s, cy + s * 0.1)], fill=color)
    d.line([cx - s * 0.45, cy, cx - s * 0.1, cy + s * 0.4,
            cx + s * 0.5, cy - s * 0.4], fill=NAVY_PANEL, width=4)


def icon_flame(d, cx, cy, s, color):
    # flame: Tai Po fire
    d.polygon([(cx, cy - s), (cx + s * 0.75, cy - s * 0.1),
               (cx + s * 0.55, cy + s * 0.6), (cx + s * 0.15, cy + s * 0.85),
               (cx - s * 0.15, cy + s * 0.85), (cx - s * 0.55, cy + s * 0.6),
               (cx - s * 0.75, cy - s * 0.1)], fill=color)
    d.ellipse([cx - s * 0.3, cy - s * 0.1, cx + s * 0.3, cy + s * 0.65],
              fill=GOLD_LIGHT)


def icon_planet(d, cx, cy, s, color):
    # ringed planet: Mercury probe
    d.ellipse([cx - s * 0.7, cy - s * 0.7, cx + s * 0.7, cy + s * 0.7],
              fill=color)
    d.ellipse([cx - s * 1.15, cy - s * 0.18, cx + s * 1.15, cy + s * 0.18],
              outline=GOLD_LIGHT, width=4)
    d.ellipse([cx - s * 0.25, cy - s * 0.35, cx + s * 0.1, cy],
              fill=NAVY_PANEL)


def icon_storm(d, cx, cy, s, color):
    # cloud + rain: Thanksgiving storm
    d.ellipse([cx - s, cy - s * 0.6, cx - s * 0.1, cy + s * 0.3], fill=color)
    d.ellipse([cx - s * 0.5, cy - s * 0.9, cx + s * 0.6, cy + s * 0.3], fill=color)
    d.ellipse([cx + s * 0.1, cy - s * 0.5, cx + s, cy + s * 0.3], fill=color)
    for dx in (-s * 0.6, 0, s * 0.6):
        d.line([cx + dx, cy + s * 0.55, cx + dx, cy + s * 1.0], fill=color, width=4)


ICONS = [icon_ship, icon_shield, icon_chart, icon_storm, icon_flame,
         icon_planet]
ICON_COLORS = [TEAL, GOLD, RED, TEAL, RED, GOLD]

PANELS = [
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


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # gold rule under the header area
    d.rectangle([0, 0, W, 6], fill=GOLD)

    # header
    title_f = font(BOLD, 34)
    sub_f = font(BOLD, 17)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 22), title, font=title_f, fill=GOLD_LIGHT)
    sub = "27 NOVEMBER 2026  —  FRIDAY"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 66), sub, font=sub_f, fill=MUTED)

    # 3x2 grid
    margin, gap = 26, 16
    grid_top, grid_bottom = 108, 706
    pw = (W - 2 * margin - 2 * gap) // 3
    ph = (grid_bottom - grid_top - gap) // 2
    assert pw > 0 and ph > 0

    kick_f = font(BOLD, 13)
    head_f = font(BOLD, 22)
    cap_f = font(REG, 15)

    for i, (kicker, headline, caption) in enumerate(PANELS):
        row, col = divmod(i, 3)
        x0 = margin + col * (pw + gap)
        y0 = grid_top + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rounded_rectangle([x0, y0, x1, y1], radius=12,
                            fill=NAVY_PANEL, outline=NAVY_PANEL_EDGE,
                            width=2)
        cx = (x0 + x1) / 2
        # icon
        ICONS[i](d, cx, y0 + 42, 20, ICON_COLORS[i])
        # kicker
        y = y0 + 82
        kw = d.textlength(kicker, font=kick_f)
        d.text((cx - kw / 2, y), kicker, font=kick_f, fill=GOLD)
        y += 24
        # headline, centred, at most 3 lines
        head_lines = wrap(d, headline, head_f, pw - 28)
        assert len(head_lines) <= 3, "headline too long: %r" % headline
        y = draw_centered(d, cx, y, head_lines, head_f, WHITE, 28)
        # caption, centred, at most 3 lines
        cap_lines = wrap(d, caption, cap_f, pw - 28)
        assert len(cap_lines) <= 3, "caption too long: %r" % caption
        y = draw_centered(d, cx, y + 8, cap_lines, cap_f, MUTED, 20)
        assert y <= y1 - 8, "panel %d text overflows" % i

    # footer: the six topics in one line
    foot_f = font(REG, 14)
    footer = ("Gulf  •  Ukraine  •  UK migration  •  Thanksgiving storm  •  "
              "Bangkok blast  •  SpaceX")
    fw = d.textlength(footer, font=foot_f)
    assert fw <= W - 2 * margin, "footer too wide"
    d.text(((W - fw) / 2, 736), footer, font=foot_f, fill=MUTED)
    d.text(((W - fw) / 2, 736), footer, font=foot_f, fill=MUTED)
    rule_f = font(BOLD, 12)
    credit = "SUMMARY OF 27 NOVEMBER 2026 WORLD NEWS"
    cw = d.textlength(credit, font=rule_f)
    d.text(((W - cw) / 2, 764), credit, font=rule_f, fill=GOLD)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote %s (%dx%d)" % (out, W, H))


if __name__ == "__main__":
    main()
