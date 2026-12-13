from pathlib import Path
import json, numpy as np, soundfile as sf, hashlib, time
from mlx_audio.tts.utils import load_model
import mlx.core as mx
d=Path(__file__).parent;ref=d.parent
story=json.loads((d.parent.parent/'faceless-pilot/v04/story.json').read_text())
m=load_model("mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit")
print("MODEL_READY",flush=True)
for i,x in enumerate(story):
 p=d/(x["id"]+".wav");meta=d/(x["id"]+".json")
 key=hashlib.sha256((x["text"]+hashlib.sha256((ref/'reference-normalized.wav').read_bytes()).hexdigest()).encode()).hexdigest()
 if p.is_file() and meta.is_file() and json.loads(meta.read_text()).get("key")==key:continue
 mx.random.seed(120+i)
 chunks=list(m.generate(text=x["text"],ref_audio=str(ref/'reference-normalized.wav'),ref_text=(ref/'reference.txt').read_text().strip(),lang_code="Chinese",temperature=.75,max_tokens=850))
 a=np.concatenate([np.asarray(c.audio).reshape(-1) for c in chunks]);sr=chunks[0].sample_rate
 assert np.isfinite(a).all() and sr==24000 and len(a)>sr
 sf.write(p,a,sr)
 meta.write_text(json.dumps({"id":x["id"],"key":key,"seconds":len(a)/sr,"file":p.name,"sample_rate":sr},ensure_ascii=False))
 print("VOICE",x["id"],round(len(a)/sr,2),flush=True)
