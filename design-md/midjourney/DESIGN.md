---
version: "1"
name: Midjourney
description: An image discovery workspace with a narrow side rail, a pill switch for media types and a separate reading layout for comparing
  subscriptions.
colors:
  primary: '#ff3d1f1a'
  on-primary: '#ff3d1fe6'
  canvas: '#fcfcfd'
  ink: '#2e3038'
  text-secondary: '#73798c'
  icon: '#454954'
  icon-dark: '#aaaebb'
  active: '#f2330d'
  surface: '#f1f2f4'
  primary-hover: '#ff3d1f33'
  login-hover: '#abafba4d'
  line: '#e3e4e8'
  rail-active: '#ff3d1f'
  rail-text: '#0f1013'
  tile: '#ebecef'
  prompt: '#fcfcfc'
  canvas-dark: '#0d0e12'
  ink-dark: '#ebecef'
  rail-text-dark: '#e3e4ee'
  surface-dark: '#292c32'
  tile-dark: '#16181d'
  prompt-dark: '#1e1f25'
  secondary-dark: '#747a8b'
  help-identity: '#212121'
  help-hover: '#121212'
  search-line: '#e6e8eb'
  search-hover: '#dfe3e6'
  footer: '#061434'
  footer-hover: '#030919'
typography:
  compact-heading:
    fontFamily: DM Sans
    fontSize: 30px
    fontWeight: 600
    lineHeight: 41.25px
  phone:
    fontFamily: DM Sans
    fontSize: 13px
    fontWeight: 490
    lineHeight: 19.5px
  rail-label:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 490
    lineHeight: 24px
  heading:
    fontFamily: DM Sans
    fontSize: 36px
    fontWeight: 600
    lineHeight: 49.5px
  lead:
    fontFamily: DM Sans
    fontSize: 24px
    fontWeight: 100
    lineHeight: 33px
  identity:
    fontFamily: DM Sans
    fontSize: 18px
    fontWeight: 490
    lineHeight: 27px
    letterSpacing: 0.45px
  body:
    fontFamily: DM Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  table-head:
    fontFamily: DM Sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 22.5px
  table-cell:
    fontFamily: DM Sans
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  nav:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 490
    lineHeight: 21px
  button:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21px
rounded:
  tile: 2px
  phone: 8px
  prompt: 12px
  pill: 9999px
spacing:
  switch-gap: 2px
  switch-inset: 4px
  mode-block: 6px
  account: 8px
  cell: 12px
  sort-gap: 16px
components:
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 8px
  login-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.login-hover}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 8px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    height: 33px
    padding: 6px 12px
  sort:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    height: 21px
    padding: 0px
  rail-link:
    typography: '{typography.rail-label}'
    textColor: '{colors.rail-text}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 7px 12px
  rail-selected:
    typography: '{typography.rail-label}'
    textColor: '{colors.rail-active}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 7px 12px
  gallery-tile:
    backgroundColor: '{colors.tile}'
    rounded: '{rounded.tile}'
  prompt:
    backgroundColor: '{colors.prompt}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.prompt}'
    height: 52px
  phone-link:
    typography: '{typography.phone}'
    textColor: '{colors.icon}'
    rounded: '{rounded.phone}'
    height: 48px
  phone-current:
    typography: '{typography.phone}'
    textColor: '{colors.active}'
    rounded: '{rounded.phone}'
    height: 48px
  article-compact:
    typography: '{typography.compact-heading}'
    textColor: '{colors.ink}'
  help-link:
    textColor: '{colors.help-identity}'
  help-link-hover:
    textColor: '{colors.help-hover}'
  footer-link:
    typography: '{typography.table-cell}'
    textColor: '{colors.footer}'
    padding: 7.5px 15px
  footer-link-hover:
    typography: '{typography.table-cell}'
    textColor: '{colors.footer-hover}'
    padding: 7.5px 15px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 8px
  login:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 8px
  rail:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
  rail-row:
    height: 42px
  identity:
    typography: '{typography.identity}'
    textColor: '{colors.ink}'
    height: 52px
    padding: 0px 0px 0px 6px
  collapse:
    textColor: '{colors.icon}'
    rounded: '{rounded.pill}'
    height: 38px
  media-switch:
    rounded: '{rounded.pill}'
    height: 41px
    padding: 4px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    height: 33px
    padding: 6px 12px
  nav-current:
    typography: '{typography.nav}'
    textColor: '{colors.active}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    height: 33px
    padding: 6px 12px
  article-bar:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 72px
  article-title:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  article-lead:
    typography: '{typography.lead}'
    textColor: '{colors.ink}'
  paragraph:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
  plan-heading:
    typography: '{typography.table-head}'
    textColor: '{colors.ink}'
    padding: 12px
  feature-name:
    typography: '{typography.table-head}'
    textColor: '{colors.ink}'
    padding: 12px
  monthly-value:
    typography: '{typography.table-cell}'
    textColor: '{colors.ink}'
    padding: 12px
  annual-value:
    typography: '{typography.table-cell}'
    textColor: '{colors.ink}'
    padding: 12px
  capability:
    typography: '{typography.table-cell}'
    textColor: '{colors.ink}'
    padding: 12px
