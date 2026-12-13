import json,subprocess,re,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=R/'xiaopu-native/template';O=T/'out/full-review-r13';O.mkdir(exist_ok=True);(O/'segments').mkdir(exist_ok=True)
FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe';N=12647
rough=R/'workflow/08-rough/harness-full-animatic-r01.mp4';native=T/'out/harness-native/full-r02';key=T/'out/key-reel-r13/visual.mp4';orig=R/'source/original.mp4'
def probe(p):
 return json.loads(subprocess.check_output([str(FP),'-v','error','-show_streams','-show_format','-of','json',str(p)]))
def v(p):
 return next(x for x in probe(p)['streams'] if x['codec_type']=='video')
def run(args):
 with (O/'build.log').open('a') as log:subprocess.run([str(x) for x in args],stdout=log,stderr=subprocess.STDOUT,check=True)
def valid(p,n):
 if not p.is_file():return False
 try:q=v(p);return int(q['nb_frames'])==n and q['avg_frame_rate']=='30/1'
 except:return False
assert valid(key,1343), "R13 visual reel missing/invalid"
sources=[dict(a=2989,b=3128,path=str(T/'out/full-review-r11/chapter2-repair.mp4'),offset=0,kind='chapter2-repair')]
offset=0
for a,b in [(922,1036),(1036,1320),(3737,3910),(1320,1466),(593,782),(8605,8819),(7168,7391)]:
 sources.append(dict(a=a,b=b,path=str(key),offset=offset,kind='R13'));offset+=b-a
for j in json.loads((native/'plan.json').read_text()):
 p=native/j['file']
 if valid(p,j['frames']):
  sources.append(dict(a=j['a'],b=j['b'],path=str(p),offset=0,kind='native-r02' if j['kind']!='live' else 'retained-host'))
sources.append(dict(a=0,b=N,path=str(rough),offset=0,kind='rough-r01'))
bound=sorted({0,N}|{s[k] for s in sources for k in ('a','b')})
jobs=[]
for a,b in zip(bound,bound[1:]):
 s=next(s for s in sources if s['a']<=a and s['b']>=b)
 start=s['offset']+a-s['a']
 if jobs and jobs[-1]['path']==s['path'] and jobs[-1]['start']+jobs[-1]['b']-jobs[-1]['a']==start and jobs[-1]['b']==a and jobs[-1]['kind']==s['kind']:
  jobs[-1]['b']=b
 else:jobs.append(dict(a=a,b=b,path=s['path'],start=start,kind=s['kind']))
(O/'timeline.json').write_text(json.dumps(jobs,indent=2))
old=T/'out/full-review-r11'
old_jobs=json.loads((old/'timeline.json').read_text())
coverage={}
for i,j in enumerate(jobs):
 n=j['b']-j['a'];coverage[j['kind']]=coverage.get(j['kind'],0)+n
 dst=O/'segments'/f'{i:03d}.mp4'
 if j['kind']!='R13' and not valid(dst,n):
  for k,oldj in enumerate(old_jobs):
   if (j['a'],j['b'],j['kind'],j['start'])==(oldj['a'],oldj['b'],oldj['kind'],oldj['start']) and valid(old/'segments'/f'{k:03d}.mp4',n):
    os.link(old/'segments'/f'{k:03d}.mp4',dst);break
 if not valid(dst,n):
  run([FF,'-y','-v','error','-threads','2','-ss',f"{j['start']/30:.9f}",'-i',j['path'],'-map','0:v:0','-an','-vf','scale=960:540:flags=lanczos,setsar=1,fps=30','-frames:v',n,'-c:v','libx264','-threads','2','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-video_track_timescale','15360',dst])
 assert valid(dst,n), f'bad segment {i}'
 print(i+1,len(jobs),j['kind'],j['a'],j['b'],flush=True)
(O/'concat.txt').write_text(''.join(f"file 'segments/{i:03d}.mp4'\n" for i in range(len(jobs))))
out=O/'harness-full-review-r13.mp4'
run([FF,'-y','-v','error','-f','concat','-safe','0','-i',O/'concat.txt','-i',orig,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])
assert valid(out,N)
run([FF,'-v','error','-threads','2','-i',out,'-f','null','-'])
def audio_hash(p):
 return subprocess.check_output([str(FF),'-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
same=audio_hash(orig)==audio_hash(out);assert same
with (O/'qa.log').open('w') as log:subprocess.run([str(FF),'-hide_banner','-threads','2','-i',str(out),'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-an','-f','null','-'],stdout=log,stderr=subprocess.STDOUT,check=True)
log=(O/'qa.log').read_text()
report=dict(duration=float(probe(out)['format']['duration']),frames=N,width=960,height=540,fps=30,coverage_frames=coverage,coverage_seconds={k:round(n/30,3) for k,n in coverage.items()},audio_original_hash_match=same,decode='pass',black_events=len(re.findall('black_start:',log)),freeze_events=len(re.findall('lavfi.freezedetect.freeze_start:',log)),status='hybrid review assembly, NOT final 100-point film; older rough baseline upscaled with repeated frames')
(O/'qa-summary.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
run([FF,'-y','-v','error','-i',out,'-vf','fps=1/10,scale=240:135,tile=6x8:padding=4:margin=4','-frames:v','1','-update','1',O/'contact.jpg'])

