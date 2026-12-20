# Colour palette

This is the palette for everything Wet Wednesdays: logo, clothing, labels, website and packaging. It comes from the colours used on [The Grey Lynn Firehouse website](https://greylynnfirehouse.co.nz/), where it all started. It sits inside our [Bauhaus foundation](BAUHAUS.md): few colours, flat shapes, nothing decorative.

| Name | Hex | RGB | Use |
|---|---|---|---|
| Firehouse green | `#264E33` | 38, 78, 51 | Main colour: logo, headings, garments |
| Cream | `#F9F7EF` | 249, 247, 239 | Background, labels, tags, paper |
| Fire red | `#991C20` | 153, 28, 32 | Accent: the hydrant, small highlights |
| Deep red | `#820E12` | 130, 14, 18 | Darker accent: hover states, shadows, stitching |
| Black | `#000000` | 0, 0, 0 | Text and one-colour prints |

## Rules

- **Green and cream carry the brand.** Most of any design should be these two.
- **Red is the accent.** Use it sparingly, for example on the hydrant. Never red text on green.
- **Black is for text and one-colour work,** not for large areas.
- **No other colours.** The earlier red, yellow and blue Bauhaus concepts in Figma were placeholders and are replaced by this palette. The Bauhaus rules about shape and simplicity still apply.
- **One-colour first.** Every logo must also work in solid green, solid black, and reversed (cream on green).

## Contrast (checked)

| Combination | Ratio | Result |
|---|---|---|
| Green on cream | 8.8 : 1 | Passes for all text sizes |
| Cream on green | 8.8 : 1 | Passes for all text sizes |
| Fire red on cream | 7.7 : 1 | Passes for all text sizes |
| Deep red on cream | 9.7 : 1 | Passes for all text sizes |
| Black on cream | 19.6 : 1 | Passes for all text sizes |

## Files for reference

- [palette/palette.json](../palette/palette.json): names, hex, RGB and roles
- [palette/palette.css](../palette/palette.css): CSS variables for the website
- [palette/palette.svg](../palette/palette.svg): a swatch image

## Still to do

- Pick matching Pantone colours before printing (needed for exact matches).
- Rebuild the logos in Figma using this palette.
