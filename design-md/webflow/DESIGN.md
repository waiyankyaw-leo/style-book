---
version: "1"
name: Webflow
description: A wide white page pairs tightly set headlines with blue actions. Fine rules join the site plans, while a
  separate panel holds the team offer.
colors:
  canvas: '#ffffff'
  ink: '#080808'
  primary: '#146ef5'
  on-primary: '#ffffff'
  surface: '#f0f0f0'
  line: '#d8d8d8'
  text-secondary: '#5a5a5a'
  nav-hover: '#1366e2'
  primary-hover: '#0055d4'
  canvas-dark: '#080808'
  ink-dark: '#ffffff'
  line-dark: '#363636'
  surface-dark: '#171717'
  text-secondary-dark: '#ababab'
  nav-hover-dark: '#3b89ff'
typography:
  display:
    fontFamily: WF Visual Sans Variable
    fontSize: 80px
    fontWeight: 600
    lineHeight: 83.2px
    letterSpacing: -0.8px
  display-tablet:
    fontFamily: WF Visual Sans Variable
    fontSize: 58.4px
    fontWeight: 600
    lineHeight: 60.736px
    letterSpacing: -0.584px
  display-phone:
    fontFamily: WF Visual Sans Variable
    fontSize: 46.25px
    fontWeight: 600
    lineHeight: 48.1px
    letterSpacing: -0.4625px
  lead:
    fontFamily: WF Visual Sans Variable
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
  lead-phone:
    fontFamily: WF Visual Sans Variable
    fontSize: 17.75px
    fontWeight: 400
    lineHeight: 26.625px
  plan:
    fontFamily: WF Visual Sans Variable
    fontSize: 24px
    fontWeight: 500
    lineHeight: 38.4px
  plan-tablet:
    fontFamily: WF Visual Sans Variable
    fontSize: 21.6px
    fontWeight: 500
    lineHeight: 34.56px
  plan-phone:
    fontFamily: WF Visual Sans Variable
    fontSize: 20.25px
    fontWeight: 500
    lineHeight: 32.4px
  amount:
    fontFamily: WF Visual Sans Variable
    fontSize: 32px
    fontWeight: 600
    lineHeight: 38.4px
  amount-tablet:
    fontFamily: WF Visual Sans Variable
    fontSize: 26px
    fontWeight: 600
    lineHeight: 31.2px
  amount-phone:
    fontFamily: WF Visual Sans Variable
    fontSize: 22.625px
    fontWeight: 600
    lineHeight: 27.15px
  body:
    fontFamily: WF Visual Sans Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  button:
    fontFamily: WF Visual Sans Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
    letterSpacing: -0.16px
  nav:
    fontFamily: WF Visual Sans Variable
    fontSize: 15.9808px
    fontWeight: 500
    lineHeight: 19.177px
    letterSpacing: -0.159808px
  switch:
    fontFamily: WF Visual Sans Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 25.6px
  feature:
    fontFamily: WF Visual Sans Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  announcement:
    fontFamily: WF Visual Sans Variable
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22.4px
rounded:
  control: 4px
  group: 8px
  switch: 32px
spacing:
  frequency: 6px
  feature: 8px
  action: 16px
  plan: 24px
  column: 32px
  band: 80px
  phone: 20.25px
  tablet: 21.6px
components:
  divider:
    backgroundColor: '{colors.line}'
  divider-dark:
    backgroundColor: '{colors.line-dark}'
  header-dark:
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.canvas-dark}'
    height: 68px
  secondary-dark:
    typography: '{typography.button}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.surface-dark}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 51.2px
  billing-dark:
    typography: '{typography.feature}'
    textColor: '{colors.text-secondary-dark}'
  nav-dark-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-hover-dark}'
    height: 67px
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 68px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    height: 67px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-hover}'
    height: 67px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 51.2px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 51.2px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 51.2px
  selector:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.control}'
    padding: 1.6px 8px
  page-title:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
  feature-intro:
    typography: '{typography.lead}'
    textColor: '{colors.ink}'
  plan-group:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.group}'
  platform:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.group}'
  plan-title:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
  plan-rate:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  unit:
    typography: '{typography.plan}'
    textColor: '{colors.text-secondary}'
  billing:
    typography: '{typography.feature}'
    textColor: '{colors.text-secondary}'
  plan-list:
    typography: '{typography.feature}'
    textColor: '{colors.ink}'
    padding: 24px
  toggle:
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.switch}'
    height: 24px
    width: 42px
---

## Overview

Webflow gives a single short statement the left side of a wide canvas. A compact paragraph and two actions follow it. A horizontal sequence of projects crosses both page margins. The design feature page moves the headline to the right and leaves the first column for the subject.

## Colors

### Page and panels

Use `{colors.canvas}` behind `{colors.ink}` and `{colors.text-secondary}`. Separate related plans with `{colors.line}`. Reserve `{colors.surface}` for the quieter action and platform panel.

### Actions

Set `{colors.on-primary}` on `{colors.primary}`. The action darkens to `{colors.primary-hover}`, while a navigation link takes `{colors.nav-hover}`.

### Dark appearance

Use `{colors.canvas-dark}`, `{colors.surface-dark}` and `{colors.line-dark}` in ascending order of brightness. Pair `{colors.ink-dark}` with `{colors.text-secondary-dark}`. Links brighten to `{colors.nav-hover-dark}`. Keep the blue action and its white label unchanged.

