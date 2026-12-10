"""Check DESIGN.md tokens against the live charleskeith.ae pages with Playwright.
Usage: python -I verify_live.py DESIGN.md
Each check: page, a JS finder for one visible element, a CSS property (or pseudo), and the token it should equal.
"""
import re, sys, json, yaml
from playwright.sync_api import sync_playwright

fm = yaml.safe_load(open(sys.argv[1], encoding="utf-8").read().split("---", 2)[1])
C, T, R, S, K = fm["colors"], fm["typography"], fm["rounded"], fm["spacing"], fm["components"]

BASE = "https://www.charleskeith.ae/ae-en"
PAGES = {
    "home": BASE,
    "plp": BASE + "/sale/bags",
    "pdp": BASE + "/CK2-10701658_BLACK-SA.html",
}


def hex_of(v):
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)", v.strip())
    if not m:
        return v.strip().lower()
    r, g, b = (int(m.group(i)) for i in (1, 2, 3))
    a = m.group(4)
    if a is not None and float(a) == 0:
        return "transparent"
    return "#%02x%02x%02x" % (r, g, b)


def num(v):
    m = re.match(r"-?[\d.]+", str(v))
    return round(float(m.group(0)), 2) if m else v


# JS helper: find first visible element matching selector (optionally filtered by exact text)
FIND = """
([sel, txt, pseudo, lax]) => {
  const vis = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && c.display !== 'none' && (lax || c.visibility !== 'hidden'); };
  let els = [...document.querySelectorAll(sel)].filter(vis);
  if (txt) els = els.filter(e => (e.innerText || '').trim().replace(/\\s+/g,' ') === txt);
  const e = els[0]; if (!e) return null;
  const c = getComputedStyle(e, pseudo || null), r = e.getBoundingClientRect();
  const o = {}; for (const p of ['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing','color','backgroundColor',
    'borderTopColor','borderTopWidth','borderRadius','paddingTop','paddingRight','paddingBottom','paddingLeft','boxShadow',
    'textTransform','textDecorationLine','width','height','columnGap','rowGap','opacity','borderBottomColor','borderBottomWidth'])
    o[p] = c[p];
  o.h = Math.round(r.height*10)/10; o.w = Math.round(r.width*10)/10; return o;
}
"""

# (page, selector, exact-text or None, pseudo or None, property, expected, label)
def t(name, prop):
    return T[name][prop]

