---
version: "1"
name: Recraft
description: A black stage carries oversized lettering and a yellow action. In the plan comparison, violet draws attention
  to the annual savings and the featured subscription.
colors:
  canvas: '#000000'
  ink: '#ffffff'
  primary: '#ffff00'
  on-primary: '#000000'
  surface: '#1b1b1b'
  line: '#434343'
  text-secondary: '#a9a9a9'
  notice: '#6437ff'
  nav-hover: '#191a1a'
  paper: '#ffffff'
  workspace: '#f2f2f2'
  type: '#111111'
  edge: '#ececec'
  track: '#f1f1f1'
  accent: '#8769ff'
  buy: '#111111'
  label: '#ffffff'
  selected: '#ffffff'
  dark-paper: '#292929'
  dark-type: '#f7f7f7'
  dark-track: '#383838'
  dark-accent: '#9175ff'
  dark-selected: '#434343'
  guide: '#1a181e'
  guide-dark: '#e1e0e6'
typography:
  display:
    fontFamily: Gravity Variable
    fontSize: 76px
    fontWeight: 900
    lineHeight: 68.4px
  tablet:
    fontFamily: Gravity Variable
    fontSize: 56px
    fontWeight: 900
    lineHeight: 50.4px
  phone:
    fontFamily: Gravity Variable
    fontSize: 40px
    fontWeight: 900
    lineHeight: 36px
  lead:
    fontFamily: Geist Static
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
  nav:
    fontFamily: Geist Static
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20.8px
    letterSpacing: -0.32px
  action:
    fontFamily: Geist Static
    fontSize: 22px
    fontWeight: 500
    lineHeight: 28.6px
    letterSpacing: -0.22px
  pricing:
    fontFamily: Geist
    fontSize: 32px
    fontWeight: 580
    lineHeight: 36px
    letterSpacing: -0.96px
  plan:
    fontFamily: Geist
    fontSize: 26px
    fontWeight: 580
    lineHeight: 32px
    letterSpacing: -0.91px
  compact:
    fontFamily: Geist
    fontSize: 19px
    fontWeight: 580
    lineHeight: 24px
    letterSpacing: -0.285px
  body:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 450
    lineHeight: 18px
  purchase:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 550
    lineHeight: 18px
  amount:
    fontFamily: Geist
    fontSize: 40px
    fontWeight: 580
    lineHeight: 40px
    letterSpacing: -1.6px
  unit:
    fontFamily: Geist
    fontSize: 12px
    fontWeight: 450
    lineHeight: 16px
  tab:
    fontFamily: Geist
    fontSize: 16px
    fontWeight: 450
    lineHeight: 22px
    letterSpacing: -0.08px
  guide:
    fontFamily: Geist
    fontSize: 36px
    fontWeight: 580
    lineHeight: 40px
    letterSpacing: -1.08px
  search:
    fontFamily: Geist
    fontSize: 14px
    fontWeight: 450
    lineHeight: 24px
  question:
    fontFamily: Geist
    fontSize: 19px
    fontWeight: 580
    lineHeight: 24px
    letterSpacing: -0.285px
  answer:
    fontFamily: Geist
    fontSize: 16px
    fontWeight: 450
    lineHeight: 22px
    letterSpacing: -0.08px
rounded:
  selection: 4px
  stage: 5px
  track: 6px
  control: 8px
  action: 12px
  panel: 16px
