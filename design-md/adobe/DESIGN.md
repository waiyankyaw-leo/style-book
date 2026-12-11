---
version: "1"
name: Adobe
description: Adobe’s UAE campaign layers bold white type over artwork. Creative Cloud plans shift to a white comparison grid with audience tabs, prominent AED amounts and compact blue actions.
colors:
  primary: '#3b63fb'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#2c2c2c'
  text-secondary: '#686868'
  line: '#eaeaea'
  surface: '#eaeaea'
  media: '#000000'
  overlay: '#000000a3'
  body: '#131313'
  active-edge: '#444444'
  link: '#274dea'
  plans-bar: '#f8f8f8'
  account: '#292929'
  account-edge: '#dadada'
  account-hover: '#e9e9e9'
  account-hover-edge: '#c6c6c6'
  header-link-hover: '#1d3ecf'
  fine: '#222222'
typography:
  campaign:
    fontFamily: Adobe Clean Display Black
    fontSize: 56px
    fontWeight: 900
    lineHeight: 56px
    letterSpacing: -1.68px
  intro:
    fontFamily: Adobe Clean
    fontSize: 20px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Adobe Clean
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18px
  content:
    fontFamily: Adobe Clean
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20px
  heading:
    fontFamily: Adobe Clean
    fontSize: 36px
    fontWeight: 700
    lineHeight: 45px
  audience-active:
    fontFamily: Adobe Clean
    fontSize: 18px
    fontWeight: 600
    lineHeight: 18px
  audience:
    fontFamily: Adobe Clean
    fontSize: 18px
    fontWeight: 600
    lineHeight: 18px
  body:
    fontFamily: Adobe Clean
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  offer:
    fontFamily: Adobe Clean
    fontSize: 18px
    fontWeight: 700
    lineHeight: 22.5px
  amount:
    fontFamily: Adobe Clean
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
  billing:
    fontFamily: Adobe Clean
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  details:
    fontFamily: Adobe Clean
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  button:
    fontFamily: Adobe Clean
    fontSize: 15px
    fontWeight: 700
    lineHeight: 19px
  campaign-compact:
    fontFamily: Adobe Clean Display Black
    fontSize: 32px
    fontWeight: 900
    lineHeight: 32px
    letterSpacing: -0.96px
  intro-phone:
    fontFamily: Adobe Clean
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  intro-tablet:
    fontFamily: Adobe Clean
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
  heading-compact:
    fontFamily: Adobe Clean
    fontSize: 28px
    fontWeight: 700
    lineHeight: 35px
  audience-compact:
    fontFamily: Adobe Clean
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
  filter:
    fontFamily: Adobe Clean
    fontSize: 16px
    fontWeight: 400
    lineHeight: 44px
  result:
    fontFamily: Adobe Clean
    fontSize: 14px
    fontWeight: 400
    lineHeight: 27px
  trial:
    fontFamily: Adobe Clean
    fontSize: 12px
    fontWeight: 400
  sign-in:
    fontFamily: Adobe Clean
    fontSize: 14px
    fontWeight: 700
    lineHeight: 16.8px
rounded:
  tab: 4px
  category: 8px
  offer: 16px
  action: 16px
  campaign: 999px
spacing:
  detail: 2px
  category: 8px
  inset: 12px
  card: 16px
  tab: 24px
  grid: 32px
