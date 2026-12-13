from pathlib import Path
p=Path('tools/render_r19_targeted.py');s=p.read_text()
s=s.replace('R19 targeted candidate','R20 source-and-art candidate').replace('full-review-r19','full-review-r20').replace('full-review-r18/harness-full-review-r18.mp4','full-review-r19/harness-full-review-r19.mp4').replace('harness-full-review-r19.mp4"\nN=','harness-full-review-r19.mp4"\nN=')
# Change only output name, preserve verified R19 base.
s=s.replace('out=OUT/"harness-full-review-r19.mp4"','out=OUT/"harness-full-review-r20.mp4"')
s=s.replace('R18 baseline invalid','R19 baseline invalid').replace('restore original and R18 media','restore original and R19 media').replace('R18-retained','R19-retained').replace("else 'R19'","else 'R20'")
a=s.index('WINDOWS=[');b=s.index('assert all(a<b',a)
s=s[:a]+'''WINDOWS=[
 (1466,1759,"P01-harness-metaphor"),
 (2292,2439,"P02-model-adaptation"),
 (2439,2673,"P03-select-model"),
 (3973,4098,"P07-default-policy"),
 (10660,10847,"P09-portable-assets")
]
REPORTED=[50.1333,81.3,133.467,356.767]
'''+s[b:]
a=s.index(' if kind.startswith("P01"):');b=s.index(' elif kind.startswith("P02"):',a)
s=s[:a]+''' if kind.startswith("P01"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P02"):');b=s.index(' elif kind.startswith("P03"):',a)
s=s[:a]+''' elif kind.startswith("P02"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P03"):');b=s.index(' elif kind.startswith("P04"):',a)
s=s[:a]+''' elif kind.startswith("P03"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P07"):');b=s.index(' elif kind.startswith("P08"):',a)
s=s[:a]+''' elif kind.startswith("P07"):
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
'''+s[b:]
a=s.index(' elif kind.startswith("P09"):');b=s.index(' else:raise ValueError',a)
s=s[:a]+''' elif kind.startswith("P09"):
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
'''+s[b:]
Path('tools/render_r20_targeted.py').write_text(s)

