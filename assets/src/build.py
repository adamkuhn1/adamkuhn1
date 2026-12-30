"""Build the profile README's SVG assets, in a light and a dark variant each.

GitHub serves README images through its image proxy as <img>, so an SVG can't
load web fonts. The one piece of display type (the name) is set in Schibsted
Grotesk (SIL OFL 1.1) and converted to outlines here. Everything else is drawn
geometry. The README picks the variant with <picture> and prefers-color-scheme,
which follows the viewer's GitHub theme.

    python3 -m venv .venv && .venv/bin/pip install fonttools
    .venv/bin/python assets/src/build.py

The font is downloaded into assets/src/.cache on first run (not committed).
"""

from __future__ import annotations

import math
import urllib.request
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
CACHE = HERE / ".cache"
FONT_URL = (
    "https://github.com/google/fonts/raw/main/ofl/schibstedgrotesk/"
    "SchibstedGrotesk%5Bwght%5D.ttf"
)

# GitHub's own text colours, plus one accent: the green of a pool table's
# cloth, which also sits comfortably above the contribution graph.
THEMES = {
    "light": {"ink": "#1F2328", "muted": "#59636E", "faint": "#C8D1DA", "accent": "#1A7F5A"},
    "dark": {"ink": "#E6EDF3", "muted": "#9198A1", "faint": "#3D444D", "accent": "#3FB68B"},
}


# ---------------------------------------------------------------------------
# Type
# ---------------------------------------------------------------------------

def load_font(weight: int) -> TTFont:
    CACHE.mkdir(exist_ok=True)
    path = CACHE / "SchibstedGrotesk.ttf"
    if not path.exists():
        urllib.request.urlretrieve(FONT_URL, path)
    return instantiateVariableFont(TTFont(path), {"wght": weight})


def text_path(font: TTFont, text: str, x: float, baseline: float, size: float,
              tracking: float = 0.0) -> tuple[str, float]:
    """Outline `text` as one SVG path. Returns (path data, advance width)."""
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    upm = font["head"].unitsPerEm
    kern = _kerning(font)
    scale = size / upm
    pen = SVGPathPen(glyphs)
    cursor = 0.0
    prev = None
    for ch in text:
        name = cmap[ord(ch)]
        if prev is not None:
            cursor += kern.get((prev, name), 0)
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x + cursor * scale, baseline)))
        cursor += hmtx[name][0] + tracking * upm
        prev = name
    return pen.getCommands(), cursor * scale


def _kerning(font: TTFont) -> dict:
    """Glyph-pair kerning from GPOS PairPos format 1 (enough for a name)."""
    pairs: dict = {}
    if "GPOS" not in font:
        return pairs
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for sub in lookup.SubTable:
            if getattr(sub, "LookupType", None) == 9:
                sub = sub.ExtSubTable
            if getattr(sub, "Format", None) != 1 or not hasattr(sub, "PairSet"):
                continue
            for first, pset in zip(sub.Coverage.glyphs, sub.PairSet):
                for rec in pset.PairValueRecord:
                    v = getattr(rec.Value1, "XAdvance", 0) if rec.Value1 else 0
                    if v:
                        pairs.setdefault((first, rec.SecondGlyph), v)
    return pairs


# ---------------------------------------------------------------------------
# SVG helpers
# ---------------------------------------------------------------------------

def svg(w: float, h: float, title: str, body: str, style: str = "") -> str:
    style_block = f"<style>{style}</style>" if style else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
        f'viewBox="0 0 {w:.0f} {h:.0f}" fill="none" role="img" aria-label="{title}">'
        f"<title>{title}</title>{style_block}{body}</svg>\n"
    )


def line(pts, stroke, width=1.5, dash=None, extra=""):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{dash_attr}{extra}/>')


def dot(x, y, r, fill):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def poly_len(pts) -> float:
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


# ---------------------------------------------------------------------------
# Header: the name, and one bank shot played beneath it
# ---------------------------------------------------------------------------

def header(c: dict, name_d: str) -> str:
    w, h = 960, 232
    rail_y = 218.0
    ball = (16.0, 172.0)
    pocket = (940.0, 172.0)
    # Angle of incidence equals angle of reflection, so with the ball and the
    # pocket at the same height the contact point is exactly halfway.
    contact = ((ball[0] + pocket[0]) / 2, rail_y - 5)
    end = (pocket[0] - 12.5, pocket[1] + (rail_y - 5 - pocket[1]) * 12.5 / (pocket[0] - contact[0]))
    shot = [ball, contact, end]
    length = poly_len(shot)

    # Shots considered and rejected, as in Showboat's thinking panel.
    candidates = (
        line([ball, (300, 118)], c["faint"], 1.2, "1.5 6")
        + line([ball, (250, rail_y - 5), (410, 184)], c["faint"], 1.2, "1.5 6")
        + line([ball, (520, 150)], c["faint"], 1.2, "1.5 6")
    )
    rail = line([(0, rail_y), (w - 34, rail_y)], c["muted"], 1)
    pocket_ring = (f'<circle cx="{pocket[0]}" cy="{pocket[1]}" r="12" '
                   f'stroke="{c["muted"]}" stroke-width="1.2"/>')
    trace = line(shot, c["accent"], 2, extra=' class="shot"')

    # One movement, once: the shot draws in and then stays. Where CSS
    # animation isn't supported the line is simply already there.
    style = (
        f".shot{{stroke-dasharray:{length:.0f};stroke-dashoffset:0;"
        f"animation:play 1.5s cubic-bezier(.25,.7,.3,1) .4s both}}"
        f"@keyframes play{{from{{stroke-dashoffset:{length:.0f}}}to{{stroke-dashoffset:0}}}}"
        f"@media (prefers-reduced-motion:reduce){{.shot{{animation:none}}}}"
    )
    body = (candidates + rail + pocket_ring + trace
            + dot(*contact, 3.2, c["accent"]) + dot(*ball, 7, c["ink"])
            + f'<path d="{name_d}" fill="{c["ink"]}"/>')
    return svg(w, h, "Adam Kuhn", body, style)