---

## Overview

Explore uses a tall left column for identity and account actions. A short horizontal selector changes the media type. The Help Center presents subscription choices in a single comparison table with shared row labels. These are separate surfaces with different reading patterns.

## Colors

### Explore

- **Primary** (`{colors.primary}`): A translucent wash behind the sign-up action.
- **On primary** (`{colors.on-primary}`): The sign-up label uses a denser layer of the same orange.
- **Canvas** (`{colors.canvas}`): The pale base behind Explore and the help header.
- **Ink** (`{colors.ink}`): Standard copy, account text and comparison values.
- **Text secondary** (`{colors.text-secondary}`): Inactive media choices.
- **Icon** (`{colors.icon}`): The light rail collapse control and inactive phone destinations.
- **Dark icon** (`{colors.icon-dark}`): The dark desktop rail collapse control.
- **Active** (`{colors.active}`): The selected media type.
- **Surface** (`{colors.surface}`): The quiet log-in surface.

The selected rail label uses `{colors.rail-active}` beside `{colors.rail-text}`. A `{colors.line}` outline separates the `{colors.prompt}` composer from the page.

### Light account hover

Use `{colors.primary-hover}` for the stronger sign-up wash and `{colors.login-hover}` for the translucent neutral login fill.

### Explore in dark mode

Pair `{colors.canvas-dark}` with `{colors.ink-dark}`. The gallery backing changes from `{colors.tile}` to `{colors.tile-dark}`. Use `{colors.rail-text-dark}` for inactive destinations, `{colors.surface-dark}` for login, `{colors.prompt-dark}` for the composer and `{colors.secondary-dark}` for the inactive media choice. Keep the orange labels unchanged. The selected media and rail washes increase from 10% to 20% opacity. Sign-up retains its 10% wash.

### Help Center

The article stays light under a dark system preference. Its identity changes from `{colors.help-identity}` to `{colors.help-hover}` on hover, the search outline from `{colors.search-line}` to `{colors.search-hover}`, and the website footer link from `{colors.footer}` to `{colors.footer-hover}`.

## Typography

DM Sans carries both interfaces. Keep the intermediate weight of 490 in navigation when a variable face is available. The mark adds 0.45px of tracking. The article lead is unusually light at 100. The table uses a single size and distinguishes labels by weight.

### Hierarchy

| Role | Size | Weight | Line height | Use |
|---|---|---|---|---|
| `{typography.heading}` | 36px | 600 | 49.5px | Help article title. |
| `{typography.lead}` | 24px | 100 | 33px | Lightweight help introduction. |
| `{typography.identity}` | 18px | 490 | 27px | Rail identity. |
| `{typography.body}` | 16px | 400 | 24px | Reading text. |
| `{typography.table-head}` | 15px | 700 | 22.5px | Plan and feature headers. |
| `{typography.table-cell}` | 15px | 400 | 22.5px | Plan values and terms. |
| `{typography.nav}` | 14px | 490 | 21px | Media mode text. |
| `{typography.button}` | 14px | 600 | 21px | Sign-up label. |

On tablets and phones use `{typography.compact-heading}` for the help title. Give `{typography.rail-label}` a 24px line and `{typography.phone}` a 19.5px line.

## Layout

### Workspace
At desktop width the rail spans 214px. At 1920px the rail rows measure 160 × 42px. At 1440px the links measure 160 × 36px with 7px by 12px padding. The identity row is 52px high. Each account action is 160px wide and 40px high. The collapse control fits a 38px square.

### Gallery
Arrange images in independent columns with 2px seams. Preserve the different heights. The first four desktop tiles are 299px wide and 534, 502, 534 and 299px tall. Keep the 52px composer above the sort and media row. The phone moves it directly above the bottom navigation.

### Article
A 72px header precedes the article. The plan table fills a 738px reading column. Allocate about a quarter to feature names and split the remaining width between four plans. Rounded sizes are 184px and 138px respectively. Single-line rows measure about 47px. Multi-line terms expand their own rows.

### Spacing

