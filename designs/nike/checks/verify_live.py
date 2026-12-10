"""Check DESIGN.md tokens against the live nike.com UK store with Playwright.
Usage: python -I verify_live.py DESIGN.md
Read-only: it hovers elements and reads computed styles. It never signs in, adds to the bag or clicks consent buttons;
the location prompt is hidden with a style rule so it does not cover the page.
"""
import re, sys, yaml
from playwright.sync_api import sync_playwright

fm = yaml.safe_load(open(sys.argv[1], encoding="utf-8").read().split("---", 2)[1])
C, T, R, K = fm["colors"], fm["typography"], fm["rounded"], fm["components"]
ref = lambda v: C[v[len("{colors."):-1]] if str(v).startswith("{colors.") else (T[v[len("{typography."):-1]] if str(v).startswith("{typography.") else v)
comp = lambda name, key: ref(K[name][key])
typo = lambda name, key: ref(K[name]["typography"])[key]
PAGES = {"home": "https://www.nike.com/gb/", "plp": "https://www.nike.com/gb/w/mens-shoes-nik1zy7ok",
         "pdp": "https://www.nike.com/gb/t/air-jordan-4-retro-og-bred-mens-shoes-x48gKJ79/IX8180-001", "bag": "https://www.nike.com/gb/cart"}
HIDE = "[class*=modal-portal],[class*=modal-ui],.modal-wrapper{display:none!important}"

FIND = r"""([how]) => {
  const vis = e => { const r=e.getBoundingClientRect(), c=getComputedStyle(e); return r.width>0&&r.height>0&&c.display!=='none'&&c.visibility!=='hidden'; };
  document.querySelectorAll('[data-sbv]').forEach(e=>e.removeAttribute('data-sbv'));
  let e;
  if (how.text) { const c=[...document.querySelectorAll(how.sel||'*')].filter(vis).filter(x=>(x.innerText||'').trim().replace(/\s+/g,' ')===how.text);
    e=c.sort((a,b)=>a.getBoundingClientRect().width*a.getBoundingClientRect().height-b.getBoundingClientRect().width*b.getBoundingClientRect().height)[0]; }
  else e=[...document.querySelectorAll(how.sel)].find(vis);
  if (!e) return false;
  for (let i=0;i<(how.up||0);i++) e=e.parentElement;
  if (how.bgup) while (e.parentElement && getComputedStyle(e).backgroundColor==='rgba(0, 0, 0, 0)') e=e.parentElement;  // first ancestor with a fill
  e.scrollIntoView({block:'center'}); e.setAttribute('data-sbv','1'); return true; }"""
READ = r"""() => { const e=document.querySelector('[data-sbv]'), c=getComputedStyle(e), r=e.getBoundingClientRect(), b=getComputedStyle(e,'::before');
  return {color:c.color, backgroundColor:c.backgroundColor, borderRadius:c.borderRadius, fontSize:c.fontSize, fontWeight:c.fontWeight,
          fontFamily:c.fontFamily, borderTopColor:c.borderTopColor, ringColor:b.borderTopColor, textTransform:c.textTransform,
          textDecorationLine:c.textDecorationLine, boxShadow:c.boxShadow, lineHeight:c.lineHeight, placeholder:getComputedStyle(e,'::placeholder').color,
          height:Math.round(r.height)+'px', width:Math.round(r.width)+'px'}; }"""

