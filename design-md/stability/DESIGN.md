---
version: "1"
name: Stability AI
description: Stability AI pairs full-bleed imagery with tight white headlines and violet pills. Its license comparison, Stable Audio subscriptions and API credit tables each have a distinct reading order.
colors:
  primary: '#a381ff'
  on-primary: '#1e1e1e'
  canvas: '#1e1e1e'
  ink: '#ffffff'
  text-secondary: '#e5e7e6'
  line: '#606060'
  surface: '#ede5e1'
  muted: '#888888'
  heading: '#eeeeee'
  announcement: '#b6a9c6'
  warm: '#1f1f1f'
  plum: '#725d91'
  lilac: '#e3c6ff'
  grape: '#300465'
  violet: '#9257ff'
  black: '#000000'
  plan: '#0b0b0b'
  plan-line: '#ffffff1a'
  plan-edge: '#ffffff38'
  gold: '#aba185'
  feature: '#cfcdc6'
  period: '#8e8e8e'
  action: '#e8e8e8'
  docs: '#211f21'
  docs-row: '#28282a80'
  docs-link: '#f6f5f7'
  docs-copy: '#a2a1a2'
  paper-title: '#101828'
  paper-copy: '#424142'
  paper-rule: '#f1f0f2'
typography:
  display:
    fontFamily: Archivo
    fontSize: 61px
    fontWeight: 700
    lineHeight: 57.95px
    letterSpacing: -0.61px
  body:
    fontFamily: Archivo
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.02px
  section:
    fontFamily: Archivo
    fontSize: 42px
    fontWeight: 700
    lineHeight: 41.16px
  feature:
    fontFamily: Archivo
    fontSize: 26px
    fontWeight: 700
    lineHeight: 30.68px
  news:
    fontFamily: Archivo
    fontSize: 20px
    fontWeight: 600
    lineHeight: 24px
  date:
    fontFamily: Archivo
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.2px
  nav:
    fontFamily: Archivo
    fontSize: 17.728px
    fontWeight: 400
    lineHeight: 26.592px
  button:
    fontFamily: Figtree
    fontSize: 16px
    fontWeight: 600
  hero-action:
    fontFamily: Figtree
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16.8px
  footer:
    fontFamily: Archivo
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16.77px
  field:
    fontFamily: Archivo
    fontSize: 16px
    fontWeight: 400
  submit:
    fontFamily: Archivo
    fontSize: 16px
    fontWeight: 700
  display-tablet:
    fontFamily: Archivo
    fontSize: 48px
    fontWeight: 700
    lineHeight: 45.6px
    letterSpacing: -0.48px
  display-phone:
    fontFamily: Archivo
    fontSize: 40px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.4px
  body-phone:
    fontFamily: Archivo
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.07px
  drawer:
    fontFamily: Archivo
    fontSize: 33.15px
    fontWeight: 400
    lineHeight: 33.15px
  image:
    fontFamily: Archivo
    fontSize: 80px
    fontWeight: 700
    lineHeight: 80px
  audio:
    fontFamily: Archivo
    fontSize: 75px
    fontWeight: 700
    lineHeight: 73.5px
  license:
    fontFamily: Archivo
    fontSize: 40.192px
    fontWeight: 700
    lineHeight: 40.192px
  benefit:
    fontFamily: Archivo
    fontSize: 20px
    fontWeight: 400
    lineHeight: 24px
  cost:
    fontFamily: Archivo
    fontSize: 29.824px
    fontWeight: 700
    lineHeight: 29.824px
  license-action:
    fontFamily: Figtree
    fontSize: 17.728px
    fontWeight: 600
    lineHeight: 21.2736px
  plan:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 22px
    fontWeight: 600
    lineHeight: 26.4px
    letterSpacing: -0.33px
  price:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 37.52px
    fontWeight: 600
    lineHeight: 37.52px
    letterSpacing: -1.1256px
  period:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  detail:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  plan-action:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 15px
    fontWeight: 500
    lineHeight: 15px
  badge:
    fontFamily: SX Plex Mono
    fontSize: 10px
    fontWeight: 500
    lineHeight: 10px
    letterSpacing: 0.2px
  recommended:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 15px
    fontWeight: 600
    lineHeight: 15px
  price-phone:
    fontFamily: Neue Haas Grotesk Text Pro
    fontSize: 32px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.96px
  service:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  rate:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
rounded:
  square: 0px
  plan: 4px
  news: 8px
  license: 10px
  deployment: 11px
  panel: 15px
  docs: 16px
  field: 99px
  submit: 100px
  pill: 300px
spacing:
  row: 8px
  inset: 12px
  plans: 16px
  comparison: 22px
  card: 24px
  phone: 30px
