---
version: "1"
name: Nintendo
description: A games storefront with bright red actions, white navigation, rounded
  controls, and artwork-led campaign and product sections.
colors:
  primary: '#e60012'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#484848'
  support-heading: '#3c3c3c'
  heading-strong: '#242424'
  text-secondary: '#727272'
  surface: '#f8f8f8'
  line: '#dadada'
  campaign-overlay: '#00000040'
  carousel-overlay: '#0000004d'
  filter-panel: '#efefef'
  field-border: '#969696'
  demo: '#4b5cce'
  sale-link: '#3946a0'
  topic-hover: '#fde6e7'
  topic-border-hover: '#ac000d'
typography:
  display:
    fontFamily: Geologica Variable
    fontSize: 38px
    fontWeight: 600
    lineHeight: 51.3px
  heading:
    fontFamily: Geologica Variable
    fontSize: 28px
    fontWeight: 600
    lineHeight: 37.8px
  heading-mobile:
    fontFamily: Geologica Variable
    fontSize: 21px
    fontWeight: 600
    lineHeight: 28.35px
  campaign-mobile:
    fontFamily: Geologica Variable
    fontSize: 18px
    fontWeight: 600
    lineHeight: 25.2px
  card-title:
    fontFamily: Geologica Variable
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22.4px
  card-title-mobile:
    fontFamily: Geologica Variable
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  body:
    fontFamily: Geologica Variable
    fontSize: 16px
    fontWeight: 300
    lineHeight: 22.4px
  nav:
    fontFamily: Geologica Variable
    fontSize: 14px
    fontWeight: 600
    lineHeight: 14px
  search:
    fontFamily: Geologica Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  action:
    fontFamily: Geologica Variable
    fontSize: 18px
    fontWeight: 600
    lineHeight: 25.2px
  purchase:
    fontFamily: Geologica Variable
    fontSize: 21px
    fontWeight: 600
    lineHeight: 29.4px
  metadata:
    fontFamily: Geologica Variable
    fontSize: 12px
    fontWeight: 300
    lineHeight: 16.8px
  breadcrumb:
    fontFamily: Geologica Variable
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16.8px
  badge:
    fontFamily: Geologica Variable
    fontSize: 12px
    fontWeight: 600
    lineHeight: 19px
  topic:
    fontFamily: Geologica Variable
    fontSize: 16px
    fontWeight: 600
    lineHeight: 16px
rounded:
  square: 0px
  small: 4px
  mobile: 6px
  control: 8px
  banner: 12px
  search: 20px
  pill: 48px
spacing:
  compact: 8px
  control: 12px
  edge: 16px
  action: 24px
  filter-row: 20px
  grid: 32px
  row: 48px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.action}'
    rounded: '{rounded.control}'
    padding: 0px 24px
    height: 48px
  button-primary-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.card-title}'
    rounded: '{rounded.mobile}'
    padding: 0px 24px
    height: 48px
  button-browse:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.card-title}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-browse-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.card-title-mobile}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-purchase:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.purchase}'
    rounded: '{rounded.control}'
    padding: 0px 24px
    height: 64px
  button-on-image:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.campaign-overlay}'
    typography: '{typography.action}'
    rounded: '{rounded.control}'
    padding: 0px 24px
    height: 48px
  nav-link:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 16px 14px
    height: 48px
  nav-bar:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.body}'
    height: 60px
  search-button:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.search}'
    padding: 8px 12px
    height: 32px
  carousel-pause:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.card-title}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 32px
  topic:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.topic}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  topic-active:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.topic}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  topic-hover:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.topic-hover}'
    typography: '{typography.topic}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  badge-sale:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.badge}'
    rounded: '{rounded.banner}'
    padding: 0px 8px
    height: 19px
  badge-demo:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.demo}'
    typography: '{typography.badge}'
    rounded: '{rounded.banner}'
    padding: 0px 8px
    height: 19px
  filter-panel:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.filter-panel}'
    typography: '{typography.body}'
    rounded: '{rounded.banner}'
    padding: 16px 0px
  sort-select:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.card-title}'
    rounded: '{rounded.control}'
    height: 48px
  service-link:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.body}'
    rounded: '{rounded.banner}'
    padding: 16px 24px
  deal-callout:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.body}'
    rounded: '{rounded.banner}'
    padding: 24px
  sign-in:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.topic}'
    rounded: '{rounded.control}'
    padding: 0px 16px
    height: 40px
  sale-link:
    textColor: '{colors.sale-link}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.card-title}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
