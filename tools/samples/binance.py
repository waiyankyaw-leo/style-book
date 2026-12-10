"""Binance: component samples and a sample page for the preview.
Every value comes from the DESIGN.md tokens passed in; coin prices and counts are placeholders."""

FONT_LABEL = "BinanceNova (not public; Arial is the site's own fallback)"
FONT_STACK = "BinanceNova,Arial,sans-serif"
FONT_CSS = ""
TYPE_SAMPLES = ("Buy BTC with USD", "Trade on the go. Anywhere, anytime.", "BTC/USDT  +1.62%")
UPPER = False
# The site ships two themes (header toggle). Light-theme pages swap each dark token for its light value,
# paired by the site's own variable: e.g. --color-BasicBg is canvas in dark and canvas-light in light.
THEMES = {"light": {
    "canvas": "canvas-light", "canvas-deep": "surface-light", "card": "surface-light", "card-alt": "canvas-light",
    "secondary-button": "secondary-button-light", "line": "line-light", "divider": "divider-light",
    "input-line": "input-line-light", "text": "text-light", "text-secondary": "text-secondary-light",
    "text-tertiary": "text-tertiary-light", "text-disabled": "text-disabled-light", "on-primary": "text-light"}}
DEFAULT_THEME = "dark"
WORDMARK = "brand-yellow"  # the site sets its name in #F0B90B in the header


