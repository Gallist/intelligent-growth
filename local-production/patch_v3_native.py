from pathlib import Path
import json,time,urllib.request,re
p=Path(__file__).resolve().parent/'v3';base=json.loads((p/'plan.json').read_text());(p/'second-plan-structure-valid-semantic-failed.json').write_text(json.dumps(base,ensure_ascii=False,indent=2))
prompt='''你前两次V3仍没完成关键审稿，现只返回局部替换JSON：根replacements，每项index（原数组序号）与segments（替换该段的一或多段）。不要返回整个计划。你必须自行给完整替换段的source_start/source_end/headline/visual_kind/visual_labels，图卡有label_times相对新段开始。
原index3是19.24–35.50的chain：标签大学数学/大厂工程师/算法和平台规则/第一个产品，时间4.14/6.78/8.96/12.46。它开头4.14秒空图，须把19.24–23.15“牛人六件事递进”保为真人，之后23.38–35.50的专业到产品才作steps；你可自行选择后段结束33.68或35.50，绝不切半句话。四标签源时刻23.38/26.02/28.20/31.70，请你准确重算相对时间。
原index5是42.66–53.15的人名例子steps。这里用数学/楼宇/算法图标来代表张一鸣王兴黄峥会造成错误关系，硬性改为talking_head，visual_labels:[]，去除label_times，标题可空或短，不能再返回steps。
其余9段已经通过，不要修改。本次只返回index3、index5两个replacements。专业图卡加尾部75.50–80.18珍珠图合计约17秒，接近18%；不能再增加人名图卡。你的核心决定由真实输出保留，不由Codex代改。'''
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.1,'max_tokens':600,'stream':False,'chat_template_kwargs':{'enable_thinking':False}};(p/'patch-request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2));q=urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'});t=time.monotonic()
with urllib.request.urlopen(q,timeout=1200) as r:res=json.load(r)
(p/'patch-response.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));(p/'patch-timing.json').write_text(json.dumps({'seconds':time.monotonic()-t}));assert res['choices'][0]['finish_reason']=='stop';s=res['choices'][0]['message']['content'];m=re.findall(r'```(?:json)?\s*(.*?)```',s,re.S);patch=json.loads(m[0] if m else s);assert set(patch)=={'replacements'};updates={v['index']:v['segments'] for v in patch['replacements']};assert set(updates)=={3,5};o={'segments':[]}
for i,seg in enumerate(base['segments']):o['segments'].extend(updates[i] if i in updates else [seg])
(p/'patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2));(p/'plan.json').write_text(json.dumps(o,ensure_ascii=False,indent=2));print(p/'plan.json')
