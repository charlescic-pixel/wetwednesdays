"""Builds T-shirt mock-ups: front view with the shield logo (no name) in the middle of the chest, and back view with
"Wet Wednesdays" at the middle top. Run:  python tools/build_tshirts.py   Output goes to mockups/.
Colours: burgundy and beige only. Run tools/build_logos.py first (it makes the shield-front and wordmark files)."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.path.join(HERE, '..', 'logos'); OUT = os.path.join(HERE, '..', 'mockups')
B, C = '#991C20', '#F9F7EF'
SHIRT = 'M240 40 L120 78 L28 205 L98 252 L132 215 L132 600 L468 600 L468 215 L502 252 L572 205 L480 78 L360 40 Q300 100 240 40 Z'
SHIRT_BACK = 'M240 40 L120 78 L28 205 L98 252 L132 215 L132 600 L468 600 L468 215 L502 252 L572 205 L480 78 L360 40 Q300 66 240 40 Z'
COLLAR, COLLAR_BACK = 'M240 40 Q300 100 360 40', 'M240 40 Q300 66 360 40'


def logo_part(name, invert):
    """Returns (inner svg, viewBox) of a logo file, without its tile background; colours swapped for dark shirts."""
    s = open(os.path.join(LOGOS, name + '.svg'), encoding='utf-8').read()
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>', s, re.S)
    inner = re.sub(r'^<rect width="380" height="380" fill="#[0-9A-Fa-f]{6}"/>', '', m.group(2))
    if invert:
        inner = inner.replace(B, '@@').replace(C, B).replace('@@', C)
    return inner, m.group(1)


def embed(name, invert, x, y, width):
    inner, vb = logo_part(name, invert)
    w, h = (float(v) for v in vb.split()[2:])
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{width}" height="{width * h / w:.1f}" viewBox="{vb}">{inner}</svg>'


def shirt(shirt_col, back, extra):
    ink = C if shirt_col == B else B
    inv = shirt_col == B
    if not inv:   # beige shirt: no red outline (it sits on a light grey background instead)
        return f'<path d="{SHIRT_BACK if back else SHIRT}" fill="{shirt_col}"/>' + extra(inv)
    return (f'<path d="{SHIRT_BACK if back else SHIRT}" fill="{shirt_col}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="{COLLAR_BACK if back else COLLAR}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>' + extra(inv))


def tee(shirt_col, front_logo):
    # front: small shield in the middle of the chest; back: name and bar list, upper back
    front = shirt(shirt_col, False, lambda inv: embed(front_logo, inv, 300 - 50, 122, 100))
    back = shirt(shirt_col, True, lambda inv: embed('back-print', inv, 300 - 145, 72, 290))
    bg = C if shirt_col == B else '#E4E4E6'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="640" viewBox="0 0 1200 640"><rect width="1200" height="640" fill="{bg}"/>'
            f'<g>{front}</g><g transform="translate(600 0)">{back}</g></svg>\n')


os.makedirs(OUT, exist_ok=True)
items = [('shield-burgundy-tee', B, 'shield-front', '1. Solid shield on a burgundy tee: front and back'),
         ('shield-beige-tee', C, 'shield-front', '2. Solid shield on a beige tee: front and back'),
         ('outline-burgundy-tee', B, 'shield-outline-front', '3. Outline shield on a burgundy tee: front and back'),
         ('outline-beige-tee', C, 'shield-outline-front', '4. Outline shield on a beige tee: front and back')]
for n, col, lg, _ in items:
    open(os.path.join(OUT, n + '.svg'), 'w', encoding='utf-8').write(tee(col, lg))

# Back view to sit beside the model photo: plain white tee, grey studio background, burgundy back print
_g = (f'<path d="{SHIRT_BACK}" fill="#FFFFFF" stroke="#CFCFD3" stroke-width="2" stroke-linejoin="round"/>'
      f'<path d="{COLLAR_BACK}" fill="none" stroke="#CFCFD3" stroke-width="2" stroke-linecap="round"/>' + embed('back-print', False, 300 - 145, 72, 290))
open(os.path.join(OUT, 'white-tee-back.svg'), 'w', encoding='utf-8').write(
    '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">'
    '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9D9DB"/><stop offset="1" stop-color="#E9E9EA"/></linearGradient></defs>'
    f'<rect width="1000" height="1000" fill="url(#bg)"/><g transform="translate(50 20) scale(1.6)">{_g}</g></svg>\n')
html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Wet Wednesdays - T-shirt mock-ups</title><style>'
        'body{margin:0;padding:32px;background:#F9F7EF;font-family:Arial,Helvetica,sans-serif;color:#991C20}h1{margin:0 0 6px;font-size:28px}'
        'p{margin:0 0 24px}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(480px,1fr));gap:24px}figure{margin:0}'
        'img{display:block;width:100%;height:auto;border:1px solid #e5e5e5}figcaption{margin-top:8px;font-size:14px}h2{margin:40px 0 6px;font-size:22px}</style></head><body>'
        '<h1>Wet Wednesdays - T-shirts</h1><p>Front: the shield in the middle of the chest. '
        'Back: "Wet Wednesdays" with the list of Auckland bars, like a tour shirt. Burgundy and beige only.</p><div class="g">'
        + ''.join(f'<figure><img src="{n}.svg" alt=""><figcaption>{c}</figcaption></figure>' for n, _, _, c in items) + '</div><h2>On a model</h2><p>The shield in the middle of the chest, on a white tee (photo mock-up).</p><div class="g"><figure style="max-width:480px">'
        '<img src="photo-white-tee-centre.png" alt=""><figcaption>5. Front: solid shield, middle of the chest</figcaption></figure>'
        '<figure style="max-width:480px"><img src="photo-white-tee-outline.png" alt=""><figcaption>6. Front: outline shield, middle of the chest</figcaption></figure>'
        '<figure style="max-width:480px"><img src="white-tee-back.svg" alt=""><figcaption>7. Back: Wet Wednesdays and the bar list (flat mock-up)</figcaption></figure></div></body></html>')
open(os.path.join(OUT, 'preview.html'), 'w', encoding='utf-8').write(html)
print('wrote', len(items), 'mock-ups to', os.path.abspath(OUT))
