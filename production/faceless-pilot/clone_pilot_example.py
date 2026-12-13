from pathlib import Path
import json, numpy as np, soundfile as sf, time
from mlx_audio.tts.utils import load_model
d=Path(__file__).parent
# Only the authorized user's local reference; no audio uploaded.
model_id="mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit"
lines=["个人智能体和聊天机器人，究竟有什么区别？","聊天机器人通常回答你的问题。个人智能体则围绕一个目标，调用工具，持续推进任务。","关键不是对话有多聪明，而是能不能把事情做完。"]
print("Loading",model_id,flush=True)
model=load_model(model_id)
print("MODEL_READY",flush=True)
result=[]
for i,line in enumerate(lines):
 p=d/f'pilot-voice-{i+1}.wav'
 start=time.monotonic()
 chunks=list(model.generate(text=line,ref_audio=str(d/'reference-normalized.wav'),ref_text=(d/'reference.txt').read_text().strip(),lang_code="Chinese",max_tokens=800))
 if not chunks:raise RuntimeError("No samples")
 sr=chunks[0].sample_rate
 audio=np.concatenate([np.asarray(x.audio).reshape(-1) for x in chunks])
 assert audio.size>sr and np.isfinite(audio).all()
 sf.write(p,audio,sr)
 result.append(dict(text=line,file=p.name,sample_rate=sr,seconds=len(audio)/sr,elapsed=round(time.monotonic()-start,1)))
 (d/'pilot-voice-manifest.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print("VOICE",i+1,round(len(audio)/sr,2),"sec",flush=True)
print("PILOT_VOICE_COMPLETE",flush=True)
