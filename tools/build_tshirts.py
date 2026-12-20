"""Builds T-shirt mock-ups with a logo on the left chest (the wearer's left, so the right-hand side as you look at the shirt).
Run:  python tools/build_tshirts.py   Output goes to mockups/. Colours: burgundy and beige only."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.path.join(HERE, '..', 'logos'); OUT = os.path.join(HERE, '..', 'mockups')
B, C = '#991C20', '#F9F7EF'
SHIRT = 'M240 40 L120 78 L28 205 L98 252 L132 215 L132 600 L468 600 L468 215 L502 252 L572 205 L480 78 L360 40 Q300 100 240 40 Z'
COLLAR = 'M240 40 Q300 100 360 40'

VB = ['0 0 380 380']
def logo_body(name, invert):
    s = open(os.path.join(LOGOS, name + '.svg'), encoding='utf-8').read()
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>', s, re.S)
    inner, VB[0] = m.group(2), m.group(1)
    inner = re.sub(r'^<rect width="380" height="380" fill="#[0-9A-Fa-f]{6}"/>', '', inner)   # drop the tile background
    if invert:
        inner = inner.replace(B, '@@').replace(C, B).replace('@@', C)
    return inner

def VBH():
    w, h = VB[0].split()[2:]
    return float(h) / float(w)

def shirt(name, shirt_col, logo, size=190, cx=390):
    logo_body(logo, False)   # reads the logo's viewBox
    ink = C if shirt_col == B else B
    inv = shirt_col == B
    x, y = cx - size / 2, 108 if size > 170 else 132          # left chest: wearer's left, a hand below the collar
    body = (f'<path d="{SHIRT}" fill="{shirt_col}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="{COLLAR}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>'
            f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size * VBH():.1f}" viewBox="{VB[0]}">{logo_body(logo, inv)}</svg>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="640" viewBox="0 0 600 640"><rect width="600" height="640" fill="{C if shirt_col == B else "#FFFFFF"}"/>{body}</svg>\n'

os.makedirs(OUT, exist_ok=True)
items = [('shield-burgundy-tee', B, '1-shield'), ('shield-beige-tee', C, '1-shield'),
         ('outline-burgundy-tee', B, '2-shield-outline'), ('outline-beige-tee', C, '2-shield-outline'),
         ('lockup-burgundy-tee', B, 'lockup-horizontal'), ('lockup-beige-tee', C, 'lockup-horizontal')]
EXTRA = {'lockup-burgundy-tee': (140, 382), 'lockup-beige-tee': (140, 382)}   # (width, centre x) for the wide lockup
for n, col, lg in items:
    open(os.path.join(OUT, n + '.svg'), 'w', encoding='utf-8').write(shirt(n, col, lg, *EXTRA.get(n, ())))
cap = {'shield-burgundy-tee': '1. Solid shield on a burgundy tee', 'shield-beige-tee': '2. Solid shield on a beige tee',
       'outline-burgundy-tee': '3. Outline shield on a burgundy tee', 'outline-beige-tee': '4. Outline shield on a beige tee',
       'lockup-burgundy-tee': '5. Lockup on a burgundy tee', 'lockup-beige-tee': '6. Lockup on a beige tee'}
html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Wet Wednesdays - T-shirt mock-ups</title><style>'
        'body{margin:0;padding:32px;background:#F9F7EF;font-family:Arial,Helvetica,sans-serif;color:#991C20}h1{margin:0 0 6px;font-size:28px}'
        'p{margin:0 0 24px}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px}figure{margin:0}'
        'img{display:block;width:100%;height:auto;border:1px solid #e5e5e5}figcaption{margin-top:8px;font-size:14px}</style></head><body>'
        '<h1>Wet Wednesdays - logo on the left chest</h1><p>Logo sits on the wearer\'s left chest (right-hand side as you look at the shirt). Burgundy and beige only.</p><div class="g">'
        + ''.join(f'<figure><img src="{n}.svg" alt=""><figcaption>{cap[n]}</figcaption></figure>' for n, _, _ in items) + '</div></body></html>')
open(os.path.join(OUT, 'preview.html'), 'w', encoding='utf-8').write(html)
print('wrote', len(items), 'mock-ups to', os.path.abspath(OUT))