- `{spacing.switch-gap}` (2px)
- `{spacing.switch-inset}` (4px)
- `{spacing.mode-block}` (6px)
- `{spacing.account}` (8px)
- `{spacing.cell}` (12px)
- `{spacing.sort-gap}` (16px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Rail | Pale page surface | Identity, navigation and account area |
| Account | Translucent orange fill | Sign-up action |
| Mode | Orange foreground | Selected media label |

The desktop prompt casts a 7px vertical shadow with 21px blur at 5% charcoal in light mode and 25% black in dark mode. The phone uses 4px vertical offset and 16px blur at 8% black.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.tile}` | 2px | Interior gallery corners. The first tile opens with a 6px upper left corner. |
| `{rounded.phone}` | 8px | Bottom navigation items |
| `{rounded.prompt}` | 12px | Prompt frame |
| `{rounded.pill}` | 9999px | Media switch, account actions and rail collapse button |

## Components

### Sidebar and media switch
Keep the 6px identity inset separate from the 8px account padding. Place the label and icon 8px apart inside each account action. The sign-up fill and text use `oklab(0.654566 0.198145 0.122018)` at 10% and 90% opacity. The palette stores sRGB approximations.

The 194 × 41px media control has 4px padding and 2px between choices. Each 93 × 33px item fits a 21px line inside 6px vertical padding. Allow 4px between an icon and its label. The sort group uses a looser 16px gap.

### Light account and media states

Keep both account pills 40px tall on hover. For `{components.button-primary-hover}`, double the orange fill opacity from 10% to 20%. For `{components.login-hover}`, replace the solid neutral fill with `oklab(0.754225 0.0000145435 -0.0163138 / 0.3)`. Animate the fill over 150ms with cubic-bezier(.4,0,.2,1). The outer buttons keep the same foreground, border and shadow.

Images and Videos use `{components.nav-link-hover}` while inactive. Hover leaves the measured button colors unchanged. Selecting either option moves the orange text to that choice using `{components.nav-current}`. The selected label stays at 14/21 and weight 490. Keep `{components.sort}` transparent with ink text. Top month retains its text and background on hover and immediately after activation.

### Compact navigation and hover
At 768px keep a short identity and icon links in the rail. At 390px use a 52px top row with media and sort labels inset 16px. Put the 62px composer 12px from either edge. Give its input 32px height and its trailing action 48 × 44px. Below it, distribute three 48px destinations across 358px with 6px gaps.

On hover, the Explore identity and the four sampled rail links retain their foreground and transparent outer fill. Keep the selected tint on an inner layer. The active rail link uses a 100ms color transition with cubic-bezier(.4,0,.2,1). Help search changes its outline over 300ms ease-in-out. The three breadcrumb links retain their text color.

### Pricing comparison
The Help Center assigns columns to Basic, Standard, Pro and Mega. Place monthly cost first, then the annual total with the monthly equivalent on a separate line. Continue with capability rows so readers can compare the same limit horizontally. A one-line cell uses 12px padding on each side. Keep the 22.5px line height for wrapped values.

Center plan values, left-align feature names and alternate pale gray and white rows. Place Fast GPU time, video resolution and extra GPU time after billing, then compare concurrent image and video prompts and repeat limits. Keep the Fast and Relax counts distinct. On phones preserve all five columns inside a horizontally scrollable region.

Use a native table with column and row headers. A caption can identify the billing basis. Keep the row label visible to screen readers even where the plan value is a short symbol. The full desktop matrix measured 1044px high with its published copy.

## Do's and Don'ts

### Do

- Separate workspace controls from the reading column.
- Keep feature names and plan headers bold, with values at regular weight.

### Don't

- Avoid four independent promotional cards when presenting the help comparison.
- Avoid applying the orange account wash to every neutral control.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1440px Explore | 214px rail | Four 299px columns begin below the 132px toolbar. |
| 768px Explore | 82px rail | 48 × 36px links, 38 × 40px account actions and two 326px columns. |
| 390px Explore | Bottom navigation | Two 178px columns with 16px side margins. |
| 1440px Help | 738px article | 36/49.5 title and a 738 × 1044px matrix. |
| 768px Help | 689px article | 30/41.25 title and a 689 × 1111px matrix. |
| 390px Help | 311px article | The 549 × 1471px matrix has a 116px label column and roughly 108px plan columns. |
| 1920px Explore | 214px rail | Account and navigation rows share a width. |
| 1920px Help Center | 738px reading column | Four plans share a feature column. |

## Iteration Guide

1. Check whether the new element belongs to Explore or the Help Center.
2. Test long annual terms beside shorter monthly rows and keep matching cells aligned.
3. Test keyboard scrolling through the final plan column. Keep the Help Center light when Explore switches to dark.

## Known Gaps

- The light phone menu shares its inactive color with the desktop collapse icon. Applying the dark desktop icon color to those phone destinations is an approximation. The dark phone menu remains unconfirmed.

- Explore covers the signed-out gallery and its navigation. The sort menu contents, image detail, signed-in generation and destinations after account activation remain unverified.
- Pricing covers the public Help Center comparison. Checkout and subscriber billing remain unverified. Interaction colors cover light mode. The sampled widths establish layouts without fixing exact breakpoints.
