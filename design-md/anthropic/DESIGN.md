---
version: "1"
name: Anthropic
description: A cream research homepage with a mixed serif and sans introduction, full-width media and inset announcement cards.
colors:
  primary: '#30302e'
  on-primary: '#faf9f5'
  canvas: '#faf9f5'
  ink: '#141413'
  text-secondary: '#5e5d59'
  line: '#e8e6dc'
  surface: '#f5f4ed'
  nav-ink: '#3d3d3a'
  card-edge: '#dedcd1'
  media: '#141413'
  focus: '#154c92'
  focus-media: '#90c3f6'
  pause: '#262624'
typography:
  heading:
    fontFamily: anthropicSerif
    fontSize: 40.7843px
    fontWeight: 400
    lineHeight: 50.9804px
    letterSpacing: -0.407843px
  lead:
    fontFamily: anthropicSans
    fontSize: 40.7843px
    fontWeight: 600
    lineHeight: 50.9804px
    letterSpacing: -0.407843px
  heading-mobile:
    fontFamily: anthropicSerif
    fontSize: 25px
    fontWeight: 400
    lineHeight: 32.5px
    letterSpacing: -0.25px
  lead-mobile:
    fontFamily: anthropicSans
    fontSize: 25px
    fontWeight: 600
    lineHeight: 32.5px
    letterSpacing: -0.25px
  display:
    fontFamily: anthropicSerif
    fontSize: 66.821px
    fontWeight: 500
    lineHeight: 66.821px
  display-mobile:
    fontFamily: anthropicSerif
    fontSize: 35.2263px
    fontWeight: 500
    lineHeight: 39.4535px
  body:
    fontFamily: anthropicSans
    fontSize: 14.6863px
    fontWeight: 400
    lineHeight: 22.0294px
  body-mobile:
    fontFamily: anthropicSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  button:
    fontFamily: anthropicSans
    fontSize: 16.6863px
    fontWeight: 400
    lineHeight: 25.53px
  button-mobile:
    fontFamily: anthropicSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24.48px
  nav:
    fontFamily: anthropicSans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20.02px
    letterSpacing: 0.13px
  metadata:
    fontFamily: anthropicSans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20.02px
    letterSpacing: 0.13px
  card-title:
    fontFamily: anthropicSans
    fontSize: 21.3725px
    fontWeight: 700
    lineHeight: 26.7157px
  card-title-mobile:
    fontFamily: anthropicSans
    fontSize: 20px
    fontWeight: 700
    lineHeight: 25px
  caption:
    fontFamily: anthropicSans
    fontSize: 21.3725px
    fontWeight: 400
    lineHeight: 30.9902px
  caption-mobile:
    fontFamily: anthropicSans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 29px
  menu-mobile:
    fontFamily: anthropicSans
    fontSize: 30px
    fontWeight: 600
    lineHeight: 38px
rounded:
  square: 0px
  icon: 8px
  control: 10px
  card: 16px
  pill: 999999px
spacing:
  icon: 8px
  pair: 12px
  grid: 16px
  action: 24px
  card: 32px
  section: 48px
  edge: 80px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 36px
  button-primary-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-mobile}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 36px
  button-read:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 36px
  button-announcement:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.line}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 20px 12px 24px
    height: 36px
  nav-link:
    textColor: '{colors.nav-ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 28px
  nav-menu:
    textColor: '{colors.nav-ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 8px 12px 8px 16px
    height: 28px
  menu-toggle:
    textColor: '{colors.nav-ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.icon}'
    padding: 8px
    height: 28px
  announcement:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.body}'
    rounded: '{rounded.card}'
    padding: 32px
  video-control:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.pause}'
    rounded: '{rounded.control}'
    padding: 0px
    height: 36px
---

## Overview

Anthropic opens with a statement of purpose. The first sentence carries the visual weight, then a serif explanation continues on the same line. A full-width feature interrupts the text before the page returns to a quieter grid of announcements.

## Colors

The canvas and the lettering over media share `{colors.canvas}`. Use `{colors.ink}` for the opening statement and article titles. Warm `{colors.surface}` separates the cards from the page and fills the small navigation pills.