spacing:
  rim: 2px
  icon: 5px
  feature: 8px
  actions: 10px
  list: 12px
  inset: 16px
  section: 24px
  gutter: 32px
  bottom: 56px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 64px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 8px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.nav-hover}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 8px
  button-primary:
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 18px 2px
  announcement:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.notice}'
    padding: 8px 16px
  stage:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
    rounded: '{rounded.stage}'
  description:
    typography: '{typography.lead}'
    textColor: '{colors.ink}'
  start:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.action}'
    height: 60px
    padding: 0px 18px 2px
  start-mobile:
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 0px 18px 2px
  pricing-panel:
    textColor: '{colors.type}'
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.panel}'
    padding: 36px 32px
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.type}'
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.type}'
    rounded: '{rounded.control}'
  plan-head:
    typography: '{typography.plan}'
    textColor: '{colors.type}'
    padding: 16px
  amount:
    typography: '{typography.amount}'
    textColor: '{colors.type}'
  interval:
    typography: '{typography.tab}'
    textColor: '{colors.type}'
    backgroundColor: '{colors.track}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 2px
  allowance:
    typography: '{typography.unit}'
    textColor: '{colors.type}'
    backgroundColor: '{colors.track}'
    rounded: '{rounded.track}'
    height: 32px
    padding: 2px
  credit:
    typography: '{typography.unit}'
    textColor: '{colors.type}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.selection}'
    height: 28px
    padding: 0px 8px
  free:
    typography: '{typography.purchase}'
    textColor: '{colors.type}'
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 11px
  paid:
    typography: '{typography.purchase}'
    textColor: '{colors.label}'
    backgroundColor: '{colors.buy}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 12px
  featured:
    typography: '{typography.purchase}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.accent}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 12px
  benefits:
    typography: '{typography.body}'
    textColor: '{colors.type}'
    padding: 16px 16px 24px
  search:
    typography: '{typography.search}'
    textColor: '{colors.guide}'
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.action}'
    height: 36px
    padding: 0px 12px 0px 14px
  workspace-action:
    typography: '{typography.purchase}'
    textColor: '{colors.label}'
    backgroundColor: '{colors.buy}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 12px
  question:
    typography: '{typography.question}'
    textColor: '{colors.type}'
  answer:
    typography: '{typography.answer}'
  guide-title:
    typography: '{typography.guide}'
    textColor: '{colors.guide}'
  guide-title-dark:
    typography: '{typography.guide}'
    textColor: '{colors.guide-dark}'
  workspace:
    backgroundColor: '{colors.workspace}'
  plan-divider:
    backgroundColor: '{colors.edge}'
  dark-panel:
    typography: '{typography.body}'
    textColor: '{colors.dark-type}'
    backgroundColor: '{colors.dark-paper}'
    rounded: '{rounded.panel}'
    padding: 36px 32px
  dark-interval:
    typography: '{typography.tab}'
    textColor: '{colors.dark-type}'
    backgroundColor: '{colors.dark-track}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 2px
  dark-selection:
    backgroundColor: '{colors.dark-selected}'
    rounded: '{rounded.track}'
    height: 44px
  dark-purchase:
    typography: '{typography.purchase}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.dark-accent}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 12px
  dark-context:
    typography: '{typography.unit}'
    textColor: '{colors.text-secondary}'
  dark-divider:
    backgroundColor: '{colors.line}'
---

## Overview

Recraft gives each image room to carry a headline. Anchor the type low in the frame, with a short description and two high-contrast actions below. The subscription view uses a quieter workspace with a separate navigation rail. Its hierarchy comes from weight, rules and the alignment of equivalent rows.

## Colors

### Studio
Use `{colors.canvas}` and `{colors.ink}` for the stage. The primary pair is `{colors.primary}` with `{colors.on-primary}`. The announcement uses `{colors.notice}`. The header lays 75% black over the page and the menu hover adds 10% white. The secondary studio action uses white at 90% opacity.

### Plans
Place `{colors.paper}` over `{colors.workspace}`. Use `{colors.type}` for names and figures. The outline uses the same ink at 7.84%, the selector at 5.88% and rate context at 47.84%. The featured action and edge share `{colors.accent}`.

### Dark plans
Pair `{colors.dark-paper}` with `{colors.dark-type}` and `{colors.dark-accent}`. White contributes 12.16% to edges, 7.06% to tracks and 60% to supporting text. Neutral paid actions reverse to white with dark labels. Opaque swatches represent the resulting surface colors.

## Typography

Gravity Variable uses a weight of 900 throughout the title. The base width axis is 85. One upright word narrows to 62, while two slanted words use widths of 100 and 131.5 with a slant of −16. Keep the line height at 90% of the size. The studio uses Geist Static. Plan headings and documentation use Geist at 580.

| Role | Family | Size / line | Weight | Tracking |
|---|---|---|---|---|
| Display | Gravity Variable | 76px / 68.4px | 900 | normal |
| Tablet | Gravity Variable | 56px / 50.4px | 900 | normal |
| Phone | Gravity Variable | 40px / 36px | 900 | normal |
| Lead | Geist Static | 20px / 24px | 500 | normal |
| Nav | Geist Static | 16px / 20.8px | 500 | -0.32px |
| Action | Geist Static | 22px / 28.6px | 500 | -0.22px |
| Pricing | Geist | 32px / 36px | 580 | -0.96px |
| Plan | Geist | 26px / 32px | 580 | -0.91px |
| Compact | Geist | 19px / 24px | 580 | -0.285px |
| Body | Geist | 14px / 18px | 450 | normal |
| Purchase | Geist | 14px / 18px | 550 | normal |
| Amount | Geist | 40px / 40px | 580 | -1.6px |
| Unit | Geist | 12px / 16px | 450 | normal |
| Tab | Geist | 16px / 22px | 450 | -0.08px |
| Guide | Geist | 36px / 40px | 580 | -1.08px |
| Search | Geist | 14px / 24px | 450 | normal |
| Question | Geist | 19px / 24px | 580 | -0.285px |
| Answer | Geist | 16px / 22px | 450 | -0.08px |

## Layout

The 64px header has 13px side insets and a 16px gap between groups. A 54px announcement precedes the image. At desktop size the copy starts about 52px inside the image, 56px clear of its bottom edge. Leave 10px above the description and 25px above the actions.

A 220px pricing rail leaves 1220px for the main column. Allow 24px vertically and 32px horizontally outside the 16px-radius panel. Inside, use 36px and 32px respectively. Separate adjacent plans by 12px.

