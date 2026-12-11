---
version: "1"
name: Zara at Inditex
description: The Inditex brand directory pairs Zara’s thin uppercase introduction with compact navigation, a fine selection line and a pale, tightly set footer.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  ink: '#000000'
  text-secondary: '#00000099'
  canvas: '#ffffff'
  line: '#999999'
  surface: '#fafafa'
  hover: '#757575'
typography:
  heading:
    fontFamily: abc_monument_grotesk_Lt
    fontSize: 32px
    fontWeight: 100
    lineHeight: 42px
  lead:
    fontFamily: abc_monument_grotesk_Lt
    fontSize: 24px
    fontWeight: 100
    lineHeight: 30px
  body:
    fontFamily: abc_monument_grotesk_Lt
    fontSize: 20px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.8px
  nav:
    fontFamily: abc_monument_grotesk_Rg
    fontSize: 12px
    fontWeight: 450
    lineHeight: 16px
    letterSpacing: 0.48px
  tab:
    fontFamily: abc_monument_grotesk_Rg
    fontSize: 12px
    fontWeight: 450
    lineHeight: 16px
    letterSpacing: 0.48px
  button:
    fontFamily: abc_monument_grotesk_Rg
    fontSize: 10px
    fontWeight: 400
    lineHeight: 12px
  footer-title:
    fontFamily: abc_monument_grotesk_Md
    fontSize: 10px
    fontWeight: 500
    lineHeight: 12px
    letterSpacing: 0.8px
  footer:
    fontFamily: abc_monument_grotesk_Rg
    fontSize: 10px
    fontWeight: 400
    lineHeight: 14.4px
    letterSpacing: 0.8px
  language:
    fontFamily: abc_monument_grotesk_Rg
    fontSize: 12px
    fontWeight: 450
    lineHeight: 16px
    letterSpacing: 0.48px
  heading-phone:
    fontFamily: abc_monument_grotesk_Lt
    fontSize: 24px
    fontWeight: 100
    lineHeight: 33.22px
  menu-phone:
    fontFamily: abc_monument_grotesk_Lt
    fontSize: 18px
    fontWeight: 100
    lineHeight: 24px
    letterSpacing: 0.72px
rounded:
  square: 0px
spacing:
  mast: 8px
  link: 12px
  vertical: 16px
  tab-end: 19px
  tab-start: 20px
  footer-end: 24px
  footer-start: 56px
components:
  masthead:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 8px 0px
    height: 56px
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.tab}'
    rounded: '{rounded.square}'
    padding: 20px 12px 19px
    height: 56px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.tab}'
    rounded: '{rounded.square}'
    padding: 20px 12px 19px
    height: 56px
  nav-active:
    textColor: '{colors.ink}'
    typography: '{typography.tab}'
    rounded: '{rounded.square}'
    padding: 20px 12px 19px
    height: 56px
  group-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 16px 12px
    height: 48px
  current-group:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 16px 12px
    height: 48px
  language:
    textColor: '{colors.ink}'
    typography: '{typography.language}'
    rounded: '{rounded.square}'
  button-primary:
    textColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.square}'
    height: 40px
  button-primary-hover:
    textColor: '{colors.hover}'
    typography: '{typography.button}'
    rounded: '{rounded.square}'
    height: 40px
  statement:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
    rounded: '{rounded.square}'
  statement-mobile:
    textColor: '{colors.ink}'
    typography: '{typography.heading-phone}'
    rounded: '{rounded.square}'
  paragraph:
    textColor: '{colors.ink}'
    typography: '{typography.lead}'
    rounded: '{rounded.square}'
  footer:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 56px 0px 24px
  footer-title:
    textColor: '{colors.ink}'
    typography: '{typography.footer-title}'
    rounded: '{rounded.square}'
  footer-link:
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    rounded: '{rounded.square}'
  menu-row:
    typography: '{typography.menu-phone}'
    textColor: '{colors.ink}'
    height: 24px
    padding: 0px
---

## Overview

This is the Zara entry within the Inditex Brands directory and its companion profile shell. Two navigation rows separate company areas from the individual labels. The profile alternates a large media area with light, widely set copy.

## Colors

### Foundations

