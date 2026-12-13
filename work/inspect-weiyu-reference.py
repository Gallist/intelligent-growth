from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json
r=Path('$HOME/Downloads/ai视频');out=r/'production/codex-upgrades/benchmark-review';out.mkdir(exist_ok=True);times=[1,6.8,9.1,39.5,45,59.1,128,135,143,306,311,317,342,347,351,420]
f=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',20);sheet=Image.new('RGB',(1920,1200),'#171b18')
for i,t in enumerate(times):
 p=out/f'{t:06.2f}.jpg';subprocess.run([str(r/'runtime/bin/ffmpeg'),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(r/'source-records/喂鱼-标杆-7690102800625224969.mp4'),'-frames:v','1','-vf','scale=480:270','-threads','1','-y',str(p)],check=True)
 x=(i%4)*480;y=(i//4)*300;sheet.paste(Image.open(p),(x,y+30));ImageDraw.Draw(sheet).text((x+12,y+4),f'{t:.2f}s',font=f,fill='white')
sheet.save(out/'target-contact-sheet.jpg');(out/'sampling.json').write_text(json.dumps({'source':'https://www.douyin.com/video/7690102800625224969','times':times,'purpose':'Verify historical reported mechanisms against actual target frames; sampled stills do not prove motion/audio review'},indent=2))
print(out/'target-contact-sheet.jpg')
