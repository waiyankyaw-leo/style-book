---
version: "1"
name: Lovable
description: A prompt-led app builder with closely set headings, warm paper backgrounds and rounded controls. Pricing groups a white
  offer summary with a longer feature list underneath.
colors:
  canvas: '#fbfaf8'
  surface: '#f7f6f1'
  card: '#ffffff'
  line: '#1b1b1b0a'
  track: '#7777710a'
  selected: '#ffffffcc'
  ink: '#1b1b1b'
  text-secondary: '#636363'
  navigation: '#2e2e2b'
  input: '#030303'
  primary: '#000000e0'
  on-primary: '#fafafa'
  primary-overlay: '#ffffff1f'
  secondary-overlay: '#0000000f'
  focus: '#4b73ff'
  credit-focus: '#1f55f1'
  placeholder: '#03030380'
  footer: '#151412'
  footer-control: '#ffffff0f'
  inverse: '#fafafa'
  credit: '#713ec8'
  credit-fill: '#8e48ff14'
  footer-text: '#ffffff99'
  art-blue: '#417fff'
  art-pink: '#ff85e5'
  art-rose: '#fe1766'
  art-sunset: '#ff6e1d'
typography:
  header-action:
    fontFamily: Camera Plain Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  feature-title:
    fontFamily: Camera Plain Variable
    fontSize: 18px
    fontWeight: 480
    lineHeight: 21.6px
  utility:
    fontFamily: Camera Plain Variable
    fontSize: 14px
    fontWeight: 480
    lineHeight: 20px
  heading:
    fontFamily: Camera Plain Variable
    fontSize: 52px
    fontWeight: 600
    lineHeight: 52px
    letterSpacing: -2.08px
  section:
    fontFamily: Camera Plain Variable
    fontSize: 44px
    fontWeight: 600
    lineHeight: 52.8px
    letterSpacing: -1.76px
  amount:
    fontFamily: Camera Plain Variable
    fontSize: 36px
    fontWeight: 600
    lineHeight: 41.76px
    letterSpacing: -1.08px
  plan:
    fontFamily: Camera Plain Variable
    fontSize: 24px
    fontWeight: 600
    lineHeight: 26.4px
    letterSpacing: -0.72px
  question:
    fontFamily: Camera Plain Variable
    fontSize: 18px
    fontWeight: 480
    lineHeight: 27px
  body:
    fontFamily: Camera Plain Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  intro:
    fontFamily: Camera Plain Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  pricing-intro:
    fontFamily: Camera Plain Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 21.6px
  pricing-intro-phone:
    fontFamily: Camera Plain Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  faq-phone:
    fontFamily: Camera Plain Variable
    fontSize: 30px
    fontWeight: 600
    lineHeight: 34.8px
    letterSpacing: -0.9px
  button:
    fontFamily: Camera Plain Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  footer-title:
    fontFamily: Camera Plain Variable
    fontSize: 16px
    fontWeight: 480
    lineHeight: 19.2px
  nav:
    fontFamily: Camera Plain Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  detail:
    fontFamily: Camera Plain Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
rounded:
  link: 4px
  menu-item: 10px
  story: 14px
  inset: 16px
  utility: 18px
  menu: 24px
  option: 8px
  plan: 26px
  prompt: 28px
  pill: 9999px
spacing:
  feature: 28px
  section: 32px
  switch: 4px
  option: 8px
  link: 12px
  stack: 16px
  column: 18px
  card: 20px
  tablet: 32px
