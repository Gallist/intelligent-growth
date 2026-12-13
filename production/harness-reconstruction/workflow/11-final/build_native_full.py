import json,subprocess,os,time,re,sys,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[2]
T=R/'xiaopu-native/template'; O=T/'out/harness-native/full-r02'; O.mkdir(parents=True,exist_ok=True)
FF=R/'binaries/ffmpeg'; FP=R/'binaries/ffprobe'
S=json.loads((R/'workflow/05-storyboard/shots.json').read_text()); N=12647
live=[(s['from'],min(N,s['to'])) for s in S if s['kind']=='live']
bounds=sorted(set([0,N,590,1317]+[v for p in live for v in p]+[min(N,x['from']) for x in S if x['from']>1317 and x['kind']=='chapter']))
# split long regions on shot boundaries, limiting chunk cost while keeping all actual animation frames
B=[bounds[0]]
for a,b in zip(bounds,bounds[1:]):
 while b-a>1000:
  cand=[s['from'] for s in S if a+450<s['from']<=a+1000]
  k=max(cand) if cand else a+900
  B.append(k);a=k
 B.append(b)
jobs=[]
for i,(a,b) in enumerate(zip(B,B[1:]),1):
 kind='live' if any(a>=l and b<=h for l,h in live) else 'reuse' if a>=590 and b<=1317 else 'native'
 jobs.append(dict(i=i,a=a,b=b,frames=b-a,kind=kind,file=f'seg-{i:02}-{a:05}-{b:05}.mp4'))
(O/'plan.json').write_text(json.dumps(jobs,indent=2))
def state(phase,**kw):
 obj=dict(phase=phase,updated=time.strftime('%Y-%m-%d %H:%M:%S'),total_jobs=len(jobs),total_frames=N,**kw)
 tmp=O/'state.tmp';tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False));tmp.replace(O/'state.json')
 print(json.dumps(obj,ensure_ascii=False),flush=True)
def run(args,log=None,cwd=R):
 with open(log,'a') if log else open(os.devnull,'w') as f:
  subprocess.run([str(x) for x in args],cwd=cwd,stdout=f,stderr=subprocess.STDOUT,check=True)
def valid(p,n):
 if not p.exists():return False
 try:
  q=json.loads(subprocess.check_output([str(FP),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,avg_frame_rate,codec_name','-of','json',str(p)]))['streams'][0]
  return int(q['nb_frames'])==n and q['width']==960 and q['height']==540 and q['avg_frame_rate']=='30/1' and q['codec_name']=='h264'
 except:return False
def guard():
 while True:
  m=subprocess.check_output(['memory_pressure'],text=True)
  q=re.search(r'System-wide memory free percentage:\s*(\d+)%',m)
  if not q or int(q[1])>=25:return
  state('MEMORY_PAUSE',memory_free_pct=int(q[1]),completed=sum(valid(O/j['file'],j['frames']) for j in jobs))
  time.sleep(60)
def normalize(src,dest,n,seek=None):
 args=[FF,'-y','-loglevel','error','-threads','2']
 if seek is not None:args+=['-ss',f'{seek:.9f}']
 args+=['-i',src,'-map','0:v:0','-an','-vf','scale=960:540:flags=lanczos,setsar=1,fps=30','-frames:v',str(n),'-c:v','libx264','-threads','2','-preset','fast','-crf','19','-pix_fmt','yuv420p','-video_track_timescale','15360',dest]
 run(args,O/'encode.log')
def main():
 state('RUNNING',completed=0)
 for j in jobs:
  p=O/j['file']; n=j['frames'];a=j['a'];b=j['b']
  if valid(p,n):continue
  guard()
  state('RENDERING',job=j,completed=sum(valid(O/z['file'],z['frames']) for z in jobs),completed_frames=sum(z['frames'] for z in jobs if valid(O/z['file'],z['frames'])))
  tmp=O/(p.stem+'.tmp.mp4')
  if j['kind']=='live':
   normalize(R/'source/original.mp4',tmp,n,a/30)
  elif j['kind']=='reuse':
   normalize(T/'out/harness-native/visual-001.mp4',tmp,n,(a-590)/30)
  else:
   raw=O/(p.stem+'.raw.mp4')
   if not valid(raw,n):
    run(['bash',T.parent/'scripts/render.sh','--project',T,'--entry','src/harness-entry.tsx','--composition','HarnessNative','--output',raw,f'--frames={a}-{b-1}','--scale=0.5','--muted','--image-format=jpeg','--jpeg-quality=92','--browser-executable=/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'],O/(p.stem+'.render.log'),T)
   if not valid(raw,n):raise RuntimeError('Native render frame count mismatch: '+str(raw))
   normalize(raw,tmp,n)
  if not valid(tmp,n):raise RuntimeError('Segment validation failed: '+str(tmp))
  run([FF,'-v','error','-threads','2','-i',tmp,'-f','null','-'],O/'decode.log')
  tmp.replace(p)
  state('SEGMENT_VERIFIED',job=j,completed=sum(valid(O/z['file'],z['frames']) for z in jobs),completed_frames=sum(z['frames'] for z in jobs if valid(O/z['file'],z['frames'])))
 state('ASSEMBLING',completed=len(jobs))
 (O/'concat.txt').write_text(''.join("file '"+j['file']+"'\n" for j in jobs))
 final=O/'harness-native-full-r02.mp4'
 run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',O/'concat.txt','-i',R/'source/original.mp4','-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',final],O/'mux.log')
 if not valid(final,N):raise RuntimeError('Final frame count or format mismatch')
 run([FF,'-v','error','-threads','2','-i',final,'-f','null','-'],O/'final-decode.log')
 state('QA',completed=len(jobs),file=str(final))
 def ah(p):
  return subprocess.check_output([str(FF),'-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
 ah0,ah1=ah(R/'source/original.mp4'),ah(final)
 if ah0!=ah1:raise RuntimeError('Audio content hash mismatch')
 probe=json.loads(subprocess.check_output([str(FP),'-v','error','-show_streams','-show_format','-of','json',str(final)]))
 (O/'probe.json').write_text(json.dumps(probe,indent=2))
 run([FF,'-hide_banner','-threads','2','-i',final,'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-af','ebur128=peak=true','-f','null','-'],O/'qa-scan.log')
 run([FF,'-y','-loglevel','error','-i',final,'-vf','fps=1/10,scale=240:135,tile=6x8:padding=4:margin=4','-frames:v','1','-update','1',O/'contact.jpg'],O/'qa-contact.log')
 log=(O/'qa-scan.log').read_text()
 result=dict(file=str(final),duration=float(probe['format']['duration']),frames=N,width=960,height=540,fps=30,native_generated_frames=sum(j['frames'] for j in jobs if j['kind']!='live'),retained_live_frames=sum(j['frames'] for j in jobs if j['kind']=='live'),audio_sha256_match=True,audio_sha256=ah1,decode_pass=True,black_events=len(re.findall(r'black_start:',log)),freeze_events=len(re.findall(r'lavfi.freezedetect.freeze_start:',log)),quality_status='full-length native render; artistic review pending')
 (O/'qa-summary.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
 state('COMPLETE',completed=len(jobs),result=result)
try:main()
except Exception as e:
 state('FAILED',error=repr(e));raise

