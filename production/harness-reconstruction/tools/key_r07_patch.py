from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"KeyReelR06.tsx").read_text().replace('useCurrentFrame} from "remotion"','useCurrentFrame,Freeze} from "remotion"').replace('KeyReelR06:React.FC','KeyReelR07:React.FC').replace('KeyReelPatchR06:React.FC','KeyReelPatchR07:React.FC').replace('patchIndices=[0,2,6]','patchIndices=[1,2]')
a=s.index("const Loop:");b=s.index("const Outer:",a)
s=s[:a]+'''const Loop:React.FC=()=>{
 const f=useCurrentFrame(),intro=f<54,fold=p(f,112,36),ring=p(f,119,28),remove=p(f,197,33),red=p(f,226,29);
 const cx=960,cy=568,rx=420,ry=286;
 const items=[{title:"大脑",sub:"model",at:54,x:475,y:270,tx:960,ty:237,dark:true,body:["模型理解任务","生成下一步判断"]},{title:"指令",sub:"instructions",at:70,x:1445,y:270,tx:1365,ty:500,dark:false,body:["理解任务目标","按要求执行并验收"]},{title:"记忆",sub:"memory",at:97,x:475,y:735,tx:555,ty:500,dark:false,body:["AGENTS.md","项目规则 · 历史上下文"]},{title:"工具",sub:"tools",at:85,x:1445,y:735,tx:960,ty:803,dark:true,body:["read · edit · bash","调用工具，获得结果"]}];
 const lerp=(a:number,b:number,q:number)=>a+(b-a)*q;
 if(intro)return <Freeze frame={113}><Car/></Freeze>;
 return <AbsoluteFill><Bg/>
 <svg width="1920" height="1080" style={{position:"absolute"}}>
 <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={red>.45?RED:I} strokeWidth="5.5" pathLength="1" strokeDasharray={`${ring} 1`} transform="rotate(-3 960 568)"/>
 {[.11,.38,.66,.88].map((v,i)=>{const a=v*Math.PI*2+(f-119)*.004,x=cx+rx*Math.cos(a),y=cy+ry*Math.sin(a);return <g key={i} transform={`translate(${x} ${y}) rotate(${Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI})`} opacity={ring}><path d="M-16 -10 L7 0 L-16 10" fill="none" stroke={red>.45?RED:I} strokeWidth="4.5" strokeLinecap="round"/></g>})}
 </svg>
 {items.map((z,i)=>{const q=e(f,z.at,10),local=p(f,112+i*3,32),brain=i===0,dx=lerp(z.x,z.tx,local),dy=lerp(z.y,z.ty,local)-(brain?remove*390:0),w=lerp(866,brain?284:312,local),h=lerp(400,184,local),flip=Math.sin(local*Math.PI)*55,opacity=brain?1-p(f,219,17):1;return <div key={z.title} style={{position:"absolute",left:dx-w/2,top:dy-h/2,width:w,height:h,opacity:q*opacity,transform:`perspective(1400px) rotateY(${(i%2?1:-1)*flip}deg) translateY(${(1-q)*24}px) rotate(${[-1,1,-2,1][i]*local}deg)`,background:brain&&local>.6?"linear-gradient(145deg,#e9d5a0,#cdb578)":z.dark&&local<.5?"linear-gradient(145deg,#202522,#101412)":"linear-gradient(145deg,#fbf8ee,#e5dfd1)",boxShadow:"5px 16px 22px #201b1538,0 2px 4px #0003",overflow:"hidden"}}>
 <div style={{position:"absolute",left:0,top:0,width:"100%",height:"100%",backgroundImage:`url(${staticFile("library/textures/concrete030.jpg")})`,backgroundSize:"cover",opacity:.16,mixBlendMode:z.dark&&local<.5?"screen":"multiply"}}/>
 <div style={{position:"absolute",left:lerp(32,0,local),top:lerp(32,16,local),width:local>.5?"100%":245,textAlign:local>.5?"center":"left",fontFamily:FONT.song,fontWeight:900,fontSize:lerp(108,100,local),color:z.dark&&local<.5?WHITE:I,lineHeight:1.04,letterSpacing:-5,transform:"scaleX(.85)"}}>{z.title}</div>
 <div style={{position:"absolute",left:lerp(34,0,local),top:lerp(157,133,local),width:local>.5?"100%":245,textAlign:local>.5?"center":"left",fontFamily:FONT.didone,fontStyle:"italic",fontSize:lerp(32,25,local),color:z.dark&&local<.5?"#c3a57b":"#736c5a"}}>{z.sub}</div>
 <div style={{position:"absolute",left:312,top:71,right:28,opacity:(1-local)*(1-local),fontFamily:i===3?FONT.mono:FONT.sans,fontSize:43,fontWeight:600,lineHeight:1.55,color:z.dark?WHITE:I}}>{z.body.map((b,j)=><div key={b} style={{marginBottom:20,background:j===1&&!z.dark?"#ddc77b":"transparent",padding:"5px 8px"}}>{b}</div>)}{i===0?<div style={{display:"grid",gridTemplateColumns:"repeat(4,1fr)",gap:9,marginTop:12}}>{["AI","计划","推理","执行","记忆","工具","检查","反馈"].map(x=><div key={x} style={{fontSize:22,textAlign:"center",background:"#ede7d6",color:I,borderRadius:8,padding:"10px 2px"}}>{x}</div>)}</div>:null}</div>
 </div>})}
 <div style={{opacity:p(f,155,17)*(1-red)}}><div style={{position:"absolute",left:64,top:91,width:170,height:98,background:"#d8c18b",boxShadow:"4px 9px 12px #0002"}}/><T text="大脑" x={72} y={87} size={88} sx={.86}/><T text="= 模型" x={249} y={91} size={82} sx={.85}/></div>
 <div style={{opacity:red}}><T text="剩下的，全是" x={66} y={79} size={85} sx={.86}/><EnBack text="everything except the model" x={77} y={185} size={33}/><TitleFX text="Harness" x={720} y={440} size={154} font={FONT.didone} preset="red" depth={2} glow={0}/></div>
 </AbsoluteFill>
};
'''+s[b:]
a=s.index("const Outer:");b=s.index("const Evidence:",a)
s=s[:a]+'''const Outer:React.FC=()=>{
 const f=useCurrentFrame(),cx=960,cy=582,rx=338,ry=238,orx=565,ory=402;
 const trace=p(f,21,44),section=p(f,161,10),divisions=[36,51,43,65],starts=[99,116,132,146];
 const sectors=[["约束","constraints",-Math.PI/2,1355,250],["告知","context",0,1490,860],["验证","verification",Math.PI/2,438,860],["纠正","correction",Math.PI,542,250]] as const;
 const cards=[["看图","vision",830,395],["上网","web",1100,381],["跑命令","shell",1310,574],["改文件","edit",960,807],["列计划","plan",625,582]] as const;
 const move=section;
 return <AbsoluteFill><Bg/>
 <div style={{position:"absolute",inset:0,transformOrigin:"50% 50%",transform:`translate(${move*285}px,${-move*63}px) scale(${1-move*.18})`,filter:`blur(${Math.sin(section*Math.PI)*5}px)`}}>
 <svg width="1920" height="1080" style={{position:"absolute"}}>
 <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#3d3831" strokeWidth="4"/>
 <ellipse cx={cx} cy={cy} rx={orx} ry={ory} fill="none" stroke={I} strokeWidth="4.5" pathLength="1" strokeDasharray={`${trace} 1`} transform="rotate(-90 960 582)"/>
 {sectors.map((z,i)=>{const q=p(f,divisions[i],23),a=z[2];return <line key={z[0]} x1={cx+rx*Math.cos(a)} y1={cy+ry*Math.sin(a)} x2={cx+(rx+(orx-rx)*q)*Math.cos(a)} y2={cy+(ry+(ory-ry)*q)*Math.sin(a)} stroke="#706a5a" strokeWidth="2.5"/>})}
 {[.16,.43,.7].map((v,i)=>{const a=v*Math.PI*2+f*.009;return <g key={i} transform={`translate(${cx+rx*Math.cos(a)} ${cy+ry*Math.sin(a)}) rotate(${Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI})`}><path d="M-12 -7 L6 0 L-12 7" fill="none" stroke="#39342d" strokeWidth="3.5"/></g>})}
 </svg>
 {prop("car-engine",cx-153,cy-230,305,286,{filter:"drop-shadow(5px 20px 14px #0005)"})}
 {cards.map(([n,sub,x,y],i)=><Card key={n} title={n} sub={sub} x={x} y={y} w={150} h={96} f={f} at={-20} rot={i%2?-2:2}/>)}
 {sectors.map(([n,sub,,x,y],i)=>{const q=e(f,starts[i],12);return <div key={n} style={{position:"absolute",left:x-85,top:y-50,width:170,height:112,opacity:q,transform:`translateY(${(1-q)*27}px) rotate(${i<2?-3:3}deg)`}}><T text={n} x={85} y={0} size={71} align="c" sx={.82} color={I}/><EnBack text={sub} x={85} y={79} size={21} align="c"/></div>})}
 </div>
 <div style={{opacity:1-section}}><T text="外面还得再包一层" x={61} y={55} size={79} sx={.83}/>
 <G f={f} t={45} enter="info" d={14} drift={false}><T text="我习惯分成" x={64} y={177} size={68} sx={.8}/><T text="四样" x={418} y={159} size={112} sx={.8} color={RED}/></G></div>
 <div style={{opacity:section}}><TitleFX text="约束" x={100} y={78} size={246} font={FONT.song} preset="ink" depth={3} sx={.8} glow={0}/><EnBack text="constraints" x={108} y={345} size={43}/><T text="第一样" x={1750} y={75} size={42} align="r" color={RED}/></div>
 </AbsoluteFill>
};
'''+s[b:]
# Remove an unused declaration to satisfy noUnusedLocals.
s=s.replace('intro=f<54,fold=p(f,112,36),ring=', 'intro=f<54,ring=')
(t/"KeyReelR07.tsx").write_text(s)
for src,dst in [("key-r06-patch-entry.tsx","key-r07-patch-entry.tsx"),("key-r06-entry.tsx","key-r07-entry.tsx")]:
 a=(t/src).read_text().replace("R06","R07");(t/dst).write_text(a)

