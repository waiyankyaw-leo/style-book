---
version: "1"
name: Figma
description: Figma sets a white title panel over a row of colorful work.
colors:
  primary: "#000000"  # Main action
  on-primary: "#ffffff"  # Main action label
  canvas: "#ffffff"  # Page and caption
  ink: "#000000"  # Reading text
  text-secondary: "#0000008a"  # Supporting sentence
  line: "#e6e6e6"  # Caption rim
  surface: "#0000000a"  # Pricing category strip
  hover: "#000000d9"  # Hovered action
  control: "#00000014"  # Slide controls and billing track
  event: "#95b9ac"  # Event banner
  notice: "#f3ffe3"  # Pricing announcement
  badge: "#67ff7f"  # New feature label
  ice: "#c7f8fb"  # Design page label
  footer-label: "#ffffff99"  # Directory category
typography:
  menu-mobile:
    fontFamily: figmaSans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28.8px
    letterSpacing: -0.66px
  heading:
    fontFamily: figmaSans
    fontSize: 72px
    fontWeight: 400
    lineHeight: 72px
    letterSpacing: -1.44px
  heading-mobile:
    fontFamily: figmaSans
    fontSize: 36px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: -0.36px
  lead:
    fontFamily: figmaSans
    fontSize: 24px
    fontWeight: 340
    lineHeight: 32.4px
    letterSpacing: -0.12px
  body:
    fontFamily: figmaSans
    fontSize: 16px
    fontWeight: 330
    lineHeight: 23.2px
  section:
    fontFamily: figmaSans
    fontSize: 30px
    fontWeight: 400
    lineHeight: 36px
    letterSpacing: -0.66px
  large:
    fontFamily: figmaSans
    fontSize: 44px
    fontWeight: 400
    lineHeight: 48.4px
    letterSpacing: -0.66px
  nav:
    fontFamily: figmaSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 23.2px
  button:
    fontFamily: figmaSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  footer-title:
    fontFamily: figmaMono
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
    letterSpacing: 0.48px
  footer:
    fontFamily: figmaSans
    fontSize: 16px
    fontWeight: 320
    lineHeight: 23.2px
    letterSpacing: -0.12px
  pricing:
    fontFamily: figmaSans
    fontSize: 86px
    fontWeight: 400
    lineHeight: 81.7px
    letterSpacing: -1.72px
  plan:
    fontFamily: figmaSans
    fontSize: 32px
    fontWeight: 400
    lineHeight: 41.6px
    letterSpacing: -0.32px
  badge:
    fontFamily: figmaMono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
    letterSpacing: 0.6px
  notice:
    fontFamily: figmaSans
    fontSize: 18px
    fontWeight: 330
    lineHeight: 25.2px
  period:
    fontFamily: figmaSans
    fontSize: 12px
    fontWeight: 360
    lineHeight: 15px
  design:
    fontFamily: figmaSans
    fontSize: 44px
    fontWeight: 400
    lineHeight: 48.4px
    letterSpacing: -0.66px
  design-action:
    fontFamily: figmaSans
    fontSize: 30px
    fontWeight: 400
    lineHeight: 36px
    letterSpacing: -0.66px
rounded:
  badge: 4px
  button: 8px
  caption: 16px
  rim: 18px
  banner: 24px
  notice: 40px
  track: 80px
  pill: 9999px
spacing:
  badge: 4px
  controls: 8px
  icon: 12px
  caption: 16px
  action: 22px
  tablet: 24px
  edge: 40px
  footer: 120px
components:
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu-mobile}'
    padding: 16px 0px
    height: 62px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 8px
    height: 39px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 8px
    height: 39px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 12px 22px
    height: 46px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 12px 22px
    height: 46px
  button-secondary:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 12px 22px
    height: 46px
  button-pill:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 12px 22px
    height: 46px
  caption:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.heading}'
    rounded: '{rounded.caption}'
    padding: 16px
  caption-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.heading-mobile}'
    rounded: '{rounded.caption}'
    padding: 12px 16px
  slide:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.control}'
    padding: 0px
    height: 36px
  notice:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.notice}'
    typography: '{typography.notice}'
    rounded: '{rounded.notice}'
    padding: 16px 24px
  badge:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.badge}'
    typography: '{typography.badge}'
    rounded: '{rounded.badge}'
    padding: 4.5px 8px
  period:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.control}'
    typography: '{typography.period}'
    rounded: '{rounded.track}'
    padding: 0px
    height: 29px
  button-design:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.design-action}'
    rounded: '{rounded.caption}'
    padding: 24px 32px
    height: 84px
  closing:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.banner}'
    padding: 40px 80px
  footer-link:
    textColor: '{colors.on-primary}'
    typography: '{typography.footer}'
    padding: 0px
---

## Overview

The home page places a caption over the center of a gallery. The artwork can change while the caption stays readable on its own white surface. Pricing shifts attention toward a comparison table. The design page puts large actions beside a more compact introduction.

