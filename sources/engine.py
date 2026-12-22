from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools import agl
import pathops as p,unicodedata as ud,math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools.varLib import build
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
import os,tempfile
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.environ['SOURCE_DATE_EPOCH']='1797811200'
family='WillOban Sans'
weights=['Thin','ExtraLight','Light','Regular','Medium','SemiBold','Bold','ExtraBold','Black']
def point(z):return z.real,z.imag
def disk(a,z,r):
 pen=a.getPen();pen.moveTo(point(z+r))
 for j in range(8):
  t=-math.pi*j/4
  def u(theta):return complex(math.cos(theta),math.sin(theta))
  pen.qCurveTo(point(z+r*u(t-math.pi/8)/math.cos(math.pi/8)),point(z+r*u(t-math.pi/4)))
 pen.closePath()
def line(s,w=None,cap=0):
 rec=RecordingPen();parse_path(s,rec);a=p.Path();q=a.getPen();r=(w or W)/2
 def finish(closed):
  if not parts:return
  lft=[];rgt=[]
  for i,pts in enumerate(parts):
   def bez(ps,t):
    while len(ps)>1:ps=[(1-t)*x+t*y for x,y in zip(ps,ps[1:])]
    return ps[0]
   def offset(t,dir):
    tangent=bez([b-a for a,b in zip(pts,pts[1:])],t)
    if abs(tangent)<1e-7:tangent=pts[-1]-pts[0]
    return bez(pts,t)+dir*1j*r*tangent/abs(tangent)
   for side,sign in [(lft,1),(rgt,-1)]:
    z=offset(0,sign)
    if i:
     side.append((None,z))
    else:side.append((None,z))
    if len(pts)==2:side.append((None,offset(1,sign)))
    else:
     n=8 if len(pts)==3 else 14
     for j in range(n):
      end=offset((j+1)/n,sign);mid=offset((j+.5)/n,sign)
      side.append((2*mid-(z+end)/2,end));z=end
   if i or closed:
    prev=parts[i-1][-1]-parts[i-1][-2];nxt=pts[1]-pts[0]
    if not (closed and len(parts)==4 and all(len(part)==4 for part in parts)):disk(a,pts[0],r)
  if cap and not closed:
   disk(a,parts[0][0],r);disk(a,parts[-1][-1],r)
  # The left and right offsets run in opposite directions.
  rev=[(None,rgt[-1][1])]+[(rgt[j][0],rgt[j-1][1]) for j in range(len(rgt)-1,0,-1)]
  for path in ([lft,rev] if closed else [lft+rev]):
   q.moveTo(point(path[0][1]))
   for ctrl,end in path[1:]:
    if ctrl is None:q.lineTo(point(end))
    else:q.qCurveTo(point(ctrl),point(end))
   q.closePath()
 parts=[]
 for op,pts in rec.value:
  if op=='moveTo':parts=[];start=z=complex(*pts[0])
  elif op in ('endPath','closePath'):
   if op=='closePath' and abs(z-start)>.01:parts.append([z,start])
   finish(op=='closePath');parts=[]
  else:
   chunk=[z]+[complex(*pt) for pt in pts]
   if len(chunk)>2 or abs(chunk[0]-chunk[-1])>.01:parts.append(chunk)
   z=chunk[-1]
 if parts:finish(False)
 return a
def union(*ps):
 a=p.Path()
 for b in ps:a.addPath(line(b) if isinstance(b,str) else b)
 return a
def dot(x,y,r=None):
 a=p.Path();disk(a,complex(x,y),(r or W+28)/2);return a
def move(a,x=0,y=0,s=1,t=None):
 t=s if t is None else t
 result=a.transform(s,0,0,t,x,y)
 if t*s<0:result.reverse()
 return result
def oval(x,y,r,h):
 k=.582
 return line(f'M{x+r} {y}c0 {h*k} {-r+r*k} {h} {-r} {h}s{-r} {-h+h*k} {-r} {-h} {r-r*k} {-h} {r} {-h} {r} {h-h*k} {r} {h}Z')
def add(c,*args,b=53):
 a=union(*args);l,_,r,_=a.bounds
 D[c]=move(a,b-l);A[c]=round(r-l+2*b)
