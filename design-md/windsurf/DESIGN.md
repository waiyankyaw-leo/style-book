---
version: "1"
name: Windsurf
description: Windsurf now opens Devin Desktop. A small product heading leaves room for a wide session board. Pricing
  pairs large amounts with compact monospaced billing labels.
colors:
  canvas: '#fcfcfc'
  surface: '#f8f8f8'
  ink: '#191919'
  primary: '#000000'
  on-primary: '#ffffff'
  text-secondary: '#7d7d7d'
  quiet: '#a3a3a3'
  line: '#ebebeb'
  accent: '#317cff'
  close: '#ff544e'
  minimize: '#ffbb00'
  expand: '#00c926'
  docs-title: '#181a1e'
  docs-copy: '#515357'
  docs-dark: '#141414'
  docs-title-dark: '#dfe2e6'
  docs-copy-dark: '#a0a2a6'
  docs-heading: '#26292d'
typography:
  heading:
    fontFamily: skandia
    fontSize: 36px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: -1.08px
  body:
    fontFamily: skandia
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
    letterSpacing: -0.16px
  button:
    fontFamily: skandia
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: skandia
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  account:
    fontFamily: skandia
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  notice:
    fontFamily: geistMono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.36px
  session:
    fontFamily: inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  task:
    fontFamily: inter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
  filter:
    fontFamily: inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  time:
    fontFamily: inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  pricing:
    fontFamily: skandia
    fontSize: 64px
    fontWeight: 400
    lineHeight: 70.4px
    letterSpacing: -1.92px
  plan:
    fontFamily: skandia
    fontSize: 32px
    fontWeight: 400
    lineHeight: 38.4px
    letterSpacing: -0.64px
  amount:
    fontFamily: skandia
    fontSize: 64px
    fontWeight: 400
    lineHeight: 70.4px
    letterSpacing: -1.92px
  period:
    fontFamily: geistMono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
    letterSpacing: 0.36px
  comparison:
    fontFamily: skandia
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
    letterSpacing: -0.16px
  heading-phone:
    fontFamily: skandia
    fontSize: 32px
    fontWeight: 400
    lineHeight: 38.4px
    letterSpacing: -0.96px
  pricing-tablet:
    fontFamily: skandia
    fontSize: 52px
    fontWeight: 400
    lineHeight: 57.2px
    letterSpacing: -1.56px
  pricing-phone:
    fontFamily: skandia
    fontSize: 40px
    fontWeight: 400
    lineHeight: 44px
    letterSpacing: -1.2px
  plan-phone:
    fontFamily: skandia
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28.8px
    letterSpacing: -0.48px
  docs-title:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.9px
  docs-title-phone:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.75px
  docs-heading:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  docs-copy:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  cloud:
    fontFamily: skandia
    fontSize: 36px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: -1.08px
rounded:
  small: 4px
  row: 6px
  task: 8px
  window: 10px
  guide: 16px
  pill: 200px
spacing:
  segment: 4px
  account: 6px
  feature: 8px
  unit: 10px
  nav: 12px
  benefits: 14px
  gutter: 16px
  action: 20px
  plan: 24px
  download: 27px
  group: 32px
  selector: 40px
  section: 60px
  stage: 100px
