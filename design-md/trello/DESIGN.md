---
version: "1"
name: Trello
description: A pale introduction with a signup row, a bright blue feature band and a navy footer.
colors:
  primary: '#0065ff'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#091e42'
  text-secondary: '#505f79'
  line: '#dfe1e6'
  surface: '#f4f5f7'
  nav: '#172b4d'
  primary-hover: '#0747a6'
  link: '#0052cc'
  notice: '#deebff'
  selected: '#f0f0f0'
  black: '#000000'
  trial: '#e6fcff'
  cyan: '#00b8d9'
  category: '#1868db'
  category-fill: '#e9f2fe'
typography:
  heading:
    fontFamily: Charlie Display
    fontSize: 48px
    fontWeight: 500
    lineHeight: 60px
  heading-tablet:
    fontFamily: Charlie Display
    fontSize: 44px
    fontWeight: 500
    lineHeight: 52px
  heading-mobile:
    fontFamily: Charlie Display
    fontSize: 32px
    fontWeight: 500
    lineHeight: 40px
  body:
    fontFamily: Charlie Text
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
  nav:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav-action:
    fontFamily: Charlie Text
    fontSize: 19.2px
    fontWeight: 400
    lineHeight: 28.8px
  button:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: Charlie Display
    fontSize: 36px
    fontWeight: 500
    lineHeight: 48px
  feature:
    fontFamily: Charlie Display
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  title:
    fontFamily: Charlie Display
    fontSize: 24px
    fontWeight: 500
    lineHeight: 32px
  quotation:
    fontFamily: Charlie Text
    fontSize: 24px
    fontWeight: 400
    lineHeight: 36px
  footer:
    fontFamily: Charlie Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  plan:
    fontFamily: Charlie Display
    fontSize: 16px
    fontWeight: 500
    lineHeight: 21.3333px
  price:
    fontFamily: Charlie Text
    fontSize: 48px
    fontWeight: 400
    lineHeight: 48px
  terms:
    fontFamily: Charlie Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  category:
    fontFamily: Atlassian Sans
    fontSize: 14px
    fontWeight: 653
    lineHeight: 24px
  template:
    fontFamily: Atlassian Sans
    fontSize: 29px
    fontWeight: 653
    lineHeight: 32px
rounded:
  control: 4.8px
  row: 4px
  panel: 8px
spacing:
  caret: 4px
  title: 8px
  field: 12px
  edge: 16px
  choice: 24px
  panel: 32px
  story: 40px
  notice: 80px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 20px 16px 16px
    height: 60px
  nav-link-hover:
    textColor: '{colors.primary}'
    typography: '{typography.nav}'
    padding: 20px 16px 16px
    height: 60px
  button-nav:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.nav-action}'
    padding: 8px 24px
    height: 60px
  button-nav-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.nav-action}'
    padding: 8px 24px
    height: 60px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 11.2px 16px 12.8px
    height: 50px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 11.2px 16px 12.8px
    height: 50px
  button-secondary:
    textColor: '{colors.link}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 11.2px 16px 12.8px
    height: 50px
  email:
    textColor: '{colors.black}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 11.2px 12px 12.8px
    height: 50px
  choice:
    textColor: '{colors.ink}'
    rounded: '{rounded.control}'
    padding: 16px 16px 16px 24px
  choice-selected:
    textColor: '{colors.black}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.control}'
    padding: 16px 16px 16px 24px
  feature-panel:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
    padding: 32px
  story:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    padding: 40px 32px
  trial:
    backgroundColor: '{colors.trial}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 11.2px 16px 12.8px
    height: 50px
  filter:
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 8px 7.2px 8px 40px
    height: 42px
  category:
    textColor: '{colors.category}'
    backgroundColor: '{colors.category-fill}'
    typography: '{typography.category}'
    rounded: '{rounded.row}'
    padding: 4px 12px
    height: 32px
  footer-link:
    textColor: '{colors.on-primary}'
    padding: 16px
---

## Overview

The homepage puts an invitation to try a board next to a phone demonstration. The next sequence pairs a short list of choices with a larger view. Pricing aligns costs and inclusions across plans. Templates moves the browsing choices into a narrow column.

## Colors

### Navigation and signup

`{colors.ink}` carries headings and paragraphs. `{colors.nav}` does double duty as navigation text and footer fill. Use `{colors.primary}` for signup with `{colors.on-primary}` on top. Deepen to `{colors.primary-hover}` on hover and `{colors.link}` on press. Use that same link blue for inline destinations.

### Grouping information

Place the announcement on `{colors.notice}` and the hero on `{colors.surface}`. Lift `{colors.canvas}` panels off the blue band. The selected explanation uses `{colors.selected}` with `{colors.black}` type. `{colors.line}` edges fields and plan columns, with `{colors.text-secondary}` for small billing terms. The trial uses `{colors.trial}` and a `{colors.cyan}` edge. In Templates, pair `{colors.category}` with `{colors.category-fill}`.

## Typography

Use Charlie Display for the heading and Charlie Text for prose. The 20px introduction steps down to 16px in a choice description, then 12px in footer summaries. Prices have a 48px line box, tighter than the equally large homepage title. The template directory introduces Atlassian Sans.

