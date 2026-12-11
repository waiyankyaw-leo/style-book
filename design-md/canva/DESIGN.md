---
version: "1"
name: Canva
description: Canva opens with white type over a violet to turquoise gradient.
colors:
  primary: "#ffffffe5"  # Opening action
  on-primary: "#0f1015"  # Opening action label
  canvas: "#ffffff"  # Main page
  ink: "#0f1015"  # Reading text
  text-secondary: "#101318b2"  # Footer copy
  line: "#39476324"  # Plan outline
  surface: "#cce1ff"  # Information panel
  deep: "#5a32fa"  # Upper gradient
  violet: "#992bff"  # Top of the gradient
  sea: "#13a3b5"  # Middle of the gradient
  sky: "#93e8f6"  # Lower gradient
  mist: "#f1ebff"  # Transition to white
  action: "#8b3dff"  # Main action on white
  expanded: "#a56efa33"  # Open desktop menu tint
  nav-hover: "#ffffff12"  # Navigation hover
  nav-active: "#ffffff26"  # Pressed navigation
  pressed: "#ffffffcc"  # Pressed opening action
  search: "#e7dbff"  # Template search border
  peach: "#ffe5d6"  # Presentation category
  rose: "#ffd6da"  # Social category
  lilac: "#ead4ff"  # Flyer category
  message: "#182c59"  # Information panel text
typography:
  menu-mobile:
    fontFamily: Canva Sans
    fontSize: 21px
    fontWeight: 500
    lineHeight: 26px
  heading:
    fontFamily: Canva Sans
    fontSize: 80px
    fontWeight: 400
    lineHeight: 88px
    letterSpacing: -0.8px
  heading-tablet:
    fontFamily: Canva Sans
    fontSize: 84px
    fontWeight: 400
    lineHeight: 92.4px
    letterSpacing: -0.84px
  heading-mobile:
    fontFamily: Canva Sans
    fontSize: 45px
    fontWeight: 400
    lineHeight: 49.5px
    letterSpacing: -0.45px
  lead:
    fontFamily: Canva Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 33.6px
  lead-mobile:
    fontFamily: Canva Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  section:
    fontFamily: Canva Sans
    fontSize: 56px
    fontWeight: 400
    lineHeight: 61.6px
    letterSpacing: -0.56px
  feature:
    fontFamily: Canva Sans
    fontSize: 28px
    fontWeight: 500
    lineHeight: 35px
    letterSpacing: -0.28px
  body:
    fontFamily: Canva Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Canva Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  button:
    fontFamily: Canva Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
  compact:
    fontFamily: Canva Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 22px
  plan:
    fontFamily: Canva Sans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  search:
    fontFamily: Canva Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  pricing:
    fontFamily: Canva Sans
    fontSize: 64px
    fontWeight: 400
    lineHeight: 70.4px
  footer:
    fontFamily: Canva Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
rounded:
  utility: 10px
  button: 12px
  panel: 16px
  large: 20px
  circle: 9999px
spacing:
  links: 4px
  nav: 8px
  utility: 12px
  edge: 16px
  action: 20px
  gutter: 24px
  feature: 32px
  desktop: 48px
components:
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu-mobile}'
    rounded: '{rounded.button}'
    padding: 8px 12px
    height: 42px
  nav-link:
    textColor: '{colors.primary}'
    typography: '{typography.nav}'
    rounded: '{rounded.button}'
    padding: 4px 8px
    height: 32px
  nav-link-hover:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.button}'
    padding: 4px 8px
    height: 32px
  nav-link-expanded:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.expanded}'
    typography: '{typography.nav}'
    rounded: '{rounded.button}'
    padding: 4px 8px
    height: 32px
  nav-link-active:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.nav-active}'
    typography: '{typography.nav}'
    rounded: '{rounded.button}'
    padding: 4px 8px
    height: 32px
  button-compact-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.utility}'
    padding: 0px 12px
    height: 32px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.nav}'
    rounded: '{rounded.utility}'
    padding: 0px 12px
    height: 32px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.large}'
    padding: 0px 20px
    height: 56px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.large}'
    padding: 0px 20px
    height: 56px
  button-primary-active:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.large}'
    padding: 0px 20px
    height: 56px
  button-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 40px
  button-color:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.action}'
    typography: '{typography.compact}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 40px
  button-secondary:
    textColor: '{colors.ink}'
    typography: '{typography.compact}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 40px
  search:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.search}'
    rounded: '{rounded.panel}'
    padding: 0px 16px
    height: 48px
  category:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.peach}'
    typography: '{typography.compact}'
    padding: 0px
    height: 80px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.plan}'
    rounded: '{rounded.panel}'
    padding: 0px
  footer-link:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.button}'
    padding: 4px 12px
    height: 40px
---

## Overview

A centered question leads the home page. The background fades behind a group of illustrated tools before the page turns white. Feature demonstrations, pricing and templates use progressively denser layouts. Each keeps a clear title and one obvious next step.