BODY = {"sel": "body"}
UTIL = {"text": "Find a Store", "bgup": 1}
NAV = {"sel": "a.menu-hover-trigger-link"}
SEARCH = {"sel": "input.search-input"}
SEARCHBOX = {"sel": ".search-input-container"}
BAGICON = {"sel": "a[href*=cart]"}
SHOP = {"text": "Shop Adults", "sel": "a"}
SECTION = {"text": "Gifts for All", "sel": "h2"}
ICONS = {"text": "SHOP OUR ICONS", "sel": "h2"}
FOOTLINK = {"sel": "a.footer-link p"}
TITLE = {"sel": ".wall-header__title"}
BADGE = {"sel": ".product-card__messaging"}
PNAME = {"sel": ".product-card__title"}
PSUB = {"sel": ".product-card__subtitle"}
FILTER = {"sel": ".Collapsible"}
H1 = {"sel": "#pdp_product_title"}
ADD = {"text": "Add to Bag", "sel": "button"}
FAV = {"sel": "button.css-153hayi"}
SIZE = {"text": "UK 4", "sel": "label", "up": 1}
SOLD = {"text": "UK 3.5", "sel": "label", "up": 1}
SOLDLABEL = {"text": "UK 3.5", "sel": "label"}
OFFER = {"text": "Fast, Free Delivery for Nike Members", "sel": "h3"}
CHECKOUT = {"text": "Checkout", "sel": "button"}
TOTAL = {"sel": "tfoot"}
PRICE = {"sel": ".product-card__price .css-mysapi, .product-card__price [data-testid=product-price]"}
PROMO = {"sel": "[class*=dTDs_QsT], [class*=css-5sqqz9]"}
DROPDOWN = {"sel": ".footer-drop-down"}
ACCORDION = {"text": "Delivery & Returns", "sel": "details"}
PDPPRICE = {"sel": "#price-container span, [data-testid=currentPrice-container]"}

# (page, finder, state, property, expected, label)
CHECKS = [
    ("home", BODY, "rest", "backgroundColor", C["canvas"], "page canvas"),
    ("home", UTIL, "rest", "backgroundColor", comp("top-bar", "backgroundColor"), "top utility bar fill"),
    ("home", NAV, "rest", "color", comp("nav-link", "textColor"), "nav link ink"),
    ("home", NAV, "rest", "fontSize", typo("nav-link", "fontSize"), "nav link size"),
    ("home", NAV, "rest", "fontFamily~", "Helvetica Now Text Medium", "nav font Helvetica Now"),
    ("home", SEARCHBOX, "rest", "backgroundColor", comp("search", "backgroundColor"), "search fill"),
    ("home", SEARCHBOX, "rest", "borderRadius", R["lg"], "search corners"),
    ("home", SEARCH, "rest", "placeholder", comp("search", "textColor"), "search placeholder"),
    ("home", BAGICON, "hover", "backgroundColor", comp("icon-button-hover", "backgroundColor"), "icon button hover"),
    ("home", SHOP, "rest", "backgroundColor", comp("button-on-image", "backgroundColor"), "white pill over photo"),
    ("home", SHOP, "rest", "height", K["button-on-image"]["height"], "white pill height"),
    ("home", SHOP, "hover", "backgroundColor", comp("button-on-image-hover", "backgroundColor"), "white pill hover"),
    ("home", SECTION, "rest", "fontSize", T["heading"]["fontSize"], "section title size"),
    ("home", SECTION, "rest", "fontFamily~", "Helvetica Now Display", "section title Display cut"),
    ("home", ICONS, "rest", "fontFamily~", "Nike Futura ND", "campaign face"),
    ("home", ICONS, "rest", "fontSize", T["campaign"]["fontSize"], "campaign size"),
    ("home", ICONS, "rest", "textTransform", "uppercase", "campaign uppercase"),
    ("home", FOOTLINK, "rest", "color", comp("footer-link", "textColor"), "footer link grey"),
    ("home", SEARCHBOX, "rest", "width", K["search"]["width"], "search pill width"),
    ("home", PROMO, "rest", "boxShadow~", "rgb(229, 229, 229) 0px -1px 0px 0px inset", "rule under promo bar"),
    ("home", DROPDOWN, "rest", "boxShadow~", "rgba(17, 17, 17, 0.06) 0px 4px 8px 0px", "raised drop-down shadow"),
    ("plp", TITLE, "rest", "fontSize", typo("listing-title", "fontSize"), "listing title size"),
    ("plp", BADGE, "rest", "color", comp("product-badge", "textColor"), "Just In orange"),
    ("plp", PNAME, "rest", "color", comp("product-name", "textColor"), "product name ink"),
    ("plp", PNAME, "rest", "fontWeight", typo("product-name", "fontWeight"), "product name weight"),
    ("plp", PSUB, "rest", "color", comp("product-subtitle", "textColor"), "product subtitle grey"),
    ("plp", PRICE, "rest", "fontWeight", typo("product-price", "fontWeight"), "listing price weight"),
    ("plp", PRICE, "rest", "lineHeight", typo("product-price", "lineHeight"), "listing price line height"),
    ("plp", FILTER, "rest", "borderTopColor", C["line-soft"], "filter row line"),
    ("pdp", H1, "rest", "fontSize", typo("product-page-title", "fontSize"), "product page title size"),
    ("pdp", PDPPRICE, "rest", "fontWeight", typo("product-page-price", "fontWeight"), "product page price weight"),
    ("pdp", ACCORDION, "rest", "boxShadow~", "rgb(229, 229, 229) 0px -1px 0px 0px inset", "rule between accordion rows"),
    ("pdp", ADD, "rest", "backgroundColor", comp("button-primary", "backgroundColor"), "Add to Bag fill"),
    ("pdp", ADD, "rest", "height", K["button-primary"]["height"], "Add to Bag height"),
    ("pdp", ADD, "rest", "borderRadius", R["pill"], "Add to Bag corners"),
    ("pdp", ADD, "hover", "backgroundColor", comp("button-primary-hover", "backgroundColor"), "Add to Bag hover"),
    ("pdp", FAV, "rest", "ringColor", C["line"], "Favourite ring"),
    ("pdp", SIZE, "rest", "borderTopColor", C["line"], "size box border"),
    ("pdp", SIZE, "rest", "borderRadius", R["xs"], "size box corners"),
    ("pdp", SIZE, "hover", "borderTopColor", C["line-strong"], "size box hover border"),
    ("pdp", SOLD, "rest", "backgroundColor", comp("size-option-disabled", "backgroundColor"), "sold-out size fill"),
    ("pdp", SOLDLABEL, "rest", "color", comp("size-option-disabled", "textColor"), "sold-out size label"),
    ("pdp", SOLDLABEL, "rest", "textDecorationLine", "line-through", "sold-out struck through"),
    ("bag", OFFER, "rest", "color", comp("member-offer", "textColor"), "member offer orange"),
    ("bag", CHECKOUT, "rest", "backgroundColor", comp("button-disabled", "backgroundColor"), "disabled Checkout fill"),
    ("bag", CHECKOUT, "rest", "color", comp("button-disabled", "textColor"), "disabled Checkout label"),
    ("bag", TOTAL, "rest", "borderTopColor", C["line-soft"], "total rule"),
]


