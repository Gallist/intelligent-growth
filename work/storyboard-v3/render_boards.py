from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import pathlib,json,subprocess,sys
ROOT=pathlib.Path('$HOME/Downloads/ai视频/production');B=ROOT/'storyboard-iterations';v=int(sys.argv[1]);out=B/f'V{v}'/'visual';out.mkdir(exist_ok=True)
fontpath=str(ROOT/'assets/eva-ming.ttf')
def font(n):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Songti.ttc',n)
ref=ROOT.parent/'source-records/五年跳三回-职场复利-V3.mp4'
for shotfile in sorted((B/f'V{v}').glob('shot-??.json')):
 d=json.loads(shotfile.read_text());t=d['key_time'];im=Image.new('RGB',(1280,720),'#0c120e')
 if d.get('background_kind')=='blurred_speaker':
  bg=Image.open(ROOT/f'media/speaker/{min(1559,int(t*30)):05d}.jpg').convert('RGB').resize((1280,1302));bg=bg.crop((0,290,1280,1010)).filter(ImageFilter.GaussianBlur(26));bg=ImageEnhance.Color(bg).enhance(.4);im=Image.blend(im,bg,.14)
 draw=ImageDraw.Draw(im)
 x,y,w,h=d['speaker']
 if w>0 and h>0:
  x,y,w,h=map(int,[x,y,w,h]);source=Image.open(ROOT/f'media/speaker/{min(1559,int(t*30)):05d}.jpg').convert('RGB');ratio=max(w/source.width,h/source.height);source=source.resize((round(source.width*ratio),round(source.height*ratio)));left=(source.width-w)//2;top=(source.height-h)//2;source=source.crop((left,top,left+w,top+h));mask=Image.new('L',(w,h));md=ImageDraw.Draw(mask)
  if d.get('speaker_shape')=='circle':md.ellipse((0,0,w-1,h-1),fill=255)
  else:md.rounded_rectangle((0,0,w-1,h-1),radius=25,fill=255)
  im.paste(source,(x,y),mask)
 draw.text(tuple(d.get('title_xy',[50,70])),d['title'],font=font(int(d.get('title_size',38))),fill=d.get('title_color','#f2f1d9'))
 visible=[n for n in d['nodes'] if float(n.get('appear',d['start']))<=t]
 nodes={n['id']:n for n in visible}
 for line in d['links']:
  if line['from'] in nodes and line['to'] in nodes:
   a,b=nodes[line['from']],nodes[line['to']]
   ax,ay=line.get('from_xy',[a['x'],a['y']]);bx,by=line.get('to_xy',[b['x'],b['y']]);draw.line((ax,ay,bx,by),fill=line.get('color','#eee68c'),width=2)
 for n in visible:
  x,y,w,h=[int(n[z]) for z in ['x','y','w','h']];kind=n['kind'];color=n.get('color','#eee68c')
  try:Image.new('RGB',(1,1),color)
  except Exception:color='#eee68c'
  if kind=='card':
   draw.rectangle((x-w//2,y-h//2,x+w//2,y+h//2),outline='#485443',width=1)
   draw.text((x,y-20),n['label'],font=font(int(n.get('size',46))),fill=color,anchor='mm')
   draw.line((x-w//2+16,y+30,x+w//2-16,y+30),fill='#485443',width=1)
   draw.text((x,y+60),n.get('sublabel',''),font=font(20),fill='#a1a898',anchor='mm')
   draw.text((x,y+h//2+16),n.get('caption',''),font=font(18),fill='#a1a898',anchor='mm')
  elif kind=='cover':
   ident=n['id'];idx=ident.replace('work','');path=ROOT/f'assets/work-{idx}.jpg'
   if path.exists():im.paste(Image.open(path).convert('RGB').resize((w,h)),(x-w//2,y-h//2))
   else:draw.rectangle((x-w//2,y-h//2,x+w//2,y+h//2),outline='#d89073',width=3)
   draw.text((x,y+h//2+10),n['label'],font=font(20),fill=color,anchor='mt')
  elif kind=='pearl':
   p=Image.open(ROOT/'assets/pearl.png').convert('RGBA');p.thumbnail((w,h));im.paste(p,(x-p.width//2,y-p.height//2),p);draw.text((x,y+h//2+12),n['label'],font=font(22),fill='#f2f1d9',anchor='mt')
  elif kind=='dot':
   draw.ellipse((x-7,y-7,x+7,y+7),fill=color);draw.text((x,y+20),n['label'],font=font(22),fill=color,anchor='mt')
  else:
   f=font(int(n.get('size',max(22,min(32,h)))));anchor=n.get('anchor','mm');draw.text((x,y),n['label'],font=f,fill=color,anchor=anchor)
   if n.get('strike'):
    bounds=draw.textbbox((x,y),n['label'],font=f,anchor=anchor);draw.line((bounds[0],(bounds[1]+bounds[3])//2,bounds[2],(bounds[1]+bounds[3])//2),fill=color,width=2)
 subs=json.loads((ROOT/'media/reference-subtitles.json').read_text());text=next((s[2] for s in subs if s[0]<=t<s[1]),'');draw.text((640,676),text,font=font(27),fill='#f2f1d9',anchor='mm')
 if any(n['kind']=='cover' for n in visible):draw.text((96,155),'假设示例·封面为已有作品样例',font=font(18),fill='#a1a898')
 im.save(out/(shotfile.stem+'.png'))
 rp=out/(shotfile.stem+'-reference.jpg');subprocess.run([str(ROOT.parent/'runtime/bin/ffmpeg'),'-hide_banner','-loglevel','error','-ss',str(t),'-i',str(ref),'-frames:v','1','-vf','scale=640:360','-threads','1','-y',str(rp)],check=True)
 pair=Image.new('RGB',(1280,400),'#171b18');pair.paste(Image.open(rp),(0,40));pair.paste(im.resize((640,360)),(640,40));pd=ImageDraw.Draw(pair);pd.text((20,8),f'原V3 / {t:.2f}s',font=font(23),fill='white');pd.text((660,8),f'本地分镜V{v} / shot {d["id"]}',font=font(23),fill='white');pair.save(out/(shotfile.stem+'-compare.jpg'))
files=sorted(out.glob('*-compare.jpg'));sheet=Image.new('RGB',(1280,400*len(files)))
for i,p in enumerate(files):sheet.paste(Image.open(p),(0,i*400))
sheet.save(out/'comparison-sheet.jpg');print(str(out/'comparison-sheet.jpg'))
