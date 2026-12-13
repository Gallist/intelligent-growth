from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from pathlib import Path
import json, math, bisect, sys, functools, subprocess, random
R=Path(__file__).resolve().parents[1]
W,H=960,540
S=1
def setup(w,h):
 global W,H,S
 W,H=w,h; S=w/960
def xy(x):return round(x*S)
def box(v):return tuple(xy(x) for x in v)
PAPER=(238,234,225); INK=(36,37,34); RED=(135,31,48); GOLD=(179,141,70); DARK=(20,23,23); CREAM=(238,232,218)
def clamp(x):return max(0,min(1,x))
def ease(x):return 1-(1-clamp(x))**3
@functools.lru_cache(128)
def font(n,kind='serif'):
 f={'serif':'/System/Library/Fonts/Supplemental/Songti.ttc','sans':'/System/Library/Fonts/Hiragino Sans GB.ttc','latin':'/System/Library/Fonts/Supplemental/Georgia Bold.ttf','italic':'/System/Library/Fonts/Supplemental/Georgia Italic.ttf','mono':'/System/Library/Fonts/Menlo.ttc'}[kind]
 try:return ImageFont.truetype(f,max(8,xy(n)),index=0)
 except:return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Unicode.ttf',max(8,xy(n)))
def txt(d,x,y,t,n=30,c=INK,k='serif',anchor='la',sw=0):
 d.text((xy(x),xy(y)),str(t),font=font(n,k),fill=c,anchor=anchor,stroke_width=xy(sw),stroke_fill=c)
def fit(d,x,y,t,n,c=INK,k='serif',maxw=860,anchor='la'):
 while n>15 and d.textlength(str(t),font=font(n,k))>xy(maxw):n-=2
 txt(d,x,y,t,n,c,k,anchor)
def line(d,coords,c,width=2):d.line([box(q) for q in coords],fill=c,width=max(1,xy(width)))
def rect(d,b,c,outline=None,width=1):d.rectangle(box(b),fill=c,outline=outline,width=max(1,xy(width)))
def ell(d,b,c=None,outline=None,width=1):d.ellipse(box(b),fill=c,outline=outline,width=max(1,xy(width)))
@functools.lru_cache(16)
def bg(dark,w,h):
 tex=Image.open(R/'public/library/textures/concrete030.jpg').convert('L').resize((w,h))
 tex=ImageOps.autocontrast(tex)
 base=Image.new('RGB',(w,h),DARK if dark else PAPER)
 overlay=ImageOps.colorize(tex,(9,12,12) if dark else (150,144,128),(62,62,55) if dark else (255,253,247))
 base=Image.blend(base,overlay,.32 if dark else .21)
 # gentle fixed lighting, no expensive per-frame noise
 vign=Image.new('L',(96,54));vign.putdata([int(30*min(1,((x-47.5)/47.5)**2+((y-22)/34)**2)) for y in range(54) for x in range(96)])
 base=Image.composite(Image.new('RGB',(w,h),(0,0,0)),base,vign.resize((w,h)))
 return base
@functools.lru_cache(90)
def prop(name,size):
 p=R/'public/library/props'/f'{name}.webp'
 if not p.exists():return None
 im=Image.open(p).convert('RGBA');im.thumbnail((size,size),Image.Resampling.LANCZOS)
 return im
def place(im,name,cx,cy,size):
 a=prop(name,xy(size))
 if a:
  x=xy(cx)-a.width//2;y=xy(cy)-a.height//2
  im.paste(a,(x,y),a)
def shadow(im,b):
 x0,y0,x1,y1=box(b)
 # crisp paper drop-shadow with layered low contrast edges
 d=ImageDraw.Draw(im)
 for i in [12,8,4]:d.rectangle((x0+xy(i),y0+xy(i),x1+xy(i),y1+xy(i)),fill=(168+i*2,165+i*2,154+i*2))
@functools.lru_cache(32)
def evidence(name,w,h):
 p=R/'public/evidence'/f'{name}.png'
 if not p.exists():return None
 a=Image.open(p).convert('RGB')
 # crop page outer gutters; original page remains recognizable
 # Focus on the actual article heading, not the whole browser window.
 crops={'anthropic':(.18,.035,.81,.55),'openai':(.23,.015,.81,.55),'deepagents':(.12,.02,.85,.62),'langchain':(.08,.02,.92,.61),'deepseek':(.05,.02,.95,.65),'mitchell':(.17,.05,.83,.67),'pi':(.13,.04,.87,.66),'metr':(.10,.04,.90,.76),'anthropic-iteration':(.10,.04,.90,.70)}
 l,t,r,b=crops.get(name,(.12,0,.91,.89))
 a=a.crop((round(a.width*l),round(a.height*t),round(a.width*r),round(a.height*b)))
 factor=min(w/a.width,h/a.height);a=a.resize((max(1,round(a.width*factor)),max(1,round(a.height*factor))),Image.Resampling.LANCZOS)
 return a
