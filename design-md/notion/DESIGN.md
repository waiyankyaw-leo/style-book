---
version: "1"
name: Notion
description: Notion pairs a centered headline with a working document in miniature.
colors:
  primary: "#000000"  # Main action
  on-primary: "#ffffff"  # Main action label
  canvas: "#ffffff"  # Page and toolbar
  ink: "#000000f2"  # Headlines and navigation
  text-secondary: "#0000008a"  # Feature descriptions and legal text
  line: "#f0efed"  # Document frame
  surface: "#f6f5f4"  # Announcement and secondary actions
  body: "#000000e5"  # Introductory copy
  hover: "#000000bf"  # Main action on hover
  pressed: "#000000e5"  # Main action while pressed
  soft-hover: "#dfdcd9"  # Secondary hover
  focus: "#78736f"  # Keyboard outline
  quiet-hover: "#0000001a"  # Header action on hover
  quiet: "#0000000d"  # Compact header action
  toolbar: "#f9f8f7"  # Document title bar
  document: "#2c2c2b"  # Document text
  violet: "#5c00a324"  # Audience label
  blue: "#006dd531"  # Audience label
  green: "#00602628"  # Audience label
  plan: "#f9f9f8"  # Featured plan group
  booking: "#0075de"  # Marketplace booking action
typography:
  menu-mobile:
    fontFamily: Die Grotesk
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
  heading:
    fontFamily: Die Grotesk
    fontSize: 80px
    fontWeight: 500
    lineHeight: 80px
  heading-tablet:
    fontFamily: Die Grotesk
    fontSize: 64px
    fontWeight: 500
    lineHeight: 64px
  heading-mobile:
    fontFamily: Die Grotesk
    fontSize: 40px
    fontWeight: 600
    lineHeight: 40px
  lead:
    fontFamily: Die Grotesk
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: Die Grotesk
    fontSize: 54px
    fontWeight: 500
    lineHeight: 56px
  body:
    fontFamily: Die Grotesk
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Die Grotesk
    fontSize: 14px
    fontWeight: 420
    lineHeight: 20px
  button:
    fontFamily: Die Grotesk
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  utility:
    fontFamily: Die Grotesk
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  document:
    fontFamily: system-ui
    fontSize: 40px
    fontWeight: 750
    lineHeight: 48px
  tag:
    fontFamily: system-ui
    fontSize: 14px
    fontWeight: 450
    lineHeight: 20px
  plan:
    fontFamily: Die Grotesk
    fontSize: 22px
    fontWeight: 700
    lineHeight: 28px
  plan-action:
    fontFamily: NotionInter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  marketplace:
    fontFamily: NotionInter
    fontSize: 42px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -1.5px
  footer:
    fontFamily: Die Grotesk
    fontSize: 14px
    fontWeight: 420
    lineHeight: 20px
rounded:
  tag: 4px
  utility: 8px
  story: 12px
  window: 16px
  pill: 9999.01px
spacing:
  tag: 4px
  controls: 8px
  icon: 12px
  edge: 16px
  gutter: 24px
  group: 32px
  footer: 40px
  opening: 80px
components:
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu-mobile}'
    rounded: '{rounded.utility}'
    padding: 2px 8px
    height: 44px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 2px 12px
    height: 32px
  nav-link-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 2px 12px
    height: 32px
  button-compact-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.quiet-hover}'
    typography: '{typography.utility}'
    rounded: '{rounded.pill}'
    padding: 3px 11px
    height: 32px
  button-compact:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.quiet}'
    typography: '{typography.utility}'
    rounded: '{rounded.pill}'
    padding: 3px 11px
    height: 32px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 6px 23px
    height: 44px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 6px 23px
    height: 44px
  button-primary-active:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 6px 23px
    height: 44px
  button-secondary:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 6px 23px
    height: 44px
  button-secondary-hover:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.soft-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 6px 23px
    height: 44px
  document:
    textColor: '{colors.document}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.document}'
    rounded: '{rounded.window}'
    padding: 0px
  tag:
    textColor: '{colors.document}'
    backgroundColor: '{colors.violet}'
    typography: '{typography.tag}'
    rounded: '{rounded.tag}'
    padding: 0px 4px
  plan:
    textColor: '{colors.body}'
    backgroundColor: '{colors.plan}'
    typography: '{typography.body}'
    rounded: '{rounded.story}'
    padding: 32px
  button-plan:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 4px 14px
    height: 36px
  button-book:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.booking}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.utility}'
    padding: 4px 14px
    height: 36px
  footer-link:
    textColor: '{colors.body}'
    typography: '{typography.footer}'
    rounded: '{rounded.utility}'
    padding: 3px 16px 3px 8px
