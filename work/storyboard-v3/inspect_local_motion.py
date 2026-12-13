# coding: utf-8
from pathlib import Path
import sys,json,hashlib,subprocess,time
from PIL import Image,ImageDraw,ImageFont
R=Path('$HOME/Downloads/ai视频');code=Path(sys.argv[1]) if len(sys.argv)>1 else R/'production/local-reproduction/model-code-r1';out=code/'motion-review';out.mkdir(exist_ok=True)
sys.path.insert(0,str(code));from sequence import render_frame
samples=[.1,2,3.5,4.3,8,11.5,13,14.3,15.96,18.1,20.5,22.8,24,28.8,29.5,30.5,31.3,33,34.85,35.5,37,37.5,40.01,42.24,42.64,44.73,46.5,47.42,48.3,48.8,49.58,50.28,50.6,51.9]
font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',20);rows=[]
for t in samples:
 ts=time.monotonic();im=render_frame(t)
 if im.size!=(1280,720) or im.mode not in ['RGB','RGBA']:raise ValueError('wrong frame contract')
 path=out/f'{t:06.2f}.png';im.convert('RGB').save(path)
 ref=out/f'{t:06.2f}-reference.jpg';subprocess.run([str(R/'runtime/bin/ffmpeg'),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(R/'source-records/五年跳三回-职场复利-V3.mp4'),'-frames:v','1','-vf','scale=640:360','-threads','1','-y',str(ref)],check=True)
 pair=Image.new('RGB',(1280,390),'#171b18');pair.paste(Image.open(ref),(0,30));pair.paste(im.convert('RGB').resize((640,360)),(640,30));d=ImageDraw.Draw(pair);d.text((10,4),f'Original V3 @ {t:.2f}s',font=font,fill='white');d.text((650,4),'Local-model code r1 / motion state',font=font,fill='white');pair.save(out/f'{t:06.2f}-compare.jpg');rows.append({'t':t,'frame':str(path),'seconds':time.monotonic()-ts})
 print(json.dumps({'t':t,'elapsed':round(time.monotonic()-ts,2)}),flush=True)
# Separate sheets avoid excessively tall images losing detail.
for page in range((len(samples)+5)//6):
 part=samples[page*6:page*6+6];sheet=Image.new('RGB',(1280,390*len(part)))
 for j,t in enumerate(part):sheet.paste(Image.open(out/f'{t:06.2f}-compare.jpg'),(0,j*390))
 sheet.save(out/f'comparison-{page+1}.jpg')
(out/'receipt.json').write_text(json.dumps({'authorship':'unmodified local-model code; root QA import/frame capture only','samples':rows,'code_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in code.glob('*.py')},'status':'images rendered, visual gate still requires review'},ensure_ascii=False,indent=2))
