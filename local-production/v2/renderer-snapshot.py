#!/usr/bin/env python3
"""Configurable source-footage renderer. This is technical scaffolding, not a style preset."""
import argparse,json,pathlib,subprocess,math
ROOT=pathlib.Path(__file__).resolve().parent
FF=pathlib.Path('$HOME/Downloads/ai视频/runtime/bin/ffmpeg')
FONT=pathlib.Path('/System/Library/Fonts/STHeiti Medium.ttc')
def run(args):
 subprocess.run(['nice','-n','10',str(FF),'-nostdin','-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def txtfilter(text,path,x,y,size,color='white',enable=None):
 path.write_text(text)
 v=f"drawtext=fontfile='{FONT}':textfile='{path}':expansion=none:fontsize={size}:fontcolor={color}:borderw=1:bordercolor=black@0.35:x={x}:y={y}"
 return v+(f":enable='{enable}'" if enable else '')
def wrap(s,n):return '\n'.join(s[i:i+n] for i in range(0,len(s),n))
def render(plan_path,output):
 plan=json.loads(plan_path.read_text());out=output.resolve();out.parent.mkdir(parents=True,exist_ok=True)
 work=out.parent/(out.stem+'-work');work.mkdir(exist_ok=True)
 cfg={'width':720,'height':1280,'fps':30,'speaker_height':680,'crop':'1140:1080:150:680','background':'0x090b11','headline_y':115,'labels_y':400,'subtitle_y':880,'font_size':30}
 cfg.update(plan.get('canvas',{}));w,h,fps=cfg['width'],cfg['height'],cfg['fps'];sh=cfg['speaker_height']
 source=plan.get('source_path',json.loads((ROOT.parent/'source/source-timeline.json').read_text())['source_path'])
 timeline=json.loads(pathlib.Path(plan.get('subtitle_path',ROOT.parent/'source/source-timeline.json')).read_text())['segments']
 mapped=[];clock=[];offset=0;parts=[]
 for i,s in enumerate(plan['segments']):
  start=float(s['source_start']);end=float(s['source_end']);assert 0<=start<end
  frames=round((end-start)*fps);assert frames>0;duration=frames/fps
  kind=s.get('visual_kind','talking_head');labels=s.get('visual_labels',[])
  crop=s.get('crop',cfg['crop'])
  if kind=='talking_head' and s.get('portrait_mode',cfg.get('portrait_mode'))=='full':
   fullcrop=s.get('portrait_crop',cfg.get('portrait_crop','1068:1900:186:650'))
   portrait=f"[0:v]setpts=PTS-STARTPTS,fps={fps},crop={fullcrop},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1"
   if s.get('mask_mode',cfg.get('mask_mode'))=='blur':
    graph=portrait+f",split[full][strip];[strip]crop={w}:150:0:800,boxblur=35:3[mask];[full][mask]overlay=0:800[base];"
   else:graph=portrait+f",drawbox=x=0:y=800:w={w}:h=150:color=0x090b11:t=fill[base];"
  elif kind=='talking_head':
   graph=f"[0:v]setpts=PTS-STARTPTS,fps={fps},crop={crop},split=2[bgsrc][fgsrc];[bgsrc]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=28:2,eq=brightness=-0.10[bg];[fgsrc]scale={w}:-2[fg];[bg][fg]overlay=0:230,setsar=1[base];"
  else:
   # Small real moving portrait with circular alpha mask, on black graph canvas.
   graph=f"[0:v]setpts=PTS-STARTPTS,fps={fps},crop=850:850:250:610,scale=154:154,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte((X-77)*(X-77)+(Y-77)*(Y-77),74*74),255,0)'[pip];color=c={cfg['background']}:s={w}x{h}:r={fps}:d={duration}[bg];[bg][pip]overlay={w-194}:90,setsar=1[base];"
  filters=[]
  filters.append(txtfilter(wrap(s.get('headline',''),13),work/f'{i}-headline.txt',55,cfg['headline_y'],38,'white' if kind=='talking_head' else '0xf29468',f'lt(t,{float(s.get("headline_duration",duration)):.3f})'))
  colors=['0xf28c60','0x77dba5','0xb7a0f2','0x77dba5']
  if kind!='talking_head':
   for j,label in enumerate(labels[:6]):
    if kind=='contrast':
     bw=270;bh=150;x=55+(j%2)*335;y=320+(j//2)*175
    elif kind=='chain':
     cols=min(len(labels),4) if len(labels)<=4 else 3
     bw=round(600/cols)-20;bh=150;x=50+((cols-1-j%cols) if (j//cols)%2 else j%cols)*round(630/cols);y=390+(j//cols)*230
    else:
     bw=580;bh=65 if len(labels)>4 else 100;x=70;y=300+j*(85 if len(labels)>4 else 125)
    col=colors[j%4];times=s.get('label_times',[])
    reveal=float(times[j]) if j<len(times) else min(j*0.2,duration/3)
    en=f'gte(t,{max(0,reveal):.3f})'
    filters.append(f"drawbox=x={x}:y={y}:w={bw}:h={bh}:color={col}:t=2:enable='{en}'")
    filters.append(txtfilter(wrap(str(label),max(3,(bw-35)//28)),work/f'{i}-label{j}.txt',x+18,y+30,28,col,en))
    if kind=='steps' and j<len(labels)-1:
     filters.append(txtfilter('↓',work/f'{i}-arrow{j}.txt',w//2-12,y+bh+4,29,'0x7e8796',en))
    elif kind=='chain' and j<len(labels)-1 and j%cols<cols-1:
     filters.append(txtfilter('←' if (j//cols)%2 else '→',work/f'{i}-arrow{j}.txt',x-35 if (j//cols)%2 else x+bw+7,y+70,28,'0x7e8796',en))
    elif kind=='chain' and j<len(labels)-1:
     filters.append(txtfilter('↓',work/f'{i}-arrow{j}.txt',x+bw//2-12,y+bh+20,28,'0x7e8796',en))
  for j,c in enumerate(timeline):
   a=max(start,float(c['start']));b=min(start+duration,float(c['end']),end)
   if b<=a:continue
   local_a=a-start;local_b=b-start
   filters.append(txtfilter(wrap(c['text'],18),work/f'{i}-sub{j}.txt','(w-text_w)/2',cfg['subtitle_y'],cfg['font_size'],enable=f'gte(t,{local_a:.6f})*lt(t,{local_b:.6f})'))
   mapped.append({'start':offset+local_a,'end':offset+local_b,'text':c['text'],'source_start':a,'source_end':b})
  part=work/f'part-{i:03}.mov';parts.append(part)
  run(['-threads','2','-ss',start,'-i',source,'-t',duration+0.001,'-filter_complex',graph+'[base]'+','.join(filters)+f',tpad=stop_mode=clone:stop_duration=0.1,trim=end_frame={frames},setpts=PTS-STARTPTS[vout]','-map','[vout]','-map','0:a:0','-filter_complex_threads','1','-af',f'aresample=48000,apad,atrim=end_sample={round(duration*48000)},asetpts=PTS-STARTPTS'+(',alimiter=limit=0.891:level=false:latency=true' if cfg.get('limit_audio',False) else ''),'-c:v','libx264','-preset','fast','-crf','20','-threads','2','-pix_fmt','yuv420p','-c:a','pcm_s16le',part])
  clock.append({'segment':i,'source_start':start,'requested_source_end':end,'effective_source_end':start+duration,'output_start':offset,'output_end':offset+duration,'frames':frames,'visual_kind':s.get('visual_kind','cards')});offset+=duration
 concat=work/'concat.txt';concat.write_text(''.join("file '"+str(p).replace("'","'\\''")+"'\n" for p in parts))
 run(['-f','concat','-safe','0','-i',concat,'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out])
 (work/'mapped-subtitles.json').write_text(json.dumps(mapped,ensure_ascii=False,indent=2))
 (work/'actual-clock.json').write_text(json.dumps({'duration':offset,'canvas':cfg,'segments':clock},ensure_ascii=False,indent=2))
 print(out)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('plan',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args();render(a.plan,a.output)
