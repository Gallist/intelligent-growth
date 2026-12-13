from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json
R=Path(__file__).resolve().parent; OLD=R.parent; W,H=720,1280
FONT='/System/Library/Fonts/Hiragino Sans GB.ttc'
C={'orange':'#fb894c','green':'#7adfa4','blue':'#8bb2fd','white':'#f4f4f5','muted':'#a2a4ac'}
def font(n,bold=False):return ImageFont.truetype(FONT,n,index=2 if bold else 0)
def tx(im,xy,s,n=36,c='white',anchor=None,bold=False,shadow=False):
 d=ImageDraw.Draw(im)
 if shadow:d.text((xy[0]+1,xy[1]+2),s,font=font(n,bold),fill=(0,0,0),anchor=anchor)
 d.text(xy,s,font=font(n,bold),fill=c,anchor=anchor)
def src(t):return Image.open(OLD/'source-frames'/f'{t:.2f}.jpg').convert('RGB')
def back():
 im=Image.new('RGB',(W,H));pix=im.load()
 for y in range(H):
  for x in range(W):
   a=math.exp(-(((x-220)/320)**2+((y-440)/290)**2));b=math.exp(-(((x-520)/400)**2+((y-810)/400)**2));pix[x,y]=(int(9+25*a+4*b),int(9+13*a+8*b),int(11+14*a+16*b))
 return im
BASE=back()
def pip(im,t):
 s=src(t);f=s.crop((340,760,1040,1460)).resize((188,188),Image.Resampling.LANCZOS);m=Image.new('L',(188,188));ImageDraw.Draw(m).ellipse((1,1,186,186),fill=255);im.paste(f,(455,140),m);ImageDraw.Draw(im).ellipse((455,140,643,328),outline='#d7d3ca',width=3)
def sub(im,s):tx(im,(360,882),s,36,C['white'],'mm',shadow=True)
def card(title,t,s,accent=False):
 im=BASE.copy();tx(im,(78,178),title,44,C['orange'] if accent else C['white'],bold=True);pip(im,t);sub(im,s);return im

