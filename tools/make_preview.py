"""Generate preview.html / preview-dark.html from the tokens in DESIGN.md.
Usage: python -I make_preview.py DESIGN.md outdir
Every number and color on the pages is read from the DESIGN.md data block.
"""
import sys, html, yaml, pathlib, json, importlib.util

src, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
_mp = outdir / "meta.json"
META = json.loads(_mp.read_text(encoding="utf-8")) if _mp.exists() else {}
HEAD = META.get("preview", {})
TITLE = html.escape(META.get("title", outdir.name))
text = open(src, encoding="utf-8").read()
fm = yaml.safe_load(text.split("---", 2)[1])
C, T, R, S, K = fm["colors"], fm["typography"], fm["rounded"], fm["spacing"], fm["components"]
esc = html.escape
# brand-specific component samples live in tools/samples/<folder>.py; everything else on the page is generic
_sp = pathlib.Path(__file__).parent / "samples" / f"{outdir.name}.py"
if _sp.exists():
    _spec = importlib.util.spec_from_file_location("brand_samples", _sp)
    B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)
else:  # a new brand with no samples file yet: every component token is drawn as a labelled sample
    import types
    _fam = next(iter(T.values()), {}).get("fontFamily", "")
    def _parts(comp, tstyle, C, R, S, esc):
        cells = "".join(f"<div style='display:flex;flex-direction:column;gap:6px;min-width:0'><div style=\"{comp(k)};min-height:36px;display:flex;align-items:center;padding:{K[k].get('padding', '8px 12px')}\">{esc(k.replace('-', ' ').capitalize())}</div><code>{esc(k)}</code></div>" for k in K)
        return {"comps": f"<h3>Components</h3><div class='crow' style='display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr))'>{cells}</div>",
                "sample": "", "sections": [("buttons", "Components", "Components")]}
    B = types.SimpleNamespace(FONT_LABEL=_fam or "Not recorded", FONT_STACK=(f"'{_fam}'," if _fam else "") + "Arial,sans-serif",
                              FONT_CSS="", TYPE_SAMPLES=(TITLE_RAW := json.loads(_mp.read_text(encoding="utf-8")).get("title", outdir.name) if _mp.exists() else outdir.name, "The quick brown fox", "Label and caption"),
                              UPPER=False, parts=_parts)
BRAND_PARTS = B.parts
def role(*ks):
    """First colour token that exists: brands name the same job differently (ink vs text)."""
    return next(C[k] for k in ks if k in C)
C0 = dict(C)  # the file's real values; the palette section always shows these
def set_theme(theme):
    """Swap each token for its value in another theme the site ships (see THEMES in the brand's samples file)."""
    global INK, MUTED, LINE, SOFT, TILE
    swap = getattr(B, "THEMES", {}).get(theme, {}) if theme else {}
    C.clear(); C.update({k: C0[swap.get(k, k)] for k in C0})
    INK, MUTED, LINE = role("ink", "text"), role(*([B.MUTED] if hasattr(B, "MUTED") else []), "text-muted", "text-secondary"), role("line", "secondary")
    SOFT, TILE = role("surface-soft", "card", "surface"), role("tile", "card", "placeholder", "surface-soft", "surface")
set_theme(None)
UP = "text-transform:uppercase;" if getattr(B, "UPPER", False) else ""

import re as _re, markdown as _markdown
BODY = text.split("---", 2)[2]
SECS = []  # [(title, content)] in file order
for _chunk in _re.split(r"^## ", BODY, flags=_re.M)[1:]:
    _t, _, _c = _chunk.partition("\n")
    SECS.append((_t.strip(), _c))
def subs(content):
    """(lead, [(subtitle, body)]) for one ## section."""
    parts = _re.split(r"^### ", content, flags=_re.M)
    out = []
    for ch in parts[1:]:
        t, _, b = ch.partition("\n")
        out.append((t.strip(), b))
    return parts[0], out
def clean(md):
    return _re.sub(r"`\{(\w+)\.([\w-]+)\}`", r"`\2`", md)
def prose(md):
    md = clean(md).strip()
    md = _re.sub(r"(?m)^(?![-*] |\s|\|)(.+)\n(?=[-*] )", r"\1\n\n", md)   # blank line before a list
    md = _re.sub(r"(?m)^  ([-*] )", r"    \1", md)   # 2-space nested lists
    return f"<div class='prose'>{_markdown.markdown(md, extensions=['tables'])}</div>" if md else ""
