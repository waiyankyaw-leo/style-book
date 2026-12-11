---
version: "1"
name: Spline
description: A centered headline and two pill actions lead into a dark editor. Quiet gray labels leave the strongest
  color to the scene itself.
colors:
  canvas: '#000000'
  ink: '#eeeeee'
  primary: '#eeeeee'
  on-primary: '#000000'
  text-secondary: '#8a8a8a'
  line: '#2e2e2e'
  surface: '#1d1d1d'
  stage: '#111111'
  plan: '#101010'
  divider: '#1e1e1e'
  hover: '#ffffff'
  title: '#ffffffe6'
  tool: '#fffffff2'
  selected: '#ffffff1a'
  focus: '#8eb2f2'
typography:
  display:
    fontFamily: Geist
    fontSize: 72px
    fontWeight: 450
    lineHeight: 79.92px
    letterSpacing: -4.32px
  display-phone:
    fontFamily: Geist
    fontSize: 36px
    fontWeight: 450
    lineHeight: 44px
    letterSpacing: -2.16px
  product:
    fontFamily: Geist
    fontSize: 64px
    fontWeight: 450
    lineHeight: 72px
    letterSpacing: -3.84px
  product-phone:
    fontFamily: Geist
    fontSize: 48px
    fontWeight: 450
    lineHeight: 58px
    letterSpacing: -2.88px
  section:
    fontFamily: Geist
    fontSize: 56px
    fontWeight: 450
    lineHeight: 64px
    letterSpacing: -3.36px
  section-phone:
    fontFamily: Geist
    fontSize: 32px
    fontWeight: 450
    lineHeight: 40px
    letterSpacing: -1.6px
  lead:
    fontFamily: Geist
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  plan:
    fontFamily: Geist
    fontSize: 24px
    fontWeight: 450
    lineHeight: 30px
    letterSpacing: -1.2px
  amount:
    fontFamily: Geist
    fontSize: 48px
    fontWeight: 400
    lineHeight: 52px
    letterSpacing: -2.4px
  previous:
    fontFamily: Geist
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27.9px
  unit:
    fontFamily: Geist
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20.15px
  note:
    fontFamily: Geist
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  body:
    fontFamily: Geist
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  action:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21.7px
  button:
    fontFamily: Geist
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24.8px
  period:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  feature:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  category:
    fontFamily: Geist Mono
    fontSize: 11px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.44px
  field:
    fontFamily: Geist
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  file:
    fontFamily: Spline Sans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
  tool:
    fontFamily: Spline Sans
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16px
rounded:
  pill: 999px
  link: 8px
  frame: 14px
  stage: 12px
  tab: 6px
  matrix: 16px
  field: 10px
spacing:
  nav: 4px
  inline: 8px
  action: 10px
  toolbar: 16px
  inset: 20px
  heading: 24px
  plan-top: 28px
  plan-bottom: 32px
  intro: 100px
components:
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.link}'
    padding: 0px 10px
    height: 32px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.link}'
    padding: 0px 10px
    height: 32px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 34px
  button-primary-hover:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hover}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 34px
  hero-action:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  secondary-hover:
    typography: '{typography.action}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 34px
  headline:
    typography: '{typography.display}'
    textColor: '{colors.title}'
  product-title:
    typography: '{typography.product}'
    textColor: '{colors.title}'
  editor:
    typography: '{typography.tool}'
    textColor: '{colors.tool}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.frame}'
  filename:
    typography: '{typography.file}'
    textColor: '{colors.tool}'
  viewport:
    backgroundColor: '{colors.stage}'
    rounded: '{rounded.stage}'
  mode:
    typography: '{typography.tool}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.tab}'
    padding: 0px 10px
    height: 28px
  focus-ring:
    backgroundColor: '{colors.focus}'
  outline:
    backgroundColor: '{colors.line}'
  period:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 4px
  monthly:
    typography: '{typography.period}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 36px
  yearly:
    typography: '{typography.period}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 36px
  comparison:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.matrix}'
  separator:
    backgroundColor: '{colors.divider}'
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    padding: 28px 20px 32px
  featured:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    padding: 28px 20px 32px
  tier:
    typography: '{typography.plan}'
    textColor: '{colors.title}'
  old-price:
    typography: '{typography.previous}'
    textColor: '{colors.text-secondary}'
  unit:
    typography: '{typography.unit}'
    textColor: '{colors.text-secondary}'
  note:
    typography: '{typography.note}'
    textColor: '{colors.text-secondary}'
  credits:
    typography: '{typography.field}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.field}'
    padding: 0px 32px 0px 12px
    height: 40px
  category:
    typography: '{typography.category}'
    textColor: '{colors.text-secondary}'
---

## Overview

Spline centers two lines of display type over a spacious black field. Gray words recede against the white phrase. Below, the composition becomes a working surface with a left rail and a large stage. Pricing and the 3D editor introduction align to the left instead.

## Colors

### Stage and tools

Start with `{colors.canvas}`. Set the editor in `{colors.surface}` and its viewport in `{colors.stage}`. Use `{colors.tool}` over the active tab tint `{colors.selected}`. The focus outline uses `{colors.focus}`.

### Type and actions

Headlines use translucent `{colors.title}`. Use `{colors.ink}` for menu emphasis and `{colors.text-secondary}` for supporting copy. A solid action pairs `{colors.primary}` with `{colors.on-primary}`, brightening to `{colors.hover}`.

### Comparison

Use `{colors.divider}` between plans and the slightly lighter `{colors.line}` around controls. Raise the second column with `{colors.plan}`.

