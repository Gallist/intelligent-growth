from pathlib import Path
p=Path('tools/render_r19_targeted.py');s=p.read_text()
a=s.index(' if kind.startswith("P01"):');b=s.index(' elif kind.startswith("P02"):',a)
s=s[:a]+''' if kind.startswith("P01"):
  im=v.bg(True).copy()
  # Original horse footage unavailable as a reusable licensed asset. A
  # deliberate bridle/rein silhouette (diagram, not source footage).
  d=ImageDraw.Draw(im)
  horse=[(327,515),(355,389),(419,331),(473,318),(517,275),(557,197),(590,146),(616,104),(626,145),(661,119),(681,172),(727,203),(759,245),(753,278),(712,292),(672,277),(643,299),(615,389),(676,454),(720,515)]
  d.polygon(horse,fill="#30312d")
  d.line([(589,169),(625,208),(674,217),(719,256)],fill="#b49a6a",width=9,joint="curve")
  d.line([(625,208),(612,270),(672,277),(719,256)],fill="#bd9c62",width=7,joint="curve")
  d.ellipse((706,244,729,267),outline="#d9bb7d",width=4)
  q=ease(t,54.2,.9);d.line([(718,255),(648,317),(503,376),(366,414)],fill="#a78b57",width=5,joint="curve")
  reveal(im,"驾驭工程",35,45,100,t,54.2,v.WHITE,dur=.55)
  q=ease(t,55.55,.45)
  if q>0:
   y=175+18*(1-q);v.rect(im,(37,y,474,y+109),"#f0e8d6","#c4ad7e",shadow=True)
   v.text(im,"Harness",251,y+10,77,v.RED,"en",True,.9,alpha=q,center=True)
  reveal(im,"大家平时直接说",40,307,34,t,56.16,v.WHITE)
  v.note(im,"马具结构示意 · 非原片马匹素材",dark=True)
'''+s[b:]
a=s.index(' elif kind.startswith("P02"):');b=s.index(' elif kind.startswith("P03"):',a)
s=s[:a]+''' elif kind.startswith("P02"):
  u=t-76.4;im=v.bg(t<78.16).copy()
  if t<78.16:
   v.doc(im,"deepseek",395,82,535,375,u,False)
   v.text(im,"8",38,55,175,v.WHITE,"en",True)
   v.text(im,"月",193,184,53,v.WHITE,"cn",True)
   v.text(im,"August",42,263,57,"#b78961","en",True)
   v.note(im,"DeepSeek 相关页面 · 非公告原图",dark=True)
  else:
   q=ease(t,78.16,.65)
   v.doc(im,"deepseek",34,48,894,420,u,True)
   # Render a clearly marked transcription from the reference, not a fake capture.
   overlay=Image.new("RGBA",(v.W,v.H),(12,13,12,0))
   ImageDraw.Draw(overlay).rectangle((0,0,960,540),fill=(12,13,12,195))
   im=Image.alpha_composite(im.convert("RGBA"),overlay).convert("RGB")
   v.rect(im,(37,163,923,302),"#f2eee4","#c7bba4",shadow=True)
   v.text(im,"API 支持",58,180,29,v.INK,"sans",True)
   v.text(im,"原生支持 Responses API",58,225,37,v.INK,"sans",True)
   z=ease(t,79.48,.62)
   if z>0:
    v.rect(im,(55,304,55+857*z,365),"#e6d197")
    v.text(im,"并针对性适配 Codex",71,314,42,v.RED,"sans",True,alpha=z)
   reveal(im,"针对 Codex 做了适配",35,54,59,t,79.48,v.WHITE)
   v.note(im,"原片文字转绘 · 非官方网页截图",dark=True)
'''+s[b:]
a=s.index(' elif kind.startswith("P03"):');b=s.index(' elif kind.startswith("P04"):',a)
s=s[:a]+''' elif kind.startswith("P03"):
  im=v.bg(True).copy()
  v.title(im,"同一个编程工具","TRAE · 原片模型列表转绘",True,size=49)
  v.text(im,"TRAE",47,385,58,v.WHITE,"en",True)
  q=ease(t,84.68,.45)
  v.text(im,"×4",57,132,137,"#d58235","en",True,alpha=q)
  v.rect(im,(489,95,922,423),"#252823","#67695c",shadow=True)
  v.text(im,"模型",512,112,23,"#bbbeb1","sans",False)
  names=["Doubao-Seed-2.0-Code","GLM-5","MiniMax-M2.5","Kimi-K2.5"]
  for i,name in enumerate(names):
   q=ease(t,84.68+i*.38,.36)
   if q<=0:continue
   y=155+i*62
   v.rect(im,(505,y,906,y+52),"#22845e" if i==3 and t>=87 else "#30352e","#5e6555")
   v.text(im,name,523,y+12,28,v.WHITE,"sans",True,alpha=q,maxw=373)
  reveal(im,"选模型，看合不合适",37,449,45,t,87.0,"#d9b777")
  v.note(im,"原片显示的模型名称，不代表当前可用列表",dark=True)
'''+s[b:]
a=s.index(' elif kind.startswith("P04"):');b=s.index(' elif kind.startswith("P05"):',a)
s=s[:a]+''' elif kind.startswith("P04"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P05"):');b=s.index(' elif kind.startswith("P06"):',a)
s=s[:a]+''' elif kind.startswith("P05"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P06"):');b=s.index(' elif kind.startswith("P07"):',a)
s=s[:a]+''' elif kind.startswith("P06"):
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
'''+s[b:]
# Fix labels and asset overlap in P09. Keep both engines in a stable visual system.
s=s.replace('v.ring(im,t,219,283,132,102,thin=.65)','v.ring(im,t,208,277,119,96,thin=.25)').replace('v.ring(im,t,741,283,132,102,thin=.65)','v.ring(im,t,753,277,119,96,thin=.25)')
p.write_text(s)