components:
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
  category:
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.overlay}'
    rounded: '{rounded.category}'
    padding: 8px 12px
    height: 52px
  campaign:
    typography: '{typography.campaign}'
    textColor: '{colors.on-primary}'
  introduction:
    typography: '{typography.intro}'
    textColor: '{colors.on-primary}'
  content-title:
    typography: '{typography.content}'
    textColor: '{colors.media}'
  plans-title:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
  audience-active:
    typography: '{typography.audience-active}'
    textColor: '{colors.body}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.tab}'
    padding: 24px 32px 18px
    height: 62px
  audience:
    typography: '{typography.audience}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.tab}'
    padding: 24px 32px 18px
    height: 62px
  offer-wrapper:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.offer}'
  offer-heading:
    typography: '{typography.offer}'
    textColor: '{colors.ink}'
  offer-body:
    typography: '{typography.body}'
    textColor: '{colors.body}'
  offer-price:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  billing-label:
    typography: '{typography.billing}'
    textColor: '{colors.ink}'
  detail-link:
    typography: '{typography.details}'
    textColor: '{colors.link}'
    padding: 2px 0px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.action}'
    padding: 3px 16px 4px
    height: 30px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
  campaign-action:
    typography: '{typography.nav}'
    textColor: '{colors.media}'
    backgroundColor: '{colors.canvas}'
    height: 40px
    padding: 0px 24px
    rounded: '{rounded.campaign}'
  category-active:
    typography: '{typography.nav}'
    textColor: '{colors.media}'
    backgroundColor: '{colors.canvas}'
    height: 52px
    padding: 8px 12px
    rounded: '{rounded.category}'
  audience-compact:
    typography: '{typography.audience-compact}'
    textColor: '{colors.body}'
    backgroundColor: '{colors.canvas}'
    height: 48px
    padding: 14px 16px 12px
    rounded: '{rounded.tab}'
  filter-label:
    typography: '{typography.filter}'
    textColor: '{colors.fine}'
  result-label:
    typography: '{typography.result}'
    textColor: '{colors.body}'
  trial-label:
    typography: '{typography.trial}'
    textColor: '{colors.fine}'
  plan-description:
    typography: '{typography.billing}'
    textColor: '{colors.ink}'
  account:
    typography: '{typography.sign-in}'
    textColor: '{colors.account}'
    height: 32px
    padding: 6px 16px 8px
    rounded: '{rounded.action}'
  account-hover:
    typography: '{typography.sign-in}'
    textColor: '{colors.account}'
    backgroundColor: '{colors.account-hover}'
    height: 32px
    padding: 6px 16px 8px
    rounded: '{rounded.action}'
  plans-header-link:
    typography: '{typography.body}'
    textColor: '{colors.link}'
    backgroundColor: '{colors.plans-bar}'
    padding: 0px 8px
  plans-header-link-hover:
    typography: '{typography.body}'
    textColor: '{colors.header-link-hover}'
    backgroundColor: '{colors.plans-bar}'
    padding: 0px 8px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.link}'
    rounded: '{rounded.action}'
    padding: 3px 16px 4px
    height: 30px
  audience-hover:
    typography: '{typography.audience}'
    textColor: '{colors.body}'
    rounded: '{rounded.tab}'
    padding: 24px 32px 18px
    height: 62px
---

## Overview

Adobe’s signed-out UAE homepage leads with white campaign copy over artwork. Creative Cloud plans move the reader through three decisions in order. Choose an audience, compare offers by monthly AED amount, then read the billing terms beside the action. The campaign and the comparison page use different title scales.

## Colors

### Campaign
Use `{colors.on-primary}` for white copy over the image and `{colors.overlay}` for the category backdrop. That backdrop uses black at 64% opacity. Set small content headings in `{colors.media}` on light areas.

### Plans
Give the comparison page a `{colors.canvas}` background. Use `{colors.ink}` for titles, amounts and billing notes. Set descriptive text and the selected label in `{colors.body}`. The active tab has an edge in `{colors.active-edge}`. Use `{colors.text-secondary}` for inactive labels, `{colors.line}` for their edges and `{colors.surface}` for the offer wrapper.

### Actions
Keep `{colors.primary}` for the blue filled action and matching border. Use the darker `{colors.link}` for inline details. Keep the two weights and colors distinct so price, conditions and next step are easy to scan.

The plans header uses `{colors.plans-bar}`. The account label stays `{colors.account}` while its `{colors.account-edge}` outline changes to `{colors.account-hover-edge}` on a `{colors.account-hover}` fill. Its neighboring header link shifts to `{colors.header-link-hover}`. Use `{colors.fine}` for trial and filter labels.

## Typography

The campaign h2 uses Adobe Clean Display Black at 56px, weight 900, 56px leading and −1.68px tracking. Limit it to 758px. Give the 20/24 Adobe Clean introduction 540px of width. Content h3 labels use 16/20 bold.

The plans h1 shifts to Adobe Clean at 36/45 bold. Use 18px for audience labels, offer titles and body text. Their respective weights are 600, 700 and 400. Leading expands from 18px to 22.5px and then 27px. The price rises to 24/30 bold, with regular 14/21 text below it for the billing period.

## Layout

On the 1920px desktop, the header is 80px high and the Products item occupies 64px. The wide desktop campaign uses a 32px gap. At 1440px the title and introduction sit 16px apart. Put related categories together over the image.

At 1920px center a 1200px comparison area. Four 300px tabs meet edge to edge. Below them, four 276px columns with three 32px gutters use the same width. The lead offer spans two columns including the intervening gutter, giving it 584px. Align card headings to a 16px inset on both sides. The resulting widths are 552px and 244px.

## Elevation & Depth

