#!/usr/bin/env python3
"""Generate the profile README's SVG header and project cards (light + dark).

Palette and type mirror pedrohgliberal.github.io (assets/css/styles.css).
Run from the repo root:  python3 scripts/build_svgs.py
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "v2"  # bump folder to bust GitHub image caches

THEMES = {
    "dark": dict(bg="#120e0b", bg2="#1a1410", surface="#211912", text="#f4ede4",
                 muted="#b5a99b", faint="#978a7d", accent="#e8b268", accent2="#f5d29c",
                 line="rgba(232,178,104,.13)", line_strong="rgba(232,178,104,.28)",
                 glow="rgba(232,178,104,.22)", soft="rgba(232,178,104,.1)", ink="#1d140b"),
    "light": dict(bg="#fbf7f2", bg2="#f2ebe2", surface="#ffffff", text="#1e1712",
                  muted="#4f463e", faint="#7d7064", accent="#a1621a", accent2="#c97d26",
                  line="rgba(120,78,30,.16)", line_strong="rgba(120,78,30,.38)",
                  glow="rgba(208,138,53,.20)", soft="rgba(176,109,31,.10)", ink="#fffaf3"),
}

DISPLAY = "Sora, Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
SANS = "Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PROJECTS = {
    "alpi": dict(kicker="Linux · Automation",
                 desc="One Ansible post-install for Fedora, AlmaLinux, Ubuntu LTS and more.",
                 tags=["Ansible", "Python"]),
    "linux-scripts": dict(kicker="Linux · Shell",
                          desc="The personal scripts I use day to day on Fedora.",
                          tags=["Shell", "Bash"]),
    "pedrohgliberal.github.io": dict(kicker="Web",
                                     desc="My personal website, in English and Portuguese.",
                                     tags=["HTML", "CSS", "JS"]),
}


def defs(t, w, h):
    return f"""<defs>
  <linearGradient id="hl" x1="0" y1="0" x2="1" y2="0.2">
    <stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/>
  </linearGradient>
  <linearGradient id="mark" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['accent2']}"/><stop offset="1" stop-color="{t['accent']}"/>
  </linearGradient>
  <radialGradient id="glow" cx="{w*0.85}" cy="{-h*0.1}" r="{w*0.6}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{t['glow']}"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="soft" cx="{-w*0.05}" cy="{h*0.6}" r="{w*0.45}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{t['soft']}"/><stop offset="1" stop-color="{t['soft']}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
    <path d="M48 0H0V48" fill="none" stroke="{t['line']}" stroke-width="1"/>
  </pattern>
  <radialGradient id="gridfade" cx="0.72" cy="0" r="0.75">
    <stop offset="0.1" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <mask id="gridmask"><rect width="{w}" height="{h}" fill="url(#gridfade)"/></mask>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>"""


def header(t):
    w, h = 800, 210
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pedro Liberal">
{defs(t, w, h)}
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['bg']}"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <rect width="{w}" height="{h}" fill="url(#soft)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridmask)"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="{t['line_strong']}"/>
<rect x="48" y="55" width="100" height="100" rx="26" fill="url(#mark)"/>
<text x="98" y="122" text-anchor="middle" font-family="{DISPLAY}" font-size="44" font-weight="800" letter-spacing="-2" fill="{t['ink']}">PL</text>
<text x="180" y="112" font-family="{DISPLAY}" font-size="54" font-weight="700" letter-spacing="-2.2" fill="{t['text']}">Pedro <tspan fill="url(#hl)">Liberal</tspan></text>
<text x="182" y="148" font-family="{SANS}" font-size="20" fill="{t['muted']}">Projects, tools and experiments</text>
<g transform="translate(700 105)">
  <circle r="62" fill="none" stroke="{t['line_strong']}"/>
  <circle r="62" fill="none" stroke="url(#hl)" stroke-width="3" stroke-dasharray="70 120 36 164" stroke-linecap="round"/>
  <circle r="42" fill="none" stroke="{t['line_strong']}" stroke-dasharray="3 6"/>
  <circle r="9" fill="url(#mark)"/>
  <circle cx="58" cy="-22" r="5" fill="{t['accent']}"/>
  <circle cx="-44" cy="44" r="4" fill="{t['accent2']}"/>
</g>
</svg>
"""


def card(name, p, t):
    w, h = 400, 180
    lines = wrap(p["desc"], 44)[:2]
    desc = "".join(f'<tspan x="24" dy="{0 if i == 0 else 21}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    tags, tx = [], 24
    for tag in p["tags"]:
        tw = len(tag) * 8.4 + 24
        tags.append(f'<rect x="{tx:.0f}" y="136" width="{tw:.0f}" height="26" rx="13" fill="{t["soft"]}" stroke="{t["line_strong"]}"/>'
                    f'<text x="{tx + tw/2:.0f}" y="153.5" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["text"]}">{escape(tag)}</text>')
        tx += tw + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}: {escape(p['desc'])}">
{defs(t, w, h)}
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['surface']}"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="21" fill="none" stroke="{t['line_strong']}" stroke-width="1.5"/>
<rect x="24" y="24" width="4" height="15" rx="2" fill="url(#hl)"/>
<text x="36" y="36" font-family="{MONO}" font-size="12.5" font-weight="500" letter-spacing="1" fill="{t['accent']}">{escape(p['kicker'].upper())}</text>
<text x="{w-24}" y="38" text-anchor="end" font-family="{SANS}" font-size="20" fill="{t['accent']}">↗</text>
<text x="23" y="72" font-family="{DISPLAY}" font-size="24" font-weight="700" letter-spacing="-.7" fill="{t['text']}">{escape(name)}</text>
<text y="100" font-family="{SANS}" font-size="15" fill="{t['muted']}">{desc}</text>
{''.join(tags)}
</svg>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t))
        for name, p in PROJECTS.items():
            (OUT / f"card-{name}-{mode}.svg").write_text(card(name, p, t))
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
