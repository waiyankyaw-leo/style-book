"""Draw the animated README banner (assets/readme/banner.svg) in Style Book's own world.

Swatches come from each brand's DESIGN.md, so the banner stays true to the files.
Run: python tools/make_banner.py
"""
import base64, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/readme/banner.svg"
W, H, CYCLE = 1500, 500, 10.0          # canvas and loop length in seconds
INK, TISSUE, ENV, KRAFT, TAPE, NOTCH = "#1d1a16", "#f6ecd6", "#efe4cb", "#c9a877", "#f2d35b", "#b3291f"
EASE = "cubic-bezier(.16,1,.3,1)"

def font(path):
    return base64.b64encode((ROOT / path).read_bytes()).decode()

def color(slug, key):
    m = re.search(rf'^\s+{re.escape(key)}:\s*"(#[0-9a-fA-F]{{6}})', (ROOT / f"designs/{slug}/DESIGN.md").read_text(encoding="utf-8"), re.M)
    return m.group(1)

# brand swatches: the colours that make each style recognisable
BRANDS = [
    ("binance", ["primary", "canvas", "buy", "sell"]),
    ("nike", ["primary", "text-secondary", "badge", "brand-orange"]),
    ("charleskeith", ["primary", "secondary", "tile", "sale-discount"]),
    ("tiktok", ["primary", "text", "secondary", "canvas"]),
]

keys, n = [], [0]
def anim(frames):
    """frames: list of (seconds, css) -> animation name with a keyframe block covering one cycle."""
    n[0] += 1
    name = f"a{n[0]}"
    body = "".join(f"{100 * t / CYCLE:.2f}%{{{css}}}" for t, css in frames)
    keys.append(f"@keyframes {name}{{{body}}}")
    return f"animation:{name} {CYCLE}s {EASE} infinite"

def enter(t0, dur, hidden, shown="opacity:1;transform:none", out=9.3):
    # hidden before t0, eases in, holds, fades out before the loop restarts
    return anim([(0, hidden), (t0, hidden), (t0 + dur, shown), (out, shown), (out + .5, "opacity:0;" + shown.split(";", 1)[-1]), (CYCLE, "opacity:0")])