def make(W0,weight,ital):
 global W,D,A
 W=W0
 D={' ':p.Path()};A={' ':268}
 h=W/2;lo=h-9;hi=520-lo;H=700-lo
 o=oval(220,260,220,260-lo)
 add('o',o);add('a',o,'M440 520V0',b=58)
 for c,x,y,z in [('b',0,748,0),('d',440,748,0),('p',0,520,-205),('q',440,520,-205)]:add(c,o,f'M{x} {y}V{z}',b=59)
 add('g',o,f'M440 520V42C440 -235 169 -243 45 -142')
 n=f'M0 300C22 {hi-53} 105 {hi} 213 {hi}Q400 {hi} 400 278V0'
 for c,y in [('n',520),('h',748)]:add(c,f'M0 0V{y}',n,b=70)
 add('u',move(D['n'],0,520,-1),b=70)
 add('m','M0 0V520',move(line(n),0,0,.88,1),move(line(n),352,0,.88,1),b=70)
 add('r','M0 0V520',f'M0 263Q22 {hi+8} 252 {hi}',b=51)
 add('l',f'M0 748V146Q0 {h} 106 {h}H134',b=55)
 add('ı','M0 0V520',b=76)
 add('i','M0 0V520',dot(0,692),b=64)
 add('j','M0 520V-38Q0 -167 -134 -167',dot(0,692),b=45)
 add('f',f'M106 0V551Q106 {748-h} 268 {748-h}H315','M0 474H287',b=27)
 add('t',f'M112 677V172Q112 {lo} 247 {lo}Q294 {lo} 321 {lo+13}','M0 474H292',b=30)
 add('k','M0 0V748M0 191L357 526M146 322L382 -2',b=55)
 add('c',f'M390 {hi-76}C276 {hi+82} 0 {hi+10} 0 260S273 {lo-85} 395 {lo+79}')
 add('e',f'M408 {lo+68}C276 {lo-65} 0 {lo-27} 0 260C0 {hi+41} 420 {hi+83} 420 269H4')
 add('s',f'M354 {hi-59}C240 {hi+38} 18 {hi+21} 18 376C18 219 365 313 365 146C365 {lo-32} 124 {lo-37} 0 {lo+70}')
 add('v',f'M0 520L205 {h-3}L410 520',b=21)
 add('w',f'M0 520L152 {h-3}L326 474L500 {h-3}L652 520',b=22)
 add('x','M0 520L379 0M379 520L0 0',b=26)
 add('y','M0 520L209 25M411 520L185 -36Q128 -184 0 -161',b=24)
 add('z',f'M0 {520-h}H374L-2 {h}H385',b=45)
 O=oval(293,350,293,350-lo)
 add('O',O);add('Q',O,'M356 180L623 -67')
 C=f'M533 {H-106}C365 {H+100} 0 {H+19} 0 350S370 {lo-105} 539 {lo+108}'
 add('C',C);add('G',C,f'M539 {lo+92}V312H308')
 add('A',f'M0 0L280 {700-h}L560 0M91 216H469',b=24)
 add('V',f'M0 700L280 {h}L560 700',b=24)
 add('W',f'M0 700L180 {h}L391 632L602 {h}L782 700',b=23)
 add('X','M0 700L505 0M505 700L0 0',b=28)
 add('Y','M0 700L260 330L520 700M260 330V0',b=22)
 add('Z',f'M4 {700-h}H494L0 {h}H508')
 add('H','M0 700V0M486 700V0M0 357H486',b=76)
 add('I',f'M0 {700-h}H288M144 700V0M0 {h}H288')
 add('J',f'M374 700V238C374 {lo-36} 99 {lo-63} 0 {lo+108}')
 add('K','M0 700V0M0 225L464 706M190 422L493 -3',b=57)
 add('L',f'M0 700V{h}H408',b=55)
 add('M',f'M0 0V{700-h}L294 172L588 {700-h}V0',b=74)
 add('N',f'M0 0V{700-h}L498 {h}V700',b=74)
 add('T',f'M0 {700-h}H550M275 700V0',b=25)
 add('U',f'M0 700V279C0 {lo-83} 484 {lo-83} 484 279V700',b=72)
 for c in 'EF':add(c,f'M429 {700-h}H0V{h}'+('H438' if c=='E' else 'V0')+'M0 359H375',b=63)
 add('D',f'M0 {h}V{700-h}H191C654 {700-h} 654 {h} 191 {h}Z',b=66)
 P=f'M0 0V{700-h}H232C535 {700-h} 535 272 232 272H0'
 add('P',P,b=61);add('R',P,'M245 272L463 0',b=61)
 add('B',f'M0 356H228C512 356 512 {700-h} 228 {700-h}H0V{h}H254C545 {h} 545 356 254 356H0',b=65)
 add('S',f'M440 {H-84}C298 {H+52} 19 {H+26} 19 505C19 289 465 424 465 188C465 {lo-48} 159 {lo-55} 0 {lo+105}')
 add('0',oval(227,350,227,350-lo))
 add('1',f'M0 537L182 {700-h}V{h}M12 {h}H359')
 add('2',f'M0 505C36 {H+57} 422 {H+57} 422 505C422 334 94 222 0 {h}H453')
 add('3',f'M9 {700-h}H401L198 385C552 422 482 {lo} 214 {lo}Q72 {lo} 0 133')
 add('4',f'M356 0V{700-h}L0 209H489')
 add('5',f'M407 {700-h}H62L31 373C209 471 438 410 438 225C438 {lo-26} 138 {lo-46} 0 128')
 six=union(oval(220,220,220,220-lo),f'M0 220Q0 {H} 367 {H}')
 add('6',six);add('9',move(six,440,700,-1))
 add('7',f'M0 {700-h}H438L133 0')
 add('8',oval(220,(350+lo)/2,220,(350-lo)/2),oval(220,(H+350)/2,195,(H-350)/2))
 for c in '0123456789':
  D[c]=move(D[c],(620+W-78-A[c])/2);A[c]=620+W-78
 for c,y in [('.',0),(':',365),(',',0),(';',365),('!',0),('?',0)]:
  a=[dot(0,h+12)]
  if y:a.append(dot(0,423))
  if c in ',;':a.append(line(f'M15 {h+12}L-48 -95',W*.69))
  if c=='!':a.append('M0 700V213')
  if c=='?':a.append(f'M-194 529C-144 {H+57} 173 {H+53} 173 519C173 376 0 394 0 216')
  add(c,*a,b=61)
 for c,d in zip('¿¡','?!'):add(c,move(D[d],0,520,-1))
 for c,w,y in [('-',267,267),('–',488,267),('—',854,267),('_',516,-109),('−',452,307),('+',452,307),('÷',452,307),('=',452,405)]:
  a=[f'M0 {y}h{w}']
  if c=='+':a+=['M226 81V533']
  if c=='÷':a+=[dot(226,113),dot(226,501)]
  if c=='=':a+=['M0 209H452']
  add(c,*a)
 add('×','M0 134L341 475M0 475L341 134')
 add('/','M0 -82L345 762');add(chr(92),'M0 762L345 -82');add('|','M0 -170V775')
 for c,s in [('(', 'M162 755Q-130 320 162 -115'),('[','M157 726H0V-117H157'),('{','M222 726Q91 726 91 580V424Q91 305 0 305Q91 305 91 186V29Q91 -117 222 -117'),('<','M407 507L0 307L407 107'),('‹','M156 432L0 260L156 88')]:
  add(c,s);add(dict(zip('([{<‹',')]}﻿>›'.replace('﻿','')))[c],move(D[c],0,0,-1,1))
 for c,d in zip('«»','‹›'):add(c,D[d],move(D[d],210))
 for c,s in [("'",'M0 714V511'),('’','M50 719L0 542'),('‘','M0 528L50 705')]:
  add(c,s);add({"'":'"','’':'”','‘':'“'}[c],s,move(line(s),155))
 add('…',*[move(D['.'],i*212) for i in range(3)])
 add('°',oval(0,597,94,94))
 add('%',oval(0,554,108,126),oval(384,146,108,126),'M-17 0L402 700')
 add('#',line('M0 219H490M39 466H529M94 0L205 700M325 0L436 700',W*.81))
 add('$',D['S'],line(f'M{A["S"]/2} -94V787',W*.61))
 add('€',move(D['C'],0,0,.86,1),line('M0 423H420M0 276H389',W*.72))
 add('£',f'M475 84Q399 15 290 53T0 52Q190 124 112 400C42 693 359 762 460 532M0 323H344')
 add('*',line('M146 735V400M0 485L292 650M0 650L292 485',W*.77))
 add('^','M0 430L192 690L384 430')
 add('~','M0 251C137 413 243 140 386 302')
 add('`'.replace(chr(10),''),'M0 738L122 602')
 add('&',f'M568 -2L126 442C-61 692 374 776 354 532C342 364 0 371 0 173C0 -28 402 -59 491 364')
 add('@',move(D['a'],195,143,.69),line('M565 496V209C565 75 783 155 783 366C783 842 0 817 0 303C0 -29 311 -159 575 -51',W*.78))
 add('ß',f'M0 0V506C0 816 413 755 349 528Q333 470 233 399C527 321 453 -5 149 47')
 for c,d in zip('øØ','oO'):add(c,D[d],line(f'M25 -43L{A[d]-25} {565 if d=="o" else 742}',W*.75))
 for c,d in zip('łŁ','lL'):add(c,D[d],'M-36 242L252 401')
 for c,d,e in [('œ','o','e'),('Œ','O','E'),('æ','a','e'),('Æ','A','E')]:
  add(c,D[d],move(D[e],A[d]-110-W+(W if d=='A' else 0)))
 for c,d in [(' ',' '),('‑','-'),('‐','-'),('·','.'),('•','.')]:
  D[c]=move(D[d],0,210 if c in '·•' else 0);A[c]=A[d]
 add('•',dot(0,268,218))
 add('→','M0 310H649L435 524M649 310L435 96');add('←',move(D['→'],0,620,-1))
 add('©',oval(0,350,381,381),move(D['C'],-193,139,.6))
 add('®',oval(0,350,381,381),move(D['R'],-166,139,.6))
 add('�','M0 0V700H440V0ZM0 0L440 700')
 if ital:
  add('f',f'M-41 -175Q106 -175 106 -21V551Q106 {748-h} 268 {748-h}H315','M0 474H287',b=20)
  add('l',f'M0 748V146Q0 {h} 103 {h}Q147 {h} 174 {h+26}',b=43)
  add('a',o,f'M440 520V151Q440 {h} 539 {h}',b=44)
 add('ȷ','M0 520V-38Q0 -167 -134 -167',b=45)
 add('Ð',D['D'],'M-18 350H300');add('Đ',D['Ð'])
 add('đ',D['d'],f'M{A["d"]-278} 632h336')
 add('ð',move(o,0,0,1,.90),'M440 218Q448 603 80 744M92 539L373 736')
 add('Þ','M0 0V700M0 540H210C492 540 492 164 210 164H0')
 add('þ',o,'M0 -200V748')
 for c,d in zip('ĦħŦŧ','HhTt'):add(c,D[d],f'M0 {590 if c in "Ħħ" else 313}h{A[d]}')
 add('ẞ','M0 0V461C0 698 253 733 422 615L269 371C608 358 567 40 293 40H174')
 add('ı',D['ı'],b=76)
 for c,d in [('Ĳ','IJ'),('ĳ','ij'),('ﬀ','ff'),('ﬁ','fi'),('ﬂ','fl'),('ﬃ','ffi'),('ﬄ','ffl'),('Ǆ','DŽ'),('ǅ','Dž'),('ǆ','dž'),('Ǉ','LJ'),('ǈ','Lj'),('ǉ','lj'),('Ǌ','NJ'),('ǋ','Nj'),('ǌ','nj'),('Ǳ','DZ'),('ǲ','Dz'),('ǳ','dz')]:
  if 'Ž' in d or 'ž' in d:continue
  add(c,*[move(D[e],sum(A[k] for k in d[:i])) for i,e in enumerate(d)])
 add('ŋ',D['n'],f'M{A["n"]-70-h} 60v-99q0 -129 -150 -129')
 add('Ŋ',D['N'],f'M{A["N"]-74-h} 60v-99q0 -129 -150 -129')
 add('ſ',f'M106 0V551Q106 {748-h} 268 {748-h}H315','M0 474H106')
 add('ĸ','M0 0V520M0 191L357 526M146 322L382 -2')
 add('Ə',move(D['e'],0,700,-1.26,-700/520));add('ə',move(D['e'],0,520,-1))
 add('¢',D['c'],line(f'M{A["c"]/2} -109V634',W*.67))
 add('¥',D['Y'],line(f'M67 297H{A["Y"]-67}M67 151H{A["Y"]-67}',W*.7))
 add('§',move(D['s'],0,170),move(D['s'],0,-82))
 add('¶','M362 0V659H179C-62 659 -62 330 179 330H211V660M211 330V0')
 add('™',move(D['T'],0,423,.39),move(D['M'],263,423,.39))
 add('℠',move(D['S'],0,423,.39),move(D['M'],263,423,.39))
 for c,d in zip('‚„','’”'):add(c,move(D[d],0,-644))
 for c,d in zip('ªº','ao'):add(c,move(D[d],0,420,.55))
 add('¤',oval(0,350,172,172),'M125 475l98 98M-125 475l-98 98M125 225l98 -98M-125 225l-98 -98')
 add('¦','M0 725V403M0 256V-66')
 add('±',move(D['+'],0,110,.84),'M0 32H470')
 add('µ',D['u'],f'M{70+h} 227V-205')
 add('¬','M0 406H462V185')
 add('ƒ',D['f'],f'M{133+h} 40Q{133+h} -154 0 -154')
 add('†','M0 495H440M220 708V-70')
 add('‡',D['†'],'M53 136H493')
 add('‰',D['%'],move(oval(0,146,108,126),A['%']+100))
 add('⁄',line('M0 -30L395 730',W*.75))
 for c,d in zip('↑↓','→←'):add(c,D[d].transform(0,1,-1,0,0,-70))
 add('↔',D['→'],D['←'])
 add('∞','M300 323C-90 925 -90 -279 300 323S690 -279 300 323Z')
 add('√','M0 290H88L205 30L465 707H590')
 add('≠',D['='],'M100 0L456 615')
 for c,d in zip('≤≥','<>'):add(c,move(D[d],0,140),'M56 44H468')
 add('≈',move(D['~'],0,100),move(D['~'],0,-98))
 add('∂',oval(209,215,209,215-lo),'M418 215Q521 777 97 652')
 add('∑',f'M445 {700-h}H0L266 350L0 {h}H445')
 add('∆',f'M0 {h}L273 {700-h}L546 {h}Z')
 add('∏','M0 658H623M89 658V0M534 658V0')
 add('π','M0 478H515M119 478V0M370 478V168Q370 38 508 38')
 add('∫','M0 -134Q164 -134 164 31V610Q164 742 299 742')
 add('Ω',f'M0 {h}H202C-118 332 64 {H} 332 {H}S782 332 462 {h}H664')
 add('◌',*[dot(232*math.cos(j*math.pi/5),260+232*math.sin(j*math.pi/5),45+W*.26) for j in range(10)])
 for c,d in zip('■□●○▲△▼▽◆◇','0011223344'):
  path=['M0 0H456V456H0Z',None,'M0 0H520L260 460Z','M0 460H520L260 0Z','M0 231L231 462L462 231L231 0Z'][int(d)]
  a=line(path,W*.78) if path else oval(231,231,231,231)
  if c in '■●▲▼◆':
   a=p.Path()
   if path:
    parse_path(path,a.getPen())
    if not a.clockwise:a.reverse()
   else:disk(a,231+231j,258)
  add(c,move(a,0,34))
 for c,d in zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎','0123456789+−=()'*2):
  add(c,move(D[d],0,345 if ord(c)<8320 else -118,.52),b=37)
 for c,d in zip('¼½¾⅐⅑⅒⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞',['14','12','34','17','19','110','13','23','15','25','35','45','16','56','18','38','58','78']):
  add(c,move(D[d[0]],0,369,.48),move(D['⁄'],135),*[move(D[k],478+i*301,0,.48) for i,k in enumerate(d[1:])])
 for j,d in enumerate('123456789'):
  add(chr(0x2460+j),oval(0,350,344,344),move(D[d],-A[d]*.26,168,.52))
 for c,d in zip('′″‴','123'):add(c,*[line(f'M{156*i} 482l60 225') for i in range(int(d))])
 for c,d in zip('‒―­‧','–—-·'):add(c,D[d])
 for i,v in enumerate([500,1000,500,333,250,166,620+W-78,A['.'],200,100,60]):
  D[chr(8192+i)]=p.Path();A[chr(8192+i)]=int(v)
 D[' ']=p.Path();A[' ']=180
 # Orthographic extensions, historical English and additional Latin forms
 def sized(c,d,s,dy=0):add(c,move(D[d],0,dy,s),b=42)
 add('Ŀ',D['L'],dot(350,351));add('ŀ',D['l'],dot(A['l']+30,305),b=46)
 add('ŉ',D['’'],move(D['n'],A['’']-22))
 add('ƿ',f'M0 -201V{520-h}H166C484 {520-h} 473 160 0 63')
 add('Ƿ',f'M0 0V{700-h}H212C610 {700-h} 536 250 0 155')
 add('Ȝ',f'M0 {700-h}H405L150 369Q415 406 413 200Q415 40 90 -101')
 sized('ȝ','Ȝ',.77,-60)
 add('Ȣ',oval(212,198,212,198-lo),f'M31 {H}Q42 365 212 365T393 {H}')
 sized('ȣ','Ȣ',.75)
 add('Ɔ',move(D['C'],0,0,-1,1));add('ɔ',move(D['c'],0,0,-1,1))
 add('Ɛ',f'M431 {H-72}C254 {H+82} 30 {H} 30 512Q30 351 260 351C-113 363 -73 -100 433 {lo+83}')
 sized('ɛ','Ɛ',.76)
 add('Ǝ',move(D['E'],0,0,-1,1));add('ǝ',D['ə'])
 add('Ɓ',D['B'],f'M{66+h} 459Q{66+h} {H} -118 {H}')
 add('ɓ',D['b'],f'M{59+h} 610Q{59+h} 754 259 754')
 add('Ɗ',D['D'],f'M{66+h} 490Q{66+h} {H} -124 {H}')
 add('ɗ',D['d'],f'M{A["d"]-59-h} 603Q{A["d"]-59-h} 747 {A["d"]+97} 747')
 add('Ɖ',D['Ð']);add('ɖ',D['d'],move(D['l'],A['d']-114-W,0))
 add('Ɲ',D['N'],f'M{74+h} 90Q{74+h} -121 -83 -121')
 add('ɲ',D['n'],f'M{70+h} 92Q{70+h} -170 -72 -170')
 add('Ɩ',move(D['l'],0,0,1.27,.936));add('ɩ',move(D['l'],0,0,1,.695))
 add('ɪ',move(D['I'],0,0,.81,.743));add('Ɪ',move(D['I'],0,0,1.13,1))
 add('ʀ',move(D['R'],0,0,.79,.743))
 add('Ʋ',f'M0 700V277C0 {lo-104} 483 {lo-72} 483 439Q483 601 414 700')
 sized('ʋ','Ʋ',.75)
 add('Ɣ',f'M0 700L351 241C518 -35 -30 -35 133 241L486 700')
 add('ɣ',f'M0 520L317 44C527 -229 -67 -229 123 44L440 520')
 add('Ƴ',D['Y'],f'M{A["Y"]-128} 563Q{A["Y"]-32} 727 {A["Y"]+52} 656')
 add('ƴ',D['y'],f'M{A["y"]-103} 384Q{A["y"]-21} 576 {A["y"]+71} 478')
 add('ʔ',f'M0 509C23 {H+48} 406 {H+66} 406 514C406 339 194 410 194 213V0')
 add('ʕ',move(D['ʔ'],0,0,-1,1));add('Ɂ',D['ʔ']);sized('ɂ','Ɂ',.75)
 add('Ʊ',D['U'],line('M-27 663H234',min(W,75)),line('M456 663H718',min(W,75)))
 sized('ʊ','Ʊ',.75)
 add('ƛ','M0 701Q102 701 164 502L361 0M170 453L-28 0M17 257H187')
 add('λ','M0 701Q102 701 164 502L361 0M170 453L-28 0')
 add('Ƒ',D['F'],f'M{63+h} 60Q{63+h} -105 -71 -105')
 add('θ',move(D['0'],0,0,.88,1),f'M{(.88*A["0"]-400)/2} 350h400')
 add('Θ',D['O'],'M192 350H573')
 add('Ʒ',f'M0 {700-h}H414L199 396C491 453 537 {lo} 214 {lo}Q72 {lo} 0 125')
 add('ʒ',move(D['Ʒ'],0,-156,.86,.966))
 add('Ɑ',O,'M586 700V0');add('ɑ',o,'M440 520V0')
 add('Ɦ',D['H'],f'M{76+h} 522Q{76+h} 711 -86 713')
 add('ɦ',D['h'],f'M{70+h} 563Q{70+h} 749 279 749')
 add('ɠ',D['g'],f'M{A["g"]-53-h} 395Q{A["g"]-53-h} 631 {A["g"]+87} 631')
 add('Ɠ',D['G'],f'M{A["G"]-60} 521Q{A["G"]-50} 700 {A["G"]+101} 700')
 add('Ʌ',move(D['V'],0,700,1,-1));add('Λ',D['Ʌ']);add('ʌ',move(D['v'],0,520,1,-1))
 add('Ⱳ',D['W'],'M92 606Q95 762 -42 691');add('ⱳ',D['w'],'M86 407Q89 575 -38 512')
 add('ɬ',D['l'],f'M{55+h} 519Q-141 319 {55+h} 319H321')
 add('Ɬ',D['L'],f'M{55+h} 546Q-140 342 {55+h} 342H324')
 add('χ','M0 520L408 -172M408 520L0 -172');add('Χ',D['X']);add('ꭓ',D['χ']);add('Ꭓ',D['Χ'])
 add('ƥ',D['p'],f'M{59+h} 384Q{59+h} 598 266 581')
 add('ƭ',D['t'],f'M142 552Q142 720 324 719')
 for c,d in zip('ƇƈƬƤƘƙ','CcTPKk'):
  add(c,D[d],f'M{A[d]-53-h*.7} {H-106 if d.isupper() else hi-76}q-16 177 114 180' if d in 'Cc' else f'M{A[d]/2 if d=="T" else 64+h} 585Q81 753 -81 690')
 for c,d in zip('ȺɇⱥɆ','AeaE'):
  add(c,D[d],line(f'M0 -18L{A[d]} {725 if d.isupper() else 545}',W*.73))
 for c,d in zip('ƗɨɄʉǤǥƚȽɌɍɈɉƟɵƀɃ','IıUuGglLRrJjOobB'):
  y=365 if d.isupper() else (606 if d in 'lb' else 249)
  add(c,D[d],line(f'M-14 {y}H{A[d]+14}',W*.76))
 add('Ʃ',D['∑']);add('ʃ','M0 -154Q177 -154 177 18V579Q177 744 350 744')
 add('ǀ','M0 739V-103');add('ǁ','M0 739V-103M205 739V-103');add('ǂ','M196 738V-103M0 407H392M0 216H392');add('ǃ',D['!'])
 add('ʼ',D['’']);add('ʻ',D['‘']);add('ʹ',D['′']);add('Ꞌ','M0 704V353');add('ꞌ','M0 520V262')
 add('ˈ','M0 754V539');add('ʘ',D['o'],dot(A['o']/2,260))
 for c,d in zip('ʷᵘᶿᵃⁱᶶᵋᵒᵉᵓᶤⁿʰᶻʸˀ','wuθaiʊɛoeɔɨnhzyʔ'):
  sized(c,d,.49,402)
 add('Ȼ',D['C'],line('M82 0L540 700',W*.73));sized('ȼ','Ȼ',.75)
 add('ɫ',D['l'],move(D['~'],-165,60,.91))
 add('Ɫ',D['L'],move(D['~'],-125,78,.91))
 add('Ⱦ',D['T'],line('M36 44L570 623',W*.72));add('ⱦ',D['t'],line('M0 30L399 554',W*.72))
 add('⅄',move(D['Y'],0,700,1,-1))
 add('Ʀ',D['R'],f'M{61+h} 328L{A["R"]-117} 704')
 add('μ',D['µ']);add('Ω',D['Ω'])
 add('Μ',D['M']);add('Π',f'M0 0V{700-h}H485V0')
 add('ω',f'M61 507C-57 279 21 {lo} 157 {lo}Q301 {lo} 301 238V352M301 238Q301 {lo} 445 {lo}C581 {lo} 659 279 541 507')
 add('ⓓ',oval(0,350,363,363),move(D['d'],-168,146,.54))
 # Extended symbols and currency
 add('‖','M0 767V-161M205 767V-161')
 add('ℓ',f'M0 166C535 661 100 889 100 475V183Q100 {lo} 223 {lo}Q305 {lo} 377 129')
 add('№',D['N'],move(D['o'],A['N']+9,311,.63),f'M{A["N"]+26} 193h348')
 add('℮',move(D['e'],0,0,1.18,1.15))
 add('∅',D['Ø'])
 add('Ⓓ',oval(0,350,363,363),move(D['D'],-188,155,.56))
 for c,d in zip('▪▫▴▵▾▿◦','■□▲△▼▽○'):sized(c,d,.6,110)
 for c,d in zip('▶▷▸▹◀◁◂◃','▲△▴▵▲△▴▵'):
  right=c in '▶▷▸▹'
  add(c,D[d].transform(0,-1 if right else 1,1 if right else -1,0,0,310+A[d]/2*(1 if right else -1)))
 add('◊',f'M0 350L215 {H}L430 350L215 {lo}Z')
 add('⟨','M208 766L0 317L208 -132');add('⟩',move(D['⟨'],0,0,-1,1))
 add('↕',D['↑'],D['↓'])
 for i,c in enumerate('↗↖↙↘'):
  a=math.pi/4+i*math.pi/2;x=math.cos(a);y=math.sin(a)
  add(c,D['→'].transform(x,y,-y,x,0,315-310*x-y*A['→']/2))
 def bar(s):return line(s,max(17,W*.64))
 add('฿',D['B'],bar('M255 -75V778'))
 add('₡',D['C'],bar('M179 -35L390 738M307 -35L518 738'))
 add('₦',D['N'],bar(f'M0 281H{A["N"]}M0 419H{A["N"]}'))
 add('₨',D['R'],move(D['s'],A['R'],0,.86))
 add('₩',D['W'],bar(f'M0 276H{A["W"]}M0 414H{A["W"]}'))
 add('₪','M0 0V500H210Q351 500 351 323V151M173 345V44H372Q534 44 534 198V535')
 add('₫',D['đ'],bar(f'M32 -118H{A["đ"]-32}'))
 add('₭',D['K'],bar(f'M0 324H{A["K"]}'))
 add('₮',D['T'],bar('M83 218L514 439M83 82L514 303'))
 add('₱',D['P'],bar(f'M0 403H{A["P"]+25}M0 538H{A["P"]+25}'))
 add('₲',D['G'],bar('M359 -83V782'))
 add('₴',move(D['S'],0,0,-1,1),bar(f'M-26 277H{A["S"]}M-26 418H{A["S"]}'))
 add('₵',D['C'],bar('M333 -72V773'))
 add('₸',move(D['T'],0,0,1,.77),f'M0 {700-h}H546')
 add('₹',f'M0 {700-h}H481M0 {700-h}H138C445 {700-h} 418 305 68 305L411 0',bar('M0 490H481'))
 add('₺',f'M150 706V{h}Q589 {h} 589 417',bar('M0 261L424 454M0 400L424 593'))
 add('₼',f'M0 0C0 {H+137} 565 {H+137} 565 0',bar('M282 12V741'))
 add('₽',D['P'],bar('M0 156H409'))
 add('₾',move(D['C'],0,0,.92,.86),'M211 485V740M393 485V740',f'M279 {h}H584')
 add('₿',move(D['B'],0,70,1,.80),bar('M211 -16V720M362 -16V720M0 101H153M0 599H153'))
 # Combining marks, positioned above or below the base.
 sw=min(90,W*.78+4)
 shapes={'̀':'M-114 129L31 0','́':'M-31 0L114 129','̂':'M-139 0L0 108L139 0','̌':'M-139 111L0 0L139 111','̃':'M-158 16C-64 163 52 -72 158 78','̄':'M-145 42H145','̋':'M-127 0L-24 126M25 0L128 126','̆':'M-137 111C-113 -34 113 -34 137 111','̏':'M-135 121L-33 0M13 121L115 0','̑':'M-137 0C-113 145 113 145 137 0','̉':'M-63 111C-58 200 124 155 32 65L-9 10','̛':'M-51 -31Q117 -38 72 112','̧':'M0 15l-24 -65c143 0 87 -155 -65 -105','̦':'M24 -67L-41 -211','̨':'M0 16Q-196 -149 -4 -171','̱':'M-139 -112H139','̭':'M-139 -183L0 -77L139 -183','̮':'M-137 -73C-113 -218 113 -218 137 -73','̰':'M-158 -157C-64 -10 52 -245 158 -95','̥':'M0 -62C-96 -62 -96 -207 0 -207S96 -62 0 -62Z'}
 marks={m:line(s,sw) for m,s in shapes.items()}
 marks.update({'̈':union(dot(-101,51,W*.7+32),dot(101,51,W*.7+32)),'̊':line('M0 134C-94 134 -94 -6 0 -6S94 134 0 134Z',sw*.8),'̇':dot(0,52,W*.75+26),'̣':dot(0,-130,W*.75+26)})
 below=set('̧̨̦̱̭̮̰̥̣')
 marks.update({'̓':line('M33 122L-23 0',sw),'̕':line('M88 122L32 0',sw),'͡':line('M0 0Q296 230 592 0',sw),'̠':line('M-110 -108H110',sw),'̲':line('M-295 -120H295',sw),'̵':line('M-190 270H190',sw),'̤':move(marks['̈'],0,-190)})
 below.update('̵̠̲̤')
 for m,a in marks.items():
  D[m]=move(a,0,0 if m in below else 615);A[m]=0
 for c,m in zip('´ˆˇ˜¯˝˘˙¨˚¸˛','̧̨́̂̌̃̄̋̆̇̈̊'):add(c,D[m])
 for u in [*range(192,592),*range(7680,7936)]:
  c=chr(u);seq=ud.normalize('NFD',c)
  if len(seq)<2 or seq[0] not in D or not set(seq[1:])<=marks.keys():continue
  b=seq[0];top=[m for m in seq[1:] if m not in below and m!='̛']
  base={'i':'ı','j':'ȷ'}.get(b,b) if top else b
  wd=A[base];pad=max(0,(315-wd)/2) if b in 'ij' and top else 0
  x=wd/2+pad;level=700 if b.isupper() else (748 if b in 'bdfhklt' else 520)
  stack=[move(D[base],pad)];k=0;extra=0
  for m in seq[1:]:
   a=marks[m];xx=x;yy=0;scale=1;sy=1
   if m=='̛':xx=wd-89;yy=level-62;extra=80
   elif m=='̌' and b in 'dltĽL':a=marks['̦'];xx=wd+26 if b!='L' else 298;yy=785;extra=123 if b!='L' else 0
   elif m=='̧' and b=='g':a=move(marks['̦'],0,0,-1);yy=level+25
   elif m in below:
    if m=='̨':xx=wd-91
    if b in 'gjpyq':yy=-215
   else:
    if b in 'ijIl':scale=.73
    if b in 'hl':xx=92
    yy=level+93
    if len(top)>1:
     sy=.64;yy=level+71+143*k
    k+=1
   stack.append(move(a,xx,yy,scale,sy))
  D[c]=union(*stack);A[c]=round(wd+2*pad+extra)
 for c,d in zip('Ǆǅǆ',['DŽ','Dž','dž']):add(c,D[d[0]],move(D[d[1]],A[d[0]]))
 print(len(D),'characters')
 for c in '+−=÷×±≠≈<>≤≥¬':
  D[c]=move(D[c],(640-A[c])/2);A[c]=640
 names={c:agl.UV2AGL.get(ord(c),'uni%04X'%ord(c)) for c in D}
 names[' ']='space'
 D['zero.slash']=union(D['0'],line(f'M{A["0"]/2-176} 138l352 424',W*.68))
 A['zero.slash']=A['0'];names['zero.slash']='zero.slash'
 fb=FontBuilder(1000,isTTF=True)
 fb.setupGlyphOrder(['.notdef']+list(names.values()));fb.setupCharacterMap({ord(c):v for c,v in names.items() if len(c)==1})
 gly={};met={}
 from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphCoordinates
 from array import array
 for c,a in D.items():
  if ital:a=a.transform(1,0,.176327,1,-44 if c not in marks else 0,0)
  g=Glyph();g.numberOfContours=0
  if len(a):
   coords=[];flags=[];ends=[]
   for typ,y in a:
    if typ==p.PathVerb.CLOSE:ends.append(len(coords)-1);continue
    for j,pt in enumerate(y):
     coords.append(tuple(round(v) for v in pt));flags.append(int(j==len(y)-1))
   g.endPtsOfContours=ends;g.numberOfContours=len(ends);g.coordinates=GlyphCoordinates(coords)
   flags[0]|=64;g.flags=array('B',flags)
   from fontTools.ttLib.tables.ttProgram import Program
   g.program=Program()
  g.recalcBounds(None);gly[names[c]]=g;met[names[c]]=A[c],g.xMin
 for data in [gly,met]:data['.notdef']=data[names['�']]
 fb.setupGlyf(gly);fb.setupHorizontalMetrics(met);fb.setupHorizontalHeader(ascent=1080,descent=-300,caretSlopeRise=1000 if ital else 1,caretSlopeRun=176 if ital else 0)
 fb.setupOS2(version=4,sTypoAscender=1080,sTypoDescender=-300,usWinAscent=1130,usWinDescent=470,usWeightClass=weight,sxHeight=520,sCapHeight=700,fsSelection=128+(1 if ital else 64),fsType=0,achVendID='NONE')
 fb.setupPost(italicAngle=-10 if ital else 0,underlinePosition=-100,underlineThickness=54)
 fb.font['head'].macStyle=2 if ital else 0;fb.font['head'].fontRevision=1.001
 st='Italic' if ital else 'Regular'
 info=dict(familyName=family,styleName=st,fullName=family+' '+st,psName='WillObanSans-'+st,uniqueFontIdentifier='1.001;NONE;WillObanSans-'+st,version='Version 1.001',designer='William Eduard Obando Tirado',description='Geometric sans for editorial and digital typography.')
 if Path('OFL.txt').exists():
  info.update(copyright=Path('OFL.txt').read_text().splitlines()[0],licenseDescription='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',licenseInfoURL='https://openfontlicense.org')
 fb.setupNameTable(info,mac=False)
 fb.font['name'].setName('WillObanSans'+('Italic' if ital else ''),25,3,1,1033)
 fb.font['OS/2'].recalcCodePageRanges(fb.font)
 from fontTools.ttLib import newTable
 from fontTools.ttLib.tables.ttProgram import Program
 fb.font['prep']=newTable('prep');fb.font['prep'].program=Program()
 fb.font['prep'].program.fromBytecode(bytes([0xB8,1,0xFF,0x85,0xB0,4,0x8D]))
 fb.font['maxp'].maxStackElements=2
 fb.font['meta']=newTable('meta');fb.font['meta'].data={'dlng':'Latn','slng':'Latn'}
 fb.font['gasp']=newTable('gasp');fb.font['gasp'].version=1;fb.font['gasp'].gaspRange={65535:15}
 kern=''
 pairs={}
 for left,right,k in [('AV','VA',37),('A','TWY',43),('VWY','aecoqu',41),('TWY','A',44),('T','aeocqsuy',60),('L','TVWY',59),('F','Aao',34),('P','A',42),('vwy','aeco',13),('r','aoec',16),('A','vwy',26),('l','vwy',54),('l','aoec',18),('r','vwy',16),('VaWy','.,',35),('T','.,',65),('Y','.,',54),('L','yvw',32),('A','COG',17),('VY','COG',23),('oec','vwy',14),('O','AVY',17),('To','r',12)]:
  for l in left:
   for r in right:
    if l!=r:pairs[l,r]=k
 def group(c):return '['+' '.join(names[b] for b in D if ud.normalize('NFD',b)[0]==c and '̛' not in ud.normalize('NFD',b))+']'
 for (l,r),k in pairs.items():kern+=f'pos {group(l)} {group(r)} -{k};\n'
 # Use enumerated pairs so accented groups can overlap.
 kern=kern.replace('pos [','enum pos [')
 features='languagesystem DFLT dflt; languagesystem latn dflt;\n'
 for m in marks:
  y=0 if m in below else 615
  features+=f'markClass {names[m]} <anchor {round(.176327*y) if ital else 0} {y}> @{"bottom" if m in below else "top"};\n'
 features+='feature mark {\n'
 for c in D:
  if not c.isalpha() and c!='◌':continue
  x=round(A[c]/2);y=max(518,gly[names[c]].yMax)+85
  features+=f'pos base {names[c]} <anchor {x+(round(.176327*y)-44 if ital else 0)} {y}> mark @top <anchor {x-(44 if ital else 0)} 0> mark @bottom;\n'
 features+='} mark;\nfeature mkmk {\n'
 for m in marks:
  if m in ('̛','̵'):continue
  y=gly[names[m]].yMin-42 if m in below else gly[names[m]].yMax+48
  features+=f'pos mark {names[m]} <anchor {round(.176327*y) if ital else 0} {y}> mark @{"bottom" if m in below else "top"};\n'
 features+='} mkmk;\nfeature zero { sub zero by zero.slash; } zero;\nfeature kern { '+kern+' } kern;'
 addOpenTypeFeaturesFromString(fb.font,features)
 return fb.font
