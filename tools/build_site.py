"""Builds the static site.
  designs/<slug>/index.html  one page per brand (like getdesign.md/<brand>/design-md)
  index.html                 gallery of every brand in designs/
Run from the repo root:  python tools/build_site.py
Needs: pip install markdown pyyaml
"""
import re, html, json, pathlib, markdown, yaml
ROOT = pathlib.Path(".")
site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
CSS = (ROOT / "tools/site.css").read_text(encoding="utf-8") + """
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin:24px 0}
.tile{display:block;text-decoration:none;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:.15s}
.tile:hover{transform:translateY(-4px);border-color:#ff8a00}.tile .strip{display:flex;height:56px}.tile .strip i{flex:1}
.cmdrow{display:flex;gap:8px;align-items:flex-start}.cmdrow pre{flex:1;white-space:pre-wrap;word-break:break-all}.cmdrow .btn{margin-top:10px;padding:8px 12px}
.how{padding-left:20px;color:#c9c9ce}.how li{margin:8px 0}.how b{color:var(--text)}
.tile div.b{padding:14px 16px}.tile b{font-size:17px}.tile small{display:block;color:var(--mute);margin-top:2px}.tile p{color:#c9c9ce;font-size:13.5px;margin:8px 0 0}
"""

def load(d):
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    raw = (d / "DESIGN.md").read_text(encoding="utf-8")
    _, fm_text, body = raw.split("---", 2)
    return meta, raw, yaml.safe_load(fm_text), body

def shell(title, desc, inner, script, depth):
    up = "../" * depth
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><style>{CSS}</style></head><body>
<header><a class="logo" href="{up}index.html" style="text-decoration:none">{html.escape(site['name'])}<span>.md</span></a><nav><a href="{up}index.html">All designs</a><a href="https://github.com/{site['repo']}">GitHub</a></nav></header>
<main>{inner}</main><footer>{html.escape(site['name'])} · community project · measured, not guessed</footer>{script}</body></html>"""

def brand_page(d):
    meta, raw, fm, body = load(d)
    T = html.escape(meta["title"])
    body_html = markdown.markdown(body, extensions=["tables", "fenced_code"])
    body_html = re.sub(r"<code>(#[0-9a-fA-F]{6})</code>", r'<code><i class="dot" style="background:\1"></i>\1</code>', body_html)
    sem = ("sale", "sale-discount", "stock-low", "warning", "success", "stock-ok", "info", "error", "accent")
    cols = sorted(fm["colors"].items(), key=lambda kv: 0 if any(s in kv[0] for s in sem) else 1)[:14]
    chips = "".join(f'<li><span style="background:{v}"></span><b>{html.escape(k)}</b><em>{v}</em></li>' for k, v in cols)
    desc = fm["description"]
    raw_js = json.dumps(raw).replace("</", "<\\/")
    raw_url = f"https://raw.githubusercontent.com/{site['repo']}/main/designs/{d.name}/DESIGN.md"
    prompt = f"Apply the {meta['title']} design from DESIGN.md in the project root to this project. Use the tokens by name (for example {{colors.primary}}), match the components, and follow the Do's and Don'ts."
    steps = [
      ("Claude Code", [("Add the file (run in your project folder)", "curl -fsSL " + raw_url + " -o DESIGN.md"), ("Then ask Claude Code", prompt)]),
      ("Cursor", [("Save it as a project rule", "mkdir -p .cursor/rules && curl -fsSL " + raw_url + " -o .cursor/rules/design.mdc"), ("Then ask in Chat or Agent", prompt.replace("DESIGN.md in the project root", ".cursor/rules/design.mdc"))]),
      ("GitHub Copilot", [("Add the file", "curl -fsSL " + raw_url + " -o DESIGN.md"), ("Point Copilot at it (.github/copilot-instructions.md)", "Follow the design system in DESIGN.md for all UI work."), ("Then ask", prompt)]),
      ("Windows", [("PowerShell: add the file", "Invoke-WebRequest " + raw_url + " -OutFile DESIGN.md"), ("Then ask your AI tool", prompt)]),
      ("Any AI chat", [("Copy the whole file with the Copy button under Preview, paste it into the chat, then ask", prompt.replace(" in the project root", " I pasted"))]),
    ]
    tabs = "".join(f'<button role="tab" aria-selected="{str(i==0).lower()}" data-p="p{i}">{html.escape(n)}</button>' for i,(n,_) in enumerate(steps))
    panes = ""
    for i,(n,ss) in enumerate(steps):
        lis = "".join(f'<li>{html.escape(lbl)}<div class="cmdrow"><pre class="cmd">{html.escape(c)}</pre><button class="btn copy">Copy</button></div></li>' for lbl,c in ss)
        panes += f'<div class="pane" id="p{i}"{"" if i==0 else " hidden"}><ol>{lis}</ol></div>'
    inner = f"""<div class="crumb"><a href="../../index.html">Designs</a> / {html.escape(meta['category'])} / <b>{T} DESIGN.md</b></div>
