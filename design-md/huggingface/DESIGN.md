---
version: "1"
name: Hugging Face
description: Hugging Face is a platform for sharing machine learning models, datasets and apps. A dark introduction opens onto a searchable
  community directory.
colors:
  primary: '#101828'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  canvas-dark: '#0b0f19'
  ink: '#000000'
  ink-dark: '#e5e7eb'
  text-secondary: '#99a1af'
  line: '#e5e7eb'
  line-dark: '#141c2e'
  surface: '#f3f4f6'
  surface-dark: '#1e2939'
  shortcut-ink: '#99a1af'
  shortcut-ink-dark: '#6a7282'
  hero: '#0b0f19'
  hero-dark: '#10182899'
  hero-copy: '#d1d5dccc'
  hero-line: '#4a5565'
  hero-link: '#e5e7eb'
  group: '#ffffff66'
  group-dark: '#10182866'
  card-line: '#f3f4f6'
  card-line-dark: '#141c2e'
  card-start: '#ffffff'
  card-start-dark: '#101623'
  card-end: '#ffffff'
  card-end-dark: '#0b0f19'
  card-hover-mid: '#f9fafb'
  card-hover-mid-dark: '#101623'
  card-hover-end: '#f3f4f6'
  card-hover-end-dark: '#101623'
  search-hover: '#d1d5dc'
  search-hover-dark: '#1e2939'
  search-focus: '#c6d2ff'
  search-focus-dark: '#364153'
  account-hover: '#ffffff'
  account-hover-ink: '#000000'
  account-line: '#00000000'
  account-line-dark: '#141c2e'
  clear: '#00000000'
typography:
  heading:
    fontFamily: Source Sans Pro
    fontSize: 48px
    fontWeight: 700
    lineHeight: 48px
  heading-mobile:
    fontFamily: Source Sans Pro
    fontSize: 36px
    fontWeight: 700
    lineHeight: 40px
  lead:
    fontFamily: Source Sans Pro
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  lead-mobile:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: Source Sans Pro
    fontSize: 30px
    fontWeight: 700
    lineHeight: 36px
  column:
    fontFamily: Source Sans Pro
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
  body:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: Source Sans Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  button-mobile:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  link-mobile:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  shortcut:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  repository:
    fontFamily: IBM Plex Mono
    fontSize: 15.04px
    fontWeight: 400
    lineHeight: 24px
  metadata:
    fontFamily: Source Sans Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 17.5px
  app-description:
    fontFamily: Source Sans Pro
    fontSize: 13.4px
    fontWeight: 400
    lineHeight: 18.4px
rounded:
  shortcut: 4px
  control: 8px
  group: 12px
  account: 15px
  action-mobile: 20px
  action: 21px
  hero: 25px
spacing:
  inline: 8px
  rows: 10px
  group: 12px
  actions: 14px
  edge: 16px
  grid: 24px
  intro: 56px
  hero: 80px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.account}'
    padding: 4px 12px
    height: 30px
  button-hero:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.clear}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 0px 21.6px
    height: 42px
  button-hero-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.clear}'
    typography: '{typography.button-mobile}'
    rounded: '{rounded.action-mobile}'
    padding: 0px 21.6px
    height: 40px
  search:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.body}'
    rounded: '{rounded.control}'
    padding: 0px 12px
    height: 36px
  shortcut:
    textColor: '{colors.shortcut-ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.shortcut}'
    rounded: '{rounded.shortcut}'
    padding: 0px 6px
    height: 16px
  hero:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hero}'
    typography: '{typography.heading}'
    rounded: '{rounded.hero}'
    padding: 80px
    height: 620px
  hero-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hero}'
    typography: '{typography.heading-mobile}'
    rounded: '{rounded.hero}'
    padding: 56px 0px 0px
    height: 670px
  directory:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.group}'
    typography: '{typography.column}'
    rounded: '{rounded.group}'
    padding: 12px
  repository:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card-start}'
    typography: '{typography.repository}'
    rounded: '{rounded.control}'
    padding: 8px
    height: 62px
---

## Overview

Hugging Face gives visitors two ways in. People with a project in mind can start in the header search. Everyone else gets a large invitation to explore apps or browse models, followed by parallel lists of models, interactive projects and datasets. The typography changes from a large welcome to compact, consistently aligned technical names.

## Colors

In light mode the white page frames a navy hero. Its headline stays white, with supporting copy in a cool gray at 80% opacity. Keep the link lighter than the copy and the pill edge darker. In dark mode the canvas takes on the deep navy and the hero uses a translucent layer of the account button color.

Use `{colors.ink}` for ordinary text and `{colors.text-secondary}` for activity figures and search hints. The shortcut has its own foreground and surface pair. Group backgrounds use 40% opacity so the page still shows through. In dark mode start each model row with a slightly lighter navy and fade to the canvas by its midpoint.

