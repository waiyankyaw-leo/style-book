---
version: "1"
name: Cursor
description: A coding agent product page with warm neutrals, pill actions, alternating feature panels and orange links.
colors:
  primary: '#26251e'
  on-primary: '#f7f7f4'
  canvas: '#f7f7f4'
  ink: '#26251e'
  text-secondary: '#26251e99'
  line: '#26251e33'
  surface: '#f2f1ed'
  date: '#26251e80'
  secondary: '#e6e5e0'
  primary-hover: '#3b3a33'
  secondary-hover: '#e1e0db'
  feature-hover: '#f0efeb'
  release-hover: '#ebeae5'
  nav-hover: '#26251ebf'
  accent: '#f54e00'
  accent-hover: '#f54e00bf'
  primary-dark: '#edecec'
  on-primary-dark: '#14120b'
  canvas-dark: '#14120b'
  ink-dark: '#edecec'
  text-secondary-dark: '#edecec99'
  line-dark: '#edecec33'
  surface-dark: '#1b1913'
  date-dark: '#edecec80'
  secondary-dark: '#26241e'
  primary-hover-dark: '#d7d6d5'
  secondary-hover-dark: '#2b2923'
  feature-hover-dark: '#1d1b15'
  release-hover-dark: '#201e18'
  nav-hover-dark: '#edececbf'
  transparent: '#00000000'
typography:
  display:
    fontFamily: CursorGothic
    fontSize: 72px
    fontWeight: 400
    lineHeight: 79.2px
    letterSpacing: -2.16px
  display-mobile:
    fontFamily: CursorGothic
    fontSize: 48.75px
    fontWeight: 400
    lineHeight: 56.0625px
    letterSpacing: -1.21875px
  section:
    fontFamily: CursorGothic
    fontSize: 36px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: -0.72px
  heading:
    fontFamily: CursorGothic
    fontSize: 26px
    fontWeight: 400
    lineHeight: 32.5px
    letterSpacing: -0.325px
  heading-mobile:
    fontFamily: CursorGothic
    fontSize: 24.375px
    fontWeight: 400
    lineHeight: 30.4688px
    letterSpacing: -0.304688px
  feature:
    fontFamily: CursorGothic
    fontSize: 22px
    fontWeight: 400
    lineHeight: 28.6px
    letterSpacing: -0.11px
  subheading-mobile:
    fontFamily: CursorGothic
    fontSize: 20.625px
    fontWeight: 400
    lineHeight: 26.8125px
    letterSpacing: -0.103125px
  body:
    fontFamily: CursorGothic
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-mobile:
    fontFamily: CursorGothic
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  card:
    fontFamily: CursorGothic
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.08px
  feature-mobile:
    fontFamily: CursorGothic
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
    letterSpacing: 0.075px
  button:
    fontFamily: CursorGothic
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  button-mobile:
    fontFamily: CursorGothic
    fontSize: 15px
    fontWeight: 400
    lineHeight: 15px
  compact:
    fontFamily: CursorGothic
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  nav:
    fontFamily: CursorGothic
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  menu:
    fontFamily: CursorGothic
    fontSize: 33.75px
    fontWeight: 400
    lineHeight: 40.5px
    letterSpacing: -0.675px
rounded:
  square: 0px
  card: 4px
  compact: 13.734375px
  pill: 21.6328125px
  mobile: 21.9921875px
spacing:
  arrow: 4px
  utility: 7.5px
  grid: 10px
  grid-mobile: 9.375px
  panel: 17.5px
  edge: 20px
  edge-mobile: 18.75px
  section: 112px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 12.48px 21.6px 12.8px
  button-primary-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-mobile}'
    rounded: '{rounded.mobile}'
    padding: 13.35px 21.75px 13.65px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 12.48px 21.6px 12.8px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.compact}'
    padding: 5.6px 10.5px 5.88px
  button-outline:
    textColor: '{colors.ink}'
    typography: '{typography.compact}'
    rounded: '{rounded.compact}'
    padding: 5.6px 10.5px 5.88px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 5.6px 15px
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu}'
    rounded: '{rounded.square}'
    padding: 5.25px 0px
  feature-panel:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.feature}'
    rounded: '{rounded.card}'
    padding: 17.5px
  feature-panel-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.feature-mobile}'
    rounded: '{rounded.card}'
    padding: 12.5625px 14.0625px 14.0625px
  release-card:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.card}'
    rounded: '{rounded.card}'
    padding: 15.9px 17.5px 20px
  text-link:
    textColor: '{colors.accent}'
    typography: '{typography.body}'
    rounded: '{rounded.square}'
    padding: 0px
