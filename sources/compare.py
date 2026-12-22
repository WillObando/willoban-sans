from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
import numpy as np
import glob
for path in sorted(glob.glob('fonts/ttf/*.ttf')):
 f=TTFont(path);w=f['OS/2'].usWeightClass;cmap=f.getBestCmap()
 vf=ImageFont.truetype('fonts/variable/WillObanSans'+('-Italic' if 'Italic' in path else '')+'[wght].ttf',54,layout_engine=ImageFont.Layout.BASIC);vf.set_variation_by_axes([w])
 st=ImageFont.truetype(path,54,layout_engine=ImageFont.Layout.BASIC)
 def raster(font):
  im=Image.new('L',(100*30,100*40));d=ImageDraw.Draw(im)
  for j,k in enumerate(cmap):d.text((j%30*100+16,j//30*100+67),chr(k),font=font,fill=255,anchor='ls')
  return np.asarray(im).astype(float).reshape(40,100,30,100).transpose(0,2,1,3).reshape(1200,100,100)
 a,b=raster(vf),raster(st);errs=abs(a.sum((1,2))-b.sum((1,2)))/(a.sum((1,2))+5000)
 print(path,errs.max().round(3),''.join(chr(c) for c,k in zip(cmap,errs) if k>.11))
