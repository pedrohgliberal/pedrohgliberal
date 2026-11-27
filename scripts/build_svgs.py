#!/usr/bin/env python3
"""Generate the profile README's SVG header and project cards.

One always-dark design: the panels are self-contained, so they look the same
on GitHub's light and dark themes. Run from the repo root:

    python3 scripts/build_svgs.py

Bump VERSION when the images change, so GitHub's image cache serves new files.
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

VERSION = "v4"
OUT = Path(__file__).resolve().parent.parent / "assets" / VERSION

BG = "#0c0e14"
PANEL = "#12151e"
BORDER = "#262b3a"
TEXT = "#eef0f6"
MUTED = "#9aa1b5"
FAINT = "#5d6478"
INDIGO = "#818cf8"
VIOLET = "#a78bfa"
MINT = "#5eead4"
SKY = "#7dd3fc"

SANS = "Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# accent pairs per category
ACCENTS = {"linux": (MINT, SKY), "web": (INDIGO, VIOLET)}

PROJECTS = {
    "alpi": dict(cat="linux", glyph="A", lang="Ansible", lang_color="#ee0000",
                 desc="One Ansible post-install for Fedora, AlmaLinux, Ubuntu LTS and more."),
    "linux-scripts": dict(cat="linux", glyph="$", lang="Shell", lang_color="#89e051",
                          desc="The personal scripts I use day to day on Fedora."),
    "pedrohgliberal.github.io": dict(cat="web", glyph="W", lang="HTML", lang_color="#e34c26",
                                     desc="My personal website, in English and Portuguese."),
}


def header():
    w, h = 900, 240
    dots = []
    for row in range(9):
        for col in range(16):
            x, y = 560 + col * 22, 24 + row * 22
            o = max(0.0, min(1.0, (col / 15) * 0.9 - row * 0.05 + 0.1))
            if o > 0.04:
                dots.append(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{MUTED}" opacity="{o*0.45:.2f}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pedro Liberal: projects, tools and experiments">
<defs>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{INDIGO}"/><stop offset=".55" stop-color="{VIOLET}"/><stop offset="1" stop-color="{MINT}"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="50"/></filter>
  <clipPath id="clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{w}" height="{h}" fill="{BG}"/>
  <circle cx="760" cy="40" r="120" fill="{VIOLET}" opacity=".28" filter="url(#blur)"/>
  <circle cx="860" cy="220" r="100" fill="{MINT}" opacity=".18" filter="url(#blur)"/>
  {''.join(dots)}
  <rect y="{h-4}" width="{w}" height="4" fill="url(#name)"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="{BORDER}"/>
<text x="56" y="74" font-family="{MONO}" font-size="15" fill="{FAINT}">~/<tspan fill="{MUTED}">pedrohgliberal</tspan></text>
<text x="53" y="142" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-2.5" fill="{TEXT}">Pedro <tspan fill="url(#name)">Liberal</tspan></text>
<text x="56" y="184" font-family="{SANS}" font-size="21" fill="{MUTED}">Projects, tools and experiments.</text>
</svg>
"""


def card(name, p):
    w, h = 420, 190
    a1, a2 = ACCENTS[p["cat"]]
    lines = wrap(p["desc"], 42)[:2]
    desc = "".join(f'<tspan x="28" dy="{0 if i == 0 else 22}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    gid = "g" + "".join(c for c in name if c.isalnum())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}: {escape(p['desc'])}">
<defs>
  <linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/>
  </linearGradient>
  <filter id="b{gid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
  <clipPath id="c{gid}"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c{gid})">
  <rect width="{w}" height="{h}" fill="{PANEL}"/>
  <circle cx="{w}" cy="0" r="90" fill="{a1}" opacity=".16" filter="url(#b{gid})"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="{BORDER}"/>
<rect x="28" y="28" width="44" height="44" rx="12" fill="url(#{gid})"/>
<text x="50" y="58" text-anchor="middle" font-family="{MONO}" font-size="21" font-weight="700" fill="{BG}">{escape(p['glyph'])}</text>
<text x="86" y="57" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="-.5" fill="{TEXT}">{escape(name)}</text>
<path d="M{w-44} 50h14M{w-36} 44l6 6-6 6" fill="none" stroke="{a1}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<text y="110" font-family="{SANS}" font-size="15" fill="{MUTED}">{desc}</text>
<circle cx="34" cy="160" r="5" fill="{p['lang_color']}"/>
<text x="46" y="165" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{escape(p['lang'])}</text>
<text x="{w-28}" y="165" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{FAINT}">{p['cat']}</text>
</svg>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "header.svg").write_text(header())
    for name, p in PROJECTS.items():
        (OUT / f"{name}.svg").write_text(card(name, p))
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
