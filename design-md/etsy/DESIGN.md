---
version: "1"
name: Etsy Community
description: A plum welcome panel and a bright orange notice open the seller community. Warm backgrounds, small borders and a firm title weight keep dense discussions readable.
colors:
  primary: '#2e203c'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#2e203c'
  text-secondary: '#222222'
  line: '#e0dad6'
  surface: '#f9f6f4'
  orange: '#f1641e'
  filter-line: '#eaeaea'
  dark: '#000000'
  help-navy: '#232347'
  help-order: '#d7e6f5'
  help-caption: '#595959'
  help-support: '#fdebd2'
typography:
  heading:
    fontFamily: custom_font_heading
    fontSize: 71px
    fontWeight: 700
    lineHeight: 71px
    letterSpacing: -2.13px
  lead:
    fontFamily: custom_font_body
    fontSize: 19px
    fontWeight: 600
    lineHeight: 26.6px
  section:
    fontFamily: custom_font_heading
    fontSize: 42px
    fontWeight: 400
    lineHeight: 42px
    letterSpacing: -1.26px
  title:
    fontFamily: custom_font_body
    fontSize: 19px
    fontWeight: 600
    lineHeight: 26.6px
  body:
    fontFamily: custom_font_body
    fontSize: 16px
    fontWeight: 400
    lineHeight: 27.2px
  nav:
    fontFamily: custom_font_body
    fontSize: 16px
    fontWeight: 400
  button:
    fontFamily: custom_font_body
    fontSize: 14px
    fontWeight: 700
    lineHeight: 24.5px
  announcement:
    fontFamily: custom_font_body
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  search:
    fontFamily: Noto Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  link:
    fontFamily: custom_font_body
    fontSize: 19px
    fontWeight: 600
    lineHeight: 24.5px
  board:
    fontFamily: custom_font_heading
    fontSize: 23px
    fontWeight: 700
    lineHeight: 33.35px
    letterSpacing: -0.69px
  label:
    fontFamily: custom_font_body
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24.5px
  sort:
    fontFamily: custom_font_body
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16.1px
  footer:
    fontFamily: custom_font_body
    fontSize: 13px
    fontWeight: 400
    lineHeight: 24.5px
  heading-phone:
    fontFamily: custom_font_heading
    fontSize: 51px
    fontWeight: 700
    lineHeight: 51px
    letterSpacing: -1.53px
  menu-phone:
    fontFamily: Noto Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24.5px
  help-heading:
    fontFamily: Guardian-EgypTT
    fontSize: 32px
    fontWeight: 300
    lineHeight: 36px
    letterSpacing: 0.5px
  help-heading-phone:
    fontFamily: Guardian-EgypTT
    fontSize: 24px
    fontWeight: 300
    lineHeight: 28px
    letterSpacing: 0.5px
  help-question:
    fontFamily: Graphik Webfont
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  help-body:
    fontFamily: Graphik Webfont
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  help-action:
    fontFamily: Graphik Webfont
    fontSize: 13px
    fontWeight: 700
    lineHeight: 18.2px
  help-tab:
    fontFamily: Graphik Webfont
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  help-caption:
    fontFamily: Graphik Webfont
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  help-title:
    fontFamily: Graphik Webfont
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20px
  help-guide:
    fontFamily: Graphik Webfont
    fontSize: 28px
    fontWeight: 700
    lineHeight: 36px
  help-guide-phone:
    fontFamily: Graphik Webfont
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  help-subhead:
    fontFamily: Graphik Webfont
    fontSize: 24px
    fontWeight: 700
    lineHeight: 24px
rounded:
  square: 0px
  card: 6px
  search: 8px
  pill: 60px
  help-search: 96px
  help-action: 24px
  help-hover: 9px
spacing:
  compact: 5px
  field: 8px
  inset: 12px
  action: 16px
  phone: 20px
  card: 24px
  edge: 28px
  hero: 90px
  help-label: 6px
  help-related: 42px
