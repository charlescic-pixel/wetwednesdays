"""Builds 'Wet Wednesdays Caps', a capitals-only display font made from Libre Caslon Text Bold (SIL Open Font License,
modified and renamed). Letters are set tight so the serifs touch and overlap, so they read as one tight, bold block.
Typing lower case gives the same capitals. Run:  python tools/build_font.py   Needs: pip install fonttools"""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'logos', 'fonts', 'LibreCaslonText-VF.ttf')
OUT = os.path.join(HERE, '..', 'fonts', 'WetWednesdaysCaps.ttf')
TIGHT = 0.86      # advance width kept (letters overlap a little)
FAMILY = 'Wet Wednesdays Caps'

f = instantiateVariableFont(TTFont(SRC), {'wght': 700})
keep = list(range(0x20, 0x60)) + [0xA0]            # space, punctuation, digits, A-Z
opts = subset.Options(); opts.layout_features = []; opts.name_IDs = ['*']; opts.notdef_outline = True
sub = subset.Subsetter(opts); sub.populate(unicodes=keep); sub.subset(f)

# lower case types the same capitals
cmap = f.getBestCmap()
for t in f['cmap'].tables:
    if t.isUnicode():
        for c in range(ord('a'), ord('z') + 1):
            t.cmap[c] = cmap[c - 32]

glyf, hmtx = f['glyf'], f['hmtx']
for name in f.getGlyphOrder():
    adv, lsb = hmtx[name]
    if adv == 0 or name == '.notdef':
        continue
    new = round(adv * TIGHT); dx = -(adv - new) // 2
    g = glyf[name]
    if g.numberOfContours > 0:
        g.coordinates.translate((dx, 0))
    elif g.isComposite():
        for c in g.components: c.x += dx
    g.recalcBounds(glyf)
    hmtx[name] = (new, getattr(g, 'xMin', 0))
for tag in ('GPOS', 'GSUB', 'GDEF', 'kern'):
    if tag in f: del f[tag]

nm = f['name']
for rec in list(nm.names):
    if rec.nameID in (1, 16): rec.string = FAMILY
    elif rec.nameID in (2, 17): rec.string = 'Bold'
    elif rec.nameID == 4: rec.string = FAMILY + ' Bold'
    elif rec.nameID == 6: rec.string = 'WetWednesdaysCaps-Bold'
    elif rec.nameID == 3: rec.string = 'WetWednesdaysCaps-Bold-1.0'
f['OS/2'].usWeightClass = 700
os.makedirs(os.path.dirname(OUT), exist_ok=True)
f.save(OUT)
print('wrote', os.path.abspath(OUT), len(f.getGlyphOrder()), 'glyphs')
