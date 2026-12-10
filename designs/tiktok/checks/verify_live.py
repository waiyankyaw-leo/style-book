"""Check DESIGN.md tokens against the live tiktok.com Explore and profile pages with Playwright, in both themes.
Usage: python -I verify_live.py DESIGN.md
The site follows the device's light or dark setting, so each theme gets its own browser context (color_scheme).
Read-only: it hovers elements and reads computed styles; it never signs in, follows or clicks consent buttons.
"""
import re, sys, yaml
from playwright.sync_api import sync_playwright

fm = yaml.safe_load(open(sys.argv[1], encoding="utf-8").read().split("---", 2)[1])
C, T, R, K = fm["colors"], fm["typography"], fm["rounded"], fm["components"]
ref = lambda v: C[v[len("{colors."):-1]] if str(v).startswith("{colors.") else v
comp = lambda name, key: ref(K[name][key])
PAGES = {"explore": "https://www.tiktok.com/explore", "profile": "https://www.tiktok.com/@tiktok"}

FIND = r"""([how]) => {
  const vis = e => { const r=e.getBoundingClientRect(), c=getComputedStyle(e); return r.width>0&&r.height>0&&c.display!=='none'&&c.visibility!=='hidden'; };
  document.querySelectorAll('[data-sbv]').forEach(e=>e.removeAttribute('data-sbv'));
  let e;
  if (how.text) { const c=[...document.querySelectorAll(how.sel||'*')].filter(vis).filter(x=>(x.innerText||'').trim().replace(/\s+/g,' ')===how.text);
    e=c.sort((a,b)=>a.getBoundingClientRect().width*a.getBoundingClientRect().height-b.getBoundingClientRect().width*b.getBoundingClientRect().height)[0]; }
  else e=[...document.querySelectorAll(how.sel)].find(vis);
  if (!e) return false;
  if (how.leaf) while (e.children.length===1 && (e.children[0].innerText||'').trim()===(e.innerText||'').trim()) e=e.children[0];
  if (how.layer) e=e.closest('[class*=tux-interaction-container]') || e;  // TUX draws the fill on this wrapper
  for (let i=0;i<(how.up||0);i++) e=e.parentElement;
  e.setAttribute('data-sbv','1'); return true; }"""
READ = r"""() => { const e=document.querySelector('[data-sbv]'), c=getComputedStyle(e), r=e.getBoundingClientRect();
  return {color:c.color, backgroundColor:c.backgroundColor, borderRadius:c.borderRadius, fontSize:c.fontSize, fontWeight:c.fontWeight,
          fontFamily:c.fontFamily, height:Math.round(r.height)+'px', width:Math.round(r.width)+'px'}; }"""

BODY = {"sel": "body"}
LOGIN = {"text": "Log in", "sel": "button"}
FORYOU = {"text": "For You"}
FORYOU_ROW = {"text": "For You", "up": 2}
EXPLORE = {"text": "Explore"}
CHIP_ON = {"text": "All", "layer": 1}
CHIP = {"text": "Comedy", "leaf": 1}
COMPANY = {"text": "Company"}
FOLLOW = {"text": "Follow", "sel": "button", "layer": 1}
MESSAGE = {"text": "Message", "sel": "button", "layer": 1}
NAME = {"text": "TikTok", "sel": "h1"}
HANDLE = {"text": "tiktok", "sel": "h2"}
TAB_ON = {"text": "Videos", "sel": "span"}
TAB = {"text": "Favorites", "sel": "span"}
SEG_ON = {"text": "Latest", "up": 1}

