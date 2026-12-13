#!/usr/bin/env python3
"""Shared native visual implementation; editorial plans retain their authorship."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess,math,argparse,hashlib
ROOT=Path(__file__).resolve().parents[2]
FF='$HOME/Downloads/ai视频/runtime/bin/ffmpeg'
FONT='/System/Library/Fonts/Hiragino Sans GB.ttc'
W,H,FPS=720,1280,30
SOURCE=json.loads((ROOT/'source/source-timeline.json').read_text())['source_path']
CAPS=json.loads((ROOT/'source/source-timeline.json').read_text())['segments']
C={'orange':'#fb894c','green':'#7adfa4','blue':'#8bb2fd','white':'#f4f4f5','muted':'#a2a4ac'}
def font(n,b=False):return ImageFont.truetype(FONT,n,index=2 if b else 0)
def tx(im,xy,s,n=36,c='white',anchor=None,b=False):
 d=ImageDraw.Draw(im);d.text((xy[0]+1,xy[1]+2),s,font=font(n,b),fill='#171719',anchor=anchor);d.text(xy,s,font=font(n,b),fill=c,anchor=anchor)
def gradient():
 im=Image.new('RGB',(W,H));p=im.load()
 for y in range(H):
  for x in range(W):
   a=math.exp(-(((x-220)/320)**2+((y-440)/290)**2));b=math.exp(-(((x-520)/400)**2+((y-810)/400)**2));p[x,y]=(int(9+25*a+4*b),int(9+13*a+8*b),int(11+14*a+16*b))
 return im
BASE=gradient()
def arrow(d,a,b,c='#7f858e'):
 d.line((a,b),fill=c,width=2);ang=math.atan2(b[1]-a[1],b[0]-a[0]);d.line((b[0]-9*math.cos(ang-.5),b[1]-9*math.sin(ang-.5),*b,b[0]-9*math.cos(ang+.5),b[1]-9*math.sin(ang+.5)),fill=c,width=2)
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
def crop_x(t):
 keys=[(0,330),(6,300),(9,280),(12,300),(18,330),(25,330),(33,330),(40,300),(45,280),(54,280),(60,300),(66,330),(74,370),(81.5,400)]
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if a<=t<=b:return x+(y-x)*(t-a)/(b-a)
 return keys[-1][1]
def caption(t):
 return next((c['text'] for c in CAPS if c['start']<=t<c['end']),'')
def draw(frame,seg,t,rel):
 kind=seg.get('visual_kind','talking_head');sub=caption(t)
 if kind=='talking_head':
  x=crop_x(t)/2;im=frame.crop((x,325,x+332,915)).resize((W,H),Image.Resampling.LANCZOS)
  if rel<seg.get('headline_duration',3):
   overlay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(overlay)
   for y in range(400):d.line((0,y,W,y),fill=(0,0,0,int(110*(1-y/400))))
   im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB')
   if seg.get('chapter'):tx(im,(74,178),seg['chapter'],22,C['orange'])
   title=seg.get('headline','');size=min(60,int(570/max(len(title),1)))
   tx(im,(74,222),title,size,C['white'],b=True)
   if seg.get('support'):tx(im,(78,308),seg['support'],32,C['white'])
 else:
  im=BASE.copy();title=seg.get('headline','');tx(im,(78,178),title,min(44,int(360/max(len(title),1))),C['white'],b=True)
  # PIP and source audio share exactly the same source time.
  f=frame.crop((170,380,520,730)).resize((188,188),Image.Resampling.LANCZOS);m=Image.new('L',(188,188));ImageDraw.Draw(m).ellipse((1,1,186,186),fill=255);im.paste(f,(455,140),m);ImageDraw.Draw(im).ellipse((455,140,643,328),outline='#d7d3ca',width=3)
  labels=seg.get('visual_labels',[]);times=seg.get('label_times',[i for i in range(len(labels))]);count=sum(rel>=float(v) for v in times)
  d=ImageDraw.Draw(im)
  if kind in ('steps','professional','contrast') or (kind=='chain' and any('数学' in v or '工程师' in v for v in labels)):
   xs=[180,360,540];ics=['math','building','rules'];cols=['blue','orange','green']
   for i,label in enumerate(labels[:min(count,3)]):
    x=xs[i];col=C[cols[i]];d.rounded_rectangle((x-81,400,x+81,655),radius=22,outline=col,width=3,fill='#13161b');icon(d,ics[i] if any(v in label for v in ('数学','大厂','工程','算法')) else 'product',x,500,col);tx(im,(x,595),label,min(31,int(145/max(len(label),1))),col,'mm',True)
    if i:arrow(d,(xs[i-1]+83,520),(x-83,520))
   if count>=4 and len(labels)>=4:
    d.line((540,657,540,700,360,700),fill=C['green'],width=2);arrow(d,(360,700),(360,726),C['green']);d.rounded_rectangle((245,730,475,822),radius=25,fill='#31201c',outline=C['orange'],width=3);tx(im,(360,776),labels[3],32,C['orange'],'mm',True)
  elif kind in ('chain','pearls'):
   pts=[(125,480),(280,566),(440,566),(595,480)]
   for i,label in enumerate(labels[:min(count,4)]):
    x,y=pts[i]
    if i: d.line((pts[i-1],pts[i]),fill=C['orange'],width=3)
    d.ellipse((x-24,y-24,x+24,y+24),fill='#e7e0d3',outline='#b6a284',width=2);d.ellipse((x-12,y-14,x+1,y-1),fill='#fffefa');tx(im,(x,y+63),label,30,C['muted'],'mm')
 if sub:tx(im,(360,882),sub,min(36,int(650/max(len(sub),1))),C['white'],'mm')
 return im

def run(plan_path,out):
 plan=json.loads(Path(plan_path).read_text());out=Path(out).resolve();out.parent.mkdir(parents=True,exist_ok=True);work=out.parent/(out.stem+'-native-work');work.mkdir(exist_ok=False)
 parts=[];offset=0;clock=[]
 for k,seg in enumerate(plan['segments']):
  start,end=seg['source_start'],seg['source_end'];n=round((end-start)*FPS);dur=n/FPS;part=work/f'part-{k:03}.mp4';raw=work/f'silent-{k:03}.mp4'
  dec=subprocess.Popen([FF,'-v','error','-threads','2','-ss',str(start),'-i',SOURCE,'-vf',f'fps={FPS},scale=720:1280,tpad=stop_mode=clone:stop_duration=0.1','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','pipe:1'],stdout=subprocess.PIPE)
  enc=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','pipe:0','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p',str(raw)],stdin=subprocess.PIPE)
  count=0
  try:
   for j in range(n):
    data=dec.stdout.read(W*H*3)
    if len(data)!=W*H*3:raise RuntimeError(f'Short source frame {k}/{j}')
    im=draw(Image.frombytes('RGB',(W,H),data),seg,start+j/FPS,j/FPS);enc.stdin.write(im.tobytes());count+=1
   enc.stdin.close();assert enc.wait()==0;assert dec.wait()==0
  finally:
   if enc.poll() is None:enc.terminate()
   if dec.poll() is None:dec.terminate()
  subprocess.run([FF,'-v','error','-y','-i',str(raw),'-ss',str(start),'-i',SOURCE,'-t',str(dur),'-map','0:v','-map','1:a:0','-c:v','copy','-af','aresample=48000,alimiter=limit=0.89:level=false','-c:a','aac','-b:a','192k',str(part)],check=True)
  parts.append(part);clock.append(dict(output_start=offset,output_end=offset+dur,source_start=start,source_end=end,frames=count));offset+=dur;print(f'segment {k} ready',flush=True)
 concat=work/'concat.txt';concat.write_text(''.join(f"file '{p}'\n" for p in parts));temp=work/'finished.mp4'
 subprocess.run([FF,'-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(temp)],check=True)
 subprocess.run([FF,'-v','error','-i',str(temp),'-f','null','-'],check=True);temp.replace(out)
 (work/'clock.json').write_text(json.dumps(clock,ensure_ascii=False,indent=2));(work/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));(work/'renderer.sha256').write_text(hashlib.sha256(Path(__file__).read_bytes()).hexdigest());print(out,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('plan');p.add_argument('output');a=p.parse_args();run(a.plan,a.output)
