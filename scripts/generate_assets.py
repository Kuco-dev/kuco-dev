#!/usr/bin/env python3
"""Generate the animated SVG assets used by the profile README.

Run from anywhere:  python scripts/generate_assets.py
Edit NOW_ROWS / REPO_CARDS below and re-run to refresh the assets.

Design rules (GitHub renders README images through its camo proxy):
- no <script>, no <foreignObject>, no external fonts or images;
- motion is CSS-only so `prefers-reduced-motion` can switch it off, and every
  element is fully visible in its un-animated state.
"""
from __future__ import annotations

import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"

THEMES = {
    "dark": {
        "bg": "#0d1117", "panel": "#161b22", "border": "#30363d", "text": "#e6edf3",
        "muted": "#8b949e", "accent": "#58a6ff",
        "green": "#3fb950", "blue": "#58a6ff", "purple": "#bc8cff",
        "orange": "#f0883e", "teal": "#39d0d8", "pink": "#f778ba",
    },
    "light": {
        "bg": "#ffffff", "panel": "#f6f8fa", "border": "#d0d7de", "text": "#1f2328",
        "muted": "#59636e", "accent": "#0969da",
        "green": "#1a7f37", "blue": "#0969da", "purple": "#8250df",
        "orange": "#bc4c00", "teal": "#1b7c83", "pink": "#bf3989",
    },
}

# --------------------------------------------------------------------------
# Data — keep in sync with the README.
# --------------------------------------------------------------------------
NOW_ROWS = [
    # name, version, summary, status, colour key, pulse
    ("lms-automation-platform", "v0.2.0", "Multi-user LMS playback & progress verification", "ACTIVE", "green", True),
    ("youtube-account-migrator", "1.0.0-rc.1", "Moves likes, playlists & subscriptions (Windows)", "RC", "blue", False),
    ("furriverse-pos", "v1.1.0", "Offline dual-client POS for event booths", "RELEASED", "purple", False),
    ("kemonofantasy-ai-platform", "pre-deploy", "Wiki-grounded RAG for a fictional world", "VALIDATING", "orange", False),
    ("ai-status-monitor", "v1.0.1", "Official AI status alerts for Discord", "STABLE", "teal", False),
    ("NCLab kTLS · DPU", "research", "kTLS offload on ConnectX/BlueField, 100→200 GbE", "EXPLORING", "pink", True),
]

LANG_COLORS = {"TypeScript": "#3178c6", "Go": "#00add8", "C": "#555555", "JavaScript": "#f1e05a"}

REPO_CARDS = [
    # slug, language, tag, description
    ("tossinvest-api-mcp", "TypeScript", "MCP",
     "Local MCP (stdio) server for the Toss Securities Open API. Tools are "
     "generated from the official OpenAPI spec; real orders are off and dry-run by default."),
    ("cpa-plugin-usage-statistics", "Go", "Plugin",
     "CLIProxyAPI plugin that collects token usage into SQLite and adds a "
     "Usage & Cost page with versioned per-model pricing."),
    ("cpa-plugin-api-key-policy", "Go", "Plugin",
     "CLIProxyAPI plugin that enforces per-API-key model access rules and "
     "token quotas on the server-side request path."),
    ("supply-chain-db", "TypeScript", "WIP",
     "Headless collector that indexes the latest PyPI, npm and Maven Central "
     "package metadata and dependencies into PostgreSQL."),
    ("nclab_xlio", "C", "Research",
     "epoll and HTTP test servers plus mlx5 measurement scripts used for "
     "NVIDIA XLIO and kTLS experiments."),
    ("discord-korweather-bot", "JavaScript", "Bot",
     "Korean weather Discord bot with KMA API forecasts, usage statistics "
     "and MariaDB storage."),
]

# GitHub Octicons "repo-16" (MIT licence)
REPO_ICON = ("M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 "
             "0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 "
             "1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 "
             ".25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z")


def svg_open(w: int, h: int, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}" fill="none">\n<title>{escape(title)}</title>\n')


