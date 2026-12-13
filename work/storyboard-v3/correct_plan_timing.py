# coding: utf-8
from pathlib import Path
import json,urllib.request,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'storyboard.json';s=p.read_text();h=r/'repairs/reference-timing';h.with_suffix('.original.json').write_text(s)
prompt='''复刻分镜参数校准。只返回JSON {"updates":[{"scene_start":秒,"id":"node id","appear":秒}],"final_links":[{"from":"id","to":"id"}]}。这是原片观测元数据，不要概括或新增设计。
第2镜start4.15，原片专业university在7.83入场，五work1..work5依次在5.65、5.78、5.91、6.04、6.17入场；反问q1在9.97入场。当前分镜把q1放11.5导致11.5关键帧不可见，请按上述原时间修。
第9镜start47.32，conclusion在49.58入场（不是50.6，50.6是审查关键帧）。末链六ID顺序math,engineering,platform,product,user,opportunity，final_links依次五相邻连接，不要from_xy/to_xy，因为之前硬编码错误横线穿字；用当前node中心连接并随运动。只返回上述8个updates和5个final_links。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':700,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
a=json.loads(c['message']['content']);plan=json.loads(s)
for u in a['updates']:
 scene=next(z for z in plan['shots'] if abs(z['start']-u['scene_start'])<.01);node=next(z for z in scene['nodes'] if z['id']==u['id']);node['appear']=u['appear']
scene=next(z for z in plan['shots'] if abs(z['start']-47.32)<.01);scene['links']=a['final_links'];p.write_text(json.dumps(plan,ensure_ascii=False,indent=2));h.with_suffix('.patch.json').write_text(json.dumps(a,ensure_ascii=False,indent=2));h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model metadata repair from original source timing observations, mechanical application','elapsed':time.monotonic()-t,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'usage':d.get('usage')},indent=2));print('Applied local-model timing and chain metadata corrections',flush=True)
