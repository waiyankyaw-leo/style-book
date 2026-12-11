---
version: "1"
name: Pinterest
description: Pinterest’s public landing page pairs heavy headlines with overlapping images.
colors:
  primary: '#e60023'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#62625b'
  line: '#91918c'
  surface: '#e5e5e0'
  heading: '#211922'
  soft: '#f6f6f3'
  primary-hover: '#cc001f'
  primary-pressed: '#b2001b'
  secondary-hover: '#dadad3'
  secondary-pressed: '#cecec5'
  nav-hover: '#f5f5f380'
  nav-pressed: '#efefe180'
  focus: '#435ee5'
  field-hover: '#85857f'
  overlay: '#24242280'
  footer: '#000000'
  placeholder: '#efefef'
typography:
  heading:
    fontFamily: Pin Sans
    fontSize: 48px
    fontWeight: 900
    lineHeight: 52.8px
    letterSpacing: -0.5px
  heading-mobile:
    fontFamily: Pin Sans
    fontSize: 28px
    fontWeight: 900
  section:
    fontFamily: Pin Sans
    fontSize: 50px
    fontWeight: 700
  feature:
    fontFamily: Pin Sans
    fontSize: 38px
    fontWeight: 700
  body:
    fontFamily: Pin Sans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  nav:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  button:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  compact:
    fontFamily: Pin Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16.8px
  dialog:
    fontFamily: Pin Sans
    fontSize: 28px
    fontWeight: 700
    lineHeight: 30.8px
    letterSpacing: -0.5px
  input:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  label:
    fontFamily: Pin Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 15.6px
  fine:
    fontFamily: Pin Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  signup:
    fontFamily: Pin Sans
    fontSize: 36px
    fontWeight: 700
    lineHeight: 39.6px
    letterSpacing: -0.5px
  business:
    fontFamily: PinterestSansPro
    fontSize: 78px
    fontWeight: 400
    lineHeight: 85.8px
    letterSpacing: -0.546px
  business-mobile:
    fontFamily: PinterestSansPro
    fontSize: 46px
    fontWeight: 400
    lineHeight: 52.9px
rounded:
  action: 16px
  input: 12px
  dialog: 20px
  feature: 32px
  mobile: 24px
  meter: 999px
spacing:
  compact: 6px
  action: 8px
  topic: 12px
  grid: 16px
  panel: 24px
  edge: 32px
  copy: 48px
  section: 100px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  button-primary-pressed:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  button-secondary-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  button-secondary-pressed:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  nav-link-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  nav-link-pressed:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.nav-pressed}'
    typography: '{typography.nav}'
    rounded: '{rounded.action}'
    padding: 8px 16px
    height: 48px
  phone-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.input}'
    padding: 6px 12px
    height: 36px
  field:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.input}'
    rounded: '{rounded.input}'
    padding: 15.8px 11px
    height: 56px
  field-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.input}'
    rounded: '{rounded.input}'
    padding: 15.8px 11px
    height: 56px
  dialog:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.dialog}'
    rounded: '{rounded.dialog}'
    padding: 0px
  topic:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.action}'
    padding: 8px 12px
    height: 48px
  pin:
    backgroundColor: '{colors.placeholder}'
    rounded: '{rounded.action}'
    padding: 0px
  footer:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.footer}'
    typography: '{typography.input}'
    padding: 0px
---

## Overview

The public landing page balances a strong left-aligned invitation against overlapping imagery. A centered introduction leads into alternating feature sections, a registration panel and a black footer. Ideas puts a topic strip above a gallery. Business uses its own header and type scale.

## Colors

Use `{colors.canvas}` for the page, `{colors.ink}` for the invitation and `{colors.heading}` for feature headings. Pair `{colors.primary}` with `{colors.on-primary}` and use `{colors.surface}` for the alternate action. On the landing header the login action is red. On Ideas the sign-up action takes that role. Field hints use `{colors.text-secondary}`. Reserve `{colors.focus}` for a visible keyboard outline.

## Typography

Pin Sans sets the landing title at weight 900 with tight tracking. The introduction uses a slightly larger size at a lighter weight. Keep body lines at 28px and button labels at 19.2px. Business has a separate regular-weight display treatment.