# --------------------------------------------------------------------------
# Header banner
# --------------------------------------------------------------------------
def header() -> str:
    W, H = 1200, 320
    chips = ["kTLS", "Zero-copy", "SmartNIC / DPU", "Multi-GPU LLM", "API Gateway"]
    chip_svg, x = [], 64
    for i, c in enumerate(chips):
        w = round(len(c) * 8.7 + 28)
        chip_svg.append(
            f'<g class="rise" style="animation-delay:{0.9 + i * 0.12:.2f}s">'
            f'<rect x="{x}" y="250" width="{w}" height="32" rx="16" class="chip"/>'
            f'<text x="{x + w / 2:.1f}" y="271" class="chip-t" text-anchor="middle">{escape(c)}</text></g>')
        x += w + 9

    # path from the chip outward, label (x, y, anchor), colour, packet direction, duration
    traces = [
        ("M917 132 H862 V72 H800", ("NGINX", 788, 76, "end"), "#58a6ff", "in", 1.7),
        ("M917 160 H800", ("100 GbE", 788, 164, "end"), "#58a6ff", "in", 1.3),
        ("M917 188 H862 V248 H800", ("OpenSSL", 788, 252, "end"), "#58a6ff", "in", 2.0),
        ("M975 102 V36", ("ConnectX", 989, 42, "start"), "#bc8cff", "in", 1.5),
        ("M975 218 V284", ("BlueField", 989, 288, "start"), "#bc8cff", "out", 1.9),
        ("M1033 132 H1072 V72 H1100", ("GPU ×N", 1112, 76, "start"), "#3fb950", "out", 1.6),
        ("M1033 160 H1100", ("LLM API", 1112, 164, "start"), "#3fb950", "out", 1.2),
        ("M1033 188 H1072 V248 H1100", ("vLLM", 1112, 252, "start"), "#3fb950", "out", 2.1),
    ]
    base, flows, nodes, labels = [], [], [], []
    for i, (d, (label, lx, ly, anchor), color, direction, dur) in enumerate(traces):
        # walk the path (M x y, then H/V steps) to find the end point for the node
        px, py = float(d.split()[0][1:]), float(d.split()[1])
        for cmd in d.split()[2:]:
            if cmd.startswith("H"):
                px = float(cmd[1:])
            elif cmd.startswith("V"):
                py = float(cmd[1:])
        base.append(f'<path d="{d}" class="trace"/>')
        flows.append(f'<path d="{d}" class="flow {direction}" stroke="{color}" style="animation-duration:{dur}s"/>')
        nodes.append(
            f'<circle cx="{px}" cy="{py}" r="10" class="ring" stroke="{color}" style="animation-delay:{i * 0.3:.1f}s"/>'
            f'<circle cx="{px}" cy="{py}" r="4.5" fill="{color}"/>')
        labels.append(f'<text x="{lx}" y="{ly}" class="lbl" text-anchor="{anchor}">{escape(label)}</text>')

    pins = []
    for k in range(5):
        p = 943 + k * 16
        pins.append(f'<rect x="{p - 3}" y="94" width="6" height="8" rx="1.5" class="pin"/>')
        pins.append(f'<rect x="{p - 3}" y="218" width="6" height="8" rx="1.5" class="pin"/>')
        q = 128 + k * 16
        pins.append(f'<rect x="909" y="{q - 3}" width="8" height="6" rx="1.5" class="pin"/>')
        pins.append(f'<rect x="1033" y="{q - 3}" width="8" height="6" rx="1.5" class="pin"/>')

    return svg_open(W, H, "Kuco — Systems & AI Infrastructure Developer") + f"""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0a0f1e"/><stop offset=".55" stop-color="#0d1a30"/><stop offset="1" stop-color="#170f2e"/>
  </linearGradient>
  <radialGradient id="auA"><stop offset="0" stop-color="#58a6ff" stop-opacity=".38"/><stop offset="1" stop-color="#58a6ff" stop-opacity="0"/></radialGradient>
  <radialGradient id="auB"><stop offset="0" stop-color="#a371f7" stop-opacity=".34"/><stop offset="1" stop-color="#a371f7" stop-opacity="0"/></radialGradient>
  <radialGradient id="auC"><stop offset="0" stop-color="#3fb950" stop-opacity=".22"/><stop offset="1" stop-color="#3fb950" stop-opacity="0"/></radialGradient>
  <radialGradient id="fade" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
  <mask id="gridMask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" stroke="#8b949e" stroke-opacity=".10"/></pattern>
  <linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f0f6fc"/><stop offset=".45" stop-color="#79c0ff"/><stop offset="1" stop-color="#d2a8ff"/>
  </linearGradient>
  <linearGradient id="shineGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="chipStroke" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#58a6ff"/><stop offset="1" stop-color="#bc8cff"/>
  </linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="nameClip"><text x="58" y="188" class="name" textLength="250" lengthAdjust="spacingAndGlyphs">Kuco</text></clipPath>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<style>
  .name {{ font: 800 106px {SANS}; letter-spacing: -2px; }}
  .kicker {{ font: 700 15px {MONO}; letter-spacing: 3px; fill: #79c0ff; }}
  .tag {{ font: 400 22px {SANS}; fill: #d0d7de; }}
  .chip {{ fill: #58a6ff; fill-opacity: .08; stroke: #58a6ff; stroke-opacity: .45; }}
  .chip-t {{ font: 600 14.5px {MONO}; fill: #d0d7de; }}
  .lbl {{ font: 600 15px {MONO}; fill: #c9d1d9; }}
  .trace {{ stroke: #3d444d; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }}
  .flow {{ stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 4 30;
           animation: in 1.6s linear infinite; }}
  .flow.out {{ animation-name: out; }}
  .ring {{ fill: none; stroke-width: 1.5; stroke-opacity: .55; transform-box: fill-box; transform-origin: center;
           animation: ring 2.4s ease-out infinite; }}
  .pin {{ fill: #30363d; }}
  .chip-glow {{ animation: glow 3.2s ease-in-out infinite; }}
  .au {{ animation: drift 16s ease-in-out infinite alternate; }}
  .au.b {{ animation-duration: 21s; animation-direction: alternate-reverse; }}
  .au.c {{ animation-duration: 12s; }}
  .shine {{ animation: shine 6s ease-in-out 1.6s infinite; }}
  .rise {{ animation: rise .9s cubic-bezier(.2,.7,.2,1) both; }}
  .cursor {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes in {{ to {{ stroke-dashoffset: 34; }} }}
  @keyframes out {{ to {{ stroke-dashoffset: -34; }} }}
  @keyframes ring {{ 0% {{ transform: scale(.5); opacity: 1; }} 100% {{ transform: scale(1.8); opacity: 0; }} }}
  @keyframes glow {{ 0%, 100% {{ opacity: .25; }} 50% {{ opacity: .6; }} }}
  @keyframes drift {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(80px, 24px); }} }}
  @keyframes shine {{ 0% {{ transform: translateX(0) skewX(-20deg); }} 55%, 100% {{ transform: translateX(560px) skewX(-20deg); }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  {REDUCED}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <ellipse class="au" cx="250" cy="70" rx="380" ry="170" fill="url(#auA)"/>
  <ellipse class="au b" cx="900" cy="290" rx="420" ry="170" fill="url(#auB)"/>
  <ellipse class="au c" cx="1080" cy="40" rx="260" ry="130" fill="url(#auC)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gridMask)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" stroke="#30363d"/>

<g class="rise" style="animation-delay:.1s"><text x="64" y="92" class="kicker">SYSTEMS · NETWORKING · AI INFRASTRUCTURE</text></g>
<g class="rise" style="animation-delay:.3s">
  <text x="58" y="188" class="name" fill="url(#nameGrad)" textLength="250" lengthAdjust="spacingAndGlyphs">Kuco</text>
  <g clip-path="url(#nameClip)"><rect class="shine" x="-160" y="90" width="110" height="120" fill="url(#shineGrad)"/></g>
  <rect class="cursor" x="322" y="178" width="40" height="10" rx="2" fill="#79c0ff"/>
</g>
<g class="rise" style="animation-delay:.6s"><text x="64" y="230" class="tag">Reliable infra · Fast networks · Self-hosted AI</text></g>
{''.join(chip_svg)}

<g>
  {''.join(base)}
  {''.join(flows)}
  <rect class="chip-glow" x="917" y="102" width="116" height="116" rx="16" fill="#58a6ff" opacity=".35" filter="url(#blur)"/>
  {''.join(pins)}
  <rect x="917" y="102" width="116" height="116" rx="16" fill="#0d1117" stroke="url(#chipStroke)" stroke-width="2"/>
  <rect x="935" y="120" width="80" height="80" rx="9" stroke="#30363d" stroke-dasharray="3 4"/>
  <text x="975" y="164" text-anchor="middle" style="font:800 27px {SANS};fill:#e6edf3">DPU</text>
  <text x="975" y="189" text-anchor="middle" style="font:600 12.5px {MONO};fill:#c9d1d9">kTLS offload</text>
  {''.join(nodes)}
  {''.join(labels)}
</g>
</svg>
"""


