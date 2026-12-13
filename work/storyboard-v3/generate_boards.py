import pathlib,json,urllib.request,time,concurrent.futures,hashlib,subprocess,sys
ROOT=pathlib.Path('$HOME/Downloads/ai视频/production/storyboard-iterations');ROOT.mkdir(exist_ok=True)
REF=pathlib.Path('$HOME/Downloads/ai视频/reference-project/五年跳三回-V3/工程/语义分镜与对象状态.json');reference=json.loads(REF.read_text());(ROOT/'reference-source.json').write_text(json.dumps(reference,ensure_ascii=False,indent=2))
base='http://127.0.0.1:18080'
def fetch(path,body=None):
 q=urllib.request.Request(base+path,data=None if body is None else json.dumps(body,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=600) as r:return json.load(r)
schema='''返回一个JSON对象，不要Markdown。字段id整数,start/end秒,key_time秒,title中文,speaker数组[x,y,w,h]（全0表示人物退场）,nodes数组(每项id,label,x,y,w,h,kind,color,appear；kind只能text/cover/pearl/dot；x/y是中心，w/h是尺寸；cover的id必须work1..work5；其他沿用六能力ID),links数组(每项from,to),motion中文,reference_match中文。画布1280x720，字幕保留y640..710；人物视频为800x814按比例裁切；坐标必须保证不重叠人物和字幕。最多8个node，不要输出多余字段。'''
looks=['人物框[48,54,450,570]；右侧观点，重点为断开的线。标题五年，跳三回。','人物小窗[1100,470,130,150]，专业节点x100y360，五作品封面x330/510/690/870/1050,y355，封面尺寸140x185。标题一个专业，五年作品。标假设示例。','人物框[48,54,450,570]，右侧两行反问我喜欢什么/就做什么？','人物小窗[1100,470,130,150]，同专业和五封面，斜线依次连接，标题递进关系。','左人物[48,54,450,570]，右清单x740，y235/310/385/460；数学基础17.95、工程经验20.59、平台规则22.77、产品尝试26.27依次出现，前项保留。key_time28.8','左人物；右六能力清单x735y210/270/330/390/450/510，产品尝试暖色划掉，用户理解32、新的机会34出现，前序保留。','左人物；右侧六节点变斜向递进路径，从x650y535到x1100y290，按原声40.01/40.73/41.27再进一步。','人物先保留后退场，同六能力ID由清单变两行经历点(680/860/1040,300/440)，再展开，标题每个经历，都有价值。','人物退场，全画面六珍珠，x135/335/535/735/935/1135，y340/420/470/470/420/340；标签身份保持，49.58连线成弧形项链；标题每个经历，一颗珍珠。结论连成自己的项链。']
identity={'endpoint':base,'models':fetch('/v1/models'),'reference_file':str(REF),'sha256':hashlib.sha256(REF.read_bytes()).hexdigest(),'server_processes':subprocess.check_output(['ps','-ww','-axo','pid=,command='],text=True).splitlines()};identity['server_processes']=[x for x in identity['server_processes'] if 'llama-server --model' in x and '/bin/zsh' not in x];(ROOT/'identity.json').write_text(json.dumps(identity,ensure_ascii=False,indent=2))

def one(version,index):
 scene=reference['scenes'][index];folder=ROOT/f'V{version}';folder.mkdir(exist_ok=True);prefix=folder/f'shot-{index+1:02d}'
 prompt=f'用本地模型复刻原52秒V3分镜。这里只生成第{index+1}镜，时段与构图必须一致，不自由换分镜。\n'+schema+'\n原V3分镜证据：'+json.dumps(scene,ensure_ascii=False)+'\n实际看片后的定位：'+looks[index]+'\n六稳定ID：math,engineering,platform,product,user,opportunity；标签数学基础、工程经验、平台规则、产品尝试、用户理解、新的机会。'
 if version>1:
  prompt+='\n增加字段title_xy:[x,y],title_size整数,background_kind:solid/blurred_speaker,speaker_shape:rounded/circle。只有原镜含封面时用cover，只有末镜才用pearl；六ID贯穿全片不代表每镜全部出现。开场/反问镜禁止提前出现珍珠或封面。text节点可用size字段控制字号；color只用#f2f1d9/#eee68c/#a1a898/#d89073。'
  reviewpath=ROOT/f'V{version-1}'/'visual-review.json'
  if reviewpath.exists():
   review=json.loads(reviewpath.read_text());prompt+='\n实际图像审查问题：'+json.dumps(review.get('findings',{}).get(str(index+1),[]),ensure_ascii=False)
  prior=json.loads((ROOT/f'V{version-1}'/f'shot-{index+1:02d}.json').read_text());prompt+='\n上一版：'+json.dumps(prior,ensure_ascii=False)+'\n修订要求：逐项对比原V3时段、构图、节点顺序及人物尺度。修复任何遗漏/不一致。保留准确处，不为版本号而改设计。所有node底部<620；title顶区80..160，人物右边界498，文字清单左边界>=610。若是封面/珍珠全幅镜不要套左人右表。key_time必须落在本镜内；show完整落定状态。'
 body={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.15,'max_tokens':1700,'chat_template_kwargs':{'enable_thinking':False}}
 prefix.with_suffix('.request.json').write_text(json.dumps(body,ensure_ascii=False,indent=2));start=time.monotonic();result=fetch('/v1/chat/completions',body);prefix.with_suffix('.response.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));choice=result['choices'][0]
 if choice.get('finish_reason')=='length':raise RuntimeError(f'V{version} shot{index+1} truncated')
 content=choice['message'].get('content','').strip();content=content.removeprefix('```json').removeprefix('```').removesuffix('```').strip();d=json.loads(content)
 for key in ['id','start','end','key_time','title','speaker','nodes','links','motion','reference_match']:
  if key not in d:raise ValueError('missing '+key)
 if abs(d['start']-scene['in'])>.02 or abs(d['end']-scene['out'])>.02:raise ValueError('timeline mismatch')
 if not d['start']<=d['key_time']<d['end']:raise ValueError('key time outside scene')
 prefix.with_suffix('.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));prefix.with_suffix('.receipt.json').write_text(json.dumps({'model':result.get('model'),'elapsed':time.monotonic()-start,'usage':result.get('usage'),'sha256':hashlib.sha256(json.dumps(d,ensure_ascii=False).encode()).hexdigest()},ensure_ascii=False,indent=2));print(json.dumps({'version':version,'shot':index+1,'seconds':round(time.monotonic()-start,1)}),flush=True);return d
for version in [int(sys.argv[1]) if len(sys.argv)>1 else 1]:
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:boards=list(pool.map(lambda i:one(version,i),range(9)))
 (ROOT/f'V{version}'/'storyboard.json').write_text(json.dumps({'version':version,'shots':boards,'authorship':'Actual local model responses; visual comparison pending'},ensure_ascii=False,indent=2))
 print('V'+str(version)+' JSON complete; visual gate remains',flush=True)
