"""Render or restore one module at a time; validated outputs are immutable checkpoints.
Usage: python tools/render_modules_r15.py seed
       python tools/render_modules_r15.py render data
       python tools/render_modules_r15.py assemble
"""
import json,subprocess,sys,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=R/'xiaopu-native/template';O=T/'out/key-reel-r15';D=O/'modules';D.mkdir(parents=True,exist_ok=True)
FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'
S=T/'out/key-reel-r14/visual.mp4'
names=['car','loop','outer','evidence','type','data','flow'];counts=[114,284,173,146,189,214,223]
starts=[sum(counts[:i]) for i in range(7)]
def run(cmd,log=None):
 if log:
  with log.open('w') as f:subprocess.run([str(x) for x in cmd],stdout=f,stderr=subprocess.STDOUT,check=True)
 else:subprocess.run([str(x) for x in cmd],check=True)
def validate(path,n):
 p=json.loads(subprocess.check_output([str(FP),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,avg_frame_rate','-of','json',str(path)]))['streams'][0]
 assert int(p['nb_frames'])==n and p['avg_frame_rate']=='30/1' and (p['width'],p['height'])==(960,540),p
 run([FF,'-v','error','-threads','2','-i',path,'-f','null','-'])
 return p
def checkpoint(i,src,mode):
 name=names[i];target=D/(name+'.mp4');tmp=D/(name+'.tmp.mp4')
 if target.exists():
  validate(target,counts[i]);print(name,'already validated',flush=True);return
 cmd=[FF,'-y','-v','error','-threads','2','-ss',str(starts[i]/30 if mode=='seed-r14' else 0),'-i',src,'-map','0:v:0','-an','-frames:v',counts[i],'-c:v','libx264','-threads','2','-preset','fast','-crf','16','-pix_fmt','yuv420p','-r','30','-video_track_timescale','15360',tmp]
 run(cmd);p=validate(tmp,counts[i]);tmp.rename(target)
 (D/(name+'.json')).write_text(json.dumps(dict(module=name,mode=mode,frames=counts[i],start=starts[i],sha256=hashlib.sha256(target.read_bytes()).hexdigest(),probe=p,decode='pass'),indent=2))
 print(name,'checkpoint complete',flush=True)
mode=sys.argv[1]
if mode=='seed':
 for i in range(7):
  if names[i]!='data':checkpoint(i,S,'seed-r14')
elif mode=='render':
 name=sys.argv[2];i=names.index(name);target=D/(name+'.mp4')
 if target.exists():validate(target,counts[i]);print(name,'checkpoint exists');sys.exit(0)
 raw=D/(name+'.render.mp4')
 run(['bash',T.parent/'scripts/render.sh','--project',T,'--entry','src/key-r15-entry.tsx','--composition','HarnessKeyR15','--output',raw,'--frames='+str(starts[i])+'-'+str(starts[i]+counts[i]-1),'--scale=0.5','--muted','--image-format=png','--crf=16','--browser-executable=/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'],D/(name+'.render.log'))
 validate(raw,counts[i]);checkpoint(i,raw,'native-r15')
elif mode=='assemble':
 for i,name in enumerate(names):validate(D/(name+'.mp4'),counts[i])
 (O/'modules-concat.txt').write_text(''.join("file 'modules/"+name+".mp4'\n" for name in names))
 run([FF,'-y','-v','error','-f','concat','-safe','0','-i',O/'modules-concat.txt','-c','copy',O/'visual.mp4'])
 validate(O/'visual.mp4',sum(counts));print('All 7 modules verified and assembled.')
else:raise SystemExit('Use seed, render MODULE, or assemble')