# --------------------------------------------------------------------------
# Divider
# --------------------------------------------------------------------------
def divider() -> str:
    W, H = 1200, 28
    return svg_open(W, H, "divider") + f"""<defs>
  <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#58a6ff" stop-opacity="0"/><stop offset=".3" stop-color="#58a6ff" stop-opacity=".7"/>
    <stop offset=".7" stop-color="#a371f7" stop-opacity=".7"/><stop offset="1" stop-color="#a371f7" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="comet" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#79c0ff" stop-opacity="0"/><stop offset=".8" stop-color="#79c0ff" stop-opacity=".9"/><stop offset="1" stop-color="#ffffff"/>
  </linearGradient>
  <linearGradient id="gem" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#58a6ff"/><stop offset="1" stop-color="#bc8cff"/></linearGradient>
</defs>
<style>
  .comet {{ animation: run 5.5s cubic-bezier(.5,0,.5,1) infinite; }}
  .gem {{ transform-box: fill-box; transform-origin: center; animation: spin 5.5s ease-in-out infinite; }}
  @keyframes run {{ 0% {{ transform: translateX(-260px); }} 100% {{ transform: translateX({W + 60}px); }} }}
  @keyframes spin {{ 0%, 40% {{ transform: rotate(45deg) scale(1); }} 50% {{ transform: rotate(225deg) scale(1.35); }} 60%, 100% {{ transform: rotate(405deg) scale(1); }} }}
  {REDUCED}
</style>
<rect x="0" y="13" width="{W}" height="2" rx="1" fill="url(#line)"/>
<rect class="comet" x="0" y="12" width="200" height="4" rx="2" fill="url(#comet)"/>
<rect class="gem" x="{W / 2 - 6}" y="8" width="12" height="12" rx="2" fill="url(#gem)" transform="rotate(45 {W / 2} 14)"/>
</svg>
"""


