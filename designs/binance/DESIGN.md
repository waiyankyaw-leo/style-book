---
version: alpha
name: Binance-design-analysis
analyzedBy: Claude (extracted from the live site's CSS variables and computed styles)
# Third-party analysis, not affiliated with Binance. A style reference only: do not reuse their logo, marks or name.
source: "Live site, desktop 1440px, 2026-12-10, default (dark) theme, then all three pages again in the light theme after switching the site's header toggle. Pages scanned: homepage, /markets/overview, /crypto/buy (Buy BTC with USD). Breakpoints checked at 390, 768, 1024 and 1440px."
sourceFiles: "Theme tokens are CSS custom properties on body and :root named --color-* (for example --color-BtnBg, --color-BasicBg). The names in comments below are those variables."
description: "A dark trading screen where everything else steps back so the numbers stay readable. The page is near-black, cards sit one shade lighter, and text is a soft off-white. Yellow is the only brand colour: a bright yellow for every button you press, a deeper gold for the big headline figures and links. One clean typeface carries every word. Prices read in green when they rise and red when they fall. Buttons and fields have small, crisp corners while cards are softly rounded. A light theme swaps the dark surfaces for white and keeps the same yellow."

colors:
  primary: "#fcd535"          # --color-BtnBg; every yellow button fill
  brand-yellow: "#f0b90b"     # --color-PrimaryYellow / --color-TextLink; hero number, links
  on-primary: "#202630"       # --color-TextOnYellow; label on yellow buttons
  canvas: "#181a20"           # --color-BasicBg; page, header, footer, buy card
  canvas-deep: "#0b0e11"      # --color-SecondaryBg / --color-TradeBg (declared; not seen as a page surface)
  card: "#29313d"             # --color-Vessel / --color-ContainerBg; markets and news cards on the homepage
  card-alt: "#202630"         # --color-CardBg; dialogs and the cookie card on the buy page
  secondary-button: "#333b47" # --color-SecondaryBtn; Log In button
  line: "#333b47"             # --color-Line; field borders on the buy card
  divider: "#2b3139"          # most common 1px border on the homepage (not a named variable)
  input-line: "#434c5a"       # --color-InputLine; the homepage sign-up field border
  text: "#eaecef"             # --color-PrimaryText; most used text color
  text-secondary: "#929aa5"   # --color-SecondaryText; inactive tabs, coin names, footer links
  text-tertiary: "#707a8a"    # --color-TertiaryText; "View All", inactive sub-nav
  text-disabled: "#4f5867"    # --color-DisableText; the inactive Sell tab
  buy: "#2ebd85"              # --color-Buy / --color-Success; price up
  sell: "#f6465d"             # --color-Sell / --color-Error; price down, errors
  emphasize: "#ff693d"        # --color-EmphasizeText (declared; not seen on the scanned pages)
  canvas-light: "#ffffff"     # light theme --color-BasicBg
  surface-light: "#fafafa"    # light theme --color-SecondaryBg / --color-Vessel
  line-light: "#ededed"       # light theme --color-Line; buy card fields, markets page lines
  divider-light: "#eaecef"    # light theme: most common 1px border on the homepage (not a named variable)
  input-light: "#f5f5f5"      # light theme --color-Input
  input-line-light: "#dddddd" # light theme --color-InputLine
  text-light: "#000000"       # light theme --color-PrimaryText and --color-TextOnYellow
  text-secondary-light: "#757575" # light theme --color-SecondaryText
  text-tertiary-light: "#9c9c9c"  # light theme --color-TertiaryText
  link-light: "#d89f00"       # light theme --color-TextLink
  secondary-button-light: "#e6e6e6" # light theme --color-SecondaryBtn
  text-disabled-light: "#bfbfbf"    # light theme --color-DisableText

typography:
  hero-number:   { fontFamily: BinanceNova, fontSize: 72px, fontWeight: 700, lineHeight: 76px }   # "339,126,705 USERS TRUST US"; 32px at 390px
  page-title:    { fontFamily: BinanceNova, fontSize: 48px, fontWeight: 600, lineHeight: 56px }   # h1 "Buy BTC with USD"
  section-title: { fontFamily: BinanceNova, fontSize: 40px, fontWeight: 600, lineHeight: 48px }   # h2; 28px at 768px, 24px at 390px
  hero-sub:      { fontFamily: BinanceNova, fontSize: 24px, fontWeight: 600, lineHeight: 34px }
  amount:        { fontFamily: BinanceNova, fontSize: 24px, fontWeight: 500, lineHeight: 32px }   # amount field on the buy card
  faq-question:  { fontFamily: BinanceNova, fontSize: 20px, fontWeight: 500, lineHeight: 28px }   # 600 on the buy page
  button-lg:     { fontFamily: BinanceNova, fontSize: 20px, fontWeight: 500, lineHeight: 28px }
  footer-heading: { fontFamily: BinanceNova, fontSize: 18px, fontWeight: 500, lineHeight: 24px }
  tab:           { fontFamily: BinanceNova, fontSize: 16px, fontWeight: 600, lineHeight: 24px }
  button:        { fontFamily: BinanceNova, fontSize: 16px, fontWeight: 500, lineHeight: 24px }
  coin-symbol:   { fontFamily: BinanceNova, fontSize: 16px, fontWeight: 500, lineHeight: 24px }
  body-lg:       { fontFamily: BinanceNova, fontSize: 16px, fontWeight: 400, lineHeight: 24px }
  button-sm:     { fontFamily: BinanceNova, fontSize: 14px, fontWeight: 500, lineHeight: 22px }
  nav-link:      { fontFamily: BinanceNova, fontSize: 14px, fontWeight: 500, lineHeight: 22px }
  cookie-banner: { fontFamily: BinancePlex, fontSize: 14px, fontWeight: 500, lineHeight: 19.6px }  # declared on the buy page's cookie banner only; the font is not loaded there, so it renders in the fallback
  body:          { fontFamily: BinanceNova, fontSize: 14px, fontWeight: 400, lineHeight: 20px }   # most common style on every page
  caption:       { fontFamily: BinanceNova, fontSize: 12px, fontWeight: 400, lineHeight: 16px }
  badge:         { fontFamily: BinanceNova, fontSize: 12px, fontWeight: 500, lineHeight: 16px }

rounded:
  xs: 2px          # rare
  sm: 4px          # header Log In / Sign Up, the yellow "New" badge
  md: 8px          # large yellow buttons; most common radius on the markets page
  lg: 10px         # homepage sign-up field, cookie buttons
  xl: 12px         # amount fields on the buy card
  2xl: 16px        # buy card, cookie card
  3xl: 20px        # homepage markets and news cards
  pill: 9999px     # markets page filter chips; coin icons are circles (border-radius 50%)

spacing:
  xxs: 4px         # badge side padding
  xs: 8px          # tab top padding
  sm: 10px         # header button side padding
  md: 12px         # field side padding; card top padding
  base: 16px       # amount field padding; market row inset
  lg: 20px         # card padding
  xl: 24px         # card side padding; footer side padding; large button side padding
  2xl: 32px        # hero Sign Up side padding
  section: 64px    # footer top padding

components:
  button-primary:     { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.md}", padding: 0px 32px, height: 48px }
  button-primary-sm:  { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button-sm}", rounded: "{rounded.sm}", padding: 0px 10px, height: 32px }
  button-primary-lg:  { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button-lg}", rounded: "{rounded.md}", padding: 0px 24px, height: 56px }
  button-secondary-sm: { backgroundColor: "{colors.secondary-button}", textColor: "{colors.text}", typography: "{typography.button-sm}", rounded: "{rounded.sm}", padding: 0px 10px, height: 32px }
  badge-new:          { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.badge}", rounded: "{rounded.sm}", padding: 0px 4px, height: 16px }
  text-field:         { backgroundColor: "{colors.canvas}", textColor: "{colors.text}", typography: "{typography.body-lg}", rounded: "{rounded.lg}", padding: 0px 12px, height: 48px }
  amount-field:       { backgroundColor: "{colors.canvas}", textColor: "{colors.text}", typography: "{typography.amount}", rounded: "{rounded.xl}", padding: 16px, height: 92px }
  market-card:        { backgroundColor: "{colors.card}", textColor: "{colors.text}", typography: "{typography.body}", rounded: "{rounded.3xl}", padding: 12px 24px 20px }
  market-row:         { backgroundColor: "{colors.canvas}", textColor: "{colors.text}", typography: "{typography.coin-symbol}", padding: 0px 0px 0px 16px, height: 64px }
  tab:                { backgroundColor: "{colors.card}", textColor: "{colors.text-secondary}", typography: "{typography.tab}", padding: 8px 0px 0px, height: 40px }
  tab-active:         { backgroundColor: "{colors.card}", textColor: "{colors.text}", typography: "{typography.tab}", padding: 8px 0px 0px, height: 40px }
  price-up:           { textColor: "{colors.buy}", typography: "{typography.body-lg}" }
  price-down:         { textColor: "{colors.sell}", typography: "{typography.body-lg}" }
  buy-card:           { backgroundColor: "{colors.canvas}", textColor: "{colors.text}", rounded: "{rounded.2xl}", padding: 24px 28px 16px }
  header:             { backgroundColor: "{colors.canvas}", textColor: "{colors.text}", typography: "{typography.nav-link}", height: 64px }
  hero-number:        { textColor: "{colors.brand-yellow}", typography: "{typography.hero-number}" }
  text-link:          { textColor: "{colors.brand-yellow}", typography: "{typography.body}" }
  view-all:           { textColor: "{colors.text-tertiary}", typography: "{typography.body}" }
  tab-disabled:       { backgroundColor: "{colors.canvas}", textColor: "{colors.text-disabled}", typography: "{typography.faq-question}" }
  tab-disabled-light: { backgroundColor: "{colors.canvas-light}", textColor: "{colors.text-disabled-light}", typography: "{typography.faq-question}" }
  dialog:             { backgroundColor: "{colors.card-alt}", textColor: "{colors.text}", rounded: "{rounded.2xl}" }
  header-light:       { backgroundColor: "{colors.canvas-light}", textColor: "{colors.text-light}", typography: "{typography.nav-link}", height: 64px }
  market-card-light:  { backgroundColor: "{colors.surface-light}", textColor: "{colors.text-light}", rounded: "{rounded.3xl}", padding: 12px 24px 20px }
  button-primary-light: { backgroundColor: "{colors.primary}", textColor: "{colors.text-light}", typography: "{typography.button}", rounded: "{rounded.md}", padding: 0px 32px, height: 48px }
  button-secondary-sm-light: { backgroundColor: "{colors.secondary-button-light}", textColor: "{colors.text-light}", typography: "{typography.button-sm}", rounded: "{rounded.sm}", padding: 0px 10px, height: 32px }
  text-link-light:    { textColor: "{colors.link-light}", typography: "{typography.body}" }
  footer:             { backgroundColor: "{colors.canvas}", textColor: "{colors.text-secondary}", typography: "{typography.body}", padding: 64px 24px }
  button-primary-focus: { backgroundColor: "{colors.brand-yellow}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.md}", padding: 0px 32px, height: 48px }
  nav-link:           { textColor: "{colors.text}", typography: "{typography.nav-link}" }
  nav-link-hover:     { textColor: "{colors.brand-yellow}", typography: "{typography.nav-link}" }
  nav-link-light:     { textColor: "{colors.text-light}", typography: "{typography.nav-link}" }
  nav-link-hover-light: { textColor: "{colors.link-light}", typography: "{typography.nav-link}" }
  tab-hover:          { backgroundColor: "{colors.card}", textColor: "{colors.text}", typography: "{typography.tab}", padding: 8px 0px 0px, height: 40px }
  tab-light:          { backgroundColor: "{colors.surface-light}", textColor: "{colors.text-secondary-light}", typography: "{typography.tab}", padding: 8px 0px 0px, height: 40px }
  tab-hover-light:    { backgroundColor: "{colors.surface-light}", textColor: "{colors.text-light}", typography: "{typography.tab}", padding: 8px 0px 0px, height: 40px }
  footer-link-hover:  { textColor: "{colors.text}", typography: "{typography.body}" }
  view-all-hover:     { textColor: "{colors.text-secondary}", typography: "{typography.body}" }
  view-all-light:     { textColor: "{colors.text-tertiary-light}", typography: "{typography.body}" }
  view-all-hover-light: { textColor: "{colors.text-secondary-light}", typography: "{typography.body}" }
---

# Binance

## Overview

> Third-party analysis. Not affiliated with or endorsed by Binance. Values were measured from the public website; the name, logo and marks belong to their owners.

Binance opens dark by default: the page is `{colors.canvas}` (#181A20), the market and news cards sit one step lighter at `{colors.card}` (#29313D), and text is off-white `{colors.text}` (#EAECEF) with two quieter greys for secondary and tertiary text. Yellow is the only brand color, and it is split in two: `{colors.primary}` (#FCD535) fills every button that asks you to act (Sign Up, Log In/Sign Up, Accept Cookies), while `{colors.brand-yellow}` (#F0B90B) colors the big user-count number and links.

Every word is set in **BinanceNova**, with Arial as the declared fallback. Numbers use the same family: prices, percentages and the user count are all BinanceNova, whose digits are equal width by default, so columns line up without tabular figures. Market data reads through color: green `{colors.buy}` for prices going up and red `{colors.sell}` for prices going down, as plain text, never as a fill.

The header has a theme toggle. The light theme swaps the canvas to white, text to black and borders to light greys, and keeps the same yellow buttons. Both themes are described here; dark is what a first-time visitor sees.

**Key characteristics:**
- One yellow pair: #FCD535 for button fills, #F0B90B for numbers and links. Labels on yellow are dark (#202630), never white.
- Depth comes from surface steps, not shadows: #181A20 page → #29313D cards.
- BinanceNova at modest weights: 400 for body, 500 for buttons and nav, 600 for headings, 700 only for the hero number.
- Small corners on controls (4px in the header, 8px on large buttons), soft corners on cards (16–20px), and pills for filter chips.
- Green and red carry price direction as text color.

## Colors

Source: `--color-*` custom properties on `body` and `:root`, plus computed styles on the three scanned pages.

### Brand & Action
- **Button Yellow** (`{colors.primary}` — #fcd535): the fill of every yellow button and the "New" badge.
- **Brand Yellow** (`{colors.brand-yellow}` — #f0b90b): the hero user-count number and text links.
- **On Yellow** (`{colors.on-primary}` — #202630): labels on yellow buttons and badges.
- **Secondary Button** (`{colors.secondary-button}` — #333b47): the Log In button in the header.

### Surface
- **Canvas** (`{colors.canvas}` — #181a20): the page, header, footer and the buy card. The most common background on every page.
- **Card** (`{colors.card}` — #29313d): the markets and news cards on the homepage.
- **Card Alt** (`{colors.card-alt}` — #202630): dialog surfaces such as the cookie card on the buy page.
- **Deep Canvas** (`{colors.canvas-deep}` — #0b0e11): declared for trading backgrounds; not seen in use.

### Lines
- **Line** (`{colors.line}` — #333b47): 1px borders of the amount fields on the buy card.
- **Divider** (`{colors.divider}` — #2b3139): the most common 1px border on the homepage.
- **Input Line** (`{colors.input-line}` — #434c5a): the border of the homepage sign-up field.

### Text
- **Text** (`{colors.text}` — #eaecef): headings, body, prices. The most used text color on every page.
- **Secondary** (`{colors.text-secondary}` — #929aa5): inactive tabs, coin names, footer links.
- **Tertiary** (`{colors.text-tertiary}` — #707a8a): "View All" links and inactive sub-navigation.
- **Disabled** (`{colors.text-disabled}` — #4f5867): the inactive Sell tab on the buy card.

### Market & Status
- **Buy / Up** (`{colors.buy}` — #2ebd85): rising prices and positive changes; also the success color.
- **Sell / Down** (`{colors.sell}` — #f6465d): falling prices and negative changes; also the error color.
- **Emphasize** (`{colors.emphasize}` — #ff693d): declared in the theme; not seen in use.

### Light Theme
- **Light Canvas** (`{colors.canvas-light}` — #ffffff): the page in the light theme.
- **Light Surface** (`{colors.surface-light}` — #fafafa): cards and secondary backgrounds in the light theme.
- **Light Line** (`{colors.line-light}` — #ededed): field borders on the buy card and lines on the markets page in the light theme.
- **Light Divider** (`{colors.divider-light}` — #eaecef): the most common 1px border on the homepage in the light theme.
- **Light Input** (`{colors.input-light}` — #f5f5f5): field fills in the light theme.
- **Light Input Line** (`{colors.input-line-light}` — #dddddd): field borders in the light theme.
- **Light Text** (`{colors.text-light}` — #000000): text, and the label on yellow buttons, in the light theme.
- **Light Secondary** (`{colors.text-secondary-light}` — #757575): secondary text in the light theme.
- **Light Tertiary** (`{colors.text-tertiary-light}` — #9c9c9c): tertiary text in the light theme.
- **Light Link** (`{colors.link-light}` — #d89f00): links in the light theme, a darker yellow for contrast on white.
- **Light Secondary Button** (`{colors.secondary-button-light}` — #e6e6e6): the Log In button in the light theme.
- **Light Disabled** (`{colors.text-disabled-light}` — #bfbfbf): disabled text, such as the inactive Sell tab, in the light theme.

## Typography

### Font Family
**BinanceNova** sets the whole interface; the declared stack is `BinanceNova, Arial, sans-serif`. Prices, percentages, volumes and counters are BinanceNova too (229 of 229 numbers checked across the three pages); its digits are equal width, and no `tabular-nums` setting is used. **BinancePlex** is declared only on the buy page's cookie banner text and buttons, and is not loaded there, so it falls back to a system font.

### Hierarchy

| Token | Size | Weight | Line height | Use |
|---|---|---|---|---|
| `{typography.hero-number}` | 72px | 700 | 76px | Homepage "339,126,705 USERS TRUST US" (32px at 390px) |
| `{typography.page-title}` | 48px | 600 | 56px | Page h1, e.g. "Buy BTC with USD" |
| `{typography.section-title}` | 40px | 600 | 48px | Section h2 (28px at 768px, 24px at 390px) |
| `{typography.hero-sub}` | 24px | 600 | 34px | "The World's Leading Cryptocurrency Exchange" |
| `{typography.amount}` | 24px | 500 | 32px | Amount fields on the buy card |
| `{typography.faq-question}` | 20px | 500 | 28px | FAQ questions (600 on the buy page) |
| `{typography.button-lg}` | 20px | 500 | 28px | The full-width Log In/Sign Up button |
| `{typography.footer-heading}` | 18px | 500 | 24px | Footer column headings |
| `{typography.tab}` | 16px | 600 | 24px | Card tabs (Popular, New Listing) |
| `{typography.button}` | 16px | 500 | 24px | Large yellow buttons |
| `{typography.coin-symbol}` | 16px | 500 | 24px | Coin symbols in market rows |
| `{typography.body-lg}` | 16px | 400 | 24px | Field text, prices in rows |
| `{typography.button-sm}` | 14px | 500 | 22px | Header buttons |
| `{typography.nav-link}` | 14px | 500 | 22px | Top navigation |
| `{typography.cookie-banner}` | 14px | 500 | 19.6px | Cookie banner on the buy page (BinancePlex declared, not loaded) |
| `{typography.body}` | 14px | 400 | 20px | Default text; the most common style on every page |
| `{typography.caption}` | 12px | 400 | 16px | Small labels |
| `{typography.badge}` | 12px | 500 | 16px | The "New" badge |

### Principles
Size carries the hierarchy and weight stays moderate: 400 for reading, 500 for anything you press, 600 for headings and tabs, and 700 only for the hero number. No text is uppercase except the hero line, which is written in capitals.

## Layout

### Spacing System
Values seen repeatedly: 4px (badge padding), 8px (tab padding), 10px (header button padding), 12px (field padding, card top padding), 16px (amount field padding, market row inset), 20px and 24px (card padding), 32px (large button padding), 64px (footer top padding).

### Grid & Container
The homepage hero splits into a text column on the left and a stack of two cards on the right (markets, then news), each about 530px wide at 1440px. Page content on the buy page sits in a 1200px column.

### Whitespace Philosophy
Dense inside the cards (64px market rows, 20–24px card padding), generous between the hero blocks.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Page, header, cards, buttons |
| Surface step | `{colors.canvas}` → `{colors.card}` | Cards are lighter than the page instead of shadowed |
| Floating | `rgba(0,0,0,0.4) -2px 0 14px, rgba(0,0,0,0.2) 0 0 6px, rgba(255,255,255,0.2) 0 0 2px inset` | The cookie card, dark theme |
| Floating (light) | `rgba(17,17,26,0.05) 0 8px 32px, rgba(17,17,26,0.1) 0 4px 16px` | The cookie card, light theme |

### Decorative Depth
Laurel-wreath badges ("No.1 Customer Assets") and coin icons; no gradients on surfaces.

## Shapes

### Border Radius Scale

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 2px | Rare |
| `{rounded.sm}` | 4px | Header Log In and Sign Up, the "New" badge |
| `{rounded.md}` | 8px | Large yellow buttons; most common on the markets page |
| `{rounded.lg}` | 10px | Homepage sign-up field, cookie buttons |
| `{rounded.xl}` | 12px | Amount fields on the buy card |
| `{rounded.2xl}` | 16px | Buy card, cookie card |
| `{rounded.3xl}` | 20px | Homepage markets and news cards |
| `{rounded.pill}` | 9999px | Filter chips on the markets page |

Coin icons are circles, set as `border-radius: 50%` on the site.

## Components

### Buttons

**`button-primary`**: #FCD535 fill, #202630 label, 16px / 500, 48px tall, 32px side padding, 8px radius (the hero Sign Up).

**`button-primary-sm`** and **`button-secondary-sm`**: the header pair, 32px tall, 10px side padding, 4px radius, 14px / 500. Sign Up is yellow; Log In is #333B47 with #EAECEF text.

**`button-primary-lg`**: the full-width Log In/Sign Up on the buy card, 56px tall, 20px / 500, 8px radius.

**`badge-new`**: the yellow "New" tag in the navigation, 16px tall, 12px / 500, 4px radius.

**Hover and focus:** every yellow and grey button fades to 80% opacity under the pointer; the colour itself does not change. When a yellow button has keyboard focus, its fill deepens to the brand yellow (`button-primary-focus`). The same holds in both themes.

### Inputs & Forms

**`text-field`**: the homepage sign-up field, 48px tall, 1px #434C5A border, 10px radius, 12px side padding, 16px text.

**`amount-field`**: the Spend and Receive boxes on the buy card, 92px tall, 1px #333B47 border, 12px radius, 16px padding, a 14px label above a 24px / 500 amount.

**Field hover and focus:** the field's 1px border turns brand yellow (#F0B90B) on hover and stays yellow while the field has focus, in both themes. There is no glow or outline ring; the border colour is the only signal.

### Cards & Lists

**`market-card`**: #29313D, 20px radius, padding 12px 24px 20px, holding tabs (Popular, New Listing, Stocks) and coin rows.

**`tab`** / **`tab-active`**: 16px / 600, 40px tall; inactive #929AA5, active #EAECEF with a short yellow bar under it.

**`market-row`**: 64px tall on the markets page, coin icon and symbol on the left, price, then the change in `{colors.buy}` or `{colors.sell}`.

**`buy-card`**: the Buy / Sell card, #181A20 with 16px radius and padding 24px 28px 16px; the active tab is #EAECEF, the inactive one #4F5867.

### Navigation

**`header`**: 64px tall at every width, #181A20, the yellow wordmark, 14px / 500 links, then search, Log In, Sign Up and icons on the right.

**`footer`**: #181A20, 64px top padding, 18px / 500 column headings, 14px #929AA5 links.

**Hover in the navigation:** header links (`nav-link`) turn brand yellow in the dark theme and the deeper gold link colour in the light theme (`nav-link-hover`, `nav-link-hover-light`). Tabs, footer links and View All step one shade brighter (`tab-hover`, `footer-link-hover`, `view-all-hover`): grey text becomes the main text colour, and the faintest grey becomes the secondary grey.

## Do's and Don'ts

### Do
- Use #FCD535 with a dark #202630 label for every main action.
- Keep #F0B90B for numbers and links, not button fills.
- Separate cards from the page with the surface step (#181A20 → #29313D), not shadows.
- Show price direction with green #2EBD85 and red #F6465D text.
- Use 4px corners on small header buttons, 8px on large buttons, 16–20px on cards.

### Don't
- Don't put white text on yellow.
- Don't add a second accent color; yellow is the only one.
- Don't use green or red as card or button fills for general states.
- Don't use heavy weights for body text; 700 is only for the hero number.

## Responsive Behavior

### Breakpoints
Measured on the homepage at each width (2026-12-10).

| Width | What changes |
|---|---|
| 390px | Desktop navigation links hidden; hero number 32px; section titles 24px; header stays 64px |
| 768px | Navigation links shown; hero number 72px; section titles 28px |
| 1024px | Section titles 40px |
| 1440px | Same as 1024px; hero and cards side by side |

## Iteration Guide

1. Reference tokens by name (`{colors.primary}`, `{rounded.md}`) rather than hex values.
2. Pick the theme first. Dark uses the `canvas`/`card`/`text` tokens; light uses the `-light` tokens. Yellow and green/red stay the same in both.
3. Every value here was measured from the live site on 2026-12-10. When you add or correct one, re-measure it from the live site and note which page it came from.

## Known Gaps

- **Pages not scanned:** trading (spot, futures), account, deposit and withdraw flows, Square, Earn.
- **Viewports:** visual scan at 1440px; 390, 768 and 1024px were checked numerically on the homepage only, in both themes.
- **States not observed:** the pressed (mouse-down) state of buttons, focus on links and tabs, form errors, the open navigation menus. Hover and focus of buttons and fields, and hover of links and tabs, are measured.
- **Light theme:** scanned on all three pages at 1440px. Every component measured in the dark theme has the same size, radius and padding in the light theme; only colours change. At 390 and 768px the light theme uses the same colours as at 1440px, with no overflow.
- **Tab underline:** the active tab's short yellow bar was seen in screenshots but not measured.
- **BinancePlex:** declared only on the buy page's cookie banner and not loaded on the scanned pages; whether other pages (such as trading) load it and use it for numbers is unknown.
- **Market row on the homepage:** rows were measured on the markets page (64px); the homepage card rows look shorter but were not measured.
- **Lint status:** `@google/design.md` reports 0 errors and 12 warnings. Three are real and kept as measured: the inactive Sell tab is below WCAG AA in both themes (2.42:1 in dark; the pale grey on white in light), and the inactive market tab in the light theme is just under it (4.41:1). Seven are border and field colours that a component can't reference in this format (`line`, `divider`, `input-line`, `line-light`, `divider-light`, `input-light`, `input-line-light`). Two are declared on the site but not seen in use (`canvas-deep`, `emphasize`).
- **First-visit state:** a cookie card covers the lower right of the page until a choice is made.