def panel(im,name,x,y,w,h):
 a=evidence(name,xy(w),xy(h))
 if a:
  xx=xy(x)+(xy(w)-a.width)//2; yy=xy(y)+(xy(h)-a.height)//2
  d=ImageDraw.Draw(im)
  d.rectangle((xx+xy(8),yy+xy(8),xx+a.width+xy(8),yy+a.height+xy(8)),fill=(115,113,105))
  im.paste(a,(xx,yy))
def ring(im,cx,cy,terms,progress,mode='outer',active='',scale=1):
 d=ImageDraw.Draw(im);r=154*scale; ry=112*scale;ri=82*scale
 if mode=='shrink':r*=1-.25*progress;ry*=1-.25*progress
 if mode=='nested':
  for i,(rad,col) in enumerate([(r,(215,191,187)),(r*.72,(221,213,184)),(r*.42,(242,237,222))]):
   ell(d,(cx-rad,cy-rad*.72,cx+rad,cy+rad*.72),col,INK,1)
 elif mode in ('outer','shrink'):
  b=box((cx-r,cy-ry,cx+r,cy+ry))
  for i,t in enumerate(terms[:4]):
   col=(207,187,135) if active==t or (active=='' and i<max(1,int(progress*5))) else (229,222,205)
   d.pieslice(b,i*90-90,i*90,fill=col,outline=(111,105,88),width=xy(1))
  ell(d,(cx-ri,cy-ri*.72,cx+ri,cy+ri*.72),PAPER,INK,1)
 elif mode.startswith('loop'):
  ell(d,(cx-r,cy-ry,cx+r,cy+ry),None,INK,2)
  for ang in [30,210]:
   a=math.radians(ang);x=cx+r*math.cos(a);y=cy+ry*math.sin(a)
   d.polygon([box((x,y)),box((x-12,y-7)),box((x-9,y+7))],fill=RED)
 if mode=='loop-remove':
  place(im,'car-engine',cx+progress*250,cy-100*progress,118*scale)
 else:place(im,'car-engine',cx,cy,123*scale)
 d=ImageDraw.Draw(im)
 if mode=='nested':
  for t,x,y in [('提示词',cx,cy-32),('上下文',cx,cy+65),('Harness',cx,cy+105)]:txt(d,x,y,t,20,INK,'serif','mm')
 elif mode in ('outer','shrink'):
  for i,t in enumerate(terms[:4]):
   a=math.radians(i*90-45);x=cx+(r+30)*math.cos(a);y=cy+(ry+30)*math.sin(a)
   txt(d,x,y,t,23,RED if t==active else INK,'serif','mm')
  for i,t in enumerate(['循环','工具']):
   txt(d,cx+(-1 if i==0 else 1)*64,cy+43,t,17,INK,'serif','mm')
 else:
  for i,t in enumerate(terms):
   a=math.radians(-90+i*360/len(terms));x=cx+r*math.cos(a);y=cy+ry*math.sin(a)
   if progress>=i/max(1,len(terms))*.75:
    rect(d,(x-45,y-16,x+45,y+18),PAPER,(155,150,134))
    fit(d,x,y,t,22,INK,'serif',84,'mm')
def caption(im,t):
 d=ImageDraw.Draw(im)
 cidx=bisect.bisect_right(CSTART,t)-1
 if cidx<0:return
 c=CUES[cidx]
 if t>=c['end']:return
 a=c['text'].strip()
 if not a:return
 # rough ASR captions; do not display source human caption twice.
 f=23
 while f>15 and d.textlength(a,font=font(f,'sans'))>xy(860):f-=1
 w=d.textlength(a,font=font(f,'sans'))/S
 rect(d,(480-w/2-13,485,480+w/2+13,521),(30,32,31))
 txt(d,480,503,a,f,(250,249,244),'sans','mm')
