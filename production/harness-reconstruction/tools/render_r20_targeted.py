#!/usr/bin/env python3
"""R20 source-and-art candidate. NOT rendered or visually accepted at commit time.
Requires local original.mp4, verified R18 full review and Xiaopu assets.
Run: .workflow-venv/bin/python tools/render_r19_targeted.py
Never overwrites R18. Output is a private local study candidate.
"""
import hashlib,importlib.util,json,math,re,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("r18_renderer",HERE/"render_all_modules_r18.py")
v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
R,T,P,FF,FP,ORIG=v.R,v.T,v.P,v.FF,v.FP,v.ORIG
OUT=T/"out/full-review-r20";BASE=T/"out/full-review-r19/harness-full-review-r19.mp4"
N=12647
# Frame-exact windows cover 11 whole-film R18 freeze events. Windows include
# their surrounding spoken phrases, rather than arbitrarily adding motion.
WINDOWS=[
 (1466,1759,"P01-harness-metaphor"),
 (2292,2439,"P02-model-adaptation"),
 (2439,2673,"P03-select-model"),
 (3973,4098,"P07-default-policy"),
 (10660,10847,"P09-portable-assets")
]
REPORTED=[50.1333,81.3,133.467,356.767]
assert all(a<b and 0<=a<b<=N for a,b,_ in WINDOWS)
assert all(x[1]<=y[0] for x,y in zip(WINDOWS,WINDOWS[1:]))
assert all(any(a<=round(t*30)<b for a,b,_ in WINDOWS) for t in REPORTED)
# Only high-confidence spelling/ASR errors, not invented narration.
CORRECTIONS={
 "马在能跑 没有缰绳和挽具":"马再能跑，没有缰绳和挽具",
 "码和码句就能分开选":"马和马具就能分开选",
 "现在120多号":"现在120多行",
 "叫Py":"叫 Pi",
 "提示家工具说明":"提示词加工具说明",
 "一共不到1000套坑":"一共不到1000 token",
 "暂下的Skill":"攒下的 Skill",
 "自己劈漆没卷":"自己批自己的卷",
 "我有一条视频被平台判过为规":"我有一条视频被平台判过违规",
}
for cue in v.C:
 if cue["text"] in CORRECTIONS:cue["text"]=CORRECTIONS[cue["text"]]
def ease(t,a,d=.45):return v.ease((t-a)/d)
def txt(im,s,x,y,size=32,color=v.INK,kind="cn",maxw=None):
 v.text(im,s,x,y,size,color,kind,True,.85,maxw=maxw)
def reveal(im,s,x,y,size,t,a,color=v.INK,kind="cn",dur=.45):
 v.reveal(im,s,x,y,size,t,a,dur=dur,color=color,kind=kind)
def label(im,s,x,y,w,h,t,a,selected=False):
 q=ease(t,a,.4)
 if q<=0:return
 y+=12*(1-q)
 v.rect(im,(x,y,x+w,y+h),"#d8c49c" if selected else "#f5eedc","#9f8b66",shadow=True)
 v.text(im,s,x+w/2,y+9,27,v.INK,"cn",True,.82,alpha=q,center=True,maxw=w-12)