---

## Overview

Nintendo pairs a quiet store interface with expressive game artwork. White navigation and gray text frame the content. Red identifies prominent actions, while game campaigns carry their own imagery and lettering.

## Colors

### Brand and surfaces

- **Primary** (`{colors.primary}`): fills prominent browse, purchase, and promotional actions.
- **Canvas** (`{colors.canvas}`): is the white desktop navigation surface and the text color on red actions.
- **Surface** (`{colors.surface}`): fills compact search and utility controls.
- **Ink** (`{colors.ink}`): sets body text and most headings. The Games title uses deeper `{colors.heading-strong}`.
- **Secondary text** (`{colors.text-secondary}`): appears on the disabled loading control over `{colors.line}`.
- **Campaign overlay** (`{colors.campaign-overlay}`): provides a translucent dark fill for actions over artwork. Carousel arrows use the slightly denser `{colors.carousel-overlay}`.

### Catalog and news

- **Demo blue** (`{colors.demo}`): a free demo badge on game listings.
- **Sales navigation** (`{colors.sale-link}`): the deeper blue link on the deals page.
- **Filter panel** (`{colors.filter-panel}`): light gray around the desktop filter groups.
- **Field border** (`{colors.field-border}`): outlines the sort control and unchecked boxes.
- **Topic hover** (`{colors.topic-hover}`): pale red inside an unselected news topic on hover.
- **Hover border** (`{colors.topic-border-hover}`): dark red around the hovered topic.

## Typography

Geologica Variable is the shared typeface. The font stack continues with system sans-serif fallbacks. Body text is `{typography.body}`, and navigation uses the smaller semibold `{typography.nav}`.

| Role | Token | Use |
|---|---|---|
| Display | `{typography.display}` | Games page title |
| Section | `{typography.heading}` | Homepage sections and product title |
| Section on mobile | `{typography.heading-mobile}` | Featured and product headings |
| Card | `{typography.card-title}` | Featured and related game titles |
| Card on mobile | `{typography.card-title-mobile}` | Compact game titles |
| Purchase | `{typography.purchase}` | Primary product action |
| Metadata | `{typography.metadata}` | Release dates, filter totals, original prices |
| Breadcrumb | `{typography.breadcrumb}` | Store hierarchy |
| Status | `{typography.badge}` | Sale deadlines and demo availability |
| Topic | `{typography.topic}` | News filters and compact sign-in action |

The support region selector has its own typography. Its Americas heading uses Inter at 27px, weight 500, with 37.8px line height and `{colors.support-heading}` text. Keep this treatment local to support.

## Layout

The desktop Games sections and product related-tags heading use a centered 1144px content width at a 1440px viewport. At 390px, the Featured and related-tags headings sit in 358px content areas. Main promotional actions can fill that mobile width.

Standard red actions use `{spacing.action}` horizontal padding. Compact browse controls use `{spacing.edge}`, while the desktop search trigger uses `{spacing.compact}` vertically and `{spacing.control}` horizontally.

### Catalog and news grids

Best sellers, hardware, and sales use a wider layout than the Games landing page. At 1440px, the best-seller results span about 1382px including the 330px filter panel. A 32px inset precedes four roughly 231px columns. The grid uses `{spacing.grid}` horizontal gaps and `{spacing.row}` vertical gaps.

The news layout at that width uses four 262px tracks with 32px gaps. Lead stories span two tracks for a 556px card. The heading is 18px on a lead story and 16px on a compact story.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Desktop navigation, search trigger, red actions |
| Over artwork | Translucent black fill | Editorial links and carousel controls |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Text and desktop navigation links |
| `{rounded.mobile}` | 6px | Standard promotional buttons at mobile width |
| `{rounded.control}` | 8px | Desktop promotional buttons and product CTA |
| `{rounded.banner}` | 12px | Store callout banner |
| `{rounded.search}` | 20px | Desktop search trigger |
| `{rounded.pill}` | 48px | Browse CTA and pause control |

## Components

### Actions

- **Standard action** uses `{components.button-primary}`. Its 48px height stays constant on mobile, while the label and corner radius shrink in `{components.button-primary-mobile}`.
- **Browse action** uses `{components.button-browse}`, a 40px pill. Its mobile counterpart `{components.button-browse-mobile}` uses a smaller label.
- **Product action** uses `{components.button-purchase}` and fills the desktop product details column.
- **Over artwork** uses `{components.button-on-image}`, with white lettering over a translucent black rectangle.

