"""Check a fresh editable build against the RC2 submission files."""
from pathlib import Path

import ots
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

root = Path(__file__).resolve().parents[1]
samples = ['AVALON To 0123456', '¡Qué pingüino! Español', 'Đường phố Hà Nội',
           'x\u0301 u\u0308 p\u0302', 'Žluťoučký kůň']


def shape(file, weight, text):
    font = hb.Font(hb.Face(file.read_bytes()))
    font.set_variations({'wght': weight})
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {'zero': True})
    return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset)
            for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


if not __debug__:
    raise SystemExit('Enable Python assertions for these checks.')
for suffix in ('', '-Italic'):
    name = f'WillObanSans{suffix}[wght].ttf'
    file = root / 'build' / 'editable' / name
    ref = root / 'submission' / name
    ots.sanitize(str(file), check=True, capture_output=True)
    a, b = TTFont(file), TTFont(ref)
    assert a.getBestCmap() == b.getBestCmap()
    assert len(a['fvar'].instances) == 9
    assert a.getGlyphOrder() == b.getGlyphOrder()
    for w in (100, 400, 900):
        x, y = [instantiateVariableFont(t, {'wght': w}, overlap=1) for t in (a, b)]
        for g in x.getGlyphOrder():
            assert x['glyf'][g].getCoordinates(x['glyf']) == y['glyf'][g].getCoordinates(y['glyf']), (name, w, g)
            assert x['hmtx'][g][0] == y['hmtx'][g][0], (name, w, g)
    for w in (100, 245, 400, 577, 700, 900):
        for text in samples:
            assert shape(file, w, text) == shape(ref, w, text), (name, w, text)
    print(name, 'passed')