def make_frame(f,kind):
 t=f/30
 # P01: retain metaphor, but no pretend horse footage or fabricated original evidence.
 if kind.startswith("P01"):
  u=t-1466/30
  # CC0 photo by Wilfredor, cropped and graded. Slow push-in follows the bridle
  # explanation; foreground is a paper title, not borrowed benchmark footage.
  pic=Image.open(P/"key-r20/horse-bridle.jpg").convert("RGB")
  q=ease(t,48.8667,8.5)
  pic=v.ImageOps.fit(pic,(960,540),method=Image.Resampling.LANCZOS,centering=(.45,.44))
  zoom=1+.075*q;ww,hh=round(960*zoom),round(540*zoom)
  pic=pic.resize((ww,hh),Image.Resampling.LANCZOS)
  pic=pic.crop(((ww-960)//2,(hh-540)//2,(ww-960)//2+960,(hh-540)//2+540))
  # Darken left for legibility; preserve leather and metal detail to the right.
  mask=Image.new("L",(960,540));dr=ImageDraw.Draw(mask)
  for x in range(960):dr.line((x,0,x,540),fill=int(178-120*x/959))
  im=Image.composite(Image.new("RGB",(960,540),"#10100f"),pic,mask)
  if t<54.32:
   reveal(im,"马具",40,53,110,t,48.8667,v.WHITE,dur=.6)
   v.text(im,"Harness",45,176,58,"#d1ae76","en",True)
   reveal(im,"缰绳与挽具",40,260,48,t,50.76,v.WHITE)
   reveal(im,"把力气传到车上",40,344,46,t,52.72,"#e0c48f")
   q=ease(t,50.76,1.2);v.line(im,[(255,319),(255+195*q,319),(470,255)],"#cfb478",2)
  else:
   v.text(im,"驾驭工程",40,63,86,v.WHITE,"cn",True,.75)
   q=ease(t,55.55,.65)
   if q>0:
    y=185+18*(1-q);v.rect(im,(41,y,495,y+115),"#f3ebd8","#c4ad7e",shadow=True)
    v.text(im,"Harness",268,y+10,78,v.RED,"en",True,.9,alpha=q,center=True)
   reveal(im,"大家平时还是直接说",42,333,36,t,56.16,v.WHITE)
  v.note(im,"马具照片：Wilfredor / Wikimedia Commons · CC0",dark=True)
 elif kind.startswith("P02"):
  u=t-76.4;im=v.bg(True).copy()
  shot=Image.open(P/"key-r20/deepseek-official.png").convert("RGB")
  # Verified screenshot contains actual article starting at y=866.
  crop=shot.crop((300,868,1151,1000))
  if t<78.16:
   v.text(im,"8",35,53,175,v.WHITE,"en",True)
   v.text(im,"月",195,181,55,v.WHITE,"cn",True)
   v.text(im,"August",39,253,56,"#b78961","en",True)
   v.rect(im,(360,79,921,432),"#f5f1e9","#b9a889",shadow=True)
   v.text(im,"DeepSeek API 文档",380,99,25,v.INK,"sans",True)
   v.text(im,"DeepSeek-V4-Pro 正式版上线",380,147,29,v.INK,"sans",True,maxw=518)
   v.text(im,"2026 / 08 / 13",382,192,24,"#766b58","en",True)
   im.paste(crop.resize((523,81),Image.Resampling.LANCZOS),(378,245))
   v.note(im,"官方公告节选；标题与日期重排",dark=True)
  else:
   q=ease(t,78.16,.7);scale=.85+.22*q
   w=round(865*scale);h=round(w*132/851)
   x=(960-w)//2;y=180
   v.rect(im,(x-5,y-6,x+w+5,y+h+7),"#f7f3e8","#b9a889",shadow=True)
   im.paste(crop.resize((w,h),Image.Resampling.LANCZOS),(x,y))
   # Actual line from official HTML, retyped as a separately labeled excerpt.
   z=ease(t,79.48,.65)
   if z>0:
    v.rect(im,(90,328,90+780*z,384),"#e8d49d")
    v.text(im,"并针对性适配 Codex",105,334,47,v.RED,"sans",True,alpha=z)
   reveal(im,"针对 Codex 做了适配",36,51,60,t,79.48,v.WHITE)
   v.note(im,"DeepSeek 官方公告 · 2026-08-13 · 原文节选",dark=True)
 elif kind.startswith("P03"):
  im=v.bg(True).copy()
  q=ease(t,81.3,.65)
  v.text(im,"TRAE",53,94+26*(1-q),113,v.WHITE,"en",True,alpha=q)
  reveal(im,"反过来也行",55,235,58,t,81.44,v.WHITE)
  reveal(im,"同一个编程工具",54,319,47,t,82.4,v.WHITE)
  v.rect(im,(489,95,922,423),"#252823","#67695c",shadow=True)
  v.text(im,"模型",512,112,23,"#bbbeb1","sans",False)
  names=["Doubao-Seed-2.0-Code","GLM-5","MiniMax-M2.5","Kimi-K2.5"]
  for i,name in enumerate(names):
   q=ease(t,83.56+i*.69,.5)
   if q<=0:continue
   y=155+i*62
   v.rect(im,(505,y,906,y+52),"#22845e" if i==3 and t>=87 else "#30352e","#5e6555")
   v.text(im,name,523,y+12,28,v.WHITE,"sans",True,alpha=q,maxw=373)
  q=ease(t,84.68,.55)
  if q>0:
   v.rect(im,(43,186,349,314),"#171913")
   v.text(im,"×4",56,184,127,"#d58235","en",True,alpha=q)
  reveal(im,"选模型，看合不合适",37,449,45,t,87.0,"#d9b777")
  v.note(im,"原片模型列表转绘 · 非当前可用列表",dark=True)
 elif kind.startswith("P04"):
  im=v.bg(t<91.2).copy()
  if t<91.2:
   v.prop(im,"cpu-chip",704,294,385,290)
   reveal(im,"同一个模型",35,102,68,t,89.1,v.WHITE)
   reveal(im,"换个 Harness",35,234,81,t,89.55,"#c74454")
  else:
   v.title(im,"同一个模型，换一个 Harness","原片榜单数据转绘",size=48)
   v.prop(im,"cpu-chip",128,281,170,146)
   v.arrow(im,216,280,319,181,"#8c795d");v.arrow(im,216,280,319,340,"#8c795d")
   label(im,"Harness A",325,149,218,65,t,91.2)
   label(im,"Harness B",325,308,218,65,t,92.8,True)
   for y,val,start,color in [(164,13.9,92.8,"#b9a987"),(323,29.8,94.36,v.RED)]:
    q=ease(t,start,.75)
    if q>0:
     v.rect(im,(573,y,573+val*9*q,y+40),color)
     v.text(im,f"{val:.1f}%",578,y-40,37,color,"en",True,alpha=q)
   q=ease(t,94.36,.7)
   v.text(im,"2.1×",765,44,107,v.RED,"en",True,alpha=q,center=True)
   v.note(im,"13.9% 与 29.8% 为原片数值；具体评测来源待核验")
 elif kind.startswith("P05"):
  im=v.bg(False).copy()
  v.title(im,"工具","tools",size=99)
  cx,cy=555,300;rx,ry=278,157
  d=ImageDraw.Draw(im)
  d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline="#635c50",width=2)
  for i in range(3):
   a=t*.85+i*math.tau/3
   x=cx+rx*math.cos(a);y=cy+ry*math.sin(a)
   v.arrow(im,x-10*math.sin(a),y+6*math.cos(a),x,y,"#6b5e4a",2)
  v.prop(im,"car-engine",cx,cy-84,225,172)
  tools=[("跑命令",115.76,0),("改文件",116.4,1),("列计划",117.1,2),("看图",117.65,3),("上网",118.2,4)]
  for name,start,i in tools:
   a=-.15+i*math.tau/5
   x=cx+rx*math.cos(a);y=cy+ry*math.sin(a)
   q=ease(t,start,.5)
   if q>0:
    label(im,name,x-64,y-22,128,46,t,start)
  reveal(im,"光有这两样，它能动手了",36,455,39,t,119.84,v.RED)
 elif kind.startswith("P06"):
  im=v.bg(False).copy()
  v.title(im,"约束","constraint",size=106)
  cx,cy=640,279;rx,ry=246,173;rx2,ry2=143,99
  d=ImageDraw.Draw(im)
  q=ease(t,130.333,.9)
  if q>0:
   a0=math.radians(47);a1=a0+math.radians(86)*q
   pts=[(cx+rx*math.cos(a0+(a1-a0)*j/24),cy+ry*math.sin(a0+(a1-a0)*j/24)) for j in range(25)]
   pts += [(cx+rx2*math.cos(a0+(a1-a0)*j/24),cy+ry2*math.sin(a0+(a1-a0)*j/24)) for j in range(24,-1,-1)]
   d.polygon(pts,fill="#d5bd83",outline="#8f7954")
  d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline="#60574a",width=2)
  d.ellipse((cx-rx2,cy-ry2,cx+rx2,cy+ry2),outline="#60574a",width=2)
  for ang in [47,133,227,313]:
   a=math.radians(ang);v.line(im,[(cx+rx2*math.cos(a),cy+ry2*math.sin(a)),(cx+rx*math.cos(a),cy+ry*math.sin(a))],"#9b8d73",1)
  v.prop(im,"car-engine",cx,cy-48,162,141)
  for i,n in enumerate(["跑命令","改文件","列计划","看图","上网"]):
   a=i*math.tau/5
   x=cx+rx2*math.cos(a);y=cy+ry2*math.sin(a)
   label(im,n,x-37,y-14,74,32,t,0)
  for n,x,y in [("告知",908,272),("验证",640,73),("纠正",373,272),("约束",640,470)]:
   v.text(im,n,x,y,25,v.RED if n=="约束" else v.MUTED,"cn",True,.85,center=True)
  reveal(im,"它不能干什么？",37,237,54,t,130.333,v.RED)
 elif kind.startswith("P07"):
  im=v.bg(True).copy()
  v.badge(im,"Codex · 默认限制示意",dark=True)
  u=t-3973/30
  # Staged terminal: highlight exactly the active line and then network policy.
  v.terminal(im,28,145,904,194,["$ write ../outside-project.txt","permission denied: outside workspace","network access: disabled"],u+.35,highlight=0 if t<133.1 else 1 if t<135.6 else 2)
  reveal(im,"只改项目文件夹里的东西",35,369,49,t,132.5,v.WHITE)
  q=ease(t,133.25,1.45)
  v.line(im,[(35,432),(35+395*q,432)],"#df7b86",4)
  if t>=134.3:
   q=ease(t,134.3,1.05)
   v.rect(im,(735,302,899,329),"#583039")
   v.text(im,"禁止越界",750,304,18,"#f2bdc5","sans",True,alpha=q)
  reveal(im,"而且，不联网",35,451,43,t,135.6,"#df7b86")
 elif kind.startswith("P08"):
  # Same scale on both graphs. Source numbers transcribed from original
  # comparison frame; benchmark identity and evaluation conditions unverified.
  im=v.bg(False).copy();v.title(im,"也别把它神化","",size=56)
  for i,(name,vals,start) in enumerate([("老题", [74.4,79.2],350.12),("长任务",[13.9,29.8],353.32)]):
   x=46+i*477
   txt(im,name,x,134,34)
   for y in [0,25,50,75,100]:
    yy=425-y*2.6;v.line(im,[(x+39,yy),(x+408,yy)],"#d6ceba",1)
    v.text(im,str(y),x,yy-10,13,v.MUTED,"sans",False)
   for j,value in enumerate(vals):
    q=ease(t,start+j*.22,.8)
    if q<=0:continue
    h=value*2.6*q;xx=x+85+j*159
    v.rect(im,(xx,425-h,xx+105,425),"#c9b98d" if j==0 else "#a47c42")
    v.text(im,f"{value:.1f}%",xx+52,388-h,30,v.INK,"en",True,center=True)
   q=ease(t,start+.85,.8)
   if q>0:
    gap=vals[1]-vals[0]
    v.text(im,f"+{gap:.1f} 个百分点",x+226,447,24,v.RED,"sans",True,alpha=q,center=True)
  v.note(im,"原片数值转绘；具体评测来源待核验",y=475)
 elif kind.startswith("P09"):
  im=v.bg(False).copy()
  v.title(im,"规则和 Skill 可以跟着你走","portable assets",size=45)
  # Keep the same two systems, but stage source file, rules, transfer, and arrival.
  v.ring(im,t,208,277,119,96,thin=.25)
  v.ring(im,t,753,277,119,96,thin=.25)
  v.paper(im,355,185,250,177,"规则 + Skill",["AGENTS.md","Skills/","检查规范"],(t-355.56)*.43)
  v.text(im,"Claude Code",208,421,37,v.INK,"en",True,center=True)
  v.text(im,"Codex",753,421,37,v.INK,"en",True,center=True)
  q=ease(t,356.15,1.3)
  v.arrow(im,355,370,355-75*q,370+16*q,v.RED,2)
  q=ease(t,357.48,1.64)
  if q>0:
   v.arrow(im,605,370,605+78*q,370+16*q,v.RED,2)
   x=480+203*q;y=373+13*q
   v.rect(im,(x-22,y-22,x+22,y+22),"#f8edd4",v.RED,shadow=True)
   for j in range(3):v.line(im,[(x-13,y-9+j*9),(x+13,y-9+j*9)],"#9d8560")
  reveal(im,"换一个工具照样能用",35,470,29,t,358.12,v.RED)
  z=ease(t,359.52,.6)
  if z>0:
   v.rect(im,(666,130,916,164),"#e2d2a6")
   v.text(im,"工具会换，资产留下",682,135,23,v.RED,"cn",True,alpha=z,maxw=220)
 else:raise ValueError(kind)
 v.caption(im,f)
 return im