# --------------------------------------------------------------------------
# "Now building" terminal panel
# --------------------------------------------------------------------------
def now_panel(theme: str) -> str:
    t = THEMES[theme]
    W = 1000
    row0, step = 164, 38
    H = row0 + step * len(NOW_ROWS) + 46
    rows = []
    for i, (name, ver, summary, status, ckey, pulse) in enumerate(NOW_ROWS):
        y = row0 + i * step
        c = t[ckey]
        pw = 116
        pulse_svg = (f'<circle cx="42" cy="{y - 5}" r="9" class="ring" stroke="{c}"/>' if pulse else "")
        rows.append(
            f'<g class="row" style="animation-delay:{0.55 + i * 0.22:.2f}s">'
            f'{pulse_svg}<circle cx="42" cy="{y - 5}" r="5" fill="{c}"/>'
            f'<text x="64" y="{y}" class="name">{escape(name)}</text>'
            f'<text x="330" y="{y}" class="ver">{escape(ver)}</text>'
            f'<text x="448" y="{y}" class="sum">{escape(summary)}</text>'
            f'<rect x="{W - 40 - pw}" y="{y - 18}" width="{pw}" height="25" rx="12.5" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".6"/>'
            f'<text x="{W - 40 - pw / 2}" y="{y - 1}" class="st" fill="{c}" text-anchor="middle">{escape(status)}</text>'
            f'</g>')
    last = row0 + step * len(NOW_ROWS) + 10
    return svg_open(W, H, "Now building — current projects") + f"""<style>
  .title {{ font: 500 13px {MONO}; fill: {t['muted']}; }}
  .cmd {{ font: 500 16px {MONO}; fill: {t['text']}; }}
  .ps {{ font: 700 16px {MONO}; fill: {t['green']}; }}
  .hd {{ font: 600 11.5px {MONO}; letter-spacing: 1.5px; fill: {t['muted']}; }}
  .name {{ font: 600 16px {MONO}; fill: {t['text']}; }}
  .ver {{ font: 500 14px {MONO}; fill: {t['accent']}; }}
  .sum {{ font: 400 15px {SANS}; fill: {t['muted']}; }}
  .st {{ font: 700 11.5px {MONO}; letter-spacing: 1px; }}
  .row {{ animation: rise .6s cubic-bezier(.2,.7,.2,1) both; }}
  .veil {{ transform: scaleX(0); transform-box: fill-box; transform-origin: right center; animation: unveil 1s steps(32) .15s both; }}
  .cursor {{ animation: blink 1.1s steps(1) infinite; }}
  .ring {{ fill: none; stroke-width: 1.5; transform-box: fill-box; transform-origin: center; animation: ring 2.2s ease-out infinite; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateX(-14px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes unveil {{ from {{ transform: scaleX(1); }} to {{ transform: scaleX(0); }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes ring {{ 0% {{ transform: scale(.5); opacity: 1; }} 100% {{ transform: scale(1.9); opacity: 0; }} }}
  {REDUCED}
  @media (prefers-reduced-motion: reduce) {{ .veil {{ display: none; }} }}
</style>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
<path d="M.5 14.5A14 14 0 0 1 14.5 .5H{W - 14.5}A14 14 0 0 1 {W - .5} 14.5V40.5H.5Z" fill="{t['panel']}"/>
<path d="M.5 40.5H{W - .5}" stroke="{t['border']}"/>
<circle cx="24" cy="20.5" r="6" fill="#ff5f57"/><circle cx="44" cy="20.5" r="6" fill="#febc2e"/><circle cx="64" cy="20.5" r="6" fill="#28c840"/>
<text x="{W / 2}" y="25" text-anchor="middle" class="title">kuco@infra: ~/projects</text>
<text x="32" y="80" class="ps">$</text>
<text x="52" y="80" class="cmd">projects --status --sort=updated</text>
<rect class="veil" x="50" y="60" width="340" height="28" fill="{t['bg']}"/>
<text x="64" y="118" class="hd">PROJECT</text><text x="330" y="118" class="hd">VERSION</text>
<text x="448" y="118" class="hd">WHAT</text><text x="{W - 98}" y="118" class="hd" text-anchor="middle">STATUS</text>
<path d="M32 130.5H{W - 32}" stroke="{t['border']}" stroke-dasharray="4 4"/>
{''.join(rows)}
<text x="32" y="{last}" class="ps">$</text>
<rect class="cursor" x="52" y="{last - 15}" width="10" height="19" fill="{t['text']}" fill-opacity=".8"/>
</svg>
"""