components:
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 42px
  menu:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.menu}'
    padding: 8px 8px 8px 0px
  menu-item:
    textColor: '{colors.ink}'
    rounded: '{rounded.menu-item}'
    padding: 8px
  menu-label:
    typography: '{typography.footer-title}'
    textColor: '{colors.ink}'
  menu-description:
    typography: '{typography.detail}'
    textColor: '{colors.text-secondary}'
  menu-side:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.inset}'
  menu-mobile:
    typography: '{typography.feature-title}'
    textColor: '{colors.ink}'
    padding: 12px 0px
    height: 48px
  prompt-placeholder:
    typography: '{typography.body}'
    textColor: '{colors.placeholder}'
    padding: 8px 8px 4px
  prompt-add:
    typography: '{typography.nav}'
    textColor: '{colors.input}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.pill}'
    padding: 0px
    height: 32px
    width: 32px
  prompt-mode:
    typography: '{typography.nav}'
    textColor: '{colors.input}'
    rounded: '{rounded.pill}'
    padding: 6px 10px
    height: 32px
  prompt-mode-phone:
    typography: '{typography.body}'
    textColor: '{colors.input}'
    rounded: '{rounded.pill}'
    padding: 8px 12px
    height: 36px
  feature-card:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
    padding: 28px
  feature-phone:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
    padding: 20px
  feature-title:
    typography: '{typography.feature-title}'
    textColor: '{colors.ink}'
  feature-title-inverse:
    typography: '{typography.feature-title}'
    textColor: '{colors.canvas}'
  story-panel:
    rounded: '{rounded.story}'
    height: 520px
  story-heading:
    typography: '{typography.faq-phone}'
    textColor: '{colors.canvas}'
  story-mobile:
    rounded: '{rounded.inset}'
    padding: 16px 16px 20px 20px
  feedback:
    typography: '{typography.feature-title}'
    textColor: '{colors.ink}'
  answer:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
  footer:
    backgroundColor: '{colors.footer}'
  footer-link:
    typography: '{typography.button}'
    textColor: '{colors.footer-text}'
    rounded: '{rounded.link}'
    padding: 6px 0px
    height: 32px
  footer-control:
    typography: '{typography.utility}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.footer-control}'
    rounded: '{rounded.utility}'
    padding: 0px 12px
    height: 38px
  header:
    height: 56px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.navigation}'
    height: 32px
    padding: 0px 12px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    height: 32px
    padding: 0px 12px
  button-login:
    typography: '{typography.header-action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  header-action:
    typography: '{typography.header-action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  button-primary:
    typography: '{typography.header-action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  heading:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  intro:
    typography: '{typography.intro}'
    textColor: '{colors.text-secondary}'
  pricing-intro:
    typography: '{typography.pricing-intro}'
    textColor: '{colors.text-secondary}'
  pricing-intro-phone:
    typography: '{typography.pricing-intro-phone}'
    textColor: '{colors.text-secondary}'
  faq-phone:
    typography: '{typography.faq-phone}'
    textColor: '{colors.ink}'
  composer:
    textColor: '{colors.input}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.prompt}'
    padding: 12px
  prompt:
    typography: '{typography.body}'
    textColor: '{colors.input}'
    height: 40px
  prompt-toolbar:
    height: 32px
  frequency:
    backgroundColor: '{colors.track}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 4px
  period:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  period-selected:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  plan-card:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
    padding: 0px
  plan-summary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.plan}'
    padding: 20px
  plan-title:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
  plan-description:
    typography: '{typography.detail}'
    textColor: '{colors.text-secondary}'
  plan-amount:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  credit-trigger:
    typography: '{typography.detail}'
    textColor: '{colors.input}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 6px 8px 6px 16px
  option:
    typography: '{typography.detail}'
    textColor: '{colors.input}'
    rounded: '{rounded.option}'
    padding: 10px 8px
  option-selected:
    typography: '{typography.detail}'
    textColor: '{colors.credit}'
    backgroundColor: '{colors.credit-fill}'
    rounded: '{rounded.option}'
    padding: 10px 8px
  plan-action:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 0px 20px
  plan-action-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 0px 20px
  benefit:
    typography: '{typography.detail}'
    textColor: '{colors.ink}'
  question:
    typography: '{typography.question}'
    textColor: '{colors.ink}'
  footer-group:
    typography: '{typography.footer-title}'
---

## Overview

A centered heading and prompt lead into the builder. Pricing applies the same typography to a different task. A compact interval selector sits above the plans, the white summary holds the decision fields and a warm backing carries the feature list. Changing billing frequency keeps the columns in place.

## Colors

### Opening artwork

- **Blue** (`{colors.art-blue}`): The first wash enters from both sides below the plain upper margin.
- **Pink** (`{colors.art-pink}`): A softer band runs between blue and the lower warm layer.
- **Rose** (`{colors.art-rose}`): The deeper red-pink concentrates along the lower edge.
- **Sunset** (`{colors.art-sunset}`): Orange extends below the rose and becomes particularly visible in the portrait crop.

The two layered SVGs use gradients with changing opacity. These colors describe the paint stops, so an individual pixel can be a mixture of several hues. The page background shows through around the title. Keep the text and composer on independent layers.

### Surfaces and controls

- **Canvas** (`{colors.canvas}`): Warm page background.
- **Surface** (`{colors.surface}`): Muted outer plan surface.
- **Card** (`{colors.card}`): Inset summary and login control.
- **Line** (`{colors.line}`): Translucent outline of each plan.
- **Track** (`{colors.track}`): The shallow billing track behind the two labels.
- **Selected** (`{colors.selected}`): The selected period floats on a milky fill.

### Text and actions

