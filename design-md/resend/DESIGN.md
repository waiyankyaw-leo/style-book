---
version: "1"
name: Resend
description: Large serif headlines sit above quiet gray copy on black. Thin outlines divide the plans, with mint
  checks beside each included feature.
colors:
  canvas: '#000000'
  ink: '#f0f0f0'
  text-secondary: '#a1a4a5'
  primary: '#0d0d0d'
  on-primary: '#ffffff'
  primary-hover: '#e6e6e6'
  surface: '#151619'
  line: '#212629'
  plan: '#ecedef'
  check: '#2daa6e'
  docs-heading: '#161616'
  docs-body: '#3e3e3e'
  night-heading: '#dedede'
  night-body: '#9e9e9e'
typography:
  display:
    fontFamily: domaine
    fontSize: 96px
    fontWeight: 400
    lineHeight: 96px
    letterSpacing: -0.96px
  phone:
    fontFamily: domaine
    fontSize: 64px
    fontWeight: 400
    lineHeight: 64px
    letterSpacing: -0.64px
  lead:
    fontFamily: Inter Website
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  phone-lead:
    fontFamily: Inter Website
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  nav:
    fontFamily: Inter Website
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  compact:
    fontFamily: Inter Website
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  button:
    fontFamily: Inter Website
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  pricing:
    fontFamily: domaine
    fontSize: 76.8px
    fontWeight: 400
    lineHeight: 76.8px
    letterSpacing: -0.768px
  plan:
    fontFamily: aBCFavorit
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.8px
  amount:
    fontFamily: Inter Website
    fontSize: 36px
    fontWeight: 400
    lineHeight: 61.2px
    letterSpacing: -0.9px
  benefit:
    fontFamily: Inter Website
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  tick:
    fontFamily: Inter Website
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  docs:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.9px
  intro:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 600
    lineHeight: 31.9999px
    letterSpacing: -0.6px
  search:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  guide:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
rounded:
  menu: 6px
  control: 16px
  thumb: 10px
spacing:
  track: 4px
  tabs: 8px
  cards: 12px
  actions: 16px
  button-inset: 20px
  panel: 24px
  copy-actions: 32px
  group: 48px
  title-inset: 64px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 58px
  menu:
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.menu}'
    height: 44px
    padding: 12px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    height: 58px
    padding: 4px 16px
  header-action:
    typography: '{typography.compact}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  header-action-hover:
    typography: '{typography.compact}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  headline:
    typography: '{typography.display}'
    textColor: '{colors.on-primary}'
  hero-copy:
    typography: '{typography.lead}'
    textColor: '{colors.text-secondary}'
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 0px 20px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 0px 20px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 0px 20px
  button-secondary-hover:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    rounded: '{rounded.control}'
    height: 48px
    padding: 0px 20px
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
  tab-active:
    typography: '{typography.compact}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  tab:
    typography: '{typography.compact}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  track:
    backgroundColor: '{colors.line}'
    height: 4px
  thumb:
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.thumb}'
    height: 20px
  volume:
    typography: '{typography.tick}'
    textColor: '{colors.text-secondary}'
  plan-card:
    typography: '{typography.benefit}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.control}'
    padding: 24px
  plan-title:
    typography: '{typography.plan}'
    textColor: '{colors.plan}'
    height: 64px
  price:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  allowance:
    typography: '{typography.benefit}'
    textColor: '{colors.ink}'
    height: 84px
    padding: 16px 0px
  inclusion:
    textColor: '{colors.check}'
  feature:
    typography: '{typography.benefit}'
    textColor: '{colors.text-secondary}'
  plan-action:
    typography: '{typography.compact}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  article:
    typography: '{typography.docs}'
    textColor: '{colors.docs-heading}'
    backgroundColor: '{colors.on-primary}'
  article-copy:
    typography: '{typography.intro}'
    textColor: '{colors.docs-body}'
  article-dark:
    typography: '{typography.docs}'
    textColor: '{colors.night-heading}'
    backgroundColor: '{colors.canvas}'
  article-dark-copy:
    typography: '{typography.intro}'
    textColor: '{colors.night-body}'
  guide-heading:
    typography: '{typography.section}'
    textColor: '{colors.docs-heading}'
  guide-link:
    typography: '{typography.guide}'
    textColor: '{colors.docs-body}'
