---
version: "1"
name: Mistral
description: A full-width AI product homepage with square navigation cells, large centered statements and a compact product index.
colors:
  primary: '#09090b'
  primary-dark: '#101013'
  on-primary: '#ffffff'
  on-primary-dark: '#ffffff'
  canvas: '#fbfbf8'
  canvas-dark: '#101013'
  ink: '#18181b'
  ink-dark: '#fafaf4'
  text-secondary: '#27272a'
  text-secondary-dark: '#f2f1e8'
  line: '#e4e3de'
  line-dark: '#27272b'
  surface: '#f4f4f5'
  surface-dark: '#101013'
  nav: '#18181b'
  nav-dark: '#ffffff'
  primary-hover: '#18181b'
  surface-hover: '#e4e4e7'
  download-hover: '#f5f4ef'
  primary-hover-dark: '#1a1a1e'
  surface-hover-dark: '#1a1a1e'
  download-hover-dark: '#1a1a1e'
typography:
  display:
    fontFamily: ALTMistral
    fontSize: 96px
    fontWeight: 500
    lineHeight: 96px
    letterSpacing: -1.92px
  display-mobile:
    fontFamily: ALTMistral
    fontSize: 40px
    fontWeight: 500
    lineHeight: 48px
    letterSpacing: -0.8px
  heading:
    fontFamily: ALTMistral
    fontSize: 56px
    fontWeight: 500
    lineHeight: 60px
    letterSpacing: -0.56px
  heading-mobile:
    fontFamily: ALTMistral
    fontSize: 28px
    fontWeight: 500
    lineHeight: 40px
    letterSpacing: -0.28px
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: ALTMistral
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.16px
  nav:
    fontFamily: ALTMistral
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.16px
  product:
    fontFamily: ALTMistral
    fontSize: 32px
    fontWeight: 500
    lineHeight: 40px
  product-mobile:
    fontFamily: ALTMistral
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
  index:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: -0.16px
  menu:
    fontFamily: ALTMistral
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
  menu-action:
    fontFamily: ALTMistral
    fontSize: 13px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.26px
  download:
    fontFamily: ALTMistral
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  topic:
    fontFamily: ALTMistral
    fontSize: 24px
    fontWeight: 500
    lineHeight: 32px
  hero-mobile:
    fontFamily: ALTMistral
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  index-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
rounded:
  square: 0px
  control: 6px
  download: 12px
spacing:
  compact: 4px
  icon: 8px
  download: 12px
  edge: 16px
  rail: 40px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.square}'
    padding: 0px 16px
    height: 48px
  button-product:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 48px
  button-product-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 4px 12px
    height: 48px
  button-download:
    textColor: '{colors.ink}'
    typography: '{typography.download}'
    rounded: '{rounded.download}'
    padding: 4px
    height: 50px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 0px 16px
    height: 48px
  menu-row:
    typography: '{typography.menu}'
    rounded: '{rounded.square}'
    padding: 16px
    height: 57px
    textColor: '{colors.ink}'
  index-link:
    typography: '{typography.index}'
    rounded: '{rounded.square}'
    padding: 12px 16px 16px
  index-mobile:
    typography: '{typography.index-mobile}'
    rounded: '{rounded.square}'
    padding: 16px
    height: 58px
    textColor: '{colors.ink}'
  hero-mobile:
    textColor: '{colors.ink}'
    typography: '{typography.hero-mobile}'
    rounded: '{rounded.square}'
    padding: 8px
    height: 56px
---

## Overview

Mistral frames a large centered statement between a shallow navigation strip and a compact download control. Further down, the page changes pace. A narrow topic index sits beside longer explanations, with the product copy alternating sides across successive rows.

## Colors

The light page uses a warm `{colors.canvas}` with cool near-black `{colors.ink}`. Supporting paragraphs use `{colors.text-secondary}`. Thin `{colors.line}` dividers define the header and download control. A cooler `{colors.surface}` sets product links apart.

In dark mode the canvas, header action and resting product link share a deep charcoal. The header keeps its white action label. Headings shift to a warmer off-white and paragraphs to a slightly quieter cream. Hover brings the header action, download link and product link to the same lighter charcoal.