def compile_family(ital):
 doc=DesignSpaceDocument();axis=AxisDescriptor();axis.name='Weight';axis.tag='wght';axis.minimum=100;axis.maximum=900;axis.default=400;doc.addAxis(axis)
 suffix='Italic' if ital else ''
 for weight,sw in [(400,78),(100,21),(900,146)]:
  font=make(sw,weight,ital)
  src=SourceDescriptor();src.name=str(weight);src.font=font;src.location={'Weight':weight};src.path=str(root/f'{weight}.ttf')
  doc.addSource(src)
 for i,sty in enumerate(weights,1):
  inst=InstanceDescriptor();inst.familyName=family;inst.styleName=('Italic' if sty=='Regular' and ital else sty+(' Italic' if ital else ''));inst.location={'Weight':i*100}
  doc.addInstance(inst)
 vf=build(doc,exclude=['MVAR'],optimize=True)[0]
 from fontTools.otlLib.builder import buildStatTable
 values=[dict(value=n*100,name=s,**({'flags':2} if n==4 else {}),**({'linkedValue':700} if n==4 else {})) for n,s in enumerate(weights,1)]
 buildStatTable(vf,[dict(tag='wght',name='Weight',values=values),dict(tag='ital',name='Italic',values=[dict(value=1,name='Italic')] if ital else [dict(value=0,name='Roman',linkedValue=1,flags=2)])])
 filename='WillObanSans'+('-Italic' if ital else '')+'[wght]'
 vf.save('fonts/variable/'+filename+'.ttf')
 # Separate submission variant. Avoid installing both builds together.
 Path('submission').mkdir(exist_ok=True)
 candidate=TTFont('fonts/variable/'+filename+'.ttf')
 for rec in candidate['name'].names:
  if rec.nameID in (1,4,16):rec.string=rec.toUnicode().replace(family,'Will Oban Sans').encode(rec.getEncoding())
 candidate.save('submission/'+filename+'.ttf')
 vf.flavor='woff2';vf.save('fonts/web/WillObanSans'+suffix+'.woff2')
if __name__=='__main__':
 for it in (False,True):compile_family(it)