---

## Overview

The home page asks the reader to understand one idea before it shows the interface. Center one title, a short explanation and two actions. Follow them with a wide document example. Pricing groups related choices together. The marketplace gives each template a smaller, independent frame.

## Colors

Use `{colors.canvas}` under `{colors.ink}` for the main reading surface. The introduction uses `{colors.body}`. Reserve `{colors.text-secondary}` for supporting passages on white. The announcement and quiet action share `{colors.surface}`.

Inside the example, put `{colors.document}` over white and use `{colors.toolbar}` behind the title strip. Apply `{colors.violet}`, `{colors.blue}` and `{colors.green}` behind short words. Keep `{colors.booking}` for the marketplace action.

## Typography

Die Grotesk carries the public headings and controls. The desktop `{typography.heading}` sets 80px type on an 80px line. Follow it with `{typography.lead}` at 18px on 28px. Use `{typography.section}` at 54px on 56px for the next feature.

A document changes voice. Its `{typography.document}` uses the system face at weight 750. Use `{typography.tag}` for the 14px labels within it. Pricing uses a bold `{typography.plan}` with a NotionInter action.

## Layout

At 1440px the 44px announcement sits above a sticky 64px header. Split navigation around the center. Place the first control 94px from the edge. Leave 80px below the header before the title and 32px between the introductory paragraph and actions.

The document spans 1037px. Later features return to the wider 1252px content area. The closing invitation repeats the opening action pair. End with a white footer padded 80px above and 24px below.

## Elevation & Depth

A single 1px `{colors.line}` edge holds the sample document. The customer examples use four shadows, with the broadest reaching 4px down and blurring over 18px at four percent black. Keep the white header flat at the top of the page.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.tag}` | 4px | Database labels |
| `{rounded.utility}` | 8px | Marketplace buttons |
| `{rounded.story}` | 12px | Customer examples and pricing groups |
| `{rounded.window}` | 16px | Document frame |
| `{rounded.pill}` | 9999.01px | Actions and navigation |

## Components

### Header and invitation

The 32px `{components.nav-link}` has a 12px horizontal inset. Hover fills `{components.nav-link-hover}` over 150ms with an ease out. The header action adds `{colors.quiet-hover}` under the pointer. The phone header keeps `{components.button-compact}` next to the menu.

Set `{components.button-primary}` beside `{components.button-secondary}` with an 8px gap. Both retain their 44px height. Over 200ms the main fill becomes `{colors.hover}`, then `{colors.pressed}` on press. The second action darkens to `{colors.soft-hover}`. Keyboard focus adds a solid 2px `{colors.focus}` outline with 2px clearance.

### Document and story

Clip the toolbar to `{components.document}`. Center the document title in a narrower text column, left aligned within it. Give a `{components.tag}` just 4px on each side. A customer story uses a 400px by 550px frame with a 12px radius.

### Pricing and marketplace

At desktop width two 614px pricing groups sit 24px apart. Their plans share the group heading. Keep `{components.button-plan}` 36px tall. The marketplace also uses a 36px `{components.button-book}`, with an 8px radius and blue fill. Let a template preview occupy most of its tile.

### Phone menu

The open phone menu gives each destination a 44px `{components.menu-row}` with 32px semibold text, 8px side padding and an 8px radius. A separate full-width action sits near the bottom.

## Do's and Don'ts

- Keep the central title free of badges and utility links.
- Change the type family inside the document so it reads as an example.
- Avoid using the booking blue for the home page action.

## Responsive Behavior

| Width | Header | Title size and weight | Title area | Actions |
|---|---|---|---|---|
| 1440px | 64px, expanded | 80px, 500 | 1204px | 44px tall |
| 768px | 64px, compact | 64px, 500 | 704px | 44px tall |
| 390px | 64px, compact | 40px, 600 | 358px | 44px tall |

The full menu appears at 1080px. At 390px the introductory text drops to 16px on 24px. Pricing stacks 358px groups with 32px padding. The marketplace uses 342px panels with 24px page margins. The footer switches to 40px above and 12px below.

## Iteration Guide

Try a three-line phone title and two short verbs. Check that both actions fit, the document stays clipped to its frame and a long category name can wrap without obscuring its neighbor.

## Known Gaps

The workspace shown here is an embedded demonstration. Editing, signed-in navigation, payment, template installation and animation sequences are outside this guide. The home page kept the same principal colors under both device preferences. No separate appearance control was identified.