components:
  header:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 52px
    padding: 12px 60px
  header-small:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 60px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 28px
    padding: 1px 12px
  header-action:
    typography: '{typography.account}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 28px
    padding: 0px 12px 1px
  login:
    typography: '{typography.account}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 28px
    padding: 0px 12px 1px
  page-title:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  description:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 0px 20px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 0px 20px
  notice:
    typography: '{typography.notice}'
    textColor: '{colors.accent}'
    rounded: '{rounded.small}'
    height: 74px
    padding: 12px
  window:
    typography: '{typography.session}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.window}'
  sidebar:
    typography: '{typography.session}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
  task:
    typography: '{typography.task}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.task}'
    padding: 10px 12px
  view:
    typography: '{typography.task}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.row}'
    padding: 0px 10px
  filter:
    typography: '{typography.filter}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    height: 28px
    padding: 0px 8px 0px 12px
  window-close:
    backgroundColor: '{colors.close}'
    rounded: '{rounded.pill}'
    height: 12px
  window-minimize:
    backgroundColor: '{colors.minimize}'
    rounded: '{rounded.pill}'
    height: 12px
  window-expand:
    backgroundColor: '{colors.expand}'
    rounded: '{rounded.pill}'
    height: 12px
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
  selector:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    height: 46px
    padding: 4px
  selected:
    typography: '{typography.body}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 0px 20px
  option:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 0px 20px
  plan-featured:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.small}'
    padding: 24px
  plan-card:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.small}'
    padding: 24px
  plan-name:
    typography: '{typography.plan}'
    textColor: '{colors.quiet}'
  amount:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  cadence:
    typography: '{typography.period}'
    textColor: '{colors.quiet}'
  feature:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
  divider:
    backgroundColor: '{colors.line}'
    height: 1px
  comparison:
    typography: '{typography.comparison}'
    textColor: '{colors.ink}'
    padding: 20px 16px 16px
  comparison-action:
    typography: '{typography.account}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 12px
  doc-title:
    typography: '{typography.docs-title}'
    textColor: '{colors.docs-title}'
  doc-title-dark:
    typography: '{typography.docs-title}'
    textColor: '{colors.docs-title-dark}'
  doc-panel:
    typography: '{typography.docs-copy}'
    textColor: '{colors.docs-copy}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.guide}'
    padding: 20px 24px
  doc-panel-dark:
    typography: '{typography.docs-copy}'
    textColor: '{colors.docs-copy-dark}'
    backgroundColor: '{colors.docs-dark}'
    rounded: '{rounded.guide}'
    padding: 20px 24px
  doc-heading:
    typography: '{typography.docs-heading}'
    textColor: '{colors.docs-heading}'
  doc-heading-dark:
    typography: '{typography.docs-heading}'
    textColor: '{colors.on-primary}'
---

## Overview

Windsurf now opens Devin Desktop. Its pricing link leads to Devin plans and its model guide opens in Devin Docs. The product page uses a compact introduction above an expansive session board. Pricing moves the emphasis to the amount. A single blue line identifies the team plan while the individual offers carry neutral edges.

## Colors

### Product and pricing

- **Canvas** (`{colors.canvas}`): Page and desktop window.
- **Surface** (`{colors.surface}`): Session sidebar and title bar.
- **Ink** (`{colors.ink}`): Headings and selected segment.
- **Primary** (`{colors.primary}`): Primary actions and navigation.
- **On primary** (`{colors.on-primary}`): Action text and white panels.
- **Text secondary** (`{colors.text-secondary}`): 56% ink on the page, rounded to sRGB.
- **Quiet** (`{colors.quiet}`): 40% ink on white for the alternate tier and billing unit.
- **Line** (`{colors.line}`): 8% black over white.
- **Accent** (`{colors.accent}`): Feature checks, notice edge and task markers.

### Window controls

- **Close** (`{colors.close}`): First control.
- **Minimize** (`{colors.minimize}`): Second control.
- **Expand** (`{colors.expand}`): Third control.

### Model guide

- **Docs title** (`{colors.docs-title}`): Light article title.
- **Docs copy** (`{colors.docs-copy}`): Light recommendation text.
- **Docs dark** (`{colors.docs-dark}`): Dark recommendation background.
- **Docs title dark** (`{colors.docs-title-dark}`): Dark article title.
- **Docs copy dark** (`{colors.docs-copy-dark}`): Dark recommendation text.
- **Docs heading** (`{colors.docs-heading}`): Light recommendation heading.

## Typography

Skandia sets a modest 36px product title with 3% negative tracking. Cloud uses the same treatment with a shorter introduction. Pricing nearly doubles the title size and repeats that scale in the amount. Keep plan names a step smaller with 2% negative tracking. Geist Mono labels use positive tracking and uppercase. Inside the app illustration, Inter switches to 13px for tasks and 12px for metadata. The documentation uses Inter at reading size.

