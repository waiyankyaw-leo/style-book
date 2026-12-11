---
version: "1"
name: Duolingo
description: A white illustrated welcome page with raised actions and a course directory that follows the device theme.
colors:
  primary: '#58cc02'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#4b4b4b'
  text-secondary: '#777777'
  line: '#e5e5e5'
  surface: '#f7f7f7'
  base: '#58a700'
  sky: '#1cb0f6'
  nav: '#afafaf'
  download: '#042c60'
  night: '#100f3e'
  footer: '#d7ffb8'
  footer-link: '#a5ed6e'
  primary-dark: '#93d333'
  on-primary-dark: '#131f24'
  canvas-dark: '#131f24'
  ink-dark: '#f1f7fb'
  text-secondary-dark: '#dce6ec'
  line-dark: '#37464f'
  surface-dark: '#202f36'
  base-dark: '#79b933'
  sky-dark: '#49c0f8'
  nav-dark: '#52656d'
typography:
  heading:
    fontFamily: duolingo-sans
    fontSize: 32px
    fontWeight: 700
  section:
    fontFamily: feather
    fontSize: 48px
    fontWeight: 700
  section-mobile:
    fontFamily: feather
    fontSize: 36px
    fontWeight: 700
  download:
    fontFamily: feather
    fontSize: 64px
    fontWeight: 700
    letterSpacing: -1.28px
  download-tablet:
    fontFamily: feather
    fontSize: 48px
    fontWeight: 700
    letterSpacing: -0.96px
  download-mobile:
    fontFamily: feather
    fontSize: 36px
    fontWeight: 700
    letterSpacing: -0.72px
  body:
    fontFamily: duolingo-sans
    fontSize: 17px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: duolingo-sans
    fontSize: 15px
    fontWeight: 700
    letterSpacing: 0.8px
  nav:
    fontFamily: duolingo-sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 17.25px
    letterSpacing: 0.8px
  language:
    fontFamily: duolingo-sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 20px
    letterSpacing: 0.8px
  store:
    fontFamily: duolingo-sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 17px
  footer:
    fontFamily: duolingo-sans
    fontSize: 19px
    fontWeight: 700
    lineHeight: 26.6px
  footer-link:
    fontFamily: duolingo-sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 22px
  legal:
    fontFamily: duolingo-sans
    fontSize: 13px
    fontWeight: 700
    lineHeight: 16px
  directory:
    fontFamily: duolingo-sans
    fontSize: 24px
    fontWeight: 700
    lineHeight: 40px
  subject:
    fontFamily: duolingo-sans
    fontSize: 17px
    fontWeight: 700
    lineHeight: 20.4px
  learners:
    fontFamily: duolingo-sans
    fontSize: 17px
    fontWeight: 400
    lineHeight: 20px
  compact:
    fontFamily: duolingo-sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 18px
    letterSpacing: 0.8px
rounded:
  button: 12px
  course: 16px
spacing:
  press: 2px
  depth: 4px
  caption: 6px
  stack: 12px
  label: 16px
  column: 22px
  grid: 24px
  phone: 30px
  title: 40px
  header: 70px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 0px
  nav-link-hover:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 0px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 50px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 50px
  button-secondary:
    textColor: '{colors.sky}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    padding: 0px 16px
    height: 50px
  language:
    textColor: '{colors.text-secondary}'
    typography: '{typography.language}'
    padding: 0px
  store:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.button}'
    padding: 9.5px 14px
    height: 63px
  directory-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.course}'
    padding: 0px 20px
    height: 44px
  directory-title:
    textColor: '{colors.ink}'
    typography: '{typography.directory}'
    padding: 0px
  subject:
    textColor: '{colors.ink}'
    typography: '{typography.subject}'
    padding: 0px
  learners:
    textColor: '{colors.text-secondary}'
    typography: '{typography.learners}'
    padding: 0px
  course:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.course}'
    padding: 12px 12px 24px
    height: 217px
  course-muted:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.course}'
    padding: 12px 12px 24px
    height: 217px
  footer-link:
    textColor: '{colors.footer-link}'
    typography: '{typography.footer-link}'
    padding: 0px
---

## Overview

The public welcome page pairs a large illustration with a centered statement. Two stacked actions sit below it. A subject strip separates this opening from alternating lessons about the product. The course directory replaces the illustration with a regular grid of subjects.

## Colors

### Welcome page

`{colors.canvas}` keeps the illustration clear. Use `{colors.ink}` for the lead and `{colors.text-secondary}` for explanatory lines. The face of the main action uses `{colors.primary}` with `{colors.on-primary}` lettering and a darker `{colors.base}` lip. The second action uses `{colors.sky}` with `{colors.line}` around the edge. `{colors.nav}` marks the language selector. A `{colors.download}` heading precedes the `{colors.night}` subscription section. The green footer uses `{colors.footer}` headings and `{colors.footer-link}` links.

### Course directory

