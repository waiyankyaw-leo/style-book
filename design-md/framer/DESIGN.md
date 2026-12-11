---
version: "1"
name: Framer
description: Framer’s public home page places a wide film below a two-line heading and a small white action.
colors:
  primary: '#ffffff'
  on-primary: '#000000'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#ffffff99'
  line: '#ffffff14'
  surface: '#171717'
  nav: '#ffffffcc'
  nav-hover: '#ffffff'
  secondary: '#ffffff1a'
  timing: '#000000b3'
  editor: '#111111'
  muted: '#999999'
  filter: '#1f1f1f'
  upgrade: '#0099ff'
typography:
  heading:
    fontFamily: GT Walsheim Medium
    fontSize: 54px
    fontWeight: 500
    lineHeight: 54px
    letterSpacing: -2.16px
  heading-mobile:
    fontFamily: GT Walsheim Medium
    fontSize: 36px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: -1.44px
  section:
    fontFamily: GT Walsheim Medium
    fontSize: 44px
    fontWeight: 500
    lineHeight: 48.4px
    letterSpacing: -1.76px
  section-mobile:
    fontFamily: GT Walsheim Medium
    fontSize: 28px
    fontWeight: 500
    lineHeight: 30.8px
    letterSpacing: -1.12px
  body:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24.3px
    letterSpacing: -0.2px
  nav:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: -0.1px
  button:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: -0.28px
  button-mobile:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 400
    lineHeight: 13px
    letterSpacing: -0.26px
  account:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: -0.56px
  note:
    fontFamily: Inter Variable
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
  timer:
    fontFamily: Inter Variable
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
    letterSpacing: -0.1px
  toolbar:
    fontFamily: Stageshow Inter
    fontSize: 12px
    fontWeight: 450
    lineHeight: 14.4px
  feature:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24.3px
    letterSpacing: -0.2px
  plan:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24.3px
    letterSpacing: -0.2px
  comparison:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.1px
  marketplace:
    fontFamily: walsheim
    fontSize: 30px
    fontWeight: 500
    lineHeight: 30px
    letterSpacing: -1.2px
  filter:
    fontFamily: inter
    fontSize: 12px
    fontWeight: 450
    lineHeight: 12px
  template:
    fontFamily: inter
    fontSize: 13px
    fontWeight: 450
    lineHeight: 19.5px
  footer:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: -0.1px
rounded:
  timer: 7px
  button: 8px
  thumb-mobile: 12px
  panel: 15px
  thumb: 16px
  film: 18px
  editor: 19px
spacing:
  badge: 6px
  icon: 7px
  compact: 8px
  button: 14px
  edge: 20px
  footer: 40px
  film: 60px
  title: 100px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 10px 12px
    height: 40px
  nav-link-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
    padding: 10px 12px
    height: 40px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 10px 14px
    height: 34px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 10px 14px
    height: 34px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.account}'
    rounded: '{rounded.button}'
    padding: 8px 10px
    height: 30px
  button-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-mobile}'
    rounded: '{rounded.button}'
    padding: 8px 12px
    height: 29px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 10px 14px
    height: 34px
  button-plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.upgrade}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 10px 14px
    height: 34px
  video:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.film}'
    padding: 0px
  duration:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.timing}'
    typography: '{typography.timer}'
    rounded: '{rounded.timer}'
    padding: 3px 6px
    height: 23px
  editor:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.editor}'
    rounded: '{rounded.editor}'
    padding: 0px
  filter:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.filter}'
    typography: '{typography.filter}'
    rounded: '{rounded.button}'
    padding: 0px 10px
    height: 30px
  thumbnail:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.line}'
    rounded: '{rounded.thumb}'
    padding: 0px
  footer-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    rounded: '{rounded.button}'
    padding: 0px
    height: 22px
---

## Overview

Framer’s public home page places a wide film below a two-line heading and a small white action. Pricing keeps the dark canvas and uses blue for a highlighted plan. The Marketplace template gallery changes the grid, label sizes and surface tones.

## Colors

### Site and navigation

Use `{colors.canvas}` with `{colors.ink}` for titles. Layer `{colors.text-secondary}` over black for introductions. Navigation uses `{colors.nav}` and the inner hover label uses `{colors.nav-hover}`. Set `{colors.on-primary}` on `{colors.primary}`. Reserve `{colors.secondary}` for feature actions and `{colors.upgrade}` for the emphasized pricing action.

### Media and templates

Place the time badge on `{colors.timing}`. Use `{colors.line}` for translucent edges and thumbnail backings, `{colors.surface}` for demonstration panels and `{colors.editor}` for the darker editor. Pair `{colors.muted}` captions with `{colors.filter}` controls on the template listing.

## Typography

