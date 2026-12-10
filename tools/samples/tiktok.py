"""TikTok: component samples, a sample page and the preview intro, built only from the DESIGN.md tokens passed in.
Counts, names and thumbnails are placeholders; thumbnails are plain colour blocks, never the site's videos or logo."""

FONT_LABEL = "TikTok Sans (TikTok's own free font on Google Fonts; TikTokFont and TikTokDisplayFont are not public)"
FONT_STACK = "'TikTok Sans',TikTokFont,Arial,Tahoma,sans-serif"
FONT_CSS = "https://fonts.googleapis.com/css2?family=TikTok+Sans:wght@400;500;600;700&display=swap"
TYPE_SAMPLES = ("Your next discovery", "Watch, follow and share short videos.", "97.7M Followers")
UPPER = False
MUTED = "text-secondary"  # explanatory text in the preview: the 65% grey; the 48% handle grey is too faint for paragraphs
# The site follows the device's light or dark setting. Dark pages swap each light token for its dark value.
THEMES = {"dark": {
    "canvas": "canvas-dark", "ink": "ink-dark", "text": "text-dark", "text-secondary": "text-secondary-dark",
    "chip-text": "chip-text-dark", "text-muted": "text-muted-dark", "text-tertiary": "text-tertiary-dark",
    "tab-inactive": "tab-inactive-dark", "fill-soft": "fill-soft-dark", "surface-soft": "surface-soft-dark",
    "placeholder": "surface-soft-dark", "segment-on": "segment-on-dark", "accent-text": "accent-text-dark",
    "outline-fill": "surface-soft-dark", "outline-hover": "outline-hover-dark", "text-placeholder": "text-muted-dark"}}
DEFAULT_THEME = "light"
WORDMARK = "primary"
TAB_BAR = ("100%", "2px", "text")  # the active profile tab: a 2px ink bar the full width of the tab

ICON = {  # simple line icons drawn here, not the site's own artwork
    "home": "<path d='M3 10.5 12 3l9 7.5V21h-6v-6H9v6H3z'/>",
    "compass": "<circle cx='12' cy='12' r='9'/><path d='m15.5 8.5-2 5-5 2 2-5z'/>",
    "people": "<circle cx='9' cy='8' r='4'/><path d='M2 21c0-4 3-6 7-6s7 2 7 6M17 11l2 2 4-4'/>",
    "plus": "<rect x='4' y='4' width='16' height='16' rx='3'/><path d='M12 8v8M8 12h8'/>",
    "user": "<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4 4-6 8-6s8 2 8 6'/>",
    "search": "<circle cx='11' cy='11' r='7'/><path d='m20 20-4-4'/>",
    "share": "<path d='M14 5l7 7-7 7v-4c-5 0-8 1-11 5 1-6 4-10 11-11z'/>",
    "dots": "<circle cx='5' cy='12' r='1.6'/><circle cx='12' cy='12' r='1.6'/><circle cx='19' cy='12' r='1.6'/>",
    "addf": "<circle cx='9' cy='8' r='4'/><path d='M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6'/>",
    "heart": "<path d='M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z'/>",
}


def svg(name, size=24, stroke=2):
    return (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='{stroke}' "
            f"stroke-linecap='round' stroke-linejoin='round' aria-hidden='true' style='flex:none'>{ICON[name]}</svg>")


