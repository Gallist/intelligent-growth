from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,json,math
R=Path(__file__).resolve().parent;TASK=R.parent;W,H=720,1280
SOURCE=json.loads((TASK/'source/source-timeline.json').read_text())['source_path'];FF='$HOME/Downloads/ai视频/runtime/bin/ffmpeg'
FONT='/System/Library/Fonts/STHeiti Medium.ttc'
COL={'orange':'#ee9b74','green':'#8bd5ac','purple':'#b4b5df','muted':'#a6a8b4','white':'#f6f4f2'}
def ft(n):return ImageFont.truetype(FONT,n)
def text(im,xy,s,size=30,fill='white',anchor=None):
 d=ImageDraw.Draw(im);d.text(xy,s,font=ft(size),fill=fill,anchor=anchor,stroke_width=0)
def frame(t):
 p=R/'source-frames'/f'{t:.2f}.jpg'
 if not p.exists():subprocess.run([FF,'-v','error','-y','-ss',str(t),'-i',SOURCE,'-frames:v','1',str(p)],check=True)
 return Image.open(p).convert('RGB')
def bg():
 # Low-amplitude warm glow, not a flat presentation slide.
 im=Image.new('RGB',(W,H));px=im.load()
 for y in range(H):
  for x in range(W):
   a=math.exp(-(((x-220)/330)**2+((y-390)/360)**2));px[x,y]=(int(10+16*a),int(11+8*a),int(15+5*a))
 return im
BASE=bg()
def portrait(im,t,size=130,pos=(540,78)):
 src=frame(t);f=src.crop((340,760,1040,1460)).resize((size,size),Image.Resampling.LANCZOS);mask=Image.new('L',(size,size));ImageDraw.Draw(mask).ellipse((1,1,size-2,size-2),fill=255);im.paste(f,pos,mask);ImageDraw.Draw(im).ellipse((pos[0],pos[1],pos[0]+size,pos[1]+size),outline='#b4b2b1',width=2)
def subtitle(im,s,y=826):text(im,(360,y),s,30,COL['white'],'mm')
def card(title,t,sub):
 im=BASE.copy();text(im,(57,127),title,34,COL['orange']);portrait(im,t);subtitle(im,sub);return im

def icon(d,kind,cx,cy,color,scale=1):
 if kind=='math':
  d.line((cx-23,cy+20,cx+22,cy+20),fill=color,width=2);d.line((cx-20,cy-23,cx-20,cy+23),fill=color,width=2)
  d.line([(cx-15,cy+13),(cx-1,cy+5),(cx+10,cy-11),(cx+23,cy-23)],fill=color,width=4)
 elif kind=='building':
  d.rounded_rectangle((cx-24,cy-31,cx+24,cy+32),radius=4,outline=color,width=2)
  for yy in [-18,0,18]:
   for xx in [-11,11]:d.rectangle((cx+xx-4,cy+yy-4,cx+xx+4,cy+yy+4),fill=color)
 elif kind=='product':
  d.rounded_rectangle((cx-31,cy-25,cx+31,cy+25),radius=5,outline=color,width=2);d.line((cx-31,cy-12,cx+31,cy-12),fill=color,width=2);d.ellipse((cx-22,cy-21,cx-16,cy-15),fill=color);d.polygon([(cx-7,cy-3),(cx+13,cy+8),(cx-7,cy+18)],fill=color)
 elif kind=='person':
  d.ellipse((cx-12,cy-26,cx+12,cy-2),fill=color);d.rounded_rectangle((cx-23,cy+4,cx+23,cy+29),radius=9,fill=color)
 elif kind=='network':
  for x,y in [(-22,-20),(24,-20),(0,24)]:d.line((cx,cy,cx+x,cy+y),fill=color,width=2);d.ellipse((cx+x-7,cy+y-7,cx+x+7,cy+y+7),fill=color)
  d.ellipse((cx-8,cy-8,cx+8,cy+8),fill=color)
def arrow(d,x1,y1,x2,y2,col):
 d.line((x1,y1,x2,y2),fill=col,width=2);a=math.atan2(y2-y1,x2-x1);d.line((x2-10*math.cos(a-.5),y2-10*math.sin(a-.5),x2,y2,x2-10*math.cos(a+.5),y2-10*math.sin(a+.5)),fill=col,width=2)
def professional(im,complete):
 d=ImageDraw.Draw(im);nodes=[(145,370,'math','数学基础','purple'),(360,370,'building','大厂工程','orange'),(575,370,'network','平台规则','green')]
 count=3 if complete else 2
 for i,(x,y,kind,label,col) in enumerate(nodes[:count]):
  c=COL[col];d.rounded_rectangle((x-76,y-72,x+76,y+98),radius=13,outline=c,width=2);icon(d,kind,x,y-11,c);text(im,(x,y+64),label,24,c,'mm')
  if i:arrow(d,nodes[i-1][0]+80,y,x-82,y,'#6b6d78')
 if complete:
  d.line((575,472,575,531,360,531),fill=COL['green'],width=2);arrow(d,360,531,360,560,COL['green']);d.rounded_rectangle((255,563,465,704),radius=16,outline=COL['orange'],width=2);icon(d,'product',360,602,COL['orange']);text(im,(360,674),'第一个产品',27,COL['orange'],'mm')
 else:text(im,(360,594),'经验没有归零',29,COL['muted'],'mm')
