from pathlib import Path
import json,time,urllib.request,re
p=Path(__file__).resolve().parent/'v3';first=json.loads((p/'response.json').read_text());raw=first['choices'][0]['message']['content'];prompt='''请你自己修正刚才V3 JSON，返回完整JSON，不要说明。保留真实原声先后次序，不能由编辑替改你的决策。根segments，各段source_start/source_end/headline/visual_kind/visual_labels，图卡另label_times。
实际验证错误与新实片约束：
1. 每图卡最多4标签。你第3段5标签不可渲染，16.46还超过段长16.26。数学/工程师/规则/产品可在23.38–35.50图卡，源起点23.38/26.02/28.20/31.70，你自行选择，不要加“牛人六件事”占第五位置。
2. label_times必须严格小于段长；64.52–72.55最后8.03正好等段长，永不出现。此段仍为真人比较合适，图文/视频关系图不是珍珠，当前公共renderer只支持专业三卡+产品或珍珠关系，不能用数学楼宇图标代表张一鸣王兴黄峥。人名例子保真人。
3. 对照格掌门，图卡只选两处解释：专业到产品、珍珠连接，总约15%–25%，真人主导；不能整段把例子改图卡。
4. 结尾在说完“连成项链”后回真人收束，可源80.26–81.45真人；原声不能拆/改。珍珠图卡可75.50–80.18，经历/作品/珍珠源词75.50/78.00/79.10；图卡之后回真人说连成项链，这由你判断。
5. 普通真人headline允许空字符串，关键标题≤12字。全部源时间0–81.45，不重叠按顺序，visual_kind仅talking_head/steps/chain；真人visual_labels必须[]。
你刚才完整JSON：\n'''+raw
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.1,'max_tokens':1500,'stream':False,'chat_template_kwargs':{'enable_thinking':False}}
(p/'first-plan-invalid.json').write_text((p/'plan.json').read_text());(p/'repair-request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2));req=urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'});t=time.monotonic()
with urllib.request.urlopen(req,timeout=1200) as r:res=json.load(r)
(p/'repair-response.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));(p/'repair-timing.json').write_text(json.dumps({'seconds':time.monotonic()-t}));assert res['choices'][0]['finish_reason']=='stop';s=res['choices'][0]['message']['content'];m=re.findall(r'```(?:json)?\s*(.*?)```',s,re.S);o=json.loads(m[0] if m else s);(p/'plan.json').write_text(json.dumps(o,ensure_ascii=False,indent=2));print(p/'plan.json')