## Typography

WF Visual Sans Variable carries the page from headline to feature list. The 80px heading advances 83.2px per line. Both the 24px plan name and the heavier 32px price occupy a 38.4px line.

### Hierarchy

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| display | WF Visual Sans Variable | 80px | 600 | 83.2px | -0.8px |
| display-tablet | WF Visual Sans Variable | 58.4px | 600 | 60.736px | -0.584px |
| display-phone | WF Visual Sans Variable | 46.25px | 600 | 48.1px | -0.4625px |
| lead | WF Visual Sans Variable | 20px | 400 | 30px | normal |
| lead-phone | WF Visual Sans Variable | 17.75px | 400 | 26.625px | normal |
| plan | WF Visual Sans Variable | 24px | 500 | 38.4px | normal |
| plan-tablet | WF Visual Sans Variable | 21.6px | 500 | 34.56px | normal |
| plan-phone | WF Visual Sans Variable | 20.25px | 500 | 32.4px | normal |
| amount | WF Visual Sans Variable | 32px | 600 | 38.4px | normal |
| amount-tablet | WF Visual Sans Variable | 26px | 600 | 31.2px | normal |
| amount-phone | WF Visual Sans Variable | 22.625px | 600 | 27.15px | normal |
| body | WF Visual Sans Variable | 16px | 400 | 25.6px | normal |
| button | WF Visual Sans Variable | 16px | 500 | 19.2px | -0.16px |
| nav | WF Visual Sans Variable | 15.9808px | 500 | 19.177px | -0.159808px |
| switch | WF Visual Sans Variable | 16px | 500 | 25.6px | normal |
| feature | WF Visual Sans Variable | 14px | 400 | 22.4px | normal |
| announcement | WF Visual Sans Variable | 14px | 500 | 22.4px | normal |

## Layout

At 1440px the pricing container runs from x72 to x1368. The homepage leaves 5% on either side of the available content width. Limit the opening paragraph to about 407px. Leave 24px after the headline and 32px before the two actions. A 248px project image sits inside a 312px slot.

### Pricing grid

Place a 948px group of three equal columns beside a 316px platform column with 32px between them. A 68px billing strip separates the pricing heading from the groups. Begin the group titles 80px below its bottom rule.

### Spacing

| Token | Distance |
|---|---|
| frequency | 6px |
| feature | 8px |
| action | 16px |
| plan | 24px |
| column | 32px |
| band | 80px |
| phone | 20.25px |
| tablet | 21.6px |

## Elevation & Depth

Keep panels flat. The blue hover state combines two black shadows at 0 1px 1px with 8% and 20% opacity, then white inset highlights at 0 6px 12px and 0 1px 1px with 12% and 20% opacity.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 4px | Main actions and compact selector |
| `{rounded.group}` | 8px | Outside of a pricing group |
| `{rounded.switch}` | 32px | Track around the billing thumb |

## Components

### Navigation and actions

A one-pixel rule closes the 68px header. Center the links vertically. Pad the main action by 16px vertically and 24px horizontally. Transition color and shadow over 300ms with cubic-bezier(.455,.03,.515,.955). Keyboard focus draws a solid 2px blue outline.

### Pricing

Set the billing switch to 42 by 24px and leave 6px beside each label. Give the title and price blocks 24px top and side insets. Keep 8px between title and description. Align the action rows across the group and separate each feature list with a 1px rule. The short billing note uses the same 14px scale as the features.

### Design feature

Start the headline at x515 on desktop. Follow it with a 20px introduction on a 30px line. Arrange three image panels beneath it, using white 24px headings.

### Interaction states

The Pricing link keeps its blue hover color while pressed. Dragging off the link and releasing cancels navigation. Keyboard focus draws a 2px blue outline with a 2px gap. On a 360px screen the menu trigger measures 36 by 38px. Escape closes the menu and returns focus to that trigger.

The yearly switch uses a white 21px thumb with a 1.5px inset. Space moves the thumb 18px left and changes the track from #146ef5 to #5a5a5a for monthly billing. Pressing without releasing on the switch leaves the annual selection in place. A second Space restores it.

## Do's and Don'ts

- Keep the two main actions on one baseline while space permits.
- Keep the platform offer distinct from the joined plans.
- Avoid individual shadows or rounded inner corners between plan columns.

## Responsive Behavior

### Breakpoints

| Width | Opening type and navigation | Pricing and features |
|---|---|---|
| 1440px | 80px title and full 68px navigation | Three joined plans and a fourth beside them |
| 768px | 58.4px title and compact header | Three plans across with 21.6px insets. Two feature panels across |
| 390px | 46.25px title and centered actions | One plan per row with 20.25px insets. One feature panel per row |

### Layout transitions

At 1276px the platform plan shares the first row. At 1275px it moves below the three site plans. The full navigation collapses from 992px to 991px. From 768px to 767px the homepage title changes from left aligned to centered and the three site plans become a single column. The homepage heading scales continuously through 58.4px at 768px and 74.8571px at 1280px.

## Iteration Guide

Start with the longest plan description. Align the price baselines before adding the feature rows. Check both appearances with the secondary action beside the blue button. Keep the design introduction readable when it moves below the subject.

## Known Gaps

The editor, signed-in workspaces, checkout and account plan changes are outside this guide. Project art and prices are illustrative. The project strip supports horizontal scrolling. Exact intermediate layout thresholds and font substitution metrics can vary.