- **Ink** (`{colors.ink}`): Main headings, feature bullets and selected billing text.
- **Text secondary** (`{colors.text-secondary}`): Supporting text and inactive intervals.
- **Navigation** (`{colors.navigation}`): Header links before hover.
- **Input** (`{colors.input}`): Prompt text and ordinary credit options.
- **Primary** (`{colors.primary}`): Black at 88% opacity beneath the primary gradient.
- **On primary** (`{colors.on-primary}`): Near-white text on the dark action.
- **Inverse** (`{colors.inverse}`): Label on the promoted action.
- **Credit** (`{colors.credit}`): Selected credit quantity in the open list.
- **Credit fill** (`{colors.credit-fill}`): Light violet behind the active credit quantity.
- **Footer text** (`{colors.footer-text}`): Subdued footer link text.

### State colors

Use `{colors.primary-overlay}` as a white hover wash over black and `{colors.secondary-overlay}` as a black wash over white. Use `{colors.focus}` for keyboard outlines and `{colors.credit-focus}` on the allowance selector. The empty prompt uses `{colors.placeholder}` at half opacity. On `{colors.footer}`, the language selector uses `{colors.footer-control}`, a 6% white fill.

## Typography

Camera Plain Variable uses a tightly tracked 600 weight for headlines, plan names and figures. The question and footer labels use an intermediate 480 weight. Body copy, actions and small navigation stay regular. The narrow pricing title reuses the size of the price figure.

### Hierarchy

| Role | Size | Weight | Line height | Use |
|---|---|---|---|---|
| `{typography.header-action}` | 14px | 400 | 21px | Login and the compact primary action. |
| `{typography.feature-title}` | 18px | 480 | 21.6px | Feature names, menu rows on phones and the inner FAQ label. |
| `{typography.utility}` | 14px | 480 | 20px | Language selector. |
| `{typography.heading}` | 52px | 600 | 52px | Homepage and pricing title. |
| `{typography.section}` | 44px | 600 | 52.8px | Homepage section title. |
| `{typography.amount}` | 36px | 600 | 41.76px | Amount, desktop FAQ title and narrow pricing heading. |
| `{typography.plan}` | 24px | 600 | 26.4px | Plan name. |
| `{typography.question}` | 18px | 480 | 27px | FAQ trigger. |
| `{typography.body}` | 16px | 400 | 24px | Prompt input. |
| `{typography.intro}` | 16px | 400 | 22px | Homepage supporting introduction. |
| `{typography.pricing-intro}` | 18px | 400 | 21.6px | Pricing introduction on desktop and tablet. |
| `{typography.pricing-intro-phone}` | 16px | 400 | 24px | Narrow pricing introduction. |
| `{typography.faq-phone}` | 30px | 600 | 34.8px | Narrow FAQ heading. |
| `{typography.button}` | 16px | 400 | 20px | Full-width plan action. |
| `{typography.footer-title}` | 16px | 480 | 19.2px | Footer group label. |
| `{typography.nav}` | 14px | 400 | 21px | Top navigation and period labels. |
| `{typography.detail}` | 14px | 400 | 21px | Plan description, list options and benefits. |

## Layout

### Opening frame

The opening section fills the viewport including the 56px header. Below it the artwork sits 8px from the left, right and bottom edges at desktop and tablet widths, with a 12px radius at the lower corners. At 390px it reaches all three edges. The vertical stack reserves 15% of the viewport height below the center. It uses 18px from title to subtitle and 40px from the text block to the composer, falling to 32px before the composer on phones.

The paired color fields share a 40-second ambient motion. At 1440px the page also moves the artwork with scrolling. At 768px and 390px the ambient layer remained while the scroll effect was absent. Preserve the text position when animating and provide a still version for reduced motion.

### Prompt and navigation
At 1440px, center the header and content sections within 1174px. Place the introductory line 18px below the heading and the prompt 40px below the introduction. On phones the title wraps to two lines, the introduction keeps its 22px leading and the gap before the prompt drops to 32px.

The desktop prompt shell is 660 × 98px with a 28px radius, white one-pixel border, 12px inset and shadow `0 25px 50px -12px rgba(0,0,0,.25)`. An 8% black outline traces the edge. At 390px the prompt occupied 351 × 122px between 12px margins in a 375px content viewport. At desktop width the prompt input spans 634px and is 40px tall. Its action row shares the width and uses 32px controls with a 4px gap. The header occupies 56px. Links are 32px tall with 12px inline padding.

### Home page sequence
The second introduction uses two lines of 44px type. Leave 24px before its paired 42px actions, with 8px between them. The company strip uses an 18px medium heading and an 88px row of marks. Later sections use the 36px amount style for headings and a 32px gap before their content. Finish with a second prompt above the footer.

