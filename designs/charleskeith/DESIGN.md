---
version: alpha
name: CharlesKeith-design-analysis
analyzedBy: Claude (extracted from the live site's stylesheets and computed styles)
# Third-party analysis, not affiliated with Charles & Keith. A style reference only: do not reuse their logo, photography or name.
source: "Live site, desktop 1920px, 2026-12-09. Pages scanned: homepage, /sale/bags (listing), one product page (Duo Quilted Chain Bucket Bag)"
sourceFiles: "css/global.css (5,472 rules; a customised Bootstrap 4 theme on Salesforce Commerce Cloud), css/homePage.css, css/searchRevamped.css (listing), css/detail.css (product page), inline styles"
description: "A photography-first fashion storefront built on a customised Bootstrap 4 theme: near-black text on white, one dark-grey (#333) action color, Futura PT for every word, softly rounded 5px controls, square product imagery on flat light-grey tiles packed 3px apart, and a three-part red sale price as the only moment of color in the chrome. Red is reserved for SALE, sale prices and errors; everything else is neutral so the handbags and shoes carry the page."

colors:
  primary: "#333333"          # Bootstrap --primary; .btn-primary fill and border, .badge-primary
  primary-active: "#1a1a1a"   # .btn-primary:active background
  on-primary: "#ffffff"
  secondary: "#cccccc"        # Bootstrap --secondary / --light; borders, dividers, placeholders
  secondary-hover: "#b9b9b9"  # .btn-secondary:hover background
  on-secondary: "#212529"     # .btn-secondary text
  ink: "#000000"              # body color, links, headings (Bootstrap --dark)
  ink-nav: "#333333"          # nav links, filter options, toolbar labels, accordions
  text-muted: "#666666"       # result count, size guide, copyright, inactive view toggle
  text-subtle: "#999999"
  canvas: "#ffffff"           # body background, header, footer, inputs
  surface-promo: "#f0f0f0"    # announcement bar; unavailable size background
  surface-soft: "#f8f8f8"     # category strip above the footer; filter group header
  tile: "#ececec"             # category image tiles
  input-disabled: "#e9ecef"   # .form-control:disabled
  border-strong: "#999999"    # filter checkbox outline; active product-page thumbnail
  sale: "#ff0000"             # Bootstrap --red / --danger; SALE nav item, invalid fields, error text
  sale-discount: "#cc0000"    # sale price and "% OFF" (tiles, product page, search, mini-cart)
  stock-ok: "#018447"         # availability badge, in stock
  stock-ok-bg: "#e5f5e5"
  stock-low: "#bb4d00"        # availability badge, low stock
  stock-low-bg: "#fff5e5"
  success: "#009900"          # Bootstrap --success
  warning: "#ffc107"          # Bootstrap --warning
  info: "#17a2b8"             # Bootstrap --info

typography:
  plp-title:     { fontFamily: futura-pt, fontSize: 36px, fontWeight: 700, lineHeight: 40px }   # rendered size; searchRevamped.css declares 24px (see Known Gaps)
  hero-title:    { fontFamily: futura-pt, fontSize: 32px, fontWeight: 600, lineHeight: 38.4px, letterSpacing: 0.5px }
  hero-title-lg: { fontFamily: futura-pt, fontSize: 38px, fontWeight: 600, lineHeight: 45.6px, letterSpacing: 0.5px }  # text-block hero variant (see Known Gaps)
  banner-title:  { fontFamily: futura-pt, fontSize: 32px, fontWeight: 600, lineHeight: 48px }
  h1:            { fontFamily: futura-pt, fontSize: 24px, fontWeight: 700, lineHeight: 1.2 }
  h2:            { fontFamily: futura-pt, fontSize: 30px, fontWeight: 700, lineHeight: 1.2 }      # 1.875rem
  h3:            { fontFamily: futura-pt, fontSize: 26.25px, fontWeight: 700, lineHeight: 1.2 }   # 1.640625rem
  h4:            { fontFamily: futura-pt, fontSize: 22.5px, fontWeight: 700, lineHeight: 1.2 }    # 1.40625rem
  h5:            { fontFamily: futura-pt, fontSize: 18px, fontWeight: 700, lineHeight: 1.2 }
  h6:            { fontFamily: futura-pt, fontSize: 15px, fontWeight: 700, lineHeight: 1.2 }
  section-title: { fontFamily: futura-pt, fontSize: 24px, fontWeight: 700, lineHeight: 36px }
  pdp-title:     { fontFamily: futura-pt, fontSize: 18px, fontWeight: 700, lineHeight: 21.6px }
  carousel-title: { fontFamily: futura-pt, fontSize: 18px, fontWeight: 700 }
  pdp-price:     { fontFamily: futura-pt, fontSize: 18px, fontWeight: 700, lineHeight: 27px }
  accordion-title: { fontFamily: futura-pt, fontSize: 16px, fontWeight: 700, lineHeight: 21px }
  nav:           { fontFamily: futura-pt, fontSize: 16px, fontWeight: 400, lineHeight: 39px }
  product-name:  { fontFamily: futura-pt, fontSize: 16px, fontWeight: 400, lineHeight: 21px }
  body:          { fontFamily: futura-pt, fontSize: 15px, fontWeight: 400, lineHeight: 1.5 }      # 0.9375rem / 22.5px
  body-medium:   { fontFamily: futura-pt, fontSize: 15px, fontWeight: 500, lineHeight: 22.5px }
  body-bold:     { fontFamily: futura-pt, fontSize: 15px, fontWeight: 700, lineHeight: 22.5px }
  body-relaxed:  { fontFamily: futura-pt, fontSize: 15px, fontWeight: 400, lineHeight: 27px }    # cookie consent text
  utility-nav:   { fontFamily: futura-pt, fontSize: 15px, fontWeight: 400, lineHeight: 15px }
  filter-heading: { fontFamily: futura-pt, fontSize: 15px, fontWeight: 700, lineHeight: 22px }
  footer-heading: { fontFamily: futura-pt, fontSize: 15px, fontWeight: 700, lineHeight: 1.2, letterSpacing: 0.04em }
  price:         { fontFamily: futura-pt, fontSize: 15px, fontWeight: 400, lineHeight: 22.5px }
  price-sale:    { fontFamily: futura-pt, fontSize: 15px, fontWeight: 700, lineHeight: 22.5px }
  button:        { fontFamily: futura-pt, fontSize: 15px, fontWeight: 400, lineHeight: 1.3 }
  button-lg:     { fontFamily: futura-pt, fontSize: 18.75px, fontWeight: 400, lineHeight: 1.5 }  # 1.171875rem
  button-sm:     { fontFamily: futura-pt, fontSize: 13.125px, fontWeight: 400, lineHeight: 1.5 } # 0.8203125rem
  label-sm:      { fontFamily: futura-pt, fontSize: 13px, fontWeight: 400, lineHeight: 19.5px }
  shop-similar:  { fontFamily: futura-pt, fontSize: 13px, fontWeight: 400, lineHeight: 11.7px }
  small:         { fontFamily: futura-pt, fontSize: 12px, fontWeight: 400 }                      # CSS: 80% of the 15px base
  discount-label: { fontFamily: futura-pt, fontSize: 12px, fontWeight: 400, lineHeight: 18px }
  availability:  { fontFamily: futura-pt, fontSize: 9px, fontWeight: 400, lineHeight: 14px }
  badge:         { fontFamily: futura-pt, fontSize: 9px, fontWeight: 700, lineHeight: 1 }

rounded:
  none: 0px        # product and campaign imagery, header, sections
  badge: 3px       # .badge, availability badge, filter checkbox
  base: 5px        # .btn, .form-control, .card, .modal-content, dropdowns, size buttons
  signup: 7px      # footer SIGN UP button
  swatch: 10px     # 20px color swatches
  pill-sm: 15px    # language switch over imagery
  pill: 30px       # floating search button
  pill-lg: 50px    # SHOP SIMILAR button
  full: 9999px     # cart count bubble; the CSS writes 50%

spacing:
  image-gap: 3px          # between category tiles, banners, image grids; listing column gap
  tile-gutter: 5px        # .product_tile side padding
  xs: 10px                # tile caption padding-top; small paddings
  sm: 15px                # container side padding, .form-group gap, strip padding
  heading-gap: 18px       # h1–h6 margin-bottom
  label-gap: 19px         # label margin-bottom
  md: 20px
  lg: 30px                # grid gutter; listing row gap; footer padding-top at ≥1280px
  header-x: 31px          # .container-hd side padding at ≥1920px
  button-y: 10px          # 0.625rem
  button-x: 15px          # 0.9375rem
  control-height: 41.5px  # .form-control: calc(2px + 2.46875rem)

components:
  announcement-bar:      { backgroundColor: "{colors.surface-promo}", textColor: "{colors.ink}", typography: "{typography.body}", height: 40px }
  header:                { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", rounded: "{rounded.none}" }
  nav-link:              { textColor: "{colors.ink-nav}", typography: "{typography.nav}", padding: 0px 10.56px }
  nav-link-sale:         { textColor: "{colors.sale}", typography: "{typography.utility-nav}" }
  cart-count:            { backgroundColor: "{colors.canvas}", rounded: "{rounded.full}", size: 15px }
  hero-title:            { textColor: "{colors.on-primary}", typography: "{typography.hero-title}" }
  banner-title:          { textColor: "{colors.on-primary}", typography: "{typography.banner-title}" }
  category-tile:         { backgroundColor: "{colors.tile}", textColor: "{colors.ink}", typography: "{typography.body}", rounded: "{rounded.none}" }
  shopping-strip:        { backgroundColor: "{colors.surface-soft}", textColor: "{colors.ink}", typography: "{typography.body}", padding: 15px 0px }
  section-title:         { textColor: "{colors.ink}", typography: "{typography.section-title}" }
  breadcrumb:            { textColor: "{colors.ink}", typography: "{typography.body}" }
  breadcrumb-current:    { textColor: "{colors.ink}", typography: "{typography.body-bold}" }
  plp-title:             { textColor: "{colors.ink}", typography: "{typography.plp-title}" }
  listing-label:         { textColor: "{colors.ink-nav}", typography: "{typography.label-sm}" }
  result-count:          { textColor: "{colors.text-muted}", typography: "{typography.body}" }
  view-toggle:           { textColor: "{colors.text-muted}", typography: "{typography.body}", padding: 3px 10px }
  view-toggle-active:    { textColor: "{colors.ink}", typography: "{typography.body}", padding: 3px 10px }
  filter-heading:        { backgroundColor: "{colors.surface-soft}", textColor: "{colors.ink}", typography: "{typography.filter-heading}", padding: 10px 15px }
  filter-option:         { textColor: "{colors.ink-nav}", typography: "{typography.body}" }
  filter-checkbox:       { backgroundColor: "{colors.canvas}", rounded: "{rounded.badge}", size: 20px }
  product-tile:          { textColor: "{colors.ink}", typography: "{typography.product-name}", rounded: "{rounded.none}", padding: 10px 0px 0px }
  price:                 { textColor: "{colors.ink}", typography: "{typography.price}" }
  price-sale:            { textColor: "{colors.sale-discount}", typography: "{typography.price-sale}" }
  discount-label:        { textColor: "{colors.sale-discount}", typography: "{typography.discount-label}" }
  button-primary:        { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px, height: 41.5px }
  button-primary-active: { backgroundColor: "{colors.primary-active}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px }
  button-outline:        { textColor: "{colors.primary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px }
  button-outline-hover:  { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px }
  button-secondary:      { backgroundColor: "{colors.secondary}", textColor: "{colors.on-secondary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px }
  button-secondary-hover: { backgroundColor: "{colors.secondary-hover}", textColor: "{colors.on-secondary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px }
  button-link:           { textColor: "{colors.ink}", typography: "{typography.body}" }
  button-signup:         { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.signup}", width: 153px, height: 46px }
  search-fab:            { backgroundColor: "{colors.canvas}", textColor: "{colors.primary}", typography: "{typography.body}", rounded: "{rounded.pill}", width: 262px, height: 51px }
  text-input:            { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.body}", rounded: "{rounded.base}", padding: 10px 15px, height: 41.5px }
  text-input-disabled:   { backgroundColor: "{colors.input-disabled}", textColor: "{colors.ink}", typography: "{typography.body}", rounded: "{rounded.base}", padding: 10px 15px, height: 41.5px }
  error-text:            { textColor: "{colors.sale}", typography: "{typography.body}" }
  badge:                 { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.badge}", rounded: "{rounded.badge}", padding: 0.39em 0.56em }
  availability-in-stock: { backgroundColor: "{colors.stock-ok-bg}", textColor: "{colors.stock-ok}", typography: "{typography.availability}", rounded: "{rounded.badge}", padding: 2px 5px }
  availability-low-stock: { backgroundColor: "{colors.stock-low-bg}", textColor: "{colors.stock-low}", typography: "{typography.availability}", rounded: "{rounded.badge}", padding: 2px 5px }
  swatch-color:          { backgroundColor: "{colors.canvas}", rounded: "{rounded.swatch}", size: 20px }
  swatch-size:           { textColor: "{colors.ink}", typography: "{typography.body}", rounded: "{rounded.base}", padding: 7.5px, width: 50px, height: 30px }
  swatch-size-unavailable: { backgroundColor: "{colors.surface-promo}", textColor: "{colors.text-muted}", typography: "{typography.body}", rounded: "{rounded.base}", padding: 7.5px, width: 50px, height: 30px }
  pdp-thumbnail:         { rounded: "{rounded.none}", width: 64px, height: 86px }
  pdp-main-image:        { rounded: "{rounded.none}", width: 495px, height: 660px }
  shop-similar:          { textColor: "{colors.primary}", typography: "{typography.shop-similar}", rounded: "{rounded.pill-lg}", padding: 9px 10px }
  pdp-title:             { textColor: "{colors.ink}", typography: "{typography.pdp-title}" }
  pdp-price-sale:        { textColor: "{colors.sale-discount}", typography: "{typography.pdp-price}" }
  pdp-attribute-label:   { textColor: "{colors.ink-nav}", typography: "{typography.body}" }
  pdp-attribute-value:   { textColor: "{colors.ink-nav}", typography: "{typography.body-bold}" }
  size-guide-link:       { textColor: "{colors.text-muted}", typography: "{typography.body}" }
  accordion-title:       { textColor: "{colors.ink-nav}", typography: "{typography.accordion-title}" }
  carousel-title:        { textColor: "{colors.ink}", typography: "{typography.carousel-title}" }
  modal:                 { backgroundColor: "{colors.canvas}", rounded: "{rounded.base}" }
  cookie-card:           { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.body-relaxed}", rounded: "{rounded.base}", padding: 10px, width: 648px, height: 200px }
  cookie-accept:         { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px, width: 286px, height: 41.5px }
  cookie-change-preferences: { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.base}", padding: 10px 15px, width: 286px, height: 41.5px }
  footer:                { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.body}" }
  footer-heading:        { textColor: "{colors.ink}", typography: "{typography.footer-heading}" }
  footer-link:           { textColor: "{colors.ink}", typography: "{typography.body-medium}" }
  copyright:             { textColor: "{colors.text-muted}", typography: "{typography.body}" }
---


## Overview

> Third-party analysis. Not affiliated with or endorsed by Charles & Keith. Values were measured from the public storefront; the brand name, logo and photography belong to their owners.

Charles & Keith's storefront is a black-and-white frame for product and campaign photography. Under the hood it is a customised **Bootstrap 4** theme on Salesforce Commerce Cloud: the theme sets `--primary` to `#333`, `--secondary` to `#ccc`, its own breakpoints (375 / 768 / 1024 / 1280 / 1920px) and **Futura PT** as the only typeface. Almost every color in the CSS is a grey; red appears only for SALE and errors.

Across the homepage, the Sale → Bags listing and a product page, the same chrome repeats in the same proportions: a thin white header, 3px-gapped image grids, tiles with a centered name and price, and a full-width dark-grey ADD TO BAG button. Only the photography and the copy change. That is the system's signature: maximum expression in the imagery, mechanical restraint everywhere else.

**Key characteristics:**
- Monochrome chrome: `{colors.ink}` text on `{colors.canvas}`, with `{colors.primary}` (#333) as the one action color.
- One typeface, Futura PT, at a 15px base. Navigation, buttons and category labels are uppercase; product names are sentence case.
- Controls are softly rounded (`{rounded.base}` 5px); imagery is always square-cornered.
- Images sit almost edge to edge: 3px gaps between category tiles, banners and campaign images.
- Product and category imagery sits on flat light-grey tiles (`{colors.tile}`).
- Very little shadow: only the header and the floating search button cast one.
- Sale pricing is always a three-part group: struck-through original in black, bold sale price in `{colors.sale-discount}`, then a small "30% OFF" in the same red.
- Selection is shown with a 2px black ring drawn just outside the element (color swatches, size buttons), never with a fill.
- Page rhythm:
  - **Homepage:** announcement bar → header → full-bleed hero → four category tiles → two half-width campaign banners → "In the Spotlight" image row → "New Arrivals" product carousel → "Most Wanted" carousel → grey category strip → footer.
  - **Listing:** breadcrumb → large bold title → grey intro line → underlined sub-category links → toolbar (FILTER, SORT BY, result count, VIEW BY 3/4/6) → 4-up product grid (optional 315px filter sidebar on the left) → footer.
  - **Product page:** breadcrumb → vertical thumbnails + stacked 3:4 images on the left, 446px buy box on the right (title, price group, pay-later widgets, colour swatches, size buttons + stock badge, ADD TO BAG, wishlist, accordions) → "YOU MAY ALSO LIKE" / "STYLE IT WITH" / "RECENTLY VIEWED" carousels → footer, with a sticky buy bar under the header once you scroll.

## Colors

Source: `:root` variables and color counts in `global.css`, plus computed styles on the homepage.

### Brand & Action
- **Primary Grey** (`{colors.primary}` — #333333): primary button fill and border, primary badge, top-level nav text. Used 128 times in `global.css`.
- **Primary Active** (`{colors.primary-active}` — #1a1a1a): pressed primary button.
- **White** (`{colors.on-primary}` — #ffffff): text on primary buttons and over photography.
- **Secondary Hover** (`{colors.secondary-hover}` — #b9b9b9): secondary button fill on hover.
- **Secondary Text** (`{colors.on-secondary}` — #212529): label on secondary buttons.

### Surface
- **Canvas** (`{colors.canvas}` — #ffffff): page, header, footer, inputs. The most used color (340 times).
- **Promo Grey** (`{colors.surface-promo}` — #f0f0f0): the 40px announcement bar.
- **Soft Grey** (`{colors.surface-soft}` — #f8f8f8): the uppercase category strip above the footer.
- **Tile Grey** (`{colors.tile}` — #ececec): behind category imagery.
- **Disabled Field** (`{colors.input-disabled}` — #e9ecef): background of disabled form fields.
- **Strong Border** (`{colors.border-strong}` — #999999): filter checkbox outline and the active product-page thumbnail.

### Text
- **Ink** (`{colors.ink}` — #000000): body text, links, headings, product names.
- **Nav Ink** (`{colors.ink-nav}` — #333333): nav links, filter options, toolbar labels and accordion titles.
- **Muted** (`{colors.text-muted}` — #666666): copyright and secondary text.
- **Subtle** (`{colors.text-subtle}` — #999999): tertiary text.
- **Line Grey** (`{colors.secondary}` — #cccccc): borders, dividers, placeholders, strip separators. Second most used color (295 times).

### Semantic
- **Sale / Danger** (`{colors.sale}` — #ff0000): SALE nav item, invalid field borders, error messages.
- **Discount** (`{colors.sale-discount}` — #cc0000): sale price and "% OFF" label on product tiles and the product page, plus search suggestions and the mini-cart. Note the split: #ff0000 for the SALE nav item and errors, #cc0000 for prices.
- **In Stock** (`{colors.stock-ok}` #018447 on `{colors.stock-ok-bg}` #e5f5e5) and **Low Stock** (`{colors.stock-low}` #bb4d00 on `{colors.stock-low-bg}` #fff5e5): availability badges next to the size selector.
- **In Stock Background** (`{colors.stock-ok-bg}` — #e5f5e5): fill behind the In Stock badge.
- **Low Stock Background** (`{colors.stock-low-bg}` — #fff5e5): fill behind the Low Stock badge.
- **Success** (`{colors.success}` — #009900), **Warning** (`{colors.warning}` — #ffc107), **Info** (`{colors.info}` — #17a2b8): Bootstrap states, used in alerts and badges.

### Brand Gradient
None. Surfaces are flat.

## Typography

### Font Family
**Futura PT** (`futura-pt`, served by Adobe Fonts) sets the whole interface. Fallback stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`. The CSS also declares localized stacks (Source Han Sans for Chinese, Japanese and Korean; Sarabun for Thai; GT America Arabic) that fall back to Futura PT, plus Cormorant and Baskerville Display PT serifs for a few editorial blocks.

### Hierarchy

| Token | Size | Weight | Line height | Letter spacing | Use |
|---|---|---|---|---|---|
| `{typography.plp-title}` | 36px | 700 | 40px | normal | Listing page title, e.g. "SALE: WOMEN'S BAGS" |
| `{typography.hero-title-lg}` | 38px | 600 | 45.6px | 0.5px | Hero headline, text-block variant (seen on 2026-12-10) |
| `{typography.hero-title}` | 32px | 600 | 38.4px | 0.5px | Hero headline, earlier variant (seen on 2026-12-09) |
| `{typography.banner-title}` | 32px | 600 | 48px | normal | Campaign banner titles |
| `{typography.h2}` | 30px | 700 | 1.2 | normal | Bootstrap h2 |
| `{typography.h3}` | 26.25px | 700 | 1.2 | normal | Bootstrap h3 |
| `{typography.section-title}` | 24px | 700 | 36px | normal | "New Arrivals", "Most Wanted", "In the Spotlight" |
| `{typography.h1}` | 24px | 700 | 1.2 | normal | Page titles: uppercase, centered on mobile, left from 768px |
| `{typography.h4}` | 22.5px | 700 | 1.2 | normal | Bootstrap h4 |
| `{typography.h5}` | 18px | 700 | 1.2 | normal | Bootstrap h5; newsletter heading |
| `{typography.pdp-title}` | 18px | 700 | 21.6px | normal | Product name on the product page |
| `{typography.carousel-title}` | 18px | 700 | — | normal | "YOU MAY ALSO LIKE", uppercase, centered |
| `{typography.accordion-title}` | 16px | 700 | 21px | normal | Product page accordions |
| `{typography.price-sale}` | 15px (18px on product page) | 700 | 22.5px | normal | Sale price in #cc0000 |
| `{typography.price}` | 15px (18px / 700 on product page) | 400 | 22.5px | normal | Regular and struck-through prices |
| `{typography.label-sm}` | 13px | 400 | 19.5px | normal | "SORT BY:", "VIEW BY:" |
| `{typography.discount-label}` | 12px | 400 | 18px | normal | "30% OFF" in #cc0000 |
| `{typography.nav}` | 16px | 400 | 39px | normal | Mega-menu links, uppercase |
| `{typography.product-name}` | 16px | 400 | 21px | normal | Product names and color names in tiles |
| `{typography.body}` | 15px | 400 | 22.5px | normal | Base text |
| `{typography.body-medium}` | 15px | 500 | 22.5px | normal | Footer links |
| `{typography.footer-heading}` | 15px | 700 | 1.2 | 0.04em | Footer column headings, uppercase |
| `{typography.button}` | 15px | 400 | 1.3 | normal | Buttons, uppercase |
| `{typography.button-sm}` | 13.125px | 400 | 1.5 | normal | Small buttons |
| `{typography.badge}` | 9px | 700 | 1 | normal | Badges |

### Principles
Hierarchy comes from size steps between 15px and 32px and from weight (400 → 600 → 700). Display text is 600–700 and never light. Uppercase is used for UI chrome (navigation, buttons, footer headings, category labels), not for product names.

## Layout

### Spacing System
There is no single base unit; the theme uses Bootstrap's 15px gutter plus a few fixed values.
- **Tokens:** `{spacing.image-gap}` 3px · `{spacing.tile-gutter}` 5px · `{spacing.xs}` 10px · `{spacing.sm}` 15px · `{spacing.heading-gap}` 18px · `{spacing.label-gap}` 19px · `{spacing.md}` 20px · `{spacing.lg}` 30px · `{spacing.header-x}` 31px.
- Buttons and inputs pad 10px × 15px. Form groups stack 15px apart; labels sit 19px above their field.
- Headings have 18px below them (20px for h1 from 768px).
- Image grids (category tiles, banners, campaign rows) use 3px gaps. Product tiles have 5px side padding and 10px above their caption.

### Grid & Container
Bootstrap 12-column grid with a 30px gutter (15px each side).

| Breakpoint | Min width | `.container` max width |
|---|---|---|
| xs | 0 | 100% |
| sm | 375px | 365px |
| md | 768px | 640px |
| lg | 1024px | 940px |
| xl | 1280px | 1250px |
| hd | 1920px | 1918px (`.container-hd`, 31px side padding) |

The homepage itself is full-bleed: hero, category tiles and banners span the whole viewport, and product carousels run edge to edge.

### Whitespace Philosophy
Images are packed tightly with 3px gaps; whitespace sits around the typography (section titles, the footer) instead of between images.

## Values Outside the Token Schema

The Google DESIGN.md linter only accepts `colors`, `typography`, `rounded`, `spacing` and `components` in the data block, and only some properties inside each. These measured values do not fit it, so they live here instead.

| Group | Value |
|---|---|
| Shadows | Header `0 3px 3px 0 rgba(0,0,0,0.1)`; floating search `0 8px 24px 0 rgba(0,0,0,0.2)`; modal backdrop black at 0.7 opacity; everything else none |
| Motion | Controls `0.15s ease-in-out` (color, background, border, box-shadow); header show/hide `0.2s ease-in-out`; all transitions off under `prefers-reduced-motion: reduce` |
| Breakpoints | 375 / 768 / 1024 / 1280 / 1920px (see Responsive Behavior) |
| Container max widths | 365 / 640 / 940 / 1250 / 1918px, 30px gutter |
| Text transform | Uppercase: nav, utility nav, buttons, footer headings, category labels, carousel titles, `SORT BY:` / `VIEW BY:`, availability badge, SHOP SIMILAR. h1 is uppercase. Capitalized: color names, "View More". Everything else none. |
| Letter spacing | `0.5px` hero title; `0.04em` (0.6px) footer headings; `0.6px` hero link; otherwise normal |
| Borders | Inputs `1px solid #ccc` (focus `#000`, invalid `#f00`); outline button `1px solid #333`; sign-up button `1px solid #000`, 7px radius; language switch over imagery `1px solid rgba(255,255,255,0.5)`; cart count `2px solid #fff`; modal `1px solid rgba(0,0,0,0.2)`; filter checkbox `1px solid #999`; color swatch `1px solid #ccc` (selected: outer `2px solid #000` ring at -2px inset); size swatch selected: same ring; thumbnail active `1px solid #999`; SHOP SIMILAR `1px solid #333`; header bottom border `1px solid #ccc` below 1280px |
| Disabled | Buttons opacity 0.65 |

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Everything except the two below |
| Header | `0 3px 3px rgba(0,0,0,0.1)` | Sticky header |
| Floating | `0 8px 24px rgba(0,0,0,0.2)` | Floating search button |
| Modal | Backdrop: black at 0.7 opacity | Dialogs |

Focus rings are removed on buttons and inputs (`box-shadow: none`). Focus shows as a black border on inputs instead.

### Decorative Depth
None in the interface. All depth comes from the photography: lit products on light grey and on-model campaign shots.

## Shapes

### Border Radius Scale

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Product, category and campaign imagery; header; sections |
| `{rounded.badge}` | 3px | Badges |
| `{rounded.base}` | 5px | Buttons, inputs, cards, modals, dropdowns (most common: 57 times) |
| `{rounded.signup}` | 7px | Footer SIGN UP button |
| `{rounded.pill-sm}` | 15px | Language switch over imagery |
| `{rounded.pill}` | 30px | Floating search button |
| `{rounded.full}` | 50% (token uses 9999px) | Cart count bubble |
| `{rounded.swatch}` | 10px | 20px color swatches (fully round) |
| `{rounded.pill-lg}` | 50px | SHOP SIMILAR button |

### Photography & Illustration Geometry
Product shots are 3:4 (source files 1152×1536), centered on flat light-grey backgrounds. Campaign images are full-bleed or half-width with 3px gaps. All imagery is square-cornered. No illustration is used.

## Components

> States are listed only where the CSS defines them.

### Buttons

**`button-primary`** (Bootstrap `.btn-primary`; e.g. ADD TO BAG on product tiles)
- `{colors.primary}` fill and border, `{colors.on-primary}` uppercase label in `{typography.button}`, padding 10px × 15px, 41.5px tall (10 + 19.5 line + 10 + 2px border), rounded `{rounded.base}`.
- Hover: `global.css` defines `.btn-primary:hover` twice. The later rule wins, which keeps the fill at #333, so there is no visible hover change.
- Active: `{colors.primary-active}`. Disabled: opacity 0.65.
- Transition: 0.15s ease-in-out on color, background and border.

**`button-outline`** (`.btn-outline-primary`): transparent with a #333 border and text; on hover it fills #333 with white text.

**`button-secondary`** (`.btn-secondary`): #ccc fill with #212529 text; hover #b9b9b9.

**`button-link`** (`.btn-link`): black text, underlined on hover.

**`button-signup`**: white with a 1px black border, 7px radius, 153×46px (the footer SIGN UP button).

### Cards & Containers

**`category-tile`**: portrait image on `{colors.tile}`, square corners, uppercase label centered below, four across with 3px gaps.

**`product-tile`**: 3:4 image (source files 1152×1536) on a light-grey photographic ground, square corners, heart icon top-right. Below it, centered: small color swatches, then the name and color ("Duo Quilted Chain Bucket Bag - Black", 15px on listings, 16px on homepage carousels, clamped to two lines), then the price group. On hover the photo swaps to an on-model shot and a 1px black border frames the caption with a full-width ADD TO BAG `button-primary`. No shadow.

**`price-sale-group`**: original price struck through in black (`{typography.price}`), sale price bold in `{colors.sale-discount}` (`{typography.price-sale}`), then "30% OFF" at 12px in the same red. On the product page the prices step up to 18px / 700. Full-price items show a single black price.

**Campaign banner**: half-width image (951px at 1920px, 3px gap), white `{typography.banner-title}` bottom-left with an underlined white text link ("Shop Now").

**`modal`**: white, 1px `rgba(0,0,0,0.2)` border, 5px radius, black backdrop at 0.7.

**`cookie-card`** (first visit only): a white card (`{colors.canvas}`), 648×200px, centered over a full-screen black overlay at 0.7 opacity (overlay z-index 1020, card 1021, both fixed). 1px `{colors.border-strong}` border, `{rounded.base}` 5px radius, 10px padding. Text is 15px / 27px line height with underlined "Cookies Policy" and "Privacy Policy" links. Two equal 286×41.5px buttons side by side: **CHANGE PREFERENCES** (`cookie-change-preferences`: white fill, 1px black border and black text, unlike `button-outline` which uses #333) and **ACCEPT** (`cookie-accept`: same as `button-primary`). There is no decline button.

**`badge`**: 9px bold, 3px radius, #333 fill with white text.

### Inputs & Forms

**`text-input`** (`.form-control`)
- White, 1px `{colors.secondary}` border, 5px radius, padding 10px × 15px, height 41.5px, 15px text.
- Placeholder #ccc. Focus: border turns black, no glow. Invalid: border #ff0000 with error text in #ff0000 below. Disabled: #e9ecef background.
- Labels sit 19px above the field; groups stack 15px apart.

**`swatch-color`**: 20px circles, 1px #ccc border, 15px apart. Selected: the border turns transparent and a 2px black ring is drawn 2px outside, with a thin white inner ring.

**`swatch-size`**: 50×30px boxes, 5px radius, 15px text. Selected: the same 2px black ring 2px outside. Unavailable: #f0f0f0 fill, #666 text, struck through.

**`availability-badge`**: 9px uppercase pill (3px radius, 2px × 5px padding) with a 5px dot. In stock: #018447 on #e5f5e5. Low stock: #bb4d00 on #fff5e5.

**`filter-sidebar`** (listing): 315px left column. Each group has a #f8f8f8 header band (15px / 700 uppercase, chevron, padding 10px × 15px) and a body padded 11px 15px 15px. Options are 15px #333 with the count in brackets. Checkboxes are 20px squares, 1px #999 border, 3px radius. Color filters use 20px circles. "View More" is a #666 underlined link.

**`listing-toolbar`**: FILTER (15px / 700 uppercase with an icon) and SORT BY (13px uppercase label, 15px / 700 value) on the left, "Showing 1 - 48 of 78 item(s)" in #666 in the middle, and VIEW BY 3 / 4 / 6 on the right (inactive #666, active #000).

### Navigation

**`announcement-bar`**: 40px, `{colors.surface-promo}`, centered 15px text, dismissable.

**`header`**: white, sticky on the homepage (scrolls away on listing and product pages), with the header shadow (`0 3px 3px rgba(0,0,0,0.1)`). Left: search icon, MENU, NEW IN, SALE (red), season link. Center: wordmark. Right: wishlist, bag with a count bubble, account, language switch.

**`nav-link`**: 16px uppercase #333, 39px line height, 10.56px side padding, 2px bottom border (white when inactive).

**`shopping-strip`**: #f8f8f8 band with 15px uppercase links separated by #ccc pipes.

**`search-fab`**: white pill (30px radius, 262×51px) fixed at the bottom center, with the floating shadow (`0 8px 24px rgba(0,0,0,0.2)`).

**`footer`**: white. Five columns (NEED HELP?, ABOUT US, SHOPPING WITH US, LEGAL, newsletter) with uppercase bold 15px headings at 0.04em tracking and medium-weight 15px links. Below: a location and language row, a FOLLOW US icon row, a 1px #ccc divider, and the copyright in #666.

**`breadcrumb`**: 15px links separated by "|", current page in 15px / 700.

### Product Page

**`pdp-gallery`**: a vertical column of 64×86px thumbnails (active one framed in 1px #999) beside 495×660px (3:4) images stacked vertically, square corners. A **`shop-similar`** pill sits top-left on the image: 70% white, 1px #333 border, 50px radius, 13px uppercase.

**`pdp-info`** (446px wide): title (`{typography.pdp-title}`), price group at 18px, the Tabby and Tamara pay-later boxes (third-party widgets, not part of the theme), "Colour: **Black**" with color swatches, "Size: S" with an availability badge and an underlined #666 "Size Guide" on the right, size buttons, a full-width ADD TO BAG `button-primary` (40px tall), "Add to Wishlist" with a heart, then accordions (Editor's Note, Product Details & Care Instructions, Promotions, Shipping & Returns) in 16px / 700 #333 with chevrons and no dividers.

**`sticky-buy-bar`**: after you scroll past the buy box, a white bar under the header shows a small product image, the name, the price group, a wishlist heart and an ADD TO BAG button.

**`recommendation-carousel`**: "YOU MAY ALSO LIKE", "STYLE IT WITH" and "RECENTLY VIEWED" titles in 18px / 700 uppercase, centered, over five centered product tiles.

### Signature Components
The **category tile row** (four tall portraits on #ececec, 3px apart, small uppercase labels), the **three-part sale price** (black strike-through, red bold price, red "% OFF"), the **outside black selection ring** on swatches and sizes, and the **floating search pill**, the only element with a real drop shadow.

## Do's and Don'ts

### Do
- Keep chrome to `{colors.ink}` on `{colors.canvas}` and use `{colors.primary}` (#333), not pure black, for buttons.
- Set everything in Futura PT at a 15px base; use uppercase for navigation, buttons and labels.
- Round controls at 5px and keep imagery square.
- Pack image grids with 3px gaps; put product shots on flat light grey.
- Show focus as a black border on inputs.
- Show sale prices as the three-part group: black strike-through, bold #cc0000 price, small #cc0000 "% OFF".
- Mark the selected swatch or size with a 2px black ring just outside it.

### Don't
- Don't add brand accent colors or gradients. Red is only for SALE, discounts and errors.
- Don't fill selected swatches or sizes with color; use the outside ring.
- Don't add shadows to cards or tiles; only the header and floating search have them.
- Don't round product or campaign imagery.
- Don't uppercase product names.
- Don't use pure black for button fills; the theme uses #333.

## Responsive Behavior

### Breakpoints
Rows marked ✓ were measured by loading `/sale/bags` in Playwright at that width (2026-12-10); the rest come from the CSS only.

| Name | Width | What changes |
|---|---|---|
| hd | ≥ 1920px | `.container-hd` widens to 1918px with 31px side padding (CSS) |
| xl | 1280–1919px | ✓ Listing row gap becomes 30px (3px below this width); footer column headings stop being accordions (pointer cursor off); full desktop header |
| lg | 1024–1279px | ✓ Filter sidebar appears (315px); 4-up grid. Container 940px (CSS) |
| md | 768–1023px | ✓ 4-up grid, no sidebar, listing title 36px. Container 640px; h1 left-aligns (CSS) |
| sm | 375–767px | ✓ **2-up grid**, 3px gaps, listing title **30px**, footer headings are accordions. Container 365px (CSS) |
| xs | < 375px | Full width (CSS); not viewed |

### Touch Targets
Measured at desktop width: buttons are 40–41.5px tall; the wishlist heart on tiles has a 48×48px hit area; size buttons are 50×30px; color swatches are 20px circles inside a 35×27px link. No separate touch sizing was observed because mobile layouts were not scanned.

### Collapsing Strategy
Below 1280px the footer column headings become accordions (regular weight when closed, bold when open; ✓ the pointer cursor appears below 1280px). The filter sidebar only shows from 1024px (✓); below that the FILTER toggle is the entry point. **Header:** sticky on the homepage (`page_header--sticky`, ✓ stays at the top while scrolling). On the listing and product pages it is `position: absolute` and scrolls away with the page (✓); the CSS also defines `nav-up` / `nav-down` classes that make it fixed with a 0.2s ease-in-out transition, but a scripted scroll did not trigger them, so that reveal-on-scroll behavior is unconfirmed. The product page adds a sticky buy bar instead.

### Image Behavior
Product images keep a 3:4 ratio and scale with the grid column. Product names clamp to two lines with an ellipsis. Category tiles are tall portraits (about 474×675px at 1920px, four across). Hovering a product tile swaps to a second, on-model image.

## Iteration Guide

1. Change values in the front matter first, then update the prose that references them. Prose should always point to tokens (`{colors.primary}`), never repeat a raw value that isn't also a token.
2. Every value here was measured from the live site on 2026-12-09. When you add or correct one, re-measure it from the live site (computed style or the stylesheet rule) and note which page it came from.
3. Keep the split between the two reds: `{colors.sale}` (#ff0000) for SALE and errors, `{colors.sale-discount}` (#cc0000) for prices.
4. Update `preview.html` whenever a token changes.
5. Validate after each edit:
   ```bash
   npx @google/design.md lint DESIGN.md
   ```

## Known Gaps

- **Pages not scanned:** cart, checkout, account, store locator, editorial or campaign landing pages.
- **Viewports:** visually scanned only at 1920px. Grid columns, sidebar, title size and footer behavior were also measured numerically at 375, 768, 1024 and 1280px on the listing page; the mobile and tablet layouts themselves were not viewed, and the homepage and product page were not measured below 1920px.
- **States not observed:** hover on most links and nav items, the open mega-menu, the mini-cart drawer, modals in use, form errors in use, and the low-stock badge (the rule exists in the CSS but no low-stock product was seen).
- **Hero title varies by campaign:** the stylesheet has several rules (20px, 28px default from 768px, and 38px / 1.2em for the `hero-banner__text-block` layout, dropping to 24px below 1024px). 32px was measured on 2026-12-09 and 38px on 2026-12-10; both are tokens. Weight 600 and 0.5px tracking held in both.
- **First-visit state:** the cookie consent card and its 0.7 black overlay appear on a fresh browser profile and cover the whole page until a choice is made. The other sections were measured with that overlay hidden (in a throwaway browser; no consent button was clicked).
- **Listing title size:** it renders at 36px although `searchRevamped.css` declares 24px, so another rule overrides it. The token uses the rendered 36px.
- **Third-party widgets:** the Tabby and Tamara pay-later boxes on the product page are styled by their providers and are not part of this system.
- **Lint status:** `@google/design.md` 0.4.0 reports 0 errors and 6 warnings. Five warnings are colors with no component that uses them (`text-subtle`, `border-strong`, `success`, `warning`, `info`): they are real theme values, but no scanned page showed a component using them, so none was invented to silence the warning. The sixth is the site's own **In Stock badge**, #018447 on #e5f5e5, at 4.22:1, just under WCAG AA's 4.5:1 for small text; it is reproduced as measured.
- **Dark mode:** the site has none, so this file describes no dark theme.