<h1>{T} DESIGN.md</h1><p class="lead">{html.escape(desc)}</p>
<div class="note">Third-party analysis, not affiliated with or endorsed by {T}. Measured from <a href="{html.escape(meta['source'])}">{html.escape(meta['source'])}</a> on {html.escape(meta['scanned'])}. Verification: {html.escape(meta['verified'])}.</div>
<ul class="chips">{chips}</ul>
<h2 id="usage">Apply it to your project</h2>
<div class="card"><div class="tabs" role="tablist" style="flex-wrap:wrap">{tabs}</div>{panes}</div>
<h2 id="preview">Preview</h2><div class="card"><div class="bar"><div class="tabs"><button data-v="live" aria-selected="true" style="border-bottom:2px solid #ff8a00;color:var(--text)">Live Preview</button><button data-v="doc">DESIGN.md</button></div>
<div class="seg"><button data-t="light" aria-pressed="true">Light</button><button data-t="dark" aria-pressed="false">Dark</button><button id="cpmd">Copy</button><a href="DESIGN.md" download><button>Download</button></a></div></div>
<iframe id="frame" title="Design preview" src="preview.html"></iframe><div class="doc" id="doc" hidden>{body_html}</div></div>
<h2 id="faq">{T} DESIGN.md FAQ</h2>
<details><summary>How do I use it with Claude Code, Cursor or Copilot?</summary><p>Place DESIGN.md in your project root and ask the tool to build or restyle a screen "using DESIGN.md". Tokens are referenced by name, such as <code>{{colors.primary}}</code>.</p></details>
<details><summary>Is this an official {T} file?</summary><p>No. It is an independent analysis of the public website. Brand names, logos, fonts and photography belong to their owners.</p></details>
<details><summary>How accurate is it?</summary><p>Values come from the site's stylesheets and computed styles in a real browser. See Known Gaps in the file for what was not covered. Sites change, so re-run the checks.</p></details>"""
    script = """<script>const MD=""" + raw_js + """;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$$('[data-p]').forEach(b=>b.onclick=()=>{$$('[data-p]').forEach(x=>x.setAttribute('aria-selected',x===b));$$('.pane').forEach(p=>p.hidden=p.id!==b.dataset.p)});
$$('.copy').forEach(b=>b.onclick=()=>{navigator.clipboard.writeText(b.previousElementSibling.innerText);b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1500)});
$('#cpmd').onclick=e=>{navigator.clipboard.writeText(MD);e.target.textContent='Copied'};
$$('[data-v]').forEach(b=>b.onclick=()=>{$$('[data-v]').forEach(x=>{x.style.borderBottom=x===b?'2px solid #ff8a00':'';x.style.color=x===b?'var(--text)':''});const l=b.dataset.v==='live';$('#frame').hidden=!l;$('#doc').hidden=l});
$$('[data-t]').forEach(b=>b.onclick=()=>{$$('[data-t]').forEach(x=>x.setAttribute('aria-pressed',x===b));$('#frame').src=b.dataset.t==='dark'?'preview-dark.html':'preview.html'});</script>"""
    (d / "index.html").write_text(shell(f"{meta['title']} DESIGN.md for AI coding agents", desc, inner, script, 2), encoding="utf-8")
    return meta, fm

def gallery(items):
    tiles = ""
    for d, meta, fm in items:
        strip = "".join(f'<i style="background:{v}"></i>' for v in list(fm["colors"].values())[:8])
        tiles += f'<a class="tile" data-s="{html.escape((meta["title"]+" "+meta["category"]).lower())}" href="designs/{d.name}/index.html"><div class="strip">{strip}</div><div class="b"><b>{html.escape(meta["title"])}</b><small>{html.escape(meta["category"])}</small><p>{html.escape(fm["description"][:120])}…</p></div></a>'
    inner = f"""<div class="crumb"><b>Designs</b></div><h1>{html.escape(site['name'])}</h1><p class="lead">{html.escape(site['tagline'])} {len(items)} design system{'s' if len(items)!=1 else ''} so far.</p>
<input id="q" type="search" placeholder="Search brands or categories…" aria-label="Search designs" style="width:100%;margin-top:18px;padding:14px 16px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--text);font:inherit">
<div class="grid">{tiles}</div><p id="none" hidden style="color:var(--mute)">No design matches that search.</p>
<h2 style="--c:#17a2b8">How it works</h2><ol class="how"><li><b>Pick a brand</b> and look at its live preview: colors, type, components.</li><li><b>Add its DESIGN.md</b> to your project with one command (Claude Code, Cursor, Copilot, Windows).</li><li><b>Ask your AI tool</b> to build with it. Every value was measured from the real site.</li></ol>
<p style="color:var(--mute)">Want a brand added or a value fixed? <a href="https://github.com/{site['repo']}">Contribute on GitHub</a>.</p>"""
    (ROOT / "index.html").write_text(shell(site["name"] + " · DESIGN.md library", site["tagline"], inner, "<script>const q=document.getElementById('q');q.oninput=()=>{const v=q.value.toLowerCase().trim();let n=0;document.querySelectorAll('.tile').forEach(t=>{const m=t.dataset.s.includes(v);t.hidden=!m;n+=m});document.getElementById('none').hidden=n>0}</script>", 0), encoding="utf-8")

items = []
for d in sorted((ROOT / "designs").iterdir()):
    if (d / "DESIGN.md").exists() and (d / "meta.json").exists():
        meta, fm = brand_page(d)
        items.append((d, meta, fm)); print("built", d.name)
gallery(items); print("built gallery with", len(items), "brand(s)")
