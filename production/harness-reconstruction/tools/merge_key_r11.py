from pathlib import Path
import subprocess
r=Path(__file__).resolve().parents[1];t=r/'xiaopu-native/template';o=t/'out/key-reel-r11'
# The 214 data frames at 906:1120 use R09; all other frames use R10.
subprocess.run([str(r/'binaries/ffmpeg'),'-y','-v','error','-threads','2','-i',str(t/'out/key-reel-r10/visual.mp4'),'-i',str(t/'out/key-reel-r09/visual.mp4'),'-filter_complex','[0:v]trim=start_frame=0:end_frame=906,setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=906:end_frame=1120,setpts=PTS-STARTPTS[b];[0:v]trim=start_frame=1120:end_frame=1343,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0,setpts=N/(30*TB)[v]','-map','[v]','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-r','30','-frames:v','1343',str(o/'visual.mp4')],check=True)
