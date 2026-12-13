import pathlib,json,time,urllib.request,importlib.util
p=pathlib.Path(__file__).resolve().parent;out=p/'v1'
s=importlib.util.spec_from_file_location('v',p/'validate_decisions.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
raw=json.loads((out/'response.json').read_text())['choices'][0]['message']['content']
prompt='请修正你生成的以下JSON。只输出完整合法JSON，根对象只能有segments，删除额外_note。所有原段源时间、标题、文案原则上保留；当前chain图卡20.27秒占约27%，超出15%–25%，请将这一段在完整语句边界拆为talking_head和chain，使总图卡占比15%–25%，其余段仍talking_head。可选语句边界：23.38大学学数学，26.02大厂做工程师，28.20知道大厂算法，30.00平台算法游戏规则，31.70创业第一个产品，33.80产品不性感，35.76折了，36.62又找到了清晰用户聚焦，40.36又做新的蓝海，42.66这个人是谁，43.65结束。拆分后labels只属于相应原声范围。字段严格source_start/source_end/headline/visual_kind/visual_labels。不要解释。\n'+raw
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.1,'max_tokens':1100,'stream':False}
(out/'repair-final-request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2))
for _ in range(60):
 try: urllib.request.urlopen('http://127.0.0.1:18081/health',timeout=2);break
 except Exception:time.sleep(2)
t=time.time();req=urllib.request.Request('http://127.0.0.1:18081/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=1200) as r:res=json.load(r)
(out/'repair-final-response.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
raw=res['choices'][0]['message']['content'];plan=json.loads(raw.strip().removeprefix('```json').removesuffix('```').strip());val=v.validate(plan)
d=sum(a['source_end']-a['source_start'] for a in plan['segments'] if a['visual_kind']!='talking_head');val.update(diagram_fraction=d/val['duration'],seconds=time.time()-t,usage=res.get('usage'))
(out/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));(out/'validation.json').write_text(json.dumps(val,ensure_ascii=False,indent=2));print(json.dumps(val,ensure_ascii=False))