## Typography

| Role | Token | Use |
|---|---|---|
| Opening statement | `{typography.display}` | Centered ALTMistral with tight tracking and equal size and leading |
| Section | `{typography.heading}` | ALTMistral on a 60px line |
| Topic | `{typography.topic}` | Short phrases accompanying the statement |
| Product | `{typography.product}` | Medium 32px introduction to a product row |
| Explanation | `{typography.body}` | Regular Inter for detailed copy |
| Index | `{typography.index}` | Medium Inter for topic links |
| Action | `{typography.button}` | ALTMistral label with 0.16px tracking |

The display uses −1.92px tracking at desktop width. The section heading eases to −0.56px. Keep both at weight 500. The smaller product title and paragraph rely on a change of family and size to show hierarchy.

## Layout

The fixed header spans the viewport. A 120px identity cell starts the row and a 156px action closes it at 1440px. Keep the header content 48px tall with a 1px rule below. The opening statement occupies two centered 96px lines. The download link sits on the same center axis.

The product section begins with a centered 1024px heading. Below, its first index link begins at x = 41px. The first copy block begins at x = 421px and spans about 273px. Leave 8px from the product title to its explanation and 40px from the paragraph to the action.

## Elevation & Depth

The fixed header uses an opaque fill and a bottom rule. The action at its right edge, the outlined download and the product links have no resting shadow. A change in fill shows hover. Keyboard outlines move inside the edge action and outside the freestanding links.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Navigation cells, header action and phone topic selector |
| `{rounded.control}` | 6px | Product links and phone menu actions |
| `{rounded.download}` | 12px | Desktop download frame |

## Components

### Header

Place `{components.nav-link}` cells beside the identity. Give each 16px horizontal padding. The far-right `{components.button-primary}` aligns its label and icon with an 8px gap. Hover and keyboard focus use `{colors.primary-hover}`. Focus draws a 2px white line with a −4px offset so the right edge stays visible.

### Desktop download

The transparent `{components.button-download}` has a 1px outline, 4px inset and 12px gap between groups. Hover fills the frame with `{colors.download-hover}`. The gap and background transition over 150ms. Keyboard focus adds a 2px ink outline with 2px clearance.

### Product index and links

The first `{components.index-link}` spans 226px at desktop width. Leave room for wrapping in narrower tracks. Use `{components.button-product}` below the description. Its 48px box has a softer corner than the header action. Hover uses `{colors.surface-hover}` and keyboard focus follows the download outline.

### Phone menu

Pair the 48px square search and menu targets. In the open panel, `{components.menu-row}` gives every category 16px padding and a fine bottom rule. The bottom pair of actions spans 357px each, with 40px height, 6px corners and an 8px gap. Their labels use `{typography.menu-action}`.

## Do's and Don'ts

- Keep the header action flush with the top and right edges.
- Let the topic index wrap without clipping a second line.
- Avoid using the large display face for explanatory paragraphs. Retain Inter for reading.

## Responsive Behavior

| Viewport | Opening size and leading | Section width | Topic navigation |
|---|---|---|---|
| 1440px | 96px / 96px | 1024px | 226px first link |
| 1024px | 96px / 96px | 944px | 226px first link |
| 768px | 40px / 48px | 736px | 170px first link |
| 390px | 40px / 48px | 358px | 358px selector |

At 768px the compact heading scale coexists with the side index. At 390px `{components.index-mobile}` sits above the copy. Product titles use 20px on 24px lines and the paragraph keeps its desktop metrics. The 48px `{components.button-product-mobile}` reduces its horizontal padding to 12px. In the opening section a 374 × 56px `{components.hero-mobile}` replaces the compact desktop download.

## Iteration Guide

Check a long topic at tablet width before collapsing the index. Then review the phone selector and menu as separate controls. In each theme, move keyboard focus from the edge action to a freestanding link and verify both outlines remain visible.

## Known Gaps

The homepage covers product discovery. Account tools, active downloads, form submission and exact transition thresholds between layouts are outside this entry.