## Typography

Geist at weight 450 sets the headline and tier names. The large amount drops to 400. The editor switches to Spline Sans. Geist Mono separates compact uppercase feature categories from their lists.

### Hierarchy

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| display | Geist | 72px | 450 | 79.92px | -4.32px |
| display-phone | Geist | 36px | 450 | 44px | -2.16px |
| product | Geist | 64px | 450 | 72px | -3.84px |
| product-phone | Geist | 48px | 450 | 58px | -2.88px |
| section | Geist | 56px | 450 | 64px | -3.36px |
| section-phone | Geist | 32px | 450 | 40px | -1.6px |
| lead | Geist | 18px | 400 | 28px | normal |
| plan | Geist | 24px | 450 | 30px | -1.2px |
| amount | Geist | 48px | 400 | 52px | -2.4px |
| previous | Geist | 18px | 400 | 27.9px | normal |
| unit | Geist | 13px | 400 | 20.15px | normal |
| note | Geist | 12px | 400 | 18px | normal |
| body | Geist | 16px | 400 | 24px | normal |
| nav | Geist | 14px | 400 | 20px | normal |
| action | Geist | 14px | 500 | 21.7px | normal |
| button | Geist | 16px | 500 | 24.8px | normal |
| period | Geist | 14px | 500 | 14px | normal |
| feature | Geist | 14px | 400 | 20px | normal |
| category | Geist Mono | 11px | 400 | 16px | 0.44px |
| field | Geist | 13px | 400 | 18px | normal |
| file | Spline Sans | 12px | 600 | 16px | normal |
| tool | Spline Sans | 11px | 500 | 16px | normal |

## Layout

Center the 1320px content region with 60px margins at 1440px. The homepage headline occupies roughly 645px. Leave 24px before the supporting sentence and 40px before the actions. In the editor example, a 300px sidebar sits beside a 56px toolbar and recessed viewport.

### Product and pricing

The 3D editor page starts its 1040px title at x60 and y223. Position the 615px description opposite the actions. Pricing uses the same heading scale, then pairs a 594px description with a right-aligned billing control. Leave 72px before the comparison.

### Spacing

| Token | Distance |
|---|---|
| nav | 4px |
| inline | 8px |
| action | 10px |
| toolbar | 16px |
| inset | 20px |
| heading | 24px |
| plan-top | 28px |
| plan-bottom | 32px |
| intro | 100px |

## Elevation & Depth

The toolbar, viewport and pricing columns use flat fills and hairlines. The 1px editor edge is lighter than the pricing dividers. Keep the strongest highlights inside the scene.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.tab}` | 6px | Selected editing mode |
| `{rounded.link}` | 8px | Navigation |
| `{rounded.field}` | 10px | Credit selection |
| `{rounded.stage}` | 12px | Inner viewport |
| `{rounded.frame}` | 14px | Editor frame |
| `{rounded.matrix}` | 16px | Plan group |
| `{rounded.pill}` | 999px | Actions and billing |

## Components

### Navigation

The header occupies 65px. Center 32px links with 10px side padding beside 34px account actions with 14px side padding. Links shift from gray to near-white. The secondary outline changes from #2e2e2e to #8a8a8a. Keyboard focus uses a 1px blue line.

### Workspace

The primary and secondary hero actions stand 44px tall with 20px side padding. Keep 10px between them. The editor uses a 28px mode control with 10px side padding inside a 56px toolbar.

### Pricing

Wrap the 36px billing choices in 4px padding and a 1px outline. Use four equal columns with 28px top, 20px side and 32px bottom padding. Follow the name with the amount, a smaller struck price, unit and annual note. Set the credit field to 40px with a 12px left inset and 32px on the right. Use a dashed edge for custom credits. Leave 12px before the 44px action. Separate the feature rows by 10px.

### Interaction states

The Pricing link brightens from #8a8a8a to #eeeeee on hover and remains bright while pressed. Releasing away cancels the action. Keyboard focus draws a 1px #8eb2f2 outline with a 3px gap. At 360px the round menu trigger measures 34px across. Escape leaves the menu open. The close control remains visible.

The inactive Monthly label brightens on hover and press. Releasing outside leaves Yearly selected. Space on Monthly moves the #eeeeee fill and black label to that option. Space on Yearly restores the initial selection.

## Do's and Don'ts

- Keep the pale action in the highlighted column.
- Let the editor art supply color and depth.
- Avoid separate floating panels for the four tiers.

## Responsive Behavior

### Breakpoints

| Width | Home | Product and pricing |
|---|---|---|
| 1440px | 72px type and full menu | 64px title and four columns |
| 768px | 36px type and compact menu | 48px title and two columns in 707px |
| 390px | 36px type with a two-line description | 48px title and one column in 350px |

### Layout transitions

The navigation and pricing grid switch together between 1081px and 1080px, moving from four plans to two. The home title follows 5% of viewport width at 1080px and 1280px. At 821px it measures 52px with 57.72px leading. At 820px it drops to 36px with 44px leading. Pricing drops from two columns at 641px to one at 640px. With the original labels, the two hero actions fit at 439px and stack at 438px.

## Iteration Guide

Check the two-tone heading at both type sizes. Fit the longest credit label before adjusting column widths. Keep the list legible against the selected column and compare the gray navigation text with the hover state.

## Known Gaps

The public pages retain the black palette under both system preferences. Account settings, the live editor, scene controls and subscription changes are outside this guide. The scenes, allowances and prices are illustrative. Intermediate layout thresholds can vary.
