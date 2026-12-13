import React from "react";
import {AbsoluteFill, Composition, registerRoot, useCurrentFrame, interpolate, Easing} from "remotion";
import {G} from "./kit/motion";
import {TitleFX} from "./kit/titlefx";
const W=1920,H=1080,F='"Songti SC","PingFang SC",serif',S='"PingFang SC",sans-serif', RED="#9b1535", GOLD="#b59a5c", INK="#282724",PAPER="#e7e3dc";
const clamp=(x:number)=>Math.max(0,Math.min(1,x));
const ease=(x:number)=>1-Math.pow(1-clamp(x),3);
const p=(f:number,t:number,d=18)=>ease((f-t)/d);
const L=({children,x,y,size=36,color=INK,weight=700,font=F,style={}}:any)=><div style={{position:"absolute",left:x,top:y,fontSize:size,color,fontWeight:weight,fontFamily:font,whiteSpace:"nowrap",...style}}>{children}</div>;
const Back=({dark=false}:{dark?:boolean})=><AbsoluteFill style={{background:dark?"radial-gradient(ellipse at 52% 47%,#22221c,#0c0c0e 76%)":"radial-gradient(ellipse at 48% 38%,#faf8f3,#d2cec6 92%)",boxShadow:dark?"inset 0 0 240px #000":"inset 0 0 200px #433b2f22"}}><svg width={W} height={H} style={{position:"absolute",inset:0,opacity:dark?.14:.10,pointerEvents:"none"}}><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".68" numOctaves="2" seed="9" stitchTiles="stitch"/></filter><rect width={W} height={H} filter="url(#grain)" opacity=".45"/></svg></AbsoluteFill>;
const Caption=({text}:{text:string})=><div style={{position:"absolute",left:0,right:0,bottom:44,textAlign:"center",zIndex:30}}><span style={{fontFamily:S,fontSize:36,fontWeight:600,color:"#fff",background:"#151515aa",padding:"8px 17px",borderRadius:3,textShadow:"0 1px 4px #222"}}>{text}</span></div>;
const Cloud=({f}:{f:number})=>{
 const terms=[["循环",185,125,0],["工具",600,235,16],["权限",180,415,32],["沙箱",620,505,48],["AGENTS.md",1190,510,62],["Skill",1510,105,77],["压缩",1540,735,106],["子 Agent",500,770,124],["验收",1030,820,140]];
 const caps=f<62?"循环、工具、权限、沙箱":f<150?"AGENTS.md、Skill、压缩、子 Agent、验收":"这些词，全装在 Harness 里";
 return <AbsoluteFill><Back dark/><div style={{position:"absolute",left:950,top:270,transform:"rotate(-4deg)",filter:"drop-shadow(0 16px 30px #0008)"}}><div style={{fontFamily:"Georgia",fontStyle:"italic",fontSize:175,fontWeight:800,color:"#f2f0e9",letterSpacing:-10,textShadow:"3px 5px 0 #85847e"}}>Harness</div><div style={{fontFamily:"Georgia",fontSize:29,color:"#bbb4a6",letterSpacing:4,textAlign:"center"}}>THE SYSTEM AROUND THE MODEL</div></div>
 {terms.map(([word,x,y,t],i)=>{let q=p(f,Number(t),15);return <div key={i} style={{position:"absolute",left:x,top:y,opacity:q,transform:`translateY(${(1-q)*28}px) scale(${.9+q*.1}) rotate(${[-3,2,0,-2,1][i%5]}deg)`,filter:"drop-shadow(0 12px 16px #0008)"}}><span style={{position:"absolute",left:-13,top:-12,width:15,height:15,background:"#d8b65b",transform:"rotate(45deg)",boxShadow:"0 0 18px #dfbd70"}}/><span style={{fontFamily:typeof word==="string"&&/[a-z]/i.test(word)?"Georgia":F,color:i===8?"#fff2ca":"#e8e5de",fontSize:i===8?70:59,fontWeight:800,background:"#22221f",border:"1px solid #44423b",padding:"14px 27px",boxShadow:"inset 0 0 12px #ffffff09"}}>{word}</span></div>})}
 <Caption text={caps}/></AbsoluteFill>;
};
const Engine=({x,y,scale=1}:any)=><g transform={`translate(${x} ${y}) scale(${scale})`}><ellipse cx="0" cy="75" rx="153" ry="38" fill="#252622" opacity=".18"/><path d="M-132 -70L-43 -116L113 -66L139 41L38 83L-118 35Z" fill="#5c605e" stroke="#292e2c" strokeWidth="4"/><path d="M-132 -70L19 -20L38 83L-118 35Z" fill="#757977" stroke="#343a38" strokeWidth="3"/><path d="M-43 -116L113 -66L19 -20L-132 -70Z" fill="#b5b7b2" stroke="#4b514e" strokeWidth="3"/>{[0,1,2,3].map(i=><g key={i} transform={`translate(${-83+i*42} ${-77+i*13})`}><ellipse rx="19" ry="11" fill="#303633" stroke="#d1d2cc" strokeWidth="5"/><rect x="-10" y="12" width="20" height="38" rx="5" fill="#979d97" stroke="#343936" strokeWidth="2"/></g>)}{[0,1,2].map(i=><g key={i} transform={`translate(${-70+i*47} ${-14+i*14})`}><circle r="28" fill="#343937" stroke="#d0d2c9" strokeWidth="5"/><circle r="10" fill="#9da39e"/><path d="M-20 0H20M0 -20V20" stroke="#777c76" strokeWidth="4"/></g>)}<path d="M110 -37Q174 -20 137 39L86 56" fill="none" stroke="#212826" strokeWidth="14"/><path d="M110 -37Q174 -20 137 39L86 56" fill="none" stroke="#8e958d" strokeWidth="4"/></g>;
const Car=({f}:{f:number})=>{
 const q=p(f,35,42),e=p(f,75,35),z=1-q*.12;
 return <svg width={W} height={H} style={{position:"absolute",inset:0}}>
 <g transform={`translate(940 ${585+65*q}) scale(${z})`}>
 <ellipse cy="230" rx="535" ry="62" fill="#201e1a" opacity=".14"/>
 <g transform={`translate(0 ${100*q})`} opacity={.4+.6*q}><path d="M-404 30L-250 -122L225 -104L420 65L245 148L-254 140Z" fill="#333535" stroke="#111" strokeWidth="5"/><path d="M-250 -85L233 -76L315 54L-310 75Z" fill="#6d716c"/>{[[-282,64],[295,68],[-200,-80],[211,-72]].map(([x,y],i)=><g transform={`translate(${x} ${y}) rotate(-14)`} key={i}><ellipse rx="67" ry="87" fill="#252729" stroke="#121313" strokeWidth="7"/><ellipse rx="37" ry="54" fill="#777b77" stroke="#acada7" strokeWidth="5"/><ellipse rx="14" ry="21" fill="#292b2a"/></g>)}</g>
 <g transform={`translate(-${90*q} ${-180*q})`}><path d="M-470 48L-431 -58L-305 -82L-180 -204L115 -217L277 -117L428 -80L470 18L445 92L318 120L-324 116Z" fill="#f8f7f3" stroke="#8b8b83" strokeWidth="4"/><path d="M-290 -82L-161 -183L106 -194L240 -109Z" fill="#292d30" stroke="#b4b7b5" strokeWidth="5"/><path d="M-167 -181L-140 -76M106 -194L72 -89" stroke="#6e7273" strokeWidth="4"/><path d="M-431 -58L-305 -82L240 -109L428 -80L365 -45L-350 -16Z" fill="#e0e1dd"/><path d="M-469 49L-345 58L-301 95L-444 91Z" fill="#272b2c"/><path d="M469 18L369 30L320 76L445 66Z" fill="#c2c7ca" stroke="#444" strokeWidth="2"/><path d="M-250 93H244M-133 -71L-120 85M82 -94L96 85" stroke="#979993" strokeWidth="3" fill="none"/><path d="M-30 -69h48M180 -77h48" stroke="#4b4d4a" strokeWidth="7" strokeLinecap="round"/></g></g>
 <g opacity={e}><Engine x={1530} y={700} scale={1.3}/><path d="M1288 600L1460 570" stroke={RED} strokeWidth="3" strokeDasharray="8 7"/><path d="M1510 475V400H1700" stroke={INK} strokeWidth="2" fill="none"/></g>
 </svg>
};
const Formula=({f}:{f:number})=>{
 const a=f<172, g=f-172,remove=p(g,120,36), circle=p(g,45,38);
 return <AbsoluteFill><Back/>{a?<><L x={95} y={170} size={480} color="#88847a22" font="Georgia">Agent</L><Car f={f}/><G f={f} t={28} enter="info" drift={false}><L x={250} y={105} size={100} font="Georgia">Agent = <span style={{color:"#997b43",fontFamily:F}}>模型</span> + <span style={{color:RED}}>Harness</span></L></G><div style={{opacity:p(f,75,24)}}><L x={88} y={455} size={82} color={RED} font="Georgia">Harness</L><L x={1512} y={350} size={36}>发动机 = 模型</L></div></>:<>
 <L x={90} y={82} size={65}>{g<120?"大脑 = 模型":"剩下的，都是"}</L>
 <svg width={W} height={H} style={{position:"absolute",inset:0}}><ellipse cx="970" cy="600" rx="490" ry="307" fill="none" stroke={g<120?"#373732":RED} strokeWidth="5" pathLength="1" strokeDasharray={`${circle} 1`} transform="rotate(-9 970 600)"/>
 <g fill={g<120?"#373732":RED} opacity={circle}><path d="M1400 432l-33 8 18 26z"/><path d="M630 815l35 -3 -19 -28z"/></g></svg>
 {([{word:"大脑",x:970,y:270,t:0},{word:"记忆",x:505,y:520,t:15},{word:"指令",x:1440,y:520,t:10},{word:"工具",x:970,y:827,t:20}]).map((n,i)=>{let z=p(g,n.t,22);return <div key={i} style={{position:"absolute",left:n.x-110+(i===0?remove*640:0),top:n.y-52-(i===0?remove*140:0),opacity:z*(i===0?1-remove*.85:1),width:220,padding:"26px 0",background:"#f6f3eb",textAlign:"center",fontFamily:F,fontSize:67,fontWeight:900,color:INK,transform:`rotate(${[-3,-4,3,1][i]}deg)`,boxShadow:"4px 15px 23px #201d1928",borderTop:i===0?"8px solid #c1ac70":"3px solid #ddd7cc"}}>{n.word}</div>})}
 <G f={g} t={146} enter="slam" drift={false}><TitleFX text="Harness" x={683} y={480} size={138} preset="ink" font="Georgia" sx={1} tex="none"/></G>
 </>}
 <Caption text={a?(f<40?"先记一个公式":f<116?"Agent = 模型 + Harness":"模型与 Harness 是两部分"):(g<48?"大脑、指令、工具、记忆":g<120?"再转成一个循环":g<176?"把大脑，也就是模型，拿出来":"剩下的全是 Harness")}/>
 </AbsoluteFill>
};
const Main=()=>{const f=useCurrentFrame();return f<190?<Cloud f={f}/>:<Formula f={f-190}/>};
registerRoot(()=> <Composition id="HarnessStudy" component={Main} durationInFrames={589} fps={30} width={W} height={H}/>);