- **Primary** (`{colors.primary}` — #000000): Button primary.
- **On primary** (`{colors.on-primary}` — #ffffff): Text on a filled action.
- **Ink** (`{colors.ink}` — #000000): Masthead, nav link hover, nav active, current group, language, statement, statement mobile, paragraph, footer, footer title, footer link.
- **Text secondary** (`{colors.text-secondary}` — #00000099): Nav link, group link.
- **Canvas** (`{colors.canvas}` — #ffffff): Masthead.
- **Line** (`{colors.line}` — #999999): Dividing rule or control edge.

### Details and states

- **Surface** (`{colors.surface}` — #fafafa): Footer.
- **Hover** (`{colors.hover}` — #757575): Button primary hover.

## Typography

The light cut of ABC Monument Grotesk sets the statement and paragraph at a declared weight of 100. The regular cut uses 450 for brand tabs and 400 for small outbound text. The brand names carry 0.48px tracking.

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| `{typography.heading}` | abc_monument_grotesk_Lt | 32px | 100 | 42px | normal |
| `{typography.lead}` | abc_monument_grotesk_Lt | 24px | 100 | 30px | normal |
| `{typography.body}` | abc_monument_grotesk_Lt | 20px | 400 | 24px | 0.8px |
| `{typography.nav}` | abc_monument_grotesk_Rg | 12px | 450 | 16px | 0.48px |
| `{typography.tab}` | abc_monument_grotesk_Rg | 12px | 450 | 16px | 0.48px |
| `{typography.button}` | abc_monument_grotesk_Rg | 10px | 400 | 12px | normal |
| `{typography.footer-title}` | abc_monument_grotesk_Md | 10px | 500 | 12px | 0.8px |
| `{typography.footer}` | abc_monument_grotesk_Rg | 10px | 400 | 14.4px | 0.8px |
| `{typography.language}` | abc_monument_grotesk_Rg | 12px | 450 | 16px | 0.48px |
| `{typography.heading-phone}` | abc_monument_grotesk_Lt | 24px | 100 | 33.22px | normal |

## Layout

A 56px white header sits above a 57px brand strip. The strip uses 56px links with 12px horizontal padding and a fine bottom edge. At 1440px the Zara statement spans 992px. The footer uses 56px above its content and 24px below it.

### Spacing

`{spacing.mast}` 8px · `{spacing.link}` 12px · `{spacing.vertical}` 16px · `{spacing.tab-end}` 19px · `{spacing.tab-start}` 20px · `{spacing.footer-end}` 24px · `{spacing.footer-start}` 56px

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Brand rail | 1px solid #999999 | Separates the horizontal directory |
| Selected link | 1px solid #000000 | Marks the current label |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.square}` | 0px | masthead, nav link, nav link hover, nav active, group link, current group, language, button primary, button primary hover, statement, statement mobile, paragraph, footer, footer title, footer link |

## Components

Use a fine black underline for the selected brand. Inactive names use translucent black. The uppercase statement is the largest text, followed by a lighter mixed-case paragraph. The outbound action is a small text link with a 40px box.

| Component | Construction |
|---|---|
| `{components.masthead}` | 56px high, inset 8px 0px, edge 1px solid #999999 |
| `{components.nav-link}` | 56px high, `{typography.tab}`, inset 20px 12px 19px, edge 1px solid #ffffff, transition 0.5s |
| `{components.nav-link-hover}` | 56px high, `{typography.tab}`, inset 20px 12px 19px, edge 1px solid #ffffff, transition 0.5s |
| `{components.nav-active}` | 56px high, `{typography.tab}`, inset 20px 12px 19px, edge 1px solid #000000, transition 0.5s |
| `{components.group-link}` | 48px high, `{typography.nav}`, inset 16px 12px, transition 0.15s |
| `{components.current-group}` | 48px high, `{typography.nav}`, inset 16px 12px, transition 0.15s |
| `{components.language}` | `{typography.language}`, transition 0.3s |
| `{components.button-primary}` | 40px high, `{typography.button}`, transition 0.3s |
| `{components.button-primary-hover}` | 40px high, `{typography.button}`, transition 0.3s |
| `{components.statement}` | `{typography.heading}` |
| `{components.statement-mobile}` | `{typography.heading-phone}` |
| `{components.paragraph}` | `{typography.lead}` |
| `{components.footer}` | inset 56px 0px 24px |
| `{components.footer-title}` | `{typography.footer-title}` |
| `{components.footer-link}` | `{typography.footer}`, transition 0.3s |

### Open navigation

The desktop Brands control opens a white panel with 20px padding. The phone menu uses a translucent white layer behind a solid panel. Its primary entries use the light face at 18px with 24px line height and 0.72px tracking. Subentries start 16px farther in.

### Interaction states

An inactive brand link darkens to solid black on hover and press. Its transition lasts 0.5s. The outbound link fades to gray over 0.3s. Keyboard focus showed a 1px automatic outline at a 1px offset on both links.

## Do's and Don'ts

- Keep the selected label aligned with its bottom rule.
- Leave space around the thin statement and use the full phone column.
- Avoid adding card shadows or rounded backgrounds to the directory.

## Responsive Behavior

| Viewport | Layout |
|---|---|
| 1440px | 56px masthead and a 57px label strip. Statement width 992px with 32px type. |
| 768px | 82px menu header. Brand links keep their 56px boxes in a single row. |
| 390px | 82px menu header. Statement width 358px with 24px type. Footer links occupy narrow columns. |

## Iteration Guide

Check the statement at 992px and 358px wide. Verify that changing labels only shifts the selection rule, keeping every link on the same baseline.

## Known Gaps

- The Zara shopping site denied access. Product grids, filters, basket and checkout are outside this entry. The separate Zara profile did not display its main media during capture, so the editorial type and media geometry come from the Brands directory.
- The table describes viewport samples. Intermediate widths can vary. The device color preference check did not establish an alternate palette for this layout.
- State examples describe visual CSS responses. Disabled controls and post-submit behavior are undocumented where unavailable.
