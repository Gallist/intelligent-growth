from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"KeyReelR09.tsx").read_text().replace("KeyReelR09:React.FC","KeyReelR10:React.FC").replace("KeyReelPatchR09:React.FC","KeyReelPatchR10:React.FC").replace("patchIndices=[0,1,2,3,4,5,6]","patchIndices=[0,1,4,5,6]")
s=s.replace('t={34} enter="info"','t={25} enter="info"').replace('t={45} enter="pop"','t={55} enter="pop"').replace('t={66} enter="info"','t={75} enter="info"')
s=s.replace('M1605 390V457L1512 557','M1605 390V457L1330 620')
a=s.index("const Cloud:");b=s.index("const Data:",a)
s=s[:a]+'''const Cloud:React.FC=()=>{
 const f=useCurrentFrame();const items=[["循环",145,132,0,95,"loop",240],["工具",645,255,19,66,"tools",174],["权限",127,403,35,97,"permission",246],["沙箱",680,505,53,79,"sandbox",195],["AGENTS.md",1155,526,74,74,"",440],["Skill",1560,105,111,92,"",228],["压缩",1570,765,126,91,"compact",220],["子 Agent",420,823,145,78,"sub-agent",340],["验收",1135,790,165,118,"verification",305]] as const;
 return <AbsoluteFill><Bg dark/>
 <div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 65% 38%,#524b3938,transparent 61%),repeating-linear-gradient(0deg,transparent 0px,transparent 108px,#716d5626 113px,transparent 126px)",filter:"blur(7px)",transform:`translateX(${f*1.1}px)`}}/>
 <div style={{position:"absolute",left:1055,top:280,fontFamily:FONT.didone,fontStyle:"italic",fontWeight:900,fontSize:190,letterSpacing:-8,color:"#f3ecd8",textShadow:"4px 7px 0 #897b5f88,9px 14px 12px #0008",transform:`translateX(${(1-e(f,0,18))*130}px)`,opacity:e(f,0,18)}}>Harness</div>
 {items.map(([n,x,y,at,z,sub,w],i)=>{const q=e(f,at,13),light=p(f,at,7)*(1-p(f,at+9,17)),settle=p(f,at,21);return <div key={n} style={{position:"absolute",left:x,top:y,width:w,height:sub?z+58:z+34,opacity:q,transformOrigin:"50% 50%",transform:`perspective(1200px) translate(${(i%2?1:-1)*(1-q)*180}px,${(1-q)*60}px) scale(${.58+.42*q+.10*light}) rotate(${(i%2?1:-1)*(1.5+5*(1-settle))}deg)`,background:`linear-gradient(135deg,rgba(165,144,96,${.13+.42*light}),#25221b 72%)`,boxShadow:`0 15px 22px #000b,0 0 ${light*36}px #bca36d66`,border:"1px solid #a68b555c"}}>
 <div style={{position:"absolute",left:-12,top:-12,width:20+6*light,height:20+6*light,background:"#d8b86d",transform:"rotate(45deg)",boxShadow:`0 0 ${13+12*light}px #d2a75d`}}/>
 <TitleFX text={n} x={14} y={6} size={z} sx={.84} font={/^[a-z]/i.test(n)?FONT.didone:FONT.song} preset="cream" depth={3} glow={0}/>
 {sub?<div style={{position:"absolute",left:19,bottom:7,fontFamily:FONT.didone,fontStyle:"italic",fontSize:22,color:"#c8b58a",opacity:.88}}>{sub}</div>:null}
 <div style={{position:"absolute",bottom:0,left:0,height:3,width:`${100*settle}%`,background:"#d6ba76",opacity:light*.85}}/>
 </div>})}
 </AbsoluteFill>;
};
'''+s[b:]
s=s.replace('big=f>=110,q=p(f,152,46)','big=f>=108,q=p(f,153,48)').replace('t={65} enter="info"','t={82} enter="info"').replace('opacity:1-p(f,147,8)','opacity:1-p(f,158,8)').replace('opacity:e(f,149,10)','opacity:e(f,159,14)').replace('opacity:e(f,176,12)','opacity:e(f,189,9)')
# Word-level tags and round action anchors.
s=s.replace('shift=p(f,132,14)','shift=p(f,130,14)').replace('rounds=[138,162,186]','rounds=[133,153,174]').replace('84+i*17','[76,99,112][i]').replace('t={30} enter="info"','t={44} enter="info"')
(t/"KeyReelR10.tsx").write_text(s)
for src,dst in [("key-r09-entry.tsx","key-r10-entry.tsx"),("key-r09-patch-entry.tsx","key-r10-patch-entry.tsx")]:
 (t/dst).write_text((t/src).read_text().replace("R09","R10"))

