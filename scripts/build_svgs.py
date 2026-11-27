#!/usr/bin/env python3
"""Generate the profile README's SVG header and project cards (light + dark).

Palette and type mirror pedrohgliberal.github.io (assets/css/styles.css).
Run from the repo root:  python3 scripts/build_svgs.py
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": dict(bg="#120e0b", bg2="#1a1410", surface="#211912", text="#f4ede4",
                 muted="#b5a99b", faint="#978a7d", accent="#e8b268", accent2="#f5d29c",
                 line="rgba(232,178,104,.13)", line_strong="rgba(232,178,104,.28)",
                 glow="rgba(232,178,104,.22)", soft="rgba(232,178,104,.1)", ink="#1d140b"),
    "light": dict(bg="#faf6f1", bg2="#f2ebe2", surface="#ffffff", text="#1e1712",
                  muted="#5f554b", faint="#7d7064", accent="#b06d1f", accent2="#d08a35",
                  line="rgba(120,78,30,.14)", line_strong="rgba(120,78,30,.3)",
                  glow="rgba(208,138,53,.18)", soft="rgba(176,109,31,.08)", ink="#fffaf3"),
}

DISPLAY = "Sora, Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
SANS = "Inter, 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

TOPICS = ["Cyber Threat Intelligence", "Anomalous Behaviour Detection",
          "Artificial Intelligence", "IoT Security", "Complex Event Processing"]

PROJECTS = {
    "alpi": dict(kicker="Linux · Automation",
                 desc="Ansible Linux Post-Install: one post-install for Fedora, AlmaLinux, "
                      "Ubuntu LTS and more, detected per distro.",
                 tags=["Ansible", "Python", "Fedora", "AlmaLinux", "Ubuntu"]),
    "linux-scripts": dict(kicker="Linux · Shell",
                          desc="The personal scripts I use day to day on Fedora.",
                          tags=["Shell", "Bash", "Fedora"]),
    "pedrohgliberal.github.io": dict(kicker="Academic · Web",
                                     desc="My personal academic website: research, papers, "
                                          "experience and education, in English and Portuguese.",
                                     tags=["HTML", "CSS", "JavaScript"]),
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
    w, h = 1200, 400
    x = 64
    chips = []
    cx = x
    for topic in TOPICS:
        cw = len(topic) * 7.6 + 34
        chips.append(f'<rect x="{cx}" y="318" width="{cw:.0f}" height="34" rx="17" fill="{t["soft"]}" '
                     f'stroke="{t["line_strong"]}"/>'
                     f'<text x="{cx + cw/2:.0f}" y="340" text-anchor="middle" font-family="{MONO}" '
                     f'font-size="13" fill="{t["muted"]}">{escape(topic)}</text>')
        cx += cw + 10
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Pedro Liberal: finding what doesn't belong in cyberspace">
{defs(t, w, h)}
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['bg']}"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <rect width="{w}" height="{h}" fill="url(#soft)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)" mask="url(#gridmask)" opacity=".8"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="{t['line_strong']}"/>

<rect x="{x}" y="52" width="476" height="34" rx="17" fill="{t['soft']}" stroke="{t['line_strong']}"/>
<circle cx="{x+20}" cy="69" r="4.5" fill="{t['accent']}"/>
<circle cx="{x+20}" cy="69" r="9" fill="none" stroke="{t['accent']}" stroke-opacity=".35"/>
<text x="{x+36}" y="74" font-family="{SANS}" font-size="14" font-weight="500" fill="{t['muted']}">Researcher at CISSA/CESAR · MSc candidate at CESAR School</text>

<text font-family="{DISPLAY}" font-size="60" font-weight="700" letter-spacing="-2.4" fill="{t['text']}">
  <tspan x="{x-3}" y="162">Finding what <tspan fill="url(#hl)">doesn’t belong</tspan></tspan>
  <tspan x="{x-3}" y="230">in cyberspace.</tspan>
</text>
<text font-family="{SANS}" font-size="18" fill="{t['muted']}">
  <tspan x="{x}" y="276">I’m <tspan font-weight="600" fill="{t['text']}">Pedro Liberal</tspan>, a cybersecurity researcher in Recife, Brazil, working on CTI, AI and anomaly detection.</tspan>
</text>
{''.join(chips)}

<g transform="translate(1020 150)">
  <circle r="104" fill="none" stroke="{t['line_strong']}"/>
  <circle r="104" fill="none" stroke="url(#hl)" stroke-width="2.5" stroke-dasharray="120 210 60 260" stroke-linecap="round"/>
  <circle r="74" fill="none" stroke="{t['line']}" stroke-dasharray="3 7"/>
  <rect x="-44" y="-44" width="88" height="88" rx="22" fill="url(#mark)"/>
  <text y="15" text-anchor="middle" font-family="{DISPLAY}" font-size="38" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">PL</text>
  <circle cx="98" cy="-36" r="5" fill="{t['accent']}"/>
  <circle cx="-73" cy="74" r="3.5" fill="{t['accent2']}"/>
</g>
</svg>
"""


def card(name, p, t):
    w, h = 580, 206
    lines = wrap(p["desc"], 62)[:2]
    desc = "".join(f'<tspan x="28" dy="{0 if i == 0 else 23}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    tags, tx = [], 28
    for tag in p["tags"]:
        tw = len(tag) * 7.4 + 22
        tags.append(f'<rect x="{tx:.0f}" y="156" width="{tw:.0f}" height="26" rx="13" fill="{t["soft"]}" stroke="{t["line_strong"]}"/>'
                    f'<text x="{tx + tw/2:.0f}" y="173" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{escape(tag)}</text>')
        tx += tw + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}: {escape(p['desc'])}">
{defs(t, w, h)}
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['surface']}"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="{t['line_strong']}"/>
<rect x="28" y="30" width="4" height="16" rx="2" fill="url(#hl)"/>
<text x="42" y="43" font-family="{MONO}" font-size="12" letter-spacing="1.2" fill="{t['accent']}">{escape(p['kicker'].upper())}</text>
<text x="{w-28}" y="43" text-anchor="end" font-family="{SANS}" font-size="20" fill="{t['faint']}">↗</text>
<text x="27" y="84" font-family="{DISPLAY}" font-size="26" font-weight="700" letter-spacing="-.8" fill="{t['text']}">{escape(name)}</text>
<text y="116" font-family="{SANS}" font-size="15.5" fill="{t['muted']}">{desc}</text>
{''.join(tags)}
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t))
        for name, p in PROJECTS.items():
            (OUT / f"card-{name}-{mode}.svg").write_text(card(name, p, t))
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