## Typography

Set the opening headline in bold sans serif at 48px with matching leading. Use 18px on 28px lines for its supporting paragraph. Below the hero, category headings retain that size and gain semibold weight. Larger editorial sections use bold 30px text on 36px lines.

Use the monospace family for repository names at 15.04px on 24px lines and keyboard hints at 12px on 16px lines. Return to the sans serif for 14px activity figures with 17.5px leading. App descriptions use 13.4px text on 18.4px lines. This keeps the technical identifiers easy to pick out among the surrounding prose.

## Layout

At 1440px, center a 1280px wrapper with 16px side padding. The 64px header row, hero and directory share a left edge 96px from the viewport. Leave 56px between the header boundary and the 1248px by 620px hero. Inset its left column by 80px, with the mark above a 512px headline and paragraph.

Divide the directory into 400px columns with 24px gaps. Leave 20px between a category heading and its group. Inside each group use 12px padding and 10px between rows. A 376px model row leaves room for a full line of metadata below the name.

## Elevation & Depth

The search trigger has a black inset shadow at 5% opacity, offset down 2px with 4px blur. Give repository cards a lighter visual edge with a 1px downward shadow, 2px blur and the same opacity.

The hero pill combines black shadows at 10% opacity. Use a 20px vertical offset with 25px blur and −5px spread, then an 8px offset with 10px blur and −6px spread. A horizontal highlight fades from transparent edges to 5% white in the middle. Hover removes the drop shadows and raises the center highlight to 10%.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.shortcut}` | 4px | Keyboard hint |
| `{rounded.control}` | 8px | Search trigger and model row |
| `{rounded.group}` | 12px | Directory group |
| `{rounded.account}` | 15px | Ends of the account pill |
| `{rounded.action-mobile}` | 20px | Ends of the mobile hero pill |
| `{rounded.action}` | 21px | Ends of the desktop hero pill |
| `{rounded.hero}` | 25px | Outer hero panel |

Pill radii describe the visible semicircular ends. Keep each radius at half the control height when the label changes width.

## Components

| Component | Edge color |
|---|---|
| `{components.button-primary}` | `{colors.account-line}` |
| `{components.button-hero}` | `{colors.hero-line}` |
| `{components.button-hero-mobile}` | `{colors.hero-line}` |
| `{components.search}` | `{colors.line}` |
| `{components.repository}` | `{colors.card-line}` |

- **Search.** Use a 360px by 36px button in the desktop header. Place the hint and shortcut inside a 1px border with 12px side padding and an 8px gap. Hover changes the border to `{colors.search-hover}`. Keyboard focus adds a 1px inset ring in `{colors.search-focus}` while preserving the inset shadow.
- **Account action.** Set white text on a navy pill with 12px horizontal padding. On hover use black text and a black edge on white in either theme. Preserve the native keyboard outline with a 1px offset.
- **Hero actions.** Pair a 42px outlined pill with an underlined browse link. Use 21.6px side padding in the pill and keep its base transparent so the highlight reads against the panel. Use the regular body face for the link. Keep native focus visible on the pill.
- **Model row.** Give the entire 62px row a link target. Place the monospace identifier above the activity line inside 8px padding and a 1px edge. Hover in light mode shifts from white through a pale gray midpoint to a slightly darker right edge. In dark mode the leading navy spreads across the row. Keyboard focus outlines the link.
- **App row.** Use a title and a short description in the same vertical space as the adjacent model rows. Keep the second line available for a plain-language account of what the app does.

## Do's and Don'ts

- Do align the category titles and first rows across the desktop directory.
- Do preserve punctuation and case in repository names.
- Don't turn the shortcut hint into a competing action.
- Don't apply the account pill’s solid fill to the translucent hero action.

## Responsive Behavior

At 768px the hero spans 736px. Center the 512px headline, use 36px type with 40px leading and stack the directory groups vertically. At 390px keep 16px outer gutters. The search trigger contracts to 266px, the shortcut disappears and the navigation condenses.

The phone hero is 358px wide and 670px high with 56px top padding. Center the mark and title. Give the 16px paragraph 24px leading and 24px side padding. Keep both actions on one line, reducing the pill to 40px high with a 14px label. The directory retains its inner padding and the model rows become 334px wide.

## Iteration Guide

Begin with real-looking identifiers of different lengths and a short description for each demo. Align their second lines before adjusting the hero. Check whether a visitor can distinguish search, account access and discovery at a glance. Tab through the header and first card in both themes, then review the stacked sequence at phone width.

## Known Gaps

The pale search hint and shortcut label have low contrast on light surfaces. Use a darker label if these carry essential instructions.

This entry covers the public landing page and resting search trigger. Search results, repository detail views, upload workflows and signed-in account controls are outside its scope.
