from pathlib import Path
p=Path('tools/render_all_modules_r17.py');s=p.read_text()
s=s.replace("dark=(150<=t<155.4", "dark=(132.433<=t<136.6 or 141.4<=t<145.4 or 150<=t<155.4")
s=s.replace(" if t<150:\n",''' if t<136.6:
  u=t-132.433;badge(im,'Codex 的默认 · 机制示意',dark=True)
  terminal(im,28,181,900,166,['$ write ../outside-project.txt','permission denied · outside workspace','network access: disabled'],u+1,highlight=1 if t<135.6 else 2)
  reveal(im,'只改项目文件夹里的东西',34,365,46,t,132.5,color=WHITE)
  reveal(im,'而且 不联网',35,430,48,t,135.6,color='#df6b7a')
 elif t<141.4:
  title(im,'沙箱','sandbox',size=122);prop(im,'sandbox-dome',597,261,408,487);prop(im,'keyboard',817,459,247,100,-8)
  reveal(im,'一间隔离的屋子',35,220,41,t,137.44)
  reveal(im,'里面怎么折腾，都改不到',35,286,31,t,138.56)
  reveal(im,'屋子外面',35,366,69,t,139.76,color=RED)
 elif t<145.4:
  u=t-141.4;title(im,'权限','permission',True,size=110)
  terminal(im,360,123,568,309,['$ python -m pip install','  -r requirements.txt','Network access required','Allow outside sandbox?','1. Yes, proceed','2. No, cancel'],u+1.1,highlight=3 if t>=143.12 else -1)
  reveal(im,'要出这个文件夹',34,237,38,t,141.4,color=WHITE)
  reveal(im,'要联网',34,301,41,t,142.52,color=WHITE)
  reveal(im,'得先问过你',34,371,48,t,143.12,color=GOLD)
 elif t<150:
''',1)
s=s.replace(" if id=='M01':mode='M01-existing'\n","")
s=s.replace(" if id=='M01':normalize(T/'out/modules/M01-constraints/visual.mp4',part,0,n)\n elif mode=='retained-host':"," if mode=='retained-host':")
p.write_text(s)

