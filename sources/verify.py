from pathlib import Path
from fontTools.ttLib import TTFont
from glyphsets import unicodes_per_glyphset
import uharfbuzz as hb, ots,hashlib,json,os
root=Path(__file__).resolve().parents[1]
os.chdir(root)
core=set(unicodes_per_glyphset('GF_Latin_Core'))
files=sorted([*Path('fonts').glob('*/*.ttf'),*Path('fonts').glob('*/*.woff2'),*Path('submission').glob('*.ttf')])
assert len(files)==24
report=[]
strings=['¿Qué cambió? ¡Árbol, piñón y pingüino!','Año 2026 • $12.345,67 → ½','Fünf Grüße aus Köln','L’été à Montréal','São Paulo e ação','Đường phố Hà Nội','Zażółć gęślą jaźń','Příliš žluťoučký kůň','Curaçao, İstanbul, București','WILL OBAN 0123456789','El niño cantó.']
for path in files:
 f=TTFont(path);cm=f.getBestCmap()
 assert not (core-set(cm)) and len(cm)>=800
 assert all(f['glyf'][name].numberOfContours or chr(code).isspace() for code,name in cm.items())
 name=f['name'].getDebugName(1)
 assert name.startswith('Will Oban Sans' if 'submission' in path.parts else 'WillOban Sans')
 assert f['OS/2'].fsType==0
 assert f['head'].yMax<=f['OS/2'].usWinAscent and -f['head'].yMin<=f['OS/2'].usWinDescent
 if 'fvar' in f:
  a=f['fvar'].axes[0];assert (a.axisTag,a.minValue,a.defaultValue,a.maxValue)==('wght',100,400,900)
  assert len(f['fvar'].instances)==9
  assert len(f['gvar'].variations['A'])>0
 assert len({f['hmtx'][cm[k]][0] for k in range(48,58)})==1
 ots.sanitize(str(path),check=True,capture_output=True)
 if path.suffix=='.ttf':
  ft=hb.Font(hb.Face(path.read_bytes()))
  for w in ([100,245,400,577,700,900] if 'fvar' in f else [None]):
   if w:ft.set_variations({'wght':w})
   for s in strings:
    buf=hb.Buffer();buf.add_str(s);buf.guess_segment_properties()
    hb.shape(ft,buf);assert all(i.codepoint for i in buf.glyph_infos),(path,s)
 report.append(dict(file=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),family=name,characters=len(cm),core=len(core),OTS='PASS',axis='100–900' if 'fvar' in f else f['OS/2'].usWeightClass))
Path('qa/verified.json').write_text(json.dumps(report,indent=2))
Path('documentation/characters.txt').write_text('\n'.join(f'U+{k:04X}  {chr(k)}  {g}' for k,g in sorted(cm.items())))
print(len(files),'fonts OK')
