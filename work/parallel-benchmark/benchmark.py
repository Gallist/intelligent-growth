import argparse,concurrent.futures,json,pathlib,time,urllib.request,subprocess,re
p=argparse.ArgumentParser();p.add_argument('label');p.add_argument('--port',type=int,default=18081);p.add_argument('--rounds',type=int,default=2);a=p.parse_args()
out=pathlib.Path(__file__).resolve().parent;base=f'http://127.0.0.1:{a.port}'
def get(path):
 with urllib.request.urlopen(base+path,timeout=3) as r:return json.load(r)
def mem():
 raw=subprocess.check_output(['sysctl','vm.swapusage','kern.memorystatus_vm_pressure_level'],text=True)
 return {'swap_MB':float(re.search(r'used = ([0-9.]+)M',raw)[1]),'pressure':int(re.search(r'pressure_level:\s*(\d+)',raw)[1])}
def call(index):
 prompt=('A: Write a short pure Python function lerp2(a,b,t) returning interpolated 2D point. Code only.' if index%2==0 else 'B: Write a short pure Python function clamp01(x) with a brief docstring. Code only.')
 body={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'seed':42,'max_tokens':64,'stream':True,'stream_options':{'include_usage':True},'chat_template_kwargs':{'enable_thinking':False}}
 started=time.monotonic();first=None;events=[];pieces=[]
 q=urllib.request.Request(base+'/v1/chat/completions',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=180) as response:
  for raw in response:
   line=raw.decode().strip()
   if not line.startswith('data: '):continue
   data=line[6:]
   if data=='[DONE]':break
   e=json.loads(data);events.append(e)
   if 'error' in e:raise RuntimeError(str(e['error']))
   for choice in e.get('choices',[]):
    content=choice.get('delta',{}).get('content','')
    if content:
     if first is None:first=time.monotonic()
     pieces.append(content)
 elapsed=time.monotonic()-started;usage=next((e['usage'] for e in reversed(events) if e.get('usage')),{});tokens=usage.get('completion_tokens',0)
 if not pieces or not tokens:raise RuntimeError('No actual completion content/usage')
 return {'index':index,'elapsed_seconds':elapsed,'first_content_seconds':first-started,'completion_tokens':tokens,'text':''.join(pieces),'events':events}
report={'label':a.label,'models':get('/v1/models'),'initial_slots':get('/slots'),'memory_before':mem(),'rounds':[]}
for round_no in range(a.rounds):
 started=time.monotonic();samples=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  futures=[pool.submit(call,2*round_no+i) for i in range(2)]
  while not all(f.done() for f in futures):
   slots=get('/slots');samples.append({'seconds':time.monotonic()-started,'busy_slots':sum(bool(s.get('is_processing')) for s in slots)})
   if time.monotonic()-started>190:raise RuntimeError('Parallel benchmark timed out')
   time.sleep(.5)
  rows=[f.result() for f in futures]
 elapsed=time.monotonic()-started;tokens=sum(row['completion_tokens'] for row in rows)
 report['rounds'].append({'wall_seconds':elapsed,'total_output_tokens':tokens,'aggregate_tokens_per_second':tokens/elapsed,'peak_busy_slots':max(s['busy_slots'] for s in samples),'samples':samples,'requests':rows})
report['memory_after']=mem();(out/(a.label+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({'label':a.label,'slots':len(report['initial_slots']),'rounds':[{k:v for k,v in x.items() if k not in ['samples','requests']} for x in report['rounds']],'memory_before':report['memory_before'],'memory_after':report['memory_after']},ensure_ascii=False))