def pearls(im,complete=True):
 d=ImageDraw.Draw(im);pts=[(110,422),(207,495),(360,523),(513,495),(610,422)]
 if complete:d.line(pts,fill=COL['orange'],width=3)
 labels=['专业','经验','理解','作品','机会']
 for i,(x,y) in enumerate(pts):
  rr=23;d.ellipse((x-rr,y-rr,x+rr,y+rr),fill='#e2dbd1',outline='#bda98a',width=2);d.ellipse((x-11,y-14,x+2,y-1),fill='#fffdfa');text(im,(x,y+58),labels[i],23,COL['muted'],'mm')
 text(im,(360,666),'把经历，连成自己的项链',30,COL['orange'],'mm')
def broken(im):
 d=ImageDraw.Draw(im)
 for y,connected,col in [(375,False,COL['orange']),(590,True,COL['green'])]:
  for i,x in enumerate([160,360,560]):
   icon(d,'person',x,y,col)
   if i<2:
    if connected:arrow(d,x+35,y,x+160,y,col)
    else:
     d.line((x+40,y,x+85,y),fill='#5b5050',width=2);d.line((x+115,y,x+160,y),fill='#5b5050',width=2);text(im,(x+100,y),'×',31,col,'mm')
 text(im,(360,455),'换了位置 · 积累断开',28,COL['orange'],'mm');text(im,(360,670),'承接经验 · 继续生长',28,COL['green'],'mm')
def human(t,title,sub,mode,chapter=None):
 src=frame(t)
 if mode=='A':
  im=src.crop((180,650,1260,2560)).resize((720,1280),Image.Resampling.LANCZOS)
  # preserve original burned-in subtitles; no extra subtitle overlay.
  shade=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(shade)
  for y in range(240):d.line((0,y,720,y),fill=(0,0,0,int(105*(1-y/240))))
  im=Image.alpha_composite(im.convert('RGBA'),shade).convert('RGB')
 else:
  im=BASE.copy();clean=src.crop((180,650,1260,1830)).resize((720,787),Image.Resampling.LANCZOS);im.paste(clean,(0,0));overlay=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(overlay)
  for y in range(430,800):d.line((0,y,720,y),fill=(10,11,15,min(255,int(255*((y-430)/357)**1.8))))
  im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB');subtitle(im,sub,865)
 if chapter:text(im,(50,65),chapter,20,'#eee9e3')
 text(im,(50,118),title,40,'#faf7f1')
 return im
SCENES=[('01-opening',1.6,'跳槽，为什么断了复利','这样断，很伤的'),('02-misconception',17.8,'喜欢什么，就做什么？','肯定是我喜欢什么做什么'),('03-explain-early',26.8,'专业如何成为经验','先去大厂做工程师'),('04-explain-complete',32.7,'把经验，推成产品','自己创业做了第一个产品'),('05-pearl',80.7,'每段经历，都能连接','连成项链'),('06-ending',81.0,'让下一步，接住上一步','连成项链')]
manifest={'authorship':'Codex程序绘制的设计候选，不是本地模型产出；静态分镜不是成片','source':SOURCE,'schemes':{}}
for scheme in ['A','B','C']:
 out=R/scheme;out.mkdir(exist_ok=True);frames=[]
 for i,(name,t,title,sub) in enumerate(SCENES):
  if scheme=='C':
   im=card(title,t,sub)
   if i<2:broken(im)
   elif i<4:professional(im,i==3)
   else:pearls(im)
  elif i in [0,1,5]:im=human(t,title,sub,scheme,'PART 01' if i==0 else ('PART 03' if i==5 else None))
  else:
   im=card(title,t,sub)
   if i in [2,3]:professional(im,i==3)
   else:pearls(im)
  dest=out/(name+'.png');im.save(dest);frames.append(im)
 contact=Image.new('RGB',(3*360,2*675),'#171719')
 for i,im in enumerate(frames):
  x=i%3*360;y=i//3*675;contact.paste(im.resize((360,640),Image.Resampling.LANCZOS),(x,y));text(contact,(x+10,y+645),f'{scheme} / {i+1} / 源片 {SCENES[i][1]}秒',18,'white')
 contact.save(out/'contact-sheet.jpg',quality=92)
 manifest['schemes'][scheme]={'frames':[{'file':a[0]+'.png','source_time':a[1]} for a in SCENES],'note':{'A':'保留源片原字幕，源片上方旧标题裁去；建议成片82%真人','B':'干净真人裁切，整体向下渐暗舞台，新字幕；建议成片82%真人','C':'解释图为主诊断候选，偏离标杆真人比例，不预先选优'}[scheme]}
(R/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print(R)
