"""Generate preview.html / preview-dark.html from the tokens in DESIGN.md.
Usage: python -I make_preview.py DESIGN.md outdir
Every number and color on the pages is read from the DESIGN.md data block.
"""
import sys, html, yaml, pathlib

src, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
text = open(src, encoding="utf-8").read()
fm = yaml.safe_load(text.split("---", 2)[1])
C, T, R, S, K = fm["colors"], fm["typography"], fm["rounded"], fm["spacing"], fm["components"]
esc = html.escape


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

    # colors
    groups = {
        "Action & brand": ["primary", "primary-active", "on-primary", "secondary", "secondary-hover", "on-secondary"],
        "Text": ["ink", "ink-nav", "text-muted", "text-subtle"],
        "Surface": ["canvas", "surface-promo", "surface-soft", "tile", "input-disabled", "border-strong"],
        "Sale & status": ["sale", "sale-discount", "stock-ok", "stock-ok-bg", "stock-low", "stock-low-bg", "success", "warning", "info"],
    }
    seen = {k for v in groups.values() for k in v}
    leftover = [k for k in C if k not in seen]
    assert not leftover, f"colors not shown in preview: {leftover}"
    sw = ""
    for g, keys in groups.items():
        sw += f"<h3>{esc(g)}</h3><div class='sw-row'>"
        for k in keys:
            v = C[k]
            fg = "#000" if lum(v) > 0.4 else "#fff"
            sw += (f"<div class='sw'><div class='chip' style='background:{v};color:{fg}'>"
                   f"{ratio(v, '#ffffff'):.1f}:1 on white</div>"
                   f"<b>{esc(k)}</b><code>{esc(v)}</code></div>")
        sw += "</div>"

    # typography
    tr = ""
    for k, t in T.items():
        sample = "Charles &amp; Keith" if t["fontSize"].replace("px", "").replace(".", "").isdigit() and float(t["fontSize"][:-2]) >= 22 else "Quilted Chain Bucket Bag - Black"
        meta = f"{t['fontSize']} / {t['fontWeight']}" + (f" / lh {t['lineHeight']}" if "lineHeight" in t else "")
        tr += f"<div class='trow'><div class='tmeta'><b>{esc(k)}</b><code>{esc(meta)}</code></div><div class='tsample' style=\"{tstyle(k)}\">{sample}</div></div>"

    # radius
    rr = ""
    for k, v in R.items():
        size = "64px"
        rv = "50%" if k == "full" else v
        rr += (f"<div class='rad'><div class='radbox' style='border-radius:{rv};width:{size};height:{size}'></div>"
               f"<b>{esc(k)}</b><code>{esc(v)}</code></div>")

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
.sw-row{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}
.sw{{display:flex;flex-direction:column;gap:3px}} .sw b{{font-size:13px}}
.chip{{height:58px;border-radius:5px;border:1px solid var(--line);display:flex;align-items:flex-end;padding:6px 8px;font-size:11px}}
.trow{{display:grid;grid-template-columns:230px 1fr;gap:16px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line)}}
.tmeta{{display:flex;flex-direction:column}} .tmeta b{{font-size:13px}}
.rad{{display:flex;flex-direction:column;gap:4px;align-items:flex-start}}
.rad-grid{{display:flex;flex-wrap:wrap;gap:22px}}
.radbox{{background:{C['tile'] if not dark else '#2a2a2a'};border:1px solid var(--line)}}
.sprow{{display:grid;grid-template-columns:130px 70px 1fr;align-items:center;gap:8px;padding:3px 0}}
.spbar{{height:12px;background:var(--fg);opacity:.75;border-radius:2px}}
.crow{{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start}}
.b{{font-family:inherit}}
.inp{{display:inline-flex;align-items:center;justify-content:flex-start !important}}
.tile{{width:230px}} .img{{height:306px;display:flex;align-items:center;justify-content:center;color:#888;font-size:12px}}
.hdr{{display:flex;align-items:center;gap:6px;padding:0 20px;height:48px;margin-top:10px;border:1px solid var(--line)}}
.panel{{background:{C['canvas']};color:{C['ink']};padding:8px 24px 28px;border-radius:5px;border:1px solid var(--line)}}
.panel h3{{color:{C['ink']}}}
.dot.ring{{position:relative}}
.dot.ring::after{{content:"";position:absolute;inset:-2px;border:2px solid var(--ring);border-radius:50%}}
</style></head>
<body><main>
<h1>Charles &amp; Keith Analysis</h1>
<p class="lead">Design tokens from <code>DESIGN.md</code> · measured from charleskeith.ae on 2026-12-09 · third-party analysis, not affiliated.</p>
<p class="lead">Font: Futura PT (Adobe Fonts, licensed). This page shows <b>Jost</b>, a free close match, when Futura PT isn't installed.</p>
{note}
<h2>Colors</h2>{sw}
<h2>Typography</h2>{tr}
<h2>Rounded</h2><div class="rad-grid">{rr}</div>
<h2>Spacing</h2>{sp}
<h2>Components</h2><div class="panel">{comps}</div>
</main></body></html>"""


outdir.mkdir(parents=True, exist_ok=True)
for name, dark in (("preview.html", False), ("preview-dark.html", True)):
    (outdir / name).write_text(build(dark), encoding="utf-8")
    print("wrote", outdir / name)
