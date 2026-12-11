---
version: "1"
name: Coursera
description: A learning catalog with twin promotional panels, compact ranking lists and course filters.
colors:
  primary: '#0056d2'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#0d0f12'
  text-secondary: '#48546e'
  line: '#c1cbdb'
  surface: '#f2f5fa'
  primary-hover: '#0b408b'
  hover: '#f0f6ff'
  press: '#3c0f8a'
  press-fill: '#f9f5ff'
  panel: '#e9eef7'
  rail: '#e3eeff'
  photo: '#dae1ed'
  tab: '#1c2026'
  hero: '#0048b0'
  blue: '#0060eb'
  navy: '#002457'
  peach: '#fff4e8'
  success: '#e0f4dc'
typography:
  heading:
    fontFamily: Source Sans Pro
    fontSize: 28px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.28px
  heading-mobile:
    fontFamily: Source Sans Pro
    fontSize: 20px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.06px
  body:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  audience:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 600
    lineHeight: 40px
  button:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.14px
  join:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
    letterSpacing: 0.14px
  section:
    fontFamily: Source Sans Pro
    fontSize: 20px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.06px
  list:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: -0.048px
  course:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: -0.042px
  provider:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  caption:
    fontFamily: Source Sans Pro
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  tab:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.14px
  footer:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  catalog:
    fontFamily: Source Sans Pro
    fontSize: 36px
    fontWeight: 600
    lineHeight: 42px
    letterSpacing: -0.18px
  catalog-mobile:
    fontFamily: Source Sans Pro
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.14px
  card-title:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: -0.048px
  degree:
    fontFamily: Source Sans Pro
    fontSize: 44px
    fontWeight: 600
    lineHeight: 52px
    letterSpacing: -0.1px
  degree-mobile:
    fontFamily: Source Sans Pro
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.1px
  filter:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.14px
  degree-white:
    fontFamily: Source Sans Pro
    fontSize: 48px
    fontWeight: 600
    lineHeight: 56px
    letterSpacing: -0.48px
  degree-white-mobile:
    fontFamily: Source Sans Pro
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.32px
rounded:
  mark: 4px
  control: 8px
  card: 16px
  filter: 20px
  panel: 24px
  tab: 32px
  topic: 100px
spacing:
  icon: 4px
  title: 8px
  compact: 12px
  list: 14px
  gap: 16px
  group: 24px
  section: 32px
  footer: 44px
  edge: 48px
components:
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 8px
    height: 36px
  nav-link-hover:
    textColor: '{colors.primary-hover}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 8px
    height: 36px
  audience:
    textColor: '{colors.on-primary}'
    typography: '{typography.audience}'
    padding: 0px 8px
    height: 40px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 36px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 36px
  button-join:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.join}'
    rounded: '{rounded.control}'
    padding: 8px 12px
    height: 36px
  button-join-hover:
    textColor: '{colors.primary-hover}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.join}'
    rounded: '{rounded.control}'
    padding: 8px 12px
    height: 36px
  button-inverse:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 36px
  promotion:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.panel}'
    rounded: '{rounded.panel}'
    padding: 0px
  ranking:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.rail}'
    rounded: '{rounded.control}'
    padding: 14px
  ranking-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.rail}'
    rounded: '{rounded.control}'
    padding: 12px
  row:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.control}'
    padding: 8px
  topic:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.topic}'
    padding: 8px 12px
    height: 38px
  tab:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.tab}'
    padding: 4px 12px
    height: 32px
  tab-selected:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.tab}'
    typography: '{typography.tab}'
    rounded: '{rounded.tab}'
    padding: 4px 12px
    height: 32px
  catalog-card:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 0px
  degree-card:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 0px
  filter:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.filter}'
    rounded: '{rounded.filter}'
    padding: 8px 16px
    height: 36px
  footer:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    padding: 0px
---

## Overview

The homepage opens with two distinct paths for learners and teams. Ranked lists condense the catalog into rows beneath the promotions. The category browser gives courses larger covers, while the degrees page moves filters and program requirements forward.

## Colors

### Actions and labels

`{colors.primary}` with `{colors.on-primary}` marks the filled action. The outlined version pairs a `{colors.primary-hover}` label with `{colors.hover}` on hover and `{colors.press}` with `{colors.press-fill}` on press. Use `{colors.ink}` for titles, `{colors.text-secondary}` for institutions and credentials, and `{colors.tab}` for the selected subject.

### Catalog surfaces

Start with `{colors.canvas}` and separate groups with `{colors.line}`. `{colors.rail}` wraps ranked rows and `{colors.panel}` supports the second promotion. The first promotion runs from `{colors.hero}` at 13% to white at the far edge. Use `{colors.photo}` beneath thumbnails, `{colors.peach}` behind warm degree artwork and `{colors.success}` for the green catalog status. Lower offers use `{colors.blue}` and `{colors.navy}`. End the page with `{colors.surface}`.

## Typography

Source Sans Pro carries the full hierarchy. A 28px promotion uses −0.28px tracking. The 14px course name sits on an 18px line so a 12px credential can fit under it. Use the larger category and degree headings only where a single title leads the page.