# (page, theme, finder, state, property, expected, label)
CHECKS = [
    ("explore", "light", BODY, "rest", "backgroundColor", C["canvas"], "page canvas"),
    ("explore", "light", LOGIN, "rest", "backgroundColor", comp("button-primary", "backgroundColor"), "Log in fill"),
    ("explore", "light", LOGIN, "rest", "height", K["button-primary"]["height"], "Log in height"),
    ("explore", "light", LOGIN, "rest", "borderRadius", R["sm"], "Log in corners"),
    ("explore", "light", LOGIN, "rest", "fontFamily~", "TikTokFont", "Log in font TikTokFont"),
    ("explore", "light", LOGIN, "hover", "backgroundColor", comp("button-primary-hover", "backgroundColor"), "Log in hover"),
    ("explore", "light", FORYOU, "rest", "color", comp("nav-item", "textColor"), "side-menu item ink"),
    ("explore", "light", FORYOU, "rest", "fontSize", T["nav"]["fontSize"], "side-menu item size"),
    ("explore", "light", FORYOU_ROW, "hover", "backgroundColor", comp("nav-item-hover", "backgroundColor"), "side-menu row hover"),
    ("explore", "light", EXPLORE, "rest", "color", comp("nav-item-active", "textColor"), "current page pink-red"),
    ("explore", "light", CHIP_ON, "rest", "backgroundColor", comp("chip-active", "backgroundColor"), "active chip fill"),
    ("explore", "light", CHIP, "rest", "color", comp("chip", "textColor"), "chip text"),
    ("explore", "light", CHIP, "rest", "fontFamily~", "TikTokSans", "chip font TikTok Sans"),
    ("explore", "light", COMPANY, "rest", "color", comp("footer-link", "textColor"), "footer link"),
    ("profile", "light", FOLLOW, "rest", "backgroundColor", comp("button-follow", "backgroundColor"), "Follow fill"),
    ("profile", "light", FOLLOW, "rest", "height", K["button-follow"]["height"], "Follow height"),
    ("profile", "light", MESSAGE, "rest", "backgroundColor", comp("button-secondary", "backgroundColor"), "Message fill"),
    ("profile", "light", NAME, "rest", "color", comp("profile-name", "textColor"), "profile name colour"),
    ("profile", "light", NAME, "rest", "fontSize", T["display-title"]["fontSize"], "profile name size"),
    ("profile", "light", HANDLE, "rest", "color", comp("profile-handle", "textColor"), "handle colour"),
    ("profile", "light", TAB_ON, "rest", "color", comp("tab-active", "textColor"), "active tab"),
    ("profile", "light", TAB, "rest", "color", comp("tab", "textColor"), "inactive tab"),
    ("profile", "light", SEG_ON, "rest", "backgroundColor", comp("segment-active", "backgroundColor"), "selected segment"),
    ("explore", "dark", BODY, "rest", "backgroundColor", C["canvas-dark"], "dark page canvas"),
    ("explore", "dark", LOGIN, "rest", "backgroundColor", C["primary"], "dark Log in fill (unchanged)"),
    ("explore", "dark", FORYOU, "rest", "color", C["ink-dark"], "dark side-menu ink"),
    ("explore", "dark", EXPLORE, "rest", "color", comp("nav-item-active-dark", "textColor"), "dark current page"),
    ("explore", "dark", CHIP_ON, "rest", "backgroundColor", C["fill-soft-dark"], "dark active chip fill"),
    ("explore", "dark", CHIP, "rest", "color", comp("chip-dark", "textColor"), "dark chip text"),
    ("explore", "dark", COMPANY, "rest", "color", comp("footer-link-dark", "textColor"), "dark footer link"),
    ("profile", "dark", MESSAGE, "rest", "backgroundColor", comp("button-secondary-dark", "backgroundColor"), "dark Message fill"),
    ("profile", "dark", HANDLE, "rest", "color", comp("profile-handle-dark", "textColor"), "dark handle"),
    ("profile", "dark", TAB, "rest", "color", comp("tab-dark", "textColor"), "dark inactive tab"),
    ("profile", "dark", SEG_ON, "rest", "backgroundColor", comp("segment-active-dark", "backgroundColor"), "dark selected segment"),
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
    if "olor" in prop:
        a, e = rgba_hex(str(actual)), str(expected).lower()
        if len(a) == 9 and len(e) == 9:  # see-through colours: allow 1/255 rounding in the alpha
            return a[:7] == e[:7] and abs(int(a[7:], 16) - int(e[7:], 16)) <= 1
        return a == e
    num = lambda s: float(re.match(r"[\d.]+", str(s)).group())
    return abs(num(actual) - num(expected)) < 0.6


def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for theme in ("light", "dark"):
            ctx = b.new_context(viewport={"width": 1440, "height": 900}, locale="en-US", color_scheme=theme)
            for name, url in PAGES.items():
                todo = [c for c in CHECKS if c[0] == name and c[1] == theme]
                if not todo:
                    continue
                page = ctx.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(7000)
                for _, _, how, state, prop, exp, label in todo:
                    if not page.evaluate(FIND, [how]):
                        results.append((theme, label, "NOT FOUND", exp, "")); continue
                    try:
                        if state == "hover":
                            box = page.locator("[data-sbv='1']").first.bounding_box()
                            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2); page.wait_for_timeout(600)
                        got = page.evaluate(READ)[prop.rstrip("~")]
                    except Exception as ex:
                        results.append((theme, label, "ERROR", exp, str(ex)[:60])); continue
                    finally:
                        page.mouse.move(700, 895); page.wait_for_timeout(250)
                    results.append((theme, label, "PASS" if same(got, prop, exp) else "FAIL", exp, got))
                page.close()
            ctx.close()
        b.close()
    w = max(len(r[1]) for r in results)
    for theme, label, status, exp, got in results:
        print(f"{status:9} {theme:5} {label}" if status == "PASS" else f"{status:9} {theme:5} {label:<{w}}  expected {exp!s:<12} got {got}")
    bad = [r for r in results if r[2] != "PASS"]
    print(f"\n{len(results) - len(bad)}/{len(results)} passed, {len(bad)} not matching")


main()
