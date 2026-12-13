from pathlib import Path
import json,subprocess,sys,re
from PIL import Image,ImageDraw,ImageFont
video=Path(sys.argv[1]).resolve();plan=json.loads(Path(sys.argv[2]).read_text());root=Path(__file__).resolve().parent.parent;out=root/'reviews'/(video.stem+'-native');out.mkdir(exist_ok=True)
ff='$HOME/Downloads/ai视频/runtime/bin/ffmpeg';fp=str(Path(ff).with_name('ffprobe'))
def call(x):return subprocess.run([str(z) for z in x],capture_output=True,text=True,check=True)
meta=json.loads(call([fp,'-v','error','-show_format','-show_streams','-of','json',video]).stdout);(out/'probe.json').write_text(json.dumps(meta,indent=2))
r=call([ff,'-v','info','-nostats','-threads',2,'-i',video,'-af','ebur128=peak=true','-f','null','-']);(out/'audio-decode.log').write_text(r.stderr)
clock=json.loads((video.parent/(video.stem+'-native-work')/'clock.json').read_text());frames=[]
for i,(s,c) in enumerate(zip(plan['segments'],clock)):
 times=[('mid',(c['output_start']+c['output_end'])/2)]
 for j,t in enumerate(s.get('label_times',[])):
  for word,delta in [('before',-.1),('after',.1)]:
   v=c['output_start']+t+delta
   if c['output_start']<=v<c['output_end']:times.append((f'{j}-{word}',v))
 for label,t in times:
  f=out/f's{i:02}-{label}-{t:.3f}.jpg';call([ff,'-v','error','-threads',2,'-y','-ss',t,'-i',video,'-frames:v',1,f]);frames.append({'file':str(f),'segment':i,'kind':label,'time':t})
mids=[x for x in frames if x['kind']=='mid'];sheet=Image.new('RGB',(4*180,((len(mids)+3)//4)*350),'#18181b');d=ImageDraw.Draw(sheet);font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',16)
for i,x in enumerate(mids):
 a=Image.open(x['file']).resize((180,320));xx=i%4*180;yy=i//4*350;sheet.paste(a,(xx,yy));d.text((xx+3,yy+324),f"{x['segment']} / {x['time']:.2f}s",font=font,fill='white')
sheet.save(out/'contact.jpg',quality=94)
summary=r.stderr.rsplit('Summary:',1)[-1];get=lambda q:float(re.search(q,summary)[1]) if re.search(q,summary) else None
result={'video':str(video),'duration':float(meta['format']['duration']),'planned_duration':sum(c['output_end']-c['output_start'] for c in clock),'decode_passed':True,'lufs':get(r'I:\s*([\d.-]+) LUFS'),'true_peak_dbtp':get(r'Peak:\s*([\d.-]+) dBFS'),'frames':frames,'note':'Automated extraction and decode; actual image review required separately.'};(out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(out)