| Role | Typeface | Size and line height | Weight |
|---|---|---|---|
| `{typography.heading}` | Source Sans Pro | 28px / 32px | 600 |
| `{typography.heading-mobile}` | Source Sans Pro | 20px / 24px | 600 |
| `{typography.body}` | Source Sans Pro | 16px / 24px | 400 |
| `{typography.nav}` | Source Sans Pro | 14px / 20px | 400 |
| `{typography.audience}` | Source Sans Pro | 16px / 40px | 600 |
| `{typography.button}` | Source Sans Pro | 14px / 20px | 600 |
| `{typography.join}` | Source Sans Pro | 14px / 20px | 700 |
| `{typography.section}` | Source Sans Pro | 20px / 24px | 600 |
| `{typography.list}` | Source Sans Pro | 16px / 20px | 600 |
| `{typography.course}` | Source Sans Pro | 14px / 18px | 600 |
| `{typography.provider}` | Source Sans Pro | 14px / 20px | 400 |
| `{typography.caption}` | Source Sans Pro | 12px / 18px | 400 |
| `{typography.tab}` | Source Sans Pro | 14px / 20px | 600 |
| `{typography.footer}` | Source Sans Pro | 14px / 20px | 400 |
| `{typography.catalog}` | Source Sans Pro | 36px / 42px | 600 |
| `{typography.catalog-mobile}` | Source Sans Pro | 28px / 36px | 600 |
| `{typography.card-title}` | Source Sans Pro | 16px / 20px | 600 |
| `{typography.degree}` | Source Sans Pro | 44px / 52px | 600 |
| `{typography.degree-mobile}` | Source Sans Pro | 32px / 40px | 600 |
| `{typography.filter}` | Source Sans Pro | 14px / 20px | 600 |
| `{typography.degree-white}` | Source Sans Pro | 48px / 56px | 600 |
| `{typography.degree-white-mobile}` | Source Sans Pro | 32px / 40px | 600 |

## Layout

The sticky desktop header combines a 40px audience strip and a 64px main row above a 1px rule. Use 48px page margins. The first two 646 × 298px promotions have a 16px gutter and leave the start of a third in view. The text column takes 307px. Leave 8px between the title, body and action. Below the panels, 20 × 8px indicators identify visible items and 8px dots mark the others.

Three 436px ranking groups fit across the desktop page. Each has 14px padding. White 408 × 80px rows sit 8px apart. Browse uses 324px cards, while Degrees uses 336px cards across a 1408px region.

## Elevation & Depth

The 1px inset action edge follows the label color on the outlined control. Focus on the filled action adds blue and pale blue rings extending to 2px and 3px. Catalog cards use a 1px rule and flat white fill.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.mark}` | 4px | Institution mark |
| `{rounded.control}` | 8px | Buttons and compact course rows |
| `{rounded.card}` | 16px | Catalog and degree cards |
| `{rounded.filter}` | 20px | Degree filters |
| `{rounded.panel}` | 24px | Promotions and search field |
| `{rounded.tab}` | 32px | Subject tabs |
| `{rounded.topic}` | 100px | Category links |

## Components

### Navigation and actions

The selected `{components.audience}` uses a 6px lower rule and reverses on hover. `{components.nav-link-hover}` supplies the same treatment for hover, focus and press on the Degrees link. A 480 × 44px search shell holds a 36px circular action. The header `{components.button-join}` uses 12px side padding and bold text. The 36px `{components.button-primary}` uses 16px and a lighter weight. Its fill switches directly to `{components.button-primary-hover}` and then purple on press. The sticky header wrapper has a 200ms transition.

### Promotions and rankings

Use `{components.button-inverse}` on blue and the filled action on `{components.promotion}`. Within `{components.ranking}`, give each `{components.row}` an 8px inset, a 64px square illustration and a 12px gap to its copy. Stack provider, course name and credential in that order.

### Browse and degrees

A 38px `{components.topic}` leads to a subject. The 32px `{components.tab-selected}` marks a narrower selection. `{components.catalog-card}` holds a 306 × 172px inset cover. `{components.filter}` has a pale 1px edge. The 370px high desktop `{components.degree-card}` places the institution above the program name.

### Footer

The `{components.footer}` starts after the question list. Set links at 14px. Give the legal block a top border and 44px vertical padding. The phone arrangement needs considerably more vertical space.

## Do's and Don'ts

- Keep the provider visually quieter than the course title.
- Preserve the difference between navigation links, subject tabs and filters.
- Avoid fitting a full desktop promotion into a narrow card by shrinking the button.

## Responsive Behavior

| Width | Promotion | Title | Ranking group |
|---|---|---|---|
| 1440px | 646 × 298px | 28px | 436px |
| 768px | 273 × 358px | 20px | 343px |
| 390px | 228 × 319px | 20px | 343px |

The desktop Degrees link appears at 1025px. Compact navigation drops the audience strip and keeps a 64px row with a 1px bottom rule. Promotions move artwork below the action. `{components.ranking-mobile}` has 12px padding. On a phone the catalog title is 28px and the degrees title is 32px. The navy degree banner uses `{typography.degree}` at 44px on desktop. A separate white introduction uses `{typography.degree-white}` at 48px in an 806px column. Its phone title tightens tracking to −0.32px. Degree results narrow to 342px.

## Iteration Guide

Pair a long institution name with a two-line course name. Check the remaining room for the credential. Switch from a wide two-panel layout to the narrow vertical promotion and check the contrast behind its title.

## Known Gaps

Coverage includes the public homepage, category browser and degrees listing. Degree card dimensions refer to the navy banner layout. The homepage retained its light appearance under a dark system preference. The course player, expanded filters, enrollment, personalized results and carousel motion are outside this entry.
