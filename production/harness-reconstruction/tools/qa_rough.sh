#!/bin/bash
set -e
cd "$(dirname "$0")/.."
P=workflow/08-rough/harness-full-animatic-r01.mp4
mkdir -p workflow/11-final/qa
binaries/ffmpeg -v error -i source/original.mp4 -map 0:a:0 -c copy -f hash -hash sha256 - > workflow/11-final/qa/original-audio.sha256
binaries/ffmpeg -v error -i "$P" -map 0:a:0 -c copy -f hash -hash sha256 - > workflow/11-final/qa/rough-audio.sha256
diff -u workflow/11-final/qa/original-audio.sha256 workflow/11-final/qa/rough-audio.sha256 > workflow/11-final/qa/audio-hash-diff.txt || true
binaries/ffmpeg -hide_banner -threads 2 -i "$P" -vf "blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2" -af "ebur128=peak=true" -f null - > workflow/11-final/qa/scan.log 2>&1
.workflow-venv/bin/python - <<'PY'
import json,re,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
r=Path.cwd();q=r/'workflow/11-final/qa';shots=json.loads((r/'workflow/05-storyboard/shots.json').read_text())
live=[s for s in shots if s['kind']=='live'];dur=sum(s['end']-s['start'] for s in live)
log=(q/'scan.log').read_text()
print('shot_count',len(shots),'live_count',len(live),'live_seconds',round(dur,3),'reconstructed_seconds',round(shots[-1]['end']-dur,3))
print('audio_hash_equal',(q/'original-audio.sha256').read_text()==(q/'rough-audio.sha256').read_text())
print('freeze starts',len(re.findall(r'lavfi.freezedetect.freeze_start:',log)),'black starts',len(re.findall(r'black_start:',log)))
print(log[log.rfind('Summary:'):])
times=[23,34.5,41.5,137.8,173,235.8,295.4,348,388]
sheet=Image.new('RGB',(960,len(times)*288),(26,27,29));d=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
for i,t in enumerate(times):
 for j,file in enumerate(['source/original.mp4','workflow/08-rough/harness-full-animatic-r01.mp4']):
  out=q/f'comparison-{i:02}-{j}.jpg'
  subprocess.run([str(r/'binaries/ffmpeg'),'-y','-loglevel','error','-ss',str(t),'-i',file,'-vf','scale=480:270','-frames:v','1',str(out)],check=True)
  sheet.paste(Image.open(out).convert('RGB'),(j*480,i*288+18))
  d.text((j*480+6,i*288),f'{t:06.1f}s  '+('REFERENCE' if j==0 else 'REBUILT R01'),font=font,fill='white')
sheet.save(q/'side-by-side.jpg',quality=90)
(q/'summary.json').write_text(json.dumps({'shots':len(shots),'live_shots':len(live),'live_seconds':round(dur,3),'reconstructed_seconds':round(shots[-1]['end']-dur,3),'audio_hash_equal':(q/'original-audio.sha256').read_text()==(q/'rough-audio.sha256').read_text(),'freeze_starts':len(re.findall(r'lavfi.freezedetect.freeze_start:',log)),'black_starts':len(re.findall(r'black_start:',log))},indent=2))
PY