| Role | Typeface | Size and line height | Weight |
|---|---|---|---|
| `{typography.heading}` | Charlie Display | 48px / 60px | 500 |
| `{typography.heading-tablet}` | Charlie Display | 44px / 52px | 500 |
| `{typography.heading-mobile}` | Charlie Display | 32px / 40px | 500 |
| `{typography.body}` | Charlie Text | 20px / 30px | 400 |
| `{typography.nav}` | Charlie Text | 16px / 24px | 400 |
| `{typography.nav-action}` | Charlie Text | 19.2px / 28.8px | 400 |
| `{typography.button}` | Charlie Text | 16px / 24px | 400 |
| `{typography.section}` | Charlie Display | 36px / 48px | 500 |
| `{typography.feature}` | Charlie Display | 20px / 24px | 500 |
| `{typography.detail}` | Charlie Text | 16px / 24px | 400 |
| `{typography.title}` | Charlie Display | 24px / 32px | 500 |
| `{typography.quotation}` | Charlie Text | 24px / 36px | 400 |
| `{typography.footer}` | Charlie Text | 12px / 16px | 400 |
| `{typography.plan}` | Charlie Display | 16px / 21.3333px | 500 |
| `{typography.price}` | Charlie Text | 48px / 48px | 400 |
| `{typography.terms}` | Charlie Text | 12px / 18px | 400 |
| `{typography.category}` | Atlassian Sans | 14px / 24px | 653 |
| `{typography.template}` | Atlassian Sans | 29px / 32px | 653 |

## Layout

The desktop navigation spans 60px. The announcement container measures 1140px with 16px side padding. Align the left half of the introduction to x = 166px. Give the title 538px and leave 8px to the supporting paragraph, then 32px to the signup row. Use a 300px field and 16px before the action. The 1108px feature panel uses 32px padding and a 32px gap.

On Pricing, align four 269px columns. Give each heading 24px top and 16px side padding. The comparison section pairs a 352 × 42px filter with a much wider table.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Selection | 0 8px 16px rgba(9,30,66,0.15) | Selected explanation and feature panels |
| Story | 0 3px 5px rgba(9,30,66,0.2), 0 0 1px rgba(9,30,66,0.31) | Quotation and statistic |

Keep the hero flat so the white email field reads as an input.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 4.8px | Signup and feature choices |
| `{rounded.row}` | 4px | Template categories |
| `{rounded.panel}` | 8px | Feature and story panels |

## Components

### Navigation

The `{components.nav-link}` button leaves 4px for its indicator. `{components.nav-link-hover}` turns blue. A direct pricing link also underlines. Keyboard focus draws a 2px navy outline. `{components.button-nav}` fills the whole row and underlines on hover.

### Open Features menu

At 1440px the Features panel extends 554px below the 60px navigation row. Arrange links in two 478px columns beside a 332px pale violet introduction. Give each link 16px padding, a 16px title on a 24px line and a 12px description on 16px lines. At 390px the white menu fills the screen. Set the five main choices in 358 × 70px rows with 20px labels and 1px dividers. Leave 16px between the filled signup action and outlined login action. Opening Features keeps the 70px top bar, adds Back and stacks the links in one column with the same title and description sizes.

### Signup

Pair `{components.email}` and `{components.button-primary}` at 50px high. The 1px border counts toward that height. The fill and border settle at `{components.button-primary-hover}` over 250ms with ease-out timing. Pressing returns the deeper link blue. Focus adds a 2px navy outline and a translucent 3.2px gray ring. The field has a dark 2px focus outline.

### Feature choices and stories

Keep `{components.choice}` and `{components.choice-selected}` aligned with 24px on the left and 16px on the other sides. The first desktop selection is 348px wide. A white `{components.feature-panel}` carries the demonstration. The story pairs a large quotation with a 364px dark blue `{components.story}` block.

### Plans, templates and footer

The pricing `{components.trial}` has a cyan border. A `{components.category}` in Templates is 240 × 32px and sits below a 40px search box. The main template introduction uses a 2px dashed frame. Footer groups use `{components.footer-link}` with 16px padding, 4px between lines and a compact legal row below.

## Do's and Don'ts

- Keep the header action square and full height.
- Let the field and signup button share a baseline.
- Avoid shrinking the field to fit beside the action on phones.

## Responsive Behavior

| Width | Title | Header | Signup |
|---|---|---|---|
| 1440px | 48px | 60px | Left aligned |
| 768px | 44px | 70px | Centered pair |
| 390px | 32px | 70px | 358px button |

The full navigation action appears at 992px. At 768px the introduction spans 736px. The first feature panel measures 720px wide, falling to 358px on phones. Pricing stacks 326px wide rows at 390px. The footer expands from 229px tall on desktop to 865px on phone.

## Iteration Guide

Start with a long choice description. Change the active item without moving its left edge. Then check where the phone signup replaces the input pair and whether footer summaries remain readable.

## Known Gaps

Coverage includes the homepage, pricing and the visible template directory. Parts of the directory remain wider than the phone viewport. Menu coverage is limited to the signed-out homepage navigation and its Features panel. Directory scrolling, form validation and signed-in boards are outside this entry. The homepage retained its light palette with a dark system preference.