def render_window(a,b,kind,path):
 with (path.parent/"render.log").open("w") as log:
  proc=subprocess.Popen([str(FF),"-y","-v","error","-f","rawvideo","-pixel_format","rgb24","-video_size",f"{v.W}x{v.H}","-framerate","30","-i","-","-an","-c:v","libx264","-threads","2","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-video_track_timescale","15360",str(path)],stdin=subprocess.PIPE,stderr=log)
  try:
   for f in range(a,b):proc.stdin.write(make_frame(f,kind).tobytes())
  finally:proc.stdin.close()
  if proc.wait():raise RuntimeError(kind+" render failed")

def main():
 assert BASE.is_file() and ORIG.is_file(),"restore original and R19 media first"
 assert v.valid(BASE,N),"R19 baseline invalid"
 expected=json.loads((BASE.parent/"qa-summary.json").read_text())["sha256"]
 assert v.sha(BASE)==expected,"baseline hash mismatch"
 OUT.mkdir(parents=True,exist_ok=True);seg=OUT/"segments";seg.mkdir(exist_ok=True)
 # Each patch first writes original/reference states for human side-by-side QA.
 patches=[];source_hash=v.sha(Path(__file__));base_hash=v.sha(BASE)
 for a,b,kind in WINDOWS:
  d=OUT/kind;d.mkdir(exist_ok=True);file=d/"visual.mp4";cp=d/"checkpoint.json"
  prev=json.loads(cp.read_text()) if cp.is_file() else {}
  if not (file.is_file() and prev.get("source_sha256")==source_hash and prev.get("base_sha256")==base_hash and v.valid(file,b-a) and prev.get("sha256")==v.sha(file)):
   temp=d/"rendering.mp4";render_window(a,b,kind,temp)
   r=v.qa(temp,b-a,d/"qa.log");temp.replace(file)
   r.update(a=a,b=b,kind=kind,source_sha256=source_hash,base_sha256=base_hash,status="rendered-needs-visual-review")
   v.savej(cp,r)
  else:r=prev
  sheet=Image.new("RGB",(960,400),"#171717");draw=ImageDraw.Draw(sheet)
  for i,q in enumerate([.1,.5,.9]):
   for row,src,start in [(0,ORIG,a),(1,file,0)]:
    still=d/f"compare-{row}-{i}.jpg"
    v.run([FF,"-y","-v","error","-ss",f"{(start+(b-a)*q)/30:.6f}","-i",src,"-frames:v","1","-vf","scale=320:180",still])
    sheet.paste(Image.open(still),(i*320,row*200))
    draw.text((i*320+5,row*200+183),f"{kind} {'original' if row==0 else 'R20'} {(a+(b-a)*q)/30:.2f}s",fill="white")
  sheet.save(d/"comparison.jpg",quality=94)
  patches.append(dict(a=a,b=b,kind=kind,path=str(file),qa=r))
  print(kind,r["black_events"],r["freeze_events"],flush=True)
 # Keep every unchanged R18 frame. Never use original nonhuman visual footage
 # to pass a remake off as new animation.
 jobs=[];cursor=0
 for p in patches:
  if cursor<p["a"]:jobs.append(dict(a=cursor,b=p["a"],path=str(BASE),start=cursor,kind="R19-retained"))
  jobs.append(dict(a=p["a"],b=p["b"],path=p["path"],start=0,kind=p["kind"]));cursor=p["b"]
 if cursor<N:jobs.append(dict(a=cursor,b=N,path=str(BASE),start=cursor,kind="R19-retained"))
 assert jobs[0]["a"]==0 and jobs[-1]["b"]==N and all(x["b"]==y["a"] for x,y in zip(jobs,jobs[1:]))
 v.savej(OUT/"timeline.json",jobs)
 for i,j in enumerate(jobs):
  file=seg/f"{i:03d}.mp4"
  v.normalize(Path(j["path"]),file,j["start"],j["b"]-j["a"])
  assert v.valid(file,j["b"]-j["a"])
 (OUT/"concat.txt").write_text("".join(f"file 'segments/{i:03d}.mp4'\n" for i in range(len(jobs))))
 out=OUT/"harness-full-review-r20.mp4"
 v.run([FF,"-y","-v","error","-f","concat","-safe","0","-i",OUT/"concat.txt","-i",ORIG,"-map","0:v:0","-map","1:a:0","-c","copy","-movflags","+faststart",out])
 r=v.qa(out,N,OUT/"qa.log")
 def ah(p):
  return subprocess.check_output([str(FF),"-v","error","-i",str(p),"-map","0:a:0","-c","copy","-f","hash","-hash","sha256","-"],text=True).strip()
 r.update(audio_original_hash_match=ah(out)==ah(ORIG),patched_frames=sum(b-a for a,b,_ in WINDOWS),status="candidate-only; inspect 1x playback, source accuracy and original comparison before scoring")
 v.savej(OUT/"qa-summary.json",r)
 assert r["audio_original_hash_match"]
 print(json.dumps(r,ensure_ascii=False),flush=True)
if __name__=="__main__":main()

