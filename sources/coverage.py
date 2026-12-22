from hyperglot.languages import Languages
from fontTools.ttLib import TTFont
from glyphsets import unicodes_per_glyphset
import csv,unicodedata as ud,uharfbuzz as hb,io
from pathlib import Path
import json
l=Languages()
rows=[];repertoires=[]
for iso in sorted(l):
 v=l[iso]
 for o in v.get('orthographies') or []:
  if o['script']!='Latin' or o['status']!='primary':continue
  strings=[ud.normalize('NFC',o.get(k,'') or '') for k in ['base','auxiliary']]
  if not strings[0]:continue
  repertoires.append((iso,v['name'],*strings))
samples={
'es':'¡Mañana! ¿Quién pidió piña y té?','pt':'Ação, coração, pão e saúde.','fr':'À Noël, l’élève goûte un œuf à la coque.','it':'È già l’ora del caffè.','ro':'În țară, șase copii învață.','ca':'L’illa, el col·legi, la il·lusió. Ŀ ŀ','gl':'Mañá imos á praia.','oc':'Occità, cançon, país.','rm':'Grischun, Svizra, chasa.','la':'Ā Ē Ī Ō Ū Æ Œ Veni, vidi, vici.','en':'The quick brown fox jumps over the lazy dog.','ang':'Hwæt! Þæt ðā ƿynn Ƿ Æ ǣ Ȝȝ','de':'Grüße aus Köln. Straße, groß, ẞ.','nl':'IJsland, Ĳssel, één, geëerd.','af':'ŉ Mens met ’n wêreld vol idees.','sv':'Ångström, öar och älgar.','da':'Rødgrød med fløde.','nb':'Blåbær, snø og fjell.','nn':'Eg høyrer sjøen.','is':'Þjóð, ævi, jökull, ferð.','fo':'Føroyar, á, í, ý, ð, æ, ø.','fy':'Fryslân, sûker, bûter.','lb':'Lëtzebuerg, schéin, Äppel.','vi':'Đường phố Hà Nội, tiếng Việt.','cy':'Cymru, ŵyl, ŷd.','pl':'Zażółć gęślą jaźń.','tr':'İstanbul, İzmir, ı, ç, ş, ğ.','cs':'Příliš žluťoučký kůň.','sk':'Ľudia, kôň, dĺžka, šťastie.','ga':'Éire, sláinte, á é í ó ú.','ht':'Kreyòl ayisyen, lekòl, mèsi.'}
Path('documentation/examples.json').write_text(json.dumps(samples,ensure_ascii=False,indent=2))
files=sorted([*Path('fonts').glob('*/*.ttf'),*Path('fonts').glob('*/*.woff2'),*Path('submission').glob('*.ttf')])
count=0;failures=[];unequal=[];base=None
for path in files:
 f=TTFont(path);chars=set(map(chr,f.getBestCmap()))
 if base is None:base=chars
 assert chars==base
 if path.suffix=='.woff2':
  b=io.BytesIO();f.flavor=None;f.save(b);data=b.getvalue()
 else:data=path.read_bytes()
 font=hb.Font(hb.Face(data))
 for w in ([100,400,675,900] if 'fvar' in f else [None]):
  if w:font.set_variations({'wght':w})
  for lang,s in samples.items():
   signatures=[]
   for form in ['NFC','NFD']:
    bf=hb.Buffer();bf.add_str(ud.normalize(form,s));bf.guess_segment_properties();bf.language=lang
    hb.shape(font,bf);count+=1
    if any(i.codepoint==0 for i in bf.glyph_infos):failures.append((str(path),lang,w,form))
    signatures.append([(i.codepoint,p.x_advance,p.x_offset,p.y_offset) for i,p in zip(bf.glyph_infos,bf.glyph_positions)])
   if signatures[0]!=signatures[1]:unequal.append((str(path),lang,w))
def test(cmap):
 return sum(set(b.replace(' ',''))<=cmap for i,n,b,a in repertoires),sum(set((b+a).replace(' ',''))<=cmap for i,n,b,a in repertoires)
with open('qa/coverage.csv','w',encoding='utf-8-sig') as out:
 c=csv.writer(out);c.writerow(['ISO 639-3','Language','Basic characters missing','Auxiliary characters missing','Result'])
 for i,n,b,a in repertoires:
  miss=[''.join(sorted(set(x.replace(' ',''))-base)) for x in [b,a]]
  c.writerow([i,n,*miss,'PASS' if not any(miss) else 'REVIEW'])
print(len(repertoires),len(set(i for i,*r in repertoires)),test(base))
print(len(files),len(samples),count,len(failures),len(unequal),failures[:3],unequal[:3])
for name in ['Core','Plus','Beyond','Vietnamese']:
 x=set(map(chr,unicodes_per_glyphset('GF_Latin_'+name)))
 print(name,len(x&base),len(x))
assert not failures and not unequal
for path in files:
 f=TTFont(path);mem=io.BytesIO();f.flavor=None;f.save(mem);font=hb.Font(hb.Face(mem.getvalue()))
 def shape(s,zero):
  buf=hb.Buffer();buf.add_str(s);buf.guess_segment_properties();hb.shape(font,buf,{'zero':zero})
  return [(g.codepoint,i.x_advance) for g,i in zip(buf.glyph_infos,buf.glyph_positions)]
 z=shape('0',True);plain=shape('0',False)
 assert z[0][0]!=plain[0][0] and z[0][1]==plain[0][1]
 assert 'mkmk' in [v.FeatureTag for v in f['GPOS'].table.FeatureList.FeatureRecord]
print('zero + mkmk',len(files))
# Every repertoire in both canonical encodings. Repeated characters are intentional.
alltext=' '.join(b+' '+a for _,_,b,a in repertoires)
n=0
for path in files:
 f=TTFont(path);mem=io.BytesIO();f.flavor=None;f.save(mem);font=hb.Font(hb.Face(mem.getvalue()))
 for form in ['NFC','NFD']:
  buf=hb.Buffer();buf.add_str(ud.normalize(form,alltext));buf.guess_segment_properties()
  hb.shape(font,buf)
  assert all(x.codepoint for x in buf.glyph_infos)
  n+=len(repertoires)
print('Base + auxiliary, NFC + NFD:',n)
