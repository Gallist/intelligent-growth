import json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'xiaopu-native/template/out/key-reel-r03';P=R/'xiaopu-native/template/out/key-reel-r02'
FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'
ns=[114,284,173,146,189,214,223];selected={0,2,4,5,6}
at=patch=0;parts=[]
for i,n in enumerate(ns):
 src=1 if i in selected else 0;start=patch if src else at
 parts.append(f'[{src}:v]trim=start_frame={start}:end_frame={start+n},setpts=PTS-STARTPTS[v{i}]')
 if src:patch+=n
 at+=n
parts.append(''.join(f'[v{i}]' for i in range(7))+'concat=n=7:v=1:a=0,setpts=N/(30*TB)[v]')
cmd=[str(FF),'-y','-v','error','-threads','2','-i',str(P/'visual.mp4'),'-i',str(O/'patch.mp4'),'-filter_complex',';'.join(parts),'-map','[v]','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-r','30','-frames:v','1343',str(O/'visual.mp4')]
subprocess.run(cmd,check=True)
print('merged patch',patch,'frames, 430 reused',flush=True)

