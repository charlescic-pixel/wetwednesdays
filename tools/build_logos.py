"""Builds the Wet Wednesdays logo SVGs (text converted to outlines).
Run:  python tools/build_logos.py
 Output goes to logos/.
Colours come from docs/COLOUR-PALETTE.md (burgundy and beige only). Fonts: Libre Caslon Text, Arimo, Pinyon Script (SIL Open Font License). Needs: pip install fonttools uharfbuzz."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = os.path.dirname(os.path.abspath(__file__))
ALLCAPS = os.environ.get('ALLCAPS') == '1'   # ALLCAPS=1 tries the name in capitals (Pinyon Script caps): hard to read, so not the default
OUT = os.path.join(HERE, '..', 'logos')
OUTDIR = os.path.join(OUT, 'allcaps') if ALLCAPS else OUT
NAME, WET, WEDS = ('WET WEDNESDAYS', 'WET', 'WEDNESDAYS') if ALLCAPS else ('Wet Wednesdays', 'Wet', 'Wednesdays')
K1 = 0.6 if ALLCAPS else 1   # capitals are wider, so the name is set a little smaller
FONTS = os.path.join(OUT, 'fonts')

B, C = '#991C20', '#F9F7EF'   # burgundy, beige: the only two brand colours
G = R = D = K = B

import io
import uharfbuzz as hb

class Face:
    """A font instance (bold where variable), shaped with HarfBuzz so kerning is kept."""
    def __init__(self, filename, wght=None):
        tt = TTFont(os.path.join(FONTS, filename))
        if wght and 'fvar' in tt:
            tt = instantiateVariableFont(tt, {'wght': wght})
        buf = io.BytesIO(); tt.save(buf); data = buf.getvalue()
        self.tt = tt; self.gs = tt.getGlyphSet(); self.order = tt.getGlyphOrder(); self.upm = tt['head'].unitsPerEm
        self.hb = hb.Font(hb.Face(data))

FACES = {  # display = Libre Caslon Text Bold, label = Arimo Bold, script = Pinyon Script
    'display': Face('LibreCaslonText-VF.ttf', 700),
    'label': Face('Arimo-VF.ttf', 700),
    'script': Face('PinyonScript-Regular.ttf'),
}

def text(s, size, x, y, fill, bold=True, track=0, anchor='start', font=None, soft=0):
    """Text as outlined paths. (x, y) = baseline start/middle. font: display | label | script
    (default: display if bold else label)."""
    f = FACES[font or ('display' if bold else 'label')]
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(f.hb, buf, {'kern': True, 'liga': False})
    sc = size / f.upm
    items = [(i.codepoint, p.x_advance * sc, p.x_offset * sc, p.y_offset * sc) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]
    total = sum(a for _, a, _, _ in items) + track * (len(items) - 1)
    cx = x - (total / 2 if anchor == 'middle' else 0)
    out = []
    rnd = f' stroke="{fill}" stroke-width="{soft / sc:.1f}" stroke-linejoin="round"' if soft else ''   # soft = px of corner rounding
    for gid, adv, xo, yo in items:
        name = f.order[gid]
        pen = SVGPathPen(f.gs)
        f.gs[name].draw(pen)
        d = pen.getCommands()
        if d:
            out.append(f'<path transform="translate({cx + xo:.2f} {y - yo:.2f}) scale({sc:.5f} {-sc:.5f})" d="{d}" fill="{fill}"{rnd}/>')
        cx += adv + track
    return ''.join(out)

SHIELD = 'M80 62 C120 62 160 56 190 38 C220 56 260 62 300 62 L300 200 C300 262 245 312 190 350 C135 312 80 262 80 200 Z'   # smooth crest, box x 80-300, y 38-350
def shield(cx, top, h, mode, inner=True):
    """Crest-style shield. mode: solid (burgundy) | outline (beige, burgundy line) | rev (beige, for burgundy backgrounds).
    Returns svg and a function mapping the 'base' y used by the layouts (shield box y 38-350) to the page."""
    sc = h / 312
    tx, ty = cx - 190 * sc, top - 38 * sc
    fill, line = {'solid': (B, C), 'outline': (C, B), 'rev': (C, B)}[mode]
    g = f'<g transform="translate({tx:.2f} {ty:.2f}) scale({sc:.5f})">'
    if mode == 'outline':
        g += f'<path d="{SHIELD}" fill="{fill}" stroke="{B}" stroke-width="9" stroke-linejoin="round"/>'
    else:
        g += f'<path d="{SHIELD}" fill="{fill}" stroke="{fill}" stroke-width="14" stroke-linejoin="round"/>'
    g += '</g>'
    return g, (lambda y: ty + y * sc), sc

MOTTO = 'IN HOC SIGNO BIBAS'

def banner(cx, apex, fill, line, ink, R=300, half=14, size=15, track=1.6):
    """Curved ribbon with swallow-tail ends across the top; motto set along the arc in Arimo Bold."""
    import math
    cy = apex + R
    P = lambda r, a: f"{cx + r * math.sin(a):.2f} {cy - r * math.cos(a):.2f}"
    a2, nt = math.asin(150 / R), 0.09
    Ro, Ri = R + half, R - half
    d = (f"M{P(Ro, -a2)} A{Ro} {Ro} 0 0 1 {P(Ro, a2)} L{P(R, a2 - nt)} L{P(Ri, a2)} "
         f"A{Ri} {Ri} 0 0 0 {P(Ri, -a2)} L{P(R, -a2 + nt)} Z")
    out = f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="4" stroke-linejoin="round"/>'
    f = FACES['label']
    buf = hb.Buffer(); buf.add_str(MOTTO); buf.guess_segment_properties()
    hb.shape(f.hb, buf, {'kern': True, 'liga': False})
    sc = size / f.upm
    adv = [p_.x_advance * sc for p_ in buf.glyph_positions]
    total = sum(adv) + track * (len(adv) - 1)
    Rb = R - size * 0.716 / 2          # baseline radius: cap height centred in the band
    s_ = -total / 2
    for info, a_ in zip(buf.glyph_infos, adv):
        name = f.order[info.codepoint]
        pen = SVGPathPen(f.gs); f.gs[name].draw(pen); dd = pen.getCommands()
        th = (s_ + a_ / 2) / Rb
        if dd:
            x, y = cx + Rb * math.sin(th), cy - Rb * math.cos(th)
            out += (f'<g transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(th):.2f}) translate({-a_ / 2:.2f} 0)">'
                    f'<path transform="scale({sc:.5f} {-sc:.5f})" d="{dd}" fill="{ink}"/></g>')
        s_ += a_ + track
    return out

def svg(body, bg=C, size=380):
    b = f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">{b}{body}</svg>\n'

logos = {}
INK = lambda mode: C if mode in ('solid',) else B   # text colour inside a shield

# 1. Solid shield: motto, WW and Est. 2026 inside, name underneath (no banner)
g, Y, sc = shield(190, 30, 292, 'solid')
logos['1-shield'] = svg(g +
    text(MOTTO, 9.5, 190, Y(116), C, False, 2, 'middle') +
    text('WW', 67, 190, Y(198), C, True, 4, 'middle', 'display', soft=2.4) +
    text('Est.', 24, 167, Y(248), C, True, 0, 'middle', 'script') +
    text('2026', 12, 214, Y(248), C, False, 3, 'middle') +
    text(NAME, 32 * K1, 190, 358, B, True, 0, 'middle', 'script'))

# 2. Outline shield: same layout
g, Y, sc = shield(190, 30, 292, 'outline')
logos['2-shield-outline'] = svg(g +
    text(MOTTO, 9.5, 190, Y(116), B, False, 2, 'middle') +
    text('WW', 67, 190, Y(198), B, True, 4, 'middle', 'display', soft=2.4) +
    text('Est.', 24, 167, Y(248), B, True, 0, 'middle', 'script') +
    text('2026', 12, 214, Y(248), B, False, 3, 'middle') +
    text(NAME, 32 * K1, 190, 358, B, True, 0, 'middle', 'script'))

# 3. Lockup + one-colour and reversed versions
g, Y, sc = shield(88, 56, 186, 'solid')
mini, _, _ = shield(120, 262, 70, 'solid', inner=False)
rev, _, _ = shield(220, 265, 56, 'rev', inner=False)
logos['4-lockup'] = svg(
    g + text('WW', 38, 88, Y(200), C, True, 2, 'middle', 'display', soft=1.4) +
    f'<rect x="168" y="62" width="4" height="170" fill="{B}"/>' +
    text(WET, 36 * K1, 186, 120, B, True, 0, 'start', 'script') + text(WEDS, 36 * K1, 186, 156, B, True, 0, 'start', 'script') +
    f'<rect x="40" y="252" width="300" height="3" fill="{B}"/><rect x="188" y="262" width="64" height="64" fill="{B}"/>' +
    mini + rev + text('ONE COLOUR', 9, 190, 358, B, False, 3, 'middle'))

# Chest-print lockup: just the shield, divider and name, cropped tight, no background
_g, _Y, _ = shield(88, 56, 186, 'solid')
_body = (_g + text('WW', 38, 88, _Y(200), C, True, 2, 'middle', 'display', soft=1.4) + f'<rect x="168" y="62" width="4" height="170" fill="{B}"/>' +
         text(WET, 36 * K1, 186, 120, B, True, 0, 'start', 'script') + text(WEDS, 36 * K1, 186, 156, B, True, 0, 'start', 'script'))
logos['lockup-horizontal'] = f'<svg xmlns="http://www.w3.org/2000/svg" width="336" height="204" viewBox="14 46 336 204">{_body}</svg>\n'

# T-shirt versions: the shield without the name (front chest), and the name alone (back, middle top)
def _front(mode, col):
    g, Y, sc = shield(190, 30, 292, mode)
    return svg(g + text(MOTTO, 9.5, 190, Y(116), col, False, 2, 'middle') + text('WW', 67, 190, Y(198), col, True, 4, 'middle', 'display', soft=2.4) +
               text('Est.', 24, 167, Y(248), col, True, 0, 'middle', 'script') + text('2026', 12, 214, Y(248), col, False, 3, 'middle'))
logos['shield-front'] = _front('solid', C)
logos['shield-outline-front'] = _front('outline', B)
BARS = [('The Grey Lynn Firehouse', 'Grey Lynn'), ('Good George', 'North Wharf'),
        ('Grand Central', 'Ponsonby'), ('Hoppers Bar', 'Ponsonby')]   # venues on the back of the shirt: (bar, suburb)
_back = ('<g transform="translate(0 60) scale(1 1.3) translate(0 -60)">' + text(NAME, 56, 190, 60, B, True, 0, 'middle', 'script') + '</g>' +   # title made 30% taller
         text('Auckland Bar Tour 2026', 8.5, 190, 94, B, False, 1.5, 'middle') +
         f'<rect x="125.5" y="98" width="129" height="0.8" fill="{B}"/>' +   # underline under the subtitle
         ''.join(text(b.upper(), 10, 57, 134 + i * 24, B, True, 1, 'start', 'display') +
                 text(loc, 8.5, 260, 134 + i * 24, B, False, 0.5, 'start', 'label') for i, (b, loc) in enumerate(BARS)))   # columns: bar, suburb
logos['back-print'] = f'<svg xmlns="http://www.w3.org/2000/svg" width="380" height="212" viewBox="0 0 380 212">{_back}</svg>\n'
logos['wordmark'] = f'<svg xmlns="http://www.w3.org/2000/svg" width="380" height="110" viewBox="0 0 380 110">{text(NAME, 60, 190, 70, B, True, 0, "middle", "script")}</svg>\n'

# Stand-alone shields (no text)
g, _, _ = shield(190, 30, 320, 'solid'); logos['shield-burgundy'] = svg(g, bg=None)
g, _, _ = shield(190, 30, 320, 'rev'); logos['shield-beige-on-burgundy'] = svg(g, bg=B)

os.makedirs(OUTDIR, exist_ok=True)
for name, sv in logos.items():
    with open(os.path.join(OUTDIR, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(sv)
print('wrote', len(logos), 'files to', os.path.abspath(OUTDIR))
