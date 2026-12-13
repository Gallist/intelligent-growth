from pathlib import Path
p=Path(__file__).parent;s=(p/'render_v05.py').read_text().replace("out/v05","out/v06").replace("faceless-v05.mp4","faceless-v06.mp4")
# Source-stage selection follows conditions and count, using real fixture.
s=s.replace("if i in (0,1) and not cp.exists():","if i in (0,1,2,4) and not cp.exists():").replace("old=HERE.parent/'out/v04'/row['id']","old=HERE.parent/'out/v05'/row['id']").replace("v04 identical unchanged frame/audio","v05 identical unchanged frame/audio")
a=s.index("  for j,r in enumerate(data['records']):\n   if not (r['hiring'] and r['contact'])");b=s.index(' elif i==4:',a)
s=s[:a]+'''  # Sweep the criterion across the actual records; failed rows visually recede.
  for j,r in enumerate(data['records']):
   x=42+(j%4)*221;y=207+(j//4)*75
   z=q(t,get('筛选',3.56)+j*.068,.45)
   if z<=0:continue
   if not r['hiring']:
    overlay=Image.new('RGBA',(207,58),(224,220,208,round(155*z)));im.paste(overlay,(x,y),overlay)
   else:
    rect(im,(x+109,y+14,x+141,y+44),'#c1d4bb',GREEN,4,2)
    txt(im,'✓',x+125,y+13,21,GREEN,'sans',center=True)
   h=q(t,get('三条',5.04)+j*.035,.45)
   if h>0 and r['hiring']:
    if r['contact']:
     rect(im,(x,y,x+207,y+58),'#e0ebdc',GREEN,5,2)
     txt(im,r['id'],x+11,y+9,27,INK,'en')
     txt(im,'✓  ✓',x+151,y+12,24,GREEN,'sans',center=True)
    else:
     overlay=Image.new('RGBA',(207,58),(224,220,208,round(155*h)));im.paste(overlay,(x,y),overlay)
'''+s[b:]
# Visual handoff in verification: make the hypothetical branch explicit, not just a tiny moving arrow.
s=s.replace("panel(im,(540,207,911,447),'#30362e','#717763',7)\n   txt(im,'如果没有达标',559,221,29,CREAM,alpha=z)","panel(im,(540,207,911,447),'#30362e','#717763',7)\n   txt(im,'如果没有达标',559,221,29,CREAM,alpha=z)\n   h=q(t,b-.25,.7);rect(im,(562,266,562+318*h,286),'#806848',r=5)\n   if h>.4:txt(im,'条件不足 → 补充输入',721,267,15,CREAM,'sans',center=True,alpha=h)")
s=s.replace("cx,cy=721,336;r=70","cx,cy=721,350;r=55")
s=s.replace("txt(im,'返回',cx,cy-15,30,GOLD,center=True)","txt(im,'返回',cx,cy-15,30,GOLD,center=True,alpha=q(t,b-.1,.6))")
s=s.replace("animtxt(im,'补充记录 → 再筛选',559,412,21,t,get('继续找',4.46),GOLD,'sans')","animtxt(im,'补充记录 → 再筛选',559,412,21,t,get('继续找',4.46),GOLD,'sans')\n   k=q(t,get('继续找',4.46),.9);line(im,[(540,435),(540-76*k,435)],GOLD,4)")
# Final panel unfolds into an actual deliverable, rows staged more broadly.
s=s.replace("a=get('回答',2.2);z=q(t,max(.6,a-.9),.6)","a=get('回答',2.2);z=q(t,max(.6,a-1.4),.9)")
s=s.replace("for j in range(4):\n    u=q(t,max(.6,a-.9)+.13*j,.5);line(im,[(72,296+j*20),(72+(194-j%2*30)*u,296+j*20)],'#a5ad96',2)","for j in range(4):\n    u=q(t,max(.6,a-1.4)+.35*j,.65);line(im,[(72,296+j*20),(72+(194-j%2*30)*u,296+j*20)],'#a5ad96',5)\n   h=q(t,a,.72);rect(im,(56,369,56+235*h,398),'#74684e',r=5)\n   if h>.3:txt(im,'仅给出建议',173,370,19,CREAM,'sans',center=True,alpha=h)")
s=s.replace("b=get('任务',3.7);z=q(t,b,.55)","b=get('任务',3.7);z=q(t,b-.4,.8)")
s=s.replace("for j,rid in enumerate(data['matched_ids']):\n    u=q(t,b+.24+j*.23,.35)","for j,rid in enumerate(data['matched_ids']):\n    u=q(t,b+.35+j*.46,.4)")
s=s.replace("txt(im,rid,554,286+j*40,25,INK,'en',u);txt(im,'✓',854,284+j*40,26,GREEN,'sans',u,center=True)","txt(im,rid,554,286+j*40,25,INK,'en',u);txt(im,'✓',854,284+j*40,26,GREEN,'sans',u,center=True)\n   z=q(t,get('可验收的结果',5.12)+.5,.55)\n   if z>0:rect(im,(547,409,547+347*z,421),GREEN,r=4)")
(p/'render_v06.py').write_text(s)