def parts(comp, tstyle, C, R, S, esc):
    row = "display:flex;align-items:center;justify-content:flex-start;width:100%;box-sizing:border-box"
    coins = [("BTC", "Bitcoin", "48,177.42", "-0.86%"), ("ETH", "Ethereum", "1,472.89", "+1.62%"),
             ("BNB", "BNB", "446.80", "-0.56%"), ("SOL", "Solana", "98.14", "+2.31%")]

    def mrow(sym, name, price, chg):
        up = chg.startswith("+")
        return (f"<div style=\"{comp('market-row')};{row};background:transparent;gap:10px;padding:0\">"
                f"<i style='width:24px;height:24px;border-radius:50%;background:{C['brand-yellow']};flex:none'></i>"
                f"<span style=\"{tstyle('coin-symbol')};color:{C['text']}\">{sym}</span>"
                f"<span style=\"{tstyle('body')};color:{C['text-secondary']};overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0\">{name}</span>"
                f"<span style=\"{tstyle('body-lg')};color:{C['text']};margin-left:auto;flex:none;text-align:right\">${price}</span>"
                f"<span style=\"{comp('price-up' if up else 'price-down')};flex:none;width:64px;text-align:right\">{chg}</span></div>")

    def tabs():
        t = f"<span style=\"{comp('tab-active')};background:transparent;flex-direction:column;gap:6px\">Popular<i style='width:16px;height:3px;background:{C['primary']}'></i></span>"
        for n in ("New Listing", "Stocks", "Futures"):
            t += f"<span style=\"{comp('tab')};background:transparent;align-items:flex-start\">{n}</span>"
        return f"<div style='display:flex;flex-wrap:wrap;column-gap:24px'>{t}<span style=\"{tstyle('body')};color:{C['text-tertiary']};margin-left:auto;align-self:center\">View All ›</span></div>"

    market_card = f"<div style=\"{comp('market-card')};max-width:530px;width:100%;min-width:0\">{tabs()}{''.join(mrow(*c) for c in coins)}</div>"

    def field(label, amount, unit):
        return (f"<div style=\"{comp('amount-field')};{row};flex-direction:column;align-items:stretch;justify-content:center;border:1px solid {C['line']};gap:4px\">"
                f"<span style=\"{tstyle('body')};color:{C['text']}\">{label}</span>"
                f"<span style='display:flex;justify-content:space-between'><span style=\"{tstyle('amount')};color:{C['text-tertiary']}\">{amount}</span>"
                f"<span style=\"{tstyle('coin-symbol')};color:{C['text']}\">{unit}</span></span></div>")

    buy_card = (f"<div style=\"{comp('buy-card')};max-width:484px;width:100%;border:1px solid {C['line']};display:flex;flex-direction:column;gap:12px\">"
                f"<div style='display:flex;gap:20px'><span style=\"{tstyle('faq-question')};font-weight:600;color:{C['text']}\">Buy</span>"
                f"<span style=\"{tstyle('faq-question')};font-weight:600;color:{C['text-disabled']}\">Sell</span></div>"
                f"{field('Spend', '15 - 20000', 'USD')}{field('Receive', '0.00', 'BTC')}"
                f"<button class='b bp' style=\"{comp('button-primary-lg')};border:0;width:100%\">Log In/Sign Up</button></div>")

    comps = f"""
    <h3>Buttons</h3>
    <div class='crow' style='align-items:center'>
      <button class='b bp' style="{comp('button-primary')};border:0">Sign Up</button>
      <button class='b bp' style="{comp('button-primary-sm')};border:0">Sign Up</button>
      <button class='b' style="{comp('button-secondary-sm')};border:0">Log In</button>
      <button class='b bp' style="{comp('button-primary-lg')};border:0;width:280px">Log In/Sign Up</button>
    </div>
    <h3>Inputs</h3>
    <div class='crow'>
      <div class='inp' style="{comp('text-field')};border:1px solid {C['input-line']};color:{C['text-tertiary']};width:281px">Email/Phone number</div>
      <div style='width:428px;max-width:100%'>{field('Spend', '15 - 20000', 'USD')}</div>
    </div>
    <h3>Market rows</h3>
    <div style="background:{C['canvas']};max-width:620px">{''.join(mrow(*c) for c in coins[:3])}</div>
    <h3>Tabs &amp; badges</h3>
    <div class='crow' style='align-items:center;gap:28px'>
      <div style="background:{C['card']};padding:8px 20px;border-radius:{R['md']};max-width:100%">{tabs()}</div>
      <span style="{comp('badge-new')}">New</span>
    </div>
    <h3>Cards</h3>
    <div class='crow'>{market_card}{buy_card}</div>
    <h3>Header &amp; footer</h3>
    <div style="{comp('header')};display:flex;align-items:center;gap:24px;padding:0 24px;border:1px solid {C['line']}">
      <b style="color:{C['brand-yellow']};font-size:20px;letter-spacing:.02em">BRAND</b>
      <span class='navl'>Buy Crypto</span><span class='navl'>Markets</span><span class='navl'>Trade</span>
      <span style='margin-left:auto'></span>
      <button class='b' style="{comp('button-secondary-sm')};border:0">Log In</button>
      <button class='b bp' style="{comp('button-primary-sm')};border:0">Sign Up</button>
    </div>
    <div style="{comp('footer')};padding:32px 24px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;border:1px solid {C['line']};border-top:0">
      {''.join(f"<div><div style=\"{tstyle('footer-heading')};color:{C['text']};margin-bottom:10px\">{h}</div><div style='line-height:2'>{l}</div></div>" for h, l in (("About", "About us<br>Careers"), ("Products", "Exchange<br>Buy Crypto"), ("Support", "Help Center<br>Fees")))}
    </div>
    """

    sample = f"""
    <p class='note' style='margin-top:0'>Sample page assembled from this file's tokens. Coin prices and the user count are placeholders, not live data.</p>
    <div class='site' style="background:{C['canvas']};color:{C['text']}">
      <div style="{comp('header')};display:flex;align-items:center;gap:24px;padding:0 24px">
        <b style="color:{C['brand-yellow']};font-size:20px">BRAND</b><span class='navl'>Buy Crypto</span><span class='navl'>Markets</span><span class='navl'>Trade</span>
        <span style='margin-left:auto'></span>
        <button class='b' style="{comp('button-secondary-sm')};border:0">Log In</button><button class='b bp' style="{comp('button-primary-sm')};border:0">Sign Up</button>
      </div>
      <div class='phero'>
        <div>
          <div class='hn' style="{tstyle('hero-number')};color:{C['brand-yellow']}">120,000,000</div>
          <div class='hn' style="{tstyle('hero-number')}">USERS TRUST US</div>
          <div style="{tstyle('hero-sub')};margin:16px 0 32px">A place to buy and trade crypto</div>
          <div style='display:flex;gap:12px;flex-wrap:wrap'>
            <div class='inp' style="{comp('text-field')};border:1px solid {C['input-line']};color:{C['text-tertiary']};width:281px">Email/Phone number</div>
            <button class='b bp' style="{comp('button-primary')};border:0;width:180px">Sign Up</button>
          </div>
        </div>
        {market_card}
      </div>
      <div class='sec' style='display:flex;flex-direction:column;align-items:center;gap:24px'>
        <div style="{tstyle('section-title')}">Buy crypto in two steps</div>
        {buy_card}
      </div>
    </div>"""
    sections = [("buttons", "Button Variants", "Buttons"), ("forms", "Form Elements", "Inputs"),
                ("sale", "Price Direction", "Market rows"), ("swatches", "Tabs & Badges", "Tabs &amp; badges"),
                ("tile", "Cards", "Cards"), ("header", "Header & Footer", "Header &amp; footer")]
    return {"comps": comps, "sample": sample, "sections": sections}



