import json,subprocess
from pathlib import Path
from faster_whisper import WhisperModel
R=Path(__file__).resolve().parents[1];O=R/'xiaopu-native/template/out/key-reel-r09';O.mkdir(exist_ok=True)
model_path=Path.home()/'.cache/huggingface/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120'
m=WhisperModel(str(model_path),device='cpu',compute_type='int8',cpu_threads=1,num_workers=1,local_files_only=True)
ranges=[('car',922,1036),('loop',1036,1320),('outer',3737,3910),('evidence',1320,1466),('type',593,782),('data',8605,8819),('flow',7168,7391)]
out=[]
for name,a,b in ranges:
 wav=O/f'word-audio-{name}.wav'
 subprocess.run([str(R/'binaries/ffmpeg'),'-y','-v','error','-ss',str(a/30),'-i',str(R/'source/original.mp4'),'-t',str((b-a)/30),'-vn','-ac','1','-ar','16000',str(wav)],check=True)
 segs,info=m.transcribe(str(wav),language='zh',beam_size=3,word_timestamps=True,condition_on_previous_text=False,vad_filter=False,initial_prompt='Agent，Harness，LangChain，Codex，AGENTS.md，Skill，METR，GPT-4。')
 words=[]
 for s in segs:
  for w in s.words or []:
   words.append(dict(word=w.word,start=round(a/30+w.start,3),end=round(a/30+w.end,3),local_frame=round(w.start*30),probability=round(w.probability,3)))
 out.append(dict(module=name,source_start=a/30,source_end=b/30,words=words))
 print(name,[(w['word'],w['local_frame'],w['probability']) for w in words],flush=True)
 (O/'word-alignment-local.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('WORD_ASR_COMPLETE',flush=True)