def _bits(comp, tstyle, C, R, esc):
    def nav(items, active):
        out = ""
        for icon, label in items:
            on = label == active
            out += (f"<div class='tkn' style=\"{comp('nav-item-active' if on else 'nav-item')};display:flex;align-items:center;gap:12px;"
                    f"justify-content:flex-start;text-align:left;padding:0 8px;height:40px;border-radius:{R['xs']}\">{svg(icon)}<span>{label}</span></div>")
        return out

    def chips(names, active):
        return "".join(f"<span class='tkc' style=\"{comp('chip-active' if n == active else 'chip')};display:inline-flex;align-items:center;white-space:nowrap\">{n}</span>" for n in names)

    def thumb(color, count, name, w="100%", h="220px", big=False):
        return (f"<div style='min-width:0'><div style=\"{comp('video-card-featured' if big else 'video-card')};background:{color};width:{w};height:{h};"
                f"position:relative;max-width:100%\"><span style=\"{comp('like-count')};position:absolute;left:12px;bottom:10px;display:flex;align-items:center;gap:4px\">"
                f"{svg('heart', 14)}{count}</span></div>"
                f"<div style=\"{comp('creator-name')};display:flex;align-items:center;gap:8px;margin-top:8px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis\">"
                f"<i style='width:20px;height:20px;border-radius:50%;background:{C['fill-soft']};flex:none'></i>{name}</div></div>")

    def tabs(names, active, href=None):
        out = ""
        for n in names:
            on = n == active
            bar = f"<i style='position:absolute;left:0;right:0;bottom:0;height:2px;background:{C['text']}'></i>" if on else ""
            tag = f"a href='{href[n]}'" if href and n in href else "span"
            out += (f"<{tag} style=\"{comp('tab-active' if on else 'tab')};display:inline-flex;align-items:center;justify-content:center;"
                    f"min-width:120px;position:relative;text-decoration:none;padding:0 16px\">{n}{bar}</{tag.split()[0]}>")
        return f"<div style='display:flex;border-bottom:1px solid {C['fill-soft']};overflow-x:auto'>{out}</div>"

    return nav, chips, thumb, tabs


