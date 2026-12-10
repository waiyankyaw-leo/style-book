"""Check DESIGN.md tokens against the live binance.com pages with Playwright, in both themes.
Usage: python -I verify_live.py DESIGN.md
Each check: page, theme, how to find one visible element, a state (rest, hover, focus), a CSS property, and the token it should equal.
Read-only: it hovers and focuses elements and switches the site's own theme toggle; it never clicks consent buttons or signs in.
"""
import re, sys, yaml
from playwright.sync_api import sync_playwright

fm = yaml.safe_load(open(sys.argv[1], encoding="utf-8").read().split("---", 2)[1])
C, T, R, K = fm["colors"], fm["typography"], fm["rounded"], fm["components"]
ref = lambda v: C[v[len("{colors."):-1]] if str(v).startswith("{colors.") else v

PAGES = {"home": "https://www.binance.com/en", "buy": "https://www.binance.com/en/crypto/buy"}
THEME_TOGGLE = (1403, 33)  # the sun/moon icon in the site header at 1440px

FIND = r"""([how]) => {
  const vis = e => { const r=e.getBoundingClientRect(), c=getComputedStyle(e); return r.width>0&&r.height>0&&c.display!=='none'&&c.visibility!=='hidden'; };
  document.querySelectorAll('[data-sbv]').forEach(e=>e.removeAttribute('data-sbv'));
  let e;
  if (how.text) { const c=[...document.querySelectorAll(how.sel||'*')].filter(vis).filter(x=>(x.innerText||'').trim().replace(/\s+/g,' ')===how.text);
    e=c.sort((a,b)=>a.getBoundingClientRect().width*a.getBoundingClientRect().height-b.getBoundingClientRect().width*b.getBoundingClientRect().height)[0]; }
  else e=[...document.querySelectorAll(how.sel)].find(vis);
  if (!e) return false;
  e.setAttribute('data-sbv','1'); return true; }"""
READ = r"""([up]) => { let e=document.querySelector('[data-sbv]'); for (let i=0;i<up;i++) e=e.parentElement;
  const c=getComputedStyle(e), r=e.getBoundingClientRect();
  return {color:c.color, backgroundColor:c.backgroundColor, borderTopColor:c.borderTopColor, borderRadius:c.borderRadius,
          fontSize:c.fontSize, fontWeight:c.fontWeight, fontFamily:c.fontFamily, opacity:c.opacity, height:Math.round(r.height)+'px'}; }"""

SIGNUP = {"text": "Sign Up", "sel": "a,button"}
LOGIN = {"text": "Log In", "sel": "a,button"}
MARKETS = {"text": "Markets", "sel": "a"}
TAB = {"text": "New Listing"}
TAB_ON = {"text": "Popular"}
ABOUT = {"text": "About", "sel": "a"}
VIEWALL = {"text": "View All"}
BODY = {"sel": "body"}
FIELD = {"sel": "input[inputmode],input[type=text],input:not([type])"}

def comp(name, key):
    return ref(K[name][key])

