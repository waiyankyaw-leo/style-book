"""Generate preview.html / preview-dark.html from the tokens in DESIGN.md.
Usage: python -I make_preview.py DESIGN.md outdir
Every number and color on the pages is read from the DESIGN.md data block.
"""
import sys, html, yaml, pathlib, json

src, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
_mp = outdir / "meta.json"
HEAD = json.loads(_mp.read_text(encoding="utf-8")).get("preview", {}) if _mp.exists() else {}
text = open(src, encoding="utf-8").read()
fm = yaml.safe_load(text.split("---", 2)[1])
C, T, R, S, K = fm["colors"], fm["typography"], fm["rounded"], fm["spacing"], fm["components"]
esc = html.escape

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
    parts = [f"font-family:'futura-pt','Jost',-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
             f"font-size:{t['fontSize']}", f"font-weight:{t['fontWeight']}"]
    if "lineHeight" in t:
        parts.append(f"line-height:{t['lineHeight']}")
    if "letterSpacing" in t:
        parts.append(f"letter-spacing:{t['letterSpacing']}")
    return ";".join(parts)


def build(dark):
    # The site has no dark theme. The dark page keeps every real token and only swaps the page surface and
    # default text so contrast can be checked; component fills use their real values.
    page_bg = "#111111" if dark else C["canvas"]
    page_fg = "#ffffff" if dark else C["ink"]
    page_muted = "#b3b3b3" if dark else C["text-muted"]
    page_line = "#444444" if dark else C["secondary"]
    card_bg = "#1b1b1b" if dark else "#ffffff"

    # colors: groups follow the file's own ### headings under ## Colors
    _ccontent = dict(SECS).get("Colors", "")
    _clead, _csubs = subs(_ccontent)
    groups, prose_only = {}, {}
    for t, b in _csubs:
        keys = [k for k in dict.fromkeys(_re.findall(r"\{colors\.([\w-]+)\}", b)) if k in C]
        if keys: groups[t] = keys
        else: prose_only[t] = b
    left = [k for k in C if all(k not in v for v in groups.values())]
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
    sw = prose(_clead)
    for g, keys in groups.items():
        sw += f"<h3>{esc(g)}</h3><div class='sw-row'>"
        for k in keys:
            v = C[k]
            fg = "#000" if lum(v) > 0.4 else "#fff"
            nm = f" <span class='nm'>({esc(NAME[k])})</span>" if k in NAME and NAME[k].lower().replace(" ", "-") != k else ""
            use = f"<p>{esc(USE[k])}</p>" if k in USE else ""
            sw += (f"<div class='sw'><div class='chip' style='background:{v};color:{fg}'>{ratio(v, '#ffffff'):.1f}:1 on white</div>"
                   f"<div class='swb'><b>{esc(k)}{nm}</b><code>{esc(v)}</code>{use}</div></div>")
        sw += "</div>"
    for t, b in prose_only.items():
        sw += f"<h3>{esc(t)}</h3>" + prose(b)

    # typography: grouped by size, one compact line each
    def px(t):
        try: return float(str(t["fontSize"]).replace("px", ""))
        except ValueError: return 0
    groups = [("Headings", lambda z: z >= 22, "Charles &amp; Keith"),
              ("Text", lambda z: 14 <= z < 22, "Quilted Chain Bucket Bag"),
              ("Small &amp; labels", lambda z: z < 14, "Quilted Chain Bucket Bag")]
    tr = ""
    for title, test, sample in groups:
        rows = sorted(((k, t) for k, t in T.items() if test(px(t))), key=lambda kt: -px(kt[1]))
        if not rows: continue
        tr += f"<h3 class='tg'>{title} <span>{len(rows)}</span></h3><div class='tgrid{' two' if title != 'Headings' else ''}'>"
        for k, t in rows:
            meta = f"{t['fontSize']} / {t['fontWeight']}" + (f" / lh {t['lineHeight']}" if "lineHeight" in t else "")
            tr += f"<div class='trow'><div class='tmeta'><b>{esc(k)}</b><code>{esc(meta)}</code></div><div class='tsample' style=\"{tstyle(k)};line-height:1.25\">{sample}</div></div>"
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

    btn = lambda n, label, extra="": f"<button class='b' style=\"{comp(n)};border:1px solid {C['primary'] if n != 'button-secondary' and n != 'button-secondary-hover' else C['secondary']};cursor:default;text-transform:uppercase;{extra}\">{label}</button>"
    comps = f"""
    <h3>Buttons</h3>
    <div class='crow'>
      {btn('button-primary','Add to bag')}
      {btn('button-primary-active','Pressed')}
      {btn('button-outline','Outline','background:transparent;')}
      {btn('button-outline-hover','Outline hover')}
      {btn('button-secondary','Secondary')}
      {btn('button-secondary-hover','Secondary hover')}
      <button class='b' style="{comp('button-signup')};border:1px solid {C['ink']};text-transform:uppercase;cursor:default">Sign up</button>
    </div>
    <h3>Inputs</h3>
    <div class='crow'>
      <div class='inp' style="{comp('text-input')};border:1px solid {C['secondary']};color:{C['secondary']};width:260px">Email address</div>
      <div class='inp' style="{comp('text-input')};border:1px solid {C['ink']};width:260px">Focused</div>
      <div class='inp' style="{comp('text-input')};border:1px solid {C['sale']};width:260px">Invalid</div>
      <div class='inp' style="{comp('text-input-disabled')};border:1px solid {C['secondary']};width:260px">Disabled</div>
    </div>
    <p style="{comp('error-text')};margin:6px 0 0">Please enter a valid email address.</p>
    <h3>Sale price group</h3>
    <div class='crow' style='align-items:baseline'>
      <span style="{comp('price')};text-decoration:line-through;color:{C['ink']}">500.00</span>
      <span style="{comp('price-sale')}">350.00</span>
      <span style="{comp('discount-label')}">30% OFF</span>
      <span style='width:32px'></span>
      <span style="{comp('pdp-price-sale')}">350.00</span>
      <span style='font-size:12px;color:{C['text-muted']}'>(product page, 18px)</span>
    </div>
    <h3>Swatches &amp; badges</h3>
    <div class='crow' style='align-items:center'>
      <span class='dot' style="width:20px;height:20px;border-radius:{R['swatch']};background:#e8e0d0;border:1px solid {C['secondary']}"></span>
      <span class='dot ring' style="width:20px;height:20px;border-radius:{R['swatch']};background:#222;--ring:#000"></span>
      <span style="{comp('swatch-size')};border:1px solid transparent;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;outline:2px solid #000;outline-offset:0">S</span>
      <span style="{comp('swatch-size-unavailable')};border:1px solid transparent;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;text-decoration:line-through">XL</span>
      <span style="{comp('availability-in-stock')};text-transform:uppercase;display:inline-flex;align-items:center;gap:4px"><i style='width:5px;height:5px;border-radius:50%;background:currentColor'></i>In stock</span>
      <span style="{comp('availability-low-stock')};text-transform:uppercase;display:inline-flex;align-items:center;gap:4px"><i style='width:5px;height:5px;border-radius:50%;background:currentColor'></i>Low stock</span>
      <span style="{comp('badge')}">NEW</span>
    </div>
    <h3>Product tile</h3>
    <div class='crow'>
      <div class='tile'>
        <div class='img' style='background:{C['tile']}'><span>3:4 product photo</span></div>
        <div style="{comp('product-tile')};text-align:center;color:{C['ink']}">
          <div style="{tstyle('product-name')}">Duo Quilted Chain Bucket Bag - Black</div>
          <div style='margin-top:2px'>
            <span style="{comp('price')};text-decoration:line-through;color:{C['ink']}">500.00</span>
            <span style="{comp('price-sale')}">350.00</span>
            <span style="{comp('discount-label')}">30% OFF</span>
          </div>
        </div>
        <button class='b' style="{comp('button-primary')};border:1px solid {C['primary']};width:100%;text-transform:uppercase;margin-top:10px;cursor:default">Add to bag</button>
      </div>
      <div class='tile'>
        <div class='img' style='background:{C['tile']}'><span>category tile</span></div>
        <div style="{comp('category-tile')};background:transparent;text-align:center;text-transform:uppercase;padding-top:8px;color:{C['ink']}">Totebags</div>
      </div>
    </div>
    <h3>Header &amp; strips</h3>
    <div style="{comp('announcement-bar')};display:flex;align-items:center;justify-content:center">Enjoy Free Standard Delivery on All Orders Over 350 + 14-Day Free Returns!</div>
    <div class='hdr' style="background:{C['canvas']};color:{C['ink']};box-shadow:0 3px 3px 0 rgba(0,0,0,.1)">
      <span style="{comp('nav-link')};text-transform:uppercase">Menu</span>
      <span style="{comp('nav-link')};text-transform:uppercase">New in</span>
      <span style="{comp('nav-link-sale')};text-transform:uppercase;padding:0 10.56px">Sale</span>
      <b style='flex:1;text-align:center;letter-spacing:2px;font-size:20px'>BRAND NAME</b>
      <span style='font-size:13px;color:{C['text-muted']}'>search · wishlist · bag</span>
    </div>
    <div style="{comp('shopping-strip')};text-transform:uppercase;margin-top:12px;display:flex;gap:15px;justify-content:center">New in <span style='color:{C['secondary']}'>|</span> Shoes <span style='color:{C['secondary']}'>|</span> Bags <span style='color:{C['secondary']}'>|</span> Wallets</div>
    """

    # sample storefront built from the tokens (synthetic content, labelled)
    def ph(label, ratio="1/1", tone=None):
        return f"<div class='ph' style='aspect-ratio:{ratio};background:{tone or C['tile']}'><span>{esc(label)}</span></div>"
    prods = [("Duo Quilted Chain Bucket Bag", "500.00", "350.00", "30% OFF"), ("Metallic Accent Tote", "420.00", None, None),
             ("Stitch-Trim Shoulder Bag", "380.00", "266.00", "30% OFF"), ("Chunky Platform Loafers", "310.00", None, None)]
    grid = ""
    for name, was, now, off in prods:
        price = (f"<span style=\"{comp('price')};text-decoration:line-through;color:{C['ink']}\">{was}</span> <span style=\"{comp('price-sale')}\">{now}</span> <span style=\"{comp('discount-label')}\">{off}</span>"
                 if now else f"<span style=\"{comp('price')};color:{C['ink']}\">{was}</span>")
        grid += f"<div>{ph('product photo')}<div style=\"{comp('product-tile')};text-align:center;color:{C['ink']}\"><div style=\"{tstyle('product-name')}\">{name}</div><div>{price}</div></div></div>"
    cats = "".join(f"<div>{ph('category photo')}<div style=\"{tstyle('body')};text-transform:uppercase;text-align:center;padding-top:8px;color:{C['ink']}\">{c}</div></div>" for c in ("Shoulder bags", "Totes", "Heels", "Wallets"))
    sample = f"""
    <p class='note' style='margin-top:0'>Sample storefront assembled from this file's tokens. Product names, prices and photos are synthetic placeholders, not the brand's content.</p>
    <div class='site' style="background:{C['canvas']};color:{C['ink']}">
      <div style="{comp('announcement-bar')};display:flex;align-items:center;justify-content:center;text-align:center">Free standard delivery on orders over 350</div>
      <div class='hdr' style="background:{C['canvas']};color:{C['ink']};box-shadow:0 3px 3px 0 rgba(0,0,0,.1);border:0;margin:0">
        <span style="{comp('nav-link')};text-transform:uppercase">New in</span><span style="{comp('nav-link')};text-transform:uppercase">Bags</span><span style="{comp('nav-link')};text-transform:uppercase">Shoes</span>
        <span style="{comp('nav-link-sale')};text-transform:uppercase;padding:0 10px">Sale</span>
        <b style='flex:1;text-align:center;letter-spacing:3px;font-size:20px'>BRAND</b>
        <span style='font-size:13px;color:{C['text-muted']}'>Search · Wishlist · Bag (0)</span>
      </div>
      <div class='hero' style="background:{C['tile']}">
        <div class='herotext'><div style="{tstyle('hero-title')};text-transform:uppercase">The Weekend Edit</div>
        <div style="{tstyle('body')};margin:8px 0 16px">New-season shoulder bags and loafers.</div>
        <button class='b' style="{comp('button-primary')};border:1px solid {C['primary']};text-transform:uppercase">Shop now</button></div>
        <span class='phlabel'>campaign photo</span>
      </div>
      <div class='sec'><div style="{tstyle('section-title')};text-align:center;text-transform:uppercase;margin-bottom:{S.get('heading-gap','18px')}">Shop by category</div><div class='g4' style='gap:{S.get('image-gap','3px')}'>{cats}</div></div>
      <div class='sec'><div style="{tstyle('plp-title')};text-transform:uppercase">Sale / Bags</div>
        <div style="display:flex;justify-content:space-between;border-top:1px solid {C['secondary']};border-bottom:1px solid {C['secondary']};padding:10px 0;margin:14px 0 18px;{tstyle('body')};color:{C['ink-nav']}"><span>FILTER</span><span style='color:{C['text-muted']}'>4 results</span><span>SORT BY: RECOMMENDED</span></div>
        <div class='g4' style='column-gap:{S.get('image-gap','3px')};row-gap:30px'>{grid}</div></div>
      <div class='sec pdp'>
        <div class='g2' style='gap:{S.get('image-gap','3px')}'>{ph('product photo')}{ph('detail photo')}</div>
        <div>
          <div style="{tstyle('pdp-title')}">Duo Quilted Chain Bucket Bag - Black</div>
          <div style='margin:8px 0 14px'><span style="{comp('price')};text-decoration:line-through;color:{C['ink']}">500.00</span> <span style="{comp('pdp-price-sale')}">350.00</span> <span style="{comp('discount-label')}">30% OFF</span></div>
          <div style="{tstyle('body')};margin-bottom:8px">Colour: Black</div>
          <div style='display:flex;gap:12px;margin-bottom:16px'><span class='dot ring' style="width:20px;height:20px;border-radius:{R['swatch']};background:#222;--ring:#000"></span><span class='dot' style="width:20px;height:20px;border-radius:{R['swatch']};background:#e8e0d0;border:1px solid {C['secondary']}"></span></div>
          <span style="{comp('availability-in-stock')};text-transform:uppercase;display:inline-flex;align-items:center;gap:4px"><i style='width:5px;height:5px;border-radius:50%;background:currentColor'></i>In stock</span>
          <button class='b' style="{comp('button-primary')};border:1px solid {C['primary']};width:100%;text-transform:uppercase;margin-top:16px">Add to bag</button>
          <div style="{tstyle('accordion-title')};border-top:1px solid {C['secondary']};border-bottom:1px solid {C['secondary']};padding:12px 0;margin-top:20px;display:flex;justify-content:space-between">Details <span>+</span></div>
        </div>
      </div>
      <div class='foot' style="background:{C['surface-soft']}">
        {''.join(f"<div><div style=\"{tstyle('footer-heading')};margin-bottom:10px\">{h}</div><div style=\"{tstyle('body')};color:{C['ink-nav']};line-height:2\">{l}</div></div>" for h,l in (("Customer care","Contact us<br>Shipping<br>Returns"),("About","Our story<br>Careers<br>Stores"),("Newsletter","Sign up for new arrivals")))}
      </div>
    </div>"""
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
    for sid, name, key in (("buttons", "Button Variants", "Buttons"), ("forms", "Form Elements", "Inputs"),
                           ("sale", "Sale Price Group", "Sale price group"), ("swatches", "Swatches &amp; Badges", "Swatches &amp; badges"),
                           ("tile", "Product Tile", "Product tile"), ("header", "Header &amp; Strips", "Header &amp; strips")):
        if key in parts:
            section(sid, html.unescape(name), f"<div class='panel'>{parts[key]}</div>", "Components" if first else None); first = False
    section("spacing", "Spacing Scale", f"<div class='spgrid'>{sp}</div>", "Spacing")
    section("radius", "Border Radius Scale", f"<div class='rad-grid'>{rr}</div>")
    if ev: section("elevation", "Elevation &amp; Depth".replace("&amp;", "&"), f"<div class='evgrid'>{ev}</div>")
    if bp_table: section("responsive", "Responsive Behavior", bp_table, "Responsive")
    section("sample", "Sample Page", sample, "Sample")
    body = "\n".join(blocks)
    navlinks = "".join(f"<a href='#{a}'>{esc(b)}</a>" for a, b in nav)

    note = ("<p class='note'><b>Dark preview.</b> The real site has no dark theme. This page keeps every real token and "
            "only swaps the page surface and default text so contrast can be checked. The Components section sits on a light panel because every component token is a light-theme value.</p>") if dark else ""

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Charles &amp; Keith Analysis — design tokens ({'dark' if dark else 'light'})</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&display=swap">
<style>
:root{{--bg:{page_bg};--fg:{page_fg};--muted:{page_muted};--line:{page_line};--card:{card_bg}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font-family:'futura-pt','Jost',-apple-system,'Segoe UI',Roboto,Arial,sans-serif;font-size:15px;line-height:1.5}}
main{{max-width:1180px;margin:0 auto;padding:40px 24px 80px}}
h1{{font-size:24px;text-transform:uppercase;margin:0 0 4px}}
h2{{font-size:18px;text-transform:uppercase;margin:48px 0 14px;padding-top:24px;border-top:1px solid var(--line)}}
h3{{font-size:15px;margin:22px 0 10px}}
code{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;color:var(--muted)}}
.lead{{color:var(--muted);margin:0 0 6px}}
.note{{border:1px solid var(--line);padding:10px 14px;border-radius:5px;margin:16px 0;color:var(--muted)}}
.sw-row{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin-bottom:28px}}
.sw{{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:var(--card)}}.swb{{padding:12px 14px 14px;display:flex;flex-direction:column;gap:4px}}.swb b{{font-size:14px}}.swb .nm{{font-weight:400;opacity:.7}}.swb code{{font-size:12px;opacity:.7}}.swb p{{margin:4px 0 0;font-size:13px;line-height:1.45}}
.chip{{height:84px;border-bottom:1px solid var(--line);display:flex;align-items:flex-end;padding:6px 8px;font-size:11px}}
.intro{{max-width:72ch;margin:-4px 0 26px}}.intro .it{{font-size:20px;font-weight:600;margin:0 0 6px;color:var(--fg)}}.intro .ix{{font-size:15px;line-height:1.6;margin:0;opacity:.75}}
.trow{{display:grid;grid-template-columns:170px minmax(0,1fr);gap:14px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)}}.trow .tmeta b{{display:block}}.tsample{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.tg{{margin:22px 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:.08em}}.tg span{{opacity:.55;font-weight:400}}.tgrid.two{{display:grid;grid-template-columns:1fr 1fr;column-gap:32px}}
.prose{{max-width:78ch}}.prose p{{margin:0 0 12px}}.prose ul{{margin:0 0 12px;padding-left:20px}}.prose li{{margin:0 0 6px}}.prose code{{font-size:12.5px;color:var(--fg);background:{C['surface-soft']};padding:1px 4px;border-radius:3px}}.prose table{{border-collapse:collapse;margin:6px 0 16px;font-size:14px;width:100%}}.prose th,.prose td{{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);vertical-align:top}}.prose th{{font-weight:600}}.rad p{{margin:2px 0 0;font-size:12.5px;max-width:170px;color:var(--muted)}}.rad-grid{{gap:26px 30px}}.ddgrid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.dd{{border:1px solid var(--line);border-radius:6px;padding:4px 18px 8px}}.dd.yes h3{{color:{C.get('stock-ok', C['ink'])}}}.dd.no h3{{color:{C.get('sale-discount', C['ink'])}}}.more{{margin-top:18px;border:1px solid var(--line);border-radius:6px;padding:10px 18px}}.more summary{{cursor:pointer;font-weight:600}}@media(max-width:760px){{.ddgrid{{grid-template-columns:1fr}}.prose table{{display:block;overflow-x:auto}}}}
.blk{{border-top:1px solid var(--line);margin-top:56px;padding-top:28px;scroll-margin-top:72px}}.blk .lbl{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}}.blk h2{{font-size:28px;line-height:1.2;text-transform:none;margin:0 0 10px;padding:0;border:0;font-weight:600}}.blk .ix{{max-width:72ch;font-size:15.5px;line-height:1.6;margin:0 0 26px;color:var(--muted)}}.evgrid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:22px}}.ev{{display:flex;flex-direction:column;gap:4px}}.evbox{{height:110px;border:1px solid var(--line);border-radius:5px;display:flex;align-items:center;justify-content:center;margin-bottom:8px;font-size:13px}}.ev p{{margin:2px 0 0;font-size:13px;color:var(--muted)}}
.tmeta{{display:flex;flex-direction:column}} .tmeta b{{font-size:13px}}
.rad{{display:flex;flex-direction:column;gap:4px;align-items:flex-start}}
.rad-grid{{display:flex;flex-wrap:wrap;gap:22px}}
.radbox{{background:{C['tile'] if not dark else '#2a2a2a'};border:1px solid var(--line)}}
.sprow{{display:grid;grid-template-columns:130px 70px 1fr;align-items:center;gap:8px;padding:3px 0}}
.spbar{{height:12px;background:var(--fg);opacity:.75;border-radius:2px}}
.crow{{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start}}
.b{{font-family:inherit}}
.inp{{display:inline-flex;align-items:center;justify-content:flex-start !important}}
.tile{{width:230px}} .img{{height:306px;display:flex;align-items:center;justify-content:center;color:#5c5c5c;font-size:12px}}
.hdr{{display:flex;align-items:center;gap:6px;padding:0 20px;height:48px;margin-top:10px;border:1px solid var(--line)}}
.panel{{background:{C['canvas']};color:{C['ink']};padding:8px 24px 28px;border-radius:5px;border:1px solid var(--line)}}
.panel h3{{color:{C['ink']}}}
.site{{border:1px solid var(--line);overflow:hidden}}
.ph{{display:flex;align-items:center;justify-content:center;color:#5c5c5c;font-size:12px;width:100%}}
.hero{{position:relative;min-height:420px;display:flex;align-items:flex-end;padding:48px}}.herotext{{background:{C['canvas']};padding:28px 32px;max-width:420px}}.phlabel{{position:absolute;top:16px;right:20px;color:#5c5c5c;font-size:12px}}
.sec{{padding:40px 28px}}.g4{{display:grid;grid-template-columns:repeat(4,1fr)}}.g2{{display:grid;grid-template-columns:1fr 1fr}}
.pdp{{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:start}}
.foot{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding:36px 28px}}
@media(max-width:760px){{.tgrid.two{{grid-template-columns:1fr}}.trow{{grid-template-columns:1fr;gap:2px}}.sprow{{grid-template-columns:110px 60px 1fr}}main{{padding:24px 14px 60px}}.tile{{width:100%}}.sw-row{{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}.g4{{grid-template-columns:1fr 1fr}}.pdp{{grid-template-columns:1fr}}.foot{{grid-template-columns:1fr}}.hero{{padding:20px;min-height:340px}}.hdr span:not(:last-child){{display:none}}}}
.topnav{{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--line)}}
.topnav .in{{max-width:1180px;margin:0 auto;padding:0 24px;height:64px;display:flex;align-items:center;gap:18px}}
.topnav .wm{{font-weight:700;font-size:17px;letter-spacing:.04em;text-transform:uppercase;color:var(--fg);text-decoration:none;white-space:nowrap}}
.topnav .chip-gh{{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:{R['base']};padding:4px 9px;font-size:12px;color:var(--muted);text-decoration:none;white-space:nowrap}}
.topnav .chip-gh:hover{{color:var(--fg);border-color:var(--fg)}}
.topnav .links{{display:flex;gap:18px;margin:0 auto;overflow-x:auto;scrollbar-width:none}}
.topnav .links a{{color:var(--fg);text-decoration:none;font-size:14px;white-space:nowrap;padding:6px 0;border-bottom:2px solid transparent}}
.topnav .links a:hover,.topnav .links a.on{{border-bottom-color:currentColor}}
.topnav .cta{{text-decoration:none;white-space:nowrap;display:inline-flex;align-items:center}}
h2{{scroll-margin-top:84px}}
h2 .n{{color:var(--muted);font-weight:400;letter-spacing:.06em}}
@media(max-width:760px){{.topnav .in{{flex-wrap:wrap;height:auto;padding:10px 14px;gap:10px}}.topnav .chip-gh{{display:none}}.topnav .links{{order:3;width:100%;gap:20px;margin:0}}.topnav .cta{{margin-left:auto}}}}
.dot.ring{{position:relative}}
.dot.ring::after{{content:"";position:absolute;inset:-2px;border:2px solid var(--ring);border-radius:50%}}
</style></head>
<body><nav class="topnav" aria-label="Sections"><div class="in">
<a class="wm" href="#top">Charles &amp; Keith</a>
<a class="chip-gh" href="https://github.com/waiyankyaw-leo/style-book" target="_top"><svg width="14" height="14" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>style-book</a>
<div class="links">{navlinks}</div>
<a class="cta" href="index.html#apply" target="_top" style="{comp('button-primary')};background:{C['canvas'] if dark else C['primary']};color:{C['ink'] if dark else C['on-primary']};text-transform:uppercase">Use this design</a>
</div></nav><main id="top">
<h1>Charles &amp; Keith Analysis</h1>
<p class="lead">Design tokens from <code>DESIGN.md</code> · third-party analysis, not affiliated.</p>
<p class="lead">Font: Futura PT.</p>
{note}
{body}
</main>
<script>const L=[...document.querySelectorAll('.topnav .links a')],M={{}};
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(!e.isIntersecting)return;const id=M[e.target.id]||e.target.id;L.forEach(a=>a.classList.toggle('on',a.hash==='#'+id))}}),{{rootMargin:'-90px 0px -70% 0px'}});
Object.assign(M,{{forms:'buttons',sale:'buttons',swatches:'buttons',tile:'buttons',header:'buttons',radius:'spacing',elevation:'spacing'}});document.querySelectorAll('main section[id]').forEach(h=>io.observe(h));
if(window.top!==window){{L.forEach(a=>a.addEventListener('click',e=>{{const t=document.querySelector(a.hash);if(!t)return;e.preventDefault();try{{const f=window.frameElement.getBoundingClientRect();window.parent.scrollTo({{top:window.parent.scrollY+f.top+t.getBoundingClientRect().top-80,behavior:'smooth'}})}}catch(_){{t.scrollIntoView()}}}}))}}</script>
</body></html>"""


outdir.mkdir(parents=True, exist_ok=True)
for name, dark in (("preview.html", False),):
    (outdir / name).write_text(build(dark), encoding="utf-8")
    print("wrote", outdir / name)
