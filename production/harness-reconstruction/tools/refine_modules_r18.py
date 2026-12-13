from pathlib import Path
p=Path('tools/render_all_modules_r17.py');s=p.read_text()
s=s.replace('batch-r17','batch-r18').replace('full-review-r17','full-review-r18').replace('R17-authored','R18-authored').replace('R17 module renderer','R18 module renderer')
# Use the already rendered exact model sequence from R17.
s=s.replace("cf=O/'car-frames'", "cf=T/'out/modules/batch-r17/car-frames'")
# A true source-timed reassembly has one model from start to finish. Crop only
# the car stage (no previous title or subtitles).
s=s.replace("title(im,'Harness = 可运行的整套系统','',size=49);prop(im,'ev-hatchback',257,320,443,350);doc(im,'langchain',497,149,428,293,t-390.32,label='LangChain · 相关原文')",'''title(im,'Harness = 可运行的整套系统','',size=49)
  cf=T/'out/modules/batch-r17/car-frames/144.png'
  if cf.is_file():
   car=Image.open(cf).convert('RGB').crop((100,90,850,520));car.thumbnail((465,340),Image.Resampling.LANCZOS);im.paste(car,(24,140))
  else:prop(im,'ev-hatchback',257,320,443,350)
  doc(im,'langchain',497,149,428,293,t-390.32,label='LangChain · 相关原文')''')
# Before oral labels, show three pre-existing tiers, with the spoken tier becoming solid.
s=s.replace("if h>0:\n    rect(im,(x,480-h,x+246,480),'#dcd2b7','#c2b499',shadow=True);text(im,label,x+14,486-h,37,INK,'cn',True,.83,alpha=q)\n   else:rect(im,(x,468,x+246,480),'#ded7c6','#c2b499')",'''base=(125+i*105)*ease((t-294.0-i*.23)/1.1)
   if base>0:rect(im,(x,480-base,x+246,480),'#e3dccb','#c2b499',shadow=True)
   if h>0:
    rect(im,(x,480-h,x+246,480),'#dcd2b7','#c2b499',shadow=True);text(im,label,x+14,486-h,37,INK,'cn',True,.83,alpha=q)''')
# Keep paper mechanism legible while accentuating successive oral claims.
s=s.replace("reveal(im,'只改项目文件夹里的东西',34,365,46,t,132.5,color=WHITE)","reveal(im,'只改项目文件夹里的东西',34,365,46,t,132.5,color=WHITE)\n  q=ease((t-133.44)/1.8);line(im,[(111,423),(111+330*q,423)],'#c85a69',3)")
s=s.replace("text(im,'怎么知道自己做对了',38,238,39,RED,'cn',True,.82);ring(im,t,642,287,238,170,active=2)","reveal(im,'怎么知道自己做对了',38,238,39,t,191.0,color=RED);ring(im,t,642,287,238,170,active=2)")
s=s.replace("title(im,'一条视频被判违规','hidden QR code',True,size=55);prop(im,'cardboard-box'","reveal(im,'一条视频被判违规',33,50,55,t,207.84,dur=1.3,color=WHITE);text(im,'hidden QR code',36,119,22,'#c0a47c','en',False);prop(im,'cardboard-box'")
s=s.replace("terminal(im,460,125,465,307,['environment: configured','rules: loaded','checks: run tests','decision: ask human'],u-.6,highlight=3)","terminal(im,460,125,465,307,['environment: configured','rules: loaded','checks: run tests','decision: ask human'],u-.6,highlight=3 if t>=266.68 else min(2,max(0,int((t-264.64)/.65))))\n  reveal(im,'关键决定由人确认',463,441,29,t,267.88,color=GOLD)")
s=s.replace("prop(im,'car-engine',510,230,144,132);reveal", "prop(im,'car-engine',510,230,144+20*ease((t-299.68)/1.5),132+17*ease((t-299.68)/1.5));reveal")
# Thin the actual ring, rather than merely removing two tools. Preserve visible
# governance boundary for the final answer.
s=s.replace("d=ImageDraw.Draw(im);rx2=rx*.56;ry2=ry*.56","d=ImageDraw.Draw(im);rx2=rx*(.56+.24*thin);ry2=ry*(.56+.24*thin)")
s=s.replace("reveal(im,'什么算做好 / 什么不能碰',36,430,32,t,345.68,color=RED)","reveal(im,'什么算做好',36,360,38,t,345.68,color=RED);reveal(im,'什么不能碰',36,415,38,t,346.6,color=RED)")
# Asset transfer: one package physically traverses a path between the two tools.
s=s.replace("ring(im,t,254,280,156,118,thin=1);ring(im,t,739,280,156,118,thin=1)","ring(im,t,223,280,135,106,thin=1);ring(im,t,737,280,135,106,thin=1)")
s=s.replace("paper(im,356,199,248,160,'规则 + Skill',['AGENTS.md','Skills/','检查规范'],u*.7-.3)","paper(im,360,190,235,164,'规则 + Skill',['AGENTS.md','Skills/','检查规范'],u*.7-.3)")
s=s.replace("arrow(im,356,320,300,352,RED,2);arrow(im,604,320,682,352,RED,2)","arrow(im,360,318,298,355,RED,2);arrow(im,595,318,682,355,RED,2)\n  q=ease((t-357.48)/1.45);x=478+q*204;y=342+q*15;rect(im,(x-12,y-13,x+12,y+14),'#f7ecd3',RED,width=1)")
# Last question: sequential governance labels, not a single late headline.
s=s.replace("reveal(im,'安全 · 权限 · 检查',35,192,48,t,398.12,color=RED);reveal(im,'还得有人定标准',35,296,45,t,400.44)","reveal(im,'安全',35,192,49,t,398.12,color=RED);reveal(im,'· 权限',144,192,49,t,398.72,color=RED);reveal(im,'· 检查',269,192,49,t,399.35,color=RED);reveal(im,'还得有人定标准',35,296,45,t,400.44)")
s=s.replace("question(im,'二','它和 LangChain 这类|框架有什么区别？',t-382.4)","question(im,'二','它和 LangChain 这类|框架有什么区别？',(t-382.4)*.72)")
# Align question text and source audio at fixed cuts; no meaningless random motion.
Path('tools/render_all_modules_r18.py').write_text(s)

