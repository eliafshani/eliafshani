"""Draws the animated SVG cards for the GitHub profile README.
STATIC=1 python3 scripts/render_cards.py  -> final frame, no animation (for screenshots)."""
import math, os, pathlib

STATIC = os.environ.get("STATIC") == "1"
OUT = pathlib.Path(__file__).resolve().parent.parent / "cards"
OUT.mkdir(exist_ok=True)

# Same palette as eliafshani.com: paper, ink, blue.
PAPER, WHITE, INK, BLUE = "#f7f7f5", "#ffffff", "#111111", "#315cff"
LINE, MUTED, TEXT = "#e4e4e0", "#6b6c70", "#46474a"
SERIF = "'Instrument Serif','Iowan Old Style',Georgia,'Times New Roman',serif"
LOGO = "M346 403H749L703 495H432L401 568H667L623 661H363L330 741H590L540 851H171ZM787 403H882L1083 851H965L929 763H726L685 851H571ZM831 536L767 668H889Z"
FONT = "ui-sans-serif,-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

BASE_CSS = f"""
text{{font-family:{FONT}}}
@keyframes rise{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
@keyframes swing{{0%{{opacity:0;transform:translateY(34px) rotate(-3deg)}}60%{{opacity:1;transform:translateY(-5px) rotate(.6deg)}}100%{{opacity:1;transform:none}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.85)}}to{{opacity:1;transform:none}}}}
@keyframes flow{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:-24}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes nudge{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(3px,-3px)}}}}
.fb{{transform-box:fill-box;transform-origin:center}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""

def svg(w, h, body, extra_css=""):
    css = "" if STATIC else BASE_CSS + extra_css
    if STATIC:
        css = f"text{{font-family:{FONT}}}.fb{{transform-box:fill-box;transform-origin:center}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{{label}}"><style>{css}</style>{body}</svg>')

def anim(cls, delay, dur=0.7, ease="cubic-bezier(.16,1,.3,1)"):
    if STATIC:
        return ""
    return f'style="animation:{cls} {dur}s {ease} {delay}s both"'

def write(name, label, w, h, body, css=""):
    (OUT / name).write_text(svg(w, h, body, css).replace("{label}", label))

# ---------- floating assets (same objects as the site hero) ----------
def floating(x, y, rot, delay, dur, inner):
    drift = "" if STATIC else f'style="animation:drift {dur}s cubic-bezier(.77,0,.175,1) {-delay*3:.1f}s infinite alternate" '
    return (f'<g transform="translate({x} {y})"><g {anim("enter", delay, .9, "cubic-bezier(.23,1,.32,1)")} class="fb">'
            f'<g {drift}class="fb"><g transform="rotate({rot})">{inner}</g></g></g></g>')

def planner():
    rows = ""
    for i in range(3):
        y = 46 + i * 30
        tick = ""
        if i < 2:
            draw = "" if STATIC else f'style="animation:tick 4s ease {i*.5}s infinite both"'
            tick = f'<path d="M22.5 {y+11} l3 3 l6 -6.5" pathLength="1" stroke-dasharray="1" fill="none" stroke="#3463ff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" {draw}/>'
        rows += (f'<rect x="12" y="{y}" width="146" height="23" rx="7" fill="#fff" fill-opacity=".18"/>'
                 f'<circle cx="27" cy="{y+11.5}" r="8.5" fill="#fff"/>{tick}'
                 f'<rect x="45" y="{y+9}" width="{96 if i < 2 else 66}" height="5" rx="2.5" fill="#fff" fill-opacity=".67"/>')
    return f"""<defs><linearGradient id="pl" x2="1" y2="1"><stop stop-color="#78bcff"/><stop offset=".8" stop-color="#2355ed"/></linearGradient></defs>
<rect y="6" width="170" height="144" rx="18" fill="#143bba"/><rect width="170" height="144" rx="18" fill="url(#pl)"/>
<text x="16" y="31" font-size="19" font-weight="700" letter-spacing="-.8" fill="#fff">FlowState</text>
<text x="142" y="32" font-size="19" fill="#fff">&#10022;</text>{rows}"""

def icon():
    def bar(x, y, w, h, c, d):
        st = "" if STATIC else f'style="transform-box:fill-box;transform-origin:left;animation:bar 3.6s cubic-bezier(.77,0,.175,1) {d}s infinite both"'
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)/2}" fill="{c}" {st}/>'
    return ('<rect x="5" y="9" width="112" height="112" rx="28" fill="#aab2cc"/>'
            '<rect width="112" height="112" rx="28" fill="#fff" stroke="#e2e5ef"/>'
            '<rect x="22" y="20" width="16" height="72" rx="8" fill="#19204b"/>'
            + bar(44, 20, 47, 16, "#3755ee", 0) + bar(44, 48, 37, 16, "#f6ac25", .2) + bar(44, 76, 47, 16, "#3755ee", .4))