GT Walsheim Medium sets the opening line at weight 500 with four percent negative tracking. Keep Inter Variable at 18px for the supporting sentence and 14px for the action. Marketplace switches to Inter with 450 weight for small labels. The 12px toolbar labels belong inside the illustrated editor.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 54px | 500 | 54px | -2.16px |
| `{typography.heading-mobile}` | 36px | 500 | 36px | -1.44px |
| `{typography.section}` | 44px | 500 | 48.4px | -1.76px |
| `{typography.section-mobile}` | 28px | 500 | 30.8px | -1.12px |
| `{typography.body}` | 18px | 400 | 24.3px | -0.2px |
| `{typography.nav}` | 14px | 400 | 19.6px | -0.1px |
| `{typography.button}` | 14px | 400 | 14px | -0.28px |
| `{typography.button-mobile}` | 13px | 400 | 13px | -0.26px |
| `{typography.account}` | 14px | 400 | 14px | -0.56px |
| `{typography.note}` | 12px | 400 | 12px | normal |
| `{typography.timer}` | 12px | 400 | 16.8px | -0.1px |
| `{typography.toolbar}` | 12px | 450 | 14.4px | normal |
| `{typography.feature}` | 18px | 400 | 24.3px | -0.2px |
| `{typography.plan}` | 18px | 400 | 24.3px | -0.2px |
| `{typography.comparison}` | 16px | 400 | 24px | -0.1px |
| `{typography.marketplace}` | 30px | 500 | 30px | -1.2px |
| `{typography.filter}` | 12px | 450 | 12px | normal |
| `{typography.template}` | 13px | 450 | 19.5px | normal |
| `{typography.footer}` | 14px | 400 | 19.6px | -0.1px |

## Layout

The 64px navigation aligns with a 1200px content area. At 1440px the hero starts at x = 120px with 100px above the headline. Leave 15px before the description, 25px before the action and 60px before the film. A release link aligns to the far right.

Follow the film with a 44px section heading, a wide editor demonstration and a series of feature illustrations. Keep descriptions below their images. The closing statement centers the display face above a six-track footer.

## Elevation & Depth

The opening frame relies on contrast with the black canvas. The duration badge has a 1px translucent white edge. In the editor example a 20px outer curve surrounds a 19px inner surface with 1px of separation.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.timer}` | 7px | Duration badge |
| `{rounded.button}` | 8px | Navigation action, main button and filters |
| `{rounded.thumb-mobile}` | 12px | Phone thumbnails |
| `{rounded.panel}` | 15px | Feature demonstration |
| `{rounded.thumb}` | 16px | Desktop thumbnails |
| `{rounded.film}` | 18px | Opening film |
| `{rounded.editor}` | 19px | Editor interior |

## Components

### Navigation and hero

The 40px `{components.nav-link}` uses 10px vertical and 12px horizontal padding. On the Pricing link the inner text changes to white while the containing layer fades to 60 percent opacity. Apply both changes for `{components.nav-link-hover}`. The white `{components.button-primary}` keeps its fill and inner black text on hover and press. Keyboard focus adds a 1px automatic outline with a 1px offset. The companion connection link fades to 60 percent on hover.

### Media and plans

At desktop width `{components.video}` measures 1200px by 674px. Place `{components.duration}` 15px from its right edge. The feature action uses `{components.button-secondary}`. Pricing keeps four 260px actions within the main width. The highlighted `{components.button-plan}` uses the same 34px height with a blue fill. The comparison header below uses 16px labels.

### Template gallery and footer

Use 30px `{components.filter}` controls above four columns of `{components.thumbnail}` images. Leave 20px between columns. Set the name and secondary label on successive lines with the price on the right. Return to 14px `{components.footer-link}` text in 22px rows with a 5px gap.

## Do's and Don'ts

- Preserve the left alignment of the hero and film at desktop width.
- Keep editor labels subordinate to the feature title.
- Avoid spreading the pricing blue across primary home actions.

## Responsive Behavior

| Width | Home title | Primary action | Film | Footer tracks |
|---|---|---|---|---|
| 1440px | 54px | 34px high | 1200 × 674px | 6 |
| 768px | 36px | 29px high | 768 × 431px | 2 |
| 390px | 36px | 29px high | 390 × 219px | 2 |

Desktop navigation starts at 810px. On smaller screens keep 20px side padding for copy, 60px above the title and 20px after the actions. The film reaches the viewport edges. At 390px the template gallery uses 165px by 124px previews with 12px corners.

## Iteration Guide

Fit a four-line title above the phone film. Check that a longer description pushes the film down and that the time badge clears its edge. Try a long template name with a price on the same row.

## Known Gaps

The guide covers the public home page, Pricing and the Marketplace template listing. The home page stayed dark under both device preferences. The editor is a demonstration. Authenticated editing, the open phone menu, video playback and purchase flows were not measured.