def rgba_hex(v):
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)", v.strip())
    if not m:
        return v.strip().lower()
    h = "#%02x%02x%02x" % tuple(int(m.group(i)) for i in (1, 2, 3))
    a = m.group(4)
    return h if a is None or float(a) == 1 else h + "%02x" % round(float(a) * 255)


def same(actual, prop, expected):
    if prop.endswith("~"):
        return expected.lower() in str(actual).lower()
    if "olor" in prop or prop == "placeholder":
        return rgba_hex(str(actual)) == str(expected).lower()
    if prop in ("textTransform", "textDecorationLine"):
        return str(actual) == expected
    num = lambda s: float(re.match(r"[\d.]+", str(s)).group())
    return abs(num(actual) - num(expected)) < 0.6


def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900}, locale="en-GB")
        for name, url in PAGES.items():
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(7000)
            page.add_style_tag(content=HIDE)
            for _, how, state, prop, exp, label in [c for c in CHECKS if c[0] == name]:
                if not page.evaluate(FIND, [how]):
                    results.append((label, "NOT FOUND", exp, "")); continue
                try:
                    if state == "hover":
                        box = page.locator("[data-sbv='1']").first.bounding_box()
                        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2); page.wait_for_timeout(700)
                    got = page.evaluate(READ)[prop.rstrip("~")]
                except Exception as ex:
                    results.append((label, "ERROR", exp, str(ex)[:60])); continue
                finally:
                    page.mouse.move(2, 2); page.wait_for_timeout(250)
                results.append((label, "PASS" if same(got, prop, exp) else "FAIL", exp, got))
            page.close()
        b.close()
    w = max(len(r[0]) for r in results)
    for label, status, exp, got in results:
        print(f"{status:9} {label}" if status == "PASS" else f"{status:9} {label:<{w}}  expected {exp!s:<12} got {got}")
    bad = [r for r in results if r[1] != "PASS"]
    print(f"\n{len(results) - len(bad)}/{len(results)} passed, {len(bad)} not matching")


main()