components:
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    padding: 1.7728px 0px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    padding: 1.7728px 0px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 11.2px 20.8px
    height: 43px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 11.2px 20.8px
    height: 43px
  hero-fill:
    typography: '{typography.hero-action}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 11px 22px
    height: 41px
  hero-outline:
    typography: '{typography.hero-action}'
    textColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 11px 22px
    height: 43px
  hero-fill-hover:
    typography: '{typography.hero-action}'
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 11px 22px
    height: 41px
  hero-outline-hover:
    typography: '{typography.hero-action}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 11px 22px
    height: 43px
  newsletter:
    typography: '{typography.field}'
    textColor: '{colors.ink}'
    rounded: '{rounded.field}'
    padding: 12px 10px
    height: 43px
  submit:
    typography: '{typography.submit}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.submit}'
    padding: 12px 30px
    height: 45px
  license-card:
    typography: '{typography.license}'
    textColor: '{colors.ink}'
    rounded: '{rounded.license}'
  license-basic:
    typography: '{typography.license-action}'
    textColor: '{colors.grape}'
    backgroundColor: '{colors.lilac}'
    rounded: '{rounded.pill}'
    padding: 0px 20.8px
    height: 46px
  license-custom:
    typography: '{typography.license-action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.violet}'
    rounded: '{rounded.pill}'
    padding: 0px 20.8px
    height: 46px
  plan-card:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    rounded: '{rounded.plan}'
    padding: 24px
  plan-price:
    typography: '{typography.price}'
    textColor: '{colors.ink}'
  plan-feature:
    typography: '{typography.detail}'
    textColor: '{colors.feature}'
    padding: 0px 0px 0px 16px
  plan-badge:
    typography: '{typography.badge}'
    textColor: '{colors.gold}'
    rounded: '{rounded.square}'
    padding: 0px 6px
    height: 18px
  plan-action:
    typography: '{typography.plan-action}'
    textColor: '{colors.action}'
    rounded: '{rounded.square}'
    padding: 0px 20px
    height: 44px
  plan-featured:
    typography: '{typography.recommended}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.gold}'
    rounded: '{rounded.square}'
    padding: 0px 20px
    height: 44px
  plan-action-hover:
    typography: '{typography.plan-action}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 0px 20px
    height: 44px
  api-rate:
    typography: '{typography.rate}'
    textColor: '{colors.docs-copy}'
    padding: 8px
  api-link:
    typography: '{typography.service}'
    textColor: '{colors.docs-link}'
  api-rate-light:
    typography: '{typography.rate}'
    textColor: '{colors.paper-copy}'
    padding: 8px
  hero-copy:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
  news-title:
    typography: '{typography.news}'
    textColor: '{colors.heading}'
  news-date:
    typography: '{typography.date}'
    textColor: '{colors.muted}'
  news-cover:
    rounded: '{rounded.news}'
  deployment:
    textColor: '{colors.warm}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.deployment}'
    padding: 42px 30px 20px 22px
  plan-period:
    typography: '{typography.period}'
    textColor: '{colors.period}'
  api-service-light:
    typography: '{typography.service}'
    textColor: '{colors.paper-title}'
  api-panel:
    textColor: '{colors.docs-copy}'
    backgroundColor: '{colors.docs}'
    rounded: '{rounded.docs}'
  model-panel:
    typography: '{typography.feature}'
    textColor: '{colors.ink}'
    rounded: '{rounded.panel}'
---

## Overview

Lead with one creative result. On the home page a short left-aligned headline occupies about a third of the image. Keep its supporting sentence narrower and pair the main action with an outlined route. Stable Image and Stable Audio expand the headline and give product examples the next full row.

## Colors

### Marketing
Lay white `{colors.ink}` and softer `{colors.text-secondary}` over `{colors.canvas}`. Use `{colors.primary}` with `{colors.on-primary}` for the most important action. News pairs `{colors.heading}` with `{colors.muted}` dates and `{colors.line}` edges. Reserve `{colors.announcement}` for the slim message above navigation.

### Deployment and licensing
Switch the whole band to `{colors.surface}` with `{colors.warm}` copy and `{colors.plum}` emphasis. Within license artwork use `{colors.lilac}` with `{colors.grape}` for the community action and `{colors.violet}` with white for enterprise.

### Stable Audio subscriptions
Use `{colors.black}` behind `{colors.plan}` cards. Strengthen `{colors.plan-line}` to `{colors.plan-edge}` for emphasis. Read `{colors.feature}` benefits and `{colors.period}` intervals beneath white amounts. Pair `{colors.action}` outlines with one `{colors.gold}` recommendation.

### API documentation
On `{colors.docs}`, combine `{colors.docs-row}` rules, `{colors.docs-link}` service names and `{colors.docs-copy}` rates. Light mode uses white with `{colors.paper-title}`, `{colors.paper-copy}` and `{colors.paper-rule}`.

## Typography

Archivo sets the 61px home headline on a 57.95px line with −0.61px tracking. Keep bold runs together. At 1440px Stable Image uses 80/80 and Stable Audio uses 75/73.5. Return to 42/41.16 for section leads and 26/30.68 for feature headings. Figtree distinguishes pill labels.

Stable Audio subscriptions use Neue Haas Grotesk Text Pro with a small SX Plex Mono badge. The API manual uses Inter. Keep these families local to their own surfaces and allow system fallbacks.

## Layout

