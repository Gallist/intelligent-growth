import json,math,sys
from pathlib import Path
x=json.loads(Path(sys.argv[1]).read_text());assert set(x)=={'segments'};assert 1<=len(x['segments'])<=16
last=0;duration=0;diagram=0
for i,s in enumerate(x['segments']):
 req={'source_start','source_end','headline','visual_kind','visual_labels'};assert req<=set(s),f'{i} missing fields';assert not set(s)-req-{'label_times','headline_duration','chapter','support'},f'{i} extra fields'
 a,b=s['source_start'],s['source_end'];assert all(isinstance(z,(int,float)) and math.isfinite(z) for z in [a,b]);assert 0<=a<b<=81.455 and a>=last-1e-6,f'{i} bounds/order';last=b;duration+=b-a
 assert isinstance(s['headline'],str) and len(s['headline'])<=12,f'{i} headline';assert s['visual_kind'] in ['talking_head','steps','chain'],f'{i} kind';labels=s['visual_labels'];assert isinstance(labels,list) and len(labels)<=4;assert all(isinstance(z,str) and 0<len(z)<=12 for z in labels)
 if s['visual_kind']!='talking_head':
  diagram+=b-a;times=s.get('label_times');assert isinstance(times,list) and len(times)==len(labels),f'{i} times';assert times==sorted(times);assert all(isinstance(t,(int,float)) and math.isfinite(t) and 0<=t<b-a for t in times),f'{i} times bounds'
 else:assert labels==[],f'{i} human labels'
print(json.dumps({'ok':True,'segments':len(x['segments']),'duration':duration,'diagram_fraction':diagram/duration},ensure_ascii=False))
