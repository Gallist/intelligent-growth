#!/usr/bin/env python3
"""V02: cue-aligned faceless pilot. Private audio stays outside version control."""
from pathlib import Path
import importlib.util, json, math, subprocess
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("v1",R/"render_pilot.py");m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
V=m.V; O=R/"out/v03";O.mkdir(parents=True,exist_ok=True)
FF=m.FF;FP=m.FP;fps=30
manifest=json.loads((V/"pilot-voice-manifest.json").read_text())
# From local ASR word timestamps, approximate anchors, not manual phonetic alignment.
anchors=[
 [(0,0),(.06,.18),(1.64,.31),(2.7,.65),(4.32,.95),(4.88,1)],
 [(0,0),(.4,.06),(1.26,.12),(2.02,.20),(3.6,.27),(4.84,.30),(5.24,.32),(6.18,.46),(6.64,.48),(7.12,.68),(7.62,.90),(7.68,1)],
 [(0,0),(1.12,.12),(2.94,.24),(3.3,.28),(4.32,.64),(4.88,.94),(5.12,1)]
]
def mapped(t,p):
 for (a,b),(c,d) in zip(p,p[1:]):
  if t<=c:return b+(d-b)*max(0,min(1,(t-a)/(c-a)))
 return p[-1][1]
def sub(i,t):
 if i==0:return "个人智能体和聊天机器人" if t<2.7 else "究竟有什么区别？"
 if i==1:return "聊天机器人通常回答你的问题" if t<2.02 else "个人智能体则围绕一个目标" if t<5.24 else "调用工具，持续推进任务"
 return "关键不是对话有多聪明" if t<2.94 else "而是能不能把事情做完"
def frame(i,t):
 u=mapped(t,anchors[i]);im=m.frame(i,u,"")
 # Rebuild only lower subtitle strip; match the existing paper/ink texture.
 dark=i!=1;im.paste(m.bg(dark).crop((0,483,960,540)),(0,483))
 m.caption(im,sub(i,t),dark)
 # Give the bottom word breathing room instead of touching the card edge.
 if i==0 and t>=2.55:
  # Explicit comparison is the new semantic state on the spoken question.
  z=m.ease((t-2.55)/.85)
  m.line(im,[(453,334),(453+54*z,334)],m.GOLD,3)
  m.text(im,"？",480,172,46,m.GOLD,"cn",center=True,alpha=m.ease((t-2.7)/.55))
  # Sequentially emphasize the distinction as the question is completed.
  m.rect(im,(45,439,45+403*m.ease((t-3.25)/1.2),442),"#a88d5c")
  m.rect(im,(510,439,510+403*m.ease((t-3.55)/1.2),442),"#cdb176")
 if i==2 and u>=.28:
  q=m.ease((u-.28)/.25)
  im.paste(m.bg(True).crop((38,271,562,445)),(38,271))
  m.box(im,(44,281,552,427),"#2c322c","#6b6854",10)
  m.text(im,"能不能把事情",66,297,37,m.CREAM,"cn",alpha=q)
  m.text(im,"做完",65,350,54,m.GOLD,"cn",alpha=m.ease((t-4.28)/.22))
 return im
def run(cmd):subprocess.run([str(x) for x in cmd],check=True)
def main():
 counts=[]
 for i,x in enumerate(manifest):
  n=math.ceil(x['seconds']*fps)+9;counts.append(n)
  p=O/f"visual-{i+1}.mp4"
  proc=subprocess.Popen([str(FF),"-y","-v","error","-f","rawvideo","-pixel_format","rgb24","-video_size","960x540","-framerate","30","-i","-","-an","-c:v","libx264","-threads","2","-preset","fast","-crf","17","-pix_fmt","yuv420p","-video_track_timescale","15360",str(p)],stdin=subprocess.PIPE)
  for f in range(n):proc.stdin.write(frame(i,f/fps).tobytes())
  proc.stdin.close();assert proc.wait()==0
  # PCM padding is exact at 24kHz/30fps. Encode the final audio only once.
  run([FF,"-y","-v","error","-i",V/x['file'],"-af",f"apad,atrim=end_sample={n*800}","-ac","1","-ar","24000","-c:a","pcm_s16le",O/f"audio-{i+1}.wav"])
  frame(i,x['seconds']-.18).save(O/f"scene-{i+1}.png")
 for typ,ext in [("visual","mp4"),("audio","wav")]:
  (O/f"{typ}.txt").write_text("".join(f"file '{typ}-{i+1}.{ext}'\n" for i in range(3)))
 run([FF,"-y","-v","error","-f","concat","-safe","0","-i",O/"visual.txt","-c","copy",O/"visual.mp4"])
 run([FF,"-y","-v","error","-f","concat","-safe","0","-i",O/"audio.txt","-c","copy",O/"audio-raw.wav"])
 # Dynamic loudness processing with peak ceiling; does not change timing.
 out=O/"personal-agent-faceless-v03.mp4"
 run([FF,"-y","-v","error","-i",O/"visual.mp4","-i",O/"audio-raw.wav","-map","0:v:0","-map","1:a:0","-af",f"loudnorm=I=-16:TP=-1.5:LRA=7,aformat=channel_layouts=mono,aresample=24000,atrim=end_sample={sum(counts)*800}","-ar","24000","-c:v","copy","-c:a","aac","-b:a","128k","-movflags","+faststart",out])
 run([FF,"-v","error","-threads","2","-i",out,"-f","null","-"])
 with (O/"qa.log").open("w") as f:subprocess.run([str(FF),"-hide_banner","-i",str(out),"-vf","blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2","-af","ebur128=peak=true","-f","null","-"],stdout=f,stderr=f,check=True)
 j=json.loads(subprocess.check_output([str(FP),"-v","error","-show_entries","stream=codec_name,nb_frames,width,height,sample_rate,duration:format=duration","-of","json",str(out)]));assert int(j['streams'][0]['nb_frames'])==sum(counts)
 log=(O/"qa.log").read_text();j.update(frames=sum(counts),decode="pass",black_events=log.count("black_start:"),freeze_events=log.count("lavfi.freezedetect.freeze_start:"),cue_source="local ASR estimated word time; not manually verified",original_narration=True,faceless=True,voice_identity_similarity="not evaluated",selected_voice="original three utterances; retry 1 rejected")
 (O/"qa.json").write_text(json.dumps(j,ensure_ascii=False,indent=2));print(json.dumps(j,ensure_ascii=False));print(log[log.rfind("Integrated loudness:"):][-500:])
if __name__=="__main__":main()

