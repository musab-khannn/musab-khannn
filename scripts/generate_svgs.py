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


# ---------------------------------------------------------------- project cards
GOLD, ORANGE = "#f5c451", "#f59e5b"

# Ranked by importance: the order here is the order on the profile.
PROJECTS = [
    dict(slug="pratyaksh", title="Pratyaksh", badge="🏆 Smart India Hackathon 2026", accent=GOLD,
         text="AI risk engine and independent verification layer for MP development-fund works: anomaly detection, geo-fenced citizen photo checks and inspector route planning.",
         tags=["React", "FastAPI", "scikit-learn", "PostgreSQL"]),
    dict(slug="mplads-ai", title="MPLADS AI", badge="🏆 Smart India Hackathon 2026", accent=ORANGE,
         text="Project-lifecycle intelligence for the MPLADS scheme: an interactive 543-constituency map, LLM-written findings in under a second and an Expo mobile app.",
         tags=["React", "TypeScript", "FastAPI", "Expo", "Groq"]),
    dict(slug="ai-builds-my-website", title="AI Builds My Website", badge="✨ Generative AI", accent=PINK,
         text="Turns a business's links, files and Google listing into a website with Gemini. A FactGuard flags any claim it can't back with a real fact, so it never invents details.",
         tags=["Laravel", "MySQL", "Gemini"]),
    dict(slug="agent-passport", title="AgentPassport", badge="🛡️ AI agent security", accent=PURPLE,
         text="Identity, least-privilege permissions and a tamper-evident audit trail for AI agents. Watch it block unauthorized tool calls live, mid-conversation.",
         tags=["React 19", "Vite", "OpenAI tool calling"]),
    dict(slug="ai-web-agent", title="AI Web Agent", badge="🤖 Autonomous agent", accent=BLUE,
         text="A ReAct research agent that plans, searches, reads and cross-checks the web, then answers with citations while every thought streams into a live log.",
         tags=["Next.js", "TypeScript", "Supabase", "OpenRouter"]),
    dict(slug="udyam-saathi", title="Udyam Saathi", badge="🌾 Social impact", accent=TEAL,
         text="AI business advisor for rural micro-entrepreneurs in India: assesses the idea, works out loans and repayments, and explains it all in English, Hindi, Marathi or Urdu.",
         tags=["Node.js", "Groq LLM", "i18n"]),
    dict(slug="bmbp", title="BMBP: Bulk Message Broadcast", badge="🎓 Final-year project", accent=BLUE,
         text="Personalised bulk email and SMS from a CSV, using an Android phone over ADB as a free SMS gateway instead of a paid API.",
         tags=["PHP", "MySQL", "Python", "ADB"]),
    dict(slug="mindsparks", title="MindSparks", badge="💙 Accessibility", accent=PINK,
         text="Adaptive brain-training games for seniors, built from their own family photos, in English, Hindi and Marathi with speech in and out.",
         tags=["React", "Express", "Web Speech"]),
]


def wrap(text, width):
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line]


def project_card(rank, p):
    w, h = 600, 236
    a = p["accent"]
    lines = wrap(p["text"], 66)
    assert len(lines) <= 3, (p["title"], lines)
    text = "".join(f'<text class="txt" x="28" y="{122 + i * 22}">{escape(l)}</text>' for i, l in enumerate(lines))
    chips, x = [], 28
    for tag in p["tags"]:
        cw = len(tag) * 7.4 + 22
        chips.append(f'<rect x="{x}" y="190" width="{cw:.1f}" height="26" rx="13" fill="{a}" fill-opacity="0.12" stroke="{a}" stroke-opacity="0.45"/>'
                     f'<text class="chip" x="{x + cw / 2:.1f}" y="207" text-anchor="middle">{escape(tag)}</text>')
        x += cw + 8
    badge_w = len(p["badge"]) * 7.6 + 26
    delay = 0.12 * rank
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(p['title'])}: {escape(p['text'])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#161b2e"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}" stop-opacity="0.9"/><stop offset="0.5" stop-color="{a}" stop-opacity="0.15"/><stop offset="1" stop-color="{a}" stop-opacity="0.6"/></linearGradient>
    <filter id="blur" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1000" height="640"><feGaussianBlur stdDeviation="40"/></filter>
    <clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  </defs>
  <style>
    .glow {{ animation: drift 12s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
    @keyframes drift {{ from {{ transform: translate(0, 0) scale(1); }} to {{ transform: translate(-90px, 30px) scale(1.2); }} }}
    .scan {{ animation: scan 7s linear {delay + 1:.2f}s infinite; transform: translateX(-200px); }}
    @keyframes scan {{ from {{ transform: translateX(-200px); }} to {{ transform: translateX(900px); }} }}
    .rise {{ opacity: 0; animation: rise 0.8s cubic-bezier(.2,.7,.2,1) {delay:.2f}s forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .rank {{ font: 800 76px {FONT}; fill: {a}; fill-opacity: 0.13; }}
    .badge {{ font: 700 13px {FONT}; fill: {a}; }}
    .title {{ font: 800 27px {FONT}; fill: #f0f6fc; letter-spacing: -0.3px; }}
    .txt {{ font: 400 15px {FONT}; fill: #9da7b3; }}
    .chip {{ font: 600 12px {MONO}; fill: #e6edf3; }}
    .go {{ font: 700 14px {FONT}; fill: {a}; }}
    {REDUCED}
  </style>
  <g clip-path="url(#card)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <circle class="glow" cx="520" cy="40" r="110" fill="{a}" opacity="0.22" filter="url(#blur)"/>
    <g transform="skewX(-20)"><rect class="scan" x="0" y="-20" width="90" height="{h + 40}" fill="#ffffff" opacity="0.035"/></g>
    <text class="rank" x="{w - 24}" y="84" text-anchor="end">{rank:02d}</text>
  </g>
  <g class="rise">
    <rect x="28" y="24" width="{badge_w:.1f}" height="28" rx="14" fill="{a}" fill-opacity="0.12" stroke="{a}" stroke-opacity="0.5"/>
    <text class="badge" x="{28 + badge_w / 2:.1f}" y="43" text-anchor="middle">{escape(p['badge'])}</text>
    <text class="title" x="28" y="92">{escape(p['title'])}</text>
    {text}
    {''.join(chips)}
    <text class="go" x="{w - 28}" y="208" text-anchor="end">View repo →</text>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="none" stroke="url(#edge)" stroke-width="1.5"/>
</svg>
"""


write("header.svg", header())
write("typing.svg", typing())
write("divider.svg", divider())
write("footer.svg", footer())
os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)
for rank, project in enumerate(PROJECTS, 1):
    write(os.path.join("projects", project["slug"] + ".svg"), project_card(rank, project))
print("wrote", sorted(os.listdir(OUT)))
