import sys, re, pathlib, yaml
from playwright.sync_api import sync_playwright

design, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
fm = yaml.safe_load(open(design, encoding="utf-8").read().split("---", 2)[1])
C, T, R = fm["colors"], fm["typography"], fm["rounded"]
shots = pathlib.Path(sys.argv[3]); shots.mkdir(exist_ok=True)


def hx(v):
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)", v)
    return "#%02x%02x%02x" % tuple(int(m.group(i)) for i in (1, 2, 3)) if m else v


problems = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for name in ("preview.html", "preview-dark.html"):
        ctx = b.new_context(viewport={"width": 1400, "height": 900})
        pg = ctx.new_page()
        errors = []
        pg.on("console", lambda m, e=errors: e.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda x, e=errors: e.append(str(x)))
        pg.goto((outdir / name).resolve().as_uri())
        pg.wait_for_timeout(1500)

        # 1. every color token is drawn with exactly its value
        chips = pg.evaluate("""[...document.querySelectorAll('.sw')].map(s=>[s.querySelector('b').innerText, getComputedStyle(s.querySelector('.chip')).backgroundColor])""")
        drawn = {k: hx(v) for k, v in chips}
        for k, v in C.items():
            if drawn.get(k) != v.lower():
                problems.append((name, f"color {k}", v, drawn.get(k)))

        # 2. every typography token is drawn at its size, weight
        rows = pg.evaluate("""[...document.querySelectorAll('.trow')].map(r=>[r.querySelector('b').innerText, getComputedStyle(r.querySelector('.tsample')).fontSize, getComputedStyle(r.querySelector('.tsample')).fontWeight])""")
        got = {k: (s, w) for k, s, w in rows}
        for k, t in T.items():
            if got.get(k) != (t["fontSize"], str(t["fontWeight"])):
                problems.append((name, f"type {k}", (t["fontSize"], str(t["fontWeight"])), got.get(k)))

        # 3. every radius token is drawn
        rads = dict(pg.evaluate("""[...document.querySelectorAll('.rad')].map(r=>[r.querySelector('b').innerText, getComputedStyle(r.querySelector('.radbox')).borderTopLeftRadius])"""))
        for k, v in R.items():
            exp = "50%" if k == "full" else v  # drawn as 50% of the 64px box
            if rads.get(k) != exp:
                problems.append((name, f"radius {k}", exp, rads.get(k)))

        # 4. the primary button is drawn with real token values
        btn = pg.evaluate("""(()=>{const e=[...document.querySelectorAll('button.b')].find(b=>/add to bag/i.test(b.innerText));const c=getComputedStyle(e);return [c.backgroundColor,c.color,c.borderRadius,c.height,c.fontSize]})()""")
        exp = [fm["colors"]["primary"], fm["colors"]["on-primary"], R["base"], "41.5px", "15px"]
        if [hx(btn[0]), hx(btn[1]), btn[2], btn[3], btn[4]] != exp:
            problems.append((name, "button-primary", exp, btn))

        # 5. layout sanity: no horizontal overflow, no errors
        ov = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
        if ov > 0: problems.append((name, "horizontal overflow px", 0, ov))
        for e in errors:
            if "fonts.googleapis" not in e and "ERR_" not in e:
                problems.append((name, "console error", "none", e[:100]))
        pg.screenshot(path=str(shots / (name.replace(".html", "") + "-full.png")), full_page=True)
        print(f"{name}: {len(chips)} colors, {len(rows)} type rows, {len(rads)} radii checked; page height {pg.evaluate('document.documentElement.scrollHeight')}px")
        ctx.close()
    b.close()
print("\nproblems:", len(problems))
for x in problems: print("  ", x)
