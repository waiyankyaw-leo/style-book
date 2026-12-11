---
version: "1"
name: YouTube
description: YouTube’s signed-out Home pairs a compact guide with a search prompt.
colors:
  primary: '#065fd4'
  on-primary: '#f1f1f1'
  canvas: '#ffffff'
  ink: '#0f0f0f'
  text-secondary: '#606060'
  line: '#00000033'
  surface: '#ffffff'
  soft: '#0000000d'
  subtle: '#def1ff'
  field: '#ffffff'
  field-line: '#c6c6c6'
  submit: '#f8f8f8'
  primary-hover: '#0556bf'
  primary-dark: '#3ea6ff'
  on-primary-dark: '#0f0f0f'
  canvas-dark: '#0f0f0f'
  ink-dark: '#f1f1f1'
  text-secondary-dark: '#aaaaaa'
  line-dark: '#ffffff33'
  surface-dark: '#212121'
  soft-dark: '#ffffff1a'
  subtle-dark: '#263850'
  field-dark: '#121212'
  field-line-dark: '#303030'
  submit-dark: '#ffffff14'
  primary-hover-dark: '#65b8ff'
  watch-overlay: '#0000004d'
  watch-text: '#ffffff'
typography:
  heading:
    fontFamily: YouTube Marquee
    fontSize: 64px
    fontWeight: 600
    lineHeight: 90px
  heading-mobile:
    fontFamily: YouTube Marquee
    fontSize: 32px
    fontWeight: 600
    lineHeight: 44px
  feature:
    fontFamily: YouTube Marquee
    fontSize: 48px
    fontWeight: 600
    lineHeight: 66px
  prompt:
    fontFamily: YouTube Marquee
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  price:
    fontFamily: YouTube Marquee
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
  body:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  nav:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  selected:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  button:
    fontFamily: Roboto
    fontSize: 18px
    fontWeight: 500
    lineHeight: 48px
  account:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 500
    lineHeight: 40px
  search:
    fontFamily: Roboto
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  intro:
    fontFamily: Roboto
    fontSize: 18px
    fontWeight: 400
    lineHeight: 26px
  fine:
    fontFamily: Roboto
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  question:
    fontFamily: Roboto
    fontSize: 18px
    fontWeight: 500
    lineHeight: 26px
  dock:
    fontFamily: Roboto
    fontSize: 11px
    fontWeight: 400
  elapsed:
    fontFamily: YouTube Noto
    fontSize: 14px
    fontWeight: 500
    lineHeight: 40px
  duration:
    fontFamily: YouTube Noto
    fontSize: 14px
    fontWeight: 400
    lineHeight: 40px
rounded:
  guide: 10px
  prompt: 12px
  account: 20px
  plan: 24px
  field: 40px
  note: 16px
  toolbar: 28px
spacing:
  label: 4px
  guide: 12px
  plan: 16px
  action: 20px
  edge: 24px
  group: 32px
  prompt: 42px
  wide: 64px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 20px
    height: 48px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 20px
    height: 48px
  button-secondary:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.subtle}'
    typography: '{typography.button}'
    rounded: '{rounded.plan}'
    padding: 0px 20px
    height: 48px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.guide}'
    padding: 0px
    height: 40px
  nav-link-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.soft}'
    typography: '{typography.nav}'
    rounded: '{rounded.guide}'
    padding: 0px
    height: 40px
  nav-active:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.soft}'
    typography: '{typography.selected}'
    rounded: '{rounded.guide}'
    padding: 0px
    height: 40px
  account:
    textColor: '{colors.primary}'
    typography: '{typography.account}'
    rounded: '{rounded.account}'
    padding: 0px 15px
    height: 40px
  account-hover:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.subtle}'
    typography: '{typography.account}'
    rounded: '{rounded.account}'
    padding: 0px 15px
    height: 40px
  prompt:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.prompt}'
    rounded: '{rounded.prompt}'
    padding: 0px 42px
  search:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.field}'
    typography: '{typography.search}'
    padding: 0px 4px 0px 16px
    height: 40px
  submit:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.submit}'
    typography: '{typography.search}'
    padding: 0px
    height: 40px
    width: 64px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.prompt}'
    rounded: '{rounded.plan}'
    padding: 16px
  note:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.soft}'
    typography: '{typography.body}'
    rounded: '{rounded.note}'
    padding: 16px
  questions:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.soft}'
    typography: '{typography.question}'
    rounded: '{rounded.note}'
    padding: 24px
  watch-play:
    backgroundColor: '{colors.watch-overlay}'
    width: 40px
    height: 40px
  watch-options:
    backgroundColor: '{colors.watch-overlay}'
    rounded: '{rounded.toolbar}'
    height: 40px
    padding: 0px 4px
  watch-time:
    textColor: '{colors.watch-text}'
    typography: '{typography.elapsed}'
---

## Overview

Signed-out Home gives most of the page to the viewer’s next search. A guide sits on the left and a compact prompt occupies the top of the empty feed. Premium borrows the masthead, then centers an offer above plans, feature sections, a comparison and questions.

## Colors

Use `{colors.ink}` over `{colors.canvas}` for titles and `{colors.text-secondary}` for help. The light guide selection is a translucent black `{colors.soft}`. Offer buttons pair `{colors.primary}` with `{colors.on-primary}`. The account link uses blue text and a `{colors.line}` border.

Selecting Dark theme changes the page to `{colors.canvas-dark}` and raises the prompt and plan surfaces to `{colors.surface-dark}`. Blue brightens to `{colors.primary-dark}` with nearly black lettering. The guide switches to a translucent white selection. The system preference alone left the light page in place.

## Typography

Give the offer room for two centered lines. Use the smaller Home title for plan names. The Home prompt’s inner text uses a 32px line even though the surrounding heading specifies 24px.

