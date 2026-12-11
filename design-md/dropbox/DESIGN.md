---
version: "1"
name: Dropbox
description: Dropbox pairs a bright blue introduction with warm white reading areas and dark feature sections.
colors:
  primary: "#0061fe"  # Header and plan actions
  on-primary: "#f7f5f2"  # Blue action text
  canvas: "#ffffff"  # Navigation and page
  ink: "#1e1919"  # Main text and dark sections
  text-secondary: "#0044af"  # Announcement link
  line: "#a79e9399"  # Question divider
  surface: "#f7f5f2"  # Warm reading area
  hover: "#0057e5"  # Hovered header action
  pressed: "#0050d0"  # Pressed header action
  focus: "#428bff"  # Keyboard ring
  notice: "#dff29f"  # Announcement strip
  hero: "#0b2c9e"  # Opening background
  poster: "#0a4fd8"  # Base below the moving color
  ocean: "#0077c0"  # Blue accent
  slate: "#283750"  # Shadow tone in the artwork
  fade: "#b4c8e1"  # Transition and feature media
  wash: "#ffffff1f"  # Outlined action hover
  plan: "#faf9f7"  # Plan surface
  highlight: "#b4dc19"  # Featured plan
  compare: "#3984ff"  # Action on charcoal
  footer: "#000000"  # Directory
typography:
  menu-mobile:
    fontFamily: Atlas Grotesk Web
    fontSize: 24px
    fontWeight: 500
    lineHeight: 28.8px
  heading:
    fontFamily: Sharp Grotesk
    fontSize: 66.24px
    fontWeight: 500
    lineHeight: 71.5392px
    letterSpacing: -0.9936px
  heading-tablet:
    fontFamily: Sharp Grotesk
    fontSize: 40px
    fontWeight: 500
    lineHeight: 43.2px
    letterSpacing: -0.6px
  heading-mobile:
    fontFamily: Sharp Grotesk
    fontSize: 40px
    fontWeight: 500
    lineHeight: 44px
    letterSpacing: -0.6px
  lead:
    fontFamily: Atlas Grotesk Web
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
  lead-mobile:
    fontFamily: Atlas Grotesk Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  body:
    fontFamily: Atlas Grotesk Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: Sharp Grotesk
    fontSize: 32px
    fontWeight: 500
    lineHeight: 32px
    letterSpacing: -0.4px
  nav:
    fontFamily: Atlas Grotesk Web
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  button:
    fontFamily: Atlas Grotesk Web
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  announcement:
    fontFamily: Atlas Grotesk Web
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16.8px
  plan:
    fontFamily: Atlas Grotesk Web
    fontSize: 27px
    fontWeight: 500
    lineHeight: 32.4px
  feature:
    fontFamily: Sharp Grotesk
    fontSize: 40px
    fontWeight: 400
    lineHeight: 48px
  footer-title:
    fontFamily: Atlas Grotesk Web
    fontSize: 20px
    fontWeight: 500
    lineHeight: 30px
  footer:
    fontFamily: Atlas Grotesk Web
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  label:
    fontFamily: Atlas Grotesk Web
    fontSize: 15px
    fontWeight: 500
    lineHeight: 18px
rounded:
  plan: 12px
  action: 16px
  pill: 999px
spacing:
  icon: 4px
  account: 8px
  nav: 12px
  header: 16px
  edge: 20px
  action: 24px
  title: 28px
  intro: 40px
  plan: 48px
  section: 72px
components:
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu-mobile}'
    padding: 24px 16px
    height: 77px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 16px 12px
    height: 72px
  nav-link-hover:
    textColor: '{colors.primary}'
    typography: '{typography.nav}'
    padding: 16px 12px
    height: 72px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 12px
    height: 40px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 12px
    height: 40px
  button-primary-active:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 12px
    height: 40px
  button-trial:
    textColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 24px
    height: 71px
  button-trial-hover:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.wash}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 24px
    height: 71px
  button-trial-mobile:
    textColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 16px 24px
    height: 55px
  announcement:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.notice}'
    typography: '{typography.announcement}'
    padding: 16px 24px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    typography: '{typography.plan}'
    rounded: '{rounded.plan}'
    padding: 24px 48px 48px
  plan-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    typography: '{typography.plan}'
    rounded: '{rounded.plan}'
    padding: 24px
  button-plan:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 16px 24px
    height: 55px
  button-compare:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.compare}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 24px
    height: 72px
  footer-link:
    textColor: '{colors.surface}'
    typography: '{typography.footer}'
    padding: 0px
