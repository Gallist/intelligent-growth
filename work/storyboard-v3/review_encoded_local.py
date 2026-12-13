# coding: utf-8
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json,math,sys
R=Path('$HOME/Downloads/ai视频');version=sys.argv[1] if len(sys.argv)>1 else 'V1';v=R/'production/local-reproduction'/version;out=v/'actual-review';out.mkdir(exist_ok=True);movie=v/f'本地模型-{version}.mp4';ff=str(R/'runtime/bin/ffmpeg');font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',18)
times=[i*2 for i in range(26)];special=[3.5,11.5,13,15.96,28.8,30.5,33,35.5,37.5,42.64,44.73,46.5,47.42,48.3,48.8,49.58,50.6,51.9]
def frame(path,t,source):
 subprocess.run([ff,'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(source),'-frames:v','1','-vf','scale=640:360','-threads','1','-y',str(path)],check=True)
sheet=Image.new('RGB',(1920,7*300),'#171b18');mapping=[]
for i,t in enumerate(times):
 p=out/f'every2-{i:02d}.jpg';frame(p,t,movie);im=Image.open(p).resize((480,270));x=i%4*480;y=i//4*300;sheet.paste(im,(x,y+30));ImageDraw.Draw(sheet).text((x+10,y+5),f'Local {version} / frame {t*30} / {t:.2f}s',font=font,fill='white');mapping.append({'kind':'every2','frame':t*30,'time':t,'file':p.name})
sheet.save(out/'every2-contact.jpg')
for i,requested in enumerate(special):
 n=round(requested*30);t=n/30;pa=out/f'reference-{i:02d}.jpg';pb=out/f'local-{i:02d}.jpg';frame(pa,t,R/'source-records/五年跳三回-职场复利-V3.mp4');frame(pb,t,movie);pair=Image.new('RGB',(1280,390),'#171b18');pair.paste(Image.open(pa),(0,30));pair.paste(Image.open(pb),(640,30));d=ImageDraw.Draw(pair);d.text((10,5),f'Original V3 @ {t:.3f}s',font=font,fill='white');d.text((650,5),f'Actual local-model {version} MP4',font=font,fill='white');pair.save(out/f'compare-{i:02d}.jpg');mapping.append({'kind':'reference_compare','requested':requested,'actual_frame':n,'actual_time':t,'file':f'compare-{i:02d}.jpg'})
for page in range(3):
 s=Image.new('RGB',(1280,6*390))
 for i in range(page*6,page*6+6):s.paste(Image.open(out/f'compare-{i:02d}.jpg'),(0,(i-page*6)*390))
 s.save(out/f'comparison-{page+1}.jpg')
(out/'sampling-map.json').write_text(json.dumps(mapping,indent=2));print('Actual MP4 every2s and reference-comparison frames extracted')