At 1440px the home announcement takes 45px above a 128px navigation band. Begin the 436px hero title near x=99 and let the paragraph wrap within 350px. Group three adjoining 363px panels below the introduction. Follow them with a separate news grid of roughly square 364px images, a warm deployment band and a dark footer.

## Elevation & Depth

Let the image recede behind the headline. The news edge is a single 1px rule. Subscription cards use a slightly lighter plane and translucent borders. Keep shadows off the comparison grid so horizontal alignment stays clear.

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.square}` | 0px | Audio actions and badges |
| `{rounded.plan}` | 4px | Audio subscriptions |
| `{rounded.news}` | 8px | News artwork |
| `{rounded.license}` | 10px | License graphics |
| `{rounded.deployment}` | 11px | Deployment links |
| `{rounded.panel}` | 15px | Outside corners of the model group |
| `{rounded.docs}` | 16px | Documentation links |
| `{rounded.field}` | 99px | Newsletter field |
| `{rounded.submit}` | 100px | Newsletter submit |
| `{rounded.pill}` | 300px | Marketing actions |

## Components

### Navigation and hero
The desktop text link stays white on hover. The header action reverses fill, border and lettering over 200ms ease-in-out. Press keeps that reversal. Give keyboard focus a 2px pale outline with 4px offset. The compact menu opens to 33.15px labels at 390px. The hero pair uses 11px by 22px padding with 1px solid and 2px outline edges. Over 100ms the solid pill reverses and the alternative fills violet.

### Product and news
Give Stable Image three feature columns with 28px bold titles. For news, place a 13px date above a 20/24 semibold title below each image. The deployment band uses 11px corners and an asymmetric 42px 30px 20px 22px inset on its links.

### Pricing · self-hosted licensing
At 1440px align two 530px graphic panels with 22px between them. Use a white 40.192px heading, compact introductory text and 20/24 benefits inset 40px. A 29.824px bold lilac cost label anchors the community offer. Use regular 17.728px copy for a custom quote. Finish both with 221×46px pills. The enterprise action has a 4.18 to 1 contrast ratio. Check contrast before reusing its white label at smaller sizes. Their fills hold on hover and focus outlines sit 4px out.

### Pricing · Stable Audio
On the separate Stable Audio site the starter tier spans 1136×271px at a 1440px viewport. Its four benefits follow a thin rule. Leave 24px between the 822px text column and the 240×44px action aligned at bottom right. At 768px the card spans 720px and retains the side action. At 390px the 358px card puts a 308px action below the list with a 24px gap.

Start the four 272×512px monthly cards 16px below the starter on desktop. Keep 16px between columns. Use 24px padding, a 22px semibold title, a 37.52px amount with −1.1256px tracking and a 14px medium interval. Align the 18px badge alongside the featured title. Inset square-bullet text by 16px and separate benefits by 8px. Place a rule and 16px of space above the second list. Anchor 44px square-cornered actions to the bottom. Both turn white with black lettering on hover. The featured press uses brightness 0.94. Focus uses a 2px white ring offset 2px.

### Pricing · API credits
The API documentation puts paired 308×250px links above a 632px table at desktop. Hover gives the card a lavender border. Allocate 150px each to the service and credit columns and 332px to descriptions. Keep all three left aligned at 14/20, with semibold names and regular amounts. The service underline thickens from 1px to 2px on hover. The theme menu offers System, Light and Dark. Change the underline from pale lavender to plum on white.

### Footer
Set 12px bold group headings over 13px links. Hover brings the partially transparent links to full white and adds an underline. Pair a 264×43px outlined email field with a 45px submit pill. Allow the footer to grow vertically as columns wrap.

## Do's and Don'ts

- Keep the picture’s brightest detail clear of the text column.
- Keep time units on the price baseline and distinguish them by weight and color.
- Avoid carrying marketing pills into the square Stable Audio plan grid.
- Avoid putting license eligibility, subscription periods and API credits on one scale.

## Responsive Behavior

| Viewport | Marketing | Pricing |
| --- | --- | --- |
| 1440px | 61px home title, 18px copy and full navigation | Two license panels and four paid audio plans |
| 768px | 48px title, 30px left inset and compact navigation | Two 283px license panels, two 352px audio columns and a 728px API table |
| 390px | 40/38 title, 13px copy, 75px navigation below a 59px notice | Single 367px license and 358px audio cards, 32px prices and a scrolling 450px API table |

The home menu collapses at 1160px and expands at 1161px. On phones the image and audio product titles reach 49.14px and 46px respectively. Stack image features, keep paired hero actions together where they fit and reduce license actions to 160×46px. Preserve the audio comparison table’s 640px width inside its own scroll area.

## Iteration Guide

Start with the desktop headline and crop. Check the same composition at tablet and phone widths before adding lower panels. Align subscription actions against the longest benefits list. Test the smallest table with a long service name, then check both documentation themes for visible row rules and links.

## Known Gaps

The main site and Stable Audio retained their dark treatments under both system preferences. The explicit theme choice applies to documentation. The public subscription cards showed monthly intervals without a billing switch. Account pricing, purchase flows, private quotes and signed-in tools remain outside this guide.