components:
  masthead:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    height: 70px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 5px 12px
    height: 30px
  nav-link-hover:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 5px 12px
    height: 30px
  notice:
    backgroundColor: '{colors.orange}'
    textColor: '{colors.on-primary}'
    typography: '{typography.announcement}'
    rounded: '{rounded.square}'
    padding: 8px 20px
  welcome:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.heading}'
    rounded: '{rounded.square}'
    padding: 90px 28px
  tile-promoted:
    backgroundColor: '{colors.orange}'
    textColor: '{colors.on-primary}'
    typography: '{typography.title}'
    rounded: '{rounded.card}'
    padding: 24px
  tile:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.title}'
    rounded: '{rounded.card}'
    padding: 24px
  tile-phone:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.title}'
    rounded: '{rounded.card}'
    padding: 20px
  search-box:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.text-secondary}'
    typography: '{typography.search}'
    rounded: '{rounded.search}'
    height: 46px
  search-field:
    textColor: '{colors.text-secondary}'
    typography: '{typography.search}'
    rounded: '{rounded.square}'
    padding: 12px
  board-heading:
    textColor: '{colors.ink}'
    typography: '{typography.board}'
    rounded: '{rounded.square}'
  sort:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.dark}'
    typography: '{typography.sort}'
    rounded: '{rounded.card}'
    padding: 8px 12px
    height: 35px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 43px
  discussion-title:
    textColor: '{colors.ink}'
    typography: '{typography.title}'
    rounded: '{rounded.square}'
  discussion-excerpt:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.square}'
  more-link:
    textColor: '{colors.ink}'
    typography: '{typography.link}'
    rounded: '{rounded.square}'
  footer:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    rounded: '{rounded.square}'
  menu-row:
    typography: '{typography.menu-phone}'
    textColor: '{colors.ink}'
    height: 49px
    padding: 12px 8px
  help-header:
    backgroundColor: '{colors.help-navy}'
    textColor: '{colors.canvas}'
    height: 80px
  help-search:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.text-secondary}'
    typography: '{typography.help-question}'
    height: 48px
    rounded: '{rounded.help-search}'
  help-order:
    backgroundColor: '{colors.help-order}'
    textColor: '{colors.text-secondary}'
    typography: '{typography.help-body}'
    padding: 24px 36px 12px
  help-action:
    textColor: '{colors.text-secondary}'
    typography: '{typography.help-action}'
    rounded: '{rounded.help-action}'
    padding: 9px 15px
    height: 36px
  help-tab:
    textColor: '{colors.text-secondary}'
    typography: '{typography.help-tab}'
    padding: 12px 0px
    height: 48px
  help-category:
    textColor: '{colors.help-caption}'
    typography: '{typography.help-caption}'
  help-title:
    textColor: '{colors.text-secondary}'
    typography: '{typography.help-title}'
  help-related:
    padding: 42px 0px
---

## Overview

The Community home and Announcements board share a global header. The home page groups ways to participate, while the board makes room for filtering, sorting and creating a post.

## Colors

### Foundations