def hero(comp, tstyle, C, R, S, esc, f):
    """The preview's intro, laid out like the site's homepage hero: a yellow number over white capitals,
    two stats, a field with a yellow button, and the markets and news cards on the right. Our words, their parts."""
    row = "display:flex;align-items:center;justify-content:flex-start;width:100%;box-sizing:border-box;gap:10px;background:transparent;padding:0;height:48px"
    def crow(key, plain, role, up=None):
        tone = C["buy"] if up is True else C["sell"] if up is False else C["text-tertiary"]
        return (f"<div style=\"{comp('market-row')};{row}\"><i style='width:24px;height:24px;border-radius:50%;background:{C[key]};flex:none;box-shadow:inset 0 0 0 1px {C['line']}'></i>"
                f"<span style=\"{tstyle('coin-symbol')};color:{C['text']};white-space:nowrap\">{key}</span>"
                f"<span class='cn' style=\"{tstyle('body')};color:{C['text-secondary']};overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0\">{plain}</span>"
                f"<span style=\"{tstyle('coin-symbol')};color:{C['text']};margin-left:auto;flex:none\">{C[key].upper()}</span>"
                f"<span style=\"{tstyle('body-lg')};color:{tone};width:88px;flex:none;text-align:right\">{role}</span></div>")
    tabs = (f"<div style='display:flex;flex-wrap:wrap;column-gap:24px;align-items:flex-start'>"
            f"<span style=\"{comp('tab-active')};background:transparent;flex-direction:column;gap:6px\">Colors<i style='width:16px;height:3px;background:{C['primary']}'></i></span>"
            f"<a href='#typography' style=\"{comp('tab')};background:transparent;text-decoration:none;flex-direction:column;gap:6px\">Type<i style='width:16px;height:3px'></i></a>"
            f"<a href='#buttons' style=\"{comp('tab')};background:transparent;text-decoration:none;flex-direction:column;gap:6px\">Components<i style='width:16px;height:3px'></i></a>"
            f"<a href='#colors' style=\"{tstyle('body')};color:{C['text-tertiary']};margin-left:auto;align-self:center;text-decoration:none\">View All ›</a></div>")
    colors = (crow("primary", "Button Yellow", "Action") + crow("brand-yellow", "Brand Yellow", "Numbers")
              + crow("canvas", "Page", "Surface") + crow("buy", "Up", "+ Up", True) + crow("sell", "Down", "− Down", False))
    notes = [f"Collected {f['scanned']}",
             f"Font: BinanceNova is not public, so this page uses Arial, the site's own fallback",
             (f"The site ships a {f['other']} theme too: switch with the sun/moon icon above" if f["other"] else ""),
             "What was not measured is listed under Known Gaps in the file"]
    news = "".join(f"<p style=\"{tstyle('body-lg')};color:{C['text']};margin:0 0 14px\">{n}</p>" for n in notes if n)
    def stat(n, label):
        return (f"<div style='text-align:center'>"
                f"<div style=\"{tstyle('section-title')};font-weight:700;line-height:1;color:{C['brand-yellow']}\">{n}</div>"
                f"<div style=\"{tstyle('button')};color:{C['brand-yellow']}\">{label}</div></div>")
    return f"""<header class='phero' style="padding:32px 0 8px">
  <div>
    <div class='hn' style="{tstyle('hero-number')};color:{C['brand-yellow']}">{f['colors']}</div>
    <div class='hn' style="{tstyle('hero-number')};color:{C['text']}">COLORS<br>MEASURED</div>
    <p style="{tstyle('hero-sub')};color:{C['text']};margin:12px 0 28px">The {f['title']} design system, in one DESIGN.md</p>
    <div style='display:flex;gap:28px;flex-wrap:wrap;margin-bottom:40px'>{stat(f['type'], 'Type styles')}{stat(f['components'], 'Components')}</div>
    <div style='display:flex;gap:12px;flex-wrap:wrap'>
      <div class='inp' style="{comp('text-field')};border:1px solid {C['input-line']};color:{C['text-secondary']};width:281px;max-width:100%;{tstyle('body')}">Add DESIGN.md to your project</div>
      <a href='index.html#apply' target='_top' class='b bp' style="{comp('button-primary')};text-decoration:none;width:180px">Use this design</a>
    </div>
  </div>
  <div style='display:flex;flex-direction:column;gap:16px;min-width:0'>
    <div style="{comp('market-card')};min-width:0">{tabs}{colors}</div>
    <div style="{comp('market-card')};padding:20px 24px 8px;min-width:0">
      <div style='display:flex;justify-content:space-between;margin-bottom:16px'><span style="{tstyle('coin-symbol')};color:{C['text']}">About this file</span><a href='index.html' target='_top' style="{tstyle('body')};color:{C['text-tertiary']};text-decoration:none">DESIGN.md ›</a></div>
      {news}
    </div>
  </div>
</header>"""


def hover_css(C, theme):
    """Measured hover and focus states, so the preview reacts the way the site does."""
    link = C.get("link-light", C["brand-yellow"]) if theme == "light" else C["brand-yellow"]
    return (f".b:hover{{opacity:.8}}.b.bp:focus-visible{{background:{C['brand-yellow']} !important;outline:none}}"
            f".inp:hover,.inp:focus-within{{border-color:{C['brand-yellow']} !important}}.navl{{cursor:pointer}}.navl:hover{{color:{link}}}")