The translucent black category surface keeps the underlying image visible. In the plan selector the active edge is darker and the tab fill matches the page. Use the pale wrapper to distinguish adjacent offers and maintain the common baseline across the row.

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.tab}` | 4px | Audience tab upper corners |
| `{rounded.category}` | 8px | Campaign category |
| `{rounded.offer}` | 16px | Offer wrapper |
| `{rounded.action}` | 16px | Purchase action |
| `{rounded.campaign}` | 999px | White campaign action |

## Components

### Campaign navigation
Place white 14/18 bold navigation text over media. The category tile is approximately 244×52px with 8px vertical and 12px horizontal padding. Keep 8px between its contents. These labels sit within the image and use a smaller corner radius than the offer wrappers.

The homepage retains an 80px header with a 64px inner row. Products, Use Cases, Solutions and Quick Actions retain white text on transparent backgrounds without underlines on hover. Selected categories reverse to black on white. Place a white 40px campaign pill below the introduction with 24px side padding and a 2px white border.

### Plans header
The separate 64px pale header uses a 32px account button with a 2px outline. Hover adds a gray fill and darkens the edge while the text stays fixed. Its adjacent header link darkens from blue to deeper blue without an underline.

### Pricing · UAE audience selector
Individuals is selected in the four-part row, followed by Business, Students & Teachers and Schools & Universities. Each tab measures 300×62px. Apply 24px top, 32px side and 18px bottom padding. Round only the top two corners. Inactive tabs retain a transparent fill. On hover the label darkens from `{colors.text-secondary}` to `{colors.body}` over 100ms ease-in-out. Selection keeps that text color and fills the tab white.

At 1440px the visible card interiors change with the selected audience. These dimensions exclude the surrounding border.

| Audience | Visible card interiors |
| --- | --- |
| Individuals | One 582×355px lead, one 274×355px neighbor and four 274×309px cards |
| Business | Four 274×446px cards |
| Students & Teachers | One 482×330px card |
| Schools & Universities | Three 274×328px cards |

### Pricing · Creative Cloud offers
Creative Cloud Pro leads at 584×357px. Standard offers measure 276×357px. Reserve an 82×28px box for the value badge. Keep its space separate from the title and preserve the regular card’s 244px text measure. Give each offer enough room for a short description before the currency line.

At 1440px a category rail occupies the left side of the results. The lead offer spans two of three product columns beside a single offer. The following row has three regular cards. Keep the category count above the cards and the value badge opposite the product artwork. Leave 8px between the title and the price block. Align each row’s purchase actions at the bottom right.

### Billing and actions
Set AED, the amount and /mo together in 24/30 bold. Place “Annual, billed monthly” directly with the price so the annual commitment remains visible. The 18/27 card wrapper contains 14/21 descriptions. Allow 8px after the billing block before the description. Follow it with one or two detail links and a 12px optional trial line when applicable. Some monthly offers omit the annual label. Give the details link 2px vertical padding. The purchase pill has a 92×30px box, a 2px matching blue edge, 3px 16px 4px padding and a white 15/19 bold label. On hover both the fill and the 2px border change from `{colors.primary}` to `{colors.link}`. The lettering stays white without an underline or shadow.

## Do's and Don'ts

- Preserve the shorter measure of the campaign introduction.
- Keep the audience selector aligned to both outer edges of the grid.
- Keep the currency, billing period and commitment together.
- Avoid applying display tracking to prices or small link text.
- Avoid stretching the compact purchase pill to the full card width.

## Responsive Behavior

| Viewport | Campaign | Creative Cloud plans |
| --- | --- | --- |
| 1920px desktop | 80px header and 758px headline measure | 1200px grid, four equal tabs and a double-width first offer |
| 1440px | 64px inset, 56/56 headline and 244×52px category tiles | 36/45 title, four 300×62px tabs, category rail and three offer columns |
| 768px | Compact menu, 24px inset, 32/32 headline and 18/24 introduction | 28/35 title, 48px tabs, filter label, 604px lead title above two 270px text columns |
| 390px | Compact menu, 327px text measure, 32/32 headline and 16/20 introduction | 28/35 title in 313px, horizontal audience strip and a single 270px card text column |

At tablet and phone widths use −0.96px headline tracking, an 8px gap to the introduction and a 32px gap before the action. The 244×50px category tiles continue horizontally. Plan tabs use 16/20 semibold text and 14px 16px 12px padding. Pair a 14/27 results count with the 44px filter label. Keep 18px offer headings, 24px prices and 91×30px actions. The desktop dark system preference retains the light pricing palette and white campaign lettering.

## Iteration Guide

Check the two headline measures against a busy image. Next, fit the longest audience name within its tab and align the plan titles. Check the price with a longer currency string and confirm the billing line stays attached. At small widths keep the selected audience visible and preserve the reading order within each offer.

## Known Gaps

All four audience selections are covered at 1440px. Alternate audience layouts on smaller screens, exact transition widths, detail-link hover, keyboard focus, pressed states, expanded filters, billing changes and checkout remain unverified. The value badge box is known, while its exact type and fill remain open.
