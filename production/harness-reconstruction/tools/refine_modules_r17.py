from pathlib import Path
p=Path('tools/render_all_modules_r16.py');s=p.read_text()
s=s.replace('batch-r16','batch-r17').replace('full-review-r16','full-review-r17').replace('R16-authored','R17-authored').replace('R16 module renderer','R17 module renderer')
# Actual screenshot focus: push from whole page into article content, keeping original text.
a=s.index('@lru_cache(maxsize=24)\ndef article');b=s.index('def terminal',a)
s=s[:a]+'''@lru_cache(maxsize=16)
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
'''+s[b:]
# Chapter title contrast, source number does not imply unsupported 1000-line baseline.
s=s.replace("title(im,'为什么偏偏是','why now?',size=65)","title(im,'为什么偏偏是','why now?',True,size=65)")
s=s.replace("text(im,str(round(100+900*(1-ease((u-2.36)/1.7)))) if t>=172.12 else '100',35,245,113,RED,'en',True)","reveal(im,'100',35,245,113,t,172.12,color=RED,kind='en')")
s=s.replace("note(im,'作者案例 · 原片口径',dark=True)","note(im,'71°C 为原片案例；升温过程为示意',dark=True)")
# Enlarge ring visual changes as each sector is introduced, not an arbitrary camera drift.
s=s.replace("d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#655b4b',width=2)","d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#655b4b',width=2)\n if active>=0:\n  start=(active-1)*90;progress=ease((t%3.2)/1.7);d.arc((cx-rx,cy-ry,cx+rx,cy+ry),start,start+90*progress,fill=RED,width=4)")
# Question cards: oral phrase grouping; the actual card is a prop with reveal.
a=s.index('def question(');b=s.index('def caption',a)
s=s[:a]+'''def question(im,num,s,t):
 q=ease(t/.42);y=75+25*(1-q)
 rect(im,(32,y,880,y+245),'#f7f1df','#c7bba2',shadow=True);rect(im,(47,y+14,150,y+45),RED);text(im,f'第 {num} 题',55,y+16,18,WHITE,'sans')
 for i,z in enumerate(s.split('|')):
  q=ease((t-i*.72)/.48)
  text(im,z,52,y+66+i*70,52,INK,'cn',True,.87,alpha=q,maxw=795)
'''+s[b:]
s=s.replace("question(im,'一','Agent = 模型 + Harness|你怎么理解？')","question(im,'一','Agent = 模型 + Harness|你怎么理解？',t-366.8334)")
s=s.replace("question(im,'二','它和 LangChain 这类|框架有什么区别？')","question(im,'二','它和 LangChain 这类|框架有什么区别？',t-382.4)")
s=s.replace("question(im,'三','模型越来越强，|还需要 Harness 吗？')","question(im,'三','模型越来越强，|还需要 Harness 吗？',t-392.667)")
# Story states should be present on arrival, then emphasized when spoken.
s=s.replace("q=ease((u-.3-i*.23)/.3)","q=ease((u-.12-i*.23)/.35)")
s=s.replace("terminal(im,475,181,450,220,['lock = acquire()','transcode()','finally: release(lock)'],u-1.4,highlight=0)","terminal(im,475,181,450,220,['lock = acquire()','try: transcode()','finally: release(lock)'],u+.25,highlight=0)")
s=s.replace("prop(im,'thick-manual',704,318,390,402,-9)","prop(im,'thick-manual',704,318,390+30*ease((t-177.92)/1.7),402+32*ease((t-177.92)/1.7),-9)")
s=s.replace("paper(im,340,126,580,214,'## Validating your work',['Run tests when available','Check the actual artifact','Check format before delivery'],u)","paper(im,340,126,580,214,'## Validating your work',['Run tests when available','Check the actual artifact','Check format before delivery'],u*.62)")
s=s.replace("rect(im,(520,365,920,395),'#27362c');text(im,'✓  test result · mechanism demo',531,370,17,'#c5e1c3','mono',False)","q=ease((t-195.36)/.6);rect(im,(520,365,920,395),'#27362c');text(im,'✓  test result · mechanism demo',531,370,17,'#c5e1c3','mono',False,alpha=q)")
s=s.replace("prop(im,'cardboard-box',684,316,386,346)","prop(im,'cardboard-box',684,316,386+34*ease((t-209.5)/1.8),346+30*ease((t-209.5)/1.8))")
s=s.replace("reveal(im,'Agent 每犯一次错',35,195,42,t,223.0)","reveal(im,'Agent 每犯一次错',35,195,42,t,221.64)")
s=s.replace("reveal(im,'给这件事起了个名字',35,165,44,t,249.68)","reveal(im,'给这件事起了个名字',35,165,44,t,248.76)")
s=s.replace("arrow(im,444,303,524,303,GOLD,3)","arrow(im,444,303,444+80*ease((t-253.8)/1.0),303,GOLD,3)")
s=s.replace("q=ease((t-start)/.55);x=105+i*270;h=(125+i*105)*q","q=ease((t-start+.25)/.75);x=105+i*270;h=(125+i*105)*q")
s=s.replace("if h>0:\n    rect(im,(x,480-h,x+246,480),'#dcd2b7','#c2b499',shadow=True);text(im,label,x+14,486-h,37,INK,'cn',True,.83,alpha=q)","if h>0:\n    rect(im,(x,480-h,x+246,480),'#dcd2b7','#c2b499',shadow=True);text(im,label,x+14,486-h,37,INK,'cn',True,.83,alpha=q)\n   else:rect(im,(x,468,x+246,480),'#ded7c6','#c2b499')")
# Before the first nested ring's oral label, retain subtle dotted outline.
s=s.replace("if q>0:d.arc((cx-rx,cy-ry,cx+rx,cy+ry),-90,-90+360*q,fill='#8b7755',width=2);text(im,label,cx,cy+ry-24,30,RED if i==2 else INK,'cn',True,.88,center=True,alpha=q)","d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#d2caba',width=1)\n   if q>0:d.arc((cx-rx,cy-ry,cx+rx,cy+ry),-90,-90+360*q,fill='#8b7755',width=2);text(im,label,cx,cy+ry-24,30,RED if i==2 else INK,'cn',True,.88,center=True,alpha=q)")
s=s.replace("title(im,'也别把它神化','',size=55)","title(im,'也别把它神化','',size=55)")
# Two charts use a common vertical scale, and source numbers are explicitly transcribed.
s=s.replace("h=v*(2.6 if i==0 else 6)*q","h=v*2.6*q")
s=s.replace("text(im,labels,x,146,29,INK,'cn',True,.84);line(im,[(x,422),(x+397,422)],'#746955',1)","text(im,labels,x,146,29,INK,'cn',True,.84);line(im,[(x,422),(x+397,422)],'#746955',1)\n   for tick in [0,50,100]:\n    yy=422-2.6*tick;line(im,[(x+36,yy),(x+397,yy)],'#d3cbb8',1);text(im,str(tick),x+1,yy-9,12,MUTED,'sans',False)")
# Ensure larger visible doc card around source and actual audio cue dates.
s=s.replace("paper(im,356,199,248,160,'规则 + Skill',['AGENTS.md','Skills/','检查规范'],u-.3)","paper(im,356,199,248,160,'规则 + Skill',['AGENTS.md','Skills/','检查规范'],u*.7-.3)")
# M20: use previously validated real model when available; preserve a labeled fallback.
a=s.index("  q=ease((t-387.56)/1.6);prop(im,'ev-hatchback'");b=s.index(" elif t<392.667:",a)
s=s[:a]+'''  cf=O/'car-frames'/f'{min(144,max(1,round((t-385.52)*30)+1)):03d}.png'
  if cf.is_file():
   im=Image.open(cf).convert('RGB');title(im,'框架：一箱零件，你自己拼','',size=46);reveal(im,'Harness：拼好了，拿来就能跑',35,112,47,t,387.56,color=RED)
   note(im,'真实三维教学模型 · 非精确机械装配')
  else:
   q=ease((t-387.56)/1.6);prop(im,'ev-hatchback',mix(515,541,q),mix(270,327,q),580,375)
   prop(im,'car-engine',mix(790,535,q),mix(368,322,q),mix(230,96,q),mix(206,90,q),alpha=1-q)
   prop(im,'cpu-chip',mix(135,445,q),mix(373,330,q),140,140,alpha=1-q)
   note(im,'汽车与零件示意，非精确装配')
'''+s[b:]
# Preserve existing reference photos and avoid reconstructing original host.
# Use visual-only original audio as in R16.
Path('tools/render_all_modules_r17.py').write_text(s)