def parts(comp, tstyle, C, R, S, esc):
    nav, chips, thumb, tabs = _bits(comp, tstyle, C, R, esc)
    seg = (f"<div style=\"{comp('segment-track')};display:inline-flex\">"
           f"<span style=\"{comp('segment-active')};box-shadow:rgba(0,0,0,0.06) 0 2px 8px\">Latest</span>"
           f"<span style=\"{comp('segment')}\">Popular</span><span style=\"{comp('segment')}\">Oldest</span></div>")
    search = (f"<div class='tks' style=\"{comp('search')};display:flex;align-items:center;justify-content:flex-start;gap:8px;width:208px;max-width:100%;box-sizing:border-box\">"
              f"{svg('search', 18)}Search</div>")
    playlist = (f"<div style=\"{comp('playlist-card')};display:flex;gap:12px;align-items:center;justify-content:flex-start;text-align:left;box-sizing:border-box;max-width:100%\">"
                f"<i style='width:70px;height:70px;border-radius:{R['xs']};background:{C['secondary']};flex:none'></i>"
                f"<div><div style=\"{tstyle('section-title')};color:{C['text']}\">Weekend picks</div>"
                f"<div style=\"{comp('playlist-meta')};margin-top:8px\">12 posts</div></div></div>")
    side = (f"<div style=\"{comp('side-nav')};display:flex;flex-direction:column;gap:4px;padding:16px;max-width:100%;box-sizing:border-box\">"
            f"<b style=\"{tstyle('display-title')};color:{C['ink']};margin:0 8px 8px\">Brand</b>{search}<div style='height:8px'></div>"
            + nav([("home", "For You"), ("compass", "Explore"), ("people", "Following"), ("plus", "Upload"), ("user", "Profile")], "Explore")
            + f"<button class='b tkl' style=\"{comp('button-primary')};border:0;width:100%;margin:12px 0\">Log in</button>"
            + "".join(f"<div style=\"{comp('footer-link')};padding:3px 8px\">{n}</div>" for n in ("Company", "Program", "Terms &amp; Policies"))
            + f"<div style=\"{comp('copyright')};padding:6px 8px\">© 2026 Brand</div></div>")
    comps = f"""
    <h3>Buttons</h3>
    <div class='crow' style='align-items:center'>
      <button class='b tkl' style="{comp('button-primary')};border:0;width:200px">Log in</button>
      <button class='b tkf' style="{comp('button-follow')};border:0;width:108px">Follow</button>
      <button class='b tkm' style="{comp('button-secondary')};border:0">Message</button>
      <button class='b tkm' aria-label='Share' style="{comp('icon-button')};border:0;width:44px;height:44px;display:inline-flex;align-items:center;justify-content:center;color:{C['ink']}">{svg('share', 20)}</button>
      <button class='b tko' style="{comp('button-outline')};border:1px solid {C['line']};width:168px">Refresh</button>
    </div>
    <h3>Search</h3>
    <div class='crow'>{search}</div>
    <h3>Chips &amp; segments</h3>
    <div class='crow' style='align-items:center;gap:24px'>
      <div style='display:flex;gap:8px;flex-wrap:wrap'>{chips(['All', 'Comedy', 'Food', 'Sports', 'Travel'], 'All')}</div>
      {seg}
    </div>
    <h3>Video &amp; profile cards</h3>
    <div class='crow' style='align-items:flex-start'>
      <div style='width:176px'>{thumb(C['segment-on-dark'], '57.7K', 'creator.one', h='234px')}</div>
      <div style='width:176px'>{thumb(C['segment-on-dark'], '1.2M', 'creator.two', h='234px')}</div>
      <div style='display:flex;flex-direction:column;gap:16px;max-width:100%'>{playlist}<div style='width:420px;max-width:100%'>{tabs(['Videos', 'Favorites', 'Liked'], 'Videos')}</div></div>
    </div>
    <h3>Side menu</h3>
    <div class='crow'><div style='width:240px;max-width:100%;border:1px solid {C['fill-soft']}'>{side}</div></div>
    """
    grid = "".join(f"<div class='tkg'>{thumb(c, n, who, h='234px')}</div>" for c, n, who in (
        (C["primary"], "53.5K", "city.walks"), (C["segment-on-dark"], "1.7M", "home.cook"), (C["primary-hover"], "8,977", "studio.night"),
        (C["segment-on-dark"], "24.8K", "garden.club"), (C["accent-text-dark"], "11.4K", "map.notes"), (C["primary-hover"], "14.3K", "toy.shelf")))
    sample = f"""
    <p class='note' style='margin-top:0'>Sample page assembled from this file's tokens. Names, counts and the colour blocks standing in for videos are placeholders.</p>
    <div class='site tksite' style="background:{C['canvas']};color:{C['text']};display:grid;grid-template-columns:240px minmax(0,1fr)">
      <div class='tkside'>{side}</div>
      <div style='padding:20px 24px;min-width:0'>
        <div style='display:flex;gap:8px;overflow-x:auto;margin-bottom:20px'>{chips(['All', 'Shows', 'Comedy', 'Games', 'Daily Life', 'Sports', 'Food'], 'All')}</div>
        <div class='tkfeat' style='display:grid;grid-template-columns:2fr 1fr 1fr;gap:16px;margin-bottom:24px'>
          {thumb(C['segment-on-dark'], '153.9K', 'featured.creator', h='300px', big=True)}
          {thumb(C['primary'], '57.7K', 'movie.clips', h='130px')}{thumb(C['segment-on-dark'], '14.4K', 'edits.daily', h='130px')}
        </div>
        <div class='tkgrid' style='display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px'>{grid}</div>
      </div>
    </div>"""
    sections = [("buttons", "Buttons", "Buttons"), ("forms", "Search", "Search"), ("swatches", "Chips & Segments", "Chips &amp; segments"),
                ("tile", "Video & Profile Cards", "Video &amp; profile cards"), ("header", "Side Menu", "Side menu")]
    return {"comps": comps, "sample": sample, "sections": sections}


