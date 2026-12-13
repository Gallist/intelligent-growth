import React from "react";
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame,Freeze} from "remotion";
import {FONT,T,EnBack} from "./kit/typekit";
import {G,easeIO,ease3o} from "./kit/motion";
import {TitleFX} from "./kit/titlefx";
import {CarStageR09} from "./CarStageR09";
import {cues} from "./harness-data";
export const clips=[{name:"空间拆解",a:922,b:1036},{name:"概念环演化",a:1036,b:1320},{name:"外层治理",a:3737,b:3910},{name:"原文聚焦",a:1320,b:1466},{name:"动态排版",a:593,b:782},{name:"数据表达",a:8605,b:8819},{name:"流程动画",a:7168,b:7391}];
export const duration=clips.reduce((a,c)=>a+c.b-c.a,0);
const I="#22201d",RED="#910a25",WHITE="#f2eee3";
const c=(x:number)=>Math.max(0,Math.min(1,x));
const p=(f:number,a:number,d=18)=>easeIO(c((f-a)/d));
const e=(f:number,a:number,d=18)=>ease3o(c((f-a)/d));
const image=(src:string,x:number,y:number,w:number,h:number,style:React.CSSProperties={})=><Img src={staticFile(src)} style={{position:"absolute",left:x,top:y,width:w,height:h,objectFit:"contain",...style}}/>;
const prop=(src:string,x:number,y:number,w:number,h:number,style:React.CSSProperties={})=>image("library/props/"+src+".webp",x,y,w,h,style);
const Bg:React.FC<{dark?:boolean}>=({dark=false})=><AbsoluteFill style={{background:dark?"radial-gradient(ellipse at 65% 43%,#363026 0%,#151613 65%,#0e100e 100%)":"radial-gradient(ellipse at 45% 40%,#f8f6ef 0%,#e6e2d9 58%,#bab6ab 100%)",overflow:"hidden"}}><Img src={staticFile("library/textures/concrete030.jpg")} style={{width:"100%",height:"100%",objectFit:"cover",opacity:dark?.1:.25,mixBlendMode:"multiply"}}/></AbsoluteFill>;
const Card:React.FC<{title:string;sub:string;x:number;y:number;w?:number;h?:number;gold?:boolean;f:number;at?:number;rot?:number;opacity?:number}>=({title,sub,x,y,w=265,h=174,gold=false,f,at=0,rot=0,opacity=1})=>{const q=e(f,at,12);return <div style={{position:"absolute",left:x-w/2,top:y-h/2,width:w,height:h,background:gold?"linear-gradient(145deg,#eee1b5,#c9ab6c)":"linear-gradient(145deg,#fbf8f1,#e3ded1)",boxShadow:"9px 20px 25px #39312430,0 3px 7px #0002",transform:`translateY(${(1-q)*32}px) rotate(${rot}deg) scale(${.94+.06*q})`,opacity:opacity*q,display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",fontFamily:FONT.song,color:I}}><div style={{fontSize:w<200?(title.length>2?41:50):(title.length>3?48:81),fontWeight:900,letterSpacing:w<200?-1:-3,whiteSpace:"nowrap",lineHeight:1.05,transform:"scaleX(.86)"}}>{title}</div><div style={{fontFamily:FONT.didone,fontStyle:"italic",fontSize:w<200?17:22,whiteSpace:"nowrap",color:"#75684d"}}>{sub}</div></div>};
const Caption:React.FC<{idx:number}>=({idx})=>{const f=useCurrentFrame(),a=clips[idx].a+f;let t=cues.find(x=>a>=x.from&&a<x.to)?.text||"";t=t.replace(/agents/gi,"Agent").replace(/Agent.md/gi,"AGENTS.md").replace(/Agent等于/,"Agent 等于").replace(/那270多行/,"那 270 多行");return t?<div style={{position:"absolute",bottom:35,left:0,right:0,textAlign:"center",zIndex:90}}><span style={{display:"inline-block",maxWidth:1730,fontFamily:FONT.sans,fontSize:40,color:"#fff",background:"#20201dcc",padding:"7px 17px",borderRadius:3,lineHeight:1.25}}>{t}</span></div>:null};
const Car:React.FC=()=>{const f=useCurrentFrame(),q=p(f,35,45),h=p(f,67,18);return <AbsoluteFill><Bg/>
<T text="Agent" x={960} y={305} size={580} font={FONT.didone} align="c" color="#a19d91" o={.25} shadow="none"/>
<div style={{position:"absolute",left:110,top:118,width:1700,height:900}}><div style={{position:"absolute",left:310,top:590,width:960,height:140,background:"radial-gradient(ellipse,#2f2b232b,transparent 70%)"}}/><CarStageR09/></div>
<G f={f} t={25} enter="info" d={10} drift={false}><T text="Agent =" x={515} y={66} size={103} font={FONT.didone} shadow="soft"/></G>
<G f={f} t={55} enter="pop" d={10} drift={false}><div style={{position:"absolute",left:940,top:64,width:180,height:122,background:"#d3b77c",boxShadow:"5px 10px 12px #0002"}}/><T text="模型" x={958} y={74} size={85} sx={.86}/></G>
<G f={f} t={75} enter="info" d={12} drift={false}><T text="+" x={1140} y={83} size={88} font={FONT.didone}/><T text="Harness" x={1240} y={72} size={100} color={RED} font={FONT.didone}/></G>
<div style={{opacity:h}}><T text="Harness" x={58} y={556} size={104} color={RED} font={FONT.didone}/><EnBack text="everything else" x={72} y={650} size={29}/><T text="发动机 = 模型" x={1510} y={290} size={48} sx={.85}/><EnBack text="engine · model" x={1510} y={355} size={28}/><svg width="1920" height="1080" style={{position:"absolute"}}><path d="M408 620H460V762" fill="none" stroke={RED} strokeWidth="3"/><path d="M1605 390V457L1330 620" fill="none" stroke={I} strokeWidth="2"/></svg></div>
<div style={{position:"absolute",left:74,top:926,opacity:q,fontSize:28,color:"#656152",fontFamily:FONT.sans}}>三维概念示意</div></AbsoluteFill>};
const Loop:React.FC=()=>{
 const f=useCurrentFrame(),intro=f<54,ring=p(f,119,28),remove=p(f,197,33),red=p(f,226,29);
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
const Outer:React.FC=()=>{
 const f=useCurrentFrame(),cx=960,cy=582,rx=338,ry=238,orx=565,ory=402;
 const trace=p(f,21,44),section=p(f,161,10),divisions=[36,51,43,65],starts=[99,116,132,146];
 const sectors=[["约束","constraints",-Math.PI/2,1355,250],["告知","context",0,1490,860],["验证","verification",Math.PI/2,438,860],["纠正","correction",Math.PI,542,250]] as const;
 const cards=[["看图","vision",830,395],["上网","web",1100,381],["跑命令","shell",1310,574],["改文件","edit",960,807],["列计划","plan",625,582]] as const;
 const move=section;const zoom=p(f,15,54),reframe=p(f,91,63);
 const at=(rx:number,ry:number,a:number)=>[cx+rx*Math.cos(a),cy+ry*Math.sin(a)].join(" ");
 const quarter=(a:number,q:number)=>{const b=a+Math.PI/2*Math.max(.002,q);return `M${at(orx,ory,a)} A${orx} ${ory} 0 0 1 ${at(orx,ory,b)} L${at(rx,ry,b)} A${rx} ${ry} 0 0 0 ${at(rx,ry,a)} Z`};
 return <AbsoluteFill><Bg/>
 <div style={{position:"absolute",inset:0,transformOrigin:"50% 50%",transform:`translate(${move*285+zoom*55}px,${-move*63-zoom*25}px) scale(${1.12-zoom*.12-reframe*.045-move*.18})`,filter:`blur(${Math.sin(section*Math.PI)*5}px)`}}>
 <svg width="1920" height="1080" style={{position:"absolute"}}>
 <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#3d3831" strokeWidth="4"/>
 {sectors.map((z,i)=>{const q=p(f,starts[i],16);return <path key={z[0]+"-sector"} d={quarter(z[2],q)} fill="#bfa057" opacity={q*(.44-.20*p(f,starts[i]+18,12))} stroke="#96763d" strokeWidth="2"/>})}
 <path d={`M${cx} ${cy-ory} A${orx} ${ory} 0 1 1 ${cx} ${cy+ory} A${orx} ${ory} 0 1 1 ${cx} ${cy-ory}`} fill="none" stroke={I} strokeWidth="4.5" pathLength="1" strokeDasharray={`${trace} 1`}/>
 {sectors.map((z,i)=>{const q=p(f,divisions[i],23),a=z[2];return <line key={z[0]} x1={cx+rx*Math.cos(a)} y1={cy+ry*Math.sin(a)} x2={cx+(rx+(orx-rx)*q)*Math.cos(a)} y2={cy+(ry+(ory-ry)*q)*Math.sin(a)} stroke="#706a5a" strokeWidth="2.5"/>})}
 {[.16,.43,.7].map((v,i)=>{const a=v*Math.PI*2+f*.009;return <g key={i} transform={`translate(${cx+rx*Math.cos(a)} ${cy+ry*Math.sin(a)}) rotate(${Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI})`}><path d="M-12 -7 L6 0 L-12 7" fill="none" stroke="#39342d" strokeWidth="3.5"/></g>})}
 </svg>
 {prop("car-engine",cx-153,cy-230,305,286,{filter:"drop-shadow(5px 20px 14px #0005)"})}
 {cards.map(([n,sub,x,y],i)=><Card key={n} title={n} sub={sub} x={x} y={y} w={150} h={96} f={f} at={-20} rot={i%2?-2:2}/>)}
 {sectors.map(([n,sub,,x,y],i)=>{const q=e(f,starts[i],12);return <div key={n} style={{position:"absolute",left:x-85,top:y-50,width:170,height:112,opacity:q,transform:`translateY(${(1-q)*27}px) rotate(${i<2?-3:3}deg)`}}><T text={n} x={85} y={0} size={78} align="c" sx={.82} color={i===0?RED:I}/><EnBack text={sub} x={85} y={79} size={21} align="c"/></div>})}
 </div>
 <div style={{opacity:1-section}}><T text="外面还得再包一层" x={61} y={55} size={79} sx={.83}/>
 <G f={f} t={45} enter="info" d={14} drift={false}><T text="我习惯分成" x={64} y={177} size={68} sx={.8}/><T text="四样" x={418} y={159} size={112} sx={.8} color={RED}/></G></div>
 <div style={{opacity:section}}><TitleFX text="约束" x={100} y={78} size={246} font={FONT.song} preset="ink" depth={3} sx={.8} glow={0}/><EnBack text="constraints" x={108} y={345} size={43}/><T text="第一样" x={1750} y={75} size={42} align="r" color={RED}/></div>
 </AbsoluteFill>
};
const Evidence:React.FC=()=>{const f=useCurrentFrame(),close=f>=59,q=p(f,59,16),mark=p(f,68,15),caption=p(f,87,12);
 const scale=3.15+.17*p(f,59,86),left=120-410*scale,top=430-1138*scale;
 return <AbsoluteFill><Bg/>
 {!close?<>{image("key-r02/langchain-padded.png",60,-490,1430,1518,{transform:`rotate(-7deg) scale(${1.08+.05*p(f,0,58)})`,filter:"drop-shadow(12px 22px 19px #0004)"})}
 <G f={f} t={0} enter="info" d={18} drift={false}><TitleFX text="LangChain" x={860} y={490} size={202} font={FONT.didone} preset="ink" depth={3} glow={0} rot={-2}/><T text="做 Agent 框架的那家公司" x={1100} y={722} size={46} sx={.84}/></G></>:<>
 <Img src={staticFile("key-r02/langchain-padded.png")} style={{position:"absolute",left:left-25*q,top:top-25*q,width:1620*scale,height:1720*scale,objectFit:"fill",maxWidth:"none",filter:"brightness(.98) contrast(1.03)"}}/>
 <div style={{position:"absolute",left:left-25*q+410*scale-6,top:top-25*q+1138*scale-4,width:383*scale*mark+12,height:30*scale+8,background:"#efbf21",opacity:.65,mixBlendMode:"multiply"}}/>
 <div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 47% 43%,transparent 36%,#262d3144 100%)",pointerEvents:"none"}}/>
 <div style={{position:"absolute",left:285,top:783,width:1330,height:133,background:"#e9e3ce",boxShadow:"7px 16px 25px #0003",opacity:caption,transform:`translateY(${(1-caption)*30}px) rotate(-1deg)`}}><T text="不是模型的部分，都是" x={28} y={27} size={75} sx={.83}/><TitleFX text="Harness" x={875} y={9} size={100} font={FONT.didone} preset="red" depth={2} glow={0}/></div>
 </>}
 </AbsoluteFill>};
const Cloud:React.FC=()=>{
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
const Data:React.FC=()=>{const f=useCurrentFrame(),big=f>=110,q=p(f,152,46),count=Math.min(240,Math.max(1,Math.floor(1+239*q))),next=f>=212;return <AbsoluteFill><Bg dark={big&&!next}/>
 {next?<><T text="任务越来越大" x={68} y={63} size={78}/>{["会提问","会读材料","会搭工作台"].map((x,i)=><div key={x} style={{position:"absolute",left:260+i*500,bottom:110,width:420,height:240+i*200,background:"linear-gradient(#f5f0e2,#d2c7a8)",boxShadow:"10px 18px 23px #0003"}}><T text={x} x={45} y={55} size={72}/></div>)}</>:!big?<><div style={{position:"absolute",left:65,top:55,background:"#423d31",padding:"10px 18px",color:"#f4e6c0",fontFamily:FONT.sans,fontSize:32}}>METR · 任务时间跨度</div><T text="GPT-4 那时候" x={65} y={228} size={82} sx={.83}/>
 {image("key-r02/metr-chart.png",680,177,1170,730,{filter:"drop-shadow(7px 17px 16px #0003)",transform:`scale(${1+.025*p(f,0,109)})`})}
 <G f={f} t={65} enter="info" d={11} drift={false}><TitleFX text="4" x={75} y={370} size={382} preset="red" font={FONT.didone} glow={0} depth={3}/><T text="分钟" x={400} y={610} size={110} color={RED}/><T text="人类专家完成任务的耗时" x={75} y={815} size={34} sx={.86}/></G></>:<>
 <div style={{opacity:1-p(f,147,8)}}><T text="到了今年新测的模型" x={65} y={52} size={77} color={WHITE} sx={.86}/><T text="1 格 = 4 分钟" x={72} y={174} size={55} color="#d3ad6b" sx={.91}/></div>
 <div style={{opacity:e(f,149,10)}}>{image("key-r02/metr-chart.png",1420,63,448,290,{filter:"drop-shadow(0 14px 18px #0006)"})}<div style={{position:"absolute",left:75,top:34,fontFamily:FONT.song,color:WHITE,fontSize:72,fontWeight:800,display:"flex",alignItems:"baseline",gap:14}}>至少 <span style={{fontFamily:FONT.didone,color:"#d38936",fontSize:266,lineHeight:.92}}>16</span> 小时 <span style={{fontFamily:FONT.sans,fontSize:37,fontWeight:400,color:"#d2cebd",opacity:e(f,176,12)}}>≈ 240 个 4 分钟</span></div></div>
 <div style={{position:"absolute",left:95,top:325,display:"grid",gridTemplateColumns:"repeat(24, 66px)",gap:5}}>{Array.from({length:240},(_,i)=><div key={i} style={{height:52,background:i<count?(i===0?"#d18a35":"#b7af80"):"#22231f",border:"1px solid #6b655254",boxShadow:i<count?"inset 0 1px #f8eed955":undefined}}/>)}</div>
 <div style={{position:"absolute",left:97,top:910,color:"#bab5a5",fontFamily:FONT.sans,fontSize:25}}>按原片近似值示意 · METR 50% 成功率 · 16 小时以上测量不可靠</div>
 </>}</AbsoluteFill>};
const Doc:React.FC<{x:number;y:number;w:number;h:number;tag?:boolean}>=({x,y,w,h,tag=false})=><div style={{position:"absolute",left:x,top:y,width:w,height:h,background:"#f2f1e9",border:"1px solid #d5d0c1",boxShadow:"3px 13px 19px #0005"}}><div style={{height:"100%",overflow:"hidden"}}><Img src={staticFile("key-r02/document.png")} style={{width:"100%",height:"100%",objectFit:"cover"}}/></div>{tag&&["规矩","窍门","检查"].map((s,i)=><div key={s} style={{position:"absolute",left:"100%",top:24+i*h*.19,background:["#7e1832","#c7b56a","#cdb68b"][i],color:i===0?"#fff":"#2d2921",fontSize:w*.13,fontWeight:900,fontFamily:FONT.song,padding:"3px 7px",whiteSpace:"nowrap"}}>{s}</div>)}</div>;
const Flow:React.FC=()=>{
 const f=useCurrentFrame(),shift=p(f,130,14),rules=["规矩","窍门","检查"],rounds=[133,153,174];
 const active=rounds.map(t=>p(f,t+8,18)*(1-p(f,t+26,7)));
 return <AbsoluteFill><Bg dark/>
 <div style={{opacity:1-shift,position:"absolute",inset:0}}>
 <T text="Codex 给模型的说明" x={96} y={225} size={80} color={WHITE} sx={.85}/>
 <G f={f} t={44} enter="info" d={13} drift={false}><TitleFX text="270+" x={105} y={385} size={265} font={FONT.didone} preset="gold" glow={0} depth={3}/><T text="行" x={715} y={565} size={99} color={WHITE}/></G>
 <div style={{position:"absolute",left:1040,top:115,transform:`rotate(${-4+4*p(f,65,21)}deg)`,transformOrigin:"50% 50%"}}><Doc x={0} y={0} w={485} h={745}/>
 {rules.map((z,i)=>{const q=e(f,[76,99,112][i],13);return <div key={z} style={{position:"absolute",left:460+70*(1-q),top:165+i*155,opacity:q,width:205,padding:"11px 14px",background:["#8e1934","#b8a46e","#dac39a"][i],boxShadow:"5px 10px 13px #0005",fontFamily:FONT.song,fontSize:53,fontWeight:900,color:i===0?WHITE:I}}>{z}</div>})}
 </div></div>
 <div style={{position:"absolute",inset:0,opacity:shift}}>
 <T text="每一轮" x={73} y={92} size={140} color="#b91c3c" sx={.82}/><T text="都重新递一遍" x={463} y={141} size={82} sx={.83} color={WHITE}/>
 <EnBack text="the same instructions, sent again every round" x={85} y={265} size={34} color="#c1a981"/>
 <svg width="1920" height="1080" style={{position:"absolute"}}>
 {rounds.map((t,i)=>{const q=p(f,t+7,17),x=251+i*362;return <g key={i} opacity={p(f,t,9)}><path d={`M${x} 785 V841 H1480`} fill="none" stroke="#958b73" strokeWidth="2.5" pathLength="1" strokeDasharray={`${q} 1`}/><path d="M1461 829 L1480 841 L1461 853" fill="none" stroke="#d0b26d" strokeWidth="3" opacity={q}/></g>})}
 </svg>
 {rounds.map((t,i)=>{const q=e(f,t,10),x=105+i*362;return <div key={i} style={{position:"absolute",inset:0,opacity:q,transform:`translateX(${(1-q)*-120}px)`}}>
 <T text={"第"+(i+1)+"轮"} x={x+127} y={345} size={44} color={WHITE} align="c"/>
 <Doc x={x} y={408} w={247} h={357} tag/>
 <div style={{position:"absolute",left:x+9,top:407,width:229,height:355,border:"3px solid #d4b064",boxSizing:"border-box",opacity:p(f,t+3,7)*(1-p(f,t+17,9))}}/>
 </div>})}
 {rounds.map((t,i)=>{const q=p(f,t+9,22),x=251+i*362+(1480-(251+i*362))*q;return <div key={i} style={{position:"absolute",left:x-27,top:812,width:54,height:61,background:"#e8dfc4",borderLeft:"4px solid #8e1934",boxShadow:"0 0 16px #d1b26488",opacity:p(f,t+9,5)*(1-p(f,t+29,6))}}><div style={{margin:"9px 6px",height:39,background:"repeating-linear-gradient(180deg,#8b826d 0px,#8b826d 1px,transparent 1px,transparent 6px)"}}/></div>})}
 {prop("car-engine",1430,370,475,465,{filter:`drop-shadow(0 22px 20px #0006) drop-shadow(0 0 ${Math.max(...active)*20}px #c6a65c55)`})}
 <T text="模型" x={1650} y={323} size={78} color={WHITE} align="c"/>
 </div>
 <div style={{position:"absolute",bottom:110,left:88,color:"#ada99c",fontFamily:FONT.sans,fontSize:24}}>文档递送机制示意 · 行数为原片口径</div>
 </AbsoluteFill>;
};
const Scene:React.FC<{idx:number}>=({idx})=>idx===0?<Car/>:idx===1?<Loop/>:idx===2?<Outer/>:idx===3?<Evidence/>:idx===4?<Cloud/>:idx===5?<Data/>:<Flow/>;
export const KeyReelR11:React.FC=()=>{let start=0;return <AbsoluteFill>{clips.map((v,idx)=>{const a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};



export const patchIndices=[0,1,4,5,6];
export const patchDuration=patchIndices.reduce((n,i)=>n+clips[i].b-clips[i].a,0);
export const KeyReelPatchR11:React.FC=()=>{let start=0;return <AbsoluteFill>{patchIndices.map(idx=>{const v=clips[idx],a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};