def arrow(d,a,b,c='#7f858e',width=2):
 d.line((a,b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.line((b[0]-9*math.cos(ang-.5),b[1]-9*math.sin(ang-.5),*b,b[0]-9*math.cos(ang+.5),b[1]-9*math.sin(ang+.5)),fill=c,width=width)
def icon(d,k,x,y,c):
 if k=='math':
  d.line((x-22,y-25,x-22,y+24,x+24,y+24),fill=c,width=3);d.line([(x-15,y+13),(x-3,y+5),(x+8,y-8),(x+23,y-22)],fill=c,width=4)
 elif k=='building':
  d.rounded_rectangle((x-25,y-34,x+25,y+34),radius=5,outline=c,width=3)
  for yy in [-22,-3,16]:
   for xx in [-11,11]:d.rectangle((x+xx-4,y+yy-4,x+xx+4,y+yy+4),fill=c)
 elif k=='rules':
  for a,b in [(-24,-20),(24,-20),(0,24)]:d.line((x,y,x+a,y+b),fill=c,width=3);d.ellipse((x+a-7,y+b-7,x+a+7,y+b+7),fill=c)
  d.ellipse((x-8,y-8,x+8,y+8),fill=c)
 elif k=='product':
  d.rounded_rectangle((x-32,y-27,x+32,y+27),radius=6,outline=c,width=3);d.line((x-32,y-13,x+32,y-13),fill=c,width=2);d.polygon([(x-9,y-3),(x+14,y+9),(x-9,y+21)],fill=c)
 elif k=='person':d.ellipse((x-14,y-31,x+14,y-3),fill=c);d.rounded_rectangle((x-27,y+3,x+27,y+34),radius=12,fill=c)
def professional(im,complete,stage=None):
 d=ImageDraw.Draw(im);xs=[180,360,540];nodes=[('math','数学基础','blue'),('building','大厂经验','orange'),('rules','算法规则','green')]
 for i,(k,label,col) in enumerate(nodes[:(3 if complete else 2) if stage is None else min(stage,3)]):
  x=xs[i];c=C[col];d.rounded_rectangle((x-81,400,x+81,655),radius=22,outline=c,width=3,fill='#13161b');icon(d,k,x,500,c);tx(im,(x,595),label,31,c,'mm',True)
  if i:arrow(d,(xs[i-1]+83,520),(x-83,520))
 if complete and (stage is None or stage>=4):
  # Connected lower product node, kept above the caption baseline.
  d.line((540,657,540,700,360,700),fill=C['green'],width=2);arrow(d,(360,700),(360,726),C['green'])
  d.rounded_rectangle((245,730,475,822),radius=25,fill='#31201c',outline=C['orange'],width=3);tx(im,(360,776),'第一个产品',34,C['orange'],'mm',True)
def pearls(im,early=False):
 d=ImageDraw.Draw(im);pts=[(125,480),(280,566),(440,566),(595,480)]
 if not early:d.line(pts,fill=C['orange'],width=3)
 labels=['经历','作品','珍珠','项链']
 for i,(x,y) in enumerate(pts[:2 if early else 4]):
  d.ellipse((x-24,y-24,x+24,y+24),fill='#e7e0d3',outline='#b6a284',width=2);d.ellipse((x-12,y-14,x+1,y-1),fill='#fffefa');tx(im,(x,y+63),labels[i],30,C['muted'],'mm')
 if not early:tx(im,(360,732),'把经历，连成项链',36,C['orange'],'mm',True)
def broken(im):
 d=ImageDraw.Draw(im)
 for y,connect,col in [(430,False,C['orange']),(660,True,C['green'])]:
  for i,x in enumerate([175,360,545]):
   icon(d,'person',x,y,col)
   if i<2:
    if connect:arrow(d,(x+38,y),(x+145,y),col)
    else:d.line((x+40,y,x+75,y),fill='#716465',width=2);d.line((x+110,y,x+145,y),fill='#716465',width=2);tx(im,(x+93,y),'×',32,col,'mm')
 tx(im,(360,515),'断开积累',32,C['orange'],'mm',True);tx(im,(360,745),'承接经验',32,C['green'],'mm',True)
def shade_top(im):
 over=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(over)
 for y in range(440):d.line((0,y,720,y),fill=(0,0,0,int(130*max(0,1-y/440))))
 return Image.alpha_composite(im.convert('RGBA'),over).convert('RGB')
def human(t,title,s,scheme,chapter=None):
 source=src(t)
 if scheme=='A':im=source.crop((180,650,1260,2560)).resize((720,1280),Image.Resampling.LANCZOS)
 else:
  # A real 9:16 window entirely inside the source area between its two burned text bands.
  x={1.6:320,17.8:330,81.0:430}[t];im=source.crop((x,650,x+664,1830)).resize((720,1280),Image.Resampling.LANCZOS)
 im=shade_top(im)
 if chapter:
  tx(im,(74,178),chapter,22,C['orange']);tx(im,(74,222),title,60,C['white'],shadow=True);tx(im,(78,308),'经历断开，复利就断了',32,C['white'],shadow=True)
 # Reference ordinary portrait state has no persistent heading.
 if scheme=='B':sub(im,s)
 return im
SCENES=[('01-opening',1.6,'五年跳三回','这样断，很伤的'),('02-misconception',17.8,'喜欢什么就做什么','肯定是我喜欢什么做什么'),('03-explain-early',26.8,'从专业到经验','先去大厂做工程师'),('04-explain-complete',32.7,'经验如何变产品','自己创业做了第一个产品'),('05-pearl',80.7,'把经历连成项链','连成项链'),('06-ending',81.0,'把经历连成项链','连成项链')]
manifest={'authorship':'Codex静态设计候选，非本地模型生成，非成片','reference_spec':'../reference-spec.json','schemes':{}}
for scheme in ['A','B','C']:
 out=R/scheme;out.mkdir(exist_ok=True);frames=[]
 for i,(name,t,title,s) in enumerate(SCENES):
  if scheme=='C':
   im=card(title,t,s,accent=i<2)
   if i<2:broken(im)
   elif i<4:professional(im,i==3)
   else:pearls(im)
  elif i in [0,1,5]:im=human(t,title,s,scheme,'PART 01' if i==0 else ('PART 03' if i==5 else None))
  else:
   im=card(title,t,s)
   if i in [2,3]:professional(im,i==3)
   else:pearls(im)
  im.save(out/(name+'.png'));frames.append(im)
 board=Image.new('RGB',(1080,1350),'#171719')
 for i,im in enumerate(frames):
  x=i%3*360;y=i//3*675;board.paste(im.resize((360,640),Image.Resampling.LANCZOS),(x,y));tx(board,(x+8,y+644),f'{scheme} / {i+1} / 源片{SCENES[i][1]}秒',18)
 board.save(out/'contact-sheet.jpg',quality=94)
 manifest['schemes'][scheme]={'frames':[{'file':s[0]+'.png','source_time':s[1]} for s in SCENES],'note':{'A':'裁掉原顶标题，保留全幅真人和原始烧录字幕；原字幕较标杆粗大，无法靠重包装变细。','B':'源片清洁区域内窄裁至原生9:16，无黑条/模糊条/半屏，双眼额头下巴需目视检查；明显丢失手势与环境，长片运动尚未验证。','C':'全图解诊断方案，图卡样式接近但真人比例严重偏离标杆，不可选为复刻路线。'}[scheme]}
(R/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print(R)
