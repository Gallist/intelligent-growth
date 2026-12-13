import pathlib,json,sys,importlib.util,math
p=pathlib.Path(__file__).resolve().parent;s=importlib.util.spec_from_file_location('v',p/'validate_decisions.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
def validate(plan):
 clean={'segments':[]}
 for i,s in enumerate(plan['segments']):
  if set(s)-v.FIELDS-{'label_times'}:raise ValueError(f'{i}: unexpected fields')
  clean['segments'].append({k:z for k,z in s.items() if k!='label_times'})
  if len(s['headline'])>12:raise ValueError(f'{i}: headline >12 chars')
  if 'label_times' in s:
   times=s['label_times'];labels=s['visual_labels']
   if not isinstance(times,list) or len(times)!=len(labels):raise ValueError(f'{i}: label times count')
   if any(isinstance(t,bool) or not isinstance(t,(float,int)) or not math.isfinite(t) or not 0<=t<s['source_end']-s['source_start'] for t in times):raise ValueError(f'{i}: label time bounds')
   if times!=sorted(times):raise ValueError(f'{i}: label time order')
 result=v.validate(clean);result['diagram_fraction']=sum(s['source_end']-s['source_start'] for s in plan['segments'] if s['visual_kind']!='talking_head')/result['duration'];return result
if __name__=='__main__':print(json.dumps(validate(json.loads(pathlib.Path(sys.argv[1]).read_text())),ensure_ascii=False))
