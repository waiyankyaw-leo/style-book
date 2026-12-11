---
version: "1"
name: Jira
description: A project planning page with a split introduction, rounded signup controls and color-coded reading cards.
colors:
  primary: '#1868db'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#101214'
  text-secondary: '#505258'
  line: '#dddee1'
  surface: '#f8f8f8'
  text: '#292a2e'
  primary-hover: '#123263'
  field: '#8c8f97'
  plan: '#b7b9be'
  blue: '#1558bc'
  sky: '#e9f2fe'
  green: '#4c6b1f'
  mint: '#efffd6'
  orange: '#c75300'
  ochre: '#9e4c00'
  cream: '#fff5d4'
  purple: '#803fa5'
  lilac: '#f8eefe'
  features: '#f0f1f2'
typography:
  heading:
    fontFamily: Charlie Display
    fontSize: 64px
    fontWeight: 500
    lineHeight: 66.56px
    letterSpacing: -1.28px
  heading-tablet:
    fontFamily: Charlie Display
    fontSize: 48px
    fontWeight: 500
    lineHeight: 49.92px
    letterSpacing: -0.96px
  heading-mobile:
    fontFamily: Charlie Display
    fontSize: 44px
    fontWeight: 500
    lineHeight: 45.76px
    letterSpacing: -0.88px
  intro:
    fontFamily: Charlie Text
    fontSize: 20px
    fontWeight: 400
    lineHeight: 31.2px
    letterSpacing: -0.2px
  body:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24.96px
    letterSpacing: -0.16px
  nav:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  button:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
  signup:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  label:
    fontFamily: Charlie Text
    fontSize: 13.7143px
    fontWeight: 500
    lineHeight: 18.2857px
  input:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.8571px
  hint:
    fontFamily: Charlie Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  section:
    fontFamily: Charlie Display
    fontSize: 48px
    fontWeight: 500
    lineHeight: 55.68px
    letterSpacing: -0.96px
  title:
    fontFamily: Charlie Display
    fontSize: 32px
    fontWeight: 500
    lineHeight: 39.68px
  card-title:
    fontFamily: Charlie Display
    fontSize: 24px
    fontWeight: 500
    lineHeight: 29.76px
  tag:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0.3px
  footer:
    fontFamily: Charlie Display
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.42px
  plan:
    fontFamily: Charlie Text
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
  price:
    fontFamily: Charlie Text
    fontSize: 40px
    fontWeight: 700
    lineHeight: 48px
  plan-action:
    fontFamily: Charlie Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  feature:
    fontFamily: Charlie Display
    fontSize: 48px
    fontWeight: 800
    lineHeight: 56px
  pricing:
    fontFamily: Charlie Display
    fontSize: 48px
    fontWeight: 700
    lineHeight: 56px
  terminal:
    fontFamily: Atlassian Mono
    fontSize: 48px
    fontWeight: 500
    lineHeight: 48px
    letterSpacing: -4.8px
rounded:
  tag: 3px
  terminal: 12px
  card: 20px
  field: 21px
  plan: 40px
  pill: 10000px
spacing:
  caption: 4px
  label: 8px
  field: 12px
  text: 16px
  action: 22px
  card: 24px
  column: 32px
  close: 64px
  section: 80px
  integrations: 120px
