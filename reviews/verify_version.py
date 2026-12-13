#!/usr/bin/env python3
"""Read-only media QA. Geometry warnings are estimates, never automatic visual passes."""
import argparse,json,pathlib,subprocess,re,unicodedata
p=argparse.ArgumentParser();p.add_argument('video',type=pathlib.Path);p.add_argument('plan',type=pathlib.Path);a=p.parse_args()
a.video=a.video.resolve();a.plan=a.plan.resolve();root=pathlib.Path(__file__).resolve().parent
out=root/(a.video.stem+'-verification');out.mkdir(exist_ok=True)
bin=pathlib.Path('$HOME/Downloads/ai视频/runtime/bin');ff=bin/'ffmpeg'
def cmd(args):return subprocess.run(list(map(str,args)),capture_output=True,text=True)
def save(name,obj):(out/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
probe=cmd([bin/'ffprobe','-v','error','-show_format','-show_streams','-of','json',a.video]);probe.check_returncode();meta=json.loads(probe.stdout);save('probe.json',meta)
q=cmd([ff,'-nostdin','-hide_banner','-nostats','-threads','2','-i',a.video,'-af','ebur128=peak=true','-f','null','-']);(out/'decode-audio.log').write_text(q.stderr)
summary=q.stderr.rsplit('Summary:',1)[-1];get=lambda pat:float(re.search(pat,summary)[1]) if re.search(pat,summary) else None
plan=json.loads(a.plan.read_text());work=a.video.parent/(a.video.stem+'-work');clock=json.loads((work/'actual-clock.json').read_text());cfg=clock['canvas'];duration=float(meta['format']['duration'])
checks={'video':str(a.video),'decode_exit':q.returncode,'has_audio':any(s['codec_type']=='audio' for s in meta['streams']),'duration':duration,'clock_duration':clock['duration'],'duration_difference':duration-clock['duration'],'lufs':get(r'I:\s*([\d.-]+) LUFS'),'true_peak_dbtp':get(r'Peak:\s*([\d.-]+) dBFS'),'geometry_warnings':[],'sample_frames':[],'manual_retest':['black stripe/crop and face clipping','title legibility / PIP collision','Chinese semantic wrapping','chain connected across rows','progressive reveal synchronized with speech','caption correctness / audible cut continuity','complete ending']}
for s in clock['segments']:
 i=s['segment'];segment=plan['segments'][i];start=s['output_start'];end=s['output_end'];times=[('mid',(start+end)/2)]
 for j,t in enumerate(segment.get('label_times',[])):
  for label,delta in [('pre',-.12),('post',.12)]:
   at=start+float(t)+delta
   if start<=at<end:times.append((f'reveal{j}-{label}',at))
 titlefile=work/f'{i}-headline.txt';title=titlefile.read_text() if titlefile.exists() else segment.get('headline','')
 if s['visual_kind']!='talking_head':
  for n,line in enumerate(title.splitlines()):
   width=sum(1 if unicodedata.east_asian_width(c) in 'WF' else .55 for c in line)*38
   y=cfg.get('headline_y',115)+n*45
   if 55+width>cfg['width']-194 and y<244 and y+40>90:checks['geometry_warnings'].append({'segment':i,'issue':'estimated title/PIP bounding-box overlap; inspect frame','line':line})
 for label,t in times:
  path=out/f's{i:02}-{label}-{t:.3f}.jpg';r=cmd([ff,'-nostdin','-hide_banner','-loglevel','error','-threads','2','-ss',t,'-i',a.video,'-frames:v','1','-q:v','3','-y',path]);r.check_returncode();checks['sample_frames'].append({'segment':i,'kind':label,'time':t,'path':str(path)})
save('result.json',checks);print(json.dumps({k:v for k,v in checks.items() if k!='sample_frames'},ensure_ascii=False,indent=2))
