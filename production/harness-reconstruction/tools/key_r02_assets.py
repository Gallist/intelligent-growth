from PIL import Image,ImageDraw,ImageOps
from pathlib import Path
r=Path.cwd();o=r/'xiaopu-native/template/public/key-r02';o.mkdir(exist_ok=True)
p=r/'xiaopu-native/template/public'
car=Image.open(p/'library/props/ev-hatchback.webp').convert('RGBA')
# derive shell and wheels from the same asset; masked cutaway is explanatory, not CAD.
a=car.getchannel('A');mask=Image.new('L',car.size,255);d=ImageDraw.Draw(mask)
d.ellipse((13,298,161,572),fill=0);d.ellipse((423,310,655,636),fill=0);d.ellipse((1000,526,1137,610),fill=0)
import PIL.ImageChops as C
car.putalpha(C.multiply(a,mask));car.save(o/'car-shell.png')
source=Image.open(p/'library/props/ev-hatchback.webp').convert('RGBA')
for name,b in [('wheel-rear',(18,305,161,567)),('wheel-front',(432,325,646,632))]:
 im=source.crop(b);m=Image.new('L',im.size);ImageDraw.Draw(m).ellipse((1,1,im.width-2,im.height-2),fill=255);im.putalpha(C.multiply(im.getchannel('A'),m));im.save(o/(name+'.png'))
im=Image.open(p/'evidence/langchain.png').convert('RGB');bg=Image.new('RGB',(1620,1720),im.getpixel((1500,1200)));bg.paste(im,(0,0));bg.save(o/'langchain-padded.png')
im=Image.open(p/'evidence/metr.png').convert('RGB');im.crop((225,645,1355,1220)).save(o/'metr-chart.png')
im=Image.open(p/'evidence/openai.png').convert('RGB');im.crop((457,565,1142,1195)).save(o/'document.png')

