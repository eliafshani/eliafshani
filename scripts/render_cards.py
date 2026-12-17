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

# ---------- hero ----------
def hero():
    w, h = 960, 300
    chips = ["Founder & CEO, FlowState", "Harvard CS50x", "Los Angeles, CA"]
    cx, chip_svg = 56, ""
    for i, c in enumerate(chips):
        cw = len(c) * 7.6 + 36
        chip_svg += (f'<g {anim("rise", 1.0 + i*0.12, .6)}><rect x="{cx}" y="222" width="{cw:.0f}" height="34" rx="17" '
                     f'fill="{WHITE}" stroke="{LINE}"/>'
                     f'<text x="{cx+cw/2:.0f}" y="244" text-anchor="middle" font-size="14" fill="{INK}">{c.replace("&","&amp;")}</text></g>')
        cx += cw + 12
    body = f"""
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="{PAPER}" stroke="{LINE}"/>
<g {anim("rise",0.1)}><text x="52" y="150" font-size="112" fill="{INK}"><tspan font-weight="600" letter-spacing="-6">Eli</tspan><tspan dx="22" font-style="italic" letter-spacing="-3" style="font-family:{SERIF}">Afshani</tspan><tspan fill="{BLUE}" font-weight="700">.</tspan></text></g>
<g {anim("rise",0.6,.6)}><text x="56" y="194" font-size="18" fill="{TEXT}">Founder of <tspan fill="{BLUE}">FlowState</tspan>, an AI study platform I'm rolling out to schools.</text></g>
{chip_svg}
<g {anim("pop",0.4)} class="fb"><svg x="{w-138}" y="38" width="90" height="44" viewBox="171 402 912 450"><path fill="#084fcb" fill-rule="evenodd" d="{LOGO}"/></svg></g>
"""
    write("hero.svg", "Eli Afshani. Founder of FlowState, an AI study platform. Student builder in Los Angeles.", w, h, body)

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
