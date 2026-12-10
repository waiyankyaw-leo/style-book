# Contributing to Style Book

Thanks for helping. Style Book is a free library of `DESIGN.md` files for AI agents and for anyone learning how frontend design systems work. Every value in it is measured from a live website, so the most useful help is a measurement.

## Ways to help

| You want to… | Do this |
|---|---|
| Fix a wrong value | Open an issue with the page URL, the element (a selector or a short description), the value in the file and the value you measured |
| Ask for a brand | Open an issue with the site's address and the pages that matter most (home, listing, product, checkout…) |
| Add a brand | Add a measured DESIGN.md under design-md/<brand>/ and open a pull request |

## The rules

1. **Real values only.** Every colour, size, weight, radius and shadow comes from the live site's stylesheets or computed styles. Nothing guessed, nothing "close enough".
2. **Say what you could not measure.** It goes under **Known Gaps** in the file, in plain words.
3. **No logos or artwork.** Previews use the generic swatch icon and the brand's name as text, never its logo, marks or photos.
4. **No commercial fonts.** Name the brand's font, but never add its files. Previews use the site's own fallback or a free font.
5. **Plain words.** Descriptions say what something is and where it is used. Keep colour codes in the tokens, not in the prose.
6. **Leave the site as you found it.** Never click consent banners, sign in, or place orders on the site you scan.

## Before you open a pull request

Start each new DESIGN.md with `version: "1"` in its YAML front matter.

Use an existing file in [design-md](design-md/) as your template. In the pull request, include the pages and date of your measurements and explain how to reproduce them.

## Licence

By contributing you agree that your work is shared under the [MIT License](LICENSE).
