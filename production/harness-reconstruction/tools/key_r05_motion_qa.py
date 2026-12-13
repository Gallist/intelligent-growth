from PIL import Image,ImageChops,ImageStat,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess,statistics
R=Path(__file__).resolve().parents[1];FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'
O=R/'xiaopu-native/template/out/key-reel-r05'
P=R/'xiaopu-native/template/out/key-reel-r03/harness-key-reel-r03.mp4'
Q=O/'harness-key-reel-r05.mp4'
REF=R/'source/original.mp4'
clips=[('car',922,1036),('loop',1036,1320),('outer',3737,3910),('evidence',1320,1466),('type',593,782),('data',8605,8819),('flow',7168,7391)]
def metric(path,start,n):
 args=[str(FF),'-v','error','-threads','1','-ss',f'{start:.9f}','-i',str(path),'-an','-vf','scale=160:90,format=gray','-frames:v',str(n),'-f','rawvideo','-pix_fmt','gray','-']
 proc=subprocess.Popen(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE);prev=None;diff=[]
 while True:
  chunk=proc.stdout.read(14400)
  if len(chunk)!=14400:break
  im=Image.frombytes('L',(160,90),chunk)
  if prev is not None:diff.append(ImageStat.Stat(ImageChops.difference(im,prev)).mean[0])
  prev=im
 assert proc.wait()==0
 longest=run=0
 for v in diff:
  if v<.35:run+=1;longest=max(longest,run)
  else:run=0
 return {'decoded_frames':len(diff)+1,'median_frame_diff':round(statistics.median(diff),3) if diff else 0,'low_change_ratio':round(sum(v<.35 for v in diff)/max(1,len(diff)),3),'longest_low_change_seconds':round(longest/30,3)}
def frame(path,t,dest):
 subprocess.run([str(FF),'-y','-v','error','-threads','1','-ss',f'{t:.8f}','-i',str(path),'-frames:v','1','-vf','scale=320:180',str(dest)],check=True)
rows=[];at=0
for i,(name,a,b) in enumerate(clips):
 n=b-a; data={'module':name,'source_start':a/30,'source_end':b/30,'output_start':at/30,'output_end':(at+n)/30,'ref':metric(REF,a/30,n),'r03':metric(P,at/30,n),'r05':metric(Q,at/30,n)}
 rows.append(data);at+=n
 print(json.dumps(data,ensure_ascii=False),flush=True)
(O/'motion-metrics.json').write_text(json.dumps({'metric':'Mean absolute luminance difference between consecutive 160x90 decoded grayscale frames. Low change threshold <0.35/255; not a perceptual fluidity or dropped-frame score. Scene cuts inflate differences. Intended holds must be judged by semantic context.','clips':rows},ensure_ascii=False,indent=2))
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
for start,end,n in [(0,4,'a'),(4,7,'b')]:
 sheet=Image.new('RGB',(1280,(end-start)*3*202),(25,25,25));d=ImageDraw.Draw(sheet)
 for i in range(start,end):
  row=rows[i];a,b=clips[i][1:];nframes=b-a
  for j,fraction in enumerate([.07,.32,.64,.92]):
   for k,(name,path,ts) in enumerate([('REF',REF,row['source_start']),('R03',P,row['output_start']),('R05',Q,row['output_start'])]):
    t=ts+fraction*nframes/30
    dest=O/f'action-{i}-{j}-{k}.jpg'
    frame(path,t,dest)
    xx=j*320;yy=((i-start)*3+k)*202
    sheet.paste(Image.open(dest).convert('RGB'),(xx,yy));d.text((xx+5,yy+183),f'{name} {i+1:02d} {t:.2f}s',font=font,fill='white')
 sheet.save(O/f'action-compare-{n}.jpg',quality=90)
print('ACTION_QA_DONE',flush=True)

