from pathlib import Path
p=Path(__file__).parent;s=(p/'render.py').read_text().replace("out/v04","out/v05").replace("faceless-v04.mp4","faceless-v05.mp4")
s=s.replace("txt(im,'不是一问一答',37,65,52,CREAM);txt(im,'而是一个执行闭环',37,130,57,GOLD)","animtxt(im,'不是一问一答',37,65,52,t,0,CREAM);animtxt(im,'而是一个执行闭环',37,130,57,t,.68,GOLD)")
s=s.replace("d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline='#8c846b',width=2)","d.arc((cx-rx,cy-ry,cx+rx,cy+ry),-90,-90+360*q(t,.48,1.5),fill='#c4ac78',width=3)")
s=s.replace("z=q(t,get('目标',1.5));rect(im,(cx-68,cy-37,cx+68,cy+37),'#c9ad75',r=8);txt(im,'目标',cx,cy-22,43,INK,center=True,alpha=z)","z=q(t,get('目标',1.5));\n  if z>0:\n   rect(im,(cx-68*z,cy-37*z,cx+68*z,cy+37*z),'#c9ad75',r=8);txt(im,'目标',cx,cy-22,43,INK,center=True,alpha=z)")
s=s.replace("txt(im,'从 12 条记录开始',36,64,59,INK);txt(im,'EXAMPLE  /  SYNTHETIC DATA',41,136,18,GRAY,'en')","animtxt(im,'从 12 条记录开始',36,64,59,t,.05,INK);animtxt(im,'EXAMPLE  /  SYNTHETIC DATA',41,136,18,t,.45,GRAY,'en')")
s=s.replace("z=q(t,get('十二条',1.1)+j*.09,.35)","z=q(t,.5+j*.13,.35)")
s=s.replace("txt(im,'目标：3 条',835,443,31,RED,center=True,alpha=z)","txt(im,'目标：3 条',835,443,31,RED,center=True,alpha=q(t,get('三条',5.04),.55))")
s=s.replace("txt(im,'虚构记录 · 实际运行筛选',36,175,17,GRAY,'sans')","txt(im,'虚构记录 · 实际运行筛选',36,175,17,GRAY,'sans')\n  for j,r in enumerate(data['records']):\n   if not (r['hiring'] and r['contact']):continue\n   x=42+(j%4)*221;y=207+(j//4)*75;z=q(t,get('三条',5.04),.6)\n   if z>0:line(im,[(x,y+58),(x+207*z,y+58)],GREEN,3)")
a=s.index(' elif i==4:');b=s.index(' elif i==5:',a)
s=s[:a]+''' elif i==4:
  stage=m.T/'out/faceless-sort-v05/frames'/f'{min(214,max(1,round(t*30)+1)):03d}.png'
  im=Image.open(stage).convert('RGB')
  header(im,i,False)
  txt(im,'记录筛选 · 12 → 6 → 3',38,57,54,INK)
  txt(im,'实际示例数据 · 三维动作转译',40,123,20,GRAY,'sans')
  # The trays show the survivors from each stage, not copies of all passed rows.
  for j,(title,count,start) in enumerate([('原始记录','12 条',0),('有招聘需求','6 条',get('招聘需求',2.88)),('同时满足条件','3 条',get('联系方式',4.04))]):
   x=184+j*292
   txt(im,title,x,379,26,INK,'cn',center=True)
   z=q(t,start,.5)
   if z>0:txt(im,count,x,414,32,GREEN if j==2 else RED,'sans',z,center=True)
  z=q(t,get('生成名单',5.72),.4)
  if z>0:
   rect(im,(751,125,916,160),'#416951',r=5);txt(im,'名单已生成',833,132,18,CREAM,'sans',z,center=True)
  txt(im,'左、中托盘保留被筛出的记录；右侧为最终三条。',40,462,15,GRAY,'sans')
'''+s[b:]
s=s.replace("d.arc((cx-r,cy-r,cx+r,cy+r),-60,220,fill=GOLD,width=4)","z2=q(t,b-.4,1.25);d.arc((cx-r,cy-r,cx+r,cy+r),-60,-60+280*z2,fill=GOLD,width=4)")
s=s.replace("aa=math.radians(220);px=cx+r*math.cos(aa);py=cy+r*math.sin(aa);arrow(im,(px+15,py+11),(px,py),GOLD,3)","aa=math.radians(-60+280*z2);px=cx+r*math.cos(aa);py=cy+r*math.sin(aa);arrow(im,(px+15,py+11),(px,py),GOLD,3)")
s=s.replace("animtxt(im,'补充记录 → 再筛选',559,412,21,t,b,GOLD,'sans')","animtxt(im,'补充记录 → 再筛选',559,412,21,t,get('继续找',4.46),GOLD,'sans')")
s=s.replace("txt(im,'智能体的价值',37,65,65,CREAM);txt(im,'FROM ANSWER TO OUTCOME',43,143,23,GOLD,'en')","animtxt(im,'智能体的价值',37,65,65,t,0,CREAM);animtxt(im,'FROM ANSWER TO OUTCOME',43,143,23,t,.6,GOLD,'en')")
s=s.replace("a=get('回答',2.2);z=q(t,a,.6)","a=get('回答',2.2);z=q(t,max(.6,a-.9),.6)")
s=s.replace("for j in range(4):line(im,[(72,296+j*20),(266-j%2*30,296+j*20)],'#a5ad96',2)","for j in range(4):\n    u=q(t,max(.6,a-.9)+.13*j,.5);line(im,[(72,296+j*20),(72+(194-j%2*30)*u,296+j*20)],'#a5ad96',2)")
# Preserve existing successful modules 01/02 rather than render them again, exact same audio.
s=s.replace("file=d/'visual.mp4';cp=d/'checkpoint.json'","file=d/'visual.mp4';cp=d/'checkpoint.json'\n  if i in (0,1) and not cp.exists():\n   import shutil\n   old=HERE.parent/'out/v04'/row['id']\n   for nm in ['visual.mp4','audio.wav','qa.log']:shutil.copy2(old/nm,d/nm)\n   oldqa=json.loads((old/'checkpoint.json').read_text());assert oldqa['key']['voice']==key['voice'] and oldqa['frames']==n\n   oldqa.update(key=key,reused='v04 identical unchanged frame/audio');cp.write_text(json.dumps(oldqa,ensure_ascii=False,indent=2))")
(p/'render_v05.py').write_text(s)

