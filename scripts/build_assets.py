"""Build the README's banner SVGs in the "Amiel Esplana" design system.

Text is converted to outlines (IBM Plex) so the images look the same on
GitHub, where SVGs are served as images and cannot load web fonts.

Usage:
    pip install fonttools uharfbuzz
    python scripts/build_assets.py /path/to/ibm-plex-ttf-folder

The font folder needs IBMPlexSans-SemiBold.ttf, IBMPlexSans-Regular.ttf,
IBMPlexMono-Regular.ttf and IBMPlexMono-Medium.ttf
(https://github.com/IBM/plex/releases).
"""
from __future__ import annotations

import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ---------------------------------------------------------------- tokens
THEMES = {
    "light": {
        "paper": "#f6f7f9", "raised": "#ffffff", "ink": "#0e1626",
        "ink-muted": "#4b5566", "line": "#dbe0e8", "line-strong": "#7b8699",
        "grid-dot": "#c9d3e3", "navy": "#234378", "navy-soft": "#dfe6f2",
        "mint": "#34c48a", "mint-soft": "#dcf5ea", "signal": "#167a43",
    },
    "dark": {
        "paper": "#0b1120", "raised": "#121a2c", "ink": "#e6ebf3",
        "ink-muted": "#9aa6ba", "line": "#243049", "line-strong": "#5c6a84",
        "grid-dot": "#2a3650", "navy": "#8fb0ea", "navy-soft": "#182b4d",
        "mint": "#5cdb8c", "mint-soft": "#12352a", "signal": "#5cdb8c",
    },
}


# ----------------------------------------------------------------- fonts
def _num(v: float) -> str:
    t = f"{v:.1f}"
    return t[:-2] if t.endswith(".0") else t


class Font:
    def __init__(self, path: Path):
        self.tt = TTFont(path)
        self.upem = self.tt["head"].unitsPerEm
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        blob = hb.Blob.from_file_path(str(path))
        self.hb = hb.Font(hb.Face(blob))

    def shape(self, text: str):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        return buf.glyph_infos, buf.glyph_positions

    def width(self, text: str, size: float, tracking: float = 0.0) -> float:
        _, pos = self.shape(text)
        scale = size / self.upem
        return sum(p.x_advance * scale + tracking * size for p in pos) - (tracking * size if pos else 0)

    def path(self, text: str, x: float, y: float, size: float, tracking: float = 0.0):
        """Return (svg path d, advance width) for text with its baseline at y."""
        infos, pos = self.shape(text)
        scale = size / self.upem
        pen = SVGPathPen(self.glyphs, ntos=_num)
        cx = x
        for info, p in zip(infos, pos):
            name = self.order[info.codepoint]
            gx = cx + p.x_offset * scale
            gy = y - p.y_offset * scale
            tp = TransformPen(pen, (scale, 0, 0, -scale, gx, gy))
            self.glyphs[name].draw(tp)
            cx += p.x_advance * scale + tracking * size
        return pen.getCommands(), cx - x - (tracking * size if infos else 0)


def load_fonts(folder: Path):
    return {
        "display": Font(folder / "IBMPlexSans-SemiBold.ttf"),
        "sans": Font(folder / "IBMPlexSans-Regular.ttf"),
        "mono": Font(folder / "IBMPlexMono-Regular.ttf"),
        "mono-medium": Font(folder / "IBMPlexMono-Medium.ttf"),
    }


# ------------------------------------------------------------- helpers
class Svg:
    def __init__(self, w: int, h: int, title: str):
        self.w, self.h, self.title = w, h, title
        self.parts: list[str] = []

    def add(self, s: str):
        self.parts.append(s)

    def text(self, font: Font, s: str, x, y, size, fill, tracking=0.0):
        d, adv = font.path(s, x, y, size, tracking)
        self.add(f'<path d="{d}" fill="{fill}"/>')
        return adv

    def render(self) -> str:
        t = self.title.replace("&", "&amp;").replace("<", "&lt;")
        body = "\n".join(self.parts)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{t}">\n'
            f"<title>{t}</title>\n{body}\n</svg>\n"
        )


def wrap(font: Font, text: str, size: float, max_w: float) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if font.width(trial, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def write(name: str, theme: str, svg: Svg):
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}-{theme}.svg").write_text(svg.render(), encoding="utf-8")


# --------------------------------------------------------------- banner
def banner(F, theme):
    c = THEMES[theme]
    W, H = 880, 300
    s = Svg(W, H, "Amiel Esplana. Threat detection and data engineering. "
            "I build detection systems and the data platforms underneath them.")
    s.add(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="4" fill="{c["raised"]}" stroke="{c["line"]}"/>')
    # SignalField in the right-hand third: a 24px grid, one anomaly half a step off it.
    fx0 = 600
    s.add(f'<clipPath id="f"><rect x="{fx0}" y="1" width="{W-fx0-1}" height="{H-2}" rx="3"/></clipPath>')
    dots = []
    for gx in range(fx0 + 12, W, 24):
        for gy in range(12, H, 24):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="2"/>')
    s.add(f'<g clip-path="url(#f)" fill="{c["grid-dot"]}">{"".join(dots)}</g>')
    ax, ay = fx0 + 12 + 24 * 7 + 12, 12 + 24 * 4 + 12  # between four grid points
    s.add(f'<circle cx="{ax}" cy="{ay}" r="13" fill="none" stroke="{c["mint"]}" stroke-opacity=".5"/>')
    s.add(f'<circle cx="{ax}" cy="{ay}" r="5" fill="{c["mint"]}"/>')

    x = 48
    s.text(F["mono-medium"], "THREAT DETECTION · DATA ENGINEERING", x, 72, 12, c["ink-muted"], 0.08)
    # Wordmark: "Am" + dotless i + "el Esplana", the dot on the i is the mint anomaly.
    size, tr = 56, -0.025
    y = 136
    adv = s.text(F["display"], "Am", x, y, size, c["ink"], tr)
    ix = x + adv + tr * size
    iw = s.text(F["display"], "ı", ix, y, size, c["ink"], tr)
    s.text(F["display"], "el Esplana", ix + iw + tr * size, y, size, c["ink"], tr)
    d = 0.14 * size
    s.add(f'<circle cx="{ix + iw / 2:.1f}" cy="{y - 0.72 * size + d / 2:.1f}" r="{d / 2:.1f}" fill="{c["mint"]}"/>')
    # Short mint rule
    s.add(f'<rect x="{x}" y="156" width="40" height="3" fill="{c["mint"]}"/>')
    lines = wrap(F["sans"], "I build detection systems and the data platforms underneath them.", 20, 500)
    for i, ln in enumerate(lines):
        s.text(F["sans"], ln, x, 196 + i * 30, 20, c["ink"])
    # Status: mint dot sits off the line of its grey 'expected' dot.
    sy = 196 + len(lines) * 30 + 22
    s.add(f'<circle cx="{x + 4}" cy="{sy - 4}" r="3.5" fill="{c["grid-dot"]}"/>')
    s.add(f'<circle cx="{x + 16}" cy="{sy - 1}" r="4" fill="{c["mint"]}"/>')
    s.text(F["mono"], "Currently: Threat Detection & Analysis Engineer, Bumble Inc.", x + 32, sy + 3, 13, c["ink-muted"])
    write("banner", theme, s)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    F = load_fonts(Path(sys.argv[1]))
    for theme in THEMES:
        banner(F, theme)
    print(f"Wrote {len(list(OUT.glob('*.svg')))} SVGs to {OUT}")


if __name__ == "__main__":
    main()