Light tiles share the white page. A muted offering uses `{colors.surface}`. With a dark device preference the directory pairs `{colors.canvas-dark}` with `{colors.ink-dark}` and `{colors.text-secondary-dark}`. Use `{colors.line-dark}` for edges and `{colors.surface-dark}` for the muted tile. The selector uses `{colors.nav-dark}`. A `{colors.sky-dark}` header carries a `{colors.primary-dark}` action with `{colors.on-primary-dark}` type and `{colors.base-dark}` depth.

## Typography

The first headline uses duolingo-sans. Save the heavier, rounder feather face for the lower section headings. Keep 0.8px tracking in capitalized button labels. Course names and learner counts share a size but change weight and color. Normal leading follows the font metrics.

| Role | Typeface | Size and line height | Weight |
|---|---|---|---|
| `{typography.heading}` | duolingo-sans | 32px / normal | 700 |
| `{typography.section}` | feather | 48px / normal | 700 |
| `{typography.section-mobile}` | feather | 36px / normal | 700 |
| `{typography.download}` | feather | 64px / normal | 700 |
| `{typography.download-tablet}` | feather | 48px / normal | 700 |
| `{typography.download-mobile}` | feather | 36px / normal | 700 |
| `{typography.body}` | duolingo-sans | 17px / 24px | 400 |
| `{typography.button}` | duolingo-sans | 15px / normal | 700 |
| `{typography.nav}` | duolingo-sans | 15px / 17.25px | 700 |
| `{typography.language}` | duolingo-sans | 15px / 20px | 700 |
| `{typography.store}` | duolingo-sans | 14px / 17px | 700 |
| `{typography.footer}` | duolingo-sans | 19px / 26.6px | 700 |
| `{typography.footer-link}` | duolingo-sans | 15px / 22px | 700 |
| `{typography.legal}` | duolingo-sans | 13px / 16px | 700 |
| `{typography.directory}` | duolingo-sans | 24px / 40px | 700 |
| `{typography.subject}` | duolingo-sans | 17px / 20.4px | 700 |
| `{typography.learners}` | duolingo-sans | 17px / 20px | 400 |
| `{typography.compact}` | duolingo-sans | 15px / 18px | 700 |

## Layout

The fixed white bar holds a 988px wide, 70px high navigation row above a 2px border. The opening fills a 900px tall desktop viewport. The right column gives the heading 480px and centers a 330px action stack 40px below. Place the second action 12px below the first. An 80px subject strip spans the page. Below it the opening explanation runs 457px wide, followed by a second one aligned to the right half.

The directory has a blue 70px header. Inside the 912px desktop body, start the first tile at x = 288px. Four 200px tiles use 22px horizontal gaps and 24px between rows.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Main action | 0 4px 0 rgb(88,167,0) | Green welcome action |
| Alternate | 0 2px 0 rgb(229,229,229) | White welcome action |

Paint the face and lip within the 50px hit area. A course tile instead uses a 2px border that grows to 4px on its bottom edge.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.button}` | 12px | Welcome and store actions |
| `{rounded.course}` | 16px | Course choices and directory actions |

## Components

### Welcome actions

The 46px face of `{components.button-primary}` moves down 4px on press. Remove its shadow at the same time. `{components.button-primary-hover}` uses brightness 1.1 over the original color. The 48px face of `{components.button-secondary}` has a 2px outline. It darkens to brightness 0.9 on hover and travels 2px on press. Both actions use 16px horizontal padding.

### Navigation and directory

The desktop language control `{components.nav-link}` brightens to 1.1 over 200ms on hover. Its color token stays the same. Use the 44px `{components.directory-action}` in the course header. Inside `{components.course}` center an 88 × 68px image above `{components.subject}`. Leave 6px before `{components.learners}`. Hover darkens the tile to brightness 0.9. Keep `{components.course-muted}` at the same height.

### Download and footer

Use paired `{components.store}` actions with a 10px internal gap below the large download heading. The green footer begins with 19px headings over `{components.footer-link}` groups. A smaller 13px language list closes the page.

## Do's and Don'ts

- Keep the press distance equal to the visible lip.
- Center short names and learner counts on the same axis.
- Avoid recoloring the welcome page with the directory theme.

## Responsive Behavior

| Width | Welcome title | Download title | Course tile |
|---|---|---|---|
| 1440px | 32px | 64px | 200px |
| 768px | 32px | 48px | 151px |
| 390px | 32px | 36px | 159px |

The language selector appears at 1080px. At 768px the illustration moves above the title and the subject strip remains. At 390px the strip disappears and the actions sit 30px from either edge. The directory retains a 217px tile height across these widths. Two phone columns have a 12px gap. The tablet tile width comes from the dark directory.

## Iteration Guide

Check the face and shadow together through a full press. Run long subject names beside short ones on a narrow phone, then change the device appearance while the directory is visible.

## Known Gaps

The dark treatment belongs to the course directory. The welcome page kept its white background, dark headline and green footer. No separate theme switch was visible. The public lesson route returned to the welcome page. Signed-in lessons, progress, keyboard ring styling and character animation remain outside this entry.