# --------------------------------------------------------------------------
# Repository cards
# --------------------------------------------------------------------------
def repo_card(slug: str, lang: str, tag: str, desc: str, theme: str) -> str:
    t = THEMES[theme]
    W, H = 440, 160
    lines = textwrap.wrap(desc, 60)[:3]
    desc_svg = "".join(f'<text x="22" y="{70 + i * 20}" class="d">{escape(l)}</text>' for i, l in enumerate(lines))
    tw = round(len(tag) * 7.4 + 22)
    return svg_open(W, H, f"{slug} — {desc}") + f"""<style>
  .n {{ font: 600 16.5px {SANS}; fill: {t['accent']}; }}
  .d {{ font: 400 13.2px {SANS}; fill: {t['muted']}; }}
  .l {{ font: 400 12.5px {SANS}; fill: {t['muted']}; }}
  .tg {{ font: 600 11px {MONO}; fill: {t['muted']}; }}
  .edge {{ animation: sweep 7s ease-in-out infinite; }}
  @keyframes sweep {{ 0% {{ transform: translateX(-200px); }} 60%, 100% {{ transform: translateX({W + 40}px); }} }}
  {REDUCED}
</style>
<defs>
  <linearGradient id="e" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['purple']}" stop-opacity="0"/></linearGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
<g clip-path="url(#c)"><rect class="edge" x="0" y="0" width="180" height="2.5" fill="url(#e)"/></g>
<path transform="translate(22 22)" d="{REPO_ICON}" fill="{t['muted']}"/>
<text x="46" y="35" class="n">{escape(slug)}</text>
<rect x="{W - 22 - tw}" y="20" width="{tw}" height="21" rx="10.5" fill="none" stroke="{t['border']}"/>
<text x="{W - 22 - tw / 2}" y="34.5" class="tg" text-anchor="middle">{escape(tag)}</text>
{desc_svg}
<circle cx="28" cy="{H - 24}" r="6" fill="{LANG_COLORS[lang]}" stroke="{t['muted']}" stroke-opacity=".5"/>
<text x="40" y="{H - 19.5}" class="l">{escape(lang)}</text>
</svg>
"""