# ---------------------------------------------------------------------------
# Project marks: one small drawing of each project's core mechanism
# ---------------------------------------------------------------------------

S = 96  # every mark is drawn on the same 96 x 96 grid


def mark_issuepilot(c):
    """Confidence for four issues against a threshold: two clear it, two abstain."""
    thr = 62
    out = line([(thr, 6), (thr, 90)], c["muted"], 1.2, "1.5 4")
    for y, v in [(20, 80), (38, 46), (56, 88), (74, 31)]:
        out += line([(10, y), (v, y)], c["accent"] if v > thr else c["faint"], 7)
    return out


def mark_showboat(c):
    """A bank off the long rail into a corner pocket."""
    out = (f'<rect x="6" y="18" width="84" height="60" rx="3" '
           f'stroke="{c["muted"]}" stroke-width="1.2"/>')
    for px, py in [(6, 18), (48, 18), (90, 18), (6, 78), (48, 78), (90, 78)]:
        out += dot(px, py, 3.4, c["muted"])
    ball, rail, pocket = (20, 44), (55, 76), (88, 20)
    out += line([ball, rail, pocket], c["accent"], 2)
    out += dot(*rail, 2.4, c["accent"])
    out += dot(*ball, 4.5, c["ink"])
    return out


def mark_27b(c):
    """A footprint 29 degrees off north, with a view cone off each facade."""
    cx, cy, half, rot = 48.0, 48.0, 12.0, math.radians(29)

    def r(x, y):
        return (cx + x * math.cos(rot) - y * math.sin(rot),
                cy + x * math.sin(rot) + y * math.cos(rot))

    out = ""
    for k in range(4):
        normal = rot - math.pi / 2 + k * math.pi / 2
        ox, oy = cx + math.cos(normal) * (half + 4), cy + math.sin(normal) * (half + 4)
        spread, reach = math.radians(26), 27
        a = (ox + reach * math.cos(normal - spread), oy + reach * math.sin(normal - spread))
        b = (ox + reach * math.cos(normal + spread), oy + reach * math.sin(normal + spread))
        out += line([a, (ox, oy), b], c["accent"] if k == 0 else c["faint"], 1.6)
    corners = [r(-half, -half), r(half, -half), r(half, half), r(-half, half)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in corners) + " Z"
    return out + f'<path d="{d}" fill="{c["ink"]}"/>'


def mark_brickit(c):
    """A curved surface, and the courses of bricks that approximate it."""
    out = ""
    h = 12
    for i, (x0, wdt) in enumerate([(6, 84), (14, 72), (24, 58), (36, 42), (50, 24)]):
        y = 86 - (i + 1) * h
        fill = c["muted"] if i % 2 == 0 else c["faint"]
        out += f'<rect x="{x0}" y="{y + 2}" width="{wdt}" height="{h - 2}" rx="1" fill="{fill}"/>'
        for s in range(int(wdt // 12)):
            out += f'<rect x="{x0 + 3 + s * 12}" y="{y}" width="6" height="2" fill="{fill}"/>'
    out += (f'<path d="M4 86 C 10 40, 52 14, 92 22" stroke="{c["accent"]}" '
            f'stroke-width="2" stroke-linecap="round"/>')
    return out


def mark_accessos(c):
    """Speech on the left; one control found on the page and pressed."""
    out = ""
    for x, half in [(8, 5), (15, 12), (22, 19), (29, 9), (36, 4)]:
        out += line([(x, 48 - half), (x, 48 + half)], c["accent"], 3)
    out += (f'<rect x="48" y="14" width="42" height="68" rx="3" '
            f'stroke="{c["muted"]}" stroke-width="1.2"/>')
    for y, wdt in [(26, 28), (36, 20), (70, 24)]:
        out += line([(55, y), (55 + wdt, y)], c["faint"], 3)
    out += f'<rect x="55" y="46" width="26" height="13" rx="2" fill="{c["ink"]}"/>'
    return out


MARKS = {
    "access-os": ("Access OS: speech, and the control on the page it presses", mark_accessos),
    "issuepilot": ("IssuePilot: confidence for four issues against a labelling threshold", mark_issuepilot),
    "showboat": ("Showboat: a bank shot into a corner pocket", mark_showboat),
    "27b": ("27B: a building footprint with a view cone off each facade", mark_27b),
    "brick-it": ("Brick it: a curved surface approximated by courses of bricks", mark_brickit),
}


def main() -> None:
    font = load_font(620)
    name_d, _ = text_path(font, "Adam Kuhn", x=0, baseline=92, size=86, tracking=-0.02)
    for theme, c in THEMES.items():
        (OUT / f"header-{theme}.svg").write_text(header(c, name_d))
        for slug, (title, fn) in MARKS.items():
            (OUT / f"{slug}-{theme}.svg").write_text(svg(S, S, title, fn(c)))
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