- **Primary** (`{colors.primary}` — #2e203c): Welcome, button primary.
- **On primary** (`{colors.on-primary}` — #ffffff): Notice, welcome, tile promoted, button primary.
- **Canvas** (`{colors.canvas}` — #ffffff): Tile, tile phone, search box, sort.
- **Ink** (`{colors.ink}` — #2e203c): Masthead, nav link, nav link hover, tile, tile phone, board heading, discussion title, discussion excerpt, more link, footer.
- **Text secondary** (`{colors.text-secondary}` — #222222): Search box, search field.
- **Line** (`{colors.line}` — #e0dad6): Dividing rule or control edge.

### Details and states

- **Surface** (`{colors.surface}` — #f9f6f4): Masthead, nav link hover, footer.
- **Orange** (`{colors.orange}` — #f1641e): Notice, tile promoted.
- **Filter line** (`{colors.filter-line}` — #eaeaea): Sort selector outline.
- **Dark** (`{colors.dark}` — #000000): Sort.

## Typography

The community labels its two CSS families custom_font_heading and custom_font_body. These names are aliases. The separate search field requests Noto Sans. Tracking narrows for the large welcome line and returns to normal on posts.

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| `{typography.heading}` | custom_font_heading | 71px | 700 | 71px | -2.13px |
| `{typography.lead}` | custom_font_body | 19px | 600 | 26.6px | normal |
| `{typography.section}` | custom_font_heading | 42px | 400 | 42px | -1.26px |
| `{typography.title}` | custom_font_body | 19px | 600 | 26.6px | normal |
| `{typography.body}` | custom_font_body | 16px | 400 | 27.2px | normal |
| `{typography.nav}` | custom_font_body | 16px | 400 | normal | normal |
| `{typography.button}` | custom_font_body | 14px | 700 | 24.5px | normal |
| `{typography.announcement}` | custom_font_body | 16px | 700 | 25.6px | normal |
| `{typography.search}` | Noto Sans | 16px | 400 | 18.4px | normal |
| `{typography.link}` | custom_font_body | 19px | 600 | 24.5px | normal |
| `{typography.board}` | custom_font_heading | 23px | 700 | 33.35px | -0.69px |
| `{typography.label}` | custom_font_body | 14px | 400 | 24.5px | normal |
| `{typography.sort}` | custom_font_body | 14px | 400 | 16.1px | normal |
| `{typography.footer}` | custom_font_body | 13px | 400 | 24.5px | normal |
| `{typography.heading-phone}` | custom_font_heading | 51px | 700 | 51px | -1.53px |

## Layout

A 42px orange strip follows the 70px header. The welcome area uses 90px vertical padding and 28px side padding around a 600px copy column. Four 270px onboarding cards form a row. The topic field is 720px wide inside the desktop search strip.

### Spacing

`{spacing.compact}` 5px · `{spacing.field}` 8px · `{spacing.inset}` 12px · `{spacing.action}` 16px · `{spacing.phone}` 20px · `{spacing.card}` 24px · `{spacing.edge}` 28px · `{spacing.hero}` 90px

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Onboarding card | 1px solid #e0dad6 | Separates adjacent options |
| Sort field | 1px solid #eaeaea | Outlines the order selector |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.square}` | 0px | masthead, nav link, nav link hover, notice, welcome, search field, board heading, discussion title, discussion excerpt, more link, footer |
| `{rounded.card}` | 6px | tile promoted, tile, tile phone, sort |
| `{rounded.search}` | 8px | search box |
| `{rounded.pill}` | 60px | button primary |

## Components

One orange card introduces the sign-in path. Adjacent white cards share its radius and padding. In the board view a compact sort selector precedes the dark posting action. Discussion excerpts use smaller type than their titles.

| Component | Construction |
|---|---|
| `{components.masthead}` | 70px high, `{typography.nav}` |
| `{components.nav-link}` | 30px high, `{typography.nav}`, inset 5px 12px, transition 0.2s |
| `{components.nav-link-hover}` | 30px high, `{typography.nav}`, inset 5px 12px, transition 0.2s |
| `{components.notice}` | `{typography.announcement}`, inset 8px 20px |
| `{components.welcome}` | `{typography.heading}`, inset 90px 28px |
| `{components.tile-promoted}` | `{typography.title}`, inset 24px, edge 1px solid #f1641e, gap 12px |
| `{components.tile}` | `{typography.title}`, inset 24px, edge 1px solid #e0dad6, gap 12px |
| `{components.tile-phone}` | `{typography.title}`, inset 20px, edge 1px solid #e0dad6, gap 12px |
| `{components.search-box}` | 46px high, `{typography.search}` |
| `{components.search-field}` | `{typography.search}`, inset 12px |
| `{components.board-heading}` | `{typography.board}` |
| `{components.sort}` | 35px high, `{typography.sort}`, inset 8px 12px, edge 1px solid #eaeaea, gap 12px, transition 0.2s |
| `{components.button-primary}` | 43px high, `{typography.button}`, inset 8px 16px, edge 1px solid #2e203c |
| `{components.discussion-title}` | `{typography.title}` |
| `{components.discussion-excerpt}` | `{typography.body}` |
| `{components.more-link}` | `{typography.link}`, gap 8px |
| `{components.footer}` | `{typography.footer}`, edge 1px solid #e0dad6 |

### Open navigation

On desktop the Forums button opens a 260px warm dropdown with 4px corners and an outer shadow. Its rows have 12px by 20px padding. At 390px the menu fills the width with a white surface, rounded top corners of 12px and an upward shadow. Topic rows switch to Noto Sans with 12px by 8px padding.

### Interaction states

The header link takes the warm surface on hover and press. See more gains an underline. The sort border changes to plum on hover and press. The topic field receives a 2px solid plum focus outline with a −2px offset. The posting link retained its fill while focused.

### Etsy Help Center for shoppers

The shopping help home uses a light Guardian-EgypTT heading at 32px on a 36px line, dropping to 24px on 28px at phone width. Center the white `{components.help-search}` below it. At 1440px the field measures 536 × 48px. At 390px it narrows to 318px and retains the 61px search action. Use a 1px charcoal edge at 15% opacity and a faint inset shadow offset 1px right and 2px down with 4px blur.

Place `{components.help-action}` inside the pale blue `{components.help-order}` band. A separate layer draws the 2px charcoal outline. The selected `{components.help-tab}` carries a 2px underline with a 200ms width transition. Featured links pair a 13px `{components.help-category}` with a bold 16px `{components.help-title}` after a 6px gap. Three columns become one on phones. Hover reveals a white layer with 9px corners and a shadow offset 2px down with 18px blur. The lower support area uses `{colors.help-support}`.

The item search index and the purchase and search guides share an 80px navy `{components.help-header}`. Its search field narrows from 560px to 228px. The guides use a 649px reading column on desktop and a 342px column with 24px margins on phones. Graphik Webfont headings step from `{typography.help-guide}` at 28px to `{typography.help-guide-phone}` at 24px. Keep 42px above and below the related articles.

## Do's and Don'ts

- Use plum for large areas and for the posting action.
- Keep the discussion title and excerpt on separate lines.
- Avoid repeating the orange promotion across every tile.

## Responsive Behavior

| Viewport | Layout |
|---|---|
| 1440px | 70px header. Four 270px onboarding cards with 24px padding. Welcome title 71px. |
| 768px | 55px header with menu toggle. Two 354px cards per row. Welcome title 71px. |
| 390px | 55px header. Cards stack at 350px wide with 20px padding. Welcome title 51px. |

## Iteration Guide

Change the content of one tile and check the four, two and single column arrangements. Confirm that a long board name leaves room for the selector and posting link.

## Known Gaps

- The public marketplace restricted access. Storefront, search results, product listings, cart and checkout remain unmeasured. The shopper examples cover the Help Center home, item search index and two instructional articles only. The Community examples cover public seller pages and exclude private teams and signed-in posting.
- The table describes viewport samples. Intermediate widths can vary. The device color preference check did not establish an alternate palette for this layout.
- State examples describe visual CSS responses. Disabled controls and post-submit behavior are undocumented where unavailable.
