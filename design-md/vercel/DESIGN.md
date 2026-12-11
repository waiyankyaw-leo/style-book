---
version: "1"
name: Vercel
description: Vercel’s home, Pricing and Templates pages set large, tightly spaced type against nearly neutral backgrounds.
colors:
  primary: '#171717'
  on-primary: '#ffffff'
  canvas: '#fafafa'
  ink: '#171717'
  text-secondary: '#4d4d4d'
  line: '#ebebeb'
  surface: '#ffffff'
  primary-hover: '#383838'
  secondary-hover: '#f2f2f2'
  focus: '#0072f5'
  accent: '#0068d6'
  rule: '#00000014'
  primary-dark: '#ededed'
  on-primary-dark: '#0a0a0a'
  canvas-dark: '#000000'
  ink-dark: '#ededed'
  text-secondary-dark: '#a1a1a1'
  line-dark: '#2e2e2e'
  surface-dark: '#0a0a0a'
  primary-hover-dark: '#cccccc'
  secondary-hover-dark: '#1f1f1f'
  focus-dark: '#52a8ff'
  accent-dark: '#52a8ff'
  rule-dark: '#ffffff24'
typography:
  heading:
    fontFamily: GeistSans
    fontSize: 64px
    fontWeight: 400
    lineHeight: 64px
    letterSpacing: -3.84px
  heading-mobile:
    fontFamily: GeistSans
    fontSize: 48px
    fontWeight: 400
    lineHeight: 56px
    letterSpacing: -2.88px
  section:
    fontFamily: GeistSans
    fontSize: 56px
    fontWeight: 450
    lineHeight: 56px
    letterSpacing: -3.36px
  section-mobile:
    fontFamily: GeistSans
    fontSize: 32px
    fontWeight: 450
    lineHeight: 40px
    letterSpacing: -1.6px
  statement:
    fontFamily: GeistSans
    fontSize: 24px
    fontWeight: 450
    lineHeight: 32px
    letterSpacing: -0.96px
  body:
    fontFamily: GeistSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  button:
    fontFamily: GeistSans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  compact:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  announcement:
    fontFamily: GeistSans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 24px
  index:
    fontFamily: GeistSans
    fontSize: 16px
    fontWeight: 450
    lineHeight: 24px
    letterSpacing: -0.32px
  plan:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  price:
    fontFamily: GeistSans
    fontSize: 56px
    fontWeight: 450
    lineHeight: 56px
    letterSpacing: -3.36px
  templates:
    fontFamily: GeistSans
    fontSize: 48px
    fontWeight: 450
    lineHeight: 56px
    letterSpacing: -2.88px
  card-title:
    fontFamily: GeistSans
    fontSize: 20px
    fontWeight: 450
    lineHeight: 26px
    letterSpacing: -0.4px
  caption:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  footer:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  menu:
    fontFamily: GeistSans
    fontSize: 22px
    fontWeight: 400
    lineHeight: 33px
  technical:
    fontFamily: Geist Mono
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
rounded:
  card: 2px
  compact: 6px
  menu: 8px
  pill: 33554400px
spacing:
  icon: 3px
  label: 6px
  utility: 8px
  button: 12px
  gutter: 24px
  title: 32px
  footer: 40px
components:
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    padding: 6px 12px
    height: 32px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 6px 12px
    height: 32px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 40px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 40px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 40px
  button-secondary-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 40px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.compact}'
    padding: 0px 6px
    height: 32px
  button-report:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    padding: 0px 8px
    height: 32px
  announcement:
    textColor: '{colors.accent}'
    typography: '{typography.announcement}'
    rounded: '{rounded.pill}'
    padding: 2px 10px
    height: 24px
  menu-row:
    textColor: '{colors.text-secondary}'
    typography: '{typography.menu}'
    padding: 0px 12px
    height: 44px
  template:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.card}'
    padding: 0px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    padding: 32px
  plan-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  footer-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    padding: 2px
    height: 24px
---

## Overview

Vercel’s home, Pricing and Templates pages set large, tightly spaced type against nearly neutral backgrounds. The home page balances a short headline and quick index around a central illustration. Pricing uses connected columns and Templates separates independent examples with generous gutters.

## Colors

### Page and controls

Use `{colors.canvas}` under `{colors.surface}`. The `{colors.line}` edge gives the light button definition. The plan comparison uses `{colors.rule}`. Set `{colors.ink}` for titles and `{colors.text-secondary}` for explanations. Pair `{colors.primary}` with `{colors.on-primary}`. A small `{colors.accent}` label introduces a report.

### Dark theme

Use `{colors.canvas-dark}` under `{colors.surface-dark}`. Switch the heading to `{colors.ink-dark}` and descriptions to `{colors.text-secondary-dark}`. Pair `{colors.primary-dark}` with `{colors.on-primary-dark}`. Keep `{colors.line-dark}` for the secondary action and `{colors.rule-dark}` for comparison borders. The report accent shifts to `{colors.accent-dark}`.

