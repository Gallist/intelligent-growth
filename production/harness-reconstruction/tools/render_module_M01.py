import json,subprocess,os,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];T=R/'xiaopu-native/template';O=T/'out/modules/M01-constraints';O.mkdir(parents=True,exist_ok=True)
FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'
parts=[('M01Default',125),('M01Sandbox',144),('M01Permission',120)]
def probe(f):
 return json.loads(subprocess.check_output([str(FP),'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,avg_frame_rate','-of','json',str(f)]))['streams'][0]
def valid(f,n):
 try:return int(probe(f)['nb_frames'])==n and probe(f)['avg_frame_rate']=='30/1'
 except:return False
def write(d):
 tmp=O/'checkpoint.tmp';tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2));tmp.replace(O/'checkpoint.json')
state={'id':'M01','a':3973,'b':4362,'status':'rendering','parts':{}}
for id,n in parts:
 f=O/(id+'.mp4')
 if not valid(f,n):
  with (O/(id+'.log')).open('w') as log:
   subprocess.run(['bash','../scripts/render.sh','--project',str(T),'--entry','src/module-M01.tsx','--composition',id,'--output',str(f),'--scale=0.5','--muted','--image-format=png','--crf=16','--browser-executable=/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'],cwd=T,stdout=log,stderr=subprocess.STDOUT,check=True)
 assert valid(f,n),id
 subprocess.run([str(FF),'-v','error','-threads','2','-i',str(f),'-f','null','-'],check=True)
 state['parts'][id]={'frames':n,'status':'decoded','sha256':hashlib.sha256(f.read_bytes()).hexdigest()};write(state);print(id,'validated',flush=True)
(O/'concat.txt').write_text(''.join("file '"+id+".mp4'\n" for id,n in parts))
visual=O/'visual.mp4';out=O/'M01-review.mp4'
subprocess.run([str(FF),'-y','-v','error','-threads','2','-f','concat','-safe','0','-i',str(O/'concat.txt'),'-map','0:v:0','-an','-c:v','libx264','-preset','fast','-crf','18','-r','30','-frames:v','389',str(visual)],check=True)
subprocess.run([str(FF),'-y','-v','error','-threads','2','-i',str(visual),'-ss',str(3973/30),'-i',str(R/'source/original.mp4'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(389/30),'-movflags','+faststart',str(out)],check=True)
assert valid(out,389)
subprocess.run([str(FF),'-v','error','-threads','2','-i',str(out),'-f','null','-'],check=True)
with (O/'qa.log').open('w') as log:subprocess.run([str(FF),'-hide_banner','-threads','2','-i',str(out),'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-an','-f','null','-'],stderr=log,stdout=log,check=True)
log=(O/'qa.log').read_text()
state.update(status='rendered-needs-visual-review',frames=389,seconds=389/30,black_events=log.count('black_start:'),freeze_events=log.count('lavfi.freezedetect.freeze_start:'),review=str(out))
write(state)
from PIL import Image,ImageDraw
sheet=Image.new('RGB',(1280,600),(25,25,25));d=ImageDraw.Draw(sheet)
for i,t in enumerate([132.6,133.4,134.6,135.8,136.8,137.8,139.1,140.4,141.5,142.6,143.5,144.8]):
 img=O/f'review-{i:02}.jpg'
 subprocess.run([str(FF),'-y','-v','error','-ss',str(t-3973/30),'-i',str(out),'-frames:v','1','-vf','scale=320:180',str(img)],check=True)
 x=i%4*320;y=i//4*200;sheet.paste(Image.open(img),(x,y));d.text((x+5,y+182),str(t)+'s',fill='white')
sheet.save(O/'review-states.jpg',quality=92)
print(json.dumps(state,ensure_ascii=False),flush=True)

