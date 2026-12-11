---
version: "1"
name: Uber
description: Uber puts the ride request on a black opening panel with pale location fields and a white fare action.
colors:
  primary: "#ffffff"  # Fare action on black
  on-primary: "#000000"  # Action label
  canvas: "#ffffff"  # Ride page
  ink: "#000000"  # Heading on white
  text-secondary: "#4a4a4a"  # Location hint
  line: "#0000000a"  # Benefits panel edge
  surface: "#f6f6f6"  # Location field
  night: "#000000"  # Opening panel and footer
  control: "#111111"  # Navigation control
  light: "#fcfcfc"  # Navigation text
  tile: "#292929"  # Service panel
  day-tile: "#f3f3f3"  # Service on white
  secondary: "#333333"  # Secondary action on black
  legal: "#afafaf"  # Footer legal links
  focus: "#276ef1"  # Outer focus ring
  signup-hover: "#e2e2e2"  # Account button hover
  disabled: "#dfdfdf99"  # Disabled arrow surface
  quiet: "#c4c4c4"  # Disabled arrow
  driver: "#272727"  # Phone number field
typography:
  heading:
    fontFamily: UberMove
    fontSize: 52px
    fontWeight: 700
    lineHeight: 64px
  heading-tablet:
    fontFamily: UberMove
    fontSize: 44px
    fontWeight: 700
    lineHeight: 52px
  heading-mobile:
    fontFamily: UberMove
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
  section:
    fontFamily: UberMove
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
  section-mobile:
    fontFamily: UberMove
    fontSize: 28px
    fontWeight: 700
    lineHeight: 36px
  body:
    fontFamily: UberMoveText
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: UberMoveText
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
  nav:
    fontFamily: UberMoveText
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16px
  caption:
    fontFamily: UberMoveText
    fontSize: 12px
    fontWeight: 400
    lineHeight: 20px
  footer-title:
    fontFamily: UberMoveText
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
  footer-link:
    fontFamily: UberMoveText
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  phone-number:
    fontFamily: UberMoveText
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
rounded:
  box: 8px
  pill: 999px
  visual: 6px
  overlay: 16px
  benefit: 12px
spacing:
  pair: 8px
  nav: 12px
  panel: 16px
  step: 20px
  phone: 24px
  tablet: 32px
  grid: 36px
  desktop: 64px
components:
  nav-link:
    textColor: "{colors.light}"
    backgroundColor: "{colors.control}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: 10px 12px
    height: 36px
  nav-link-hover:
    textColor: "{colors.light}"
    backgroundColor: "{colors.control}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: 10px 12px
    height: 36px
  button-signup:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: 10px 12px
    height: 36px
  button-signup-hover:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.signup-hover}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: 10px 12px
    height: 36px
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
    padding: 14px 25px
    height: 48px
  button-primary-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
    padding: 14px 25px
    height: 48px
  button-ride:
    textColor: "{colors.light}"
    backgroundColor: "{colors.control}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
    padding: 14px 25px
    height: 48px
  button-secondary:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.secondary}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
    padding: 14px 25px
    height: 48px
  time:
    textColor: "{colors.control}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 16px
    height: 48px
  location:
    textColor: "{colors.control}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.body}"
    rounded: "{rounded.box}"
    padding: 0px 4px 0px 0px
    height: 56px
  suggestion:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.tile}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
  details:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: 10px 12px
    height: 36px
  previous:
    textColor: "{colors.quiet}"
    backgroundColor: "{colors.disabled}"
    typography: "{typography.button}"
    padding: 14px
    height: 52px
    width: 52px
  next:
    textColor: "{colors.control}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.button}"
    padding: 14px
    height: 52px
    width: 52px
  driver-number:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.driver}"
    typography: "{typography.phone-number}"
    rounded: "{rounded.box}"
    padding: 0px
    height: 60px
  benefits:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.body}"
    rounded: "{rounded.benefit}"
    padding: 12px 12px 0px
  opening:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.night}"
    padding: 64px
  location-hint:
    textColor: "{colors.text-secondary}"
    typography: "{typography.body}"
    padding: 0px
  ride-tile:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.day-tile}"
    typography: "{typography.button}"
    rounded: "{rounded.box}"
  legal:
    textColor: "{colors.legal}"
    typography: "{typography.caption}"
    padding: 0px
---

## Overview

The Dubai homepage opens on black with a location pair, a fare action and a square travel image. The US ride page uses a white background and places a map beside the request. The driver introduction returns to black with a single phone number field.

