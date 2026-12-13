#!/usr/bin/env python3
"""Seven modular, original faceless scenes. Actual local TTS, ASR estimates,
synthetic-data execution, 30fps frames. No third-party video or narration."""
from pathlib import Path
import importlib.util,math,json,hashlib,subprocess,re,wave,difflib
from PIL import Image,ImageDraw,ImageFilter
from functools import lru_cache
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('pilot',HERE.parent/'render_pilot.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
V=m.V/'v04';O=HERE.parent/'out/v07';O.mkdir(parents=True,exist_ok=True)
FF=m.FF;FP=m.FP;W,H=960,540
story=json.loads((HERE/'story.json').read_text());data=json.loads((HERE/'example-result.json').read_text())
INK='#242722'; CREAM='#f5eddb'; GOLD='#cfb17a'; RED='#a2263d'; DARK='#202722'; GREEN='#37634e'; GRAY='#928675'
def q(t,a,d=.46):return m.ease((t-a)/d)
def rect(im,b,fill,stroke=None,r=0,w=1):m.rect(im,b,fill,stroke,r,w)
def txt(im,s,x,y,size=30,c=INK,kind='cn',alpha=1,center=False,maxw=890):m.text(im,s,x,y,size,c,kind,center,alpha,maxw)
def line(im,pts,c=GOLD,w=2):m.line(im,pts,c,w)
def arrow(im,a,b,c=GOLD,w=2):m.arrow(im,*a,*b,c,w)
@lru_cache(maxsize=64)
def soft_shadow(w,h,r):
 sh=Image.new('RGBA',(w+32,h+32));d=ImageDraw.Draw(sh);d.rounded_rectangle((13,17,w+13,h+17),r,fill=(0,0,0,82));return sh.filter(ImageFilter.GaussianBlur(6))
def panel(im,b,fill,stroke,r=8):
 x,y,xx,yy=map(round,b);sh=soft_shadow(xx-x,yy-y,r);im.paste(sh,(x-8,y-8),sh);rect(im,b,fill,stroke,r)
def animtxt(im,s,x,y,size,t,a,c=INK,kind='cn',maxw=890):
 z=q(t,a);txt(im,s,x,y+10*(1-z),size,c,kind,z,maxw=maxw)
def header(im,i,dark=False):
 c=GOLD if dark else GRAY
 txt(im,'INTELLIGENT GROWTH  /  PERSONAL AGENT',37,20,12,c,'sans')
 txt(im,f'{i+1:02d} / 07',910,20,13,c,'en',center=True)
 line(im,[(38,45),(922,45)],'#616454' if dark else '#cfc5b2',1)
def cap(im,s,dark=False):txt(im,s,480,492,22,CREAM if dark else INK,'sans',center=True,maxw=870)
def pill(im,x,y,s,active=False,w=130):
 rect(im,(x,y,x+w,y+36),'#dce6d7' if active else '#ebe6d9','#9d9e88',6)
 txt(im,s,x+w/2,y+5,17,GREEN if active else INK,'sans',center=True,maxw=w-12)
def doc(im,x,y,w,h,scale=1,lines=3,mark=False):
 x,y,w,h=map(round,(x,y,w,h))
 panel(im,(x,y,x+w,y+h),'#f9f4e6','#b8ad97',5)
 rect(im,(x+8,y+11,x+13,y+h-11),RED if mark else '#ac9973')
 for i in range(lines):
  yy=y+17+i*max(5,(h-32)//max(1,lines))
  line(im,[(x+23,yy),(x+w-13-(i%2)*int(w*.13),yy)],'#a6a18f',2)
def cue_positions(row,duration):
 words=row['words'];chars=[];times=[]
 for z in words:
  clean=re.sub(r'[\W_]','',z['word'])
  for j,c in enumerate(clean):chars.append(c);times.append(z['start']+(z['end']-z['start'])*j/max(1,len(clean)))
 heard=''.join(chars)
 # Find exact anchors where possible; use alignment for minor ASR substitution.
 expected=re.sub(r'[\W_]','',row['expected'])
 matches=difflib.SequenceMatcher(None,expected,heard).get_matching_blocks()
 idxmap={i+j:k+j for i,k,n in matches for j in range(n)}
 out={}
 for phrase in story[int(row['id'])-1]['beats']:
  k=expected.find(phrase)
  if k<0:out[phrase]=duration*.5;continue
  candidates=[idxmap[j] for j in range(k,min(len(expected),k+len(phrase))) if j in idxmap]
  out[phrase]=round(times[candidates[0]],2) if candidates and times else round(duration*k/max(1,len(expected)),2)
 return out
def caption_at(i,t,beats):
 # Subtitle splitting only at actual clause/semantic anchors.
 choices=[
 [('个人智能体和聊天机器人',0),('有什么区别？',beats.get('区别',2.7)-.6)],
 [('一个典型的聊天任务',0),('到回答问题就结束了',beats.get('回答问题',1.5)-.15)],
 [('而智能体会围绕目标',0),('调用工具，检查结果',beats.get('调用工具',2)),('再决定下一步',beats.get('下一步',4.5)-.55)],
 [('比如，从十二条虚构的企业记录里',0),('筛选出符合条件的三条',beats.get('筛选',3.4))],
 [('它先读取数据',0),('再检查招聘需求和联系方式',beats.get('检查',1.5)),('最后生成名单',beats.get('生成名单',4.5)-.4)],
 [('然后核对名单是否达标',0),('没有达标，就返回上一步继续找',beats.get('返回',3.0)-.65)],
 [('所以，智能体的价值',0),('不只是回答得聪明',beats.get('回答',2.8)-.6),('而是把任务推进到可验收的结果',beats.get('任务',4.3)-.3)]
 ][i]
 return next((s for s,a in reversed(choices) if t>=a),choices[0][0])
def frame(i,t,dur,B):
 dark=i in (0,2,5,6);im=m.bg(dark).copy();header(im,i,dark)
 get=lambda k,default:B.get(k,default)
 if i==0:
  animtxt(im,'个人智能体',37,65,81,t,get('个人智能体',0),CREAM)
  txt(im,'PERSONAL AGENT',44,163,25,GOLD,'en')
  # Two different forms: a one-off conversation and a working system.
  z=q(t,get('聊天机器人',1.2),.6);x=40
  if z>0:
   y=239+18*(1-z);panel(im,(x,y,x+385,y+190),'#30382f','#676c59')
   txt(im,'聊天机器人',x+23,y+14,32,CREAM)
   for j in range(2):
    u=q(t,get('聊天机器人',1.2)+.25+j*.3)
    rect(im,(x+27+j*31,y+71+j*47,x+27+j*31+int(260*u),y+106+j*47),'#6a7460',r=9)
    if u>.4:line(im,[(x+40+j*31,y+88+j*47),(x+18+j*31+int(260*u),y+88+j*47)],'#e1dac2')
  z=q(t,.3,.6);x=527;y=239
  if z>0:
   panel(im,(x,y,x+390,y+190),'#30382f','#676c59')
   txt(im,'个人智能体',x+23,y+14,32,CREAM)
   cx,cy=x+198,y+125;d=ImageDraw.Draw(im)
   d.ellipse((cx-128,cy-50,cx+128,cy+50),outline=GOLD,width=2)
   rect(im,(cx-44,cy-25,cx+44,cy+25),'#d7bd86',r=7);txt(im,'目标',cx,cy-18,29,INK,center=True)
   for j in range(3):
    a=t*1.7+j*math.tau/3;px=cx+128*math.cos(a);py=cy+50*math.sin(a);d.ellipse((px-4,py-4,px+4,py+4),fill='#eed4a1')
  animtxt(im,'？',455,179,70,t,get('区别',2.6)-.35,GOLD,'cn')
 elif i==1:
  txt(im,'回答问题',37,65,63,INK)
  txt(im,'A TYPICAL CHAT',43,144,23,GRAY,'en')
  z=q(t,.25);x=70;y=203+20*(1-z);panel(im,(x,y,594,y+81),'#f9f4e7','#b6ab93');txt(im,'用户：帮我想一个办法。',x+20,y+19,29,INK,'sans',z)
  a=get('回答问题',1.4);z=q(t,a,.7);y=316+20*(1-z)
  if z>0:
   panel(im,(232,y,797,y+91),'#e7d9b7','#b7a27e')
   txt(im,'模型：这里有几个建议……',253,y+23,30,INK,'sans',z)
   arrow(im,(358,285),(358,312),GRAY)
  z=q(t,get('结束',3.1),.55)
  if z>0:
   rect(im,(676,104,914,178),'#b33d4d',r=8)
   txt(im,'一次回答',795,114,36,CREAM,center=True,alpha=z)
   txt(im,'END',795,151,16,CREAM,'en',z,center=True)
   line(im,[(58,450),(58+844*z,450)],RED,3)
 elif i==2:
  animtxt(im,'不是一问一答',37,65,52,t,0,CREAM);animtxt(im,'而是一个执行闭环',37,130,57,t,.68,GOLD)
  cx,cy=608,319;rx,ry=230,116
  d=ImageDraw.Draw(im)
  d.arc((cx-rx,cy-ry,cx+rx,cy+ry),-90,-90+360*q(t,.48,1.5),fill='#c4ac78',width=3)
  for k in range(3):
   a=t*1.4+k*math.tau/3;px=cx+rx*math.cos(a);py=cy+ry*math.sin(a)
   d.ellipse((px-4,py-4,px+4,py+4),fill=GOLD)
  z=q(t,get('目标',1.5));
  if z>0:
   rect(im,(cx-68*z,cy-37*z,cx+68*z,cy+37*z),'#c9ad75',r=8);txt(im,'目标',cx,cy-22,43,INK,center=True,alpha=z)
  nodes=[('调用工具',cx,cy-ry,get('调用工具',2)),('执行动作',cx+rx,cy,get('调用工具',2)+.42),('检查结果',cx,cy+ry,get('检查结果',3.6)),('下一步',cx-rx,cy,get('下一步',5.3))]
  for k,(name,x,y,a) in enumerate(nodes):
   z=q(t,a,.5)
   if z>0:
    panel(im,(x-69,y-20,x+69,y+24),'#364335','#8f9175',6);txt(im,name,x,y-14,22,CREAM,'sans',z,center=True)
  # Left side: running state rather than repeated text.
  for j,(s,a) in enumerate([('有目标',get('目标',1.5)),('能执行',get('调用工具',2)),('会反馈',get('检查结果',3.6))]):
   z=q(t,a)
   if z>0:
    rect(im,(39,255+j*61,51,284+j*61),GOLD);txt(im,s,67,249+j*61,34,CREAM,alpha=z)
 elif i==3:
  animtxt(im,'从 12 条记录开始',36,64,59,t,.05,INK);animtxt(im,'EXAMPLE  /  SYNTHETIC DATA',41,136,18,t,.45,GRAY,'en')
  # Actual 12 rows in the local fixture, shown in a table.
  for j,r in enumerate(data['records']):
   x=42+(j%4)*221;y=207+(j//4)*75
   z=q(t,.5+j*.13,.35)
   if z<=0:continue
   panel(im,(x,y+8*(1-z),x+207,y+58+8*(1-z)),'#f9f5e9','#b8ac95',5)
   txt(im,r['id'],x+11,y+9,27,INK,'en',alpha=z)
   # Data field icons; not actual business/contact details.
   for k,ok in enumerate([r['hiring'],r['contact']]):
    xx=x+111+k*42;rect(im,(xx,y+16,xx+28,y+42),'#c1d4bb' if ok else '#e3d9c5',r=4)
    txt(im,'✓' if ok else '—',xx+14,y+13,21,GREEN if ok else GRAY,'sans',center=True)
  z=q(t,get('筛选',3.7),.5)
  if z>0:
   pill(im,44,443,'招聘需求',True,145);pill(im,204,443,'联系方式',True,145)
   txt(im,'目标：3 条',903,442,31,RED,center=False,maxw=1) if False else txt(im,'目标：3 条',835,443,31,RED,center=True,alpha=q(t,get('三条',5.04),.55))
  txt(im,'虚构记录 · 实际运行筛选',36,175,17,GRAY,'sans')
  # Sweep the criterion across the actual records; failed rows visually recede.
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
 elif i==4:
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
 elif i==5:
  txt(im,'交付之前，先验收',37,65,63,CREAM)
  txt(im,'VERIFY BEFORE DELIVERY',43,142,22,GOLD,'en')
  a=get('核对',.3);z=q(t,a)
  if z>0:
   panel(im,(45,207,461,447),'#354034','#7a826b',7);txt(im,'名单验收',64,220,29,CREAM)
   for j,s in enumerate(['数量 = 3 条','招聘需求 = 是','联系方式 = 是']):
    u=q(t,a+.18+j*.35);txt(im,s,68,273+j*49,24,CREAM,'sans',u)
    if u>.5:txt(im,'✓',413,272+j*49,25,GOLD,'sans',u,center=True)
  b=get('返回',3);z=q(t,b-.7)
  if z>0:
   panel(im,(540,207,911,447),'#30362e','#717763',7)
   txt(im,'如果没有达标',559,221,29,CREAM,alpha=z)
   h=q(t,b-.25,.7);rect(im,(562,266,562+318*h,286),'#806848',r=5)
   if h>.4:txt(im,'条件不足 → 补充输入',721,267,15,CREAM,'sans',center=True,alpha=h)
   d=ImageDraw.Draw(im);cx,cy=721,350;r=55
   z2=q(t,b-.4,1.25);d.arc((cx-r,cy-r,cx+r,cy+r),-60,-60+280*z2,fill=GOLD,width=4)
   aa=math.radians(-60+280*z2);px=cx+r*math.cos(aa);py=cy+r*math.sin(aa);arrow(im,(px+15,py+11),(px,py),GOLD,3)
   txt(im,'返回',cx,cy-15,30,GOLD,center=True,alpha=q(t,b-.1,.6))
   animtxt(im,'补充记录 → 再筛选',559,412,21,t,get('继续找',4.46),GOLD,'sans')
   k=q(t,get('继续找',4.46)-.15,1.05);line(im,[(540,435),(540-76*k,435)],GOLD,4)
   if k>.15:
    rect(im,(64,396,64+367*k,431),'#547252',r=5)
    txt(im,'本次通过',247,401,21,CREAM,'sans',alpha=k,center=True)
  txt(im,'本次示例已达标；右侧为未达标时的流程',43,466,15,'#b9baa6','sans')
 else:
  animtxt(im,'智能体的价值',37,65,65,t,0,CREAM);animtxt(im,'FROM ANSWER TO OUTCOME',43,143,23,t,.6,GOLD,'en')
  a=get('回答',2.2);z=q(t,max(.6,a-1.4),.9)
  if z>0:
   panel(im,(45,224,302,410),'#353c33','#757763',8);txt(im,'一个回答',173,237,34,CREAM,center=True)
   for j in range(4):
    u=q(t,max(.6,a-1.4)+.35*j,.65);line(im,[(72,296+j*20),(72+(194-j%2*30)*u,296+j*20)],'#a5ad96',5)
   h=q(t,a,.72);rect(im,(56,369,56+235*h,398),'#74684e',r=5)
   if h>.3:txt(im,'仅给出建议',173,370,19,CREAM,'sans',center=True,alpha=h)
  b=get('任务',3.7);z=q(t,b-.4,.8)
  if z>0:
   arrow(im,(330,320),(330+153*z,320),GOLD,4)
   # Deliverable: actual resulting IDs, not a fake claim.
   panel(im,(527,208,914,432),'#e9dcc0','#b7a077',9)
   txt(im,'可验收的结果',547,225,39,INK)
   for j,rid in enumerate(data['matched_ids']):
    u=q(t,b+.35+j*.46,.4)
    if u>0:
     txt(im,rid,554,286+j*40,25,INK,'en',u);txt(im,'✓',854,284+j*40,26,GREEN,'sans',u,center=True)
   z=q(t,get('可验收的结果',5.12)+.5,.55)
   if z>0:rect(im,(547,409,547+347*z,421),GREEN,r=4)
  animtxt(im,'把事情做完。',39,453,36,t,get('可验收的结果',5.0)-.3,GOLD)
 cap(im,caption_at(i,t,B),dark);return im
def run(a):subprocess.run([str(x) for x in a],check=True)
def hashf(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def probe(p):
 return json.loads(subprocess.check_output([str(FP),'-v','error','-show_entries','stream=codec_name,nb_frames,width,height,duration,sample_rate:format=duration','-of','json',str(p)]))
def main():
 qa=json.loads((V/'asr.json').read_text());assert len(qa)==7
 state=[];script_hash=hashf(Path(__file__))
 for i,row in enumerate(qa):
  p=V/row['file'];d=O/row['id'];d.mkdir(exist_ok=True)
  with wave.open(str(p)) as a:sr=a.getframerate();dur=a.getnframes()/sr
  assert sr==24000;n=math.ceil(dur*30)+10;B=cue_positions(row,dur)
  key=dict(script=script_hash,voice=hashf(p),data=hashf(HERE/'example-result.json'),frames=n,beats=B)
  file=d/'visual.mp4';cp=d/'checkpoint.json'
  if i != 5 and not cp.exists():
   import shutil
   old=HERE.parent/'out/v06'/row['id']
   for nm in ['visual.mp4','audio.wav','qa.log']:shutil.copy2(old/nm,d/nm)
   oldqa=json.loads((old/'checkpoint.json').read_text());assert oldqa['key']['voice']==key['voice'] and oldqa['frames']==n
   oldqa.update(key=key,reused='v06 identical unchanged frame/audio');cp.write_text(json.dumps(oldqa,ensure_ascii=False,indent=2))
  if not(file.is_file() and cp.is_file() and json.loads(cp.read_text()).get('key')==key):
   proc=subprocess.Popen([str(FF),'-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size','960x540','-framerate','30','-i','-','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-video_track_timescale','15360',str(file)],stdin=subprocess.PIPE)
   for f in range(n):proc.stdin.write(frame(i,min(f/30,dur),dur,B).tobytes())
   proc.stdin.close();assert proc.wait()==0
   assert int(probe(file)['streams'][0]['nb_frames'])==n
   run([FF,'-v','error','-threads','2','-i',file,'-f','null','-'])
   run([FF,'-y','-v','error','-i',p,'-af',f'apad,atrim=end_sample={n*800}','-ac','1','-ar','24000','-c:a','pcm_s16le',d/'audio.wav'])
   with (d/'qa.log').open('w') as f:subprocess.run([str(FF),'-hide_banner','-i',str(file),'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-an','-f','null','-'],stdout=f,stderr=f,check=True)
   s=(d/'qa.log').read_text();r=dict(key=key,id=row['id'],seconds=dur,frames=n,decode='pass',black=s.count('black_start:'),freeze=s.count('lavfi.freezedetect.freeze_start:'),asr_match=row['score'],status='rendered-needs-user-listening')
   cp.write_text(json.dumps(r,ensure_ascii=False,indent=2))
  else:r=json.loads(cp.read_text())
  for j,z in enumerate([.12,.50,.88]):frame(i,dur*z,dur,B).save(d/f'state-{j}.png')
  state.append(r);(O/'modules.json').write_text(json.dumps(state,ensure_ascii=False,indent=2));print(row['id'],n,'black',r['black'],'freeze',r['freeze'],'ASR',row['score'],flush=True)
 for typ,ext in [('visual','mp4'),('audio','wav')]:
  (O/f'{typ}.txt').write_text(''.join(f"file '{x['id']}/{typ}.{ext}'\n" for x in state))
  run([FF,'-y','-v','error','-f','concat','-safe','0','-i',O/f'{typ}.txt','-c','copy',O/f'{typ}.{ext}'])
 out=O/'personal-agent-faceless-v07.mp4'
 run([FF,'-y','-v','error','-i',O/'visual.mp4','-i',O/'audio.wav','-map','0:v:0','-map','1:a:0','-af','loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=mono,aresample=24000','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',out])
 run([FF,'-v','error','-threads','2','-i',out,'-f','null','-'])
 with (O/'qa.log').open('w') as f:subprocess.run([str(FF),'-hide_banner','-i',str(out),'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-af','ebur128=peak=true','-f','null','-'],stdout=f,stderr=f,check=True)
 s=(O/'qa.log').read_text();j=probe(out);j.update(frames=sum(r['frames'] for r in state),decode='pass',black_events=s.count('black_start:'),freeze_events=s.count('lavfi.freezedetect.freeze_start:'),synthetic_example=True,modules=7,voice_identity='requires user listening',asr_match=[r['asr_match'] for r in state]);assert int(j['streams'][0]['nb_frames'])==j['frames']
 (O/'qa.json').write_text(json.dumps(j,ensure_ascii=False,indent=2))
 for group in [range(0,4),range(4,7)]:
  sheet=Image.new('RGB',(960,180*len(group)))
  for k,i in enumerate(group):
   for z in range(3):
    a=Image.open(O/story[i]['id']/f'state-{z}.png');a.thumbnail((320,180));sheet.paste(a,(z*320,k*180))
  sheet.save(O/f'comparison-{group.start+1}.jpg',quality=93)
 print(json.dumps(j,ensure_ascii=False),flush=True);print(s[s.rfind('Integrated loudness:'):],flush=True)
if __name__=='__main__':main()

