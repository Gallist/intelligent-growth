# coding: utf-8
import pathlib,ast,json,urllib.request,hashlib,time
r=pathlib.Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'sequence.py';s=p.read_text();f=next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='positions_for');old=ast.get_source_segment(s,f)
prompt='''只返回完整Python函数def positions_for(t)，不要其他代码/解释。你原函数查find(st+0.001)，所有镜头都没有此start所以过渡永不执行。必须修成下列明确查找关系：
从SHOTS找到start<=t<end的cur。用字典transitions={13.97:(4.15,0.8),36.87:(29.4,0.8),42.14:(36.87,0.8),47.32:(42.14,1.8)}。key是cur['start']，value是来源镜start和过渡秒数。未在字典内返回None。否则prev=find(来源start)，pm=node_map(prev),cm=node_map(cur)，k=ease((t-cur['start'])/过渡秒数)，对pm和cm共有ID，用lerp分别插值x和y，返回{id:[x,y]}。find/node_map/lerp/ease已定义，不重新定义。不要st+.001、不要找不存在镜、不修改nodes、不返回计划。少于30行。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'max_tokens':700,'temperature':0,'chat_template_kwargs':{'enable_thinking':False}};h=r/'repairs/positions';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('truncated')
code=c['message']['content'].strip().removeprefix('```python').removeprefix('```').removesuffix('```').strip();parsed=ast.parse(code)
if len(parsed.body)!=1 or not isinstance(parsed.body[0],ast.FunctionDef) or parsed.body[0].name!='positions_for':raise ValueError('wrong function')
new=s.replace(old,code,1);ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model single-function repair; mechanical AST-target replacement','elapsed':time.monotonic()-t,'sha256':hashlib.sha256(new.encode()).hexdigest(),'usage':d.get('usage')},indent=2));print('Applied local-model motion interpolation repair',flush=True)
