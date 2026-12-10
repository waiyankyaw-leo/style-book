"""Test the responsive claims in DESIGN.md by loading real pages at each breakpoint width."""
from playwright.sync_api import sync_playwright

JS = """() => {
  const vis = e => { const r=e.getBoundingClientRect(), c=getComputedStyle(e); return r.width>0&&r.height>0&&c.display!=='none'&&c.visibility!=='hidden'; };
  const q = s => [...document.querySelectorAll(s)].find(vis);
  const g = q('.product-grid');
  const cols = g ? getComputedStyle(g).gridTemplateColumns.split(' ').length : null;
  const gap = g ? getComputedStyle(g).columnGap + ' / ' + getComputedStyle(g).rowGap : null;
  const side = q('.product_revamped_list-refinement');
  const title = q('.product_revamped_list-category_header');
  const fh = [...document.querySelectorAll('.page_footer .heading_title')].find(vis);
  const hdr = q('.page_header');
  const nav = q('.page_header .nav-link.m_level-link');
  const cont = q('.container, .container-fluid');
  return {
    gridCols: cols, gap,
    sidebarVisible: !!side,
    titleSize: title ? getComputedStyle(title).fontSize : null,
    footerHeadingWeight: fh ? getComputedStyle(fh).fontWeight : null,
    footerHeadingCursor: fh ? getComputedStyle(fh).cursor : null,
    headerPosition: hdr ? getComputedStyle(hdr).position : null,
    desktopNavVisible: !!nav,
    containerMax: cont ? getComputedStyle(cont).maxWidth : null,
    tileW: (q('.product_tile')||{getBoundingClientRect:()=>({width:0})}).getBoundingClientRect().width,
  };
}"""

WIDTHS = [(375, 812), (768, 1024), (1024, 768), (1280, 800), (1920, 1080)]
with sync_playwright() as p:
    b = p.chromium.launch()
    rows = []
    for w, h in WIDTHS:
        ctx = b.new_context(viewport={"width": w, "height": h}, locale="en-AE")
        pg = ctx.new_page()
        pg.goto("https://www.charleskeith.ae/ae-en/sale/bags", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(3000)
        for y in range(0, 5000, 500):
            pg.evaluate(f"scrollTo(0,{y})"); pg.wait_for_timeout(120)
        pg.evaluate("for (const s of ['#overlay','.sticky_cookie']) { const e=document.querySelector(s); if (e) e.style.display='none'; }")
        pg.evaluate("scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(500)
        r = pg.evaluate(JS); r["width"] = w
        rows.append(r); ctx.close()
    b.close()
keys = ["gridCols", "gap", "sidebarVisible", "titleSize", "headerPosition", "desktopNavVisible", "footerHeadingWeight", "footerHeadingCursor", "containerMax", "tileW"]
print(f"{'':24}" + "".join(f"{r['width']:>14}" for r in rows))
for k in keys:
    print(f"{k:24}" + "".join(f"{str(r[k])[:13]:>14}" for r in rows))
