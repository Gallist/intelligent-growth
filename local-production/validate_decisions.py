"""Validate decisions without altering the model output."""
import json, math, pathlib, sys
KINDS={'talking_head','steps','contrast','chain'}
FIELDS={'source_start','source_end','headline','visual_kind','visual_labels'}
def validate(data):
    if not isinstance(data,dict) or set(data)!={'segments'}: raise ValueError('Root must contain only segments')
    segs=data['segments']
    if not isinstance(segs,list) or not 1<=len(segs)<=30: raise ValueError('Require 1–30 segments')
    last=0; duration=0
    for i,s in enumerate(segs):
        if not isinstance(s,dict) or set(s)!=FIELDS: raise ValueError(f'{i}: wrong fields')
        a,b=s['source_start'],s['source_end']
        if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (a,b)): raise ValueError(f'{i}: invalid time')
        if not 0<=a<b<=81.455: raise ValueError(f'{i}: source bounds')
        if a<last: raise ValueError(f'{i}: chronology/overlap violation')
        last=b; duration+=b-a
        if not isinstance(s['headline'],str) or not 1<=len(s['headline'])<=24: raise ValueError(f'{i}: headline length')
        if s['visual_kind'] not in KINDS: raise ValueError(f'{i}: unsupported visual_kind')
        labels=s['visual_labels']
        if not isinstance(labels,list) or len(labels)>6 or any(not isinstance(x,str) or not 1<=len(x)<=12 for x in labels): raise ValueError(f'{i}: labels must be <=6 short strings')
    return {'valid':True,'segments':len(segs),'duration':round(duration,3)}
if __name__=='__main__':
    try: print(json.dumps(validate(json.loads(pathlib.Path(sys.argv[1]).read_text())),ensure_ascii=False))
    except (ValueError,TypeError,KeyError,IndexError) as exc: print(str(exc),file=sys.stderr);sys.exit(1)