| Role | Family | Size / line | Weight | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | skandia | 36px / 43.2px | 400 | -1.08px |
| `{typography.body}` | skandia | 16px / 22.4px | 400 | -0.16px |
| `{typography.button}` | skandia | 16px / 24px | 400 | normal |
| `{typography.nav}` | skandia | 14px / 19.6px | 400 | normal |
| `{typography.account}` | skandia | 14px / 21px | 400 | normal |
| `{typography.notice}` | geistMono | 12px / 18px | 400 | 0.36px |
| `{typography.session}` | inter | 13px / 18px | 400 | normal |
| `{typography.task}` | inter | 13px / 18px | 500 | normal |
| `{typography.filter}` | inter | 12px / 16px | 500 | normal |
| `{typography.time}` | inter | 12px / 16px | 400 | normal |
| `{typography.pricing}` | skandia | 64px / 70.4px | 400 | -1.92px |
| `{typography.plan}` | skandia | 32px / 38.4px | 400 | -0.64px |
| `{typography.amount}` | skandia | 64px / 70.4px | 400 | -1.92px |
| `{typography.period}` | geistMono | 12px / 16.8px | 400 | 0.36px |
| `{typography.comparison}` | skandia | 16px / 22.4px | 500 | -0.16px |
| `{typography.heading-phone}` | skandia | 32px / 38.4px | 400 | -0.96px |
| `{typography.pricing-tablet}` | skandia | 52px / 57.2px | 400 | -1.56px |
| `{typography.pricing-phone}` | skandia | 40px / 44px | 400 | -1.2px |
| `{typography.plan-phone}` | skandia | 24px / 28.8px | 400 | -0.48px |
| `{typography.docs-title}` | Inter | 36px / 40px | 600 | -0.9px |
| `{typography.docs-title-phone}` | Inter | 30px / 36px | 600 | -0.75px |
| `{typography.docs-heading}` | Inter | 16px / 24px | 600 | normal |
| `{typography.docs-copy}` | Inter | 16px / 24px | 400 | normal |
| `{typography.cloud}` | skandia | 36px / 43.2px | 400 | -1.08px |

## Layout

### Desktop and Cloud

A 1400px outer frame has 60px side insets. Desktop adds 16px inside the 1280px content strip. At 1440px the title begins at x=96, y=140. The 478.5px copy block leaves 16px below the title and 27px before the action. The opposite corner holds a 268 × 74px notice. Leave 100px between the action and the 1248 × 675px illustration. Cloud keeps the left edge, shortens the copy to one line and starts a 1248px illustration at y=355.

### Plan comparison