def hero(comp, tstyle, C, R, S, esc, f):
    """The preview's intro, laid out like a TikTok profile: a round avatar, name and handle, counts with labels,
    a pink-red pill and grey pills, then profile tabs over playlist-style cards. Our words, their parts."""
    nav, chips, thumb, tabs = _bits(comp, tstyle, C, R, esc)
    swatch = (f"<svg width='72' height='72' viewBox='0 0 30 30' aria-hidden='true'><rect x='5' y='5' width='9' height='9' rx='2' fill='{C['primary']}'/>"
              f"<rect x='16' y='5' width='9' height='9' rx='2' fill='{C['secondary']}'/><rect x='5' y='16' width='9' height='9' rx='2' fill='{C['canvas']}'/>"
              f"<rect x='16' y='16' width='9' height='9' rx='2' fill='{C['canvas']}' opacity='.4'/></svg>")
    def stat(n, label):
        return f"<span style='white-space:nowrap'><b style=\"{comp('stat-number')}\">{n}</b> <span style=\"{comp('stat-label')}\">{label}</span></span>"
    def card(title, body):
        return (f"<div style=\"{comp('playlist-card')};width:auto;height:auto;min-height:90px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;text-align:left;gap:6px;box-sizing:border-box;padding:14px 16px\">"
                f"<div style=\"{tstyle('section-title')};color:{C['text']}\">{title}</div><div style=\"{comp('playlist-meta')}\">{body}</div></div>")
    other = f"{f['theme'].capitalize()} shown; {f['other']} behind the sun/moon icon above" if f["other"] else "Single theme"
    cards = (card("Collected", f["scanned"]) + card("Font", "TikTokFont, TikTokDisplayFont, TikTok Sans")
             + card("Themes", other))
    return f"""<header style='padding:32px 0 8px'>
  <div class='tkprof' style='display:flex;gap:28px;align-items:center;flex-wrap:wrap'>
    <div class='tkav' style="width:172px;height:172px;border-radius:50%;background:{C['ink']};display:flex;align-items:center;justify-content:center;flex:none">{swatch}</div>
    <div style='min-width:0;flex:1'>
      <div style='display:flex;align-items:baseline;gap:12px;flex-wrap:wrap'>
        <h1 style="{comp('profile-name')};margin:0">{f['title']} DESIGN.md</h1>
        <span style="{comp('profile-handle')}">design analysis</span>
      </div>
      <div style='display:flex;gap:20px;flex-wrap:wrap;margin:8px 0 16px'>{stat(f['colors'], 'Colors')}{stat(f['type'], 'Type styles')}{stat(f['components'], 'Components')}</div>
      <div style='display:flex;gap:8px;flex-wrap:wrap;align-items:center'>
        <a href='index.html#apply' target='_top' class='b tkf' style="{comp('button-follow')};text-decoration:none;display:inline-flex;align-items:center">Use this design</a>
        <a href='#sample' class='b tkm' style="{comp('button-secondary')};text-decoration:none;display:inline-flex;align-items:center">See it together</a>
        <a href='#colors' class='b tkm' aria-label='Colours' style="{comp('icon-button')};width:44px;height:44px;display:inline-flex;align-items:center;justify-content:center;color:{C['ink']}">{svg('dots', 20)}</a>
      </div>
      <p style="{tstyle('body-lg')};color:{C['text']};margin:16px 0 0">Every colour, type style and component, measured from the live site and drawn with its own tokens.</p>
    </div>
  </div>
  <div style='margin:28px 0 20px'>{tabs(['Colors', 'Type', 'Components'], 'Colors', {'Type': '#typography', 'Components': '#buttons'})}</div>
  <div style="{comp('section-title')};margin-bottom:12px">About this file</div>
  <div class='tkcards' style='display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px'>{cards}</div>
</header>"""


def hover_css(C, theme):
    """Measured hover states: Log in deepens, side-menu rows get the soft fill, Refresh lightens with a darker border."""
    return (f".tkl:hover{{background:{C['primary-hover']} !important}}.tkn{{cursor:pointer}}.tkn:hover{{background:{C['fill-soft']}}}"
            f".tko:hover{{background:{C['outline-hover']} !important;border-color:{C['line-hover']} !important}}"
            f"@media(max-width:1000px){{.tkcards{{grid-template-columns:repeat(2,minmax(0,1fr)) !important}}.tkgrid{{grid-template-columns:repeat(3,minmax(0,1fr)) !important}}"
            f".tksite{{grid-template-columns:1fr !important}}.tkside{{display:none}}}}"
            f"@media(max-width:600px){{.tkav{{width:96px !important;height:96px !important}}.tkav svg{{width:44px;height:44px}}.tkprof{{align-items:flex-start !important;gap:16px !important}}.tkcards,.tkgrid{{grid-template-columns:repeat(2,minmax(0,1fr)) !important}}.tkfeat{{grid-template-columns:1fr 1fr !important}}.tkfeat>:first-child{{grid-column:1/-1}}}}")