components:
  nav-link:
    textColor: '{colors.text}'
    typography: '{typography.nav}'
    rounded: '{rounded.tag}'
    padding: 6px 16px 0px
    height: 68px
  nav-link-hover:
    textColor: '{colors.blue}'
    typography: '{typography.nav}'
    rounded: '{rounded.tag}'
    padding: 6px 16px 0px
    height: 68px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 22px
    height: 40px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 22px
    height: 40px
  signup:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.signup}'
    rounded: '{rounded.pill}'
    padding: 10px 22px
    height: 48px
  email:
    textColor: '{colors.text}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.field}'
    padding: 1px 0px
    height: 45px
  input:
    textColor: '{colors.text}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.input}'
    padding: 8px 6px 8px 12px
  provider:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.field}'
    padding: 8px 12px
    height: 40px
  metrics:
    textColor: '{colors.text}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.card}'
    padding: 32px
  resource:
    rounded: '{rounded.card}'
    padding: 0px
  article:
    backgroundColor: '{colors.blue}'
    padding: 24px
  article-label:
    textColor: '{colors.blue}'
    backgroundColor: '{colors.sky}'
    typography: '{typography.tag}'
    rounded: '{rounded.tag}'
    padding: 0px 8px
    height: 18px
  video-label:
    textColor: '{colors.green}'
    backgroundColor: '{colors.mint}'
    typography: '{typography.tag}'
    rounded: '{rounded.tag}'
    padding: 0px 8px
    height: 18px
  report-label:
    textColor: '{colors.ochre}'
    backgroundColor: '{colors.cream}'
    typography: '{typography.tag}'
    rounded: '{rounded.tag}'
    padding: 0px 8px
    height: 18px
  book-label:
    textColor: '{colors.purple}'
    backgroundColor: '{colors.lilac}'
    typography: '{typography.tag}'
    rounded: '{rounded.tag}'
    padding: 0px 8px
    height: 18px
  plan-action:
    textColor: '{colors.ink}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.plan}'
    padding: 8px 24px
    height: 44px
  feature:
    textColor: '{colors.text}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 0px
  footer-link:
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    padding: 0px
---

## Overview

Jira opens with a project promise on the left and a compact form on the right. A demonstration sits below both columns. The rest of the page alternates technical examples with customer evidence and a colorful library. Pricing and Features give comparisons and walkthroughs their own layouts.

## Colors

### Reading and input

Keep `{colors.canvas}` behind the main copy and `{colors.surface}` behind statistics. Use `{colors.ink}` for titles, `{colors.text}` for descriptions and `{colors.text-secondary}` for the alternate sign-in method. Set the field outline in `{colors.field}`, integration tiles in `{colors.line}` and plan boundaries in `{colors.plan}`. The feature sequence sits on `{colors.features}`.

### Actions and resources

`{colors.primary}` carries `{colors.on-primary}` lettering and darkens to `{colors.primary-hover}`. Use `{colors.blue}` for hovered navigation. The same blue pairs with `{colors.sky}` for a blog label. Pair `{colors.green}` with `{colors.mint}` for video, `{colors.ochre}` with `{colors.cream}` on an `{colors.orange}` report, and `{colors.purple}` with `{colors.lilac}` for a book.

## Typography

Set the opening Charlie Display line at medium weight with −1.28px tracking. Charlie Text carries the introduction on a slower 31.2px line. Keep the email hint at 12px. The dark demonstration switches to Atlassian Mono at 48px with −4.8px tracking for its short technical title. The reading cards hold a 24px headline and an uppercase tag with 0.3px tracking.

| Role | Typeface | Size and line height | Weight |
|---|---|---|---|
| `{typography.heading}` | Charlie Display | 64px / 66.56px | 500 |
| `{typography.heading-tablet}` | Charlie Display | 48px / 49.92px | 500 |
| `{typography.heading-mobile}` | Charlie Display | 44px / 45.76px | 500 |
| `{typography.intro}` | Charlie Text | 20px / 31.2px | 400 |
| `{typography.body}` | Charlie Text | 16px / 24.96px | 400 |
| `{typography.nav}` | Charlie Text | 16px / 16px | 400 |
| `{typography.button}` | Charlie Text | 16px / 20px | 500 |
| `{typography.signup}` | Charlie Text | 16px / 24px | 500 |
| `{typography.label}` | Charlie Text | 13.7143px / 18.2857px | 500 |
| `{typography.input}` | Charlie Text | 16px / 22.8571px | 400 |
| `{typography.hint}` | Charlie Text | 12px / 18px | 400 |
| `{typography.section}` | Charlie Display | 48px / 55.68px | 500 |
| `{typography.title}` | Charlie Display | 32px / 39.68px | 500 |
| `{typography.card-title}` | Charlie Display | 24px / 29.76px | 500 |
| `{typography.tag}` | Charlie Text | 16px / 18px | 500 |
| `{typography.footer}` | Charlie Display | 14px / 14px | 400 |
| `{typography.plan}` | Charlie Text | 24px / 30px | 700 |
| `{typography.price}` | Charlie Text | 40px / 48px | 700 |
| `{typography.plan-action}` | Charlie Text | 16px / 20px | 400 |
| `{typography.feature}` | Charlie Display | 48px / 56px | 800 |
| `{typography.pricing}` | Charlie Display | 48px / 56px | 700 |
| `{typography.terminal}` | Atlassian Mono | 48px / 48px | 500 |

