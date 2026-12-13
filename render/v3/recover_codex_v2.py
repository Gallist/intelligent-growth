from pathlib import Path
import json,subprocess,hashlib
R=Path(__file__).resolve().parents[2];FF='$HOME/Downloads/ai视频/runtime/bin/ffmpeg';P=json.loads((R/'codex-production/v2/plan.json').read_text());S=json.loads((R/'source/source-timeline.json').read_text())['source_path'];W=R/'outputs/codex-V2-native-work';seg=P['segments'][-1];dur=round((seg['source_end']-seg['source_start'])*30)/30
fixed=W/'silent-009-fixed.mp4'
def run(a):subprocess.run([FF,'-v','error','-y',*map(str,a)],check=True)
run(['-i',W/'silent-009.mp4','-vf','tpad=stop_mode=clone:stop_duration=0.1','-frames:v',round(dur*30),'-c:v','libx264','-threads','2','-crf','20',fixed])
run(['-i',fixed,'-ss',seg['source_start'],'-i',S,'-t',dur,'-map','0:v','-map','1:a:0','-c:v','copy','-af','aresample=48000,alimiter=limit=0.89:level=false','-c:a','aac','-b:a','192k',W/'part-009.mp4'])
parts=[W/f'part-{i:03}.mp4' for i in range(len(P['segments']))];assert all(p.exists() for p in parts)
concat=W/'concat.txt';concat.write_text(''.join(f"file '{p}'\n" for p in parts));tmp=W/'finished.mp4';run(['-f','concat','-safe','0','-i',concat,'-c','copy','-movflags','+faststart',tmp]);subprocess.run([FF,'-v','error','-i',str(tmp),'-f','null','-'],check=True);tmp.replace(R/'outputs/codex-V2.mp4')
clock=[];off=0
for s in P['segments']:
 n=round((s['source_end']-s['source_start'])*30);d=n/30;clock.append(dict(output_start=off,output_end=off+d,source_start=s['source_start'],source_end=s['source_end'],frames=n));off+=d
(W/'clock.json').write_text(json.dumps(clock,indent=2));(W/'plan.json').write_text(json.dumps(P,ensure_ascii=False,indent=2));(W/'recovery.json').write_text(json.dumps({'source_video_tail':'last decoded 258 frames for planned259','fix':'clone last video frame for one frame; source audio retained','core_plan_modified':False},indent=2));print('Codex V2 recovered')