CHECKS = [
    # ---- homepage
    ("home", "body", None, None, "fontFamily~", "futura-pt", "font family is futura-pt"),
    ("home", "body", None, None, "fontSize", t("body", "fontSize"), "typography.body size"),
    ("home", "body", None, None, "lineHeight", "22.5px", "typography.body line height (1.5 x 15)"),
    ("home", "body", None, None, "color", C["ink"], "colors.ink body text"),
    ("home", "body", None, None, "backgroundColor", C["canvas"], "colors.canvas"),
    ("home", ".js-header_banner", None, None, "backgroundColor", C["surface-promo"], "colors.surface-promo (announcement bar)"),
    ("home", "h1", None, None, "fontSize", (t("hero-title", "fontSize"), t("hero-title-lg", "fontSize")), "hero-title size (32px or 38px by campaign)"),
    ("home", "h1", None, None, "lineHeight", (t("hero-title", "lineHeight"), t("hero-title-lg", "lineHeight")), "hero-title line height (1.2 x size)"),
    ("home", "h1", None, None, "fontWeight", str(t("hero-title", "fontWeight")), "hero-title weight"),
    ("home", "h1", None, None, "letterSpacing", t("hero-title", "letterSpacing"), "hero-title letter spacing"),
    ("home", "h2.homepage_2023_banner-title", None, None, "lineHeight", t("banner-title", "lineHeight"), "banner-title line height"),
    ("home", ".nav-link.m_level-link", "NEW IN", None, "color", C["ink-nav"], "colors.ink-nav (nav link)"),
    ("home", ".nav-link.m_level-link", "NEW IN", None, "fontSize", t("nav", "fontSize"), "typography.nav size"),
    ("home", ".nav-link.m_level-link", "NEW IN", None, "textTransform", "uppercase", "nav uppercase"),
    ("home", ".category_block", None, None, "backgroundColor", C["tile"], "colors.tile (category tile)"),
    ("home", ".shopping_with_us", None, None, "backgroundColor", C["surface-soft"], "colors.surface-soft (strip)"),
    ("home", ".shopping_with_us-list", None, None, "textTransform", "uppercase", "strip uppercase"),
    ("home", ".page_header", None, None, "boxShadow~", "rgba(0, 0, 0, 0.1) 0px 3px 3px 0px", "header shadow"),
    ("home", ".page_header", None, None, "backgroundColor", C["canvas"], "header background"),
    ("home", ".page_footer .heading_title", None, None, "fontWeight", str(t("footer-heading", "fontWeight")), "footer heading weight"),
    ("home", ".page_footer .heading_title", None, None, "letterSpacing", "0.6px", "footer heading tracking (0.04em)"),
    ("home", ".page_footer .heading_title", None, None, "textTransform", "uppercase", "footer heading uppercase"),
    ("home", ".product-tile .btn-primary--hover", None, None, "backgroundColor", C["primary"], "button-primary background"),
    ("home", ".product-tile .btn-primary--hover", None, None, "color", C["on-primary"], "button-primary text"),
    ("home", ".product-tile .btn-primary--hover", None, None, "borderRadius", R["base"], "button radius = rounded.base"),
    ("home", ".product-tile .btn-primary--hover", None, None, "height", "41.5px", "button height 41.5px"),
    ("home", ".product-tile .btn-primary--hover", None, None, "paddingTop", "10px", "button padding-y"),
    ("home", ".product-tile .btn-primary--hover", None, None, "paddingLeft", "15px", "button padding-x"),
    ("home", ".product-tile .btn-primary--hover", None, None, "textTransform", "uppercase", "button uppercase"),
    ("home", ".product-tile .js-product_tile-name-text", None, None, "fontSize", t("product-name", "fontSize"), "product-name size on home"),
    # ---- cookie consent (first visit)
    ("home", ".sticky_cookie-wrapper", None, None, "backgroundColor", C["canvas"], "cookie card background"),
    ("home", ".sticky_cookie-wrapper", None, None, "borderRadius", R["base"], "cookie card radius"),
    ("home", ".sticky_cookie-wrapper", None, None, "borderTopColor", C["border-strong"], "cookie card border color"),
    ("home", ".sticky_cookie-wrapper", None, None, "width", "648px", "cookie card width"),
    ("home", ".revamped_sticky_cookie-hint", None, None, "lineHeight", T["body-relaxed"]["lineHeight"], "cookie text line height"),
    ("home", ".revamped_sticky_cookie-buttons .btn-primary", "ACCEPT", None, "backgroundColor", C["primary"], "cookie ACCEPT fill"),
    ("home", ".revamped_sticky_cookie-buttons .btn-primary", "ACCEPT", None, "borderRadius", R["base"], "cookie ACCEPT radius"),
    ("home", ".revamped_sticky_cookie-buttons .btn-primary", "ACCEPT", None, "height", "41.5px", "cookie ACCEPT height"),
    # ---- listing
    ("plp", ".product-grid", None, None, "columnGap", "3px", "listing grid column gap = image-gap"),
    ("plp", ".product-grid", None, None, "rowGap", "30px", "listing grid row gap"),
    ("plp", ".product_revamped_list-category_header", None, None, "fontSize", t("plp-title", "fontSize"), "plp-title size (rendered)"),
    ("plp", ".product_revamped_list-category_header", None, None, "fontWeight", "700", "plp-title weight"),
    ("plp", ".product_revamped_list-subtitle", None, None, "color", C["text-muted"], "listing intro color"),
    ("plp", ".product_tile .js-product_tile-name-text", None, None, "fontSize", "15px", "product-name size on listing"),
    ("plp", ".product_tile .sales-discount", None, None, "color", C["sale-discount"], "colors.sale-discount (sale price)"),
    ("plp", ".product_tile .sales-discount", None, None, "fontWeight", str(t("price-sale", "fontWeight")), "price-sale weight"),
    ("plp", ".product_tile .strike-through", None, None, "textDecorationLine", "line-through", "original price struck through"),
    ("plp", ".product_tile .discount_percentage", None, None, "fontSize", t("discount-label", "fontSize"), "discount-label size"),
    ("plp", ".product_tile .discount_percentage", None, None, "color", C["sale-discount"], "discount-label color"),
    ("plp", ".product_tile .btn-primary--hover", None, None, "backgroundColor", C["primary"], "tile button fill"),
    ("plp", ".product_tile .btn-primary--hover", None, None, "borderRadius", R["base"], "tile button radius"),
    ("plp", ".product_revamped_list-toggle_switch.active", None, None, "color", C["ink"], "view toggle active color"),
    ("plp", ".product_revamped_list-toggle_switch:not(.active)", None, None, "color", C["text-muted"], "view toggle inactive color"),
    ("plp", ".plp-revamped-paging__label", None, None, "color", C["text-muted"], "result count color"),
    ("plp", ".product_revamped_list-filter_button_text", None, None, "fontWeight", "700", "FILTER weight"),
    ("plp", ".product_revamped_list-filter_button_text", None, None, "textTransform", "uppercase", "FILTER uppercase"),
    # ---- product page
    ("pdp", "h1.product-name", None, None, "fontSize", t("pdp-title", "fontSize"), "pdp-title size"),
    ("pdp", "h1.product-name", None, None, "fontWeight", str(t("pdp-title", "fontWeight")), "pdp-title weight"),
    ("pdp", ".price .strike-through", None, None, "fontSize", t("pdp-price", "fontSize"), "pdp original price size"),
    ("pdp", ".price .strike-through", None, None, "textDecorationLine", "line-through", "pdp original price struck through"),
    ("pdp", ".price .sales-discount", None, None, "color", C["sale-discount"], "pdp sale price color"),
    ("pdp", ".price .sales-discount", None, None, "fontSize", t("pdp-price", "fontSize"), "pdp sale price size"),
    ("pdp", ".discount_percentage", None, None, "fontSize", t("discount-label", "fontSize"), "pdp discount label size"),
    ("pdp", ".attribute-name.color", None, None, "color", C["ink-nav"], "attribute label color"),
    ("pdp", ".attribute-text_value.selected-color", None, None, "fontWeight", "700", "attribute value weight"),
    ("pdp", ".color-value", None, None, "width", "20px", "color swatch 20px"),
    ("pdp", ".color-value", None, None, "borderRadius", R["swatch"], "color swatch radius"),
    ("pdp", ".size-value", None, None, "width", "50px", "size swatch width"),
    ("pdp", ".size-value", None, None, "height", "30px", "size swatch height"),
    ("pdp", ".size-value", None, None, "borderRadius", R["base"], "size swatch radius"),
    ("pdp", ".size-value", None, "::after", "borderTopWidth", "2px", "selected size ring 2px"),
    ("pdp", ".size-value", None, "::after", "borderTopColor", "#000000", "selected size ring black"),
    ("pdp", ".availability-badge", None, None, "color", C["stock-ok"], "stock-ok text"),
    ("pdp", ".availability-badge", None, None, "backgroundColor", C["stock-ok-bg"], "stock-ok background"),
    ("pdp", ".availability-badge", None, None, "fontSize", t("availability", "fontSize"), "availability size"),
    ("pdp", ".availability-badge", None, None, "borderRadius", R["badge"], "availability radius"),
    ("pdp", ".size_guide-link", None, None, "color", C["text-muted"], "size guide color"),
    ("pdp", ".pdp-visual_search_button", None, None, "borderRadius", R["pill-lg"], "shop-similar radius"),
    ("pdp", ".pdp_info_accordion-title", None, None, "fontWeight", str(t("accordion-title", "fontWeight")), "accordion weight"),
    ("pdp", ".pdp_info_accordion-title", None, None, "color", C["ink-nav"], "accordion color"),
    ("pdp", "button.btn-block.btn-primary--hover", "ADD TO BAG", None, "height", "40px", "pdp add-to-bag height"),
    ("pdp", "button.btn-block.btn-primary--hover", "ADD TO BAG", None, "backgroundColor", C["primary"], "pdp add-to-bag fill"),
]


