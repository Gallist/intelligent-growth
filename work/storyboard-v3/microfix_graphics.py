# coding: utf-8
import pathlib,json,urllib.request,ast,hashlib,time
r=pathlib.Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'graphics.py';s=p.read_text();tree=ast.parse(s);fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_link_alpha');oldfn=ast.get_source_segment(s,fn);line=next(x for x in s.splitlines() if 'src = _img(f"assets/work-' in x)
prompt='''只修两个确定错误，返回JSON patches数组，每项old/new，old必须逐字使用下方给定代码。不要解释、不返回整文件。
1. cover节点id是work1/work2/work3/work4/work5，实际文件是assets/work-1.jpg等。目前错误生成work-work1.jpg。仅去掉id前缀work后再拼文件名，不要直接用整个id。给定原行：\n'''+line+'\n2. _link_alpha所有普通镜头start为0..42.14，应_fade(t,start+0.5,0.5)。只有第九镜start==47.32时才_fade(t,49.58,0.6)。不要用delay字段，也不要把None当末镜。严格保留签名，替换整个原函数：\n'+oldfn
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'max_tokens':600,'temperature':0,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=r/'repairs/microfix';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
patch=json.loads(c['message']['content']);new=s
for x in patch['patches']:
 if new.count(x['old'])!=1:raise ValueError('patch source mismatch')
 new=new.replace(x['old'],x['new'],1)
ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2));h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'authorship':'Local-model microfix; mechanical application','sha256':hashlib.sha256(new.encode()).hexdigest(),'usage':d.get('usage')},indent=2));print('Applied narrow local-model graphics fixes',flush=True)