SHOTS=json.loads((R/'workflow/05-storyboard/shots.json').read_text())
CUES=json.loads((R/'workflow/03-voice/cues.json').read_text());CSTART=[s['start'] for s in CUES];START=[s['start'] for s in SHOTS]
def render(t,sub=True):
 i=max(0,bisect.bisect_right(START,t)-1);s=SHOTS[i];k=s['kind'];duration=s['end']-s['start'];elapsed=max(0,t-s['start']);q=clamp(elapsed/duration);p=ease(elapsed/.7)
 dark=s['tone']=='dark';c=CREAM if dark else INK;accent=GOLD if dark else RED
 im=bg(dark,W,H).copy();d=ImageDraw.Draw(im)
 title=s['title'];detail=s['detail'];asset=s['asset'];terms=detail.split('|')
 # This is a private, low-frame-rate animatic: actual source clips are composited later.
 if k=='live':
  pass # original person footage is composited at the source timestamp
 elif k=='keyword':
  n=82;fit(d,480,225+(1-p)*30,title,n,c,'latin',850,'mm')
  w=min(420,420*p);rect(d,(480-w/2,285,480+w/2,290),accent)
  fit(d,480,326,detail,28,c,'serif',850,'mm')
 elif k=='source':
  fit(d,50,34,title,44,c,'serif',860)
  txt(d,52,88,detail,18,accent,'sans')
  panel(im,asset,115+int(10*(1-p)),115,810,365)
  d=ImageDraw.Draw(im)
  rect(d,(48,126,109,151),accent)
  txt(d,78,138,'来源',16,(250,248,239),'sans','mm')
 elif k=='cloud':
  fit(d,480,205,title,88,c,'latin',820,'mm')
  for j,term in enumerate(terms):
   if q<j*.085:continue
   x=[145,305,780,130,775,160,805,350,655][j];y=[87,143,97,285,306,415,417,412,415][j]
   fit(d,x,y,term,25 if len(term)<8 else 19,c,'sans',200,'mm')
   ell(d,(x-5,y-25,x+5,y-15),accent)
 elif k=='car':
  fit(d,480,62,title,49,c,'serif',870,'mm')
  place(im,'ev-hatchback',330-70*q,285-45*q,500)
  if q>.13:
   place(im,'car-engine',620+100*ease((q-.13)/.55),294,220)
   d=ImageDraw.Draw(im);line(d,[(510,315),(590+90*q,315)],accent,3)
   txt(d,705,416,'模型',29,accent,'serif','mm');txt(d,260,416,'外部系统',28,c,'serif','mm')
 elif k in ('loop','loop-remove','outer','nested','shrink'):
  fit(d,42,35,title,42,c,'serif',876)
  ring(im,555,278,terms,q,k,title if title in terms else '')
  d=ImageDraw.Draw(im)
  txt(d,53,153,'模型',48,c);txt(d,54,222,'+',55,accent,'latin')
  txt(d,53,285,'Harness',45,accent,'latin')
 elif k=='prop':
  fit(d,48,42,title,48,c,'serif',860)
  if asset=='steering':
   # original diagram instead of pretending to have a real steering-wheel clip
   ell(d,(445,120,755,430),None,c,12)
   ell(d,(571,245,629,303),accent)
   for a in [0,120,240]:
    a=math.radians(a);line(d,[(600,274),(600+140*math.cos(a),274+140*math.sin(a))],c,9)
  else:place(im,asset,651,276+(1-p)*22,375)
  d=ImageDraw.Draw(im)
  for j,term in enumerate(terms[:3]):
   if q>=j*.2:
    fit(d,54,180+j*65,term,30,c,'serif',400)
    line(d,[(55,216+j*65),(115+110*p,216+j*65)],accent,2)
 elif k=='terminal':
  fit(d,46,42,title,47,c,'serif',870)
  rect(d,(312,128,912,435),(26,30,29),(85,87,80),1)
  rect(d,(312,128,912,162),(60,64,61))
  txt(d,330,146,'机制示意 / NOT A LIVE TERMINAL',16,(211,215,203),'sans','lm')
  for j,term in enumerate(terms):
   if q>=j*.17:
    txt(d,338,190+j*48,'›',28,GOLD,'latin')
    fit(d,370,192+j*48,term,28,(224,231,214),'sans',516)
  txt(d,48,188,'执行环境',31,c)
  txt(d,48,242,'决定边界',31,c)
 elif k=='compare':
  fit(d,480,47,title,45,c,'serif',870,'mm')
  for j,term in enumerate(terms[:2]):
   x=248+464*j
   txt(d,x,158,term,36,c,'serif','mm')
   if q>=j*.18: line(d,[(x-140,225),(x+140,225)],accent if j else (131,132,117),3)
  line(d,[(480,135),(480,407)],(160,153,136),1)
  fit(d,480,389,'定性结构对照 · 原数值待精确核验',23,c,'sans',850,'mm')
 elif k=='progress':
  fit(d,480,75,title,58,c,'serif',890,'mm')
  txt(d,480,185,detail,26,c,'serif','mm')
  for j in range(28):
   x=83+j*29
   rect(d,(x,270,x+22,319),accent if q*28>=j else ((77,80,72) if dark else (195,189,174)))
  txt(d,480,384,'状态变化',31,c,'serif','mm')
 elif k=='flow':
  fit(d,480,53,title,45,c,'serif',860,'mm')
  for j,term in enumerate(terms):
   x=120+210*j
   if q>=j*.16:
    rect(d,(x-88,185,x+88,341),PAPER,(160,155,140),1)
    fit(d,x,250,term,29,INK,'serif',164,'mm')
    if j:line(d,[(x-121,262),(x-91,262)],accent,4)
 elif k=='chapter':
  txt(d,480,205,title,145,accent,'latin','mm')
  fit(d,480,365,detail,43,c,'serif',860,'mm')
 elif k=='timeline':
  fit(d,480,56,title,45,c,'serif',850,'mm')
  line(d,[(95,285),(865,285)],c,2)
  for j,term in enumerate(terms):
   x=160+320*j
   if q>=j*.24:
    ell(d,(x-8,277,x+8,293),accent)
    fit(d,x,244,term,33,c,'serif',288,'mm')
    if title=='工程重心的演进':txt(d,x,327,['2023','2025','2026'][j],24,accent,'latin','mm')
 elif k=='stairs':
  fit(d,47,43,title,48,c,'serif',850)
  for j,term in enumerate(terms):
   x=70+275*j;y=360-75*j
   rect(d,(x,y,x+265,451),(203-j*12,195-j*10,173-j*7))
   if q>=j*.23:fit(d,x+132,y+32,term,32,c,'serif',245,'mm')
 elif k=='dual':
  fit(d,480,54,title,48,c,'serif',860,'mm')
  ring(im,245,282,['循环','工具'],1,'loop',scale=.8)
  ring(im,715,282,['循环','工具'],1,'loop',scale=.8)
  d=ImageDraw.Draw(im)
  txt(d,245,420,terms[0],29,c,'latin','mm');txt(d,715,420,terms[-1],29,c,'latin','mm')
  if q>.3:
   rect(d,(407,237,553,321),PAPER,accent,2);txt(d,480,267,'规则资产',25,INK,'serif','mm')
   line(d,[(380,279),(407,279)],accent,3);line(d,[(553,279),(580,279)],accent,3)
 elif k=='question':
  txt(d,66,64,'Q'+title,91,accent,'latin')
  fit(d,480,255,detail,45,c,'serif',835,'mm')
 else:
  fit(d,480,214,title,59,c,'serif',870,'mm')
  line(d,[(360,280),(360+240*p,280)],accent,3)
  fit(d,480,326,detail,28,c,'sans',870,'mm')
 if k!='live' and sub:caption(im,t)
 return im
