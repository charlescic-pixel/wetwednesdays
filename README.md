# Wet Wednesdays

> **Design foundation:** everything here is based on the Bauhaus. See [docs/BAUHAUS.md](docs/BAUHAUS.md) and check any new work against it.
>
> **Colours:** use only the [colour palette](docs/COLOUR-PALETTE.md) (burgundy and beige only).
>
> **Fonts:** use only the [font palette](docs/FONT-PALETTE.md) (Pinyon Script for the name, Libre Caslon Text for WW, Arimo for labels).

I want to create a clothing brand called **Wet Wednesdays**.

## The idea

Wet Wednesdays was started by a group of friends who get together every Wednesday to connect over some beers, hence the name.

## Where it started

It all began at **The Grey Lynn Firehouse** in Grey Lynn, Auckland, a pub with firehouse roots. ([greylynnfirehouse.co.nz](https://greylynnfirehouse.co.nz/))

## Logo concept

The logo should feel like a local pub badge: relaxed, a bit cheeky, and easy to stitch or print on a tee, cap or tote.

### Ideas to explore

1. **The Wet W.** A bold "W" (or "WW") with a water drop or beer-foam drip running off it. Simple enough to work as a small chest print or a cap embroidery.
2. **Fire station badge.** A round emblem nodding to the firehouse where it all started. It could show a beer glass with a flame or a hose-spray, with "Wet Wednesdays" curved around the edge and "Grey Lynn" along the bottom.
3. **Wednesday stamp.** A rubber-stamp or bar-tab style mark reading "WED" with a beer-glass ring stain behind it. Casual, and good for hang tags and packaging.
4. **Cheers.** Two glasses clinking, drawn with a single line. It is a nod to the group of friends getting together.

### Look and feel

Follow the [Bauhaus foundation](docs/BAUHAUS.md): simple geometric shapes, the [font palette](docs/FONT-PALETTE.md) for lettering, few colours, nothing decorative that does not have a job.

- **Style:** hand-drawn, slightly imperfect, vintage pub signage.
- **Colours:** use the [brand palette](docs/COLOUR-PALETTE.md): burgundy and beige only.
- **Type:** a chunky, friendly serif or a worn stencil face for the name.
- **Must work:** one colour on a black tee, tiny on a woven label, and large on the back of a hoodie.

### Next steps

- [ ] Sketch the four ideas on paper
- [ ] Pick the top two and refine them
- [ ] Test each on a tee, cap and label mock-up

## Logo tips from Logo Geek

Notes from the free [Logo Designers Boxset](https://boxset.logogeek.uk/) by Ian Paget (Logo Geek), put in my own words and tied back to Wet Wednesdays.

### What makes a good logo

A good logo is:

- **Simple:** simple shapes are easier to recognise and remember.
- **Memorable:** it should stand out from other brands, and colour helps people recognise it fast.
- **Appropriate:** it should suit the brand and the people who will wear it.
- **Versatile:** it has to work tiny (a woven label) and huge (the back of a hoodie), and in one colour as well as full colour.
- **Timeless:** avoid trends, because they date quickly.

For Wet Wednesdays, this backs up the minimalist direction: a shield and the WW initials in a simple, one-colour mark.

### Before drawing anything: write a short brief

Answer these questions in a few lines, and check every logo idea against the answers.

- **The business:** what's the name, what do we sell, what's the story? (Friends, Wednesdays, beers, The Grey Lynn Firehouse.)
- **The competition:** which other clothing brands look similar, and how are we different?
- **The audience:** who is the ideal customer, and what three words should they link with the brand?
- **Taste:** which brands, fonts and colours do we like, and which do we want to avoid?

### Coming up with ideas

- **Start on paper.** Sketch everything, including the bad ideas. Keep going until a few have real potential.
- **Word mapping:** write a word in the middle of a page (for example "Wednesday" or "firehouse") and branch out with every related word. The shield could come from this.
- **Picture mapping:** do the same with small drawings of icons and shapes, then look for ways to combine two of them, such as a shield and a beer glass.
- **Tell a story:** the logo can hint at the friends, the Wednesday ritual and the fire station.
- **Make a mood board** of images, fonts and logos with the right feel before settling on a direction.
- **Stuck?** Take a break, go for a walk and come back later.

### Showing the logos to people

- **Judge each logo against the brief**, not against personal taste.
- **Don't ask "what do you think?"** Ask "does this meet what we said we wanted?" instead.
- **Show the logo in real life:** on a tee, cap, tote and label, not on a blank page. Mock-up tools like Placeit can do this.
- **Show 3 to 5 options**, each in full colour with a small one-colour version in the corner.
- **Present all the options together before collecting feedback**, so reactions don't pile onto the first one.

### Files to get at the end

- **Vector files (SVG, PDF, EPS, AI)** for printers, embroiderers and signage. If you only get one type, make it a vector file.
- **PNG** (with a transparent background) and **JPG** for the website and social media.
- **Colour versions:** full colour, single colour black, and white. A white version needs the lines slightly thinner so it doesn't look heavier on a dark background.
- **Pantone colours** so printers match the colours exactly (CMYK can shift between print runs).
- **Different layouts (lockups):** shield beside the text, shield above the text, and the shield on its own as an icon.
- **A small-size version** that stays readable on woven labels and tiny prints.

## Mock-ups (T-shirts)

- **Shirts:** [mockups/preview.html](mockups/preview.html) shows four tees (solid or outline shield, burgundy or beige), front and back. The front has only the small shield in the middle of the chest. The back has "Wet Wednesdays", "Auckland Bar Tour 2026" and the list of Auckland bars with their suburbs.
- **Model photo:** `mockups/photo-white-tee-centre.png` (shield in the middle of the chest) and `photo-white-tee-outline.png` (outline shield). `photo-white-tee.png` has it on the left chest. `white-tee-back.svg` is the flat back view.
- **Rebuild:** `python tools/build_logos.py` then `python tools/build_tshirts.py`. The bar list is the `BARS` list in `tools/build_logos.py`.
- **Preview page:** [palette/brand-preview.html](palette/brand-preview.html) shows the palette, fonts, logos and shirts together.
