import pathlib,json,subprocess,hashlib,time
R=pathlib.Path('$HOME/Downloads/ai视频/source-records');temp=pathlib.Path('$HOME/visual-video/work/private-media/weiyu-playback.json');d=json.loads(temp.read_text());urls=d['media'];outputs=[]
for kind,needle in [('video','media-video'),('audio','media-audio')]:
 url=next(u for u in urls if needle in u);p=R/('weiyu-7690102800625224969-'+kind+'.mp4')
 result=subprocess.run(['curl','--fail','--silent','--show-error','--location','--retry','2','--limit-rate','2M','--referer','https://www.douyin.com/','--output',str(p),url],capture_output=True,text=True)
 if result.returncode:raise RuntimeError('media download failed '+kind+' curl code '+str(result.returncode))
 print(json.dumps({'media':kind,'bytes':p.stat().st_size}),flush=True);outputs.append(p)
ff=str(R.parent/'runtime/bin/ffmpeg');out=R/'喂鱼-标杆-7690102800625224969.mp4'
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-i',str(outputs[0]),'-i',str(outputs[1]),'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',str(out)],check=True)
probe=json.loads(subprocess.check_output([str(R.parent/'runtime/bin/ffprobe'),'-v','error','-show_streams','-show_format','-of','json',str(out)],text=True))
if not any(s['codec_type']=='video' for s in probe['streams']) or not any(s['codec_type']=='audio' for s in probe['streams']):raise RuntimeError('missing media stream')
subprocess.run([ff,'-hide_banner','-loglevel','error','-i',str(out),'-f','null','-','-threads','2'],check=True)
receipt={'source':'https://www.douyin.com/video/7690102800625224969','title':d['title'],'observed_author':'喂鱼AI+IP操盘手','browser_playback_duration':d['videos'][0]['duration'],'path':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'streams':[{'type':s['codec_type'],'duration':s.get('duration'),'width':s.get('width'),'height':s.get('height')} for s in probe['streams']],'full_decode':'passed','target_match':'Historical user-specified reference in Feishu-exported conversation; current spoken name魏鱼 likely same; no independent学院 identity verification'}
(R/'喂鱼-标杆-下载与核验.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2));temp.unlink()
for p in outputs:p.unlink()
print(json.dumps(receipt,ensure_ascii=False),flush=True)
