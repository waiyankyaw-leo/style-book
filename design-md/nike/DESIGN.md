---
version: alpha
name: Nike-design-analysis
analyzedBy: Claude (extracted from the live site's CSS variables and computed styles)
# A style reference only: do not reuse their logo, the Swoosh, marks or name.
source: "Live site, nike.com UK store (nike.com/gb), desktop 1440px, 2026-12-10, light theme only. Pages scanned: the home page, the men's shoes listing (/w/mens-shoes-nik1zy7ok), one product page (Air Jordan 4 Retro OG 'Bred') and the Bag (/cart). Layout re-measured at 1024, 768 and 390px."
sourceFiles: "Theme tokens are CSS custom properties on the root element from Nike's Podium design system, named --podium-cds-* (for example --podium-cds-color-black, --podium-cds-button-border-radius) with a newer --pds-* set beside them. The names in comments below are those variables; values without one were read from rendered elements."
description: "A white store where the product photo is the colour. Everything else is one near-black, a mid grey and a light grey: black pill buttons, a grey search pill, thin grey lines. Two oranges are kept for small signals: a burnt orange for 'Just In' and 'Bestseller' and Nike's bright orange for the member offer. Big campaign headlines run in a tall condensed uppercase face."

colors:
  primary: "#111111"          # --podium-cds-button-color-bg-primary (= --podium-cds-color-black); Add to Bag, the selected location button
  primary-hover: "#707072"    # --podium-cds-button-color-bg-primary-hover (grey-500); Add to Bag under the pointer
  on-primary: "#ffffff"       # label on black buttons
  canvas: "#ffffff"           # --podium-cds-color-bg-primary; page, header, footer
  surface: "#f5f5f5"          # --podium-cds-color-bg-secondary (grey-100); top utility bar, search pill, sold-out size
  hover-fill: "#e5e5e5"       # --podium-cds-color-bg-hover (grey-200); round icon buttons under the pointer, disabled Checkout
  ink: "#111111"              # --podium-cds-color-text-primary; headings, nav, product names, prices
  text-secondary: "#707072"   # --podium-cds-color-text-secondary (grey-500); product subtitles, footer links, search placeholder
  text-disabled: "#9e9ea0"    # --podium-cds-color-text-disabled (grey-400); a sold-out size, struck through
  text-faint: "#cacacb"       # label of the disabled Checkout button (grey-300)
  line: "#cacacb"             # --podium-cds-color-border-secondary (grey-300); size boxes, the Favourite button ring
  line-soft: "#e5e5e5"        # --podium-cds-color-border-tertiary (grey-200); filter rows, the bag total rule, footer rule
  line-strong: "#111111"      # --podium-cds-color-border-active; a size box under the pointer
  on-image: "#ffffff"         # white pill buttons and headlines over campaign photos
  on-image-hover: "#cacacb"   # a white pill over a photo under the pointer
  badge: "#d33918"            # --podium-cds-color-text-badge (orange-500); "Just In", "Bestseller"
  brand-orange: "#ff5000"     # --podium-cds-color-brand-nike-orange (orange-400); the member delivery offer in the Bag
  focus: "#1151ff"            # --podium-cds-color-focus-ring (blue-500); declared keyboard focus ring (not observed)

typography:
  campaign:        { fontFamily: Nike Futura ND, fontSize: 76px, fontWeight: 500, lineHeight: 68.4px }   # hero headlines, "SHOP OUR ICONS"; set in uppercase
  heading:         { fontFamily: Helvetica Now Display Medium, fontSize: 24px, fontWeight: 500, lineHeight: 28.8px }  # section titles, Bag, Summary
  page-title:      { fontFamily: Helvetica Now Text Medium, fontSize: 24px, fontWeight: 500, lineHeight: 31.2px }     # listing title "Men's Trainers & Shoes (554)"
  product-title:   { fontFamily: Helvetica Now Display Medium, fontSize: 20px, fontWeight: 500, lineHeight: 24px }    # product page name
  nav:             { fontFamily: Helvetica Now Text Medium, fontSize: 16px, fontWeight: 500, lineHeight: 28px }      # New, Men, Women...
  button:          { fontFamily: Helvetica Now Text Medium, fontSize: 16px, fontWeight: 500, lineHeight: 24px }      # every pill button; product names, the product page price, "Select Size"
  body:            { fontFamily: Helvetica Now Text, fontSize: 16px, fontWeight: 400, lineHeight: 24px }             # product subtitles, Sort By
  body-relaxed:    { fontFamily: Helvetica Now Text, fontSize: 16px, fontWeight: 400, lineHeight: 28px }             # size labels, listing prices, descriptions, bag rows
  footer-link:     { fontFamily: Helvetica Now Text Medium, fontSize: 14px, fontWeight: 500, lineHeight: 21px }      # footer headings and links, Size Guide
  caption-strong:  { fontFamily: Helvetica Now Text Medium, fontSize: 12px, fontWeight: 500, lineHeight: 18px }      # top utility links; the most common style
  caption:         { fontFamily: Helvetica Now Text, fontSize: 12px, fontWeight: 400, lineHeight: 18px }             # labels under the icon shoes

rounded:
  xs: 4px          # --podium-cds-size-border-radius-s; size boxes
  sm: 8px          # --podium-cds-size-border-radius-m
  md: 12px         # --podium-cds-size-border-radius-l
  lg: 24px         # --podium-cds-size-border-radius-xl; the search pill
  pill: 30px       # --podium-cds-button-border-radius; every button and round icon button

spacing:
  xs: 4px          # --podium-cds-size-spacing-xs
  sm: 8px          # --podium-cds-size-spacing-s; product card side padding
  md: 12px         # --podium-cds-size-spacing-m; padding above product card details
  lg: 24px         # --podium-cds-size-spacing-l; button side padding
  xl: 36px         # --podium-cds-size-spacing-xl
  page: 48px       # --podium-cds-size-spacing-grid-exterior-gutter-l; page edge at desktop
  xxl: 60px        # --podium-cds-size-spacing-xxl
  xxxl: 84px       # --podium-cds-size-spacing-xxxl

components:
  top-bar:              { backgroundColor: "{colors.surface}", textColor: "{colors.ink}", typography: "{typography.caption-strong}", height: 36px, padding: 0px 48px }
  nav-bar:              { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.nav}", height: 60px, padding: 0px 48px }
  nav-link:             { textColor: "{colors.ink}", typography: "{typography.nav}" }
  search:               { backgroundColor: "{colors.surface}", textColor: "{colors.text-secondary}", typography: "{typography.button}", rounded: "{rounded.lg}", height: 36px, width: 168px }
  icon-button:          { textColor: "{colors.ink}", rounded: "{rounded.pill}", size: 36px, padding: 6px }
  icon-button-hover:    { backgroundColor: "{colors.hover-fill}", textColor: "{colors.ink}", rounded: "{rounded.pill}", size: 36px, padding: 6px }
  button-primary:       { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 18px 24px, height: 60px }
  button-primary-hover: { backgroundColor: "{colors.primary-hover}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 18px 24px, height: 60px }
  button-secondary:     { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 18px 24px, height: 60px }
  button-on-image:      { backgroundColor: "{colors.on-image}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 6px 16px, height: 36px }
  button-on-image-hover: { backgroundColor: "{colors.on-image-hover}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 6px 16px, height: 36px }
  button-disabled:      { backgroundColor: "{colors.hover-fill}", textColor: "{colors.text-faint}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 18px 24px, height: 60px }
  size-option:          { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.body-relaxed}", rounded: "{rounded.xs}", width: 196px, height: 48px }
  size-option-hover:    { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.body-relaxed}", rounded: "{rounded.xs}", width: 196px, height: 48px }
  size-option-disabled: { backgroundColor: "{colors.surface}", textColor: "{colors.text-disabled}", typography: "{typography.body-relaxed}", rounded: "{rounded.xs}", width: 196px, height: 48px }
  product-card:         { backgroundColor: "{colors.surface}", textColor: "{colors.ink}", typography: "{typography.button}", padding: 0px 8px, width: 364px }
  product-badge:        { textColor: "{colors.badge}", typography: "{typography.button}" }
  product-name:         { textColor: "{colors.ink}", typography: "{typography.button}" }
  product-subtitle:     { textColor: "{colors.text-secondary}", typography: "{typography.body}" }
  product-price:        { textColor: "{colors.ink}", typography: "{typography.body-relaxed}" }
  product-page-price:   { textColor: "{colors.ink}", typography: "{typography.button}" }
  product-page-title:   { textColor: "{colors.ink}", typography: "{typography.product-title}" }
  listing-title:        { textColor: "{colors.ink}", typography: "{typography.page-title}" }
  section-title:        { textColor: "{colors.ink}", typography: "{typography.heading}" }
  campaign-headline:    { textColor: "{colors.on-image}", typography: "{typography.campaign}" }
  filter-row:           { textColor: "{colors.ink}", typography: "{typography.button}", height: 48px }
  member-offer:         { textColor: "{colors.brand-orange}", typography: "{typography.heading}" }
  summary-total:        { textColor: "{colors.ink}", typography: "{typography.button}", padding: 14px 0px }
  footer:               { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.footer-link}", padding: 48px }
  footer-link:          { textColor: "{colors.text-secondary}", typography: "{typography.footer-link}" }
---

# Nike

## Overview

Nike's store is built so the product photo is the only colour on the page. Around it there are just three values: a near-black (#111111, never pure black), a mid grey for secondary text, and a light grey for fills and lines. Buttons are full pills, black for the action that matters (**Add to Bag**) and outlined for the one beside it (**Favourite**).

Two oranges are kept for small signals. A burnt orange marks **Just In** and **Bestseller** above product names, and Nike's bright orange headlines the member delivery offer in the Bag. Nothing else on the page carries colour.

Text is **Helvetica Now** throughout, in a Text cut for reading and a Display cut for titles, almost always at weight 500. Campaign headlines on the home page switch to **Nike Futura ND**, a tall condensed face set in uppercase at 76px. Both families are Nike's licensed or own fonts and are not public; the site's declared fallback is Helvetica, then Arial.

The site shows one light theme. Its stylesheets also declare a dark set of variables (`[data-pds-theme="dark"]`), but none of the scanned pages used it, so only light is described here.

## Colors

### Brand & Action
- **Primary** (`{colors.primary}` — #111111): Add to Bag and other main buttons.
- **Primary Hover** (`{colors.primary-hover}` — #707072): Add to Bag under the pointer.
- **Badge** (`{colors.badge}` — #d33918): "Just In" and "Bestseller" on product cards.
- **Brand Orange** (`{colors.brand-orange}` — #ff5000): the member delivery offer at the top of the Bag.
- **Focus** (`{colors.focus}` — #1151ff): the declared keyboard focus ring; not observed.

### Surface
- **Canvas** (`{colors.canvas}` — #ffffff): page, header, footer.
- **Surface** (`{colors.surface}` — #f5f5f5): the thin utility bar at the very top, the search pill and a sold-out size.
- **Hover Fill** (`{colors.hover-fill}` — #e5e5e5): round icon buttons under the pointer, and the disabled Checkout button.

### Text
- **Ink** (`{colors.ink}` — #111111): headings, navigation, product names and prices.
- **Secondary** (`{colors.text-secondary}` — #707072): product subtitles ("Men's Shoes"), footer links and the search placeholder.
- **Disabled** (`{colors.text-disabled}` — #9e9ea0): a sold-out size, struck through.
- **On Image** (`{colors.on-image}` — #ffffff): campaign headlines and white pill buttons over photos.

### Lines
- **Line** (`{colors.line}` — #cacacb): the 1px border of size boxes and the Favourite button's ring.
- **Line Soft** (`{colors.line-soft}` — #e5e5e5): between filter groups, above the Bag total, across the footer.
- **Line Strong** (`{colors.line-strong}` — #111111): a size box under the pointer.

## Typography

### Font Family
**Helvetica Now Text** (400) and **Helvetica Now Text Medium** (500) for reading and controls; **Helvetica Now Display Medium** for titles; **Nike Futura ND** for campaign headlines. None are public. Fallbacks declared by the site: Helvetica, Arial, sans-serif.

### Hierarchy

| Token | Size / Weight / Line | Use |
|---|---|---|
| `campaign` | 76px / 500 / 68.4px | Campaign headlines, uppercase, Nike Futura ND |
| `heading` | 24px / 500 / 28.8px | Section titles, Bag, Summary |
| `page-title` | 24px / 500 / 31.2px | Listing title |
| `product-title` | 20px / 500 / 24px | Product page name |
| `nav` | 16px / 500 / 28px | Main navigation |
| `button` | 16px / 500 / 24px | Buttons, product names, the product page price |
| `body` | 16px / 400 / 24px | Product subtitles |
| `body-relaxed` | 16px / 400 / 28px | Size labels, listing prices, descriptions, bag rows |
| `footer-link` | 14px / 500 / 21px | Footer headings and links |
| `caption-strong` | 12px / 500 / 18px | Top utility links; the most common style |
| `caption` | 12px / 400 / 18px | Labels under the icon shoes |

### Principles
One weight does almost everything: 500 for names, buttons and navigation, 400 for subtitles, listing prices and longer reading. Sizes stay small and close together (12, 14, 16, 20, 24px) until a campaign headline jumps to 76px.

## Layout

### Spacing System
Podium's steps are 4, 8, 12, 24, 36, 60, 84 and 120px. Pages sit 48px in from the edge at desktop; product cards are padded 8px at the sides with 12px above their details; size boxes are 7px apart.

### Grid & Container
The listing puts a 240px filter column on the left and three columns of square product images (348px) beside it at 1440px. The product page pairs a large image gallery with a 400px column of name, price, sizes and buttons. The Bag pairs the item list with a 335px Summary column.

### Whitespace Philosophy
Generous white space around small type. Product images sit edge to edge on their own light grey studio backgrounds with no frame, shadow or corner.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Page, cards, buttons, images |
| Rule | `#e5e5e5 0 -1px 0 0 inset` | The line under the promo message bar and between product page accordion rows |
| Raised | `rgba(17,17,17,0.06) 0 4px 8px, rgba(17,17,17,0.03) 0 0 24px 4px` | Drop-down menus such as the footer's location menu (--podium-cds-shadow-100) |
| Pop-up | `rgba(0,0,0,0.12) 0 0 15px 3px` | The location prompt |

### Decorative Depth
None. Depth comes from the photography.

## Shapes

### Border Radius Scale

| Token | Value | Use |
|---|---|---|
| `xs` | 4px | Size boxes |
| `sm` | 8px | Declared step |
| `md` | 12px | Declared step |
| `lg` | 24px | The search pill |
| `pill` | 30px | Every button and round icon button |

Product images have square corners.

## Components

### Buttons

**`button-primary`**: Add to Bag, black with a white label, 60px tall, full pill, 18px × 24px padding, 16px / 500. Under the pointer it turns grey (`button-primary-hover`).

**`button-secondary`**: Favourite, the same size on white with a 1px light grey ring drawn inside it and an ink label. The ring did not change under the pointer during the scan.

**`button-on-image`**: "Shop Adults" and "Shop Kids" over campaign photos, white pills 36px tall with 6px × 16px padding. Under the pointer they turn light grey (`button-on-image-hover`).

**`button-disabled`**: Checkout in an empty Bag, the light grey fill with a pale grey label.

**`icon-button`**: favourites and bag in the header, 36px round with no fill; under the pointer they get the light grey fill (`icon-button-hover`). Carousel arrows on the product page are the same at 48px.

### Size Picker

**`size-option`**: a two-column grid of 196 × 48px boxes, 7px apart, white with a 1px `{colors.line}` border and 4px corners, label in 16px / 400. Under the pointer the border turns ink (`size-option-hover`). A sold-out size (`size-option-disabled`) is grey with its label struck through in `{colors.text-disabled}`.

### Inputs

**`search`**: a 168 × 36px pill on `{colors.surface}`, 24px corners, a magnifier and "Search" in the mid grey. No border.

### Product

**`product-card`**: a square photo on its own light grey background, then 12px of padding before a coloured badge (`product-badge`), the name (`product-name`), the subtitle (`product-subtitle`) and the price (`product-price`, 16px / 400). Some cards add a row of 48px colourway thumbnails under the photo.

**`product-page-title`**: 20px / 500 Display, then the subtitle in mid grey and the price in 16px / 500 (`product-page-price`).

### Bag

**`member-offer`**: a 24px headline in `{colors.brand-orange}` above a line of body text with underlined Sign up / Sign in links (the underline is a 1px inset line, not a text decoration).

**`summary-total`**: Subtotal, Estimated Delivery and Total rows in 16px, the Total row between two `{colors.line-soft}` rules, then the full-width Checkout pill.

### Navigation

**`top-bar`**: a 36px light grey strip with small links (Find a Store, Help, Join Us, Sign In) on the right.

**`nav-bar`**: 60px white bar: the logo on the left, centred category links (`nav-link`, 16px / 500), search and two icon buttons on the right.

**`filter-row`**: listing filters, 48px rows in 16px / 500 separated by `{colors.line-soft}` lines, each with a chevron.

**`footer`**: white, 48px padding, column headings in 14px / 500 ink and links in the same size in mid grey (`footer-link`).

## Do's and Don'ts

### Do
- Let photography carry all of the colour.
- Use #111111 for text and the main button, not pure black.
- Make every button a full pill; black for the one main action, outlined or white for the rest.
- Keep type at weight 500 for anything you name, price or press.

### Don't
- Don't put corners, borders or shadows on product images.
- Don't use the oranges for buttons or links; they are short signals only.
- Don't use the condensed campaign face for product names, prices or navigation.

## Responsive Behavior

### Breakpoints
Measured on the men's shoes listing at each width (2026-12-10).

| Width | What changes |
|---|---|
| 390px | Category links fold into a menu button; two columns of products, no filter column |
| 768px | Menu button; two columns; listing title drops to 20px |
| 1024px | Full category links; 240px filter column; three columns |
| 1440px | Full category links; 240px filter column; three columns with 348px images |

## Iteration Guide

1. Reference tokens by name (`{colors.primary}`, `{rounded.pill}`) rather than hex values.
2. Nike's colours are a small set: ink, two greys, white. Reach for the oranges only for a badge or a member message.
3. Every value here was measured from the live UK store on 2026-12-10. When you add or correct one, re-measure it and note the page it came from.

## Known Gaps

- **Checkout not scanned:** Nike's bag service refused to add an item from an automated browser (it answered 403), so the Bag was measured empty and the checkout steps (delivery, payment, review) were not reached.
- **Pages not scanned:** search results, the signed-in account pages, SNKRS, the store finder.
- **Signed out only:** everything was measured without an account, in the UK store.
- **States not observed:** keyboard focus (the ring colour is declared), pressed states, form errors; the Favourite ring did not change under the pointer.
- **Carousel arrows over images** look white at rest, but the fill is drawn on an inner layer that could not be read; only their grey hover was measured.
- **Fonts:** Helvetica Now and Nike Futura ND are not public.
- **Dark theme:** a dark variable set is declared in the stylesheets (`[data-pds-theme="dark"]`) but no scanned page used it, so its values were not measured on elements.
- **Lint status:** `@google/design.md` reports 0 errors and 6 warnings. Two are low contrast on disabled controls (the empty-bag Checkout and a sold-out size), kept as measured; WCAG does not require contrast for disabled controls. Four are colours a component can't reference in this format: the three line colours (borders) and the focus ring.
