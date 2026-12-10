---
version: alpha
name: TikTok-design-analysis
analyzedBy: Claude (extracted from the live site's CSS variables and computed styles)
# Third-party analysis, not affiliated with TikTok. A style reference only: do not reuse their logo, marks or name.
source: "Live site, desktop 1440px, 2026-12-10, light theme (the site follows the device setting), then both pages again with the device set to dark. Pages scanned: /explore and the public profile /@tiktok. The For You page did not render in an automated browser and is not covered."
sourceFiles: "Theme tokens are CSS custom properties on the root element from TikTok's TUX design system, named --tux-color* (for example --tux-colorPrimary, --tux-colorTextPrimary). The names in comments below are those variables; values without one were read from rendered elements."
description: "A white page that hands the screen to the videos. Text is a near-black ink with softer greys for names and counts, every quiet control sits on a faint grey pill, and one hot pink-red is kept for the two actions that matter: Log in and Follow. A matching dark theme swaps the page to black and the ink to soft white."

colors:
  primary: "#fe2c55"          # --tux-colorPrimary (light); Log in and Follow fill, in both themes
  primary-hover: "#ea284e"    # --tux-colorPrimary-tint-8 (light); Log in under the pointer, both themes
  on-primary: "#ffffff"       # label on pink-red buttons
  accent-text: "#fe2c55"      # --tux-colorLink; the active side-menu item
  secondary: "#20d5ec"        # --tux-colorSecondary; the brand cyan (declared; not measured on an element)
  canvas: "#ffffff"           # --tux-v2-color-brand-tiktok-background; page and side menu
  ink: "#000000"              # side-menu items, active chip, stat numbers, Message label
  text: "#161823"             # --tux-colorTextPrimary; profile name, bio, section titles, active profile tab
  text-secondary: "#000000a6" # creator names under videos (black at 65%)
  chip-text: "#000000a6"      # inactive category chips (black at 65%)
  text-muted: "#0000007a"     # the @handle, inactive segment buttons (black at 48%)
  text-tertiary: "#16182380"  # --tux-colorTextTertiary; footer links, copyright
  text-placeholder: "#00000057" # "Search" placeholder (black at 34%)
  tab-inactive: "#73747b"     # inactive profile tabs (Favorites, Liked)
  fill-soft: "#0000000d"      # active chip, Message and icon buttons, search pill, side-menu hover, segment track (black at 5%)
  surface-soft: "#16182308"   # --tux-colorBGView; playlist cards
  placeholder: "#1618230f"    # --tux-colorBGPlaceholderDefault; behind a video thumbnail while it loads
  line: "#1618231f"           # --tux-colorLineSecondary; the Refresh button border
  line-hover: "#d0d1d3"       # the Refresh button border under the pointer (not a named variable)
  outline-fill: "#ffffff"     # the Refresh button fill
  outline-hover: "#f8f8f8"    # --tux-colorBGCreation3 (light); the Refresh button under the pointer
  segment-on: "#ffffff"       # the selected Latest / Popular / Oldest button
  canvas-dark: "#000000"      # dark theme page and side menu
  ink-dark: "#f6f6f6"         # dark theme side-menu items, active chip, stat numbers
  text-dark: "#ffffffe6"      # --tux-colorTextPrimary (dark); white at 90%
  text-secondary-dark: "#ffffffbf" # --tux-colorTextSecondary (dark); creator names, white at 75%
  chip-text-dark: "#ffffffe0" # dark theme inactive chips, white at 88%
  text-muted-dark: "#ffffff99" # dark theme @handle and inactive segments, white at 60%
  text-tertiary-dark: "#ffffff80" # --tux-colorTextTertiary (dark); footer links, white at 50%
  tab-inactive-dark: "#ffffff80"  # dark theme inactive profile tabs, white at 50%
  fill-soft-dark: "#ffffff21" # dark theme chip, Message, search and hover fill, white at 13%
  surface-soft-dark: "#ffffff14" # dark theme playlist cards, thumbnail backing and Refresh fill, white at 8%
  segment-on-dark: "#3a3a3a"  # dark theme selected segment button
  accent-text-dark: "#ff3b5c" # --tux-colorPrimary / --tux-colorLink (dark); active side-menu item
  outline-hover-dark: "#121212" # --tux-colorBGPrimary (dark); the Refresh button under the pointer

typography:
  display-title:  { fontFamily: TikTokDisplayFont, fontSize: 24px, fontWeight: 700, lineHeight: 30px }  # profile name, empty-state title
  tab:            { fontFamily: TikTokFont, fontSize: 18px, fontWeight: 600, lineHeight: 24px }         # Videos / Favorites / Liked
  button-lg:      { fontFamily: TikTokDisplayFont, fontSize: 18px, fontWeight: 600, lineHeight: 25px }  # Refresh
  button:         { fontFamily: TikTokSans, fontSize: 16px, fontWeight: 600, lineHeight: 20.8px, letterSpacing: 0.03px }  # Follow, Message
  nav:            { fontFamily: TikTokFont, fontSize: 16px, fontWeight: 500, lineHeight: 21px, letterSpacing: 0.15px }    # side menu, Log in
  section-title:  { fontFamily: TikTokFont, fontSize: 16px, fontWeight: 600, lineHeight: 20px }         # "Playlists"
  stat:           { fontFamily: TikTokFont, fontSize: 16px, fontWeight: 700, lineHeight: 21px }         # 97.7M
  body-lg:        { fontFamily: TikTokFont, fontSize: 16px, fontWeight: 400, lineHeight: 21px }         # bio, stat labels, @handle
  footer-heading: { fontFamily: TikTokDisplayFont, fontSize: 15px, fontWeight: 700, lineHeight: 22px }  # Company, Program, Terms & Policies
  chip:           { fontFamily: TikTokSans, fontSize: 14px, fontWeight: 600, lineHeight: 18.2px, letterSpacing: 0.09px }  # category chips
  body:           { fontFamily: TikTokFont, fontSize: 14px, fontWeight: 400, lineHeight: 18px }         # creator names; most common style
  input:          { fontFamily: TikTokFont, fontSize: 14px, fontWeight: 400, lineHeight: 21px, letterSpacing: 0.15px }  # search placeholder
  button-sm:      { fontFamily: TikTokSans, fontSize: 13px, fontWeight: 600, lineHeight: 16.9px, letterSpacing: 0.13px } # Get Coins, Get App
  segment:        { fontFamily: TikTokFont, fontSize: 13px, fontWeight: 500, lineHeight: 19.5px }      # Latest / Popular / Oldest
  meta:           { fontFamily: TikTokFont, fontSize: 13px, fontWeight: 400, lineHeight: 17px }         # "3 posts"
  count:          { fontFamily: TikTokFont, fontSize: 12px, fontWeight: 600, lineHeight: 15.6px }       # like count on a thumbnail
  caption:        { fontFamily: TikTokFont, fontSize: 12px, fontWeight: 600, lineHeight: 16px }         # copyright

rounded:
  xs: 4px          # segment buttons, Refresh
  sm: 6px          # Log in, the segment track
  md: 8px          # most common radius on Explore; video thumbnails
  lg: 12px         # the large featured video, playlist cards
  pill: 9999px     # chips, Follow, Message, icon buttons, search; avatars are circles (border-radius 50%)

spacing:
  xxs: 2px         # segment track inset
  xs: 6px          # segment button and search vertical padding
  sm: 8px          # chip side padding; most common gap
  md: 10px         # playlist card padding; search side padding
  base: 12px       # gaps in rows of stats and buttons
  lg: 16px         # button side padding; side-menu side padding; grid gap
  xl: 24px         # space between grid rows

components:
  side-nav:            { backgroundColor: "{colors.canvas}", textColor: "{colors.ink}", typography: "{typography.nav}", padding: 0px 16px, width: 240px }
  nav-item:            { textColor: "{colors.ink}", typography: "{typography.nav}", height: 32px }
  nav-item-hover:      { backgroundColor: "{colors.fill-soft}", textColor: "{colors.ink}", typography: "{typography.nav}", height: 32px }
  nav-item-active:     { textColor: "{colors.accent-text}", typography: "{typography.nav}", height: 32px }
  search:              { backgroundColor: "{colors.fill-soft}", textColor: "{colors.text-placeholder}", typography: "{typography.input}", rounded: "{rounded.pill}", padding: 6px 10px, height: 40px }
  button-primary:      { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.nav}", rounded: "{rounded.sm}", padding: 1px 16px, height: 40px }
  button-primary-hover: { backgroundColor: "{colors.primary-hover}", textColor: "{colors.on-primary}", typography: "{typography.nav}", rounded: "{rounded.sm}", padding: 1px 16px, height: 40px }
  button-follow:       { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 1px 16px, height: 44px }
  button-secondary:    { backgroundColor: "{colors.fill-soft}", textColor: "{colors.ink}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 1px 16px, height: 44px }
  icon-button:         { backgroundColor: "{colors.fill-soft}", textColor: "{colors.ink}", rounded: "{rounded.pill}", size: 44px }
  button-outline:      { backgroundColor: "{colors.outline-fill}", textColor: "{colors.text}", typography: "{typography.button-lg}", rounded: "{rounded.xs}", padding: 6px 8px, height: 48px }
  button-outline-hover: { backgroundColor: "{colors.outline-hover}", textColor: "{colors.text}", typography: "{typography.button-lg}", rounded: "{rounded.xs}", padding: 6px 8px, height: 48px }
  chip:                { textColor: "{colors.chip-text}", typography: "{typography.chip}", rounded: "{rounded.pill}", padding: 0px 8px, height: 32px }
  chip-active:         { backgroundColor: "{colors.fill-soft}", textColor: "{colors.ink}", typography: "{typography.chip}", rounded: "{rounded.pill}", padding: 0px 8px, height: 32px }
  video-card:          { backgroundColor: "{colors.placeholder}", rounded: "{rounded.md}" }
  video-card-featured: { backgroundColor: "{colors.placeholder}", rounded: "{rounded.lg}", width: 558px, height: 351px }
  like-count:          { textColor: "{colors.on-primary}", typography: "{typography.count}" }
  creator-name:        { textColor: "{colors.text-secondary}", typography: "{typography.body}" }
  profile-name:        { textColor: "{colors.text}", typography: "{typography.display-title}" }
  profile-handle:      { textColor: "{colors.text-muted}", typography: "{typography.body-lg}" }
  stat-number:         { textColor: "{colors.ink}", typography: "{typography.stat}" }
  stat-label:          { textColor: "{colors.ink}", typography: "{typography.body-lg}" }
  tab:                 { textColor: "{colors.tab-inactive}", typography: "{typography.tab}", height: 46px }
  tab-active:          { textColor: "{colors.text}", typography: "{typography.tab}", height: 46px }
  segment-track:       { backgroundColor: "{colors.fill-soft}", rounded: "{rounded.sm}", padding: 2px }
  segment:             { textColor: "{colors.text-muted}", typography: "{typography.segment}", rounded: "{rounded.xs}", padding: 6px 10px }
  segment-active:      { backgroundColor: "{colors.segment-on}", textColor: "{colors.ink}", typography: "{typography.segment}", rounded: "{rounded.xs}", padding: 6px 10px }
  section-title:       { textColor: "{colors.text}", typography: "{typography.section-title}" }
  playlist-card:       { backgroundColor: "{colors.surface-soft}", textColor: "{colors.text}", typography: "{typography.section-title}", rounded: "{rounded.lg}", padding: 10px, width: 300px, height: 90px }
  playlist-meta:       { textColor: "{colors.text-tertiary}", typography: "{typography.meta}" }
  footer-link:         { textColor: "{colors.text-tertiary}", typography: "{typography.footer-heading}" }
  copyright:           { textColor: "{colors.text-tertiary}", typography: "{typography.caption}" }
  side-nav-dark:       { backgroundColor: "{colors.canvas-dark}", textColor: "{colors.ink-dark}", typography: "{typography.nav}", padding: 0px 16px, width: 240px }
  nav-item-active-dark: { textColor: "{colors.accent-text-dark}", typography: "{typography.nav}", height: 32px }
  button-secondary-dark: { backgroundColor: "{colors.fill-soft-dark}", textColor: "{colors.ink-dark}", typography: "{typography.button}", rounded: "{rounded.pill}", padding: 1px 16px, height: 44px }
  button-outline-dark: { backgroundColor: "{colors.surface-soft-dark}", textColor: "{colors.text-dark}", typography: "{typography.button-lg}", rounded: "{rounded.xs}", padding: 6px 8px, height: 48px }
  button-outline-hover-dark: { backgroundColor: "{colors.outline-hover-dark}", textColor: "{colors.text-dark}", typography: "{typography.button-lg}", rounded: "{rounded.xs}", padding: 6px 8px, height: 48px }
  chip-dark:           { textColor: "{colors.chip-text-dark}", typography: "{typography.chip}", rounded: "{rounded.pill}", padding: 0px 8px, height: 32px }
  creator-name-dark:   { textColor: "{colors.text-secondary-dark}", typography: "{typography.body}" }
  profile-handle-dark: { textColor: "{colors.text-muted-dark}", typography: "{typography.body-lg}" }
  tab-dark:            { textColor: "{colors.tab-inactive-dark}", typography: "{typography.tab}", height: 46px }
  segment-active-dark: { backgroundColor: "{colors.segment-on-dark}", textColor: "{colors.text-dark}", typography: "{typography.segment}", rounded: "{rounded.xs}", padding: 6px 10px }
  footer-link-dark:    { textColor: "{colors.text-tertiary-dark}", typography: "{typography.footer-heading}" }
---

# TikTok

## Overview

> Third-party analysis. Not affiliated with or endorsed by TikTok. Values were measured from the public website; the name, logo and marks belong to their owners.

TikTok's web pages are built to get out of the way of the videos. The page is plain white, there are no section backgrounds or cards with shadows, and the video thumbnails carry all of the colour. Text is a near-black ink, with softer, see-through greys for creator names, handles, counts and footer links.

Every quiet control (category chips, the Message button, round icon buttons, the search field) sits on the same faint grey pill. One hot pink-red is kept for the two actions TikTok wants you to take: **Log in** in the side menu and **Follow** on a profile. The same pink-red marks the page you are on in the side menu.

Type comes from three families of TikTok's own: **TikTokFont** for most text, **TikTokDisplayFont** for big titles and the footer headings, and **TikTok Sans** for the newer chips and buttons. TikTok Sans is free on Google Fonts; the other two are not public.

The site follows the device's light or dark setting (and has a Dark mode choice under More). Dark turns the page black and the ink soft white, and the grey pills become see-through white. The pink-red buttons stay the same. Both themes are described here.

## Colors

### Brand & Action
- **Primary** (`{colors.primary}` — #fe2c55): the fill of Log in and Follow, in both themes.
- **Primary Hover** (`{colors.primary-hover}` — #ea284e): Log in under the pointer.
- **Accent Text** (`{colors.accent-text}` — #fe2c55; dark `{colors.accent-text-dark}` — #ff3b5c): the active side-menu item. In dark it is a touch lighter than the buttons.
- **Secondary** (`{colors.secondary}` — #20d5ec): the brand cyan, declared in the design system but not measured on an element.

### Surface
- **Canvas** (`{colors.canvas}` — #ffffff; dark `{colors.canvas-dark}` — #000000): the page and side menu.
- **Soft Fill** (`{colors.fill-soft}` — black at 5%; dark `{colors.fill-soft-dark}` — white at 13%): the shared pill behind quiet controls and side-menu hover.
- **Soft Surface** (`{colors.surface-soft}`; dark `{colors.surface-soft-dark}`): playlist cards.
- **Placeholder** (`{colors.placeholder}`): behind a thumbnail while the video image loads.

### Text
- **Ink** (`{colors.ink}` — #000000; dark `{colors.ink-dark}` — #f6f6f6): side-menu items, the active chip, stat numbers.
- **Text** (`{colors.text}` — #161823; dark `{colors.text-dark}`): the profile name, bio and section titles.
- **Secondary** (`{colors.text-secondary}`, `{colors.chip-text}`): creator names and inactive chips.
- **Muted** (`{colors.text-muted}`): the @handle and inactive segment buttons.
- **Tertiary** (`{colors.text-tertiary}`): footer links and the copyright line.
- **Inactive Tab** (`{colors.tab-inactive}` — #73747b): Favorites and Liked on a profile.

### Lines
- **Line** (`{colors.line}`): the 1px border of the Refresh button; **Line Hover** (`{colors.line-hover}`) under the pointer. Explore and the profile draw almost no lines: the only rule is the 2px bar under the active profile tab.

## Typography

### Font Family
**TikTokFont** for most text, **TikTokDisplayFont** for titles, **TikTok Sans** for chips and the Follow and Message buttons. Fallbacks declared by the site: Arial, Tahoma, then system sans-serif. TikTok Sans is free on Google Fonts; TikTokFont and TikTokDisplayFont are not public.

### Hierarchy

| Token | Size / Weight / Line | Use |
|---|---|---|
| `display-title` | 24px / 700 / 30px | Profile name, empty-state title |
| `tab` | 18px / 600 / 24px | Profile tabs |
| `button-lg` | 18px / 600 / 25px | Refresh |
| `button` | 16px / 600 / 20.8px | Follow, Message |
| `nav` | 16px / 500 / 21px | Side menu, Log in |
| `section-title` | 16px / 600 / 20px | "Playlists" |
| `stat` | 16px / 700 / 21px | Follower and like counts |
| `body-lg` | 16px / 400 / 21px | Bio, stat labels, @handle |
| `footer-heading` | 15px / 700 / 22px | Footer links |
| `chip` | 14px / 600 / 18.2px | Category chips |
| `body` | 14px / 400 / 18px | Creator names; the most common style |
| `input` | 14px / 400 / 21px | Search placeholder |
| `button-sm` | 13px / 600 / 16.9px | Get Coins, Get App |
| `segment` | 13px / 500 / 19.5px | Latest / Popular / Oldest |
| `meta` | 13px / 400 / 17px | "3 posts" |
| `count` | 12px / 600 / 15.6px | Like count on a thumbnail |
| `caption` | 12px / 600 / 16px | Copyright |

### Principles
Small and even: nothing on Explore is bigger than 18px, and the profile name tops out at 24px. Weight does the work instead of size: 400 to read, 500–600 for anything you press, 700 for names and numbers.

## Layout

### Spacing System
Tight steps from 2px to 24px: 8px is the most common gap, 16px is the side padding of buttons and the side menu, 24px separates rows of videos.

### Grid & Container
A 240px side menu on the left, the content to its right. Explore opens with one large video (558 × 351px at 1440px) beside two columns of smaller ones, then rows of six portrait thumbnails.

### Whitespace Philosophy
No section bands or cards: white space and the thumbnails' own edges separate everything.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Page, side menu, thumbnails, buttons |
| Raised | `rgba(0,0,0,0.06) 0 2px 8px` | The selected segment button |
| Floating | `rgba(0,0,0,0.1) 0 6px 24px` | The round refresh button floating over Explore |

### Decorative Depth
None. All colour and depth comes from the videos themselves.

## Shapes

### Border Radius Scale

| Token | Value | Use |
|---|---|---|
| `xs` | 4px | Segment buttons, Refresh |
| `sm` | 6px | Log in, the segment track |
| `md` | 8px | Video thumbnails |
| `lg` | 12px | The large featured video, playlist cards |
| `pill` | 9999px | Chips, Follow, Message, icon buttons, search |

Avatars are full circles (border-radius 50%).

## Components

### Buttons

**`button-primary`**: the side-menu Log in, pink-red with a white label, 200 × 40px, 6px corners, 16px / 500. Under the pointer it deepens to `{colors.primary-hover}` (`button-primary-hover`).

**`button-follow`** and **`button-secondary`**: the profile pair, 44px tall full pills with 16px side padding and 16px / 600 TikTok Sans labels. Follow is pink-red; Message sits on the soft grey fill with an ink label.

**`icon-button`**: 44px circles on the soft grey fill (add friend, share, more).

**`button-outline`**: Refresh on the empty state, white with a 1px faint border, 48px tall, 4px corners, 18px / 600. Under the pointer the fill turns `{colors.outline-hover}` and the border `{colors.line-hover}`.

### Chips & Segments

**`chip`** / **`chip-active`**: the category row on Explore, 32px tall pills with 8px side padding and 14px / 600 TikTok Sans. The active chip sits on the soft grey fill in full ink; the others have no fill and softer text.

**`segment-track`**, **`segment`**, **`segment-active`**: Latest / Popular / Oldest on a profile. A soft grey track with 6px corners and 2px inset holds 13px / 500 buttons; the selected one turns white with a small shadow.

### Inputs

**`search`**: the side-menu search, a 208 × 40px pill on the soft grey fill with a magnifier and a 14px placeholder at 34% black. No border.

### Video & Profile

**`video-card`**: thumbnails with 8px corners (12px on the large featured one), the heart and like count in 12px / 600 white at the bottom left, and the creator's avatar and name (`creator-name`) under it.

**`profile-name`**, **`profile-handle`**, **`stat-number`**, **`stat-label`**: a 24px / 700 name beside a 16px handle in muted grey, then counts in 16px / 700 with 16px / 400 labels.

**`tab`** / **`tab-active`**: Videos / Favorites / Liked, 18px / 600; the active tab is ink with a 2px ink bar under it, 146px wide.

**`playlist-card`**: 300 × 90px, soft surface, 12px corners, 10px padding, a square cover on the left and a 13px "posts" count (`playlist-meta`).

### Navigation

**`side-nav`**: 240px wide, white, 16px side padding: wordmark, search, the menu items (`nav-item`, 16px / 500 with an icon), Log in, then the footer links. The current page is pink-red (`nav-item-active`); a row under the pointer gets the soft grey fill (`nav-item-hover`).

**`footer-link`**: Company, Program, Terms & Policies in 15px / 700 at 50% ink, and a 12px copyright line.

## Do's and Don'ts

### Do
- Keep the page plain and let images carry the colour.
- Put every secondary control on the same soft grey pill.
- Save the pink-red for the one action that matters on the screen.
- Use see-through greys for secondary text so it works on both themes.

### Don't
- Don't add shadows to cards or thumbnails.
- Don't use pink-red for text links or decoration; it is for actions and the current page only.
- Don't add borders around fields or chips; a fill is the only edge.

## Responsive Behavior

### Breakpoints
Measured on Explore at each width (2026-12-10), in both themes at 390 and 768px.

| Width | What changes |
|---|---|
| 390px | Side menu folds to a 72px icon rail; two columns of thumbnails |
| 768px | 72px icon rail; the featured video spans the full width, then three columns |
| 1024px | 72px icon rail; the featured video beside one column, then four columns |
| 1440px | The full 240px side menu with labels; featured video beside two columns, then six |

No horizontal overflow at any width.

## Iteration Guide

1. Reference tokens by name (`{colors.primary}`, `{rounded.pill}`) rather than hex values.
2. Pick the theme first. Light uses the plain tokens; dark uses the `-dark` tokens. The pink-red buttons stay the same in both.
3. Many greys are see-through (the last two hex digits are opacity). Keep them that way so they adapt to whatever is behind them.
4. Every value here was measured from the live site on 2026-12-10. When you add or correct one, re-measure it and note the page it came from.

## Known Gaps

- **Pages not scanned:** the For You feed (it did not render in an automated browser), video pages and comments, LIVE, Upload, messages, settings.
- **Signed out only:** everything was measured without an account.
- **Hover on TikTok Sans chips and pill buttons:** these draw hover on a separate layer whose colour could not be read; only Log in, the side-menu rows and Refresh were measured under the pointer.
- **States not observed:** pressed and keyboard-focus states, form errors, the open More menu's own styling.
- **Profile videos:** the profile's video grid showed an error on both visits, so its thumbnails were not measured; Explore's were.
- **Fonts:** TikTokFont and TikTokDisplayFont are not public. TikTok Sans is free on Google Fonts.
- **Secondary cyan:** declared in the design system; not seen on an element apart from the logo, which is an image.
- **Lint status:** `@google/design.md` reports 0 errors and 13 warnings. Three are real and kept as measured: white on the pink-red is 3.68:1 (4.28:1 on the hover shade), below WCAG AA for 16px text. Eight compare text with a see-through fill as if nothing were behind it; on the white or black page the real contrast is high (ink on the soft grey pill is about 19:1). Two are border colours a component can't reference in this format (`line`, `line-hover`).