### Navigation and search

- The desktop `{components.nav-bar}` is white and 60px tall. Explore, Shop, and Support use compact semibold navigation labels.
- The `{components.search-button}` is a low-emphasis pale pill. Desktop search input text uses `{typography.search}` and increases to 16px at mobile width.
- The `{components.carousel-pause}` is a small red control with a white icon.

### Catalog filters and results

- The desktop `{components.filter-panel}` places the Price heading in a row with `{spacing.filter-row}` vertical padding. Each unchecked box is 24px square with a 4px radius and a 1px `{colors.field-border}` outline. Counts use `{typography.metadata}`.
- The desktop `{components.sort-select}` is 200px wide with the same outline. At 390px the field measures 226 × 48px with 6px corners and a 16px label. The product title turns from `{colors.ink}` to `{colors.primary}` on hover.
- Use `{components.badge-sale}` for a sale deadline and `{components.badge-demo}` for a demo. Each has white text and 8px horizontal padding. Dates use `{colors.text-secondary}`. The hardware capacity strip uses `{colors.surface}` with 24px vertical and 16px horizontal padding.
- The `{components.deal-callout}` groups a recommendation prompt and `{components.sign-in}` with a 16px gap and 1px ink border. The separate `{components.sale-link}` leads to related collections.
- The `{components.service-link}` pairs text and an icon inside a 1px `{colors.line}` border. The service grid changes from four columns to two to one.

### New-release cards

A 24px red platform strip sits above square cover art. The outer card has a thin gray edge and 12px corners. Allow 16px for the details inset. Clamp the semibold title to two lines, then follow it with the date, a status badge, the price and a Games row. The wishlist button has a 24px heart inside a 56px target.

At 390px the new-release card is a horizontal row with 8px corners and an inset cover on the left. The platform strip is 20px tall. The title and price use 14px type and metadata uses 10px. The New! badge uses 10px type on a 16px line with an 8px radius. The wishlist target retains its desktop size. This horizontal layout applies to listing results. The homepage carousel keeps the cover above the title at the same width.

### Sorting and filter behavior

The desktop sort menu defaults to Featured. It sits above the results on the right. Customers can also sort by release date, title in either direction or price in either direction.

At the tested desktop widths of 1025px and 1440px, the left rail has a gray background with white groups inset 16px. Price options include a sale checkbox and separate price ranges. Clear all becomes blue when a filter is active.

At the tested widths of 1024px, 768px and 390px, the sort label moves above its field beside a blue Filter button. The phone filter panel uses 18px boxes and a bottom action row with Clear all and View results. The results count updates with the selection.

### News topics

Selected topics use `{components.topic-active}`. The default `{components.topic}` has a 1px red outline. Hover changes the inner surface to `{components.topic-hover}` with a 1px `{colors.topic-border-hover}` outline. The red label stays in place.

## Do's and Don'ts

- Use bright red for prominent actions and neutral gray for supporting copy.
- Choose the rectangle, compact pill, or media overlay according to the action's role.
- Keep illustrations and title treatments specific to their campaign. Use the shared type scale for storefront content.

## Responsive Behavior

### Breakpoints

| At 1440px | At 390px |
|---|---|
| Desktop navigation bar is 60px high. | Visible mobile header is 46px high. |
| Games title is 38px. | Games title is 28px. |
| Featured heading is 28px and card titles are 16px. | Featured heading is 21px and card titles are 14px. |
| Standard red CTA has an 8px corner radius. | Standard red CTA has a 6px corner radius and can span the content width. |

### Best-seller grid observations

| Viewport | Product columns | Gap between rows / columns | Service columns |
|---|---|---|---|
| 1440px | 4 | 48px / 32px | 4 |
| 1024px | 3 | 32px / 24px | 2 |
| 768px | 3 | 32px / 24px | 2 |
| 390px | 2 tracks, wide cards can span both | 24px / 16px | 1 |

## Iteration Guide

Select the matching action and typography tokens before creating a new variant. Check mobile labels and full-width actions together when changing layout.

## Known Gaps

Account, cart, checkout, and remaining grid breakpoint thresholds are outside this entry. The storefront surfaces described here use the light theme.