## Layout

A sticky 68px header starts with a blue square of the same size. The 1168px text area starts at x = 136px. Leave 80px below the header, then fit 668px of heading beside a 465px form. Allow 16px between title and introduction. Center the 763 × 429px video below. The statistics panel measures 1232px wide with 32px padding and 24px gaps.

The feature route starts with a 461px headline and uses 1152px wide white panels. Inside them, a 576px text half gets 32px padding. The integrations section allows 120px above its content. Pricing uses four 273px columns and a 1092px comparison table.

## Elevation & Depth

Flat fills establish the layers. The email control uses a 1px outline. Resource images and text backgrounds meet without a shadow. The closing invitation reverses the text against near black before the footer returns to white.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.tag}` | 3px | Navigation and resource labels |
| `{rounded.terminal}` | 12px | Dark demonstration heading |
| `{rounded.card}` | 20px | Resource and feature panels |
| `{rounded.field}` | 21px | Work email and identity options |
| `{rounded.plan}` | 40px | Pricing actions |
| `{rounded.pill}` | 10000px | Header and signup actions |

## Components

### Navigation and press

`{components.nav-link}` fills the row, with a 6px top adjustment. `{components.nav-link-hover}` changes text color. Focus draws a 1px automatic outline 2px inside the link. `{components.button-primary}` is 40px tall. The 48px `{components.signup}` spans the form. Both reserve 2px for a transparent border and ease into `{components.button-primary-hover}` over 150ms. Press scales the control to 97% in 100ms. Focus adds a 2px blue outline with a 4px offset.

### Open Features menu

At 1440px the white Features panel opens 4px below the header. Give the 264 × 180px panel a 15px radius and 40px padding. Set its three links in regular 14px type in 20px rows with 20px gaps. At 390px the menu fills the screen. Align a 294 × 44px signup action and the main choices 48px from the left edge. Use bold 14px labels in 56px rows for expandable choices and 49px rows for direct links. Opening Features replaces the main choices with the same three links, starting 88px from the left and 40px apart from row to row. Keep Back and Close above the list.

### Email

Place the label 4px above `{components.email}`. The 45px shell wraps `{components.input}` with 12px left padding. Keep the short hint below the shell. Leave 16px after the hint before signup and follow with a divider and a 40px `{components.provider}`.

### Reading library

Each desktop `{components.resource}` is 316px wide with a square picture. `{components.article}` supplies 24px of padding and 16px gaps. Repeat that spacing for video, reports and books. The 18px `{components.article-label}` uses 8px horizontal padding. Its companion `{components.video-label}` and `{components.book-label}` use the card hue for text. `{components.report-label}` uses a deeper orange.

### Pricing and footer

Use a 2px ink outline on the 44px `{components.plan-action}`. Keep the top corners on the outside columns. The recommendation strip is 22px high. The footer groups `{components.footer-link}` under 13px headings, then sets language selection and legal links apart below.

## Do's and Don'ts

- Align the first line of the label with the top region of the title.
- Use color pairs consistently across resource types.
- Avoid replacing the signup pill with the smaller pricing control.

## Responsive Behavior

| Width | Title | Form | Statistics |
|---|---|---|---|
| 1440px | 64px | 465px | 1232px wide |
| 768px | 48px | 256px | 648px wide |
| 390px | 44px | 326px | 326px wide |

Category links appear at 1024px. Tablet keeps the two columns and a 24px gutter. On a phone, keep the 68px header and place the form under the paragraph with 32px page margins. The pricing plan narrows to 270px. Features uses a 40px introduction at this width.

## Iteration Guide

Fit a two-line email hint at tablet width. Check that the next action follows the hint and that its focus ring remains clear. Then check the outside corners of the plan table after stacking.

## Known Gaps

These measurements cover the public Jira landing, pricing and features pages. A dark device preference retained the light introduction. Menu coverage is limited to the signed-out homepage navigation and its Features panel. Expanded comparisons, submitted forms, signed-in projects and issue editors are outside this entry.
