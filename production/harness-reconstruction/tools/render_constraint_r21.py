#!/usr/bin/env python3
"""R21 independent faceless constraint-scene study. Source audio is for
internal comparison only; never used in the creator's original videos."""
from pathlib import Path
import importlib.util,json,subprocess,math
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("r20",here/"render_r20_targeted.py")
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
v=m.v; a,b=3973,4098
o=v.T/'out/modules/R21-constraint';o.mkdir(parents=True,exist_ok=True)
def frame(f):
 t=f/30;u=t-a/30
 im=v.bg(True).copy();v.badge(im,"Codex · 默认限制机制示意",dark=True)
 v.text(im,"约束",35,53,80,v.WHITE,"cn",True,.82)
 v.text(im,"constraint",42,144,28,"#be9d6c","en",True)
 q=v.ease((u-.12)/.5)
 if q>0:
  # Scope: the workspace is a bounded box, files within it can be changed.
  v.rect(im,(360,92,927,422),"#292e28","#797d6b",shadow=True)
  v.text(im,"工作区 / workspace",383,108,25,"#dfd6bd","sans",True)
  d=ImageDraw.Draw(im)
  for j,n in enumerate(["src/","docs/","tests/"]):
   y=166+j*66;z=v.ease((u-.22-j*.12)/.33)
   if z>0:
    v.rect(im,(393,y,631,y+50),"#4a5344","#81896f")
    v.text(im,n,413,y+11,24,"#ece6d3","mono",False,alpha=z)
  v.rect(im,(667,158,905,357),"#20241f","#a67454")
  v.text(im,"工作区之外",686,176,25,"#d4b8a0","cn",True)
  z=v.ease((u-.92)/.65)
  v.arrow(im,628,267,628+74*z,267,"#d98995",3)
  if u>1.23:
   d.line((684,248,708,286),fill="#cb5265",width=5);d.line((708,248,684,286),fill="#cb5265",width=5)
   v.text(im,"禁止写入",786,300,27,"#e9a0ab","cn",True,center=True)
 v.reveal(im,"只允许改",36,226,38,u,.25,color=v.WHITE)
 v.reveal(im,"项目文件夹",36,286,50,u,.62,color="#dbc290")
 if u>=2.16:
  z=v.ease((u-2.16)/.45)
  # Network is a second boundary, not another unrelated illustration.
  v.rect(im,(360,92,927,422),"#292e28","#797d6b",shadow=True)
  v.text(im,"网络访问 / network",382,108,25,"#dfd6bd","sans",True)
  d=ImageDraw.Draw(im);cx,cy=783,260;r=65
  d.ellipse((cx-r,cy-r,cx+r,cy+r),outline="#abb59c",width=2)
  d.ellipse((cx-25,cy-r,cx+25,cy+r),outline="#abb59c",width=2)
  d.line((cx-r,cy,cx+r,cy),fill="#abb59c",width=2)
  d.arc((cx-r,cy-32,cx+r,cy+32),0,360,fill="#abb59c",width=1)
  v.rect(im,(391,207,555,310),"#495445","#89947c")
  v.text(im,"Codex",473,237,38,v.WHITE,"en",True,center=True)
  v.arrow(im,555,259,555+147*z,259,"#d8b475",3)
  if u>2.65:
   d.line((624,241,651,278),fill="#d86275",width=5);d.line((651,241,624,278),fill="#d86275",width=5)
  v.reveal(im,"而且，不联网",36,375,45,u,2.82,color="#e58a98")
  v.text(im,"访问受限",783,344,28,"#e6b4b5","cn",True,center=True)
 v.note(im,"具体限制取决于沙箱及审批配置",y=468,dark=True)
 v.caption(im,f);return im
out=o/'visual.mp4'
with (o/'render.log').open('w') as lg:
 p=subprocess.Popen([str(v.FF),'-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size','960x540','-framerate','30','-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-video_track_timescale','15360',str(out)],stdin=subprocess.PIPE,stderr=lg)
 for f in range(a,b):p.stdin.write(frame(f).tobytes())
 p.stdin.close();assert p.wait()==0
qa=v.qa(out,b-a,o/'qa.log')
v.run([v.FF,'-y','-v','error','-i',out,'-ss',str(a/30),'-i',v.ORIG,'-map','0:v:0','-map','1:a:0','-t',str((b-a)/30),'-c:v','copy','-c:a','aac','-b:a','160k',o/'R21-study.mp4'])
sheet=Image.new('RGB',(960,720),'#1b1b1b')
for i,f in enumerate([a+18,a+54,a+105]):
 frame(f).thumbnail((320,180))
 im=frame(f);im.thumbnail((480,270));sheet.paste(im,((i%2)*480,(i//2)*270))
sheet.save(o/'states.jpg',quality=93)
qa.update(status='faceless visual study; internal reference audio only',source_frame_start=a,source_frame_end=b,original_author_voice_for_comparison_only=True)
v.savej(o/'checkpoint.json',qa);print(json.dumps(qa,ensure_ascii=False))