The title starts at y=188. Leave 60px before the selector and 40px from its bottom to the panels. Center the team pair in 960px with a 16px gap. Switching to individual plans expands the group to 1280px with three equal columns. The lower comparison has a 36px title, a 295px feature column and five columns near 197px. Each column header uses 20px top padding, 16px on other sides and a compact 32px action.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Tier | 1px solid rgb(0 0 0 / 8%) | Keep comparison edges quiet |
| Task | 0 1px 2px rgb(0 0 0 / 5%) | Session ticket and selected board view |
| Window | 0 10px 15px -3px rgb(0 0 0 / 10%), 0 -1px 6px -2px rgb(0 0 0 / 5%) | Separate desktop from the backdrop |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.small}` | 4px | Notice and plan panels |
| `{rounded.row}` | 6px | Selected view and session rows |
| `{rounded.task}` | 8px | Task and view switcher |
| `{rounded.window}` | 10px | Desktop shell |
| `{rounded.guide}` | 16px | Documentation panels |
| `{rounded.pill}` | 200px | Navigation and capsule controls |

Links and board filters use a 200px radius. Account actions, billing choices and the main action use effectively unlimited radii. Their visible ends match the link curvature. The top of the window crop rounds at 8px around the 10px shell.

## Components

### Header and product action

A 52px desktop bar includes 12px vertical padding around 28px links. The three account controls sit 6px apart. Hovering a navigation link places 6% black behind it. Pricing uses a 150ms color transition. The filled header, product and team actions retain their black fill and move to 80% opacity on hover. The phone download notice uses 4% black, an 8% edge and 40% ink.

Keyboard focus on the Desktop pricing link draws a 2px black outline inset by 2px. Holding the pointer down retains the 6% black hover fill. Dragging away and releasing restores transparency and keeps the focus outline. At 390px Escape closes the open menu and returns visible focus to the toggle.

### Session board

The desktop window begins 35px from the left and 49px from the top of the scene. The 307px sidebar takes about 26% of the window. Use 12px traffic lights and a 31px title bar. The view row uses 10px vertical and 16px horizontal insets. Place 28px outlined filters below it. A three-column board holds white tickets with 10px vertical and 12px horizontal padding. A 7px blue dot sits beside the title and the status rests along the lower edge.

### Pricing

The 393.38 × 46px selector has a white surface, a 1px edge and 4px inset. Each choice is 36px high. Changing the audience transfers the dark fill and white label to the selected half. Panels use a 1px outline, 24px padding and 32px between the title, price group, action and list. The amount sits 10px from the billing unit. Reserve two 22.4px lines for the description, 16px below the amount. Use 42px high actions spanning the available 422px in the desktop pair. Each benefit has a 20px check, an 8px gap to text and 14px to the next benefit.

The unselected Individual tab stays transparent with 56% ink through hover and press. Keyboard focus draws a 1px automatic outline in #101010 with no offset. Releasing outside cancels the press. Selecting Individual changes its fill to #191919 and its label to white. Returning to the team view restores the original colors.

### Documentation

A 112px header sits above three columns at desktop width. The middle reading area is about 689px wide. The 36px title uses a 600 weight. Recommendation panels carry a 1px edge at 10% opacity, 20px vertical and 24px horizontal padding, with 16px between icon and text. Dark preference gives these panels a charcoal fill, white heading and lighter body copy.

## Do's and Don'ts

- Give the desktop scene more area than the introductory copy.
- Align plan actions across columns by reserving two lines for descriptions.
- Keep the blue checks unfilled and the selector ends round.
- Avoid applying the pricing type scale to ordinary product headings.
- Keep the documentation theme separate from the light marketing surfaces.

## Responsive Behavior

### Breakpoints

| Width | Board width | Team tier | Individual tier |
|---|---|---|---|
| 1440px | 1248px | 472px | 416px |
| 768px | 688px | 336px | 218.66px |
| 390px | 350px | 350px | 350px |

At 1024px the full header is 52px tall, the board spans 872px and the two pricing panels are 444px wide. At 1023px the header switches to a 60px compact row, the board spans 943px and each panel occupies 463.5px. The pricing heading drops from 64px to 52px.

At 768px the outlined announcement occupies a 568px row above the title. The board starts 60px after the action. Pricing retains two or three columns with a 52px amount. At 767px the announcement disappears, the product title becomes 32px and team pricing stacks with a 40px heading. At 640px each selector tab still spans 191.69px. At 639px each tab shrinks to 159.53px and the download action gives way to a desktop notice and sign-up link. They share a row at 400px. At 390px these actions stack 10px apart. The board scales as a unit. Pricing uses 20px margins, a 329px switcher with 14px labels, 24px plan names and 40px amounts in one column. The model guide heading drops to 30px.

## Iteration Guide

Set the 52px navigation and 36px title first. Check the illustration against the 1248px inner width before aligning the notice. For plans, lay out the narrower team pair first, then expand the grid for individuals. Test the longest label at 768px. Increase contrast for small text in working interfaces where the low-opacity originals are hard to read.

## Known Gaps

This entry covers the current destinations of the Windsurf links. Historical Windsurf pages and the installed editor are outside its scope. The Desktop, Cloud and pricing pages stayed light with dark preference. Both documentation themes are represented. The example darkens low-contrast labels, including the 40% ink plan name. The examples use original tasks, illustrative prices and local font fallbacks. Signed-in sessions, billing flows and keyboard behavior beyond the navigation and pricing selector remain unverified.
