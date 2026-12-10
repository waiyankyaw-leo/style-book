"""Builds the static site from designs/<slug>/{DESIGN.md,meta.json}.
  index.html                 the pattern counter (gallery)
  designs/<slug>/index.html  one pattern page per brand
Run from the repo root:  python tools/build_site.py      (needs: pip install markdown pyyaml)
"""
import re, html, json, pathlib, markdown, yaml
ROOT = pathlib.Path(".")
site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
CSS = (ROOT / "tools/site.css").read_text(encoding="utf-8")
REPO = f"https://github.com/{site['repo']}"
E = html.escape

def load(d):
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    raw = (d / "DESIGN.md").read_text(encoding="utf-8")
    _, fm_text, body = raw.split("---", 2)
    return meta, raw, yaml.safe_load(fm_text), body

def locality(url):
    return re.sub(r"^https?://(www\.)?", "", url).split("/")[0]

SCISSORS = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/></svg>'

def raw_url(d):
    return f"https://raw.githubusercontent.com/{site['repo']}/main/designs/{d.name}/DESIGN.md"

def shell(title, desc, inner, script, depth):
    up = "../" * depth
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><style>{CSS.replace('{UP}', up)}</style></head><body>
<header class="tape"><div class="wrap"><a class="wm" href="{up}index.html">{E(site['name'])}</a>
<nav aria-label="Main"><a href="{up}index.html#patterns"><b>10</b>Patterns</a><a href="{up}index.html#how"><b>20</b>How it works</a><a href="{REPO}/blob/main/ADD_A_BRAND.md"><b>30</b>Contribute</a><a href="{REPO}"><b>40</b>GitHub</a></nav></div></header>
<div class="wrap"><main>{inner}</main>
<footer><span>{E(site['name'])} · design systems measured from live websites</span><span>Third-party analyses. Not affiliated with the brands shown.</span></footer></div>{script}</body></html>"""

def band(acc, meta, fm):
    return f"""<div class="band"><span>Pattern <b>{acc}</b></span><span><em>Collected </em>{E(meta['scanned'])}</span><span>{len(fm['colors'])} colors</span></div>"""

def pick_swatches(fm, n):
    """n measured colours: the first ones (the brand's core neutrals) plus its most saturated values, so its colour moments show."""
    vals = list(dict.fromkeys(v.lower() for v in fm["colors"].values()))
    def sat(h):
        r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5)); return max(r, g, b) - min(r, g, b)
    loud = [v for v in sorted(vals, key=sat, reverse=True) if sat(v) > 60][:max(1, n // 6)]
    calm = [v for v in vals if v not in loud][:n - len(loud)]
    return calm + loud

def swatches(fm, n=6):
    return '<div class="swatches" aria-hidden="true">' + "".join(f'<i style="background:{v}"></i>' for v in pick_swatches(fm, n)) + "</div>"

def row(k, v):
    return f'<div class="r"><span>{E(k)}</span><span>{v}</span></div>'

def anatomy():
    """The home page's tissue sheet: what every DESIGN.md contains, in general terms (no brand values)."""
    P = [
        ("Colors", [("roles", "primary, ink, canvas…"), ("values", "measured hex"), ("contrast", "noted per pair")]),
        ("Typography", [("families", "as the site serves them"), ("styles", "size / weight / line"), ("free match", "when the font is licensed")]),
        ("Rounded", [("radii", "per element"), ("scale", "none to pill")]),
        ("Components", [("buttons, inputs, tiles", "with their tokens"), ("states", "hover, active, disabled")]),
    ]
    out = "".join(f'<div class="piece"><h2>{h}</h2>' + "".join(row(k, E(v)) for k, v in rows) + "</div>" for h, rows in P)
    wide = ('<div class="piece wide"><h2>Spacing &amp; known gaps</h2><div class="cols">'
            + row("gaps and gutters", "in px") + row("layout widths", "as measured")
            + row("known gaps", "what was not measured") + row("do's and don'ts", "how to stay on-brand") + "</div></div>")
    return f"""<div class="tissue"><p class="lbl">What's inside every DESIGN.md</p><div class="pieces def">{out}{wide}</div>
<div class="grainline">Grainline · your AI tool follows the tokens by name<span></span></div></div>"""

def record(d, acc):
    meta, raw, fm, body = load(d)
    T = E(meta["title"])
    body_html = markdown.markdown(body, extensions=["tables", "fenced_code"])
    body_html = re.sub(r"<code>(#[0-9a-fA-F]{6})</code>", r'<code><i class="dot" style="background:\1"></i>\1</code>', body_html)
    chips = "".join(f'<div class="chip"><i style="background:{v}"></i>{E(k)}<em>{v}</em></div>' for k, v in fm["colors"].items())
    url = raw_url(d)
    prompt = f"Apply the {meta['title']} design from DESIGN.md in the project root to this project. Use the tokens by name (for example {{colors.primary}}), match the components, and follow the Do's and Don'ts."
    steps = [
        ("Claude Code", [("Add the file (run in your project folder)", f"curl -fsSL {url} -o DESIGN.md"), ("Then ask Claude Code", prompt)]),
        ("Cursor", [("Save it as a project rule", f"mkdir -p .cursor/rules && curl -fsSL {url} -o .cursor/rules/design.mdc"), ("Then ask in Chat or Agent", prompt.replace("DESIGN.md in the project root", ".cursor/rules/design.mdc"))]),
        ("GitHub Copilot", [("Add the file", f"curl -fsSL {url} -o DESIGN.md"), ("Add this line to .github/copilot-instructions.md", "Follow the design system in DESIGN.md for all UI work."), ("Then ask", prompt)]),
        ("Windows", [("PowerShell: add the file", f"Invoke-WebRequest {url} -OutFile DESIGN.md"), ("Then ask your AI tool", prompt)]),
        ("Any AI chat", [("Copy the file with Copy file below, paste it into the chat, then ask", prompt.replace(" in the project root", " I pasted"))]),
    ]
    tabs = "".join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{str(i == 0).lower()}" data-p="p{i}">{E(n)}</button>' for i, (n, _) in enumerate(steps))
    panes = "".join(
        f'<div class="pane" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i == 0 else " hidden"}><ol>' +
        "".join(f'<li>{E(l)}<div class="cmdrow"><pre class="cmd{"" if c.startswith(("curl","mkdir","Invoke")) else " prose"}">{E(c)}</pre><button class="btn ink copy" type="button">Copy</button></div></li>' for l, c in ss) +
        "</ol></div>" for i, (n, ss) in enumerate(steps))
    C = fm["colors"]; ty = fm.get("typography", {}); fam = next(iter(ty.values()), {}).get("fontFamily", "")
    stack = f"'{fam}', Futura, 'Century Gothic', 'Trebuchet MS', sans-serif"
    radius = fm.get("rounded", {}).get("base", "0px")
    strip = f"""<div class="strip"><span class="lbl">Test strip · this brand's button and type</span><div class="row">
<span style="background:{C.get('primary','#000')};color:{C.get('on-primary','#fff')};border-radius:{radius};font-family:{E(stack)};padding:11px 18px;text-transform:uppercase;font-size:15px">Add to bag</span>
<span class="aa" style="font-family:{E(stack)};color:{C.get('ink','#000')}">Aa</span><span class="meta">{E(fam)} · radius {E(radius)}</span></div></div>"""
    inner = f"""<div class="crumb"><a href="../../index.html#patterns">Patterns</a> / {E(meta['category'])} / {acc}</div>
<section class="lead"><h1>{T} DESIGN.md</h1><p>{E(fm['description'])}</p>{f'<p class="fit">{E(meta["summary"])}</p>' if meta.get("summary") else ""}</section>
<section class="record">
  <article class="env" style="view-transition-name:{acc.lower()}">{band(acc, meta, fm)}<div class="nm">{T}</div>
    <p class="meta">{E(meta['category'])}</p>{strip}</article>
  <div class="tissue"><p class="lbl">Colors · {len(C)} measured</p><div class="chips">{chips}</div></div>
</section>
<p class="note">Third-party analysis, not affiliated with or endorsed by {T}. What was not measured is listed under Known Gaps in the file.</p>
<h2 id="apply">Apply it to your project</h2>
<div class="sheet"><div class="tabs" role="tablist" aria-label="Choose your tool">{tabs}</div>{panes}</div>
<h2 id="preview">Preview &amp; file</h2>
<div class="viewer"><div class="vbar">
  <div class="seg" role="group" aria-label="View"><button data-v="live" aria-pressed="true">Live preview</button><button data-v="doc" aria-pressed="false">DESIGN.md</button></div>
  <div class="seg"><button id="cpmd" type="button">Copy file</button><a href="DESIGN.md" download>Download</a></div></div>
  <iframe id="frame" title="{T} design preview" src="preview.html" scrolling="no"></iframe><div class="doc" id="doc" hidden>{body_html}</div></div>
<h2>FAQ</h2>
<div class="faq">
<details><summary>How do I use it with Claude Code, Cursor or Copilot?</summary><p>Add DESIGN.md with the command for your tool above, then ask the tool to build or restyle a screen with it. Tokens are referenced by name, such as <code>{{colors.primary}}</code>.</p></details>
<details><summary>Is this an official {T} file?</summary><p>No. It is an independent analysis of the public website. Brand names, logos, fonts and photography belong to their owners.</p></details>
<details><summary>How accurate is it?</summary><p>Values come from the site's stylesheets and computed styles in a real browser. Sites change; the checks in the repository can be re-run at any time.</p></details>
</div>"""
    script = """<script>const MD=""" + json.dumps(raw).replace("</", "<\\/") + """;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$$('[data-p]').forEach(b=>b.onclick=()=>{$$('[data-p]').forEach(x=>x.setAttribute('aria-selected',x===b));$$('.pane').forEach(p=>p.hidden=p.id!==b.dataset.p)});
const flash=(b,t)=>{const o=b.textContent;b.textContent=t;setTimeout(()=>b.textContent=o,1600)};
const copy=(txt,b)=>navigator.clipboard.writeText(txt).then(()=>flash(b,'Copied'),()=>flash(b,'Press Ctrl+C'));
$$('.copy').forEach(b=>b.onclick=()=>copy(b.previousElementSibling.innerText,b));
$('#cpmd').onclick=e=>copy(MD,e.target);
const fr=$('#frame'),fit=()=>{try{const d=fr.contentDocument;if(d&&d.body){fr.style.height=d.documentElement.scrollHeight+'px'}}catch(e){}};
fr.addEventListener('load',()=>{fit();try{new ResizeObserver(fit).observe(fr.contentDocument.body)}catch(e){}});addEventListener('resize',fit);
$$('[data-v]').forEach(b=>b.onclick=()=>{$$('[data-v]').forEach(x=>x.setAttribute('aria-pressed',x===b));const l=b.dataset.v==='live';$('#frame').hidden=!l;$('#doc').hidden=l});
</script>"""
    (d / "index.html").write_text(shell(f"{meta['title']} DESIGN.md · {site['name']}", fm["description"], inner, script, 2), encoding="utf-8")
    return meta, fm

def gallery(items):
    own = ["#c9a877", "#f2d35b", "#f6ecd6", "#1d1a16", "#b3291f", "#2f5d8a"]
    hero = f"""<section class="hero"><div>
<h1>Real design systems, cut from live websites.</h1>
<p class="offer">Each pattern is a DESIGN.md your AI coding tool can follow. Take one home and cut your own.</p>
<div class="env"><div class="band"><span>How to use</span><span>3 steps</span><span>Free</span></div><div class="nm">{E(site['name'])}</div>
<p class="meta">A public library of DESIGN.md files</p>
<div class="swatches" aria-hidden="true">{''.join(f'<i style="background:{v}"></i>' for v in own)}</div>
<ol class="use"><li><b>Pick a pattern</b> from the rack below.</li><li><b>Cut it:</b> copy one command into your project folder.<code>curl -fsSL …/designs/&lt;brand&gt;/DESIGN.md -o DESIGN.md</code></li><li><b>Ask your AI tool</b> to build with it.</li></ol>
<div class="cut"><a class="btn" href="#patterns">{SCISSORS}<span>Browse patterns</span></a><a class="btn ghost" href="{REPO}/blob/main/ADD_A_BRAND.md">Add a brand</a></div></div>
</div>{anatomy()}</section>"""
    cells = ""
    for acc, d, meta, fm in items:
        cells += f"""<a class="env" href="designs/{d.name}/index.html" data-s="{E((meta['title'] + ' ' + meta['category']).lower())}">
{band(acc, meta, fm)}<div class="nm">{E(meta['title'])}</div><p class="meta">{E(meta['category'])}</p>{swatches(fm, 7)}<span class="open">View design</span></a>"""
    cells += f"""<div class="env empty" data-empty><div class="band"><span>Add a pattern</span></div><div class="nm">Your brand here</div>
<p>Know a site worth measuring? <a href="{REPO}/issues/new?title=Pattern%20request%3A%20">Propose it</a> or <a href="{REPO}/blob/main/ADD_A_BRAND.md">add it yourself</a>.</p></div>"""
    n = len(items)
    inner = hero + f"""<section id="patterns" aria-label="All patterns"><div class="rackhead"><h2>All patterns <span style="font:15px var(--type)">· {n} on the rack</span></h2>
<div class="index"><label for="q">Search</label><input id="q" type="search" placeholder="Brand or category" autocomplete="off"></div></div>
<div class="rack">{cells}</div><p class="none" id="none" hidden>No pattern matches that search.</p></section>
<section id="how"><h2>How it works</h2><div class="steps">
<div><b>1</b><h3>Collected</h3><p>The live site is opened in a real browser. Stylesheets and computed styles are read on the home, listing and product pages.</p></div>
<div><b>2</b><h3>Measured</h3><p>Colors, type, spacing, radii and components are written into DESIGN.md in Google's format, with what was not measured listed as gaps.</p></div>
<div><b>3</b><h3>Applied</h3><p>Copy the file into your project and ask your AI coding tool to follow it. Each brand page has the exact commands.</p></div></div></section>"""
    script = """<script>const q=document.getElementById('q');q.oninput=()=>{const v=q.value.toLowerCase().trim();let n=0;document.querySelectorAll('a.env[data-s]').forEach(c=>{const m=c.dataset.s.includes(v);c.hidden=!m;n+=m});document.querySelectorAll('[data-empty]').forEach(c=>c.hidden=!!v);document.getElementById('none').hidden=n>0};</script>"""
    (ROOT / "index.html").write_text(shell(f"{site['name']} · design systems measured from live websites", site["tagline"], inner, script, 0), encoding="utf-8")

items = []
dirs = sorted(d for d in (ROOT / "designs").iterdir() if (d / "DESIGN.md").exists() and (d / "meta.json").exists())
for i, d in enumerate(dirs, 1):
    acc = json.loads((d / "meta.json").read_text(encoding="utf-8")).get("accession") or f"SB-{i:04d}"
    meta, fm = record(d, acc)
    items.append((acc, d, meta, fm)); print("built", acc, d.name)
gallery(items); print("built gallery with", len(items), "pattern(s)")