## Colors

Run the opening background vertically from `{colors.violet}` through `{colors.deep}` at 30.09%, `{colors.sea}` at 56.76%, `{colors.sky}` at 76.85% and `{colors.mist}` at 95.28% into `{colors.canvas}`. Keep the white copy in the darker part.

Set `{colors.ink}` on white below the introduction. Use `{colors.action}` for the body action. Reserve `{colors.peach}`, `{colors.rose}` and `{colors.lilac}` for format tiles. Information panels use `{colors.message}` on `{colors.surface}`.

## Typography

Set the visible title in Canva Sans. At desktop size `{typography.heading}` uses 80px on 88px and −0.8px tracking. Its 24px `{typography.lead}` sits on 33.6px lines. Section headings use 56px regular type while a feature heading uses 28px at weight 500.

Use `{typography.nav}` for the 14px medium labels inside the compact header controls. A 14px body action moves up to weight 600. Footer link text stays at 16px on 24px.

## Layout

The 80px header shares the gradient. At 1440px it leaves 48px at each side and 4px between center links. The title line occupies 1044px. Put 24px between the end of the introduction and the white action. Artwork begins 52px below it.

The first demonstration starts at x = 76px. A later 1288px row has two 632px tiles separated by 24px. Finish with a full-width directory that fades into light gray, with 48px top padding and 40px link rows.

## Elevation & Depth

The opening action combines three inset highlights and edges with two black shadows. The outer shadows sit 1px and 3px below the control with 2px and 4px blurs at fourteen and seven percent opacity. Plan outlines use a single 1px `{colors.line}` edge.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.utility}` | 10px | Header actions |
| `{rounded.button}` | 12px | Body actions and navigation |
| `{rounded.panel}` | 16px | Search and pricing |
| `{rounded.large}` | 20px | Opening action |
| `{rounded.circle}` | 9999px | Carousel control |

## Components

### Header and opening

Keep `{components.nav-link}` 32px tall. Its white tint increases from `{colors.nav-hover}` to `{colors.nav-active}` on press. When the desktop menu opens under the pointer, `{components.nav-link-expanded}` uses a violet tint and solid white type. The `{components.button-compact}` account action has a 10px radius. Its keyboard outline is a 1px automatic light outline with 1px clearance.

Use a 192px wide `{components.button-primary}` with 20px side padding. It becomes opaque white on hover. Press changes the fill to `{colors.pressed}` and scales the face to 99 percent. Color changes take 100ms with linear timing.

### Templates

The 48px `{components.search}` has a 1px `{colors.search}` edge and 16px side padding. Leave room for a search icon before the text. The first `{components.category}` measures 240px by 80px. Keep the category name at 14px semibold.

### Plans and conversion

A desktop `{components.plan}` spans 308px with a 16px radius. Inset its title about 24px from the edge. Pair `{components.button-color}` with an outlined `{components.button-secondary}` on white, both 40px tall with 16px side padding.

### Desktop Design menu

At 1440px, hovering over Design opens an 878px by 486px panel with a 32px radius and 4px padding. Arrange four 216px white columns with 2px gaps. In the first column, use 200px by 38px links with 12px corners, 12px side padding and 4px between rows. Set the labels at 14px medium on 22px lines.

### Phone menu

The open phone menu is a white 346px panel. Give each 322px `{components.menu-row}` a 21px medium label, a 12px side inset and a 4px gap to the next row.

Selecting Design keeps the 346px panel and replaces the top-level choices with grouped links. Use a 21px title above 14px group headings. Each format link spans 322px and stands 40px tall, with 16px medium text on a 24px line and 8px padding above and below.

## Do's and Don'ts

- Check the white title against the violet part of the background.
- Use medium labels in the header and heavier labels for body actions.
- Avoid dark shadows around the template search field.

## Responsive Behavior

| Width | Main title | Introduction | Opening action | Header margin |
|---|---|---|---|---|
| 1440px | 80px on 88px | 24px | 192 × 56px | 48px |
| 768px | 84px on 92.4px | 24px | 192 × 56px | 24px |
| 390px | 45px on 49.5px | 14px | 192 × 40px | 24px |

The full menu begins at 900px. The tablet title wraps at a larger size than the desktop line. The phone uses `{components.button-mobile}` with a 12px radius. Pricing and template titles go from 64px to 42px. Template search narrows from 388px to 342px. The phone footer adds 16px side padding.

## Iteration Guide

Check the tablet title first. Keep two lines clear of surrounding artwork. At phone width check the compact button and the search text after the icon. Try a two-word format name in the category row.

## Known Gaps

The scope covers signed-out pages. The editor, template results after a query, selected billing changes and purchase flow are outside it. The opening action’s keyboard treatment remains unconfirmed. The home palette stayed consistent across device preferences, with no separate appearance control identified.