def orb():
    frames = []
    for k in range(7):
        t = 2 * math.pi * (k % 6) / 6
        pts = []
        for i in range(36):
            a = 2 * math.pi * i / 36
            r = 74 + 6 * math.sin(3 * a + t) + 4 * math.cos(5 * a - t)
            pts.append(f"{r*math.cos(a):.1f} {r*math.sin(a):.1f}")
        frames.append("M" + "L".join(pts) + "Z")
    morph = "" if STATIC else f'<animate attributeName="d" dur="7s" repeatCount="indefinite" values="{";".join(frames)}"/>'
    spin = "" if STATIC else '<animateTransform attributeName="patternTransform" type="rotate" from="0" to="360" dur="40s" repeatCount="indefinite"/>'
    return f"""<defs><pattern id="dots" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r="1.5" fill="#181c24"/>{spin}</pattern>
<radialGradient id="sh" cx=".35" cy=".3" r=".8"><stop stop-color="#f7f7f5" stop-opacity=".85"/><stop offset=".55" stop-color="#f7f7f5" stop-opacity=".25"/><stop offset="1" stop-color="#181c24" stop-opacity=".45"/></radialGradient>
<clipPath id="blob"><path d="{frames[0]}">{morph}</path></clipPath></defs>
<g clip-path="url(#blob)"><rect x="-90" y="-90" width="180" height="180" fill="url(#dots)"/><rect x="-90" y="-90" width="180" height="180" fill="url(#sh)"/></g>"""

def house():
    def glow(d):
        return "" if STATIC else f'style="animation:glow 4.5s ease-in-out {d}s infinite both"'
    return f"""<path d="M0 100 L95 55 L190 100 L95 147 Z" fill="#e9e1d4"/><path d="M0 100 L95 147 V160 L0 113 Z" fill="#c4bdb2"/><path d="M190 100 L95 147 V160 L190 113 Z" fill="#aea597"/>
<path d="M92 130 L136 108 L165 122 L121 144 Z" fill="#65cbdc" {glow(.6)}/>
<path d="M35 42 L95 72 V126 L35 96 Z" fill="#e4ded2"/><path d="M95 72 L155 42 V96 L95 126 Z" fill="#cfc7b9"/>
<path d="M27 40 L95 6 L163 40 L95 75 Z" fill="#fdfbf6" stroke="#d8d0c2"/>
<path d="M45 57 L85 77 V110 L45 90 Z" fill="#303842"/><path d="M45 57 L85 77 V110 L45 90 Z" fill="#ffae51" {glow(0)}/>
<path d="M105 77 L145 57 V90 L105 110 Z" fill="#303842"/><path d="M105 77 L145 57 V90 L105 110 Z" fill="#ffae51" {glow(.35)}/>"""

ASSET_CSS = """
@keyframes enter{from{opacity:0;transform:translateY(26px) scale(.95)}to{opacity:1;transform:none}}
@keyframes drift{from{transform:translateY(-8px) rotate(-1.5deg)}to{transform:translateY(10px) rotate(3deg)}}
@keyframes tick{0%,8%{stroke-dashoffset:1}28%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}
@keyframes bar{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.62)}}
@keyframes glow{0%,100%{opacity:.08}50%{opacity:.95}}
"""

# ---------- hero ----------
def hero():
    w, h = 960, 500
    body = f"""
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="{PAPER}" stroke="{LINE}"/>
<g {anim("rise",0.05)}><svg x="{w/2-37}" y="34" width="74" height="37" viewBox="171 402 912 450"><path fill="#084fcb" fill-rule="evenodd" d="{LOGO}"/></svg></g>
{floating(42, 48, -6, .35, 6.5, house())}
{floating(752, 56, 11, .48, 5.6, planner())}
{floating(108, 344, -13, .61, 6.0, icon())}
{floating(820, 392, 0, .74, 7.0, orb())}
<g {anim("rise",0.12)}><text x="{w/2}" y="270" text-anchor="middle" font-size="128" fill="{INK}"><tspan font-weight="600" letter-spacing="-7">Eli</tspan><tspan dx="24" font-style="italic" letter-spacing="-3" style="font-family:{SERIF}">Afshani</tspan><tspan fill="{BLUE}" font-weight="700">.</tspan></text></g>
<g {anim("rise",0.3,.6)}><text x="{w/2}" y="326" text-anchor="middle" font-size="21" fill="{TEXT}">Founder of <tspan fill="{BLUE}">FlowState</tspan>, an AI study platform</text><text x="{w/2}" y="356" text-anchor="middle" font-size="21" fill="{TEXT}">I'm rolling out to schools.</text></g>
<g {anim("rise",0.45,.6)}><rect x="{w/2-91}" y="392" width="182" height="48" rx="24" fill="{INK}"/><text x="{w/2}" y="422" text-anchor="middle" font-size="16" font-weight="500" fill="#fff">See my work &#160;&#8595;</text></g>
"""
    write("hero.svg", "Eli Afshani. Founder of FlowState, an AI study platform. Student builder in Los Angeles.", w, h, body, ASSET_CSS)

