"""Nike: component samples, a sample page and the preview intro, built only from the DESIGN.md tokens passed in.
Names and prices are placeholders; product photos are plain grey squares with a line drawing, never the site's images or the Swoosh."""

FONT_LABEL = "Helvetica, then Arial (the site's own fallbacks; Helvetica Now and Nike Futura ND are not public)"
FONT_STACK = "'Helvetica Now Text',Helvetica,Arial,sans-serif"
TYPE_SAMPLES = ("Built for every mile", "Built for every mile, from the first to the last.", "£189.99")
UPPER = False
TYPE_SAMPLE_FOR = {"campaign": "JUST DO THE WORK"}  # the campaign face is set in uppercase on the site; the other headings are not
MUTED = "text-secondary"
DEFAULT_THEME = "light"
WORDMARK = "ink"

ICON = {  # simple line icons drawn here, not the site's own artwork
    "search": "<circle cx='11' cy='11' r='7'/><path d='m20 20-4-4'/>",
    "heart": "<path d='M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z'/>",
    "bag": "<path d='M5 8h14l-1 12H6z'/><path d='M9 8V6a3 3 0 0 1 6 0v2'/>",
    "chev": "<path d='m6 9 6 6 6-6'/>",
    "next": "<path d='m9 6 6 6-6 6'/>",
    "prev": "<path d='m15 6-6 6 6 6'/>",
    "sliders": "<path d='M4 7h10M18 7h2M4 17h4M12 17h8'/><circle cx='16' cy='7' r='2'/><circle cx='10' cy='17' r='2'/>",
    "shoe": "<path d='M3 15c0-3 1-6 2-7l4 3c2 1 4 1 6 1 3 0 6 1 6 3v2H3z'/><path d='M3 18h18'/>",
}


def svg(name, size=24, stroke=1.6):
    return (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='{stroke}' "
            f"stroke-linecap='round' stroke-linejoin='round' aria-hidden='true' style='flex:none'>{ICON[name]}</svg>")


def _bits(comp, tstyle, C, R, esc):
    def photo(h="auto", icon="shoe", size=96):
        return (f"<div style=\"background:{C['surface']};aspect-ratio:1/1;height:{h};width:100%;display:flex;align-items:center;justify-content:center;color:{C['text-secondary']}\">"
                f"{svg(icon, size, 1)}</div>")

    def card(badge, name, sub, price):
        b = f"<div style=\"{comp('product-badge')}\">{badge}</div>" if badge else ""
        return (f"<div class='nkcard' style='min-width:0'>{photo()}<div style='padding:12px 0 0'>{b}"
                f"<div style=\"{comp('product-name')}\">{name}</div><div style=\"{comp('product-subtitle')}\">{sub}</div>"
                f"<div style=\"{comp('product-price')};margin-top:8px\">{price}</div></div></div>")

    def sizes(labels, sold=(), hover=None, href=None):
        out = ""
        for s in labels:
            st = "size-option-disabled" if s in sold else ("size-option-hover" if s == hover else "size-option")
            edge = C["line-strong"] if s == hover else C["line"]
            deco = "text-decoration:line-through;" if s in sold else ""
            tag = f"a href='{href[s]}'" if href and s in href else "span"
            out += (f"<{tag} class='nksz' style=\"{comp(st)};width:auto;border:1px solid {edge};box-sizing:border-box;display:flex;align-items:center;"
                    f"justify-content:center;text-decoration:none;{deco}\">{s}</{tag.split()[0]}>")
        return f"<div style='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px'>{out}</div>"

    def topbar():
        return (f"<div style=\"{comp('top-bar')};display:flex;align-items:center;justify-content:flex-end;gap:12px;padding:0 24px\">"
                + f" <span style='color:{C['text-secondary']}'>|</span> ".join(f"<span>{n}</span>" for n in ("Find a Store", "Help", "Join Us", "Sign In")) + "</div>")

    def navbar():
        links = "".join(f"<span class='nknav' style=\"{comp('nav-link')};white-space:nowrap\">{n}</span>" for n in ("New", "Men", "Women", "Kids", "Sport"))
        return (f"<div style=\"{comp('nav-bar')};display:flex;align-items:center;gap:24px;padding:0 24px;box-shadow:{C['line-soft']} 0 -1px 0 0 inset\">"
                f"<b style=\"{tstyle('heading')};color:{C['ink']};flex:none\">Brand</b>"
                f"<div class='nklinks' style='flex:1;display:flex;justify-content:center;gap:24px;min-width:0;overflow:hidden'>{links}</div>"
                f"<div class='nks' style=\"{comp('search')};display:flex;align-items:center;gap:8px;padding:0 12px;box-sizing:border-box;width:180px;flex:none\">{svg('search', 20)}Search</div>"
                f"<span class='nki' style=\"{comp('icon-button')};display:inline-flex;align-items:center;justify-content:center;flex:none\">{svg('heart')}</span>"
                f"<span class='nki' style=\"{comp('icon-button')};display:inline-flex;align-items:center;justify-content:center;flex:none\">{svg('bag')}</span></div>")

    return photo, card, sizes, topbar, navbar