| Token | Size | Use |
|---|---|---|
| `{typography.heading}` | 64px | Premium headline |
| `{typography.heading-mobile}` | 32px | Narrow headline |
| `{typography.feature}` | 48px | Feature lead |
| `{typography.prompt}` | 24px | Home prompt and plan names |
| `{typography.price}` | 20px | Plan amount |
| `{typography.body}` | 14px | Home guidance |
| `{typography.nav}` | 14px | Guide link |
| `{typography.selected}` | 14px | Current page |
| `{typography.button}` | 18px | Offer action |
| `{typography.account}` | 14px | Account link |
| `{typography.search}` | 16px | Query |
| `{typography.intro}` | 18px | Premium introduction |
| `{typography.fine}` | 12px | Offer terms |
| `{typography.question}` | 18px | Question row |
| `{typography.dock}` | 11px | Phone destinations |
| `{typography.elapsed}` | 14px | Current position |
| `{typography.duration}` | 14px | Total duration |

## Layout

At 1440px a 56px masthead sits over a fixed 240px guide. The search group starts at x = 402 and combines a 536px field with a 64px submit region. Allow 16px before the circular voice action. The guide uses 204px by 40px destinations starting 12px from its left edge. A divider above the footer separates the smaller policy links, inset 24px.

Start the Home prompt 24px below the masthead and center it in the remaining area. Premium uses a 1280px content width with 80px edges. Three plan panels begin at x = 80, 517 and 955. The lower comparison narrows to 1000px and the question block returns to the full content width.

## Elevation & Depth

The light prompt casts a black shadow at 20% opacity, offset 8px down with a 23px blur. Its dark counterpart uses a 1px border instead. Plan cards cast an 8% black shadow with 2px vertical offset and 16px blur. The light search field has a shallow inset shadow.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.guide}` | 10px | Guide rows |
| `{rounded.prompt}` | 12px | Home prompt |
| `{rounded.account}` | 20px | Account link |
| `{rounded.plan}` | 24px | Plan and offer button |
| `{rounded.field}` | 40px | Outside search corners |
| `{rounded.note}` | 16px | Notes and questions |
| `{rounded.toolbar}` | 28px | Watch options and chapter |

The 40px voice search button uses a 50% radius. Keep its circular outline separate from the joined text search controls.

## Components

### Guide and search

Use regular `{components.nav-link}` text. Hover paints `{components.nav-link-hover}` behind the row. The current `{components.nav-active}` keeps that fill and increases its label weight to 500. Join `{components.search}` and `{components.submit}` along a straight seam. Round only the outer corners. Hovering the light submit area darkens the fill and matches its edge to the input. Keyboard focus shows a 1px automatic outline.

### Account and offer

Keep `{components.account}` 40px high. Hover hides the border under `{colors.subtle}` and focus gives it a 2px blue edge. The 48px `{components.button-primary}` darkens to `{colors.primary-hover}` in light mode and brightens to `{colors.primary-hover-dark}` in dark mode. In light mode keyboard focus clears the fill and uses a 2px blue edge with matching text. These buttons report a zero-second CSS transition on their outer boxes.

### Prompt and plans

The `{components.prompt}` wraps a title and one supporting line in a 700px block with 42px side padding. Give `{components.plan}` a 16px inset and 20px between groups. A full-width action anchors each plan. Below the comparison, put terms in `{components.note}`. Finish `{components.questions}` with a help link. Each question has room for a 48px expansion target.

### Watch page

The sampled 4:3 video occupies 996px by 747px at 1440px. Inset the bottom controls 12px on each side. The 972px seek area is 6px tall with three 4px high chapter segments separated by 4px gaps. Beneath it a 56px row centers the 40px circular `{components.watch-play}` and a 40px volume button. Play has a 50% radius and a translucent black fill. The control row declares a 250ms transition and individual buttons use a 100ms opacity transition.

Use white YouTube Noto for `{components.watch-time}`. Set the elapsed time at weight 500 and the duration at 400 on the same 40px line. The chapter name follows in a rounded control with 16px side padding. The right-hand `{components.watch-options}` group holds autoplay, captions, settings, theater mode and full screen in five 48px by 40px targets. Its 4px side insets bring the total width to 248px.

At 768px the 744px toolbar still shows all five options. At 390px the 366px toolbar drops the chapter label and places a 32px expansion target in a 44px by 40px group. Below the desktop player leave 12px before the 20px title with 28px leading. The channel row uses a 40px avatar and a 40px subscription action.

## Do's and Don'ts

- Use the same guide background for hover and selection and distinguish the current row through weight.
- Let the introductory text wrap before narrowing a phone action.
- Avoid filling an empty feed with decorative tiles.

## Responsive Behavior

| Viewport | Search and guide | Home prompt |
|---|---|---|
| 1440px | Full search and fixed guide | 700px by 100px |
| 768px | 150px field plus submit, guide hidden | 700px by 100px |
| 390px desktop layout | Search icon and account action | 350px by 120px |
| 393px mobile layout | 48px top bar and 57px bottom navigation | 251px search surface below the bar |

Premium reduces its 64px headline to 32px at 390px. The 48px offer button expands to 328px across. Questions can wrap to two 26px lines.

## Iteration Guide

Switch between themes with a selected guide row and a hovered neighbor. Then try a two-line question and check the expansion target stays clear.

## Known Gaps

Home showed an empty signed-out feed. Trending returned to Home. Watch measurements cover one signed-out 4:3 video with visible controls in the light desktop layout. Open settings, seeking, ad controls, full-screen behavior and signed-in subscriptions are outside this entry. Mobile web measurements cover Home. Narrow Premium and Watch dimensions come from resized desktop pages.
