---
version: "1"
name: Granola
description: A close-set serif headline sits beside a warm paper notepad. Olive actions and pale green checks carry
  through to a three-column plan comparison.
colors:
  canvas: '#ffffff'
  surface: '#f7f7f2'
  ink: '#292929'
  body: '#0e0f0c'
  text-secondary: '#72726e'
  line: '#d5d5d2'
  primary: '#5b6f00'
  on-primary: '#fcfcf8'
  primary-hover: '#4c5616'
  check: '#e5eacd'
  check-ink: '#4e4d4b'
  close: '#ff736a'
  minimize: '#febc2e'
  expand: '#19c332'
typography:
  display:
    fontFamily: quadrant
    fontSize: 86.4px
    fontWeight: 400
    lineHeight: 80.352px
    letterSpacing: -1.728px
  body:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  lead:
    fontFamily: melange
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  button:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 430
    lineHeight: 18px
    letterSpacing: 0.16px
  nav:
    fontFamily: melange
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.14px
  caption:
    fontFamily: melange
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.13px
  note:
    fontFamily: quadrant
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  writing:
    fontFamily: melange
    fontSize: 10px
    fontWeight: 400
    lineHeight: 16.25px
  pricing:
    fontFamily: quadrant
    fontSize: 68px
    fontWeight: 400
    lineHeight: 40.8px
    letterSpacing: -1.02px
  subtitle:
    fontFamily: melange
    fontSize: 24px
    fontWeight: 300
    lineHeight: 32px
  plan:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  description:
    fontFamily: melange
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.25px
    letterSpacing: 0.14px
  amount:
    fontFamily: quadrant
    fontSize: 36px
    fontWeight: 400
    lineHeight: 40px
  unit:
    fontFamily: melange
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.14px
  download:
    fontFamily: melange
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0.14px
  sales:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  feature:
    fontFamily: melange
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0.14px
  comparison:
    fontFamily: quadrant
    fontSize: 48px
    fontWeight: 400
    lineHeight: 48px
    letterSpacing: -0.72px
  column:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.16px
  display-tablet:
    fontFamily: quadrant
    fontSize: 72px
    fontWeight: 400
    lineHeight: 66.96px
    letterSpacing: -1.44px
  display-phone:
    fontFamily: quadrant
    fontSize: 48px
    fontWeight: 400
    lineHeight: 44.64px
    letterSpacing: -0.96px
  lead-small:
    fontFamily: melange
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  pricing-tablet:
    fontFamily: quadrant
    fontSize: 48px
    fontWeight: 400
    lineHeight: 40.8px
    letterSpacing: -0.72px
  pricing-phone:
    fontFamily: quadrant
    fontSize: 30px
    fontWeight: 400
    lineHeight: 25.5px
    letterSpacing: -0.45px
  chat:
    fontFamily: quadrant
    fontSize: 68px
    fontWeight: 400
    lineHeight: 61.2px
    letterSpacing: -1.02px
  chat-tablet:
    fontFamily: quadrant
    fontSize: 48px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: -0.72px
  chat-phone:
    fontFamily: quadrant
    fontSize: 36px
    fontWeight: 400
    lineHeight: 32.4px
    letterSpacing: -0.54px
  question:
    fontFamily: system-ui
    fontSize: 36px
    fontWeight: 400
    lineHeight: 40px
rounded:
  plan: 8px
  note: 12px
  table: 16px
  pill: 9999px
spacing:
  detail: 4px
  feature: 8px
  icon: 12px
  phone: 16px
  group: 24px
  inset: 28px
  stack: 32px
  gutter: 40px
  comparison: 64px
components:
  header:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 56px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 38px
    padding: 6px 12px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 38px
    padding: 6px 12px
  header-action:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 12px
  page-title:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
  intro:
    typography: '{typography.lead}'
    textColor: '{colors.body}'
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 9px 24px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 9px 24px
  button-small:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 48px
    padding: 9px 24px
  notepad:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.note}'
  note-title:
    typography: '{typography.note}'
    textColor: '{colors.ink}'
    padding: 12px 16px 0px
  chat-heading:
    typography: '{typography.chat}'
    textColor: '{colors.body}'
  question:
    typography: '{typography.question}'
    textColor: '{colors.body}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 24px 24px 24px 40px
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
  pricing-lead:
    typography: '{typography.subtitle}'
    textColor: '{colors.text-secondary}'
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.plan}'
  plan-heading:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
  plan-caption:
    typography: '{typography.description}'
    textColor: '{colors.text-secondary}'
  amount:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  cadence:
    typography: '{typography.unit}'
    textColor: '{colors.text-secondary}'
  plan-action:
    typography: '{typography.download}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 0px 24px 0px 20px
  sales-action:
    typography: '{typography.sales}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 0px 16px
  learn-action:
    typography: '{typography.sales}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.check}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 0px 24px
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.ink}'
  comparison:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.table}'
  column:
    typography: '{typography.column}'
    textColor: '{colors.ink}'
    padding: 20px 16px
  plan-divider:
    backgroundColor: '{colors.line}'
    height: 1px
  feature-check:
    textColor: '{colors.check-ink}'
    backgroundColor: '{colors.check}'
    rounded: '{rounded.pill}'
    height: 20px
    padding: 4px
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
---