def check(actual, prop, expected):
    if isinstance(expected, tuple):
        return any(check(actual, prop, e) for e in expected)
    if prop.endswith("~"):
        return expected.lower() in str(actual).lower()
    if prop in ("color", "backgroundColor", "borderTopColor"):
        return hex_of(str(actual)) == str(expected).lower()
    if prop in ("fontSize", "lineHeight", "letterSpacing", "width", "height", "columnGap", "rowGap",
                "paddingTop", "paddingLeft", "borderTopWidth", "borderRadius"):
        return num(actual) == num(expected)
    return str(actual) == str(expected)


def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1920, "height": 1080}, locale="en-AE")
        for name, url in PAGES.items():
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(2500)
            h = page.evaluate("document.documentElement.scrollHeight")
            for y in range(0, min(h, 7000), 600):  # trigger lazy content
                page.evaluate(f"scrollTo(0,{y})")
                page.wait_for_timeout(180)
            page.evaluate("scrollTo(0,0)")
            page.wait_for_timeout(600)
            hidden = False
            for pg, sel, txt, pseudo, prop, exp, label in sorted(CHECKS, key=lambda c: "cookie" not in c[6]):
                if pg != name:
                    continue
                if not hidden and "cookie" not in label:
                    # read-only: hide the consent overlay in this throwaway browser so the page below it can be measured
                    page.evaluate("for (const s of ['#overlay','.sticky_cookie']) { const e=document.querySelector(s); if (e) e.style.display='none'; }")
                    hidden = True
                got = page.evaluate(FIND, [sel, txt, pseudo, 'btn-primary--hover' in sel])
                p0 = prop.rstrip("~")
                if got is None:
                    results.append((pg, label, "NOT FOUND", exp, sel)); continue
                actual = got.get(p0, got.get("h") if p0 == "height" else None)
                if p0 == "height":
                    actual = got["height"]
                if p0 == "width" and pseudo is None:
                    actual = got["width"]
                ok = check(actual, prop, exp)
                results.append((pg, label, "PASS" if ok else "FAIL", exp, actual))
            page.close()
        b.close()
    w = max(len(r[1]) for r in results)
    for pg, label, status, exp, act in results:
        print(f"{status:9} {pg:5} {label:<{w}}  expected {exp!s:<32} got {act}" if status != "PASS" else f"{status:9} {pg:5} {label}")
    n = len(results)
    bad = [r for r in results if r[2] != "PASS"]
    print(f"\n{n - len(bad)}/{n} passed, {len(bad)} not matching")


main()
