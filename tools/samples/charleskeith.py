"""Charles & Keith: component samples and the sample storefront for the preview page.
Every value comes from the DESIGN.md tokens passed in; product names and prices are placeholders."""


FONT_LABEL = "Futura PT"
FONT_STACK = "'futura-pt','Jost',-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
FONT_CSS = "https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&display=swap"
TYPE_SAMPLES = ("Charles &amp; Keith", "Quilted Chain Bucket Bag", "Quilted Chain Bucket Bag")
UPPER = True  # the site sets navigation, buttons and labels in capitals


def parts(comp, tstyle, C, R, S, esc):
    btn = lambda n, label, extra="": f"<button class='b' style=\"{comp(n)};border:1px solid {C['primary'] if n != 'button-secondary' and n != 'button-secondary-hover' else C['secondary']};text-transform:uppercase;{extra}\">{label}</button>"
    comps = f"""
    <h3>Buttons</h3>
    <div class='crow'>
      {btn('button-primary','Add to bag')}
      {btn('button-primary-active','Pressed')}
      {btn('button-outline','Outline','background:transparent;')}
      {btn('button-outline-hover','Outline hover')}
      {btn('button-secondary','Secondary')}
      {btn('button-secondary-hover','Secondary hover')}
      <button class='b' style="{comp('button-signup')};border:1px solid {C['ink']};text-transform:uppercase">Sign up</button>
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
        <button class='b' style="{comp('button-primary')};border:1px solid {C['primary']};width:100%;text-transform:uppercase;margin-top:10px">Add to bag</button>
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
    sections = [("buttons", "Button Variants", "Buttons"), ("forms", "Form Elements", "Inputs"),
                ("sale", "Sale Price Group", "Sale price group"), ("swatches", "Swatches & Badges", "Swatches &amp; badges"),
                ("tile", "Product Tile", "Product tile"), ("header", "Header & Strips", "Header &amp; strips")]
    return {"comps": comps, "sample": sample, "sections": sections}


def hero(comp, tstyle, C, R, S, esc, f):
    """The preview's intro, laid out like the storefront: the announcement bar, a campaign banner with the
    capital hero title and the shop's two button styles, and the product page's accordion for the facts. Our words."""
    def row(title, body, open_=False):
        return (f"<details{' open' if open_ else ''} class='ckacc' style=\"border-bottom:1px solid {C['secondary']}\">"
                f"<summary style=\"{comp('accordion-title')};display:flex;justify-content:space-between;align-items:center;padding:14px 0;cursor:pointer;list-style:none\">{title}<span aria-hidden='true'>+</span></summary>"
                f"<p style=\"{tstyle('body')};color:{C['ink']};margin:0 0 14px\">{body}</p></details>")
    facts = (row("Collected", f"{f['scanned']}", True)
             + row("Font", "Futura PT sets every word, from the largest campaign title to the smallest badge.")
             + row("Theme", "Light only. The storefront has no dark theme.")
             + row("What is inside", f"{f['colors']} colors, {f['type']} type styles and {f['components']} components.")
             + row("Not measured", "Listed under Known Gaps at the end of the file."))
    return f"""<header style="margin:0 0 8px">
  <div style="{comp('announcement-bar')};display:flex;align-items:center;justify-content:center;text-align:center;height:auto;min-height:40px;padding:8px 16px">Every colour, type style and component, in one DESIGN.md</div>
  <div class='phero' style="padding:28px 0 0">
    <div class='ckban' style="background:{C['tile']};min-height:420px;display:flex;align-items:flex-end">
      <div style="background:{C['canvas']};padding:28px 32px;max-width:440px">
        <div style="{tstyle('hero-title-lg')};text-transform:uppercase;color:{C['ink']}">{f['title']}</div>
        <div style="{tstyle('h5')};text-transform:uppercase;color:{C['ink']};margin:4px 0 14px">Design analysis</div>
        <p style="{tstyle('body')};color:{C['ink']};margin:0 0 20px">The storefront's colours, type and components, drawn with its own tokens.</p>
        <div style='display:flex;gap:10px;flex-wrap:wrap'>
          <a href='index.html#apply' target='_top' class='b' style="{comp('button-primary')};border:1px solid {C['primary']};text-transform:uppercase;text-decoration:none">Use this design</a>
          <a href='#sample' class='b' style="{comp('button-outline')};border:1px solid {C['primary']};text-transform:uppercase;text-decoration:none;display:inline-flex;align-items:center">See it together</a>
        </div>
      </div>
    </div>
    <div>
      <div style="{comp('section-title')};text-transform:uppercase;border-bottom:1px solid {C['secondary']};padding-bottom:8px">About this file</div>
      {facts}
    </div>
  </div>
</header>"""