## Overview

Granola gives meeting notes the texture of a paper document. The first screen puts a broad, four-line serif title on the left and a working note on the right. A small group of bright window controls breaks up the cream sheet. Chat centers its introduction and layers a white question field over meeting fragments. Pricing keeps the serif for the page title and the numbers.

## Colors

### Paper and text

- **Canvas** (`{colors.canvas}`): Page and plan surfaces.
- **Surface** (`{colors.surface}`): Note paper and hovered links.
- **Ink** (`{colors.ink}`): Headlines, links and plan names.
- **Body** (`{colors.body}`): Home introduction and chat question.
- **Text secondary** (`{colors.text-secondary}`): Price units, captions and descriptions.
- **Line** (`{colors.line}`): Plan outlines, dividers and question field.

### Actions and details

- **Primary** (`{colors.primary}`): Main action and plan buttons.
- **On primary** (`{colors.on-primary}`): Label on the home action.
- **Primary hover** (`{colors.primary-hover}`): Home action under the pointer.
- **Check** (`{colors.check}`): Feature discs and secondary action.
- **Check ink** (`{colors.check-ink}`): Check strokes.
- **Close** (`{colors.close}`): First window control.
- **Minimize** (`{colors.minimize}`): Middle window control.
- **Expand** (`{colors.expand}`): Last window control.

## Typography

Quadrant gives the home title a line height equal to 93% of its size and tracking of −2%. The 68px pricing title occupies a particularly shallow line box. Reserve that treatment for a single line and leave clear space around the letters. Chat allows multiple lines at 90%. Melange moves from 300 in the pricing introduction to 430 on the home action and 500 on plan actions. The large animated question uses the system sans face.

| Role | Family | Size / line | Weight | Tracking |
|---|---|---|---|---|
| `{typography.display}` | quadrant | 86.4px / 80.352px | 400 | -1.728px |
| `{typography.body}` | melange | 16px / 24px | 400 | normal |
| `{typography.lead}` | melange | 20px / 28px | 400 | normal |
| `{typography.button}` | melange | 16px / 18px | 430 | 0.16px |
| `{typography.nav}` | melange | 14px / 24px | 400 | 0.14px |
| `{typography.caption}` | melange | 13px / 16px | 400 | 0.13px |
| `{typography.note}` | quadrant | 20px / 28px | 400 | normal |
| `{typography.writing}` | melange | 10px / 16.25px | 400 | normal |
| `{typography.pricing}` | quadrant | 68px / 40.8px | 400 | -1.02px |
| `{typography.subtitle}` | melange | 24px / 32px | 300 | normal |
| `{typography.plan}` | melange | 16px / 20px | 400 | normal |
| `{typography.description}` | melange | 14px / 19.25px | 400 | 0.14px |
| `{typography.amount}` | quadrant | 36px / 40px | 400 | normal |
| `{typography.unit}` | melange | 14px / 18px | 400 | 0.14px |
| `{typography.download}` | melange | 14px / 18px | 500 | 0.14px |
| `{typography.sales}` | melange | 16px / 24px | 500 | normal |
| `{typography.feature}` | melange | 14px / 21px | 400 | 0.14px |
| `{typography.comparison}` | quadrant | 48px / 48px | 400 | -0.72px |
| `{typography.column}` | melange | 16px / 20px | 500 | 0.16px |
| `{typography.display-tablet}` | quadrant | 72px / 66.96px | 400 | -1.44px |
| `{typography.display-phone}` | quadrant | 48px / 44.64px | 400 | -0.96px |
| `{typography.lead-small}` | melange | 16px / 20px | 400 | normal |
| `{typography.pricing-tablet}` | quadrant | 48px / 40.8px | 400 | -0.72px |
| `{typography.pricing-phone}` | quadrant | 30px / 25.5px | 400 | -0.45px |
| `{typography.chat}` | quadrant | 68px / 61.2px | 400 | -1.02px |
| `{typography.chat-tablet}` | quadrant | 48px / 43.2px | 400 | -0.72px |
| `{typography.chat-phone}` | quadrant | 36px / 32.4px | 400 | -0.54px |
| `{typography.question}` | system-ui | 36px / 40px | 400 | normal |

## Layout

### Opening spread