---

## Overview

Cursor introduces a coding agent with a short statement and a download action. The product demonstration gets most of the space. In the feature panels, a dark title runs straight into a lighter explanation at the same size. A small orange link ends the thought. The largest type appears at the end of the page, when the reader is ready to act.

## Colors

The light palette pairs warm paper `{colors.canvas}` with brown-black `{colors.ink}`. The primary pill reverses that pair. Cards use `{colors.surface}`, with a slightly deeper fill on the demo action. In dark mode the canvas becomes `{colors.canvas-dark}`, the panels become `{colors.surface-dark}` and pale ink fills the download pill.

| Role | Light | Dark |
|---|---|---|
| Download fill | `{colors.primary}` | `{colors.primary-dark}` |
| Download label | `{colors.on-primary}` | `{colors.on-primary-dark}` |
| Demo fill | `{colors.secondary}` | `{colors.secondary-dark}` |
| Supporting copy | `{colors.text-secondary}` | `{colors.text-secondary-dark}` |
| Release date | `{colors.date}` | `{colors.date-dark}` |
| Sales outline | `{colors.line}` | `{colors.line-dark}` |

Supporting copy uses ink at 60% opacity, dates at 50% and the sales outline at 20%. Apply these colors directly over their local backgrounds. Orange `{colors.accent}` stays constant across both themes and marks links within the product story.

## Typography

CursorGothic carries the hierarchy at weight 400. The family falls back through CursorGothic Fallback and the system sans serif. Keep the tighter tracking on large headings and the slight positive tracking on small card copy.

| Role | Token | Treatment |
|---|---|---|
| Product introduction | `{typography.heading}` | 26px on 32.5px, aligned left |
| Feature title and explanation | `{typography.feature}` | 22px on 28.6px with a change of color between lines |
| Centered section title | `{typography.section}` | 36px on 43.2px |
| Running text | `{typography.body}` | 16px on 24px |
| Release title | `{typography.card}` | 16px on 24px with 0.08px tracking |
| Navigation and compact actions | `{typography.nav}` and `{typography.compact}` | Both use 14px type. The line boxes are 21px and 14px respectively. |
| Closing invitation | `{typography.display}` | 72px on 79.2px with −2.16px tracking |

## Layout

At 1440px, center a 1300px content area with 70px margins. At 1340px the margins reach `{spacing.edge}`. The product introduction starts 112px inside its section. Its text spans about 658px, with the actions 22.4px below the last line.

The first feature panel measures 1300 × 715px. Inside `{spacing.panel}` padding, a 24-column grid gives eight tracks to the text and sixteen to the demonstration. The 415px text area includes a 2.5px left inset and 30px right inset, leaving 382.5px for copy. A 10px gap separates it from the 840 × 680px media area. Alternate the side occupied by the demonstration in successive panels.

The smaller feature cards occupy three equal columns of about 426.67px. The release grid uses four 317.5px columns and the footer uses five 252px columns. All three share the same 10px gutter at this width.

## Elevation & Depth

The sticky header adopts the canvas color over the product sections. The header, download action and release cards have no drop shadow. A small change in fill separates panels from the page. The open phone menu covers the viewport with an opaque canvas and keeps its close control at the top right.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Plain navigation and inline links |
| `{rounded.card}` | 4px | Feature panels, media frames and release cards |
| `{rounded.compact}` | 13.734375px | Header pills |
| `{rounded.pill}` | 21.6328125px | Desktop product actions |
| `{rounded.mobile}` | 21.9921875px | Phone product action |

Pill radii describe the visible semicircle at each control height. Keep the ends fully round as the label changes.

## Components

### Product actions

