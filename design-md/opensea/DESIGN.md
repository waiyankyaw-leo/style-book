---
version: "1"
name: OpenSea-design-analysis
description: OpenSea pairs a near-black collection browser with small white labels. A blue sign-in pill stands out on mobile. Thin translucent outlines keep the category strip separate from the artwork.
colors:
  canvas: "#080808"
  text: "#FFFFFF"
  text-muted: "#ACACAC"
  line: "#202020"
  primary: "#0086FF"
  on-primary: "#FFFFFF"
  nav: "#FFFFFF"
  surface: "#161616"
  browse: "#0C0C0C"
  canvas-light: "#FAFAFA"
  text-light: "#171717"
  text-muted-light: "#666666"
  line-light: "#EBEBEB"
  nav-light: "#171717"
  surface-light: "#F2F2F2"
  browse-light: "#FFFFFF"
typography:
  body:
    fontFamily: GT America
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: GT America
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  button:
    fontFamily: GT America
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  filter:
    fontFamily: GT America
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  amount:
    fontFamily: GT America Mono
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
rounded:
  tile: 8px
  pill: 9999px
spacing:
  space-4: 4px
  space-6: 6px
  space-8: 8px
  space-12: 12px
  space-16: 16px
  space-24: 24px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  secondary:
    textColor: '{colors.text}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.browse}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 0px 12px 0px 8px
    height: 32px
  nav-current:
    textColor: '{colors.text}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
  filter:
    textColor: '{colors.text-muted}'
    typography: '{typography.filter}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  listing:
    textColor: '{colors.text}'
    typography: '{typography.body}'
    rounded: '{rounded.tile}'
    padding: 0px 16px 0px 0px
  desktop-action:
    textColor: '{colors.text}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 32px
---

## Overview

OpenSea pairs a near-black collection browser with small white labels. A blue sign-in pill stands out on mobile. Thin translucent outlines keep the category strip separate from the artwork.

## Colors

### Surfaces and controls

Use #080808 behind collections and #161616 for the current item. Light mode places #171717 type on #FAFAFA with #F2F2F2 for hover. Reserve blue for the mobile action.

| Token | Value | Use |
| --- | --- | --- |
| `{colors.canvas}` | #080808 | Page background |
| `{colors.text}` | #FFFFFF | Main lettering |
| `{colors.text-muted}` | #ACACAC | Inactive topics |
| `{colors.line}` | #202020 | Browse outline |
| `{colors.primary}` | #0086FF | Action fill |
| `{colors.on-primary}` | #FFFFFF | Action lettering |
| `{colors.nav}` | #FFFFFF | Navigation lettering at full opacity |
| `{colors.surface}` | #161616 | Current item |
| `{colors.browse}` | #0C0C0C | Browse fill |
| `{colors.canvas-light}` | #FAFAFA | Page background in light mode |
| `{colors.text-light}` | #171717 | Main lettering in light mode |
| `{colors.text-muted-light}` | #666666 | Inactive topics in light mode |
| `{colors.line-light}` | #EBEBEB | Browse outline in light mode |
| `{colors.nav-light}` | #171717 | Navigation lettering at full opacity in light mode |
| `{colors.surface-light}` | #F2F2F2 | Current item in light mode |
| `{colors.browse-light}` | #FFFFFF | Browse fill in light mode |

## Typography

### Font Family

GT America, system-ui, sans-serif

### Hierarchy

| Role | Size / line height | Weight |
| --- | --- | --- |
| body | 16px / 24px | 400 |
| nav | 14px / 21px | 500 |
| button | 14px / 21px | 500 |
| filter | 14px / 21px | 400 |
| amount | 16px / 24px | 500 |

### Principles

Pair medium navigation with regular filters at the same 14px size. Use a monospaced face for compact numeric entry.

## Layout

### Spacing System

Use 4px, 6px, 8px, 12px, 16px, 24px across gaps, insets and control padding.

### Grid & Container

Group 32px navigation pills with 4px between them. The collection view adds a separate 56px row beneath the main bar. Keep item names and amounts close to their image.

## Values Outside the Token Schema

The collection search input uses 14px regular text with a 21px line and 24px right padding. Its inner box has no border. Numeric entry can use GT America Mono.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Resting action | none | Use the thin edge on Browse |

## Shapes

### Border Radius Scale

| Token | Value | Use |
| --- | --- | --- |
| `{rounded.tile}` | 8px | listing |
| `{rounded.pill}` | 9999px | Primary action, secondary, nav-link, nav-current, filter, desktop-action |

## Components

### Buttons

Use white text on a transparent desktop Sign in pill with 16px side padding. On mobile use blue with 12px sides. Hover adds an 8% white overlay on desktop and changes the mobile blue to #2092FF.

### Cards & Containers

A collection listing has 8px corners, a 1px white edge at 8% opacity in dark mode and a 12px gap. Let artwork reach the leading edge. The category pills use the same edge over a 2% white wash. In light mode both use white fills and #EBEBEB borders.

### Navigation

Feed has an 8px leading inset and 12px trailing inset. Hover adds 8% white over 200ms. Home uses #161616 when current.

## Do's and Don'ts

### Do

Align each amount with its item name and keep the collection image beside both.

### Don't

Avoid turning the full category strip blue.

## Responsive Behavior

### Breakpoints

| Viewport | Layout |
| --- | --- |
| 1440px | 64px bar, transparent Sign in |
| 390px | 68px bar, blue 32px Sign in, category pills remain 32px |

## Iteration Guide

Start with the 32px filter row. Add a long collection title and check that its amount stays readable.

## Known Gaps

Account settings, wallet dialogs and checkout states are outside this study. Exact transition widths between layouts remain unverified.