---

## Overview

Resend pairs a two-line serif title with a dark dimensional object. The introduction sits off center on desktop. Pricing centers the headline and gives more space to the usage scale and the four plans. Documentation switches to a narrow reading column.

## Colors

### Marketing

- **Canvas** (`{colors.canvas}`): Background and hovered button label.
- **Ink** (`{colors.ink}`): Primary copy and rates.
- **Text secondary** (`{colors.text-secondary}`): Navigation, summary and feature text.
- **Primary** (`{colors.primary}`): Dark endpoint of the action surface on black.
- **On primary** (`{colors.on-primary}`): Main action label and range thumb.
- **Primary hover** (`{colors.primary-hover}`): White overlay at ninety percent on black.
- **Surface** (`{colors.surface}`): Selected message category on black.
- **Line** (`{colors.line}`): Card and allowance rules.
- **Plan** (`{colors.plan}`): Plan heading over black.
- **Check** (`{colors.check}`): Included feature icon on black.

### Documentation

- **Docs heading** (`{colors.docs-heading}`): Light title.
- **Docs body** (`{colors.docs-body}`): Light introduction.
- **Night heading** (`{colors.night-heading}`): Dark title.
- **Night body** (`{colors.night-body}`): Dark introduction.

## Typography

The display face is named domaine. Its leading matches the point size and tracking is minus one percent. The diagonal title fill moves from white at 30% to half-opacity white at the opposite corner. Inter Website sets most controls and rates. aBCFavorit gives plan names a compact silhouette. Documentation uses Inter throughout.

| Role | Family | Size / line | Weight | Tracking | Use |
|---|---|---|---|---|---|
| `{typography.display}` | domaine | 96px / 96px | 400 | -0.96px | Opening headline |
| `{typography.phone}` | domaine | 64px / 64px | 400 | -0.64px | Phone headline |
| `{typography.lead}` | Inter Website | 18px / 27px | 400 | normal | Hero description |
| `{typography.phone-lead}` | Inter Website | 16px / 28px | 400 | normal | Compact description |
| `{typography.nav}` | Inter Website | 14px / 20px | 500 | normal | Desktop navigation |
| `{typography.compact}` | Inter Website | 14px / 20px | 600 | normal | Header and plan buttons |
| `{typography.button}` | Inter Website | 16px / 24px | 600 | normal | Primary action |
| `{typography.pricing}` | domaine | 76.8px / 76.8px | 400 | -0.768px | Pricing title |
| `{typography.plan}` | aBCFavorit | 16px / 24px | 400 | -0.8px | Tier label |
| `{typography.amount}` | Inter Website | 36px / 61.2px | 400 | -0.9px | Monthly price |
| `{typography.benefit}` | Inter Website | 14px / 22.4px | 400 | normal | Feature list |
| `{typography.tick}` | Inter Website | 12px / 16px | 400 | normal | Usage tick |
| `{typography.docs}` | Inter | 36px / 40px | 600 | -0.9px | Article title |
| `{typography.intro}` | Inter | 18px / 28px | 400 | normal | Article lead |
| `{typography.section}` | Inter | 24px / 31.9999px | 600 | -0.6px | Quickstart heading |
| `{typography.search}` | Inter | 14px / 24px | 400 | normal | Search prompt |
| `{typography.guide}` | Inter | 16px / 24px | 600 | normal | Guide name |

## Layout

### Introduction
A 1280px container leaves 24px inside each edge. The copy block uses 544px including a 64px left inset. Two 96px lines and 12px bottom padding make a 204px heading. Follow with 8px of space, two lines of copy and a 32px gap before the action row. At 1440 × 1000 the section measures 950px high.

### Comparison
Center the 672px scale above four 299px columns with 12px gaps. Each 24px inset and 1px outline leaves 249px for content. A 64px name area holds the label at its top. Separate the figure, allowance, list and action by 24px. The desktop row measures about 658px high.

