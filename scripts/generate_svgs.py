"""Generates the animated SVGs for this profile README.

Usage: python scripts/generate_svgs.py assets
"""
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BLUE, PURPLE, TEAL, PINK = "#70a5fd", "#bf91f3", "#38bdae", "#f78fb3"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Fira Code', 'JetBrains Mono', Consolas, 'Courier New', monospace"
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg.strip() + "\n")


# ---------------------------------------------------------------- header
def header():
    w, h = 1200, 300
    stars = []
    # deterministic "random" star field
    seed = 7
    for i in range(46):
        seed = (seed * 1103515245 + 12345) % 2**31
        x = 20 + seed % (w - 40)
        seed = (seed * 1103515245 + 12345) % 2**31
        y = 15 + seed % (h - 30)
        r = 0.8 + (i % 3) * 0.6
        dur = 2.5 + (i % 5) * 0.7
        delay = (i % 7) * 0.45
        stars.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" class="star" '
            f'style="animation-duration:{dur:.1f}s;animation-delay:{delay:.2f}s"/>'
        )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Hi, I'm Musab Khan. Full-stack developer building web, mobile and AI products.">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1117"/>
      <stop offset="1" stop-color="#1a1b27"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="0.35" stop-color="{PURPLE}"/>
      <stop offset="0.65" stop-color="{TEAL}"/>
      <stop offset="1" stop-color="{BLUE}"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="repeat">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="0.33" stop-color="{PURPLE}"/>
      <stop offset="0.66" stop-color="{TEAL}"/>
      <stop offset="1" stop-color="{BLUE}"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1200 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <filter id="blur" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1800" height="900"><feGaussianBlur stdDeviation="55"/></filter>
    <clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>
  </defs>
  <style>
    .blob {{ animation: drift 14s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
    .b2 {{ animation-duration: 18s; animation-delay: -6s; }}
    .b3 {{ animation-duration: 11s; animation-delay: -3s; }}
    @keyframes drift {{
      0%   {{ transform: translate(0, 0) scale(1); }}
      50%  {{ transform: translate(120px, 30px) scale(1.15); }}
      100% {{ transform: translate(-80px, -25px) scale(0.95); }}
    }}
    .star {{ opacity: 0.15; animation: twinkle 3s ease-in-out infinite; }}
    @keyframes twinkle {{ 0%, 100% {{ opacity: 0.12; }} 50% {{ opacity: 0.85; }} }}
    .rise {{ opacity: 0; animation: rise 0.9s cubic-bezier(.2,.7,.2,1) forwards; }}
    .d1 {{ animation-delay: 0.15s; }} .d2 {{ animation-delay: 0.55s; }} .d3 {{ animation-delay: 0.9s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .wave {{ transform-box: fill-box; transform-origin: 70% 85%; animation: wave 2.4s ease-in-out 1.2s infinite; }}
    @keyframes wave {{
      0%, 60%, 100% {{ transform: rotate(0deg); }}
      10% {{ transform: rotate(16deg); }} 20% {{ transform: rotate(-8deg); }}
      30% {{ transform: rotate(16deg); }} 40% {{ transform: rotate(-4deg); }} 50% {{ transform: rotate(10deg); }}
    }}
    .scan {{ animation: scan 6s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateX(-300px); }} to {{ transform: translateX(1500px); }} }}
    .title {{ font: 800 64px {FONT}; letter-spacing: -1px; }}
    .hi {{ font: 600 26px {FONT}; fill: #c9d1d9; }}
    .sub {{ font: 500 22px {FONT}; fill: #8b949e; }}
    .pill {{ font: 600 15px {MONO}; fill: {TEAL}; }}
    {REDUCED}
  </style>
  <g clip-path="url(#card)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <g filter="url(#blur)" opacity="0.55">
      <circle class="blob" cx="180" cy="90" r="150" fill="{BLUE}"/>
      <circle class="blob b2" cx="980" cy="210" r="170" fill="{PURPLE}"/>
      <circle class="blob b3" cx="620" cy="300" r="130" fill="{TEAL}"/>
    </g>
    {''.join(stars)}
    <g transform="skewX(-20)"><rect class="scan" x="0" y="-20" width="140" height="{h + 40}" fill="#ffffff" opacity="0.04"/></g>
  </g>
  <g text-anchor="middle">
    <g class="rise d1"><text class="hi" x="600" y="92">Hi there, I'm</text></g>
    <g class="rise d2"><text class="title" x="600" y="168" fill="url(#name)">Musab Khan</text></g>
    <g class="rise d3">
      <text class="sub" x="600" y="214">Full-Stack Developer · Web · Mobile · AI Agents</text>
      <rect x="455" y="236" width="290" height="32" rx="16" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-opacity="0.5"/>
      <text class="pill" x="600" y="257">B.E. IT · MHSSCE Mumbai</text>
    </g>
  </g>
  <g class="rise d2"><text x="828" y="160" font-size="52" class="wave">👋</text></g>
  <rect width="{w - 2}" height="{h - 2}" x="1" y="1" rx="21" fill="none" stroke="url(#shine)" stroke-opacity="0.35" stroke-width="2"/>
</svg>
"""


# ---------------------------------------------------------------- typing
def typing():
    phrases = [
        "Building full-stack apps with React, Node & Spring Boot",
        "Shipping AI agents that search, reason and cite",
        "Making Flutter & Android apps people enjoy",
        "Turning hackathon ideas into real products",
        "Always a learner. Currently: LLM apps & agent security",
    ]
    w, h = 900, 56
    size = 22
    char_w = size * 0.6  # monospace advance
    slot = 5.0  # seconds per phrase
    total = slot * len(phrases)
    type_s, hold_s, del_s = 2.0, 2.2, 0.6

    def pct(t):
        return f"{100 * t / total:.3f}%"

    styles, groups = [], []
    for i, text in enumerate(phrases):
        n = len(text)
        width = n * char_w
        x0 = (w - width) / 2
        styles.append(f"""
    @keyframes t{i} {{
      0% {{ transform: scaleX(0); animation-timing-function: steps({n}, end); }}
      {pct(type_s)} {{ transform: scaleX(1); }}
      {pct(type_s + hold_s)} {{ transform: scaleX(1); animation-timing-function: steps({n}, end); }}
      {pct(type_s + hold_s + del_s)} {{ transform: scaleX(0); }}
      100% {{ transform: scaleX(0); }}
    }}
    @keyframes c{i} {{
      0% {{ transform: translateX(0); opacity: 1; animation-timing-function: steps({n}, end); }}
      {pct(type_s)} {{ transform: translateX({width:.1f}px); opacity: 1; }}
      {pct(type_s + hold_s)} {{ transform: translateX({width:.1f}px); opacity: 1; animation-timing-function: steps({n}, end); }}
      {pct(type_s + hold_s + del_s)} {{ transform: translateX(0); opacity: 1; }}
      {pct(slot - 0.01)} {{ transform: translateX(0); opacity: 1; }}
      {pct(slot)} {{ opacity: 0; }}
      100% {{ opacity: 0; }}
    }}
    .m{i} {{ animation: t{i} {total}s {i * slot}s infinite; }}
    .k{i} {{ animation: c{i} {total}s {i * slot}s infinite; }}""")
        groups.append(f"""
  <clipPath id="clip{i}"><rect class="m{i}" x="{x0:.1f}" y="0" width="{width + 2:.1f}" height="{h}" style="transform-origin:{x0:.1f}px 0;transform:scaleX(0)"/></clipPath>
  <text x="{x0:.1f}" y="36" class="line" textLength="{width:.1f}" lengthAdjust="spacingAndGlyphs" clip-path="url(#clip{i})">{escape(text)}</text>
  <g class="k{i}" style="opacity:0"><rect x="{x0 + 1:.1f}" y="14" width="3" height="28" rx="1" fill="{TEAL}" class="blink"/></g>""")

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(' / '.join(phrases))}">
  <defs>
    <linearGradient id="txt" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}"/><stop offset="0.5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{TEAL}"/>
    </linearGradient>
  </defs>
  <style>
    .line {{ font: 600 {size}px {MONO}; fill: url(#txt); }}
    .blink {{ animation: blink 0.9s step-end infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    {''.join(styles)}
    {REDUCED}
  </style>
  {''.join(groups)}
</svg>
"""


# ---------------------------------------------------------------- divider
def divider():
    w, h = 1200, 24
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="presentation">
  <defs>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset="0.2" stop-color="{BLUE}" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="{PURPLE}" stop-opacity="0.7"/>
      <stop offset="0.8" stop-color="{TEAL}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="spark"><stop offset="0" stop-color="#fff"/><stop offset="0.4" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
  </defs>
  <style>
    .spark {{ animation: travel 4.5s cubic-bezier(.45,0,.55,1) infinite; }}
    @keyframes travel {{ 0% {{ transform: translateX(80px); opacity: 0; }} 10%, 90% {{ opacity: 1; }} 100% {{ transform: translateX(1120px); opacity: 0; }} }}
    {REDUCED}
  </style>
  <rect x="0" y="11" width="{w}" height="2" rx="1" fill="url(#line)"/>
  <ellipse class="spark" cx="0" cy="12" rx="38" ry="5" fill="url(#spark)"/>
</svg>
"""


# ---------------------------------------------------------------- footer wave
def footer():
    w, h = 1200, 150

    def wave(amp, y, length):
        # smooth repeating wave twice as wide as the card so it can slide
        d = [f"M0 {y}"]
        x = 0
        up = True
        while x < w * 2:
            cy = y - amp if up else y + amp
            d.append(f"Q{x + length / 4} {cy} {x + length / 2} {y}")
            x += length / 2
            up = not up
        d.append(f"L{w * 2} {h} L0 {h} Z")
        return " ".join(d)

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Thanks for visiting!">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
    <linearGradient id="g2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>
    <clipPath id="c"><rect width="{w}" height="{h}" rx="0"/></clipPath>
  </defs>
  <style>
    .w1 {{ animation: slide 9s linear infinite; }}
    .w2 {{ animation: slide 14s linear infinite reverse; }}
    .w3 {{ animation: slide 6s linear infinite; }}
    @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-600px); }} }}
    .thanks {{ font: 700 26px {FONT}; fill: #ffffff; }}
    .fade {{ opacity: 0; animation: fade 1.2s ease 0.4s forwards; }}
    @keyframes fade {{ to {{ opacity: 1; }} }}
    {REDUCED}
  </style>
  <g clip-path="url(#c)">
    <path class="w2" d="{wave(10, 70, 600)}" fill="url(#g2)" opacity="0.35"/>
    <path class="w1" d="{wave(14, 85, 600)}" fill="url(#g1)" opacity="0.55"/>
    <path class="w3" d="{wave(8, 100, 600)}" fill="url(#g1)" opacity="0.9"/>
  </g>
  <text class="thanks fade" x="600" y="132" text-anchor="middle">Thanks for stopping by ✨</text>
</svg>
"""


write("header.svg", header())
write("typing.svg", typing())
write("divider.svg", divider())
write("footer.svg", footer())
print("wrote", sorted(os.listdir(OUT)))
