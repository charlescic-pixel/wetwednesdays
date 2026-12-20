# Font palette

Wet Wednesdays uses **three fonts**, each with one job. They are free Google Fonts chosen to match the three lettering styles in the [Grey Lynn Firehouse](https://greylynnfirehouse.co.nz/) logo, where it all started. They sit inside our [Bauhaus foundation](BAUHAUS.md) and use only the [colour palette](COLOUR-PALETTE.md) (burgundy and beige).

| Job | Font | Style | Use |
|---|---|---|---|
| Name | [Pinyon Script](https://fonts.google.com/specimen/Pinyon+Script) | Regular, written as *Wet Wednesdays* | The brand name wherever it is written out in full, and one short tagline |
| Initials and headings | [Libre Caslon Text](https://fonts.google.com/specimen/Libre+Caslon+Text) | Bold (700), capitals | The initials **WW** and big headings |
| Label | [Arimo](https://fonts.google.com/specimen/Arimo) | Bold (700), capitals, wide spacing | `EST.` lines, descriptors, buttons |
| Body text | [Arimo](https://fonts.google.com/specimen/Arimo) | Regular (400) | Website and label text |

Preview: open [palette/fonts-preview.html](../palette/fonts-preview.html) or [palette/brand-preview.html](../palette/brand-preview.html) in a browser. They need an internet connection to load the fonts.

## How they fit together

The big initials **WW** are set in Libre Caslon Text Bold, and the full name *Wet Wednesdays* is written in Pinyon Script next to or under them. Small bold labels support them.

```
Wet Wednesdays            <- Name (Pinyon Script)
WW                        <- Initials (Libre Caslon Text Bold)
EVERY WEDNESDAY           <- Label (Arimo Bold, wide spacing), optional
```

## Rules

- **The name is always written *Wet Wednesdays*** in Pinyon Script, in capital W and lower case. Never in all capitals and never in another font. (All capitals were tried and undone: the script capitals are too hard to read.)
- **Initials WW are always Libre Caslon Text Bold** (capitals).
- **Label is always bold capitals with wide spacing** (about 0.2 em). Keep it small.
- **Script is not for long text,** headings other than the name, buttons or paragraphs.
- **Script needs size.** It is thin, so keep it at 24 px or more, and use a bigger size on garments and small logos so the strokes do not disappear.
- **No other fonts.** If you need a font that is not here, ask first.
- **Burgundy on beige, or beige on burgundy,** the same as the colour palette.

## Where the fonts are used on the shirts

- **Front:** the small shield only (motto in Arimo Bold, WW in Libre Caslon Text Bold, "Est." in Pinyon Script, 2026 in Arimo Bold). No name on the front.
- **Back:** "Wet Wednesdays" in Pinyon Script, large, just under the neck; "Auckland Bar Tour 2026" in Arimo Bold, underlined; then the bar list: bar names in Libre Caslon Text Bold capitals, suburbs in Arimo Bold in normal case, no numbering.

## Wet Wednesdays Caps (our own capitals font)

A real font file you can install: [fonts/WetWednesdaysCaps.ttf](../fonts/WetWednesdaysCaps.ttf). See [fonts/preview.html](../fonts/preview.html) for a specimen.

- Capitals A to Z, numbers 0 to 9 and basic punctuation. Typing lower case gives the same capitals.
- Made from Libre Caslon Text Bold (SIL Open Font License, so changing and renaming it is allowed), with the letters set tight so the serifs touch and overlap, so they read as one tight, bold block.
- It does not copy the Firehouse's lettering. It only borrows the idea of tightly joined bold serif capitals.
- Rebuild it with `python tools/build_font.py`.
- Use it for big capital headings. Do not use it for paragraphs.
- Limits: no accents, no joined letter pairs, and no edge between overlapping letters, so overlaps merge into one shape.

## How close are these to the Firehouse fonts?

These are the closest free matches I found, not the exact fonts. The lettering in the Firehouse logo looks custom or from a paid font. I compared about a dozen free serif and script fonts side by side and picked the ones above. The Firehouse website itself loads different fonts (Bonny, Ballet and Arimo), but Bonny is a thin condensed font that does not match the bold lettering in the logo, so I did not use it.

I did not use the Firehouse's logo artwork or its TGLF monogram. It is their mark, so the reference images are kept locally and not in this repo.

## History

The first version of this page used Libre Caslon Text Bold for the brand name and Pinyon Script only for a tagline. It was changed so the name itself is in Pinyon Script, as *Wet Wednesdays*. A try-out in all capitals was undone because the script capitals are hard to read.

## Files for reference

- [palette/fonts.json](../palette/fonts.json): font names, weights, roles and fallbacks
- [palette/fonts.css](../palette/fonts.css): CSS variables and the font imports for the website
- [palette/fonts-preview.html](../palette/fonts-preview.html) and `fonts-preview.png`: a specimen page
- [palette/brand-preview.html](../palette/brand-preview.html): colours, fonts and logos on one page

## Still to do

- Check the font licences if we ever print on garments with a supplier that needs them. All three are open-licence Google Fonts.