# (page, theme, finder, parent steps, state, property, expected, label)
CHECKS = [
    ("home", "dark", BODY, 0, "rest", "backgroundColor", C["canvas"], "page canvas"),
    ("home", "dark", BODY, 0, "rest", "fontFamily~", "BinanceNova", "font family BinanceNova"),
    ("home", "dark", SIGNUP, 0, "rest", "backgroundColor", comp("button-primary-sm", "backgroundColor"), "Sign Up fill"),
    ("home", "dark", SIGNUP, 0, "rest", "color", comp("button-primary-sm", "textColor"), "Sign Up label"),
    ("home", "dark", SIGNUP, 0, "rest", "height", K["button-primary-sm"].get("height", "32px"), "header Sign Up height"),
    ("home", "dark", SIGNUP, 0, "rest", "borderRadius", R["sm"], "header Sign Up radius"),
    ("home", "dark", SIGNUP, 0, "hover", "opacity", "0.8", "Sign Up hover fades to 80%"),
    ("home", "dark", SIGNUP, 0, "focus", "backgroundColor", comp("button-primary-focus", "backgroundColor"), "Sign Up focus fill"),
    ("home", "dark", LOGIN, 0, "rest", "backgroundColor", comp("button-secondary-sm", "backgroundColor"), "Log In fill"),
    ("home", "dark", LOGIN, 0, "hover", "opacity", "0.8", "Log In hover fades to 80%"),
    ("home", "dark", MARKETS, 0, "rest", "color", comp("nav-link", "textColor"), "nav link colour"),
    ("home", "dark", MARKETS, 0, "hover", "color", comp("nav-link-hover", "textColor"), "nav link hover"),
    ("home", "dark", TAB, 0, "rest", "color", comp("tab", "textColor"), "inactive tab colour"),
    ("home", "dark", TAB, 0, "hover", "color", comp("tab-hover", "textColor"), "tab hover"),
    ("home", "dark", TAB_ON, 0, "rest", "color", comp("tab-active", "textColor"), "active tab colour"),
    ("home", "dark", ABOUT, 0, "hover", "color", comp("footer-link-hover", "textColor"), "footer link hover"),
    ("home", "dark", VIEWALL, 0, "rest", "color", comp("view-all", "textColor"), "View All colour"),
    ("home", "dark", VIEWALL, 0, "hover", "color", comp("view-all-hover", "textColor"), "View All hover"),
    ("buy", "dark", FIELD, 3, "rest", "borderTopColor", C["line"], "amount field border"),
    ("buy", "dark", FIELD, 3, "hover", "borderTopColor", C["brand-yellow"], "amount field hover border"),
    ("home", "light", BODY, 0, "rest", "backgroundColor", C["canvas-light"], "light page canvas"),
    ("home", "light", SIGNUP, 0, "rest", "backgroundColor", C["primary"], "light Sign Up fill"),
    ("home", "light", LOGIN, 0, "rest", "backgroundColor", comp("button-secondary-sm-light", "backgroundColor"), "light Log In fill"),
    ("home", "light", MARKETS, 0, "rest", "color", comp("nav-link-light", "textColor"), "light nav link colour"),
    ("home", "light", MARKETS, 0, "hover", "color", comp("nav-link-hover-light", "textColor"), "light nav link hover"),
    ("home", "light", TAB, 0, "rest", "color", comp("tab-light", "textColor"), "light inactive tab"),
    ("home", "light", TAB, 0, "hover", "color", comp("tab-hover-light", "textColor"), "light tab hover"),
    ("home", "light", VIEWALL, 0, "rest", "color", comp("view-all-light", "textColor"), "light View All"),
    ("home", "light", VIEWALL, 0, "hover", "color", comp("view-all-hover-light", "textColor"), "light View All hover"),
    ("buy", "light", FIELD, 3, "rest", "borderTopColor", C["line-light"], "light amount field border"),
    ("buy", "light", FIELD, 3, "hover", "borderTopColor", C["brand-yellow"], "light amount field hover border"),
]


def hex_of(v):
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)", v.strip())
    if not m:
        return v.strip().lower()
    return "#%02x%02x%02x" % tuple(int(m.group(i)) for i in (1, 2, 3))


def same(actual, prop, expected):
    if prop.endswith("~"):
        return expected.lower() in str(actual).lower()
    if "olor" in prop:
        return hex_of(str(actual)) == str(expected).lower()
    if prop in ("height", "borderRadius", "fontSize"):
        return float(re.match(r"[\d.]+", actual).group()) == float(re.match(r"[\d.]+", str(expected)).group())
    return str(actual) == str(expected)


def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 900}, locale="en-US")
        for theme in ("dark", "light"):
            for name, url in PAGES.items():
                todo = [c for c in CHECKS if c[0] == name and c[1] == theme]
                if not todo:
                    continue
                page = ctx.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(7000)
                now = "light" if "light" in page.evaluate("document.body.className") else "dark"
                if now != theme:
                    page.mouse.click(*THEME_TOGGLE); page.wait_for_timeout(2500)
                for _, _, how, up, state, prop, exp, label in todo:
                    if not page.evaluate(FIND, [how]):
                        results.append((theme, label, "NOT FOUND", exp, "")); continue
                    el = page.locator("[data-sbv='1']").first
                    try:
                        el.scroll_into_view_if_needed(timeout=4000)
                        if state == "hover":
                            el.hover(timeout=4000)
                        elif state == "focus":
                            el.focus(timeout=4000); page.keyboard.press("Shift")
                        page.wait_for_timeout(450)
                        got = page.evaluate(READ, [up])[prop.rstrip("~")]
                    except Exception as ex:
                        results.append((theme, label, "ERROR", exp, str(ex)[:60])); continue
                    finally:
                        page.mouse.move(5, 890); page.evaluate("document.activeElement && document.activeElement.blur()")
                    results.append((theme, label, "PASS" if same(got, prop, exp) else "FAIL", exp, got))
                page.close()
        b.close()
    w = max(len(r[1]) for r in results)
    for theme, label, status, exp, got in results:
        print(f"{status:9} {theme:5} {label}" if status == "PASS" else f"{status:9} {theme:5} {label:<{w}}  expected {exp!s:<12} got {got}")
    bad = [r for r in results if r[2] != "PASS"]
    print(f"\n{len(results) - len(bad)}/{len(results)} passed, {len(bad)} not matching")


main()