# --------------------------------------------------------------------------
# Footer waves
# --------------------------------------------------------------------------
def wave_path(base: float, amp: float, period: int = 400, width: int = 2400, bottom: int = 170) -> str:
    half = period / 2
    d = f"M0 {base} Q{half / 2} {base - amp} {half} {base}"
    x = half
    while x < width:
        x += half
        d += f" T{x:g} {base}"
    return d + f" L{width} {bottom} L0 {bottom}Z"


def footer() -> str:
    W, H = 1200, 170
    return svg_open(W, H, "Build. Measure. Optimize. Repeat.") + f"""<style>
  .w {{ animation: flow 9s linear infinite; }}
  .w2 {{ animation-duration: 13s; animation-direction: reverse; }}
  .w3 {{ animation-duration: 6.5s; }}
  .motto {{ font: 800 21px {MONO}; letter-spacing: 4px; fill: #ffffff; }}
  @keyframes flow {{ to {{ transform: translateX(-400px); }} }}
  {REDUCED}
</style>
<path class="w w2" d="{wave_path(70, 22)}" fill="#39d0d8" fill-opacity=".5"/>
<path class="w" d="{wave_path(84, 26)}" fill="#a371f7" fill-opacity=".75"/>
<path class="w w3" d="{wave_path(100, 18)}" fill="#1f6feb"/>
<text x="{W / 2}" y="142" text-anchor="middle" class="motto">BUILD · MEASURE · OPTIMIZE · REPEAT</text>
</svg>
"""


def main() -> None:
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    out = {
        "header.svg": header(),
        "divider.svg": divider(),
        "footer.svg": footer(),
        "now-dark.svg": now_panel("dark"),
        "now-light.svg": now_panel("light"),
    }
    for slug, lang, tag, desc in REPO_CARDS:
        for theme in THEMES:
            out[f"cards/{slug}-{theme}.svg"] = repo_card(slug, lang, tag, desc, theme)
    for name, body in out.items():
        (ASSETS / name).write_text(body, encoding="utf-8", newline="\n")
        print(f"wrote assets/{name} ({len(body):,} bytes)")


if __name__ == "__main__":
    main()
