import pathlib,json,time,urllib.request,importlib.util
root=pathlib.Path(__file__).resolve().parent; task=root.parent
out=root/'v1';out.mkdir(exist_ok=True)
s=importlib.util.spec_from_file_location('validator',root/'validate_decisions.py');v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
# Both complete source timeline and complete evidence-based benchmark are included.
prompt=(root/'prompt-template.md').read_text().replace('{{SOURCE_TIMELINE}}',(task/'source/source-timeline.md').read_text()).replace('{{REFERENCE_ANALYSIS}}','实证标杆：竖屏真人近景约82%，黑底图卡约18%。主线为冲突→机制→例子/操作→总结；三段图卡解释关系/分类/流程，图卡近黑暖光、左上短标题、右上真实人物圆形画中画，橙绿淡紫节点随解说逐步揭示。真人段只有上方短标题与胸前短字幕。不要复制200W经营自述，不强塞三类产品。当前素材应把复利断裂、递进关系、创业例子、珍珠项链连为完整论证。' ).replace('{{ITERATION_FEEDBACK}}','V1，首轮。真人约82%、图卡约18%（允许15%–25%），图卡集中解释递进关系，其余真人口播。适当剪枝但保留语义完整，不能只剪成15秒示例。图卡内所有visual_labels必须对应本段真实原声且按出现顺序。建议6–10段，以便渲染。')
(out/'prompt.md').write_text(prompt)
messages=[{'role':'user','content':prompt}]
for attempt in range(1,4):
 payload={'model':'SenseNova-6.8-Code2Video','messages':messages,'temperature':0.2,'max_tokens':1100,'stream':False}
 prefix='' if attempt==1 else f'repair-{attempt}-'
 (out/(prefix+'request.json')).write_text(json.dumps(payload,ensure_ascii=False,indent=2))
 started=time.time()
 req=urllib.request.Request('http://127.0.0.1:18081/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=1200) as r: response=json.load(r)
 (out/(prefix+'response.json')).write_text(json.dumps(response,ensure_ascii=False,indent=2))
 raw=response['choices'][0]['message']['content'];err=None
 try:
  plan=json.loads(raw.strip().removeprefix('```json').removesuffix('```').strip());result=v.validate(plan)
  duration=result['duration'];diagram=sum(s['source_end']-s['source_start'] for s in plan['segments'] if s['visual_kind']!='talking_head')
  result.update(diagram_fraction=diagram/duration,seconds=round(time.time()-started,2),usage=response.get('usage'))
  if not .15<=diagram/duration<=.25: raise ValueError(f'图卡比例{diagram/duration:.3f}超出15%–25%，请让更多段为talking_head，只保留解释关键递进关系的图卡。')
  (out/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));(out/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False));break
 except Exception as e:
  err=str(e);(out/(prefix+'error.txt')).write_text(err);print('Attempt',attempt,err,flush=True)
  # Keep within 4K context by reusing original prompt, not accumulating all repairs.
  messages=[{'role':'user','content':prompt+'\n上一输出未通过，错误：'+err+'\n上次输出：'+raw+'\n请返回修正后的完整JSON。'}]
else:raise SystemExit('No valid plan after three attempts')