### Spacing

- `{spacing.track}` (4px)
- `{spacing.tabs}` (8px)
- `{spacing.cards}` (12px)
- `{spacing.actions}` (16px)
- `{spacing.button-inset}` (20px)
- `{spacing.panel}` (24px)
- `{spacing.copy-actions}` (32px)
- `{spacing.group}` (48px)
- `{spacing.title-inset}` (64px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Canvas | Black with directional light | Opening illustration |
| Action | 0 1px 3px rgb(0 0 0 / 10%) | Resting button |
| Hover | 0 3px 32px rgb(255 255 255 / 18%) | Outer layer of the bright button |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.menu}` | 6px | Phone menu control |
| `{rounded.control}` | 16px | Buttons, tabs and plan cards |
| `{rounded.thumb}` | 10px | Half the diameter of the round usage thumb |

## Components

### Navigation and controls
The 58px navigation uses 16px horizontal link padding. At 390px the menu opens on black with a full-width action. Escape left the menu open. The close control dismissed it. A pricing link keeps its gray label on the homepage. The secondary hero action changes from gray to off-white on hover. Give primary controls a 2px white rim at 5% opacity. The 104-degree fill runs from rgba(253,253,253,.05) at 5% to rgba(240,240,228,.1). Hover adds a 90% white surface beneath it and changes the text to black in 200ms. Shadow layers at 4px, 14px and 32px soften the edge. Translucent color tokens show the result over black.

### Focus and press
Keyboard focus adds a 90% white surface and a black label to the primary action. Its focus ring extends 4px in white at 30% opacity. A pointer press keeps the hover treatment. Dragging away and releasing restores the dark surface. The pricing link keeps its gray label and adds a 2px rgba(217,237,255,.25) ring on keyboard focus.

### Usage selector
Place two 40px tabs 8px apart, with rgba(24,25,28,.88) behind the active label. Leave 24px before the 20px thumb. The rail uses rgba(217,237,254,.145) and occupies the center 4px. Align nine ticks beneath it with a 16px gap.

Selecting Marketing emails changes the scale from email volume to contacts. Three plans replace the four transactional plans. The selected 40px tab uses a 2px outer ring in the same translucent charcoal on keyboard focus. Switching back restores the original scale and four columns.

### Plans
Use a flat 1px outline. The tier name is rgba(252,253,255,.937). The price and period share a single 36px run. Center the included volume and any extra rate in an 84px band between two horizontal rules. Each list row has an 18px icon in rgba(67,254,164,.67) and an 8px text gap. Space rows 12px apart and anchor the 40px action below.

### Documentation
A 56px top bar sits above a 264px navigation column. Start article text at x = 412px on desktop with a 576px introduction. The title and summary retain their metrics when switching themes. On phones the article title drops to 30px with 36px leading.

## Do's and Don'ts

### Do
- Leave space between the heading and the illustration.
- Keep the amount and billing period on one line.
### Don't
- Avoid filling plan surfaces with the selected tab color.
- Avoid using display lettering for the documentation title.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1440px | Two-column hero | The copy starts at 168px. Four 299px plans fill 1232px. |
| 1024px | Four plans | At 1023px the plans stack while the header links remain visible. |
| 768px | Smaller artwork alongside the title | Retain 96px type and reduce link padding to 8px. Stack 720px plans. |
| 767px | Compact menu and stacked hero | The headline changes from 96px to 64px. Artwork sits above the centered copy. At 390px the volume labels use 10px type with 15px leading. |
| 390px | Artwork above centered copy | A 76px header contains a 44px menu. Stack 342px actions and cards. Shorten volume labels. |

## Iteration Guide

1. Fit the two lines in the 480px text column.
2. Test the narrowest usage labels and the longest plan name.
3. Compare the article summary against both reading surfaces.

## Known Gaps

- The homepage and pricing remain black under both color preferences. Only the documentation example changes themes.
- Animation frames, signed-in sending, individual slider positions and checkout are outside this guide. Local font substitutions can change title width.