def main():
 mode=sys.argv[1] if len(sys.argv)>1 else 'style'
 if mode=='style':
  setup(960,540)
  for j,t in enumerate([8.5,23.7,34.5,137.8,235.8,295.4,365.8]):
   render(t).save(R/f'workflow/04-style/frame-{j+1:02d}-{t:.1f}.jpg',quality=95)
  frames=sorted((R/'workflow/04-style').glob('frame-*.jpg'))
  sheet=Image.new('RGB',(960,270*4),(24,24,24))
  for j,f in enumerate(frames):sheet.paste(Image.open(f).resize((480,270)),(j%2*480,j//2*270))
  sheet.save(R/'workflow/04-style/contact.jpg',quality=93)
  print('style frames',len(frames))
 elif mode in ('render','sample','segments'):
  setup(640,360)
  fps=10
  def encode(first,last,dest):
   proc=subprocess.Popen([str(R/'binaries/ffmpeg'),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','ultrafast','-threads','2','-crf','20','-pix_fmt','yuv420p',str(dest)],stdin=subprocess.PIPE)
   lastshot=-1
   for f in range(first,last):
    t=f/fps
    i=bisect.bisect_right(START,t)-1
    if i!=lastshot:
     print('render',SHOTS[i]['id'],round(t,1),SHOTS[i]['kind'],flush=True);lastshot=i
    proc.stdin.write(render(t).tobytes())
   proc.stdin.close()
   if proc.wait()!=0:raise SystemExit('encoder failed')
   print('section complete',dest,flush=True)
  if mode=='segments':
   boundaries=[0,306,996,2486,3095,3616,4018,4217]
   listing=[]
   for i,(first,last) in enumerate(zip(boundaries,boundaries[1:])):
    dest=R/f'workflow/07-segments/seg-{i+1:02d}-visual.mp4'
    encode(first,last,dest)
    subprocess.run([str(R/'binaries/ffmpeg'),'-v','error','-threads','2','-i',str(dest),'-f','null','-'],check=True)
    listing.append(f"file '{dest.name}'")
   (R/'workflow/07-segments/concat.txt').write_text(chr(10).join(listing)+chr(10))
  else:
   total=math.ceil((421.628005 if mode=='render' else 15)*fps)
   dest=R/('workflow/08-rough/visual-10fps.mp4' if mode=='render' else 'workflow/06-sample/visual-10fps.mp4')
   encode(0,total,dest)
if __name__=='__main__':main()