---

## Overview

The home page moves from a centered blue introduction to broad blocks of warm white, charcoal and white. Each block explains a different job. The plans page brings several choices together. The features page splits an explanation and an image across the width.

## Colors

Use `{colors.canvas}` in the header. The announcement uses `{colors.text-secondary}` on `{colors.notice}`. For the opening, layer `{colors.primary}`, `{colors.ocean}` and `{colors.slate}` over `{colors.poster}` with `{colors.hero}` underneath. Fade into `{colors.surface}` through `{colors.fade}`.

Pair `{colors.ink}` and `{colors.surface}` in either order. Use `{colors.plan}` for the quiet plan body and `{colors.highlight}` across the featured option. Keep `{colors.compare}` for the light blue action on charcoal.

## Typography

Sharp Grotesk sets `{typography.heading}` at 66.24px on 71.5392px with −0.9936px tracking. The 32px `{typography.section}` uses a 32px line. On the features page the 40px `{typography.feature}` uses a lighter weight of 400.

Set Atlas Grotesk Web at 20px on 30px for `{typography.lead}`, then 16px on 24px for `{typography.body}`. Use medium 14px navigation and regular 14px footer links.

## Layout

A 56px announcement precedes the 72px desktop menu. Its inner navigation spans 1344px. Center the introduction in a 905px title area with a narrower 640px paragraph. Leave 28px between title and description and 40px before the outlined action.

A warm band leads into a charcoal integrations section with 72px above its copy. The closing directory uses a black ground, 20px group titles and compact warm white links. Keep language and social utilities in the lower row.

## Elevation & Depth

Large fields of color separate the content. The hero fades through a pale blue layer into warm white. A 1px `{colors.line}` rule divides feature questions. Give keyboard focus its own space outside the filled action.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.plan}` | 12px | Plans and header action |
| `{rounded.action}` | 16px | Feature and trial actions |
| `{rounded.pill}` | 999px | Short announcement |

## Components

### Header

Keep `{components.nav-link}` as tall as the bar, with 12px side padding. Hover changes the label to `{colors.primary}` in 125ms. Its 3px blue keyboard ring sits inside the target. The 40px `{components.button-primary}` uses a 12px radius and warm white label. Its fill moves to `{colors.hover}` and then `{colors.pressed}` with a 100ms transition. A 3px `{colors.focus}` ring surrounds the action on focus.

### Trial invitation

Separate the label and arrow by 24px inside `{components.button-trial}`. Use a 2px white border with 24px padding. The hover and pressed states share `{colors.wash}`. Focus adds a white 3px outline with 3px clearance over a 9px blue ring.

### Plans and features

The desktop `{components.plan}` spans 416px. Allow 48px on either side and 24px above the copy. Set `{components.button-plan}` across the resulting 320px. The featured plan adds a 32px strip above its body.

On the features page, pair a 384px text column starting 64px from the left with an 896px media block. Give `{components.button-compare}` 24px padding and a 16px radius.

### Phone menu

The white phone menu starts below the compact header. A 382px `{components.menu-row}` uses 24px type, 16px horizontal padding and 24px above and below.

## Do's and Don'ts

- Keep bright blue for actions on light surfaces.
- Preserve the arrow gap when changing a trial label.
- Avoid using announcement blue for body text on charcoal.

## Responsive Behavior

| Width | Header | Title | Paragraph | Trial height |
|---|---|---|---|---|
| 1440px | 72px, expanded | 66.24px | 20px | 71px |
| 768px | 72px, compact | 40px | 20px | 71px |
| 390px | 48px, compact | 40px | 18px | 55px |

The full navigation begins at 1280px. At 390px the blue header action disappears and the menu retains account links. Title leading increases from 43.2px on tablet to 44px on phone. The `{components.plan-mobile}` card spans 342px with 24px padding. Feature media moves beneath the text and spans 390px.

## Iteration Guide

Check the opening at 768px before moving to phone width. A third line of title text should leave enough blue behind the outlined action. Verify the plan action fits within the smaller inset and the feature image moves below the copy.

## Known Gaps

The guide covers public pages. Account menus, file management, trial enrollment, dynamic plan recommendations and animation timing are outside it. Both device preferences retained the home page colors. No independent theme switch was identified.
