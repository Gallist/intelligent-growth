from pathlib import Path
from faster_whisper import WhisperModel
import json,re,difflib,sys
d=Path(__file__).parent;story=json.loads((d.parent.parent/'faceless-pilot/v04/story.json').read_text())
m=WhisperModel(str(Path.home()/'.cache/huggingface/hub/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120'),device='cpu',compute_type='int8',cpu_threads=1,num_workers=1,local_files_only=True)
clean=lambda x:re.sub(r'[\W_]','',x).lower()
def read(x,p):
 s,_=m.transcribe(str(p),language='zh',beam_size=3,vad_filter=False,word_timestamps=True)
 seg=list(s);actual=''.join(z.text for z in seg).strip()
 return dict(id=x['id'],file=p.name,expected=x['text'],recognized=actual,score=round(difflib.SequenceMatcher(None,clean(x['text']),clean(actual)).ratio(),3),words=[dict(start=w.start,end=w.end,word=w.word) for z in seg for w in z.words or []])
a=[]
for x in story:
 p=d/(x['id']+'.wav');assert p.exists(),p
 r=read(x,p);alt=d/(x['id']+'-retry.wav')
 if alt.exists():
  r2=read(x,alt)
  if r2['score']>r['score']:r=r2
 a.append(r);print(r['id'],r['score'],r['recognized'],flush=True)
 (d/'asr.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))