Place `{components.button-primary}` and `{components.button-secondary}` in a row with `{spacing.grid}` between them. Both use 16px labels on a 16px line, 21.6px side padding and a 1px border. The primary border matches the fill. The demo border uses ink at 2.5% opacity. The download mark follows its label with `{spacing.arrow}` of left padding.

On phones, `{components.button-primary-mobile}` carries a short getting-started label and a right arrow. At 390px the pill measures approximately 138 × 44px. Align it left in the introduction and center it beneath the closing invitation.

### Navigation

Use transparent backgrounds (`{colors.transparent}`) on the sales outline, navigation links, menu rows and inline text links. The 52px desktop bar puts the brand at the left, navigation at the center and account and download actions at the right. A `{components.nav-link}` has 15px of horizontal padding. Separate the utility actions by `{spacing.utility}`. Pair the transparent sales pill `{components.button-outline}` with the filled `{components.button-compact}`. Both use 1px borders. The outline uses `{colors.line}` and the compact action matches its fill.

The phone bar is 56px tall. The account link remains beside a 31.5px square menu control. In the expanded menu the first group starts 119px from the top. Each `{components.menu-row}` is 51px high and uses `{typography.menu}`. Keep the theme selector in the footer with system, light and dark choices.

### Feature panels and releases

Center the text vertically beside the media in `{components.feature-panel}`. Let the description follow the heading without a gap. Leave about 15px before the orange `{components.text-link}`. On the phone, `{components.feature-panel-mobile}` puts the text above the media and switches both title and explanation to `{typography.feature-mobile}`.

The `{components.release-card}` places a muted date above the release title. Both occupy 24px lines. The desktop card has 15.9px of top padding and 20px below the content. Keep the entire card interactive.

### Pointer and keyboard states

| Target | Hover | Keyboard focus |
|---|---|---|
| Header navigation | Ink at 75% opacity | 2px ink outline with 2px offset |
| Compact download and sales | `{colors.primary-hover}` and `{colors.surface}` respectively | 2px ink outline with 2px offset |
| Main download and demo | `{colors.primary-hover}` and `{colors.secondary-hover}` | 2px ink outline with 3px offset |
| Feature panel | `{colors.feature-hover}` | 2px ink outline with 3px offset |
| Release card | `{colors.release-hover}` | 2px ink outline with 3px offset |
| Orange link | `{colors.accent-hover}` | 2px ink outline with 3px offset |

Use the active theme's ink for the outline, including around the filled download action. In dark mode the feature and release fills brighten to `{colors.feature-hover-dark}` and `{colors.release-hover-dark}` on hover.

## Do's and Don'ts

- Keep the download label and its icon together as the surrounding text wraps.
- Use changes in ink opacity to separate a title, description and date. Avoid adding bold weight to every title.
- Reserve orange for links in the content. Keep the main actions neutral.
- Leave a portion of the next release visible on phones so readers can discover the horizontal row.

## Responsive Behavior

| Width | Layout or type change |
|---|---|
| 390px | The content is 352.5px wide with 18.75px edges. The introduction uses `{typography.heading-mobile}`, body text uses `{typography.body-mobile}` and the footer has two columns. |
| 419px to 420px | The closing title grows from 48.75px to 67.5px. |
| 659px to 660px | The large feature title grows from 15px to 20.625px. |
| 899px to 900px | The menu gives way to desktop navigation. The product introduction grows from 24.375px to 26px. Releases move from a horizontal strip to three columns. |
| 1139px to 1140px | Smaller feature cards move from one column to three and releases from three columns to four. |

At 390px each release is about 262px wide with a `{spacing.grid-mobile}` gap. The strip scrolls horizontally with mandatory snapping. Its leading inset lines up with the section title. The surrounding page stays within the viewport.

## Iteration Guide

Start with the product introduction, a feature panel and a release row. Check that a longer explanation wraps within the text column while the demonstration retains its space. Switch themes and compare the dates against the panel fill. Tab from the header through the product actions and check that the outline clears each edge. At phone width, open the menu and scroll the release strip independently of the page.

## Known Gaps

This entry covers the public Cursor product sections. The separate transition announcement, pricing, signed-in workspace, installation flow and editor interface are outside its scope. Pressed and disabled variants are unspecified.
