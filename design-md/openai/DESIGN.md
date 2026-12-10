---
version: "1"
name: OpenAI
description: OpenAI Developers landing page with an image-filled release heading, compact navigation and a grid of developer resources.
colors:
  primary: '#ffffff'
  primary-dark: '#ffffff'
  on-primary: '#101c1b'
  on-primary-dark: '#101c1b'
  canvas: '#ffffff'
  canvas-dark: '#000000'
  ink: '#282828'
  ink-dark: '#dcdcdc'
  text-secondary: '#5d5d5d'
  text-secondary-dark: '#b9b9b9'
  surface: '#f9f9f9'
  surface-dark: '#181818'
  active: '#ededed'
  active-dark: '#303030'
  nav: '#0d0d0d'
  nav-dark: '#ffffff'
  banner: '#05080a'
  title-base: '#a3e4df'
  hover: '#d6f3e9'
  line: '#0d0d0d0d'
  line-dark: '#ffffff14'
  dashboard: '#181818'
  dashboard-label: '#ffffff'
  dashboard-label-dark: '#0d0d0d'
  dashboard-dark: '#f3f3f3'
typography:
  heading:
    fontFamily: OpenAI Sans
    fontSize: 42.88px
    fontWeight: 500
    lineHeight: 43.7376px
    letterSpacing: -1.9296px
  heading-mobile:
    fontFamily: OpenAI Sans
    fontSize: 30px
    fontWeight: 500
    lineHeight: 30.6px
    letterSpacing: -1.35px
  body:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
  button:
    fontFamily: OpenAI Sans
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22.5px
    letterSpacing: -0.16px
  nav:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.14px
  dashboard:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: -0.16px
  card-title:
    fontFamily: OpenAI Sans
    fontSize: 20px
    fontWeight: 500
    lineHeight: 26px
    letterSpacing: -0.16px
  section:
    fontFamily: OpenAI Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.18px
  feature:
    fontFamily: OpenAI Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24.75px
    letterSpacing: -0.18px
  subtitle:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 23.2px
    letterSpacing: -0.16px
  menu-tab:
    fontFamily: OpenAI Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  menu-row:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: -0.14px
rounded:
  card: 8px
  row: 10px
  banner: 16px
  pill: 999px
  utility: 9999px
spacing:
  nav: 4px
  title: 8px
  edge: 16px
  compact: 20px
  grid: 24px
  card: 32px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 9.6px 17.6px
    height: 44px
  button-dashboard:
    textColor: '{colors.dashboard-label}'
    typography: '{typography.dashboard}'
    rounded: '{rounded.utility}'
    padding: 0px 16px
    height: 36px
    backgroundColor: '{colors.dashboard}'
  nav-active:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.active}'
    typography: '{typography.nav}'
    rounded: '{rounded.card}'
    padding: 4px 10px
    height: 28px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    rounded: '{rounded.card}'
    padding: 4px 10px
    height: 28px
  release:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.banner}'
    typography: '{typography.subtitle}'
    rounded: '{rounded.banner}'
    padding: 0px
  resource-card:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.card-title}'
    rounded: '{rounded.card}'
    padding: 32px
    height: 260px
  resource-card-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.card-title}'
    rounded: '{rounded.card}'
    padding: 24px
    height: 200px
  menu-row:
    typography: '{typography.menu-row}'
    rounded: '{rounded.row}'
    padding: 8px 12px
    height: 36px
    textColor: '{colors.ink}'
  menu-tab:
    typography: '{typography.menu-tab}'
    rounded: '{rounded.utility}'
    padding: 6px 14px
    height: 44px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.active}'
---

## Overview

This entry covers the OpenAI Developers landing page. A compact header keeps documentation categories close to search. The release banner carries the page’s most expressive lettering. Below it, large linked panels let readers choose a product before browsing examples, featured material and posts.

## Colors

Use `{colors.canvas}` behind the header and page. Cards step away from the canvas with `{colors.surface}`. Titles use `{colors.ink}` and supporting lines use `{colors.text-secondary}`. The active navigation tab has a stronger `{colors.active}` fill.

