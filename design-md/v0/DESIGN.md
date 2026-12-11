---
version: "1"
name: v0
description: A centered prompt gives way to a gallery of templates and a ruled plan comparison.
colors:
  primary: "#171717"  # Header and plan actions
  on-primary: "#ffffff"  # Action text
  canvas: "#fafafa"  # Page background
  ink: "#171717"  # Headings and input
  text-secondary: "#4d4d4d"  # Navigation and units
  line: "#ebebeb"  # Plan separators
  surface: "#ffffff"  # Prompt and suggestions
  raised: "#ffffff"  # Secondary actions and featured tier
  edge: "#e4e4e7"  # Secondary stroke
  field: "#c9c9c9"  # Composer outline and inactive icon
  subtle: "#f2f2f2"  # Inactive send and secondary hover
  hairline: "#00000014"  # Gallery ring and feature divider
  previous: "#8f8f8f"  # Superseded amount
  dark-primary: "#ededed"  # Inverted action
  dark-label: "#0a0a0a"  # Inverted action text
  dark-canvas: "#000000"  # Page in dark mode
  dark-ink: "#ededed"  # Headings in dark mode
  dark-muted: "#a1a1a1"  # Navigation in dark mode
  dark-line: "#1f1f1f"  # Plan separators in dark mode
  dark-surface: "#121212"  # Prompt in dark mode
  dark-raised: "#0a0a0a"  # Featured tier in dark mode
  dark-edge: "#27272a"  # Secondary stroke in dark mode
  dark-field: "#454545"  # Prompt outline in dark mode
  dark-subtle: "#1a1a1a"  # Inactive send in dark mode
  dark-hairline: "#ffffff24"  # Gallery ring in dark mode
typography:
  display:
    fontFamily: GeistSans
    fontSize: 64px
    fontWeight: 450
    lineHeight: 64px
    letterSpacing: -3.84px
  display-phone:
    fontFamily: GeistSans
    fontSize: 40px
    fontWeight: 450
    lineHeight: 48px
    letterSpacing: -2.4px
  amount:
    fontFamily: GeistSans
    fontSize: 56px
    fontWeight: 450
    lineHeight: 56px
    letterSpacing: -3.36px
  amount-phone:
    fontFamily: GeistSans
    fontSize: 32px
    fontWeight: 450
    lineHeight: 40px
    letterSpacing: -1.28px
  heading:
    fontFamily: GeistSans
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -1.28px
  section:
    fontFamily: GeistSans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.96px
  body:
    fontFamily: GeistSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  previous:
    fontFamily: GeistSans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 20px
  nav:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  action:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  label:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  model:
    fontFamily: GeistSans
    fontSize: 13px
    fontWeight: 500
    lineHeight: 17.3333px
  caption:
    fontFamily: GeistSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  detail:
    fontFamily: GeistSans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 13px
  badge:
    fontFamily: GeistSans
    fontSize: 11px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.2px
rounded:
  frame: 2px
  control: 6px
  thumbnail: 8px
  composer: 12px
spacing:
  icon: 4px
  step: 8px
  inset: 12px
  action: 16px
  cell: 20px
  gap: 24px
  plan: 32px
  header: 64px
components:
  nav-link:
    textColor: "{colors.text-secondary}"
    typography: "{typography.nav}"
    rounded: "{rounded.control}"
    padding: 6px 12px
    height: 32px
  nav-link-hover:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.control}"
    padding: 6px 12px
    height: 32px
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.action}"
    rounded: "{rounded.control}"
    padding: 0px 12px
    height: 32px
  button-primary-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.text-secondary}"
    typography: "{typography.action}"
    rounded: "{rounded.control}"
    padding: 0px 12px
    height: 32px
  button-secondary:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.raised}"
    typography: "{typography.action}"
    rounded: "{rounded.control}"
    padding: 0px 12px
    height: 32px
  composer:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.body}"
    rounded: "{rounded.composer}"
    padding: 12px
  model:
    textColor: "{colors.text-secondary}"
    typography: "{typography.model}"
    rounded: "{rounded.control}"
    padding: 0px 4px 0px 8px
    height: 28px
  send-disabled:
    textColor: "{colors.field}"
    backgroundColor: "{colors.subtle}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: 0px
    height: 28px
    width: 28px
  suggestion:
    textColor: "{colors.text-secondary}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.label}"
    padding: 0px 12px
    height: 32px
  plan:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: 32px
  plan-phone:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: 24px
  badge:
    textColor: "{colors.ink}"
    typography: "{typography.badge}"
    padding: 2px 8px
    height: 20px
  plan-action:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.label}"
    padding: 0px 16px
    height: 40px
  plan-secondary:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.raised}"
    typography: "{typography.label}"
    padding: 0px 16px
    height: 40px
  rate:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    padding: 20px 16px
  question:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    padding: 0px