def parts(comp, tstyle, C, R, S, esc):
    photo, card, sizes, topbar, navbar = _bits(comp, tstyle, C, R, esc)
    iconbtn = lambda n, label: (f"<button class='b nki' aria-label='{label}' style=\"{comp('icon-button')};border:0;background:transparent;width:48px;height:48px;"
                                f"display:inline-flex;align-items:center;justify-content:center;color:{C['ink']}\">{svg(n)}</button>")
    search = (f"<div style=\"{comp('search')};display:flex;align-items:center;gap:8px;padding:0 12px;box-sizing:border-box;max-width:100%\">{svg('search', 20)}Search</div>")
    filters = "".join(f"<div style=\"{comp('filter-row')};display:flex;align-items:center;justify-content:space-between;border-top:1px solid {C['line-soft']}\">{n}{svg('chev', 20)}</div>"
                      for n in ("Gender", "Shop By Price", "Sale &amp; Offers", "Size"))
    campaign = (f"<div class='nkcamp' style=\"background:{C['ink']};padding:56px 24px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:16px\">"
                f"<div style=\"{tstyle('button')};color:{C['on-image']}\">Winter Collection</div>"
                f"<div class='nkhead' style=\"{comp('campaign-headline')};text-transform:uppercase;max-width:760px\">Built for the cold miles</div>"
                f"<div style='display:flex;gap:8px;flex-wrap:wrap;justify-content:center'>"
                f"<a href='#sample' class='b nkw' style=\"{comp('button-on-image')};text-decoration:none;display:inline-flex;align-items:center\">Shop Adults</a>"
                f"<a href='#sample' class='b nkw' style=\"{comp('button-on-image')};text-decoration:none;display:inline-flex;align-items:center\">Shop Kids</a></div></div>")
    summary = (f"<div style='width:335px;max-width:100%'><div style=\"{comp('section-title')};margin-bottom:16px\">Summary</div>"
               + "".join(f"<div style=\"{tstyle('body-relaxed')};color:{C['ink']};display:flex;justify-content:space-between;padding:4px 0\"><span>{a}</span><span>—</span></div>" for a in ("Subtotal", "Estimated Delivery"))
               + f"<div style=\"{comp('summary-total')};display:flex;justify-content:space-between;border-top:1px solid {C['line-soft']};border-bottom:1px solid {C['line-soft']};margin:12px 0 32px\"><span>Total</span><span>—</span></div>"
               + f"<button class='b' disabled style=\"{comp('button-disabled')};border:0;width:100%\">Checkout</button></div>")
    comps = f"""
    <h3>Buttons</h3>
    <div class='crow' style='align-items:center'>
      <button class='b nkp' style="{comp('button-primary')};border:0;width:300px;max-width:100%">Add to Bag</button>
      <button class='b nkf' style="{comp('button-secondary')};border:0;box-shadow:inset 0 0 0 1px {C['line']};width:300px;max-width:100%;display:inline-flex;align-items:center;justify-content:center;gap:8px">Favourite {svg('heart', 22)}</button>
      <button class='b' disabled style="{comp('button-disabled')};border:0;width:200px">Checkout</button>
    </div>
    <div class='crow' style='align-items:center;margin-top:16px'>
      <div style="background:{C['ink']};padding:20px 24px;display:flex;gap:8px;flex-wrap:wrap">
        <button class='b nkw' style="{comp('button-on-image')};border:0">Shop Adults</button><button class='b nkw' style="{comp('button-on-image')};border:0">Shop Kids</button></div>
      {iconbtn('heart', 'Favourites')}{iconbtn('bag', 'Bag')}{iconbtn('prev', 'Previous')}{iconbtn('next', 'Next')}
    </div>
    <h3>Search &amp; sizes</h3>
    <div class='crow' style='align-items:flex-start;gap:32px'>
      <div style='width:180px;max-width:100%'>{search}</div>
      <div style='width:400px;max-width:100%'>
        <div style="{tstyle('button')};color:{C['ink']};display:flex;justify-content:space-between;margin-bottom:12px"><span>Select Size</span><span style="{tstyle('footer-link')}">Size Guide</span></div>
        {sizes(['UK 6', 'UK 6.5', 'UK 7', 'UK 7.5', 'UK 8', 'UK 8.5'], sold=('UK 6.5',), hover='UK 7')}
      </div>
    </div>
    <h3>Badges &amp; filters</h3>
    <div class='crow' style='align-items:flex-start;gap:32px'>
      <div style='display:flex;flex-direction:column;gap:6px'>
        <span style="{comp('product-badge')}">Just In</span><span style="{comp('product-badge')}">Bestseller</span>
        <span style="{comp('member-offer')};margin-top:8px">Free delivery for members</span></div>
      <div style='width:240px;max-width:100%;border-bottom:1px solid {C['line-soft']}'>{filters}</div>
    </div>
    <h3>Product cards</h3>
    <div class='crow nkcards3' style='display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start'>
      {card('Just In', 'Road Runner 4', "Men's Shoes", '&pound;129.99')}{card('Bestseller', 'Trail Glide', "Women's Shoes", '&pound;109.99')}{card('', 'Court Classic', 'Older Kids&#39; Shoes', '&pound;74.99')}
    </div>
    <h3>Header &amp; bag</h3>
    <div style='border:1px solid {C['line-soft']};overflow:hidden'>{topbar()}{navbar()}</div>
    <div class='crow' style='margin-top:24px'>{summary}</div>
    """
    grid = "".join(card(b, n, s, p) for b, n, s, p in (
        ("Just In", "Road Runner 4", "Men's Shoes", "&pound;129.99"), ("Bestseller", "Street Max", "Men's Shoes", "&pound;149.99"),
        ("", "Court Classic", "Men's Shoes", "&pound;89.99"), ("Just In", "Trail Glide", "Men's Trail Shoes", "&pound;119.99"),
        ("", "Daily Trainer", "Men's Shoes", "&pound;99.99"), ("Bestseller", "Retro Low", "Men's Shoes", "&pound;109.99")))
    sample = f"""
    <p class='note' style='margin-top:0'>Sample page assembled from this file's tokens. Names, prices and the grey squares standing in for product photos are placeholders.</p>
    <div class='site' style="background:{C['canvas']};color:{C['ink']}">
      {topbar()}{navbar()}
      {campaign}
      <div style='padding:24px'>
        <div style='display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:24px;flex-wrap:wrap'>
          <div style="{comp('listing-title')}">Men's Shoes (554)</div>
          <div style="{tstyle('body')};color:{C['ink']};display:flex;gap:24px"><span style='display:inline-flex;gap:8px;align-items:center'>Hide Filters {svg('sliders', 20)}</span><span style='display:inline-flex;gap:4px;align-items:center'>Sort By {svg('chev', 18)}</span></div>
        </div>
        <div class='nkwall' style='display:grid;grid-template-columns:220px minmax(0,1fr);gap:32px'>
          <div class='nkfilters'>{''.join(f"<div style=\"{tstyle('button')};color:{C['ink']};padding:4px 0\">{n}</div>" for n in ('Lifestyle', 'Running', 'Basketball', 'Football', 'Training &amp; Gym'))}<div style='margin-top:20px;border-bottom:1px solid {C['line-soft']}'>{filters}</div></div>
          <div class='nkgrid' style='display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 16px;row-gap:32px'>{grid}</div>
        </div>
      </div>
      <div style="{comp('footer')};padding:32px 24px;border-top:1px solid {C['line-soft']};display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:24px">
        {''.join(f"<div><div style=\"{tstyle('footer-link')};color:{C['ink']};margin-bottom:12px\">{h}</div>" + ''.join(f"<div style=\"{comp('footer-link')};padding:3px 0\">{l}</div>" for l in ls) + "</div>" for h, ls in (('Resources', ('Gift Cards', 'Find a Store', 'Membership')), ('Help', ('Order Status', 'Delivery', 'Returns')), ('Company', ('About', 'News', 'Careers'))))}
      </div>
    </div>"""
    sections = [("buttons", "Buttons", "Buttons"), ("forms", "Search & Sizes", "Search &amp; sizes"), ("swatches", "Badges & Filters", "Badges &amp; filters"),
                ("tile", "Product Cards", "Product cards"), ("header", "Header & Bag", "Header &amp; bag")]
    return {"comps": comps, "sample": sample, "sections": sections}


