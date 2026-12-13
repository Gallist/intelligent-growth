#!/usr/bin/env python3
"""Original faceless knowledge-video pilot; local user-authorized audio only.
No borrowed narration, no original reference frames, no human footage.
Each scene follows actual generated audio duration; render is resumable by scene."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, subprocess, math, hashlib
from functools import lru_cache
R=Path(__file__).resolve().parents[1]
V=R/'voice-private'
T=R/'harness-reconstruction/xiaopu-native/template'
FF=R/'harness-reconstruction/binaries/ffmpeg'
FP=R/'harness-reconstruction/binaries/ffprobe'
O=Path(__file__).parent/'out';O.mkdir(exist_ok=True)
W,H=960,540;FPS=30
INK='#282722';CREAM='#eee7d5';RED='#a3243c';GOLD='#c6a56d';DARK='#1b211e';GRAY='#867d6e'
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def lerp(a,b,q):return a+(b-a)*q
@lru_cache(maxsize=64)
def font(size,kind='cn',bold=True):
 paths={'cn':'NotoSerifSC/NotoSerifSC-VF.ttf','sans':'NotoSansSC/NotoSansSC-VF.ttf','en':'PlayfairDisplay/PlayfairDisplay-VF.ttf'}
 f=ImageFont.truetype(str(T/'public/library/fonts'/paths[kind]),size)
 if bold:
  try:f.set_variation_by_axes([750])
  except Exception:pass
 return f
@lru_cache(maxsize=256)
def glyph(s,size,color,kind):
 f=font(size,kind);l,t,r,b=f.getbbox(s);im=Image.new('RGBA',(r-l+12,b-t+12));ImageDraw.Draw(im).text((6-l,6-t),s,font=f,fill=color);return im
def text(im,s,x,y,size=24,color=INK,kind='cn',center=False,alpha=1,maxw=900):
 if alpha<=0:return
 a=glyph(s,size,color,kind)
 if a.width>maxw:a=a.resize((maxw,a.height),Image.Resampling.LANCZOS)
 if alpha<.995:a=a.copy();a.putalpha(a.getchannel('A').point(lambda v:round(v*alpha)))
 im.paste(a,(round(x-a.width/2 if center else x),round(y)),a)
def rect(im,b,fill,outline=None,r=0,width=1):
 d=ImageDraw.Draw(im);b=tuple(round(x) for x in b)
 if r:d.rounded_rectangle(b,r,fill=fill,outline=outline,width=width)
 else:d.rectangle(b,fill=fill,outline=outline,width=width)
def line(im,pts,c,w=2):
 ImageDraw.Draw(im).line([(round(x),round(y)) for x,y in pts],fill=c,width=w,joint='curve')
def arrow(im,x,y,xx,yy,c,w=2):
 line(im,[(x,y),(xx,yy)],c,w);a=math.atan2(yy-y,xx-x)
 line(im,[(xx-10*math.cos(a-.5),yy-10*math.sin(a-.5)),(xx,yy),(xx-10*math.cos(a+.5),yy-10*math.sin(a+.5))],c,w)
@lru_cache(maxsize=2)
def bg(dark=False):
 im=Image.new('RGB',(W,H));p=im.load()
 for y in range(H):
  for x in range(W):
   rad=min(1,((x-490)/690)**2+((y-240)/520)**2);grain=(((x*73+y*131+x*y)%19)-9)*.30
   base=(29,34,30) if dark else (246,243,233)
   p[x,y]=tuple(max(0,min(255,round(v-18*rad+grain))) for v in base)
 return im
def box(im,b,fill,outline='#c5bba5',r=10,shadow=True):
 x,y,xx,yy=b
 if shadow:rect(im,(x+4,y+7,xx+4,yy+7),'#b4b0a2' if fill!='#2c322c' else '#121611',r=r)
 rect(im,b,fill,outline,r,1)
def eyebrow(im,label,dark=False):
 text(im,'INTELLIGENT GROWTH  /  01',38,24,12,GOLD if dark else GRAY,'sans')
 line(im,[(38,49),(922,49)],'#55594b' if dark else '#c8c0ae',1)
 text(im,label,920,23,14,GOLD if dark else GRAY,'sans',center=False,maxw=1) if False else None
def caption(im,s,dark=False):
 # Two short semantic captions, never use the reference video's subtitle track.
 text(im,s,480,494,22,CREAM if dark else INK,'sans',center=True,maxw=872)
def bubble(im,x,y,w,h,s,q=1):
 if q<=0:return
 y+=10*(1-q);box(im,(x,y,x+w,y+h),'#f8f4e9','#cbc1ae',8)
 text(im,s,x+14,y+12,20,INK,'sans',alpha=q,maxw=w-26)
def frame(i,u,s):
 dark=i!=1;im=bg(dark).copy();eyebrow(im,'',dark)
 if i==0:
  # Distinct objects: chat transcript and a continuously running task system.
  q=ease(u/.22);text(im,'个人智能体',43,70+16*(1-q),78,CREAM,'cn',alpha=q)
  text(im,'PERSONAL AGENT',48,161,30,GOLD,'en',alpha=q)
  q=ease((u-.15)/.18)
  for j,(x,title,detail) in enumerate([(45,'聊天机器人','回答问题'),(510,'个人智能体','推进任务')]):
   z=ease((u-.18-j*.13)/.22)
   if z<=0:continue
   y=226+24*(1-z);box(im,(x,y,x+403,y+217),'#2c322c','#686653',12)
   text(im,title,x+22,y+15,29,CREAM,'cn',alpha=z);text(im,detail,x+22,y+53,21,GOLD,'sans',alpha=z)
   if j==0:
    for k in range(2):
     yy=y+98+k*49;ww=234 if k==0 else 282
     rect(im,(x+24+26*k,yy,x+24+26*k+ww,yy+36),'#4c554a',r=9)
     line(im,[(x+41+26*k,yy+18),(x+24+26*k+ww-22,yy+18)],'#c2c2ae',2)
   else:
    cx,cy=x+207,y+149;d=ImageDraw.Draw(im)
    d.ellipse((cx-109,cy-49,cx+109,cy+49),outline='#ad9060',width=2)
    rect(im,(cx-45,cy-22,cx+45,cy+22),'#d5bb83',r=8)
    text(im,'目标',cx,cy-17,25,INK,'cn',center=True)
    for k in range(3):
     a=u*5+k*math.tau/3;px=cx+109*math.cos(a);py=cy+49*math.sin(a)
     d.ellipse((px-4,py-4,px+4,py+4),fill='#e6ce94')
  caption(im,'个人智能体和聊天机器人，究竟有什么区别？',True)
 elif i==1:
  text(im,'回答问题',40,71,54,INK,'cn')
  text(im,'ANSWER',44,137,24,GRAY,'en')
  q=ease(u/.19);bubble(im,44,205,228,53,'用户提出问题',q)
  q2=ease((u-.10)/.17);arrow(im,157,264,157,264+26*q2,GRAY)
  bubble(im,44,300,228,60,'模型给出答案',q2)
  text(im,'一次交互',157,389,20,GRAY,'sans',center=True,alpha=q2)
  line(im,[(323,85),(323,456)],'#c1b8a3')
  q=ease((u-.20)/.18);text(im,'持续推进任务',365,71,53,RED,'cn',alpha=q)
  text(im,'EXECUTE',369,137,24,'#927755','en',alpha=q)
  # Objective -> tool actions -> verification -> next step, shown as semantic states.
  cx,cy=650,311
  q=ease((u-.27)/.2)
  if q>0:
   d=ImageDraw.Draw(im);d.ellipse((390,203,910,430),outline='#b5a47b',width=2)
   box(im,(565,266,735,346),'#e5d2a5','#b5a175',9)
   text(im,'目标',650,281,43,INK,'cn',center=True)
   nodes=[('调用工具',650,182,.32),('执行动作',844,293,.47),('检查结果',650,425,.62),('继续推进',456,293,.76)]
   for k,(name,x,y,start) in enumerate(nodes):
    z=ease((u-start)/.14)
    if z<=0:continue
    box(im,(x-72,y-20,x+72,y+24),'#faf5e8','#b7ab91',7)
    text(im,name,x,y-14,21,RED if k==3 else INK,'sans',center=True,alpha=z)
   for k in range(3):
    a=(u-.27)*8+k*math.tau/3
    if u>.32:
     x=cx+260*math.cos(a);y=cy+113*math.sin(a);d.ellipse((x-4,y-4,x+4,y+4),fill=RED)
  caption(im,'通常回答问题' if u<.24 else '围绕目标，调用工具，持续推进任务')
 else:
  q=ease(u/.2);text(im,'关键不是',43,76,53,CREAM,'cn',alpha=q)
  text(im,'对话有多聪明',44,149,61,CREAM,'cn',alpha=q)
  line(im,[(50,240),(50+396*ease((u-.12)/.22),240)],'#a08a61',2)
  q=ease((u-.28)/.25)
  if q>0:
   box(im,(44,281,552,422),'#2c322c','#6b6854',10)
   text(im,'能不能把事情',61,295,42,CREAM,'cn',alpha=q)
   text(im,'做完',60,350,71,GOLD,'cn',alpha=q)
  for j,(label,start) in enumerate([('目标明确',.28),('动作完成',.46),('结果验收',.64)]):
   z=ease((u-start)/.14);x=628;y=125+j*102
   if z<=0:continue
   box(im,(x,y,x+285,y+73),'#2c322c','#67664e',9)
   d=ImageDraw.Draw(im);d.ellipse((x+18,y+18,x+53,y+53),outline=GOLD,width=2)
   if z>.3:line(im,[(x+26,y+36),(x+34,y+44),(x+46,y+28)],GOLD,3)
   text(im,label,x+69,y+20,27,CREAM,'sans',alpha=z)
  caption(im,'关键不是对话有多聪明，而是能不能把事情做完。',True)
 return im
def run(a):subprocess.run([str(x) for x in a],check=True)
def main():
 m=json.loads((V/'pilot-voice-manifest.json').read_text());assert len(m)==3
 counts=[];sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 for i,part in enumerate(m):
  p=V/part['file'];n=math.ceil(part['seconds']*FPS)+9;counts.append(n)
  path=O/f'shot-{i+1}.mp4';cp=O/f'shot-{i+1}.json'
  key=dict(script=sha,voice=hashlib.sha256(p.read_bytes()).hexdigest(),frames=n)
  if not(path.exists() and cp.exists() and json.loads(cp.read_text())==key):
   proc=subprocess.Popen([str(FF),'-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size','960x540','-framerate','30','-i','-','-i',str(p),'-map','0:v:0','-map','1:a:0','-af','apad','-t',str(n/30),'-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-ar','24000','-b:a','128k','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
   for f in range(n):proc.stdin.write(frame(i,min(1,f/max(1,n-10)),part['text']).tobytes())
   proc.stdin.close();assert proc.wait()==0
   run([FF,'-v','error','-threads','2','-i',path,'-f','null','-']);cp.write_text(json.dumps(key))
  frame(i,.84,part['text']).save(O/f'shot-{i+1}.png')
  print('SHOT',i+1,n,flush=True)
 (O/'concat.txt').write_text(''.join(f"file 'shot-{i+1}.mp4'\n" for i in range(3)))
 out=O/'personal-agent-faceless-pilot.mp4'
 run([FF,'-y','-v','error','-f','concat','-safe','0','-i',O/'concat.txt','-c','copy','-movflags','+faststart',out])
 run([FF,'-v','error','-threads','2','-i',out,'-f','null','-'])
 j=json.loads(subprocess.check_output([str(FP),'-v','error','-show_entries','stream=codec_name,nb_frames,width,height,sample_rate:format=duration','-of','json',str(out)]))
 j.update(faceless=True,original_script=True,reference_audio_uploaded=False,identity_and_audio_quality='candidate, requires user listening',source_model='Qwen3-TTS 0.6B Base 8bit via MLX',shots=3)
 (O/'qa.json').write_text(json.dumps(j,ensure_ascii=False,indent=2));print(json.dumps(j,ensure_ascii=False),flush=True)
if __name__=='__main__':main()