## Colors

### Page and controls

Use `{colors.canvas}` with `{colors.ink}` on the ride page. Invert that pairing on `{colors.night}` with a white `{colors.primary}` action and `{colors.on-primary}` lettering. Set `{colors.text-secondary}` location hints on `{colors.surface}`. Buttons in the header pair `{colors.control}` with `{colors.light}`. Use `{colors.secondary}` for a second action on black.

### Panels and feedback

Place suggestions on `{colors.tile}` against black and `{colors.day-tile}` against white. Outline the benefits list with `{colors.line}`. Use `{colors.driver}` behind the phone number. Keep footer legal links in `{colors.legal}`. The account action shifts to `{colors.signup-hover}`. Use `{colors.focus}` outside the light focus ring. Pair `{colors.disabled}` with `{colors.quiet}` for the unavailable carousel arrow.

## Typography

UberMove sets `{typography.heading}` and `{typography.section}` at 52/64px and 36/44px. UberMoveText takes over for the 16/24px `{typography.body}`. Keep `{typography.button}` at 16/20px with medium weight. Use 14/16px `{typography.nav}` for the small header actions and 12/20px `{typography.caption}` beside vehicle artwork.

## Layout

A 64px black navigation strip keeps the identity at x = 80px on desktop. A centered 1280px wrapper adds 64px padding for a 1152px content area. Start the request at x = 144px and the 459px square image at x = 738px. The suggestion row below fits three 372px panels. Later instruction slides use a 36px gap and a 20px gap between the image and title.

## Elevation & Depth

The main panels use flat tonal changes. On the navigation and fare links, hover adds an inset layer of rgb(236 236 236 / 15%). Press raises this to 20%. The pickup pill uses dark ink at 6% and 10% instead. These layers leave the base fill intact.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.box}` | 8px | Fare action and fields |
| `{rounded.pill}` | 999px | Navigation and pickup time |
| `{rounded.visual}` | 6px | Opening image |
| `{rounded.overlay}` | 16px | Image caption panel |
| `{rounded.benefit}` | 12px | Ride benefits |

The 52px carousel arrows use a 50% radius in both enabled and disabled states.

## Components

### Navigation and feedback

Use `{components.nav-link}` for a 36px capsule. Keep its size for `{components.nav-link-hover}` and apply the inset layer. The white `{components.button-signup}` changes its base fill as well. Background transitions take 200ms with linear timing. Keyboard focus places a 2px pale inset ring inside a 2px blue outer ring.

### Trip request

Place the 48px `{components.time}` above two 56px `{components.location}` rows. The desktop rows are 396px wide, 8px apart. Align their hints 48px from the left. Use `{components.button-primary}` below them and `{components.button-ride}` on white. Both keep 25px side padding. The driver form uses a separate 60px `{components.driver-number}` and country code box.

### Suggestions and steps

Inside `{components.suggestion}` inset the content by 16px and allocate 128px square for the image. Allow two lines above `{components.details}`. Beneath an instruction carousel pair the disabled `{components.previous}` and enabled `{components.next}` controls at 52px each. The pale arrow on gray indicates an unavailable direction. Keep this low-contrast pairing exclusive to the disabled state.

### Footer

Keep the footer black. Begin with the help link, follow with 18px `{typography.footer-title}` groups and 14px `{typography.footer-link}` rows, then place language, location and app links above the muted legal line.

## Do's and Don'ts

- Retain separate pickup and destination marks when space is tight.
- Keep the rectangular fare action distinct from the time selector.
- Avoid applying the black homepage palette to every ride page.

## Responsive Behavior

| Viewport | Side inset | Heading | Field width |
|---|---|---|---|
| 1440px | 64px inside wrapper | 52/64px | 396px |
| 768px | 32px | 44/52px | 400px |
| 390px | 24px | 36/44px | 342px |

At 1136px the header still lists ride and driver destinations. At 1135px it shows account actions and a menu. Both narrow views drop the large side image. Tablet sections take 56px vertical padding and phone sections take 40px. The phone driver action fills the 342px column while the home fare action stays compact.

## Iteration Guide

Set one long station name beside a short destination. Keep both markers centered, confirm the field widths at tablet size and check the two focus rings on the dark and light layouts.

## Known Gaps

The black Dubai home and white US ride sections kept their respective colors across the sampled layouts. Changing device preference left the home palette intact. No independent theme switch appeared. Location permission prompts, address completion, live fares, driver registration and signed-in trips are outside this entry.
