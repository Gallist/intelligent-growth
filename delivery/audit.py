from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parent.parent;FF='$HOME/Downloads/ai视频/runtime/bin/ffmpeg';FP=str(Path(FF).with_name('ffprobe'))
rows=[]
for route in ['codex','local']:
 for v in [1,2,3]:
  p=R/f'outputs/{route}-V{v}.mp4';meta=json.loads(subprocess.check_output([FP,'-v','error','-show_streams','-show_format','-of','json',str(p)]));streams=meta['streams'];video=next(s for s in streams if s['codec_type']=='video');audio=next(s for s in streams if s['codec_type']=='audio');assert(video['width'],video['height'])==(720,1280)
  r=subprocess.run([FF,'-v','error','-threads','2','-i',str(p),'-f','null','-'],capture_output=True,text=True);assert r.returncode==0,(p,r.stderr)
  review=R/f'reviews/{route}-V{v}.md';assert review.exists()
  plan=R/f'{route}-production/v{v}/plan.json';assert plan.exists()
  rows.append({'route':route,'version':v,'file':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'duration':float(meta['format']['duration']),'frames':video.get('nb_frames'),'audio_duration':audio.get('duration'),'decode_passed':True,'review':str(review),'plan':str(plan)})
for f in ['reference/7705331633565870777.mp4','reference/benchmark-analysis.md','reference/style-guide.json','storyboards/revised/A/contact-sheet.jpg','storyboards/revised/B/contact-sheet.jpg','storyboards/revised/C/contact-sheet.jpg','storyboards/独立审查.md','outputs/validation-B-10s.mp4','local-production/v3/AUTHORSHIP.md','research/feishu/学习与应用.md']:
 assert (R/f).exists(),f
(R/'delivery/audit.json').write_text(json.dumps({'status':'six_exports_verified','limitations':['Subjective scores are not user acceptance','V1 was rejected; retained as historical iteration','No independent full real-time listening; complete media decode and source-clock/caption checks performed','Exact photography and unverified viewer performance not replicated'],'versions':rows},ensure_ascii=False,indent=2));print([(x['route'],x['version'],x['duration']) for x in rows])