- `{spacing.rim}` (2px)
- `{spacing.icon}` (5px)
- `{spacing.feature}` (8px)
- `{spacing.actions}` (10px)
- `{spacing.list}` (12px)
- `{spacing.inset}` (16px)
- `{spacing.section}` (24px)
- `{spacing.gutter}` (32px)
- `{spacing.bottom}` (56px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Studio | White over dark artwork | Title and description |
| Plan | Thin neutral rule | Standard subscription |
| Featured | Two pixels of violet | Pro subscription |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.selection}` | 4px | Credit selection |
| `{rounded.stage}` | 5px | Image frame |
| `{rounded.track}` | 6px | Credit track and active tab |
| `{rounded.control}` | 8px | Header controls and plans |
| `{rounded.action}` | 12px | Hero actions and search |
| `{rounded.panel}` | 16px | Pricing panel |

## Components

### Studio navigation
The 40px triggers have 8px side padding and a 5px gap before their chevron. The yellow header action becomes 90% opaque on hover over 150ms. Its 18px side padding and 2px bottom adjustment also apply to the large action.

### Pricing
Place the monthly and annual choices 8px from the switch. The separate Plans and API selector is 48px high with a 2px inset and a 44px active face. Its selection slides over 200ms. Each plan starts with 16px padding, a name, a 10px gap and a short description above a rule. Align the 40px amount with two lines of 12px billing context. Reserve room for four credit options in a 32px track. Paid actions are 40px high and sit above the benefits. Leave 12px after the list heading and 8px between features.

The Teams plan occupies the first column on the next row. Give the unit price a per-seat label and repeat the allowance track above a full-width workspace action. A centered sales link sits below it. The questions below the comparison use two 506px columns with 19px headings and 16px answers.

### API guide
The desktop guide has a 112px header and a 36px search control. The article starts near x=363px between the topic list and the page outline. Code examples have a 16px radius and a 2px inset. Switch the article heading from `{colors.guide}` to `{colors.guide-dark}` on a dark surface.

### Keyboard and pointer states

Hovering over the studio menu opens it with a 10% white fill. Holding the pointer down keeps that fill. Releasing outside cancels the press. Enter opens the menu and Escape closes it with focus on the trigger. The keyboard outlines compute to `lab(100 0 0) none 3px` on the trigger and `rgb(0, 0, 0) none 3px` on billing. Neither paints a visible outline.

The annual switch is 32 × 20px. Hover and press use the near-black fill at 87.84% opacity. Releasing outside leaves annual billing selected. Switching to monthly changes the track to 7.84% opacity, replaces the annual total with monthly wording and updates all three paid rates. Switching back restores those totals.

## Do's and Don'ts

### Do
- Keep a dark area behind the line of white text.
- Align credit choices across plans even when one tier has no selector.

### Don't
- Avoid applying the display slant to paragraphs or amounts.
- Avoid a yellow purchase action in the pricing panel.

## Responsive Behavior

### Breakpoints

| Width | Studio | Pricing and guide |
|---|---|---|
| 1440px | 1296 × 721px image, 76px display, 60px actions | Three 356px plans. The guide title is 36px. |
| 768px | 744 × 721px image, 56px display, 18px copy and compact menu | Two 322px plans. A 65px header replaces the rail. The guide has 20px side margins. |
| 390px | Full-width 603px image, centered 40px title, 290px copy measure and stacked 48px action | One 326px plan. Names shrink to 19px and prices to 32px. Guide title drops to 30px. |

### Layout transitions

| Width | Home | Plans |
|---|---|---|
| 1440px | 76px title, full menu | Three columns, 32px title |
| 1200px | 56px title, full menu | Two columns, 32px title |
| 1199px | 56px title, compact menu | Two columns, 32px title |
| 1023px | 56px title, compact menu | Two columns, 32px title |
| 1022px | 56px title, compact menu | Two columns, 32px title |
| 767px | 56px title, compact menu | Two columns, 32px title |
| 766px | 56px title, compact menu | Two columns, 26px title |
| 760px | 56px title, compact menu | Two columns, 26px title |
| 759px | 40px title, compact menu | Two columns, 26px title |
| 676px | 40px title, compact menu | Two columns, 26px title |
| 675px | 40px title, compact menu | One column, 26px title |

The home title is 76px at 1440px and 56px at 1439px. The plan grid has three columns at 1272px and two at 1271px. At 1023px the 220px rail remains visible. At 1022px a 65px header takes its place. The studio action drops from 60px to 48px between 760px and 759px.

## Iteration Guide

1. Fit the title by varying individual word widths before changing size.
2. Check the narrow crop against both lines of supporting copy and the action stack.
3. Compare plan titles, price baselines and the position of the action in each column.

## Known Gaps

- The studio retains its black canvas in both device preferences. Pricing and the guide change independently.
- Carousel timing, authenticated editing, checkout and changes to the credit allowance remain unconfirmed.
- Gravity and Geist are named by family. Local substitutes can change line breaks and the range of available axes.