In dark mode the canvas becomes black, cards become charcoal and the text hierarchy turns light. The dashboard pill reverses from dark to pale. The banner keeps `{colors.banner}` in both themes. Clip artwork into the release title over its mint `{colors.title-base}`. Pair the white release action with deep green lettering.

## Typography

OpenAI Sans connects the large release treatment to the small menu controls. Use the tracking for each role independently.

| Role | Token | Use |
|---|---|---|
| Release | `{typography.heading}` | Medium weight with −1.9296px tracking at desktop width |
| Introduction | `{typography.subtitle}` | White supporting line with 23.2px leading |
| Product | `{typography.card-title}` | Medium 20px label above the description |
| Description | `{typography.body}` | Regular 16px text on a 24px line |
| Collection | `{typography.section}` | Semibold label above featured resources and posts |
| Utility | `{typography.dashboard}` | Medium 14px label with tight leading |

## Layout

A fixed 64px header places the identity at the left, categories in the middle and utilities at the right. At 1440px the main column begins at x = 179px and spans 1072px. Allow 32px from the header to the release and another 24px to the product grid.

Inside the release, use 24px vertical and 37.52px horizontal padding at this width. Align the action beside the copy, centered vertically. The three product panels share the banner edges and leave 24px gutters. Each panel reserves space above a bottom-aligned title and description.

## Elevation & Depth

A 1px translucent `{colors.line}` rule separates the fixed header from scrolling content. The release and resource panels have no resting shadow. Preserve that flat hierarchy when swapping the canvas and card tones for dark mode.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.card}` | 8px | Resource panels and active navigation |
| `{rounded.row}` | 10px | Phone menu rows |
| `{rounded.banner}` | 16px | Release container |
| `{rounded.pill}` | 999px | Release action |
| `{rounded.utility}` | 9999px | Dashboard and compact menu tabs |

## Components

### Release

The outer `{components.release}` clips the artwork. Its inner copy group supplies the padding. Give the title and supporting paragraph 8px of separation. Keep `{components.button-primary}` at 44px high with 10.4px between label and icon. Hover changes the white fill to `{colors.hover}`. Keyboard focus adds a solid white 2px outline with a 4px offset in either theme.

### Desktop header

Pair the 28px `{components.nav-active}` with transparent `{components.nav-link}` items. The current page uses a filled tab with regular text. A separate 36px `{components.button-dashboard}` paints its rounded background behind the label and icon. The search target spans 44px in each direction.

### Product panels

Make the whole `{components.resource-card}` a link. At desktop size its 32px insets leave about 277px for the first card’s copy. Separate title and summary by 8px. The first panel retains its surface on hover. Its keyboard focus uses a 1px automatic outline with a 1px offset, dark against the light card and pale against the dark card.

### Phone navigation

The open menu begins with 44px `{components.menu-tab}` controls. Suggested searches wrap below. Follow with 342px wide `{components.menu-row}` controls, spaced 4px apart, each with a semibold label and 12px horizontal inset.

## Do's and Don'ts

- Keep the artwork inside the release treatment. Let resource names carry the grid.
- Preserve the distinction between the dashboard and release pills when changing theme.
- Avoid shrinking descriptions to make the desktop grid fit a phone.

## Responsive Behavior

| Viewport | Banner width | Release type | Product grid |
|---|---|---|---|
| 1440px | 1072px | 42.88px | Three columns, 260px tall |
| 1024px | 934px | 37.36px | Three columns, 260px tall |
| 768px | 710px | 30px | Three columns, 260px tall |
| 390px | 358px | 30px | Single column, 200px per panel |

The phone banner starts 24px below the header and uses 20px padding. The action moves below the copy, aligned with its left edge. Keep the 24px gap between stacked panels and use `{components.resource-card-mobile}` with 24px padding. Search and menu controls stay in the header.

## Iteration Guide

Start with the narrow tablet grid and a long product description. Check whether the title and paragraph still fit above the bottom inset. Then stack the panels, wrap the banner copy and confirm that the release button clears both its text and focus ring.

## Known Gaps

The corporate homepage, individual reference pages, authenticated dashboard and application interfaces fall outside this OpenAI Developers entry. Campaign artwork and title treatments can change with each release.