### Plan anatomy
Four 280px columns plus three 18px gaps occupy 1174px. The outer Free card measured 895px tall at desktop. Its white summary measured 316px and left 240px of content after padding. Text, value, credit selection and action follow a 16px vertical rhythm. Keep the summary heights aligned across the row. The feature area grows with the list.

### Further reading
The desktop FAQ pairs a heading column with a 594px question column. Footer navigation separates product, solutions, resources, community and company links. Desktop footer links use a 16px size and 20px line height. The narrow layout uses 14px and 21px.

### Spacing

- `{spacing.switch}` (4px)
- `{spacing.option}` (8px)
- `{spacing.link}` (12px)
- `{spacing.stack}` (16px)
- `{spacing.column}` (18px)
- `{spacing.card}` (20px)
- `{spacing.tablet}` (32px)

- `{spacing.feature}` (28px) for feature padding.
- `{spacing.section}` (32px) from heading to content.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Plan | Thin translucent edge | Groups offer and benefits |
| Summary | White lip with layered ambient shadows | Separates the decision fields |
| Selection | Inset rim and shallow lower shadows | Active period and credit trigger |

### Action layers

Use a relative, isolated pill with its label in front. The 32px header actions extend their hit area by 6px above and below with a transparent `::before`. Paint `::after` at inset 0 and z-index −1, inheriting the radius and ignoring pointer events.

| Layer | Dark action | White action |
|---|---|---|
| Base | Transparent link, 88% black on the pseudo-element | White link, transparent pseudo-element |
| Lower gradient | Transparent at top to 88% black at bottom | Transparent at top to 4% black at bottom |
| Upper gradient | Clear at rest, uniform 12% white on hover | Clear at rest, uniform 6% black on hover |
| Inset rim | 1px black | 1px black at 16% |
| Inset highlights | 24% white above, 16% below | White above, 80% white below |
| Outer shadows | 12% black for both | 4% black then 2% black |

