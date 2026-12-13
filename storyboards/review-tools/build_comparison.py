from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
R=Path(__file__).resolve().parents[1]
font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',28)
refs=['1.5','15','32','76','138','167']
names=['01-opening','02-misconception','03-explain-early','04-explain-complete','05-pearl','06-ending']
labels=['开场','真人口播','图卡初态','图卡完成','连接隐喻','总结']
root=R/'revised'
out=root/'comparison';out.mkdir(parents=True,exist_ok=True)
for scheme in ['A','B','C']:
 pairs=[]
 for t,n,l in zip(refs,names,labels):
  a=Image.open(R/'reference-frames'/f'{t}.png').convert('RGB')
  b=Image.open(root/scheme/f'{n}.png').convert('RGB')
  assert a.size==b.size==(720,1280),(a.size,b.size)
  pair=Image.new('RGB',(1440,1340),'#16181c');pair.paste(a,(0,60));pair.paste(b,(720,60));d=ImageDraw.Draw(pair)
  d.text((20,15),f'标杆 {t}s · {l}',font=font,fill='white');d.text((740,15),f'候选 {scheme} · {l}',font=font,fill='white')
  pair.save(out/f'{scheme}-{n}.jpg',quality=94);pairs.append(pair)
 sheet=Image.new('RGB',(1440,3*670),'#16181c')
 for i,p in enumerate(pairs):sheet.paste(p.resize((720,670)),((i%2)*720,(i//2)*670))
 sheet.save(out/f'{scheme}-comparison.jpg',quality=94)
print(out)