## Colors

Use `{colors.ink}` and `{colors.canvas}` for the reading surface. Keep `{colors.text-secondary}` on white for the second part of a feature heading. A `{colors.line}` rim separates the title panel from the work behind it. Set event information on `{colors.event}` and pricing news on `{colors.notice}`, with a small `{colors.badge}` insert.

Reverse the footer to white on black. Let `{colors.footer-label}` soften the uppercase group headings.

## Typography

Use figmaSans for `{typography.heading}` at 72px on 72px with −1.44px tracking. Its `{typography.lead}` uses weight 340 at 24px on 32.4px. The 30px `{typography.section}` can run straight into a muted second phrase. Larger 44px titles frame customer work and collections.

The pricing page goes up to 86px on an 81.7px line. Keep figmaMono for the 12px `{typography.badge}`. Navigation and button labels both use 16px text, with slightly different leading.

## Layout

A 78px white header spans the desktop. Align its contents 40px from both edges. Leave 40px before the gallery. The center image is 420px wide and 560px tall. Smaller works continue on each side. Center a 776px caption across the row and follow the gallery with a 600px introduction.

A later invitation spans the 1360px content area. The black footer uses 120px vertical padding. Its links sit under lighter uppercase group headings.

## Elevation & Depth

The `{rounded.rim}` frame adds 2px around the white panel. Use a black shadow at ten percent opacity with a 24px vertical offset and 70px blur. The secondary button uses a 1px inset stroke at sixteen percent black, increasing to forty percent on hover.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.badge}` | 4px | Announcement label |
| `{rounded.button}` | 8px | Header actions |
| `{rounded.caption}` | 16px | Caption interior and design action |
| `{rounded.rim}` | 18px | Caption rim |
| `{rounded.banner}` | 24px | Closing invitation |
| `{rounded.notice}` | 40px | Pricing announcement |
| `{rounded.track}` | 80px | Billing period control |
| `{rounded.pill}` | 9999px | Secondary invitation |

## Components

### Navigation and actions

The 39px `{components.nav-link}` has 8px padding. Hover reveals a black line beneath Products while the label and background stay unchanged. Keyboard focus uses a 2px dashed black outline with 4px clearance. Both header actions use 12px by 22px padding with a further 4px on either side of the label.

The fill on `{components.button-primary}` softens to `{colors.hover}` over 180ms with an ease out. Press keeps that fill. Keep `{components.button-secondary}` rectangular in the header and use `{components.button-pill}` below the gallery.

### Gallery

Set `{components.caption}` inside the gray rim with 16px internal space. Set `{components.slide}` to a 36px square with a 50% radius. Leave 12px between circles. The previous control reverses to white on black on hover. Keep enough room for the focus outline beyond the circle.

### Plans and design

Inset `{components.notice}` by 16px vertically and 24px horizontally. Pair `{components.badge}` with a single short announcement. A 180px `{components.period}` track contains an 84px by 21px white selection. The comparison below uses four 330px plan columns.

The design page gives `{components.button-design}` 24px vertical and 32px horizontal padding. Its 30px label nearly doubles the header label size.

### Desktop Products menu

At 1440px, clicking Products opens a white panel directly below the 78px header. Inset the content 40px on every side. The 1360px grid has four 328px columns with 16px gaps. The first two columns share a pair of illustrated links. The other two hold product lists, with 16px between entries.

### Phone menu

At phone width a white overlay replaces the header with a 78px top row. Each `{components.menu-row}` spans 358px, with 24px labels and a thin divider. Two 46px actions sit below the list.

Selecting Products expands the row in place. At 390px, the two illustrated links sit side by side within the 358px menu. Each measures 171px by 163px, with a 16px gap between them. Their labels use 18px type on 23.4px lines.

## Do's and Don'ts

- Let the title overlap more than one artwork at wide sizes.
- Reserve the large diffuse shadow for the caption.
- Keep the billing label short enough to fit one half of its track.

## Responsive Behavior

| Width | Header | Gallery title | Intro | Feature margins |
|---|---|---|---|---|
| 1440px | 78px | 72px | 24px | 40px |
| 768px | 72px | 36px | 16px | 24px |
| 390px | 72px | 36px | 16px | 16px |

The full menu begins at 1280px. On the phone, `{components.caption-mobile}` uses 12px above and below. Center the slide controls under the image. Pricing titles drop to 56px, and the design action stretches to 358px with a 24px label. Footer padding changes to 80px above and 48px below.

## Iteration Guide

Test the longest caption over both pale and dark work. Check the full rim, the gap before the controls and the stacked phone composition. Then compare a compact header action with the larger design action.

## Known Gaps

The gallery content changes over time. The menu measurements cover Products and the first level of phone navigation. Other submenus, gallery animation timing, plan calculations and the signed-in editor are outside this guide. The home page kept its core palette under both device preferences. No separate page theme control was identified.