def slug(t):
    return _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
SHORT = {"Elevation & Depth": "Elevation", "Do's and Don'ts": "Do's & Don'ts", "Responsive Behavior": "Responsive",
         "Values Outside the Token Schema": "Other values", "Known Gaps": "Known gaps"}
SKIP = {"Iteration Guide"}


def lum(hexv):
    h = hexv.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def ref(v):
    """Resolve '{colors.x}' style references to a raw value."""
    if isinstance(v, str) and v.startswith("{") and v.endswith("}"):
        sec, key = v[1:-1].split(".")
        return {"colors": C, "rounded": R, "spacing": S}.get(sec, {}).get(key, v)
    return v


def tstyle(name):
    t = T[name]
    parts = [f"font-family:{B.FONT_STACK}",
             f"font-size:{t['fontSize']}", f"font-weight:{t['fontWeight']}"]
    if "lineHeight" in t:
        parts.append(f"line-height:{t['lineHeight']}")
    if "letterSpacing" in t:
        parts.append(f"letter-spacing:{t['letterSpacing']}")
    return ";".join(parts)


def generic_intro(comp, f):
    """Intro for a brand whose samples file has no hero(): its largest type style, its primary button and its
    own surfaces and lines, so every new brand opens in its own look before anyone writes a custom hero."""
    big = max(T, key=lambda k: float(str(T[k].get("fontSize", "0")).replace("px", "") or 0))
    btn = comp("button-primary") if "button-primary" in K else f"background:{C.get('primary', INK)};color:{C.get('on-primary', '#fff')};padding:10px 16px"
    rows = [("Collected", f["scanned"]), ("Font", B.FONT_LABEL), ("Theme", f["theme"].capitalize() + (f"; {f['other']} theme behind the sun/moon icon above" if f["other"] else "") if f["theme"] else "Single theme"),
            ("Inside", f"{f['colors']} colors, {f['type']} type styles, {f['components']} components")]
    facts = "".join(f"<div style='display:flex;gap:16px;padding:12px 0;border-bottom:1px solid {LINE}'><span style='width:120px;flex:none;color:{MUTED}'>{a}</span><span>{b}</span></div>" for a, b in rows)
    return (f"<header class='phero' style='padding:32px 0 8px'><div><div style=\"{tstyle(big)};color:{INK}\">{f['title']}</div>"
            f"<p style='font-size:18px;color:{INK};margin:12px 0 24px'>Every colour, type style and component in the file, drawn with the brand's own tokens.</p>"
            f"<a href='index.html#apply' target='_top' class='b' style=\"{btn};text-decoration:none\">Use this design</a></div>"
            f"<div style='border-top:1px solid {LINE}'>{facts}</div></header>")