## Typography

GeistSans uses regular weight and six percent negative tracking for the home headline. Section headings move to 450 and actions to 500. Set explanatory paragraphs in regular 16px and reserve Geist Mono for technical details in the illustration.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 64px | 400 | 64px | -3.84px |
| `{typography.heading-mobile}` | 48px | 400 | 56px | -2.88px |
| `{typography.section}` | 56px | 450 | 56px | -3.36px |
| `{typography.section-mobile}` | 32px | 450 | 40px | -1.6px |
| `{typography.statement}` | 24px | 450 | 32px | -0.96px |
| `{typography.body}` | 16px | 400 | 24px | normal |
| `{typography.nav}` | 14px | 400 | 20px | normal |
| `{typography.button}` | 16px | 500 | 24px | normal |
| `{typography.compact}` | 14px | 500 | 21px | normal |
| `{typography.announcement}` | 12px | 500 | 24px | normal |
| `{typography.index}` | 16px | 450 | 24px | -0.32px |
| `{typography.plan}` | 14px | 500 | 20px | normal |
| `{typography.price}` | 56px | 450 | 56px | -3.36px |
| `{typography.templates}` | 48px | 450 | 56px | -2.88px |
| `{typography.card-title}` | 20px | 450 | 26px | -0.4px |
| `{typography.caption}` | 14px | 400 | 20px | normal |
| `{typography.footer}` | 14px | 400 | 20px | normal |
| `{typography.menu}` | 22px | 400 | 33px | normal |
| `{typography.technical}` | 16px | 400 | 20px | normal |

## Layout

A sticky 64px header runs edge to edge. A centered announcement follows. At 1440px the hero copy occupies a 444px block starting 24px from the left, with a 32px gap before the actions. A 364px index sits 24px from the opposite edge. Leave the center open for the illustration.

Below the hero, alternate the alignment of large section titles. Use a narrower supporting column for a 24px customer statement and a list of related features. The footer begins with 40px top padding and preserves 24px side gutters.

## Elevation & Depth

A 1px spread shadow defines the edge of the white secondary action. Its dark counterpart uses the same geometry. Use solid rules around the connected price columns. Keep the flat template previews distinct through the change of surface.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.card}` | 2px | Template cards and plan grid |
| `{rounded.compact}` | 6px | Header account controls |
| `{rounded.menu}` | 8px | Phone menu action |
| `{rounded.pill}` | 33554400px | Hero, report and plan actions |

## Components

### Navigation and states

Use `{components.nav-link}` with 12px side padding. Hover switches its label to `{components.nav-link-hover}`. Keyboard focus on the label adds a 2px surface ring and a second ring extending to 4px in `{colors.focus}` or `{colors.focus-dark}`. The header uses `{components.button-compact}`. The announcement uses `{components.button-report}`.

Give `{components.button-primary}` and `{components.button-secondary}` a 12px outer inset plus 6px on each side of the inner label. Separate them by 12px. Hover changes the fills to `{colors.primary-hover}` and `{colors.secondary-hover}` over 150ms with cubic-bezier(0.4, 0, 0.2, 1). In dark mode use `{colors.primary-hover-dark}` and `{colors.secondary-hover-dark}`.

### Pricing and Templates

A 1392px comparison holds three plan columns. The middle `{components.plan}` has 32px padding, a 56px amount and a 36px `{components.plan-action}`. Templates uses three 448px `{components.template}` cards with 24px gutters. Reserve 235px for the image, 24px to the heading and 12px before the description.

### Footer

Place `{components.footer-link}` rows under medium 14px labels. The 72px theme field contains three 24px choices for System, Light and Dark. System follows the device preference. Explicit choices change the canvas and controls together.

## Do's and Don'ts

- Keep the hero index separate from the announcement.
- Use the 6px inner label padding when sizing action text.
- Avoid carrying the rounded action shape into the gallery.

## Responsive Behavior

| Width | Navigation | Home title | Hero actions | Footer tracks |
|---|---|---|---|---|
| 1440px | Full | 64px | Left aligned | 12 |
| 768px | Menu | 48px | Centered pair | 6 |
| 390px | Menu | 48px | Stacked | 4 |

Desktop categories appear at 880px. The open phone menu uses 44px `{components.menu-row}` items with 22px labels. On phones the hero uses a short supporting line in place of the index. The actions span 342px. Pricing and Templates titles drop to 40px. Templates uses one column with 342px by 180px images.

## Iteration Guide

Switch themes with focus on a navigation label. Check both edges of the double ring, then reduce the viewport until each hero action spans a full line. Keep template gutters aligned with the title.

## Known Gaps

Coverage includes the public landing page, Pricing and Templates. The device and explicit theme choices were checked on the home page. The open phone menu was measured in light mode. Signed-in deployment flows, template filters, persisted theme choices and the animation timeline are outside this guide.
