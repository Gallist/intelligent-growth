# coding: utf-8
from pathlib import Path
import json,ast,re,urllib.request,sys,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'sequence.py';oldcode=p.read_text();tree=ast.parse(oldcode);old=ast.get_source_segment(oldcode,next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='positions_for'))
helpers='\n'.join(ast.get_source_segment(oldcode,n) for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ['find','node_map','lerp'])
prompt='''写一个真实生产函数positions_for(t)，只返回这一函数Python代码。全局SHOTS已经从真实storyboard.json加载，包含九个scene，每个有start/end/nodes；绝对禁止在函数内定义/赋值SHOTS或造A/B等示例数据。已有真实helper如下，node_map返回id->node字典，node坐标必须读['x']/['y']，不是[0]/[1]：\n'''+helpers+'''
规则：transitions={13.97:(4.15,0.8),36.87:(29.4,0.8),42.14:(36.87,0.8),47.32:(42.14,1.8)}。遍历已有全局SHOTS找到start<=t<end的cur。只有cur.start在transitions里才过渡，prev=find(src_start)，k=ease((t-cur.start)/dur)，pm=node_map(prev),cm=node_map(cur)，对共有ID坐标逐项lerp，返回{id:[x,y]}；其他返回None。不要gap判断，不找st+.001，不造假数据。
真实例：prev4.15的university是{x:171,y:356}，cur13.97的university是{x:171,y:450}，所以t13.97应返回university:[171,356]，t14.37应在两者中间，t14.77到[171,450]。其余对象依据真实nodes自动处理，不硬编码坐标。小于45行。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':1200,'chat_template_kwargs':{'enable_thinking':False}};h=r/'repairs/positions-verified';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
content=c['message']['content'].strip();m=re.search(r'```(?:python)?\s*\n(.*?)```',content,re.S);code=m.group(1).strip() if m else content;ft=ast.parse(code)
if len(ft.body)!=1 or not isinstance(ft.body[0],ast.FunctionDef):raise RuntimeError('function only')
if any(isinstance(n,ast.Name) and n.id=='SHOTS' and isinstance(n.ctx,ast.Store) for n in ast.walk(ft)):raise RuntimeError('fake SHOTS definition')
sys.path.insert(0,str(r));import sequence;ns=dict(vars(sequence));exec(compile(ft,'<local-model-function>','exec'),ns);fn=ns['positions_for'];start=fn(13.97);mid=fn(14.37);end=fn(14.77)
assert start and start['university']==[171,356]
assert mid and 356<mid['university'][1]<450
assert end and abs(end['university'][1]-450)<.001
assert fn(2) is None
for s,nid in [(36.87,'math'),(42.14,'math'),(47.32,'math')]:assert nid in fn(s)
new=oldcode.replace(old,code,1);ast.parse(new);h.with_suffix('.original.py').write_text(oldcode);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model function; mechanical replacement after real data checks','elapsed':time.monotonic()-t,'sha256':hashlib.sha256(new.encode()).hexdigest(),'runtime_assertions':'real first/middle/end coordinates and all transition IDs passed','usage':d.get('usage')},indent=2));print('Local-model interpolation verified against actual storyboard and applied',flush=True)
