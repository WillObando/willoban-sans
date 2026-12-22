from engine import *
from fontTools.ttLib.tables._g_l_y_f import flagOverlapSimple
import sys
def static(italic,idx):
 w=idx*100;style=weights[idx-1];name=style+(' Italic' if italic else '')
 if name=='Regular Italic':name='Italic'
 filename='WillObanSans-'+name.replace(' ','')
 vf=TTFont('fonts/variable/WillObanSans'+('-Italic' if italic else '')+'[wght].ttf')
 font=instantiateVariableFont(vf,{'wght':w},inplace=True,overlap=1)
 for g in font.getGlyphOrder():
  glyph=font['glyf'][g]
  glyph.recalcBounds(font['glyf']);font['hmtx'][g]=(font['hmtx'][g][0],glyph.xMin)
 ns=font['name'];legacy=family+(' '+style if w not in (400,700) else '')
 sub=('Bold' if w==700 else '')+(' Italic' if italic else '')
 for i,v in {1:legacy,2:sub.strip() or 'Regular',3:'1.001;NONE;'+filename,4:family+' '+name,6:filename,16:family,17:name}.items():ns.setName(v,i,3,1,1033)
 font['head'].macStyle=(1 if w==700 else 0)+(2 if italic else 0)
 font['OS/2'].fsSelection=128+(32 if w==700 else 0)+(1 if italic else (0 if w==700 else 64))
 font['OS/2'].usWeightClass=w
 font.save('fonts/ttf/'+filename+'.ttf')
 print(filename,flush=True)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as pool:
  for job in [pool.submit(static,it,i) for it in [False,True] for i in range(1,10)]:job.result()