At 1440 × 960 the 1280px section starts 80px from the left. A 40px inset puts the display at x=120. The 562px title spans four lines. Leave 32px between the title, two lines of supporting text and the download group. The window occupies 460.8 × 691.2px at x=885.6 and y=144.8. Its visible top bar is 52.8px high. The paper overlaps two contrasting prints and sits behind a narrow call strip.

### Plans

The pricing title begins at y=192. Give its introduction up to 896px and leave 112px beneath it before the grid. Three 384px columns and two 24px gaps span 1200px. Each panel has a 1px outline and separate 28px insets for its heading and contents. The dividing rule runs edge to edge. A 326px action fits inside. Use 24px between amount, actions and benefits, 8px within each group and 4px between the home button label and its arrow.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Plan | 1px solid #d5d5d2 | Separate the offers on white |
| Paper | 0 20px 25px -5px rgb(0 0 0 / 10%), 0 8px 10px -6px rgb(0 0 0 / 10%) | Lift the note above its prints |
| Question | 0 75px 50px -12px rgb(0 0 0 / 15%), inset -8px -8px 10px white | Float the question over the meeting list |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.plan}` | 8px | Tier perimeter |
| `{rounded.note}` | 12px | Notepad window |
| `{rounded.table}` | 16px | Comparison grid |
| `{rounded.pill}` | 9999px | Navigation and capsule actions |

The header uses a 9999px radius. The inner pills use a computed radius above 33 million pixels, which resolves to the same semicircular ends. Use half the short side for each circular check.

## Components

### Header and actions

The desktop header sits 8px from the top. Its 38px links use transparent 1px borders, 6px vertical padding and 12px side padding. Hover adds the paper fill over 200ms with cubic-bezier(.4,0,.2,1). The 40px download control changes from rgba(98,90,34,.06) to rgba(86,81,46,.12) over 300ms. The larger home action changes from olive to #4c5616. Keep the arrow close to the label.

Keyboard focus on the cookie preferences button adds a 2px solid #70b3ff outline with a 2px offset. The base is #d7d7d7 with a 10% black inset shade. This focus treatment belongs to the consent dialog.

### Notepad and question

Use a 1px rgba(71,67,42,.2) outline on the paper. The 20px title, 10px draft lines and 10px window dots enlarge together by 1.2 on the desktop. A date and attendee count share a small outline. The chat question has 40px left padding, 24px on the remaining sides and 12px between input and send area. Its moving perspective changes the apparent width.

### Plans and comparison

Pair a 16px plan name with a lighter 14px description 2px below. Align the price and cadence on their baselines. The first two actions carry a 14px label inside a larger control. The final plan stacks two 16px actions 8px apart. Hover reduces the olive sales fill to 90% and the pale alternative to 70% over 150ms. Each feature starts with a 20px disc containing a 12px check. Leave 8px to the text. The lower comparison follows a 48px heading with 64px of space and a 1200px table. Its header is 61px high with 20px vertical padding.

## Do's and Don'ts

- Keep the display left aligned on the home page and centered above plans.
- Give the number its own serif style and leave the unit in muted sans.
- Avoid heavy shadows on pricing panels or an oversized middle tier.
- Keep the white question field distinct from the warm note paper.

## Responsive Behavior

### Breakpoints

| Width | Home title | Note width | Pricing |
|---|---|---|---|
| 1440px | 86.4px | 460.8px | Three at 384px |
| 768px | 72px | 384px | Two at 332px |
| 390px | 48px | 358px | One at 358px |

At 1024px the home title is 68px and the 368.63px note sits alongside it. At 1023px the title becomes 72px and the note moves below it. Pricing moves from three 298.66px columns to two 459.5px columns. Its heading falls from 68px to 48px while the 40.8px line height holds.

At 768px the note follows the copy and the final tier centers in a second row. The pricing heading drops to 48px and the chat heading to 48px. At 767px the links collapse into a menu, the side inset changes from 40px to 16px and both pricing and chat headings drop to 36px. Pricing uses a 30.6px line and chat uses 32.4px. At 640px two 292px plans still fit. At 639px the grid becomes one 607px column, the home title falls to 48px and the pricing title to 30px. At 390px the menu button is 40px square. The homepage keeps 16px side margins while chat uses 24px. Pricing and chat titles are now 30px and 36px. Home and first-tier actions shrink from 56px to 48px at both narrower widths.

## Iteration Guide

Start with the text measure and reserve space for a 2:3 sheet. Let the prints extend beyond the sheet without crossing the copy. Check the longest benefit at tablet width, where the columns are narrowest. Preserve the horizontal rule and the 28px inset even in a single column.

## Known Gaps

Keyboard focus and pressed states behind the consent dialog remain unverified. The public home, chat and pricing pages retain their light colors under dark preference. Signed-in editing, real recordings, payment steps and native app themes are outside this reference. Dimensions describe sampled widths. Intermediate breakpoints and animation timing can vary. Local fallback fonts change line breaks.