Use `{colors.primary}` for the product action and the copy inside cards. Dates and categories recede to `{colors.text-secondary}`. The navigation outline doubles as the fill of the card action. Its own edge is a step darker at `{colors.card-edge}`.

## Typography

| Role | Token | Use |
|---|---|---|
| Opening | `{typography.lead}` | Semibold anthropicSans for the premise |
| Continuation | `{typography.heading}` | Regular anthropicSerif with matching size, tracking and line height |
| Feature | `{typography.display}` | Centered serif title at medium weight |
| Caption | `{typography.caption}` | Sans explanation above the action pair |
| Article | `{typography.card-title}` | Bold linked title above regular `{typography.body}` |
| Date | `{typography.metadata}` | Small label on the category baseline |

Keep the opening runs inline. Their shared tracking changes to −0.25px on phones. The feature title has a separate scale and uses equal type size and line height on desktop.

## Layout

At 1440px the header is 84px high. A centered 170 × 24px wordmark divides the navigation. The statement occupies 1265px between 80px margins in the available page width. Leave 48px above and below it. The media reaches both edges and centers a 518px caption above the actions.

Return to the statement margins for the cards. Three 411px columns with 16px gaps leave 347px for each card’s contents after padding. Align the bottom actions across the row even when one title wraps.

## Elevation & Depth

The header, articles and actions rest flat. A charcoal layer at 30% opacity separates the moving image from the light title. Hover adds a sharp 1px spread in the action’s fill color with no blur or displacement. Color, edge and spread transition over 200ms with ease-in-out timing.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Full-width feature |
| `{rounded.icon}` | 8px | Search and menu squares |
| `{rounded.control}` | 10px | Reading, product and playback controls |
| `{rounded.card}` | 16px | Announcement panels |
| `{rounded.pill}` | 999999px | Fully rounded navigation ends |

## Components

### Feature actions

Place `{components.button-read}` before `{components.button-primary}`, separated by `{spacing.pair}`. Both center their labels in a fixed 36px box with matching 1px borders. Keep the declared padding inside that height. The product action uses charcoal and the reading action reverses to cream. Both receive a 2px `{colors.focus-media}` keyboard outline with 4px clearance. Anchor the 36px square `{components.video-control}` near the lower right.

### Navigation

The 28px `{components.nav-link}` has equal horizontal insets. The disclosure variant `{components.nav-menu}` reduces the trailing inset to 12px and leaves 4px for separation from its icon. On hover the news link takes `{colors.line}` and ink text. Keyboard focus uses a 2px `{colors.focus}` outline offset by 4px.

### Announcement

Start `{components.announcement}` with the related-item control, category and date. Follow with the linked title, a summary and supporting document rows. Stretch `{components.button-announcement}` across the inner width. Its 24px leading and 20px trailing insets accommodate the arrow. Hover deepens the fill to `{colors.card-edge}` and the text to ink. Its keyboard outline matches the news link.

## Do's and Don'ts

- Let the explanation wrap naturally after the opening sentence. Avoid a forced paragraph break between faces.
- Keep dates close to their categories and align document actions along the card bottoms.
- Reserve the pale blue outline for media. Use the deeper blue on cream.

## Responsive Behavior

| Viewport | Statement size | Article arrangement |
|---|---|---|
| 1440px | 40.7843px | Three 411px cards |
| 1024px | 34.5307px | Single 913px card per row |
| 768px | 30.6824px | Single 657px card per row |
| 390px | 25px | Single 326px card per row |

The phone header retains its height and switches to a 35 × 24px mark. The product pill and square utilities remain visible. Opening the menu places 30px semibold links on 38px lines at the 32px page inset.

The feature caption narrows to 294px. Its actions stay side by side with 16px labels. Cards retain 32px padding, leaving 262px for the title, summary and bottom action.

## Iteration Guide

Try a short and a wrapping title in adjacent cards. Check the action baseline, then stack the cards and check the date row at 262px. Tab across both feature actions and back to the lighter article surface to compare focus contrast.

## Known Gaps

The homepage uses a light page palette with a local dark media treatment. A separate dark page theme, signed-in product screens and exact layout switch points are outside this entry.