| Token | Size | Use |
|---|---|---|
| `{typography.heading}` | 48px | Landing title |
| `{typography.heading-mobile}` | 28px | Mobile title |
| `{typography.section}` | 50px | Introduction |
| `{typography.feature}` | 38px | Feature heading |
| `{typography.body}` | 20px | Feature description |
| `{typography.nav}` | 16px | Explore link |
| `{typography.button}` | 16px | Account action |
| `{typography.compact}` | 14px | Phone account action |
| `{typography.dialog}` | 28px | Form title |
| `{typography.input}` | 16px | Form value |
| `{typography.label}` | 12px | Field label |
| `{typography.fine}` | 12px | Password guidance |
| `{typography.signup}` | 36px | Mobile registration |
| `{typography.business}` | 78px | Business headline |
| `{typography.business-mobile}` | 46px | Narrow business headline |

## Layout

At 1440px the 80px header has 16px padding. A 619px search surface separates the first destination from links on the right. The invitation starts at x = 150 in a 473px column. Its actions sit 8px apart beside a 522px by 450px image area.

Give the centered introduction 100px above and below. The paragraph spans 700px. Follow it with 550px square illustrations and adjacent descriptions. The final registration panel spans 450px and leaves 24px around its 402px fields. The black footer returns to a 1140px content width with white links and smaller legal text.

## Elevation & Depth

The registration panel casts a 20% black shadow 3px down with a 12px blur above `{colors.overlay}`. Elsewhere the photographs overlap directly. The introduction fades from a warm off-white to transparent.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.action}` | 16px | Buttons and pins |
| `{rounded.input}` | 12px | Form fields |
| `{rounded.dialog}` | 20px | Registration panel |
| `{rounded.feature}` | 32px | Feature artwork |
| `{rounded.mobile}` | 24px | Mobile feature artwork |
| `{rounded.meter}` | 999px | Password meter |

## Components

### Account actions

Use `{components.button-primary}` and `{components.button-secondary}` at 48px with 8px vertical and 16px horizontal padding. The red fill changes to `{colors.primary-hover}` and then `{colors.primary-pressed}`. The neutral counterpart uses `{colors.secondary-hover}` and `{colors.secondary-pressed}`. The transition lasts 85ms. Keyboard focus places a 2px blue outline around a 2px white border.

The `{components.nav-link}` uses the same height. Its label remains black on the translucent `{colors.nav-hover}` and `{colors.nav-pressed}` backgrounds.

### Registration

Keep the label and entered value within the same 56px `{components.field}`. Use a 1px `{colors.line}` edge. Hover changes it to `{colors.field-hover}`. Keyboard focus turns that edge white and adds the blue outline. The password field reserves 74px on the right. Its 8px strength track has a 300ms transition.

### Ideas and Business

Place the 48px `{components.topic}` items inside a 64px strip. At desktop width the Ideas grid starts at x = 98 with five 236px columns and 16px gutters. Clip each `{components.pin}` independently. The same column can place a 148px landscape crop below a portrait.

Business floats a fixed 68px header with a white 52px inner bar. A 78px headline uses 85.8px leading. At 390px the headline drops to 46px with 52.9px leading and the footer grows from 382px to 976px.

## Do's and Don'ts

- Choose the primary action for the current page before assigning the red fill.
- Keep the gallery gutters consistent even when neighboring pictures end at different heights.
- Avoid fitting desktop copy into the phone column by clipping it.

## Responsive Behavior

| Viewport | Header | Landing invitation |
|---|---|---|
| 1440px | 80px with search | 48px title beside imagery |
| 768px | 80px without search | 48px title at a 32px inset |
| 390px desktop layout | 80px, right side clipped | 473px text block extends past the edge |
| 393px mobile layout | 55px with 36px actions | Centered 28px title and 327px stacked actions |

The mobile feature image spans 377px with 24px corners. At 390px Ideas fits two 179px columns between 8px margins with a 16px gutter.

## Iteration Guide

Try a landscape print next to a tall portrait. Check the second row starts independently in each column. At phone width move the invitation under the image and stack its actions.

## Known Gaps

The narrowed desktop home retained oversized content. The mobile layout is a separate view. Both system preferences showed a light home page. The Ideas gallery covers the initial images. Business coverage focuses on the shell and headline. Personal boards, authenticated saving and submitted forms are outside this entry.
