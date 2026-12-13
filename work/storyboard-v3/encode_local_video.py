# coding: utf-8
"""Encoding harness only. Every animation frame comes from local-model sequence.py."""
from pathlib import Path
import sys,argparse,subprocess,json,hashlib,time
R=Path('$HOME/Downloads/ai视频')
pa=argparse.ArgumentParser();pa.add_argument('--out',required=True);pa.add_argument('--start',type=int,default=0);pa.add_argument('--frames',type=int,default=1560);pa.add_argument('--code-dir',default=str(R/'production/local-reproduction/model-code-r1'));a=pa.parse_args();code=Path(a.code_dir);sys.path.insert(0,str(code));from sequence import render_frame
out=Path(a.out);out.parent.mkdir(exist_ok=True,parents=True)
if out.exists():raise RuntimeError('Refusing to overwrite existing MP4')
ff=R/'runtime/bin/ffmpeg';t0=time.monotonic();args=[str(ff),'-hide_banner','-loglevel','error','-f','rawvideo','-pixel_format','rgb24','-video_size','1280x720','-framerate','30','-i','pipe:0','-ss',str(a.start/30),'-i',str(R/'production/media/voice-master.wav'),'-map','0:v:0','-map','1:a:0','-t',str(a.frames/30),'-vf','scale=1920:1080','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','2','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-n',str(out)]
log=out.with_suffix('.encode.log').open('w');p=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=log)
try:
 for i in range(a.frames):
  im=render_frame((a.start+i)/30).convert('RGB')
  if im.size!=(1280,720):raise ValueError('Frame dimensions invalid')
  p.stdin.write(im.tobytes())
  if i%150==0:print(json.dumps({'frame':i,'total':a.frames,'elapsed':round(time.monotonic()-t0,1)}),flush=True)
 p.stdin.close();rc=p.wait()
 if rc:raise RuntimeError('FFmpeg failed; see encode.log')
except BaseException:
 try:p.stdin.close()
 except:pass
 p.terminate();p.wait();raise
finally:log.close()
probe=json.loads(subprocess.check_output([str(R/'runtime/bin/ffprobe'),'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)],text=True));out.with_suffix('.ffprobe.json').write_text(json.dumps(probe,indent=2))
with out.with_suffix('.decode.log').open('w') as f:subprocess.run([str(ff),'-hide_banner','-v','error','-xerror','-i',str(out),'-f','null','-','-threads','2'],stderr=f,check=True)
receipt={'model':'SenseNova-6.8-Code2Video Q4_K_M','frame_authorship':'local-model code with local-model repairs; root encoding harness only','modules':{n:hashlib.sha256((code/n).read_bytes()).hexdigest() for n in ['core.py','graphics.py','sequence.py','coda.py','typography.py'] if (code/n).exists()},'plan_sha256':hashlib.sha256((code/'storyboard.json').read_bytes()).hexdigest(),'mp4_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'start_frame':a.start,'frames':a.frames,'elapsed':time.monotonic()-t0,'full_decode':'passed','visual_and_audio_status':'Pending actual review; successful encoding does not establish quality'};out.with_suffix('.receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2));print(json.dumps({'path':str(out),'elapsed':receipt['elapsed'],'status':'encoded and full decode checked; visual review pending'},ensure_ascii=False),flush=True)
