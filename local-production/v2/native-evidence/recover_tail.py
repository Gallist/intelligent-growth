from pathlib import Path
import json,subprocess,hashlib
root=Path('$HOME/visual-video');w=root/'outputs/local-V2-native-work';out=root/'outputs/local-V2.mp4';ff='$HOME/Downloads/ai视频/runtime/bin/ffmpeg';src=json.loads((root/'source/source-timeline.json').read_text())['source_path'];plan=json.loads((root/'local-production/v2/plan.json').read_text());seg=plan['segments'][-1];dur=round((seg['source_end']-seg['source_start'])*30)/30
subprocess.run([ff,'-v','error','-y','-i',str(w/'silent-010.mp4'),'-ss',str(seg['source_start']),'-i',src,'-t',str(dur),'-map','0:v','-map','1:a:0','-vf','tpad=stop_mode=clone:stop_duration=0.034','-af','aresample=48000,alimiter=limit=0.89:level=false','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',str(w/'part-010.mp4')],check=True)
parts=[w/f'part-{i:03}.mp4' for i in range(len(plan['segments']))];(w/'concat.txt').write_text(''.join(f"file '{p}'\n" for p in parts));temp=w/'recovered-finished.mp4'
subprocess.run([ff,'-v','error','-y','-f','concat','-safe','0','-i',str(w/'concat.txt'),'-c','copy','-movflags','+faststart',str(temp)],check=True);subprocess.run([ff,'-v','error','-i',str(temp),'-f','null','-'],check=True);temp.replace(out)
clock=[];off=0
for s in plan['segments']:
 n=round((s['source_end']-s['source_start'])*30);d=n/30;clock.append(dict(output_start=off,output_end=off+d,source_start=s['source_start'],source_end=s['source_end'],frames=n));off+=d
(w/'clock.json').write_text(json.dumps(clock,indent=2));(w/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));(w/'recovery.json').write_text(json.dumps({'reason':'last source video frame EOF at sample258 of259','repair':'ffmpeg cloned last decoded video frame for <=1/30s; original audio unchanged except shared limit/encode','core_model_decisions_unchanged':True},indent=2));print(out)
