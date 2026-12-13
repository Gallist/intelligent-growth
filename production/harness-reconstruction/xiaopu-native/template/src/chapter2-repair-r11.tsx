import React from "react";
import {AbsoluteFill,Img,staticFile,useCurrentFrame,registerRoot,Composition,delayRender,continueRender,cancelRender} from "remotion";
import {FONT,T,EnBack} from "./kit/typekit";
import {TitleFX} from "./kit/titlefx";
import {cues} from "./harness-data";
const p=(f:number,a:number,d:number)=>{const q=Math.max(0,Math.min(1,(f-a)/d));return q*q*(3-2*q)};
const Chapter:React.FC=()=>{const f=useCurrentFrame(),q=p(f,5,22),term=p(f,51,9),t=cues.find(x=>x.from<=2989+f&&x.to>2989+f)?.text||"";
return <AbsoluteFill style={{background:"#11120f",overflow:"hidden"}}>
<Img src={staticFile("library/textures/concrete030.jpg")} style={{position:"absolute",width:"100%",height:"100%",opacity:.10,mixBlendMode:"screen"}}/>
<div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 54% 44%,#24261d55,transparent 78%)"}}/>
<div style={{position:"absolute",inset:0,opacity:1-term,transform:`translateX(${term*-140}px)`}}>
<div style={{position:"absolute",left:76,top:65,fontFamily:FONT.sans,fontWeight:900,fontSize:325,lineHeight:1,color:"#c5b988",letterSpacing:-13,opacity:q,transform:`translateY(${(1-q)*42}px)`}}>02</div>
<TitleFX text="这一层里装了什么" x={82} y={485} size={115} font={FONT.song} sx={.79} preset="cream" depth={3} glow={0} />
<EnBack text="what is inside the layer" x={92} y={635} size={43} color="#b88a65"/>
</div>
<div style={{position:"absolute",inset:0,opacity:term}}>
<div style={{position:"absolute",left:750,top:40,width:1110,height:900,background:"#171a15",border:"2px solid #625f4e",borderRadius:12,boxShadow:"0 22px 55px #0009",overflow:"hidden",transform:`translateY(${-44*p(f,65,73)}px)`}}>
<div style={{height:64,background:"#2c2c26",color:"#a69e88",fontSize:28,padding:"16px 26px",fontFamily:FONT.mono}}>● ● ●　Codex · 概念示意</div>
<div style={{padding:"40px 36px",fontFamily:FONT.mono,fontSize:29,color:"#c4cab8",lineHeight:1.65}}>
{["$ codex","任务：理解代码、修改文件并验证结果","读取项目说明与工作环境","检查可用工具和权限","制定计划并执行","读取结果，核对是否达成目标","根据反馈继续下一轮"].map((x,i)=><div key={i} style={{opacity:p(f,55+i*9,11),marginBottom:15,color:i===0?"#d7b75f":"#b8c2ac"}}>{i===0?x:"› "+x}</div>)}
</div></div>
<T text="拿" x={83} y={318} size={115} color="#eee7d6"/><TitleFX text="Codex" x={210} y={295} size={170} font={FONT.didone} preset="cream" depth={3} glow={0}/>
<div style={{opacity:p(f,94,14)}}><T text="一样一样拆开" x={87} y={545} size={82} sx={.85} color="#d7b46e"/><EnBack text="take it apart, piece by piece" x={93} y={665} size={38} color="#b98a69"/></div>
</div>
{t?<div style={{position:"absolute",bottom:36,left:0,right:0,textAlign:"center"}}><span style={{fontFamily:FONT.sans,fontSize:40,color:"#fff",background:"#20201dcc",padding:"8px 16px"}}>{t}</span></div>:null}
</AbsoluteFill>};
const h=delayRender("Load native fonts");Promise.all([["Noto Serif SC","NotoSerifSC/NotoSerifSC-VF.ttf"],["Noto Sans SC","NotoSansSC/NotoSansSC-VF.ttf"],["Playfair Display","PlayfairDisplay/PlayfairDisplay-VF.ttf"],["JetBrains Mono","JetBrainsMono/JetBrainsMono-VF.ttf"]].map(async([name,path])=>{document.fonts.add(await new FontFace(name,`url("${staticFile("library/fonts/"+path)}")`,{weight:"100 900"}).load())})).then(()=>continueRender(h)).catch(cancelRender);
registerRoot(()=> <Composition id="Chapter2Repair" component={Chapter} durationInFrames={139} fps={30} width={1920} height={1080}/>);

