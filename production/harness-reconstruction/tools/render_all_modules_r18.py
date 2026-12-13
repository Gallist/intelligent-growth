#!/usr/bin/env python3
"""R18 module renderer: deterministic, independent source-timed scenes. Uses the
upstream Xiaopu prop and font library; original reference frames are QA only.
540p internal review. No new voice, no fake source screenshots."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from functools import lru_cache
import json,subprocess,hashlib,math,re,os,sys,time
R=Path(__file__).resolve().parents[1]; T=R/'xiaopu-native/template'; P=T/'public'; O=T/'out/modules/batch-r18';O.mkdir(parents=True,exist_ok=True)
FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'; ORIG=R/'source/original.mp4'
W,H=960,540;FPS=30;N=12647
M=json.loads((R/'docs/modules/manifest.json').read_text())['modules']
C=json.loads((R/'workflow/03-voice/cues.json').read_text())
INK='#25221e'; RED='#9d1531'; GOLD='#bd9b5e'; WHITE='#f5edda'; MUTED='#8d7e66'; DARK='#141612'
def clamp(x):return max(0,min(1,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def mix(a,b,q):return a+(b-a)*q
def at(t):return round(t*30)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(1048576),b''):h.update(c)
 return h.hexdigest()
def savej(p,d):
 tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2));tmp.replace(p)
@lru_cache(maxsize=96)
def font(kind,size,bold=False):
 names={'cn':'NotoSerifSC/NotoSerifSC-VF.ttf','sans':'NotoSansSC/NotoSansSC-VF.ttf','en':'PlayfairDisplay/PlayfairDisplay-VF.ttf','mono':'JetBrainsMono/JetBrainsMono-VF.ttf'}
 f=ImageFont.truetype(str(P/'library/fonts'/names[kind]),max(9,int(size)))
 if bold:
  try:f.set_variation_by_axes([800])
  except Exception:pass
 return f
@lru_cache(maxsize=512)
def txt(s,size,color,kind='cn',bold=True,sx=1.0):
 f=font(kind,size,bold);bb=f.getbbox(s);w=bb[2]-bb[0]+8;h=bb[3]-bb[1]+8
 a=Image.new('RGBA',(max(1,w),max(1,h)));ImageDraw.Draw(a).text((4-bb[0],4-bb[1]),s,font=f,fill=color)
 if sx!=1:a=a.resize((max(1,round(w*sx)),h),Image.Resampling.LANCZOS)
 return a
def text(im,s,x,y,size=32,color=INK,kind='cn',bold=True,sx=1,alpha=1,maxw=None,center=False):
 if alpha<=0:return
 a=txt(str(s),int(size),color,kind,bold,sx)
 if maxw and a.width>maxw:a=a.resize((int(maxw),a.height),Image.Resampling.LANCZOS)
 if alpha<.995:a=a.copy();a.putalpha(a.getchannel('A').point(lambda z:int(z*alpha)))
 im.paste(a,(int(x-a.width/2 if center else x),int(y)),a)
def reveal(im,s,x,y,size,t,start,dur=.35,color=INK,kind='cn',maxw=None,sx=.87):
 q=ease((t-start)/dur);text(im,s,x,y+13*(1-q),size,color,kind,True,sx,q,maxw)
@lru_cache(maxsize=4)
def bg(dark):
 # Subtle paper grain and vignette, cached; same texture across cuts.
 im=Image.new('RGB',(W,H));pix=im.load()
 for y in range(H):
  for x in range(W):
   rad=min(1,((x-490)**2/(660**2)+(y-220)**2/(480**2)))
   g=((x*73+y*127+(x*y)%31)%19-9)/3
   base=(24,25,21) if dark else (244,241,231);v=(-10 if dark else -27)*rad+g*(.45 if dark else .7)
   pix[x,y]=tuple(max(0,min(255,int(c+v))) for c in base)
 return im
@lru_cache(maxsize=64)
def asset(n):
 return Image.open(P/'library/props'/f'{n}.webp').convert('RGBA')
@lru_cache(maxsize=128)
def scaled(n,w,h,rot):
 a=asset(n).copy();a.thumbnail((w,h),Image.Resampling.LANCZOS)
 if rot:a=a.rotate(rot,Image.Resampling.BICUBIC,expand=True)
 sh=Image.new('RGBA',(a.width+32,a.height+32));mask=Image.new('L',sh.size);mask.paste(a.getchannel('A'),(10,15));mask=mask.filter(ImageFilter.GaussianBlur(7));sh.putalpha(mask.point(lambda z:z//3));sh.alpha_composite(a,(8,4));return sh
def prop(im,n,x,y,w,h,rot=0,alpha=1):
 # Quantized transforms preserve a small cache, not a still-frame animation.
 w=max(8,round(w/4)*4);h=max(8,round(h/4)*4);a=scaled(n,w,h,round(rot))
 if alpha<.99:a=a.copy();a.putalpha(a.getchannel('A').point(lambda z:int(z*alpha)))
 im.paste(a,(int(x-a.width/2),int(y-a.height/2)),a)
def rect(im,box,fill,stroke=None,width=1,shadow=False):
 d=ImageDraw.Draw(im);box=tuple(map(int,box))
 if shadow:d.rectangle((box[0]+5,box[1]+7,box[2]+5,box[3]+7),fill='#aaa69a' if im.getpixel((0,0))[0]>100 else '#0b0c0a')
 d.rectangle(box,fill=fill,outline=stroke,width=width)
def line(im,points,color=INK,width=2):ImageDraw.Draw(im).line([(int(x),int(y)) for x,y in points],fill=color,width=width,joint='curve')
def arrow(im,x,y,x2,y2,color=RED,width=2):
 line(im,[(x,y),(x2,y2)],color,width);a=math.atan2(y2-y,x2-x)
 line(im,[(x2-12*math.cos(a-.5),y2-12*math.sin(a-.5)),(x2,y2),(x2-12*math.cos(a+.5),y2-12*math.sin(a+.5))],color,width)
def title(im,a,b='',dark=False,y=40,size=55):
 text(im,a,33,y,size,WHITE if dark else INK,'cn',True,.79,maxw=890)
 if b:text(im,b,36,y+size+9,22,'#c0a47c' if dark else '#78624a','en',False,maxw=850)
def badge(im,s,x=28,y=17,dark=False):
 a=txt(s,15,WHITE if dark else '#f7eddb','sans',True,.92)
 rect(im,(x,y,x+a.width+16,y+a.height+8),'#3d392f' if dark else '#514334')
 text(im,s,x+7,y+3,15,WHITE,'sans',True,.92)
def note(im,s,x=35,y=469,dark=False):
 text(im,s,x,y,14,'#b9b3a3' if dark else '#776b58','sans',False,maxw=890)
@lru_cache(maxsize=16)
def raw_article(n):
 return Image.open(P/'evidence'/f'{n}.png').convert('RGB')
@lru_cache(maxsize=64)
def article(n,w,h,step):
 raw=raw_article(n);rw,rh=raw.size
 q=step/24
 # The screenshot remains the source; progressive crop removes web chrome, not fabricated highlighting.
 l=int(rw*.11*q);r=rw-int(rw*.11*q);top=int(rh*.045*q);bottom=rh-int(rh*.10*q)
 a=raw.crop((l,top,r,bottom));a.thumbnail((w,h),Image.Resampling.LANCZOS);return a
def doc(im,n,x,y,w,h,t=0,focus=False,label=None):
 q=ease(max(0,t)/3.2) if focus else ease(max(0,t)/4.0)*.45
 a=article(n,w,h,round(q*24));x,y=int(x),int(y)
 rect(im,(x-3,y-3,x+w+3,y+h+3),'#fcf9ef','#bdb29b',shadow=True)
 xx=x+(w-a.width)//2;yy=y+(h-a.height)//2;im.paste(a,(xx,yy))
 if focus:
  q=ease(max(0,t)/1.1);line(im,[(x-7,y+int(h*.18)),(x-7,y+int(h*.18+h*.45*q))],RED,3)
 if label:badge(im,label,x,y-23)
def terminal(im,x,y,w,h,rows,t,dark=True,highlight=-1):
 rect(im,(x,y,x+w,y+h),'#20231f','#68675b',shadow=True);rect(im,(x,y,x+w,y+28),'#30332d')
 text(im,'● ● ●   机制示意 / NOT LIVE',x+10,y+5,12,'#b9b7a5','mono',False)
 for i,r in enumerate(rows):
  q=ease((t-.24-i*.48)/.26)
  if q<=0:continue
  yy=y+43+i*29
  if i==highlight:rect(im,(x+7,yy-2,x+w-7,yy+25),'#6e5b32')
  text(im,r,x+13,yy,17,'#e0d8bf' if i==highlight else '#c7cdbb','mono',False,alpha=q,maxw=w-25)
def paper(im,x,y,w,h,heading,rows,t=99,accent=RED):
 rect(im,(x,y,x+w,y+h),'#faf6ea','#d1c7b2',shadow=True);text(im,heading,x+15,y+12,25,INK,'cn',True,.9,maxw=w-30)
 for i,r in enumerate(rows):
  q=ease((t-i*.36)/.25)
  if q>0:
   yy=y+58+i*32
   if i==len(rows)-1:rect(im,(x+10,yy-3,x+w-10,yy+25),'#eadca8')
   text(im,r,x+14,yy,17,accent if i==len(rows)-1 else INK,'sans',False,alpha=q,maxw=w-28)
def ring(im,t,cx=647,cy=283,rx=245,ry=173,active=-1,thin=0,allfill=False):
 d=ImageDraw.Draw(im);rx2=rx*(.56+.24*thin);ry2=ry*(.56+.24*thin)
 if allfill or active>=0:
  for i in range(4):
   if allfill or i==active:
    a=math.pi*(i/2-.5);pts=[(cx+rx*math.cos(a+j*math.pi/40),cy+ry*math.sin(a+j*math.pi/40)) for j in range(21)]
    pts += [(cx+rx2*math.cos(a+j*math.pi/40),cy+ry2*math.sin(a+j*math.pi/40)) for j in reversed(range(21))]
    d.polygon(pts,fill='#d9c8a2' if i==active else '#e3d9bf')
 d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#655b4b',width=2)
 if active>=0:
  start=(active-1)*90;progress=ease((t%3.2)/1.7);d.arc((cx-rx,cy-ry,cx+rx,cy+ry),start,start+90*progress,fill=RED,width=4)
 d.ellipse((cx-rx2,cy-ry2,cx+rx2,cy+ry2),outline='#5b5548',width=2)
 for i in range(4):
  a=(i-1)*math.pi/2;line(im,[(cx+rx2*math.cos(a),cy+ry2*math.sin(a)),(cx+rx*math.cos(a),cy+ry*math.sin(a))],'#9b8e72',1)
 for i,n in enumerate(['约束','告知','验证','纠正']):
  a=(i-.5)*math.pi/2;x=cx+(rx+25)*math.cos(a);y=cy+(ry+15)*math.sin(a)
  text(im,n,x,y-10,23,RED if i==active else '#605541','cn',True,.81,center=True)
 for i,n in enumerate(['看图','上网','跑命令','改文件','列计划']):
  if thin>.5 and i in (0,2):continue
  a=-math.pi/2+i*math.tau/5;x=cx+rx2*math.cos(a);y=cy+ry2*math.sin(a)
  rect(im,(x-32,y-14,x+32,y+15),'#f5edda','#c3b395',shadow=True);text(im,n,x,y-9,17,INK,'cn',True,.8,center=True)
 for i in range(3):
  a=t*.8+i*math.tau/3;x=cx+rx2*math.cos(a);y=cy+ry2*math.sin(a);d.ellipse((x-3,y-3,x+3,y+3),fill=RED)
 prop(im,'car-engine',cx,cy,141,137,0)
def question(im,num,s,t):
 q=ease(t/.42);y=75+25*(1-q)
 rect(im,(32,y,880,y+245),'#f7f1df','#c7bba2',shadow=True);rect(im,(47,y+14,150,y+45),RED);text(im,f'第 {num} 题',55,y+16,18,WHITE,'sans')
 for i,z in enumerate(s.split('|')):
  q=ease((t-i*.72)/.48)
  text(im,z,52,y+66+i*70,52,INK,'cn',True,.87,alpha=q,maxw=795)
def caption(im,f):
 t=f/30
 cue=next((x for x in C if x['start']<=t<x['end']),None)
 if cue:
  a=txt(cue['text'],21,'#ffffff','sans',True,1)
  if a.width>910:a=a.resize((910,a.height),Image.Resampling.LANCZOS)
  x=(W-a.width)//2;y=H-37
  rect(im,(x-7,y-2,x+a.width+7,y+a.height+2),'#4a4942')
  im.paste(a,(x,y),a)
# Each interval is hand-authored against the source states/voice cues. No generic
# shot-title template is used for the explanatory content.
def frame(f):
 t=f/30
 dark=(132.433<=t<136.6 or 141.4<=t<145.4 or 150<=t<155.4 or 162.76<=t<169.76 or 175.64<=t<180.12 or 184.96<=t<189.5 or 197.16<=t<202.08 or 207.84<=t<217.167 or 253.8<=t<257.44 or 263.52<=t<268.92 or 271.32<=t<272.64 or 283.04<=t<286.833)
 im=bg(dark).copy()
 if t<136.6:
  u=t-132.433;badge(im,'Codex 的默认 · 机制示意',dark=True)
  terminal(im,28,181,900,166,['$ write ../outside-project.txt','permission denied · outside workspace','network access: disabled'],u+1,highlight=1 if t<135.6 else 2)
  reveal(im,'只改项目文件夹里的东西',34,365,46,t,132.5,color=WHITE)
  q=ease((t-133.44)/1.8);line(im,[(111,423),(111+330*q,423)],'#c85a69',3)
  reveal(im,'而且 不联网',35,430,48,t,135.6,color='#df6b7a')
 elif t<141.4:
  title(im,'沙箱','sandbox',size=122);prop(im,'sandbox-dome',597,261,408,487);prop(im,'keyboard',817,459,247,100,-8)
  reveal(im,'一间隔离的屋子',35,220,41,t,137.44)
  reveal(im,'里面怎么折腾，都改不到',35,286,31,t,138.56)
  reveal(im,'屋子外面',35,366,69,t,139.76,color=RED)
 elif t<145.4:
  u=t-141.4;title(im,'权限','permission',True,size=110)
  terminal(im,360,123,568,309,['$ python -m pip install','  -r requirements.txt','Network access required','Allow outside sandbox?','1. Yes, proceed','2. No, cancel'],u+1.1,highlight=3 if t>=143.12 else -1)
  reveal(im,'要出这个文件夹',34,237,38,t,141.4,color=WHITE)
  reveal(im,'要联网',34,301,41,t,142.52,color=WHITE)
  reveal(im,'得先问过你',34,371,48,t,143.12,color=GOLD)
 elif t<150:
  u=t-145.4;title(im,'写在提示词里' if t<147.96 else '写在代码里','soft rule / hard constraint',size=53)
  paper(im,40,177,380,219,'提示词',['请先等待前一个任务结束','不要同时启动转码','模型可能不听'],u)
  terminal(im,475,181,450,220,['lock = acquire()','try: transcode()','finally: release(lock)'],u+.25,highlight=0)
  prop(im,'brass-padlock',814,413,155,173,0,alpha=ease((t-147.96)/.45))
  reveal(im,'模型可能不听',45,419,39,t,146.84,color=RED);reveal(im,'它绕不过去',492,419,45,t,148.68,color=RED)
 elif t<155.4:
  u=t-150;title(im,'两个转码任务同时跑','CPU temperature',True,size=50)
  prop(im,'cpu-chip',538,312,665,525,-12);q=ease((t-151.6)/1.8)
  for i in range(2):
   x=53+i*190;rect(im,(x,210,x+175,248),'#3c3f35','#7f7965');text(im,f'任务 {i+1}',x+10,214,19,WHITE,'sans');rect(im,(x+8,251,x+8+157*ease((u-i*.8)/2),256),GOLD)
  d=ImageDraw.Draw(im);d.ellipse((574,155,869,370),fill='#ede8dd',outline='#c6bda6',width=3)
  text(im,f'{round(42+29*q)}°C',722,211,72,RED if q>.7 else INK,'en',True,center=True);text(im,'CPU 温度',722,300,30,INK,'sans',center=True);note(im,'71°C 为原片案例；升温过程为示意',dark=True)
 elif t<160.3334:
  u=t-155.4;title(im,'装了一把锁','render queue',size=57);prop(im,'brass-padlock',180,310,280,340)
  terminal(im,390,149,540,248,['[queue] request A','[queue] A acquired lock','[queue] B waiting','[queue] A completed'],u,highlight=2)
  reveal(im,'谁想跑，先排队',36,411,45,t,157.32,color=INK);reveal(im,'同一时间只跑一个',390,429,34,t,158.68,color=RED)
 elif t<162.76:
  title(im,'告知','inform',size=113);text(im,'它该知道什么',42,230,38,RED,'cn',True,.85);ring(im,t,640,288,238,170,active=1)
 elif t<169.76:
  u=t-162.76;title(im,'AGENTS.md','project instructions',True,size=65)
  paper(im,485,90,425,369,'# AGENTS.md',['Project overview','Read docs before editing','Keep project rules nearby','Run checks before delivery'],u-.7)
  reveal(im,'人写给 Agent 的',42,221,45,t,166.04,color=WHITE);reveal(im,'规矩和窍门',42,282,53,t,166.7,color=GOLD);reveal(im,'一开工，自动读进去',42,398,33,t,167.88,color=WHITE)
 elif t<175.64:
  u=t-169.76;badge(im,'OpenAI · Harness engineering');doc(im,'openai',487,78,435,340,u,True)
  text(im,'OpenAI 的团队',35,105,39,INK,'cn',True,.84);reveal(im,'把它压到',34,167,42,t,172.12)
  reveal(im,'100',35,245,113,t,172.12,color=RED,kind='en')
  text(im,'行左右',250,337,29,INK);reveal(im,'只写去哪里找什么',35,408,36,t,174.2,color=INK);note(im,'约 100 行：原片转述；文章截图保留来源')
 elif t<180.12:
  u=t-175.64;badge(im,'OpenAI 原文 · 机制示意',dark=True);text(im,'给 Codex 一张地图',31,111,55,WHITE,'cn',True,.82)
  paper(im,44,209,354,188,'项目地图',['docs/ → 设计文档','tests/ → 验收','按需读取'],u)
  prop(im,'thick-manual',704,318,390+30*ease((t-177.92)/1.7),402+32*ease((t-177.92)/1.7),-9);reveal(im,'不是 1000 页说明书',38,422,45,t,177.92,color=GOLD)
 elif t<184.96:
  u=t-180.12;text(im,'Skill',35,43,116,INK,'en',True);reveal(im,'平时只挂个名字',41,183,42,t,181.88)
  prop(im,'manual-spines',681,351,540,340)
  for i,n in enumerate(['pdf','docx','pptx','xlsx']):
   q=ease((u-.12-i*.23)/.35);x=425+(i%2)*152;y=65+(i//2)*67
   if q>0:rect(im,(x,y,x+126,y+49),'#292722','#b6a47d',shadow=True);text(im,n,x+63,y+6,27,WHITE,'en',True,center=True,alpha=q)
  reveal(im,'用到了，才拿出整本手册',37,434,41,t,183.04,color=RED)
 elif t<189.5:
  u=t-184.96;title(im,'压缩','context management',True,size=67);reveal(im,'子 Agent',39,177,69,t,186.08,color=GOLD)
  text(im,'上下文',460,224,55,WHITE,'cn',True);v=round(82-44*ease((u-1.1)/2.6));text(im,str(v)+'%',862,177,88,WHITE,'en',True,center=True)
  rect(im,(459,312,912,325),'#595c52');rect(im,(459,312,459+453*v/100,325),'#c2d6cb')
  reveal(im,'管的是它眼前该看见什么',38,408,43,t,187.68,color=WHITE);note(im,'进度条为概念示意',dark=True)
 elif t<192.52:
  title(im,'验证','verify',size=113);reveal(im,'怎么知道自己做对了',38,238,39,t,191.0,color=RED);ring(im,t,642,287,238,170,active=2)
 elif t<197.16:
  u=t-192.52;title(im,'验证你的工作','validating your work',size=56);paper(im,340,126,580,214,'## Validating your work',['Run tests when available','Check the actual artifact','Check format before delivery'],u*.62)
  reveal(im,'有测试，就拿测试去验',38,411,49,t,195.36,color=RED);q=ease((t-195.36)/.6);rect(im,(520,365,920,395),'#27362c');text(im,'✓  test result · mechanism demo',531,370,17,'#c5e1c3','mono',False,alpha=q);note(im,'规则转述 · 非原始终端录屏')
 elif t<202.08:
  u=t-197.16;title(im,'最多改三次','bounded retries',True,size=61)
  for i in range(3):
   q=ease((u-.6-i*.45)/.35);x=104+i*283
   if q>0:rect(im,(x,200,x+230,345),'#282a24','#81775e',shadow=True);text(im,str(i+1),x+115,210,85,GOLD,'en',True,center=True);text(im,'尝试',x+115,303,24,WHITE,'cn',center=True)
  reveal(im,'还调不好，就别硬改',36,384,45,t,199.28,color=WHITE);reveal(im,'告诉用户',650,417,48,t,200.72,color=GOLD)
 elif t<207.84:
  u=t-202.08;title(im,'干活的 ≠ 检查的','independent review',size=55)
  prop(im,'exam-sheet',665,307,440,462,-10)
  reveal(im,'最好不是同一个',38,167,45,t,203.44)
  reveal(im,'自己批试卷',38,261,57,t,205.64)
  q=ease((t-206.56)/.35);text(im,'100',280,350,126,RED,'en',True,alpha=q);text(im,'分？',485,422,38,RED,alpha=q)
 elif t<212.68:
  u=t-207.84;badge(im,'作者实际案例',dark=True);reveal(im,'一条视频被判违规',33,50,55,t,207.84,dur=1.3,color=WHITE);text(im,'hidden QR code',36,119,22,'#c0a47c','en',False);prop(im,'cardboard-box',684,316,386+34*ease((t-209.5)/1.8),346+30*ease((t-209.5)/1.8))
  reveal(im,'素材里藏了一个',39,210,46,t,210,color=WHITE)
  q=ease((t-211.24)/.35);x,y=710,288
  if q>0:
   rect(im,(x,y,x+74,y+74),'#f2eedf')
   d=ImageDraw.Draw(im)
   for i in range(11):
    for j in range(11):
     if (i*7+j*11+i*j)%5<2:d.rectangle((x+4+i*6,y+4+j*6,x+9+i*6,y+9+j*6),fill='#25251f')
   text(im,'示意码 · 不可扫描',x-15,y+81,15,WHITE,'sans',False)
  reveal(im,'能扫出网址的二维码',39,382,43,t,211.24,color=GOLD)
 elif t<217.167:
  u=t-212.68;title(im,'交付前，先过一道扫码','delivery gate',True,size=54)
  prop(im,'cardboard-box',172,296,230,254);rect(im,(422,145,460,385),'#aca79b');rect(im,(380,145,502,167),'#d1c9b3');rect(im,(380,366,502,389),'#d1c9b3')
  q=ease(u/2.8);x=170+q*375;rect(im,(x-26,280,x+26,328),'#d4c7a8','#887a5d');line(im,[(441,171),(441,365)],'#dc3550',3)
  terminal(im,552,145,372,155,['scan artifact','QR code detected','REJECT'],u,highlight=2)
  prop(im,'warning-beacon',817,405,146,167);reveal(im,'扫出一个码 → 打回去',34,414,49,t,215.44,color=WHITE)
 elif t<220.56:
  title(im,'纠正','correct',size=111);text(im,'犯过的错，不犯第二次',36,237,36,RED,'cn',True,.82);ring(im,t,644,289,239,170,active=3)
 elif t<226.88:
  u=t-220.56;badge(im,'Mitchell Hashimoto · My AI Adoption Journey');doc(im,'mitchell',476,73,447,380,u,True)
  reveal(im,'Agent 每犯一次错',35,195,42,t,221.64);reveal(im,'→ 改一次环境',35,281,52,t,223.92,color=RED);reveal(im,'让它再也犯不了',35,400,36,t,225.44)
 elif t<231:
  u=t-226.88;title(im,'我给 AI 写的规矩文件','rules file',size=44);paper(im,440,85,475,367,'Rules.md',['2026-xx-xx · 失误与原因','约束条件','自动检查','验证改动'],u)
  v=round(39+83*ease((u-.2)/2.3));text(im,str(v),33,190,145,RED,'en',True);text(im,'行',290,299,38,INK);note(im,'122 行：原片显示；右侧文件为示意')
 elif t<234.84:
  u=t-231;title(im,'前后改了','rules evolve',size=45);text(im,'34',38,157,148,RED,'en',True);text(im,'次',248,262,45,INK)
  paper(im,400,66,521,384,'变更记录（示意）',['日期：发生了什么','起因：为什么出错','新规则：怎样避免重犯','验证：改动是否有效'],u)
  reveal(im,'哪天，它犯了什么错',38,394,40,t,233.08);note(im,'34 次：原片画面口径')
 elif t<238.9334:
  title(im,'这四样','complete harness',size=63);reveal(im,'+ 里面的循环和工具',37,160,38,t,235.48);reveal(im,'Harness',35,298,98,t,237.28,color=RED,kind='en');ring(im,t,663,276,218,163,allfill=True)
 elif t<248.6:
  title(im,'03','what do humans do in here',size=95);text(im,'人在这里面干什么',37,185,49,INK,'cn',True,.79);reveal(im,'就是搭这一层',37,302,53,t,247.52,color=RED);ring(im,t,654,290,226,166,allfill=True)
 elif t<253.8:
  u=t-248.6;badge(im,'Mitchell Hashimoto · 原文');doc(im,'mitchell',477,80,444,356,u,True)
  reveal(im,'给这件事起了个名字',35,165,44,t,248.76);reveal(im,'Harness',35,266,83,t,251.12,color=RED,kind='en');reveal(im,'Engineering',37,358,55,t,251.4,kind='en')
 elif t<257.44:
  u=t-253.8;title(im,'02·05 → 02·11','six days later',True,size=71)
  doc(im,'mitchell',44,166,393,284,u,label='Hashimoto · 原文');doc(im,'openai',533,166,393,284,u,label='OpenAI · 原文')
  arrow(im,444,303,444+80*ease((t-253.8)/1.0),303,GOLD,3);note(im,'时间为原片叙述，未独立核对发布日期',dark=True)
 elif t<263.52:
  u=t-257.44;badge(im,'OpenAI · Harness engineering');doc(im,'openai',33,104,454,352,u,True)
  text(im,'拿 Codex 做的实验',510,62,47,INK,'cn',True,.82)
  reveal(im,'约',512,199,37,t,260.32);q=ease((t-260.32)/.7);text(im,str(round(100*q)),563,154,123,INK,'en',True,alpha=q);text(im,'万行',788,243,38,INK,alpha=q)
  q=ease((t-261.68)/.45);text(im,'手写',530,350,38,INK,alpha=q);text(im,'0',649,308,119,RED,'en',True,alpha=q);text(im,'行',758,390,38,INK,alpha=q)
 elif t<268.92:
  u=t-263.52;title(im,'工程师在干什么？','engineers design the environment',True,size=53)
  for i,n in enumerate(['搭环境','订规矩','写检查','关键处拍板']):
   reveal(im,n,42,162+i*72,57 if i<3 else 37,t,[264.64,265.3,266.0,266.68][i],color=WHITE if i<3 else GOLD)
  terminal(im,460,125,465,307,['environment: configured','rules: loaded','checks: run tests','decision: ask human'],u-.6,highlight=3 if t>=266.68 else min(2,max(0,int((t-264.64)/.65))))
  reveal(im,'关键决定由人确认',463,441,29,t,267.88,color=GOLD)
 elif t<271.32:
  title(im,'人类掌舵','humans steer',size=73);prop(im,'ev-hatchback',643,308,544,372);reveal(im,'智能体执行',34,317,60,t,269.6,color=RED);note(im,'引用原片概念，汽车隐喻为示意')
 elif t<272.64:
  title(im,'为什么偏偏是','why now?',True,size=65);text(im,'现在？',36,239,142,RED,'cn',True,.8);doc(im,'openai',555,76,365,310,t-271.32)
 elif t<283.04:
  u=t-272.64;title(im,'回头看这几年的词' if t<279.2 else '每换一个词','',size=43)
  line(im,[(80,356),(909,356)],'#4d483e',2);arrow(im,891,356,925,356,INK,2)
  for i,(year,label,start) in enumerate([('2023','提示词工程',273.8),('2025 年中','上下文工程',275.52),('2026','Harness 工程',277.24)]):
   q=ease((t-start)/.5);x=170+i*320
   if q>0:
    rect(im,(x-19,356-(95+i*61)*q,x+19,356),'#c5b58f');text(im,label,x,356-(95+i*61)*q-47,40,RED if i==2 else INK,'cn',True,.8,center=True,alpha=q);text(im,year,x,371,27,INK,'sans',center=True,alpha=q)
  reveal(im,'AI 能独立完成的任务，又大了不少',36,456,31,t,279.2,color=RED)
 elif t<286.834:
  badge(im,'METR · AI 评测机构',dark=True);doc(im,'metr',224,69,552,405,t-283.04,True);note(im,'用人类专家的任务耗时衡量，原片转述',dark=True)
 elif t<299.68:
  u=t-293.9667;title(im,'任务越来越大','',size=43);reveal(im,'人的位置也跟着往上挪',35,102,43,t,294.88,color=RED)
  for i,(label,start) in enumerate([('会提问',296.44),('会递材料',297.2),('会搭工作台',298.16)]):
   q=ease((t-start+.25)/.75);x=105+i*270;h=(125+i*105)*q
   base=(125+i*105)*ease((t-294.0-i*.23)/1.1)
   if base>0:rect(im,(x,480-base,x+246,480),'#e3dccb','#c2b499',shadow=True)
   if h>0:
    rect(im,(x,480-h,x+246,480),'#dcd2b7','#c2b499',shadow=True);text(im,label,x+14,486-h,37,INK,'cn',True,.83,alpha=q)
 elif t<306.48:
  u=t-299.68;title(im,'前面的词也都还在','nested systems',size=42)
  cx,cy=510,277;d=ImageDraw.Draw(im)
  for i,(label,rx,ry,start) in enumerate([('提示词',90,65,301.28),('上下文',176,118,302.48),('Harness',292,185,303.64)]):
   q=ease((t-start)/.6)
   d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#d2caba',width=1)
   if q>0:d.arc((cx-rx,cy-ry,cx+rx,cy+ry),-90,-90+360*q,fill='#8b7755',width=2);text(im,label,cx,cy+ry-24,30,RED if i==2 else INK,'cn',True,.88,center=True,alpha=q)
  prop(im,'car-engine',510,230,144+20*ease((t-299.68)/1.5),132+17*ease((t-299.68)/1.5));reveal(im,'一层套一层',32,444,38,t,304.96,color=RED)
 elif t<309.5:
  title(im,'04','',size=97);text(im,'模型越来越强',37,186,48,INK,'cn',True,.8);reveal(im,'Harness 会不会没用？',37,274,42,t,307.68,color=RED);ring(im,t,663,291,224,162,allfill=True)
 elif t<314.68:
  u=t-309.5;badge(im,'Anthropic · Harness design');doc(im,'anthropic-iteration',468,78,452,366,u,True)
  reveal(im,'Harness 每一个零件',33,167,43,t,311.2);reveal(im,'都对应着',33,240,41,t,312.64);reveal(im,'模型自己的一个短板',33,315,47,t,313.1,color=RED)
 elif t<318.067:
  title(im,'模型变强了','',size=64);reveal(im,'用不上的零件就拆掉',35,239,47,t,316.48,color=RED);ring(im,t,657,281,220,165,thin=ease((t-315.6)/1.4))
 elif t<335.56:
  u=t-331.2;badge(im,'Mario Zechner · Pi 原文');doc(im,'pi',471,76,450,367,u,True);title(im,'有人做得更极端','',y=70,size=48);reveal(im,'Pi',35,194,128,t,333.76,color=INK,kind='en')
 elif t<338.68:
  u=t-335.56;title(im,'只给了 4 个工具','minimal coding agent',size=58)
  terminal(im,40,182,421,234,['read','write','edit','bash'],u,highlight=3)
  paper(im,513,174,399,246,'提示词 + 工具说明',['minimal system prompt','tool definitions','< 1000 tokens'],u-.4)
  reveal(im,'不到 1000 token',35,427,48,t,336.8,color=RED,kind='cn')
 elif t<348.92:
  u=t-338.68;title(im,'替模型想办法的部分','',size=47)
  reveal(im,'Harness 会越来越薄',35,184,47,t,342.08);reveal(im,'但不会消失',35,258,55,t,343.48,color=RED)
  ring(im,t,658,290,226,165,active=0 if t>=344.8 else -1,thin=ease((t-339.44)/3))
  reveal(im,'什么算做好',36,360,38,t,345.68,color=RED);reveal(im,'什么不能碰',36,415,38,t,346.6,color=RED)
 elif t<355.56:
  u=t-348.92;title(im,'也别把它神化','',size=55)
  for i,(labels,vals) in enumerate([('老题：只差几个点',[74.4,79.2]),('长任务：差距更大',[13.9,29.8])]):
   q=ease((u-i*2.5)/1.3);x=55+i*475
   text(im,labels,x,146,29,INK,'cn',True,.84);line(im,[(x,422),(x+397,422)],'#746955',1)
   for tick in [0,50,100]:
    yy=422-2.6*tick;line(im,[(x+36,yy),(x+397,yy)],'#d3cbb8',1);text(im,str(tick),x+1,yy-9,12,MUTED,'sans',False)
   for j,v in enumerate(vals):
    h=v*2.6*q;xx=x+76+j*156;rect(im,(xx,422-h,xx+105,422),'#bdac7e' if j==0 else '#96733f')
    if q>.1:text(im,f'{v:.1f}%',xx+52,385-h,32,INK,'en',True,center=True)
  note(im,'原片比较数字转绘；评测条件以原出处为准')
 elif t<361.56:
  u=t-355.56;title(im,'你写的规矩，攒下的 Skill','',size=42)
  ring(im,t,223,280,135,106,thin=1);ring(im,t,737,280,135,106,thin=1)
  paper(im,360,190,235,164,'规则 + Skill',['AGENTS.md','Skills/','检查规范'],u*.7-.3)
  arrow(im,360,318,298,355,RED,2);arrow(im,595,318,682,355,RED,2)
  q=ease((t-357.48)/1.45);x=478+q*204;y=342+q*15;rect(im,(x-12,y-13,x+12,y+14),'#f7ecd3',RED,width=1)
  text(im,'Claude Code',254,436,39,INK,'en',True,center=True);text(im,'Codex',739,436,39,INK,'en',True,center=True)
  reveal(im,'工具会换，这些跟着你走',35,112,31,t,358.92,color=RED)
 elif t<366.8334:
  u=t-361.56;title(im,'最后说个实用的','interview questions',size=54)
  text(im,'常被问到',38,199,46,INK,'cn',True,.85);reveal(im,'3',275,159,153,t,365.28,color=RED,kind='en');text(im,'道题',421,266,47,INK)
  for i in range(3):
   q=ease((u-.25-i*.34)/.4);x=546+i*127;rect(im,(x,197,x+111,350),'#f5eddb','#ccbea3',shadow=True);text(im,'?',x+55,223,86,RED,'en',True,center=True,alpha=q)
 elif t<370.2:
  question(im,'一','Agent = 模型 + Harness|你怎么理解？',t-366.8334)
 elif t<374:
  title(im,'Agent = 模型 + Harness','',size=62);prop(im,'car-engine',261,315,276,265);prop(im,'ev-hatchback',733,300,365,290)
  reveal(im,'模型只决定下一步',35,427,34,t,371.04);reveal(im,'剩下的都是 Harness',477,427,34,t,372.68,color=RED)
 elif t<379:
  title(im,'内层：循环 + 工具','',size=49);reveal(im,'外层：约束、告知、验证、纠正',35,151,43,t,375.88,color=RED);ring(im,t,635,311,230,161,allfill=t>=375.88)
 elif t<382.4:
  title(im,'再带一个你自己的例子','',size=48);ring(im,t,247,301,150,112,active=0);text(im,'犯一次错',485,136,43,INK);text(im,'71°C',520,198,75,RED,'en',True);reveal(im,'改一次环境',485,305,43,t,380.88);terminal(im,480,367,442,85,['[queue] lock acquired'],99)
 elif t<385.52:
  question(im,'二','它和 LangChain 这类|框架有什么区别？',(t-382.4)*.72)
 elif t<390.32:
  title(im,'框架：一箱零件，你自己拼','',size=46);reveal(im,'Harness：拼好了，拿来就能跑',35,112,47,t,387.56,color=RED)
  cf=T/'out/modules/batch-r17/car-frames'/f'{min(144,max(1,round((t-385.52)*30)+1)):03d}.png'
  if cf.is_file():
   im=Image.open(cf).convert('RGB');title(im,'框架：一箱零件，你自己拼','',size=46);reveal(im,'Harness：拼好了，拿来就能跑',35,112,47,t,387.56,color=RED)
   note(im,'真实三维教学模型 · 非精确机械装配')
  else:
   q=ease((t-387.56)/1.6);prop(im,'ev-hatchback',mix(515,541,q),mix(270,327,q),580,375)
   prop(im,'car-engine',mix(790,535,q),mix(368,322,q),mix(230,96,q),mix(206,90,q),alpha=1-q)
   prop(im,'cpu-chip',mix(135,445,q),mix(373,330,q),140,140,alpha=1-q)
   note(im,'汽车与零件示意，非精确装配')
 elif t<392.667:
  title(im,'Harness = 可运行的整套系统','',size=49)
  cf=T/'out/modules/batch-r17/car-frames/144.png'
  if cf.is_file():
   car=Image.open(cf).convert('RGB').crop((100,90,850,520));car.thumbnail((465,340),Image.Resampling.LANCZOS);im.paste(car,(24,140))
  else:prop(im,'ev-hatchback',257,320,443,350)
  doc(im,'langchain',497,149,428,293,t-390.32,label='LangChain · 相关原文')
 elif t<395.92:
  question(im,'三','模型越来越强，|还需要 Harness 吗？',t-392.667)
 else:
  title(im,'替模型想办法的部分，会减少','',size=44)
  reveal(im,'安全',35,192,49,t,398.12,color=RED);reveal(im,'· 权限',144,192,49,t,398.72,color=RED);reveal(im,'· 检查',269,192,49,t,399.35,color=RED);reveal(im,'还得有人定标准',35,296,45,t,400.44)
  ring(im,t,653,305,226,165,active=0 if t>=398.12 else -1,thin=ease((t-395.92)/1.6))
 caption(im,f);return im
def probe(p):
 j=json.loads(subprocess.check_output([str(FP),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,avg_frame_rate','-of','json',str(p)]))['streams'][0];return j
def valid(p,n):
 try:
  j=probe(p);return int(j['nb_frames'])==n and j['width']==W and j['height']==H and j['avg_frame_rate']=='30/1'
 except:return False
def run(args,log=None):
 cmd=[str(x) for x in args]
 if log:
  with log.open('a') as s:subprocess.run(cmd,stdout=s,stderr=subprocess.STDOUT,check=True)
 else:subprocess.run(cmd,check=True)
def normalize(src,dst,a,n):
 run([FF,'-y','-v','error','-threads','2','-ss',f'{a/30:.9f}','-i',src,'-map','0:v:0','-an','-vf','scale=960:540:flags=lanczos,setsar=1,fps=30','-frames:v',n,'-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-video_track_timescale','15360',dst])
def qa(path,n,log):
 assert valid(path,n),str(path)
 run([FF,'-v','error','-threads','2','-i',path,'-f','null','-'])
 log.unlink(missing_ok=True)
 run([FF,'-hide_banner','-threads','2','-i',path,'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-an','-f','null','-'],log)
 s=log.read_text();return dict(frames=n,decode='pass',black_events=s.count('black_start:'),freeze_events=s.count('lavfi.freezedetect.freeze_start:'),sha256=sha(path))
def make(j):
 id=j['id'];a,b=j['a'],j['b'];n=b-a;d=O/id;d.mkdir(exist_ok=True);dst=d/'visual.mp4';part=d/'rendering.mp4';check=d/'checkpoint.json'
 mode='retained-host' if id in ('M15','M22') else 'R18-authored'
 source_hash=sha(Path(__file__))
 if check.exists() and dst.exists():
  prev=json.loads(check.read_text())
  if prev.get('source_sha256')==source_hash and valid(dst,n) and prev.get('sha256')==sha(dst):return prev
 if mode=='retained-host':normalize(ORIG,part,a,n)
 else:
  with (d/'render.log').open('w') as lg:
   proc=subprocess.Popen([str(FF),'-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','30','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-video_track_timescale','15360',str(part)],stdin=subprocess.PIPE,stderr=lg)
   try:
    for f in range(a,b):proc.stdin.write(frame(f).tobytes())
   finally:proc.stdin.close()
   if proc.wait():raise RuntimeError(id+' encoder failed')
 assert valid(part,n);part.replace(dst)
 result=qa(dst,n,d/'qa.log')
 result.update(id=id,title=j['title'],a=a,b=b,seconds=n/30,mode=mode,status='rendered-needs-visual-review',source_sha256=source_hash)
 # 3 actual output states (same normalized timestamps as reference).
 sheet=Image.new('RGB',(960,200),'#171717');draw=ImageDraw.Draw(sheet)
 for i,q in enumerate([.07,.5,.93]):
  p=d/f'state-{i}.jpg';run([FF,'-y','-v','error','-ss',f'{n*q/30:.6f}','-i',dst,'-frames:v','1','-vf','scale=320:180',p])
  sheet.paste(Image.open(p),(i*320,0));draw.text((i*320+5,182),f'{id} {(a+n*q)/30:.2f}s',fill='white')
 sheet.save(d/'states.jpg',quality=92)
 savej(check,result);return result
def main():
 allstate=[];start=time.monotonic()
 for j in M:
  try:
   r=make(j);allstate.append(r);print(j['id'],r['mode'],r['frames'],'black',r['black_events'],'freeze',r['freeze_events'],'elapsed',round(time.monotonic()-start),flush=True)
  except Exception as e:
   allstate.append(dict(id=j['id'],status='failed',error=str(e)));print(j['id'],'FAILED',str(e),flush=True)
  savej(O/'batch-checkpoint.json',allstate)
 if any(x.get('status')=='failed' for x in allstate):raise SystemExit('Incomplete; rerun resumes validated modules')
 # Build full exact-time candidate, replacing ONLY original rough intervals.
 old=T/'out/full-review-r15';oldjobs=json.loads((old/'timeline.json').read_text());jobs=[]
 for i,j in enumerate(oldjobs):
  if j['kind']!='rough-r01':
   jobs.append(dict(a=j['a'],b=j['b'],mode=j['kind'],file=str(old/'segments'/f'{i:03d}.mp4')))
  else:
   for z in allstate:
    if z['a']>=j['a'] and z['b']<=j['b']:jobs.append(dict(a=z['a'],b=z['b'],mode=z['mode'],file=str(O/z['id']/'visual.mp4')))
 jobs.sort(key=lambda j:j['a']);assert jobs[0]['a']==0 and jobs[-1]['b']==N
 assert all(x['b']==y['a'] for x,y in zip(jobs,jobs[1:])),jobs
 full=T/'out/full-review-r18';full.mkdir(exist_ok=True);savej(full/'timeline.json',jobs);seg=full/'segments';seg.mkdir(exist_ok=True)
 # Normalize every segment to identical codec settings for exact frame accounting.
 for i,j in enumerate(jobs):
  n=j['b']-j['a'];p=seg/f'{i:03d}.mp4';src=Path(j['file'])
  assert valid(src,n),(src,n)
  if not valid(p,n):normalize(src,p,0,n)
 (full/'concat.txt').write_text(''.join(f"file 'segments/{i:03d}.mp4'\n" for i in range(len(jobs))))
 out=full/'harness-full-review-r18.mp4'
 run([FF,'-y','-v','error','-f','concat','-safe','0','-i',full/'concat.txt','-i',ORIG,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
 r=qa(out,N,full/'qa.log')
 def ah(p):return subprocess.check_output([str(FF),'-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
 r.update(audio_original_hash_match=ah(out)==ah(ORIG),status='full-length candidate, no rough-r01; visual and audio review still required',coverage_frames={})
 for j in jobs:r['coverage_frames'][j['mode']]=r['coverage_frames'].get(j['mode'],0)+j['b']-j['a']
 savej(full/'qa-summary.json',r)
 for k in range(0,22,6):
  group=M[k:k+6];sheet=Image.new('RGB',(960,200*len(group)),'#171717')
  for i,j in enumerate(group):sheet.paste(Image.open(O/j['id']/'states.jpg'),(0,i*200))
  sheet.save(O/f'candidate-{k//6+1}.jpg',quality=92)
 print('FULL_REVIEW',json.dumps(r,ensure_ascii=False),flush=True)
if __name__=='__main__':main()

