"""Compile variable review fonts directly from the editable UFO masters."""
from pathlib import Path
import os
from fontTools.designspaceLib import DesignSpaceDocument
from ufoLib2 import Font
from ufo2ft import compileVariableTTF

sources = Path(__file__).resolve().parent
out = sources.parent / 'build' / 'editable'
out.mkdir(parents=True, exist_ok=True)
os.environ.setdefault('SOURCE_DATE_EPOCH', '1797811200')
for style in ('Roman', 'Italic'):
    doc = DesignSpaceDocument.fromfile(sources / f'WillObanSans-{style}.designspace')
    doc.loadSourceFonts(Font.open)
    vf = compileVariableTTF(doc, convertCubics=False, reverseDirection=False,
                            removeOverlaps=False, useProductionNames=False)
    suffix = '-Italic' if style == 'Italic' else ''
    target = out / f'WillObanSans{suffix}[wght].ttf'
    vf.save(target)
    print(target)