# ---------- hub ----------
def hub():
    w, h = 960, 380
    cx, cy = w / 2, h / 2
    pts = [("FlowState", cx, cy - 135), ("Ensemble", cx + 310, cy + 10),
           ("Jarvis", cx, cy + 135), ("Afshani Home", cx - 310, cy + 10)]
    parts = [f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="{PAPER}" stroke="{LINE}"/>',
             f'<text x="40" y="52" font-size="13" letter-spacing="3" fill="{MUTED}">WHAT I RUN</text>']
    for i, (name, x, y) in enumerate(pts):
        d = 0.9 + i * 0.1
        line = (f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{BLUE}" stroke-opacity=".28" stroke-width="1.5" pathLength="1" '
                + ('' if STATIC else f'stroke-dasharray="1" style="animation:draw .8s ease {d}s both" ') + '/>')
        flow = ('' if STATIC else
                f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{BLUE}" stroke-width="2" stroke-linecap="round" '
                f'stroke-dasharray="3 21" style="animation:flow 1.6s linear {d+0.9}s infinite both;opacity:.9"/>')
        parts.append(line + flow)
    for i, (name, x, y) in enumerate(pts):
        d = 1.3 + i * 0.1
        pw = len(name) * 9.5 + 40
        parts.append(f'<g {anim("pop", d, .5)} class="fb"><rect x="{x-pw/2:.0f}" y="{y-20:.0f}" width="{pw:.0f}" height="40" rx="12" fill="{WHITE}" stroke="{LINE}"/>'
                     f'<text x="{x:.0f}" y="{y+6:.0f}" text-anchor="middle" font-size="16" font-weight="600" fill="{INK}">{name}</text></g>')
    parts.append(f'<g {anim("pop", 0.6, .5)} class="fb"><rect x="{cx-52}" y="{cy-24}" width="104" height="48" rx="24" fill="{INK}"/>'
                 f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-size="19" font-weight="900" letter-spacing="-.5" fill="{WHITE}">Eli</text></g>')
    write("hub.svg", "Eli connects to four things he builds: FlowState, Ensemble, Jarvis and Afshani Home.", w, h, "".join(parts))

# ---------- tiles ----------
def tile(name, kicker, big, label, delay):
    w, h = 310, 210
    if isinstance(big, int):
        if STATIC:
            number = f'<text x="28" y="128" font-size="84" font-weight="600" letter-spacing="-4" fill="{INK}">{big}</text>'
        else:
            number = ""
            for k in range(big + 1):
                begin = f"{delay+0.5+k*0.14:.2f}s"
                last = k == big
                number += (f'<text x="28" y="128" font-size="84" font-weight="600" letter-spacing="-4" fill="{INK}" opacity="0">'
                           f'<set attributeName="opacity" to="1" begin="{begin}" '
                           + ('fill="freeze"' if last else 'dur="0.14s"') + '/>' + str(k) + '</text>')
    else:
        number = f'<text x="28" y="116" font-size="64" font-style="italic" letter-spacing="-1.5" fill="{INK}" style="font-family:{SERIF}">{big}</text>'
    ring = '' if STATIC else (f'<circle cx="{w-34}" cy="34" r="6" fill="none" stroke="{BLUE}" stroke-width="2" '
                              f'style="transform-box:fill-box;transform-origin:center;animation:pop 1.8s ease-out {delay+0.8}s infinite both"/>')
    body = f"""
<g {anim("swing", delay, .9)} class="fb">
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="{WHITE}" stroke="{LINE}"/>
<text x="28" y="44" font-size="12" letter-spacing="3" fill="{MUTED}">{kicker}</text>
{number}
<text x="28" y="164" font-size="16" fill="{TEXT}">{label}</text>
<circle cx="{w-34}" cy="34" r="5" fill="{BLUE}"/>{ring}
<g style="{'' if STATIC else 'animation:nudge 2.4s ease-in-out infinite'}"><path d="M{w-52} {h-34} L{w-30} {h-56} M{w-46} {h-56} H{w-30} V{h-40}" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
</g>"""
    write(name, f"{kicker}: {big} {label}", w, h, body)

def main():
    hero(); hub()
    tile("tile-apps.svg", "APPS", 3, "apps I build for myself", 1.6)
    tile("tile-credentials.svg", "CREDENTIALS", 5, "certificates and milestones", 1.75)
    tile("tile-writing.svg", "WRITING", "Notes", "on what I build and learn", 1.9)

main()