def hero(comp, tstyle, C, R, S, esc, f):
    """The preview's intro, laid out like a Nike product page: a big grey photo square on the left, then a badge, the name,
    a grey subtitle, a price-style line, size boxes that jump to each section, a black pill and a ringed pill,
    and a Summary panel like the Bag's. Our words, their parts."""
    photo, card, sizes, topbar, navbar = _bits(comp, tstyle, C, R, esc)
    swatch = (f"<svg width='168' height='168' viewBox='0 0 30 30' aria-hidden='true'><rect x='5' y='5' width='9' height='9' rx='2' fill='{C['ink']}'/>"
              f"<rect x='16' y='5' width='9' height='9' rx='2' fill='{C['badge']}'/><rect x='5' y='16' width='9' height='9' rx='2' fill='{C['text-secondary']}'/>"
              f"<rect x='16' y='16' width='9' height='9' rx='2' fill='{C['line']}'/></svg>")
    other = f"{f['theme'].capitalize()} shown; {f['other']} behind the sun/moon icon above" if f["other"] else "Light only"
    rows = (("Collected", f["scanned"]), ("Font", "Helvetica Now, Nike Futura ND"), ("Theme", other))
    summary = ("".join(f"<div style=\"{tstyle('body-relaxed')};color:{C['ink']};display:flex;justify-content:space-between;gap:16px;padding:6px 0;border-top:1px solid {C['line-soft']}\">"
                       f"<span>{a}</span><span style='text-align:right;color:{C['text-secondary']}'>{b}</span></div>" for a, b in rows)
               + f"<div style='border-top:1px solid {C['line-soft']}'></div>")
    arrow = lambda icon, label, href: (f"<a href='{href}' class='b nki' aria-label='{label}' style=\"{comp('icon-button')};background:{C['canvas']};width:48px;height:48px;"
                                       f"box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;color:{C['ink']}\">{svg(icon)}</a>")
    # colourway-style thumbnails: one per key colour, each a link to the palette
    ways = "".join(f"<a href='#colors' class='nkway' title='{k}' aria-label='{k} colour' style=\"width:56px;height:56px;background:{C['surface']};display:flex;align-items:center;justify-content:center\">"
                   f"<i style='width:28px;height:28px;border-radius:{R['xs']};background:{C[k]};display:block'></i></a>"
                   for k in ("primary", "primary-hover", "badge", "brand-orange", "line"))
    links = {"Colors": "#colors", "Type": "#typography", "Buttons": "#buttons", "Forms": "#forms", "Cards": "#tile", "Sample": "#sample"}
    return f"""<header style='padding:32px 0 8px'>
  <div class='nkhero' style='display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;align-items:start'>
    <div class='nkpic' style="background:{C['surface']};aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;position:relative">{swatch}
      <div style='position:absolute;right:24px;bottom:24px;display:flex;gap:12px'>{arrow('prev', 'Previous section', '#colors')}{arrow('next', 'Next section', '#typography')}</div></div>
    <div style='min-width:0;max-width:400px'>
      <div style="{comp('product-badge')}">Just In</div>
      <h1 style="{comp('product-page-title')};margin:4px 0 0">{f['title']} DESIGN.md</h1>
      <div style="{comp('product-subtitle')}">Design analysis</div>
      <div style="{comp('product-page-price')};margin:16px 0 20px">{f['colors']} colours · {f['type']} type styles · {f['components']} components</div>
      <div class='nkways' style='display:flex;gap:8px;margin-bottom:32px'>{ways}</div>
      <div style="{tstyle('button')};color:{C['ink']};margin-bottom:12px">Select a section</div>
      {sizes(list(links), href=links)}
      <div style='display:flex;flex-direction:column;gap:12px;margin:32px 0'>
        <a href='index.html#apply' target='_top' class='b nkp' style="{comp('button-primary')};text-decoration:none;display:flex;align-items:center;justify-content:center;box-sizing:border-box">Use this design</a>
        <a href='#sample' class='b nkf' style="{comp('button-secondary')};box-shadow:inset 0 0 0 1px {C['line']};text-decoration:none;display:flex;align-items:center;justify-content:center;gap:8px;box-sizing:border-box">See it together {svg('heart', 22)}</a>
      </div>
      <p style="{tstyle('body-relaxed')};color:{C['ink']};margin:0 0 24px">Every colour, type style and component, measured from the live site and drawn with its own tokens.</p>
      <div style="{comp('section-title')};margin-bottom:12px">About this file</div>
      {summary}
    </div>
  </div>
</header>"""


def hover_css(C, theme):
    """Measured hover states: the black pill turns grey, white pills over photos turn light grey, round icon buttons get the
    light grey fill, a size box gets an ink edge."""
    return (f".nkp:hover{{background:{C['primary-hover']} !important}}.nkw:hover{{background:{C['on-image-hover']} !important}}"
            f".nki{{cursor:pointer}}.nki:hover{{background:{C['hover-fill']} !important}}.nkway{{outline:1px solid transparent;outline-offset:-1px}}.nkway:hover{{outline-color:{C['line-strong']}}}a.nksz:hover{{border-color:{C['line-strong']} !important}}"
            f".nkhead{{font-stretch:condensed;letter-spacing:-0.01em}}"
            f"@media(max-width:1000px){{.nkhero{{grid-template-columns:1fr !important;gap:24px !important}}.nkpic{{max-width:420px}}.nkwall{{grid-template-columns:1fr !important}}.nkfilters{{display:none}}.nklinks{{display:none !important}}}}"
            f"@media(max-width:700px){{.nkgrid,.nkcards3{{grid-template-columns:repeat(2,minmax(0,1fr)) !important}}.nkhead{{font-size:44px !important;line-height:40px !important}}.nks{{display:none !important}}}}")