def build(dark, theme_label=""):
    # The site has no dark theme. The dark page keeps every real token and only swaps the page surface and
    # default text so contrast can be checked; component fills use their real values.
    page_bg = "#111111" if dark else C["canvas"]
    page_fg = "#ffffff" if dark else INK
    page_muted = "#b3b3b3" if dark else MUTED
    page_line = "#444444" if dark else LINE
    card_bg = "#1b1b1b" if dark else C.get("card", C["canvas"])
    on_what = "white" if C["canvas"].lower() in ("#fff", "#ffffff") else "the page"

    # colors: groups follow the file's own ### headings under ## Colors
    _ccontent = dict(SECS).get("Colors", "")
    _clead, _csubs = subs(_ccontent)
    groups, prose_only = {}, {}
    for t, b in _csubs:
        keys = [k for k in dict.fromkeys(_re.findall(r"\{colors\.([\w-]+)\}", b)) if k in C0]
        if keys: groups[t] = keys
        else: prose_only[t] = b
    left = [k for k in C0 if all(k not in v for v in groups.values())]
    if left: groups["Other tokens"] = left
    # usage notes: prose bullets under "## Colors" first, else the token's YAML comment
    _md = pathlib.Path(src).read_text(encoding="utf-8")
    NAME, USE = {}, {}
    for ln in _md.split("## Colors", 1)[-1].split(chr(10) + "## ", 1)[0].splitlines():
        if not ln.startswith("- **"): continue
        pairs = _re.findall(r"\*\*([^*]+)\*\* \(`\{colors\.([\w-]+)\}`", ln)
        tail = ln.rsplit("): ", 1)[-1].strip() if "): " in ln else ""
        tail = _re.sub(r"`\{[^}]+\}`", "", tail).replace("`", "").strip()
        for nm, k in pairs:
            NAME.setdefault(k, nm.strip())
            if tail: USE.setdefault(k, tail[0].upper() + tail[1:])
    for k, c in _re.findall(r"^\s+([\w-]+):\s*\"#[0-9a-fA-F]{3,8}\"\s*#\s*(.+)$", _md.split("---")[1] if _md.startswith("---") else "", _re.M):
        USE.setdefault(k, c.strip()[0].upper() + c.strip()[1:])
    sw = ""  # the file's source notes stay in DESIGN.md, not on the preview
    for g, keys in groups.items():
        sw += f"<h3>{esc(g)}</h3><div class='sw-row'>"
        for k in keys:
            v = C0[k]
            fg = "#000" if ratio(v, "#000000") >= ratio(v, "#ffffff") else "#fff"  # whichever label reads better
            nm = f" <span class='nm'>({esc(NAME[k])})</span>" if k in NAME and NAME[k].lower().replace(" ", "-") != k else ""
            use = f"<p>{esc(USE[k])}</p>" if k in USE else ""
            sw += (f"<div class='sw'><div class='chip' style='background:{v}'></div>"
                   f"<div class='swb'><b>{esc(k)}{nm}</b><code>{esc(v)}</code>{use}</div></div>")
        sw += "</div>"
    for t, b in prose_only.items():
        sw += f"<h3>{esc(t)}</h3>" + prose(b)

    # typography: grouped by size, one compact line each
    def px(t):
        try: return float(str(t["fontSize"]).replace("px", ""))
        except ValueError: return 0
    _ts = B.TYPE_SAMPLES
    groups = [("Headings", lambda z: z >= 22, _ts[0]), ("Text", lambda z: 14 <= z < 22, _ts[1]),
              ("Small &amp; labels", lambda z: z < 14, _ts[2])]
    tr = ""
    for title, test, sample in groups:
        rows = sorted(((k, t) for k, t in T.items() if test(px(t))), key=lambda kt: -px(kt[1]))
        if not rows: continue
        tr += f"<h3 class='tg'>{title} <span>{len(rows)}</span></h3><div class='tgrid{' two' if title != 'Headings' else ''}'>"
        for k, t in rows:
            meta = f"{t['fontSize']} / {t['fontWeight']}" + (f" / lh {t['lineHeight']}" if "lineHeight" in t else "")
            # a brand file may give one style its own sample text, e.g. an uppercase campaign face
            tr += f"<div class='trow'><div class='tmeta'><b>{esc(k)}</b><code>{esc(meta)}</code></div><div class='tsample' style=\"{tstyle(k)};line-height:1.25\">{getattr(B, 'TYPE_SAMPLE_FOR', {}).get(k, sample)}</div></div>"
        tr += "</div>"

    # radius
    _shapes = dict(SECS).get("Shapes", "")
    RUSE = {k: u.strip() for k, u in _re.findall(r"\|\s*`\{rounded\.([\w-]+)\}`\s*\|[^|\n]*\|\s*([^|\n]+)\|", _shapes)}
    rr = ""
    for k, v in R.items():
        size = "64px"
        rv = "50%" if k == "full" else v
        rr += (f"<div class='rad'><div class='radbox' style='border-radius:{rv};width:{size};height:{size}'></div>"
               f"<b>{esc(k)}</b><code>{esc(v)}</code>{f'<p>{esc(clean(RUSE[k]).replace(chr(96), ""))}</p>' if k in RUSE else ''}</div>")

    # spacing
    sp = ""
    for k, v in S.items():
        px = float(v[:-2])
        sp += (f"<div class='sprow'><b>{esc(k)}</b><code>{esc(v)}</code>"
               f"<div class='spbar' style='width:{min(px, 320)}px'></div></div>")

    # components, drawn from the real component tokens
    def comp(name):
        d = K[name]
        s = []
        if "backgroundColor" in d: s.append(f"background:{ref(d['backgroundColor'])}")
        if "textColor" in d: s.append(f"color:{ref(d['textColor'])}")
        if "rounded" in d: s.append(f"border-radius:{'50%' if d['rounded'] == '{rounded.full}' else ref(d['rounded'])}")
        if "padding" in d: s.append(f"padding:{d['padding']}")
        if "height" in d: s.append(f"height:{d['height']};display:inline-flex;align-items:center;justify-content:center")
        if "width" in d: s.append(f"width:{d['width']}")
        if "typography" in d: s.append(tstyle(d["typography"][len('{typography.'):-1]))
        return ";".join(s)

    P = BRAND_PARTS(comp, tstyle, C, R, S, esc)
    comps, sample = P["comps"], P["sample"]

    # page body, getdesign-style: visual sections, each with a label, a headline and a short explanation
    parts = {}
    for chunk in comps.split("<h3>")[1:]:
        t, _, rest = chunk.partition("</h3>")
        parts[t.strip()] = rest
    _elev = dict(SECS).get("Elevation & Depth", "")
    ev = ""
    for lvl, tr_, use in _re.findall(r"^\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|$", _elev, _re.M):
        if lvl in ("Level",) or set(lvl) <= set("-: "): continue
        val = tr_.replace("`", "")
        sh = f"box-shadow:{val}" if _re.match(r"^-?\d", val) else ""
        dim = "background:rgba(0,0,0,.7);color:#fff" if "Backdrop" in val else f"background:{C['canvas']}"
        ev += f"<div class='ev'><div class='evbox' style='{sh};{dim}'>{esc(lvl)}</div><b>{esc(lvl)}</b><code>{esc(val)}</code><p>{esc(use)}</p></div>"
    _resp = subs(dict(SECS).get("Responsive Behavior", ""))[1]
    bp = next((b for t, b in _resp if t == "Breakpoints"), "")
    bp_table = prose("\n".join(l for l in bp.splitlines() if l.startswith("|")))
    blocks, nav = [], []
    def section(sid, name, inner, navlabel=None):
        n = len(blocks) + 1
        h, x = HEAD.get(sid, [name, ""])
        if navlabel: nav.append((sid, navlabel))
        blocks.append(f"<section id='{sid}' class='blk'><p class='lbl'>{n:02d} — {esc(name)}</p><h2>{esc(h)}</h2>"
                      f"{f'<p class=ix>{esc(x)}</p>' if x else ''}{inner}</section>")
    section("colors", "Color Palette", sw, "Colors")
    section("typography", "Typography Scale", tr, "Typography")
    first = True
    for sid, name, key in P["sections"]:
        if key in parts:
            section(sid, name, f"<div class='panel'>{parts[key]}</div>", "Components" if first else None); first = False
    section("spacing", "Spacing Scale", f"<div class='spgrid'>{sp}</div>", "Spacing")
    section("radius", "Border Radius Scale", f"<div class='rad-grid'>{rr}</div>")
    if ev: section("elevation", "Elevation &amp; Depth".replace("&amp;", "&"), f"<div class='evgrid'>{ev}</div>")
    if bp_table: section("responsive", "Responsive Behavior", bp_table, "Responsive")
    if sample: section("sample", "Sample Page", sample, "Sample")
    body = "\n".join(blocks)
    navlinks = "".join(f"<a href='#{a}'>{esc(b)}</a>" for a, b in nav)

    # the page intro: a brand can draw it with its own components (hero() in its samples file); otherwise plain text
    theme_now = theme_label.strip(" ()")
    facts = {"scanned": esc(META.get("scanned", "")), "title": TITLE, "colors": len(C0), "type": len(T), "components": len(K), "font": B.FONT_LABEL,
             "theme": theme_now, "other": OTHER if theme_label else ""}
    # top-bar section links: drawn as the brand's own tabs when the file measures them
    if "tab" in K and "tab-active" in K:
        _ty = lambda n: T[K[n]["typography"][len("{typography."):-1]]
        _t, _ta = _ty("tab"), _ty("tab-active")
        TABCSS = (f".topnav .links{{gap:24px}}.topnav .links a{{font-size:{_t['fontSize']};font-weight:{_t['fontWeight']};color:{ref(K['tab']['textColor'])};"
                  f"border:0;padding:8px 0 10px;position:relative}}"
                  f".topnav .links a:hover,.topnav .links a.on{{color:{ref(K['tab-active']['textColor'])};font-weight:{_ta['fontWeight']}}}"
                  + (f".topnav .links a.on::after{{content:'';position:absolute;left:0;right:0;bottom:0;height:{B.TAB_BAR[1]};background:{C[B.TAB_BAR[2]]}}}" if hasattr(B, "TAB_BAR") else
                     f".topnav .links a.on::after{{content:'';position:absolute;left:50%;bottom:0;width:16px;height:3px;margin-left:-8px;background:{C['primary']}}}"))
    elif "nav-link" in K:  # no measured tabs: use the brand's own navigation link
        _n = K["nav-link"]; _t = T[_n["typography"][len("{typography."):-1]]
        TABCSS = (f".topnav .links a{{font-size:{_t['fontSize']};font-weight:{_t['fontWeight']};color:{ref(_n['textColor'])};{UP}"
                  f"letter-spacing:{_t.get('letterSpacing', 'normal')};border-bottom:2px solid transparent}}"
                  f".topnav .links a:hover,.topnav .links a.on{{border-bottom-color:{ref(_n['textColor'])}}}")
    else:
        TABCSS = ""
    # a plain swatch mark beside the brand name (never the brand's own logo), in the brand's wordmark colour
    WM_ICON = ('<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true" style="flex:none"><rect x="1" y="1" width="8" height="8" rx="2" fill="currentColor"/>'
               '<rect x="11" y="1" width="8" height="8" rx="2" fill="currentColor" opacity=".6"/><rect x="1" y="11" width="8" height="8" rx="2" fill="currentColor" opacity=".6"/>'
               '<rect x="11" y="11" width="8" height="8" rx="2" fill="currentColor" opacity=".3"/></svg>') if getattr(B, "WORDMARK", "") else ""
    if hasattr(B, "hero"):
        INTRO = B.hero(comp, tstyle, C, R, S, esc, facts)
    else:
        INTRO = generic_intro(comp, facts)
    note = ("<p class='note'><b>Dark preview.</b> The real site has no dark theme. This page keeps every real token and "
            "only swaps the page surface and default text so contrast can be checked. The Components section sits on a light panel because every component token is a light-theme value.</p>") if dark else ""

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE} Analysis — design tokens{theme_label}</title>
{f'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="{B.FONT_CSS}">' if getattr(B, "FONT_CSS", "") else ""}
<style>
:root{{--bg:{page_bg};--fg:{page_fg};--muted:{page_muted};--line:{page_line};--card:{card_bg}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font-family:{B.FONT_STACK};font-size:15px;line-height:1.5}}
main{{max-width:1180px;margin:0 auto;padding:40px 24px 80px}}
h1{{font-size:24px;{UP}margin:0 0 4px}}
h2{{font-size:18px;text-transform:uppercase;margin:48px 0 14px;padding-top:24px;border-top:1px solid var(--line)}}
h3{{font-size:15px;margin:22px 0 10px}}
code{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--muted)}}
.lead{{color:var(--muted);margin:0 0 6px}}
.note{{border:1px solid var(--line);padding:10px 14px;border-radius:5px;margin:16px 0;color:var(--muted)}}
.sw-row{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin-bottom:28px}}
.sw{{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:var(--card)}}.swb{{padding:12px 14px 14px;display:flex;flex-direction:column;gap:4px}}.swb b{{font-size:14px}}.swb .nm{{font-weight:400;color:var(--muted)}}.swb code{{font-size:12px;color:var(--muted)}}.swb p{{margin:4px 0 0;font-size:13px;line-height:1.45}}
.chip{{height:84px;border-bottom:1px solid var(--line);display:flex;align-items:flex-end;padding:6px 8px;font-size:11px}}
.intro{{max-width:72ch;margin:-4px 0 26px}}.intro .it{{font-size:20px;font-weight:600;margin:0 0 6px;color:var(--fg)}}.intro .ix{{font-size:15px;line-height:1.6;margin:0;opacity:.75}}
.trow{{display:grid;grid-template-columns:170px minmax(0,1fr);gap:14px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)}}.trow .tmeta b{{display:block}}.tsample{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.tg{{margin:22px 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.08em}}.tg span{{opacity:.55;font-weight:400}}.tgrid.two{{display:grid;grid-template-columns:1fr 1fr;column-gap:32px}}
.prose{{max-width:78ch}}.prose p{{margin:0 0 12px}}.prose ul{{margin:0 0 12px;padding-left:20px}}.prose li{{margin:0 0 6px}}.prose code{{font-size:12.5px;color:var(--fg);background:{SOFT};padding:1px 4px;border-radius:3px}}.prose table{{border-collapse:collapse;margin:6px 0 16px;font-size:14px;width:100%}}.prose th,.prose td{{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}}.prose th{{font-weight:600}}.rad p{{margin:2px 0 0;font-size:12.5px;max-width:170px;color:var(--muted)}}.rad-grid{{gap:26px 30px}}.ddgrid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.dd{{border:1px solid var(--line);border-radius:6px;padding:4px 18px 8px}}.dd.yes h3{{color:{C.get('stock-ok', INK)}}}.dd.no h3{{color:{C.get('sale-discount', INK)}}}.more{{margin-top:18px;border:1px solid var(--line);border-radius:6px;padding:10px 18px}}.more summary{{cursor:pointer;font-weight:600}}@media(max-width:760px){{.ddgrid{{grid-template-columns:1fr}}.prose table{{display:block;overflow-x:auto}}}}
.blk{{border-top:1px solid var(--line);margin-top:56px;padding-top:28px;scroll-margin-top:72px}}.blk .lbl{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}}.blk h2{{font-size:28px;line-height:1.2;text-transform:none;margin:0 0 10px;padding:0;border:0;font-weight:600}}.blk .ix{{max-width:72ch;font-size:15.5px;line-height:1.6;margin:0 0 26px;color:var(--muted)}}.evgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:22px}}.ev{{display:flex;flex-direction:column;gap:4px}}.evbox{{height:110px;border:1px solid var(--line);border-radius:5px;display:flex;align-items:center;justify-content:center;margin-bottom:8px;font-size:13px}}.ev p{{margin:2px 0 0;font-size:13px;color:var(--muted)}}
.tmeta{{display:flex;flex-direction:column}} .tmeta b{{font-size:13px}}
.rad{{display:flex;flex-direction:column;gap:4px;align-items:flex-start}}
.rad-grid{{display:flex;flex-wrap:wrap;gap:22px}}
.radbox{{background:{TILE if not dark else '#2a2a2a'};border:1px solid var(--line)}}
.sprow{{display:grid;grid-template-columns:130px 70px 1fr;align-items:center;gap:8px;padding:3px 0}}
.spbar{{height:12px;background:var(--fg);opacity:.75;border-radius:2px}}
.crow{{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start}}
.b{{font-family:inherit;cursor:pointer}}a.b,button.b,.topnav .cta,.topnav a{{cursor:pointer}}
.inp{{display:inline-flex;align-items:center;justify-content:flex-start !important}}
.tile{{width:230px}} .img{{height:306px;display:flex;align-items:center;justify-content:center;color:#5c5c5c;font-size:12px}}
.hdr{{display:flex;align-items:center;gap:6px;padding:0 20px;height:48px;margin-top:10px;border:1px solid var(--line)}}
.panel{{background:{C['canvas']};color:{INK};padding:8px 24px 28px;border-radius:5px;border:1px solid var(--line)}}
.panel h3{{color:{INK}}}
.site{{border:1px solid var(--line);overflow:hidden}}
.ph{{display:flex;align-items:center;justify-content:center;color:#5c5c5c;font-size:12px;width:100%}}
.hero{{position:relative;min-height:420px;display:flex;align-items:flex-end;padding:48px}}.herotext{{background:{C['canvas']};padding:28px 32px;max-width:420px}}.phlabel{{position:absolute;top:16px;right:20px;color:#5c5c5c;font-size:12px}}
.ckacc summary::-webkit-details-marker{{display:none}}.ckacc[open] summary span{{transform:rotate(45deg)}}.ckacc summary span{{transition:transform .2s}}.ckban{{padding:32px}}@media(max-width:760px){{.ckban{{padding:14px;min-height:0 !important}}}}.phero{{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:start;padding:56px 28px}}@media(max-width:1000px){{.phero{{grid-template-columns:1fr}}}}@media(max-width:760px){{.cn{{display:none}}}}.sec{{padding:40px 28px}}.g4{{display:grid;grid-template-columns:repeat(4,1fr)}}.g2{{display:grid;grid-template-columns:1fr 1fr}}
.pdp{{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:start}}
.foot{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding:36px 28px}}
@media(max-width:760px){{.navl{{display:none}}.phero{{grid-template-columns:1fr;padding:32px 16px}}.hn{{font-size:32px !important;line-height:1.15 !important}}.tgrid.two{{grid-template-columns:1fr}}.trow{{grid-template-columns:1fr;gap:2px}}.sprow{{grid-template-columns:110px 60px 1fr}}main{{padding:24px 14px 60px}}.tile{{width:100%}}.sw-row{{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}.g4{{grid-template-columns:1fr 1fr}}.pdp{{grid-template-columns:1fr}}.foot{{grid-template-columns:1fr}}.hero{{padding:20px;min-height:340px}}.hdr span:not(:last-child){{display:none}}}}
.topnav{{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--line)}}
.topnav .in{{max-width:1180px;margin:0 auto;padding:0 24px;height:64px;display:flex;align-items:center;gap:18px}}
.topnav .wm{{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:17px;letter-spacing:.04em;{UP}color:var(--fg);text-decoration:none;white-space:nowrap}}
.topnav .chip-gh{{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:{R.get('base', R.get('sm', '4px'))};padding:4px 9px;font-size:12px;color:var(--muted);text-decoration:none;white-space:nowrap}}
.topnav .chip-gh:hover{{color:var(--fg);border-color:var(--fg)}}
.topnav .links{{display:flex;gap:18px;margin:0 auto;overflow-x:auto;scrollbar-width:none}}
.topnav .links a{{color:var(--fg);text-decoration:none;font-size:14px;white-space:nowrap;padding:6px 0;border-bottom:2px solid transparent}}
.topnav .links a:hover,.topnav .links a.on{{border-bottom-color:currentColor}}
{TABCSS}
{B.hover_css(C, theme_now) if hasattr(B, 'hover_css') else ''}
.topnav .cta{{text-decoration:none;white-space:nowrap;display:inline-flex;align-items:center}}
h2{{scroll-margin-top:84px}}
h2 .n{{color:var(--muted);font-weight:400;letter-spacing:.06em}}
@media(max-width:760px){{.topnav .in{{flex-wrap:wrap;height:auto;padding:10px 14px;gap:10px}}.topnav .chip-gh{{display:none}}.topnav .links{{order:3;width:100%;gap:20px;margin:0}}.topnav .cta{{margin-left:auto}}}}
.dot.ring{{position:relative}}
.dot.ring::after{{content:"";position:absolute;inset:-2px;border:2px solid var(--ring);border-radius:50%}}
</style></head>
<body><nav class="topnav" aria-label="Sections"><div class="in">
<a class="wm" href="#top" style="color:{C.get(getattr(B, 'WORDMARK', ''), 'var(--fg)')}">{WM_ICON}{TITLE}</a>

<div class="links">{navlinks}</div>
<a class="chip-gh" href="https://github.com/waiyankyaw-leo/style-book" target="_top"><svg width="14" height="14" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>style-book</a>
<a class="cta" href="index.html#apply" target="_top" style="{comp('button-primary')};background:{C['canvas'] if dark else C['primary']};color:{INK if dark else C['on-primary']};{UP}">Use this design</a>
</div></nav><main id="top">
{INTRO}
{note}
{body}
</main>
<script>const L=[...document.querySelectorAll('.topnav .links a')],M={{}};
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(!e.isIntersecting)return;const id=M[e.target.id]||e.target.id;L.forEach(a=>a.classList.toggle('on',a.hash==='#'+id))}}),{{rootMargin:'-90px 0px -70% 0px'}});
Object.assign(M,{{forms:'buttons',sale:'buttons',swatches:'buttons',tile:'buttons',header:'buttons',radius:'spacing',elevation:'spacing'}});document.querySelectorAll('main section[id]').forEach(h=>io.observe(h));
if(window.top!==window){{L.forEach(a=>a.addEventListener('click',e=>{{const t=document.querySelector(a.hash);if(!t)return;e.preventDefault();try{{const f=window.frameElement.getBoundingClientRect();window.parent.scrollTo({{top:window.parent.scrollY+f.top+t.getBoundingClientRect().top-80,behavior:'smooth'}})}}catch(_){{t.scrollIntoView()}}}}))}}</script>
</body></html>"""


outdir.mkdir(parents=True, exist_ok=True)
themes = getattr(B, "THEMES", {})
pages = [("preview.html", None)] + [(f"preview-{t}.html", t) for t in themes]
for name, theme in pages:
    set_theme(theme)
    label = theme or getattr(B, "DEFAULT_THEME", "")
    OTHER = getattr(B, "DEFAULT_THEME", "") if theme else ", ".join(themes)
    (outdir / name).write_text(build(False, f" ({label})" if themes else ""), encoding="utf-8")
    print("wrote", outdir / name)