Interpolate the lower gradient in sRGB. Layer inset shadows in this order, starting with black at 8% and 16% at y offsets +1px and −1px, then the rim, then white highlights at +1px and −1px. Finish with `0 2px 2px -1px` and `0 4px 4px -2px`. Animate the upper wash over 150ms with `cubic-bezier(.215,.61,.355,1)`. Keep text and geometry fixed.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.link}` | 4px | Footer links and FAQ triggers |
| `{rounded.menu-item}` | 10px | Menu hover wash |
| `{rounded.story}` | 14px | Story frame and metrics panel |
| `{rounded.inset}` | 16px | Menu side panel and narrow stories |
| `{rounded.utility}` | 18px | Footer language control |
| `{rounded.menu}` | 24px | Desktop flyout |
| `{rounded.option}` | 8px | Credit menu options |
| `{rounded.plan}` | 26px | Outer tier and white summary |
| `{rounded.prompt}` | 28px | Prompt shell |
| `{rounded.pill}` | 9999px | Actions, billing group and credit trigger |

## Components

### Navigation and prompt
Navigation text shifts from `{colors.navigation}` to `{colors.ink}` over 150ms with `cubic-bezier(.4,0,.2,1)`. The identity link fades to 75% opacity. Use `{components.header-action}` and `{components.button-primary}` for the dark Get started pill. Reserve `{components.button-login}` for white Log in. Both have 16px inline padding and a 4px internal gap. Keyboard focus adds a 2px blue outline with a 2px offset to links, actions, billing choices and FAQ triggers. The credit selector uses the deeper blue at the same dimensions.

### Menus
Keep the 56px header sticky. Solutions and Resources open a centered white panel 8px below it, about 836 × 364px. The panel moves and resizes over 270ms with `cubic-bezier(.45,0,.25,1)`. Give Solutions a 560px main area and a 268px warm side panel. The main inset is 14px vertically, 28px left and 20px right. Each 244px link pairs a 16/19.2 medium label with 14/21 supporting text, separated by 2px. On hover a 4% ink wash extends 4px to either side and 2px above the link.

At tablet width retain both account actions and add a 32px menu button. At phone width keep the dark action and menu button. The open menu covers the viewport in the canvas color. Stack 48px rows below the header with 12px vertical padding and 16px between label and indicator.

### Composer and feedback
Inset the input text by 8px. Keep the placeholder at 16/24. Keyboard focus deepens the shell’s 1px black ring from 8% to 16% over 150ms. The empty signed-out toolbar shows add, Build and voice at 50% opacity while disabled. The Build pill uses 6px by 10px padding. On phones reserve 60px for the input above a 36px toolbar and enlarge Build to 16/24 with 8px by 12px padding.

### Feature cards
Arrange two 578 × 518px cards above three cards about 379 × 194px with 18px gutters. Give each card 28px padding and a 26px radius. Anchor text near the lower edge. Use 10px between the 18px name and 16/24 description on the larger pair. The first uses canvas-colored copy, the adjacent card uses ink. Smaller cards pair ink titles with secondary copy.

### Stories and metrics
One 862px story and four 60px strips share a 520px height and 18px gaps. Hover leaves the selected width intact. Clicking a strip transfers the wide panel to it. Motion uses 700ms for translation and radius, then 550ms for copy with a 250ms delay, all with `cubic-bezier(.22,1,.36,1)`. Inset the 30px title by 28px. The next 1174 × 520px panel places three metric groups 56px from its left and top edges. Give each group 272px width and 8px between value and label. Follow with a short 18px statement and a dark action.

### Pricing and billing
The 253 × 40px interval group has a 4px inset. The monthly option measures about 81px and the yearly choice about 163px, including the saving message. Selecting yearly transfers the translucent white layer and inset rim to that option. The two paid tiers show the previous price, revised monthly equivalent and an annual commitment line. The yearly equivalent is not the total annual charge.

For Free, Pro, Business and Enterprise, preserve the sequence of name, short description, price or contact terms, any quantity selector and action. Free and Business use the white `{components.plan-action}`. Pro uses the dark `{components.plan-action-primary}`. Each fills 240 × 42px on desktop with 20px inline padding. The inactive period label changes to ink on hover. The Pro credit selector occupies 240 × 36px, with more padding on the label side. Align feature icons and copy with an 8px gap.

### Credit list and disclosures
The opened list measured 263px across. Each 41px row pairs a quantity with its monthly amount. Selected text uses `oklch(0.5033 0.2024 294.88)` and the wash uses `oklch(0.5899 0.2523 294.88 / .08)`. Unselected rows return to dark copy on transparent. Choosing the next allowance updates the Pro amount, the trigger label and the credit count in the benefit list together. The FAQ question button reports its expanded state. The open credit question retained 18px type with 24px top and 8px bottom padding.

The open answer uses secondary 16/24 text in a 562px measure with 26px bottom padding. The first trigger starts with 10px top padding. Subsequent triggers use 24px. Leave a 16px gap before the disclosure indicator.

### Footer
Use a near-black background and a 12-column grid with 16px gutters. Begin 96px below the top edge, then leave 120px between the five link groups and the utility row. Set group headings in white and links at 60% white. Hover brings links to solid white over 150ms. The 38px language pill has a 12% white edge and 12px inline padding. Finish with 48px below the utility row.

### Layer details
The selected billing pill and credit trigger combine a one-pixel inset rim with light highlights and soft lower shadows at 2px and 4px offsets. The summary combines narrow outlines with low-opacity black shadows extending to a 25px offset and 24px blur. Keep these separate from the nearly transparent outer edge.

## Do's and Don'ts

### Do

- Align actions across adjacent tiers and reserve room for a second line of supporting text.
- Place the savings label inside the yearly choice and keep the billing commitment beside the effective rate.

### Don't

- Avoid using the selected credit tint as a general call-to-action color.
- Avoid locking mobile cards to desktop heights.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1440px | Four columns | 280px each, with a 52px pricing title. |
| 768px | Two columns | 343px each, with 32px side margins and a compact header. |
| 390px | One column | 366px wide with 12px margins. The title drops to 36px and the Free summary to 247px. |

The table describes Pricing. Home uses the available content width after the scrollbar. At 768px the feature cards stack at 689px wide and keep 28px padding. At 390px they occupy 351px with 20px padding. Both narrower layouts replace the horizontal story strips with stacked controls and use 24px story titles. Phone section headings use 30/34.8.

## Iteration Guide

1. Check the dark header action beside white login at rest, on hover and with keyboard focus. Compare the free, credit-based and contact tiers before changing the shared layout.
2. Switch billing frequency and check both the old and new prices with long currency labels.
3. Open the credit list and a question. Confirm that active styling stays local to each control.

## Known Gaps

- The desktop homepage and pricing view retained the same plan colors with a dark device preference. A separate app theme is unconfirmed.
- Enabled composer tools, submission feedback, the private editor, credit purchase and checkout remain unverified.
- Widths are observed layouts. The precise transition points between them remain open. Hex values approximate the original perceptual colors in sRGB.