---

## Overview

Start the home page with one question and a place to answer. Give the prompt a fixed maximum width, then widen the page for templates. On the enterprise page, move the headline left and finish with the two organization plans.

## Colors

### Page and controls

Lay `{colors.surface}` over `{colors.canvas}` and trace it with `{colors.field}`. Set ordinary links in `{colors.text-secondary}`, changing to `{colors.ink}` on hover. Pair `{colors.primary}` with `{colors.on-primary}`. Use `{colors.edge}` around secondary actions and `{colors.line}` between plans.

### Dark appearance

Use `{colors.dark-canvas}` under a `{colors.dark-surface}` composer. Keep the featured plan a step darker at `{colors.dark-raised}`. Match the lighter action to `{colors.dark-primary}` with `{colors.dark-label}` text. Thin translucent strokes switch from black to white.

## Typography

Geist Sans sets the interface. Use `{typography.heading}` at 32/40 and weight 600 for both the question and template title. Step down to `{typography.section}` at 24/32 for the gallery. Keep template names at 14/14 and counters at 13/13. Pricing shifts to weight 450 for the 64/64 headline and 56/56 figures. Keep the billing unit at 16/24 in secondary text.

## Layout

The 64px header spans the page. At 1440px, center a 690px prompt over a 1216px gallery with 24px gutters. The detail page uses 40px side margins and pairs a 1004px description with a 320px sidebar. End with grouped product, company, resource and social links.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Page | Flat | Header and plan grid |
| Thumbnail | 0 0 0 1px rgba(0,0,0,.08) | Light gallery image edge |
| Focus | 1px separation and 3px outer ring | Primary action |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.frame}` | 2px | Plan group |
| `{rounded.control}` | 6px | Header and toolbar |
| `{rounded.thumbnail}` | 8px | Gallery images |
| `{rounded.composer}` | 12px | Prompt box |

Fully round the ends of the 32px suggestions and 40px plan actions. Keep the interior plan corners square so adjacent columns share one rule.

## Components

### Header and actions

Use `{components.nav-link}` with 6px by 12px padding. The hover and pressed states keep the background clear. `{components.button-primary}` changes fill and border to the secondary text tone over 150ms with cubic-bezier(.4,0,.2,1). Keyboard focus places a blue ring outside a thin white gap in light mode.

### Prompt and gallery

Inset `{components.composer}` by 12px on all sides. The empty state is 109px tall. At 390px, hide the model name and keep its icon and chevron. Put the 28px model selector and `{components.send-disabled}` on the bottom row. Hover adds a translucent fill to the model name. Arrange suggestions below the box. Crop gallery images to 16:9 and place usage counts below the title.

### Pricing

Use four contiguous columns inside a single frame with 32px outer page margins. Place the 14/20 medium plan name above the amount. On the featured tier use `{colors.raised}`, a small 11/20 badge and `{components.plan-action}`. Set a replaced amount in `{colors.previous}` at 18/20 with a strike. Stack the old amount above the monthly unit, 10px from the figure. Separate features with `{colors.hairline}`, leave 24px above the list and set the copy at 14/20 regular. Align the 40px actions at the foot of each column. The secondary hover uses `{colors.subtle}`.

Follow with a model table. Group the name and explanation at left, then align input, cache write, cache read and output amounts to the right. Use 16px header padding and `{components.rate}` with 20px vertical padding. Number the FAQ rows and place the disclosure indicator at the far edge.

## Do's and Don'ts

- Do keep the first prompt narrower than the gallery.
- Do align price units separately from the larger amount.
- Don't float plan panels apart or give each its own rounded corners.
- Don't use the disabled send color for readable instructions.

## Responsive Behavior

| Width | Prompt and gallery | Pricing |
|---|---|---|
| 1440px | Full links, 690px prompt, three columns | Four columns with 32px insets |
| 768px | Menu, 690px prompt, two columns | Two columns, 24px insets, 32/40 amounts |
| 390px | 24/32 question, 366px prompt, one column | Single stack, 24px insets, 32/40 amounts |

The header shows links at 900px and a menu at 800px. Keep the 32px pricing margins on phones. The table extends beyond the first visible columns, so provide horizontal scrolling.

## Iteration Guide

1. Check the prompt width before adjusting the outer gallery.
2. Test a long plan feature beside a short list. Keep both actions aligned.
3. Check the featured column against the composer in both appearances.

## Known Gaps

The public comparison shows monthly units without a billing switch. Annual selection, signed-in projects, paid usage, checkout and post-purchase feedback remain outside this guide. The compact navigation threshold falls between the sampled 800px and 900px widths.