def pinked(x, y, w, h, fill, step=6):
    # a swatch with a pinking-shear bottom edge, as on the site
    pts = [f"{x},{y}", f"{x + w},{y}", f"{x + w},{y + h}"]
    k = int(w // step)
    for i in range(k, -1, -1):
        px = x + i * w / k
        pts.append(f"{px:.1f},{y + h + (4 if i % 2 else 0)}")
    stroke = f" stroke='{INK}' stroke-width='1.5'" if fill.lower() in ("#ffffff", "#f6ecd6", "#ececec") else ""
    return f"<polygon points='{' '.join(pts)}' fill='{fill}'{stroke}/>"

parts = []

# 1. kraft counter with a faint dot weave
parts.append(f"<rect width='{W}' height='{H}' fill='{KRAFT}'/><rect width='{W}' height='{H}' fill='url(#weave)'/>")

# 2. the tape measure along the top, sliding slowly forever
ticks = "".join(
    f"<line x1='{x}' y1='0' x2='{x}' y2='{18 if x % 75 == 0 else 9}' stroke='{INK}' stroke-width='2'/>"
    + (f"<text x='{x + 4}' y='34' class='mono' font-size='11'>{(x // 75) * 10}</text>" if x % 75 == 0 else "")
    for x in range(0, W + 150, 15))
parts.append(f"<rect width='{W}' height='44' fill='{TAPE}'/><g style='{anim([(0, 'transform:translateX(0)'), (CYCLE, 'transform:translateX(-75px)')]).replace(EASE, 'linear')}'>{ticks}</g>"
             f"<line x1='0' y1='44' x2='{W}' y2='44' stroke='{INK}' stroke-width='2'/>")

# 3. the wordmark label, the headline and the typed line
parts.append(f"<g style='{enter(.2, .7, 'opacity:0;transform:translateY(-12px)')}'>"
             f"<rect x='80' y='86' width='232' height='48' fill='{INK}'/><text x='196' y='119' text-anchor='middle' class='wm'>STYLE BOOK</text></g>")
for i, line in enumerate(("Real design systems,", "cut from live websites.")):
    parts.append(f"<g style='{enter(.55 + i * .2, .9, 'opacity:0;transform:translateY(28px)')}'><text x='78' y='{210 + i * 66}' class='hd'>{line}</text></g>")
# typed line: a clip that widens in steps, like a typewriter
typed = "DESIGN.md files for AI agents. Free."
tw = len(typed) * 13.2
parts.append(f"<clipPath id='type'><rect x='80' y='300' height='40' width='{tw:.0f}' style='{anim([(0, 'width:0'), (1.6, 'width:0'), (3.4, f'width:{tw:.0f}px'), (CYCLE, f'width:{tw:.0f}px')]).replace(EASE, f'steps({len(typed)})')}'/></clipPath>"
             f"<g style='{enter(1.6, .01, 'opacity:0', 'opacity:1;transform:none')}'><text x='80' y='327' class='mono' font-size='22' clip-path='url(#type)'>{typed}</text></g>")
# the red cutting line, drawn across under the text
parts.append(f"<line x1='80' y1='372' x2='690' y2='372' stroke='{NOTCH}' stroke-width='2.5' stroke-dasharray='10 7' pathLength='1000' "
             f"style='{anim([(0, 'stroke-dashoffset:1000;opacity:1'), (2.4, 'stroke-dashoffset:1000;opacity:1'), (3.6, 'stroke-dashoffset:0;opacity:1'), (9.3, 'stroke-dashoffset:0;opacity:1'), (9.8, 'stroke-dashoffset:0;opacity:0'), (CYCLE, 'opacity:0')])}'/>"
             f"<text x='80' y='408' class='mono' font-size='14' fill='{INK}' style='{enter(3.2, .6, 'opacity:0')}'>CUT ALONG THE LINE  ·  4 PATTERNS ON THE RACK</text>")
# mask the dashed line so it appears to be drawn: use a reveal rect instead of dashoffset (dashes stay dashed)
parts[-1] = parts[-1].replace(" stroke-dasharray='10 7' pathLength='1000' ", " stroke-dasharray='10 7' clip-path='url(#cut)' ").replace(
    "stroke-dashoffset:1000;opacity:1", "opacity:1").replace("stroke-dashoffset:0;opacity:1", "opacity:1").replace("stroke-dashoffset:0;opacity:0", "opacity:0")
parts.insert(-1, f"<clipPath id='cut'><rect x='78' y='360' height='24' width='614' style='{anim([(0, 'width:0'), (2.4, 'width:0'), (3.6, 'width:614px'), (CYCLE, 'width:614px')])}'/></clipPath>")

# 4. the four pattern envelopes, fanned out on the right like a hand of cards
cw, ch = 180, 300
def name_lines(title):
    # names wider than the visible part of a fanned card wrap onto two lines
    words = title.replace('&', '&amp;').split(' ')
    lines = [title.replace('&', '&amp;')] if len(title) <= 9 else [' '.join(words[:-1]), words[-1]]
    return "".join(f"<text x='20' y='{76 + k * 28}' class='nm'>{l}</text>" for k, l in enumerate(lines))
for i, (slug, ckeys) in enumerate(BRANDS):
    meta = json.loads((ROOT / f"designs/{slug}/meta.json").read_text(encoding="utf-8"))
    cx, cy, rot = 800 + i * 168, 104 + (12 if i in (0, 3) else 0), (-4, -1.5, 1.5, 4)[i]
    sw = "".join(pinked(20 + j * 36, 146, 30, 44, color(slug, k)) for j, k in enumerate(ckeys))
    card = (f"<rect x='0' y='0' width='{cw}' height='{ch}' fill='{ENV}' stroke='{INK}' stroke-width='2'/>"
            f"<rect x='9' y='9' width='{cw - 18}' height='{ch - 18}' fill='none' stroke='{INK}' stroke-width='1.2' stroke-dasharray='5 4'/>"
            f"<text x='20' y='38' class='mono' font-size='12'>{meta['accession']}</text>"
            + name_lines(meta['title'])
            + f"<text x='20' y='{132 if ' ' in meta['title'] and len(meta['title']) > 9 else 106}' class='mono' font-size='9.5'>{meta['category'].upper().replace('&', '&amp;')}</text>"
            f"{sw}"
            f"<line x1='20' y1='214' x2='{cw - 20}' y2='214' stroke='{INK}' stroke-width='1.2'/>"
            f"<text x='20' y='242' class='mono' font-size='13'>DESIGN.md</text>"
            f"<polygon points='{cw - 30},230 {cw - 20},236 {cw - 30},242' fill='{NOTCH}'/>"
            f"<text x='20' y='272' class='mono' font-size='10.5' fill='#40392f'>{meta['scanned']}</text>")
    t0 = 1.0 + i * .28
    parts.append(f"<g transform='translate({cx} {cy}) rotate({rot} {cw / 2} {ch})'>"
                 f"<g style='{enter(t0, 1.0, 'opacity:0;transform:translateY(90px) rotate(6deg)')}'>"
                 f"<rect x='6' y='8' width='{cw}' height='{ch}' fill='{INK}' opacity='.18'/>{card}</g></g>")

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Style Book: real design systems, cut from live websites. DESIGN.md files for AI agents. Free.">
<title>Style Book</title>
<defs>
<pattern id="weave" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r=".9" fill="{INK}" opacity=".08"/></pattern>
<style>
@font-face{{font-family:A;font-weight:400 800;src:url(data:font/woff2;base64,{font("assets/fonts/archivo-latin.woff2")}) format("woff2")}}
@font-face{{font-family:C;font-weight:700;src:url(data:font/woff2;base64,{font("assets/fonts/courier-prime-700-latin.woff2")}) format("woff2")}}
text{{fill:{INK}}}
.hd{{font:800 60px A,system-ui,sans-serif;letter-spacing:-1.4px}}
.wm{{font:800 22px A,system-ui,sans-serif;letter-spacing:3.5px;fill:{TISSUE}}}
.nm{{font:800 27px A,system-ui,sans-serif;letter-spacing:-.3px}}
.mono{{font-family:C,"Courier New",monospace;font-weight:700}}
g,rect,line,text{{transform-box:fill-box;transform-origin:center}}
{''.join(keys)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
</defs>
{''.join(parts)}
</svg>
"""
OUT.write_text(svg, encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")
