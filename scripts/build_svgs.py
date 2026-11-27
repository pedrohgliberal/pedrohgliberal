#!/usr/bin/env python3
"""Generate the profile README banner.

A full-color gradient banner that reads the same on GitHub's light and dark
themes. Everything else in the README is plain Markdown. Run from the repo root:

    python3 scripts/build_svgs.py

Bump VERSION when the banner changes, so GitHub's image cache serves the new file.
"""
from pathlib import Path

VERSION = "v5"
OUT = Path(__file__).resolve().parent.parent / "assets" / VERSION

SANS = "Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# (cx, cy, r, color, opacity) blobs blurred into a mesh gradient
BLOBS = [
    (120, 40, 260, "#4f46e5", 0.95),
    (520, 260, 240, "#7c3aed", 0.85),
    (860, 0, 260, "#db2777", 0.80),
    (1180, 240, 240, "#f59e0b", 0.75),
    (1000, 300, 160, "#06b6d4", 0.55),
]


def banner():
    w, h = 1200, 300
    blobs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>' for x, y, r, c, o in BLOBS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pedro Liberal">
<defs>
  <filter id="mesh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="90"/></filter>
  <filter id="grain">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>
    <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0"/>
  </filter>
  <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
    <stop offset=".35" stop-color="#0b0b1a" stop-opacity="0"/><stop offset="1" stop-color="#0b0b1a" stop-opacity=".55"/>
  </linearGradient>
  <clipPath id="clip"><rect width="{w}" height="{h}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{w}" height="{h}" fill="#1e1b4b"/>
  <g filter="url(#mesh)">{blobs}</g>
  <rect width="{w}" height="{h}" filter="url(#grain)"/>
  <rect width="{w}" height="{h}" fill="url(#shade)"/>
</g>
<text x="64" y="196" font-family="{SANS}" font-size="84" font-weight="800" letter-spacing="-3.5" fill="#ffffff">Pedro Liberal</text>
<text x="68" y="246" font-family="{MONO}" font-size="20" fill="#ffffff" fill-opacity=".8">Linux automation  /  scripts  /  web</text>
</svg>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    print("wrote", OUT / "banner.svg")


if __name__ == "__main__":
    main()
