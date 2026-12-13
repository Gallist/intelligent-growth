import React from "react";
import {interpolate, useCurrentFrame, useVideoConfig} from "remotion";
import {C, Text, Kicker, Pill, Panel, Dot, Rule, SceneShell, Node, reveal, fade, lift, clamp} from "./common";

const ABS:React.CSSProperties={position:"absolute"};
const box=(left:number,top:number,width:number,height:number):React.CSSProperties=>({position:"absolute",left,top,width,height});

export const Intro:React.FC=()=>{
  const f=useCurrentFrame(); const {fps}=useVideoConfig();
  const p=reveal(f,0,24);
  const line=reveal(f,12,26);
  return <div style={{position:"absolute",inset:0,overflow:"hidden",fontFamily:"PingFang SC, sans-serif",background:C.bg}}>
    <div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 68% 48%,rgba(48,130,145,0.22),transparent 46%),linear-gradient(135deg,#080F1D,#0A1020)"}}/>
    <div style={{position:"absolute",left:120,top:120,color:C.cyan,fontSize:20,fontWeight:800,letterSpacing:"0.22em",opacity:p}}>PERSONAL AGENT / CODE VIDEO</div>
    <div style={{position:"absolute",left:120,top:320,fontSize:112,lineHeight:1.12,fontWeight:800,color:C.white,letterSpacing:"-0.06em",opacity:p,transform:"translateY("+(1-p)*28+"px)"}}>一件事，</div>
    <div style={{position:"absolute",left:120,top:450,fontSize:112,lineHeight:1.12,fontWeight:800,color:C.cyan,letterSpacing:"-0.06em",opacity:p,transform:"translateY("+(1-p)*28+"px)"}}>敢交给 AI 吗？</div>
    <svg width="1920" height="1080" style={{position:"absolute",inset:0}}>
      <path d="M120 760 C420 760 500 650 760 650 S1120 760 1390 650 S1640 540 1800 540" fill="none" stroke="rgba(98,230,216,0.14)" strokeWidth="3"/>
      <path d="M120 760 C420 760 500 650 760 650 S1120 760 1390 650 S1640 540 1800 540" fill="none" stroke={C.cyan} strokeWidth="4" strokeDasharray="1800" strokeDashoffset={1800*(1-line)} strokeLinecap="round"/>
      {[120,760,1390,1800].map((x,i)=><circle key={i} cx={x} cy={[760,650,650,540][i]} r={8+8*line} fill={C.cyan} opacity={line*(0.45+0.12*i)}/>)}
    </svg>
    <div style={{position:"absolute",left:124,top:835,fontSize:25,color:C.muted,letterSpacing:"0.08em",opacity:p}}>FROM CHAT TO CONTINUOUS DELEGATION</div>
    <div style={{position:"absolute",right:120,bottom:90,fontSize:18,color:C.dim,letterSpacing:"0.16em"}}>01 — 06</div>
  </div>;
};

export const Scene1:React.FC=()=>{
  const f=useCurrentFrame(); const {fps}=useVideoConfig(); const d=410;
  const p1=reveal(f,0,20),p2=reveal(f,110,24),p3=reveal(f,165,24),p4=reveal(f,220,24),p5=reveal(f,275,24);
  const delayed=reveal(f,145,20);
  return <SceneShell section="THE QUESTION" index={1} progress={0.16} caption={"今天的人工智能，已经能帮你查航班、订酒店、安排日程。\n但如果航班延误、酒店要改、会议要顺延，你敢把后面这一串事都交给它吗？"} frame={f} duration={d}>
    <div style={{position:"absolute",left:140,top:240,width:760,opacity:p1,transform:"translateY("+(1-p1)*28+"px)"}}>
      <Kicker>THE REAL QUESTION</Kicker>
      <Text size={92} weight={800} style={{lineHeight:1.16,letterSpacing:"-0.055em",marginTop:30}}>你敢把一件事</Text>
      <Text size={92} color={C.cyan} weight={800} style={{lineHeight:1.16,letterSpacing:"-0.055em"}}>交给 AI 吗？</Text>
      <Text size={34} color={C.muted} style={{marginTop:38}}>不是订一张机票，而是管理整趟行程。</Text>
      <div style={{marginTop:42}}><Pill color={C.cyan}>ONE TRIP / MANY DEPENDENCIES</Pill></div>
    </div>
    <Panel style={{...box(1050,205,710,600),padding:34,opacity:p1,transform:"translateY("+(1-p1)*18+"px)"}}>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center"}}>
        <Kicker>TRIP / BANGKOK</Kicker><Text size={20} color={C.muted}>ITINERARY 001</Text>
      </div>
      <div style={{display:"flex",alignItems:"center",gap:20,marginTop:30}}>
        <div style={{width:54,height:54,borderRadius:16,background:"rgba(98,230,216,0.12)",display:"flex",alignItems:"center",justifyContent:"center",color:C.cyan,fontSize:28}}>✈</div>
        <div style={{flex:1}}>
          <Text size={31} weight={700}>北京 → 曼谷</Text>
          <Text size={20} color={C.muted} style={{marginTop:6}}>CA 979 · 08:30 起飞</Text>
        </div>
        <Pill color={delayed>0.8?C.orange:C.green}>{delayed>0.8?"延误 +2h":"准点"}</Pill>
      </div>
      <div style={{height:2,background:"rgba(98,230,216,0.18)",margin:"30px 0 26px"}}/>
      <div style={{position:"relative",paddingLeft:38}}>
        <div style={{position:"absolute",left:10,top:16,bottom:22,width:2,background:"linear-gradient("+C.cyan+","+C.orange+")",opacity:0.55}}/>
        {[
          {p:p2,icon:"⌂",name:"酒店入住",meta:"原定 14:00 · 需要重新确认",color:C.cyan},
          {p:p3,icon:"▣",name:"客户会议",meta:"原定 16:30 · 可能发生冲突",color:C.violet},
          {p:p4,icon:"↗",name:"机场接送",meta:"司机接机时间需要调整",color:C.orange}
        ].map((item,i)=><div key={i} style={{display:"flex",alignItems:"center",gap:18,marginBottom:24,opacity:0.34+0.66*item.p,transform:"translateX("+(1-item.p)*8+"px)"}}>
          <div style={{position:"absolute",left:0,width:22,height:22,borderRadius:"50%",background:item.color,boxShadow:"0 0 16px "+item.color}}/>
          <div style={{width:48,height:48,borderRadius:14,background:item.color+"18",color:item.color,display:"flex",alignItems:"center",justifyContent:"center",fontSize:26}}>{item.icon}</div>
          <div style={{flex:1}}><Text size={27} weight={700}>{item.name}</Text><Text size={19} color={C.muted} style={{marginTop:4}}>{item.meta}</Text></div>
          <div style={{fontSize:18,color:item.color,fontWeight:700}}>{i===0?"待检查":i===1?"待判断":"待调整"}</div>
        </div>)}
      </div>
      <div style={{position:"absolute",right:34,bottom:28,opacity:p5}}><Pill color={C.orange}>一个变化，牵动多件事</Pill></div>
    </Panel>
  </SceneShell>;
};

export const Scene2:React.FC=()=>{
  const f=useCurrentFrame(); const d=342;
  const a=reveal(f,12,22),b=reveal(f,88,22),c=reveal(f,165,24);
  const panels=[
    {x:150,p:a,tag:"CHATBOT",title:"回答一次问题",color:C.muted},
    {x:720,p:b,tag:"TASK AGENT",title:"完成一个任务",color:C.violet},
    {x:1290,p:c,tag:"PERSONAL AGENT",title:"持续管理一件事",color:C.cyan}
  ];
  return <SceneShell section="THREE PRODUCT UNITS" index={2} progress={0.33} caption={"一个回答问题，一个完成单次任务，\n另一个要持续管理一件事。"} frame={f} duration={d}>
    <div style={{position:"absolute",left:150,top:160}}>
      <Kicker>PRODUCT EVOLUTION</Kicker>
      <Text size={62} weight={800} style={{marginTop:18,letterSpacing:"-0.04em"}}>从回答，到完成，再到持续管理</Text>
    </div>
    <div style={{position:"absolute",left:180,right:180,top:520,height:3,background:"rgba(142,160,182,0.22)"}}/>
    {panels.map((p,i)=><div key={p.tag} style={{position:"absolute",left:p.x,top:320,width:430,opacity:p.p,transform:"translateY("+(1-p.p)*26+"px)"}}>
      <div style={{display:"flex",alignItems:"center",gap:12}}><Dot color={p.color} size={12}/><Kicker color={p.color}>{p.tag}</Kicker></div>
      <div style={{height:250,marginTop:28,position:"relative"}}>
        {i===0&&<Panel style={{...box(0,0,420,220),padding:26}}>
          <Text size={22} color={C.muted}>你问</Text>
          <div style={{marginTop:12,background:"rgba(255,255,255,0.06)",borderRadius:16,padding:"18px 22px",width:260}}><Text size={28}>几点起飞？</Text></div>
          <div style={{marginTop:16,display:"flex",justifyContent:"flex-end"}}><div style={{background:"rgba(98,230,216,0.13)",border:"1px solid rgba(98,230,216,0.28)",borderRadius:16,padding:"16px 22px"}}><Text size={30} color={C.cyan} weight={700}>08:30</Text></div></div>
        </Panel>}
        {i===1&&<Panel style={{...box(0,0,420,220),padding:26}}>
          <Text size={22} color={C.muted}>任务清单</Text>
          {["查询航班","完成订票","生成订单"].map((s,j)=><div key={s} style={{display:"flex",alignItems:"center",gap:14,marginTop:18}}>
            <div style={{width:24,height:24,borderRadius:7,background:C.violet+"22",border:"1px solid "+C.violet,display:"flex",alignItems:"center",justifyContent:"center",color:C.violet,fontSize:16}}>✓</div>
            <Text size={25}>{s}</Text>
          </div>)}
        </Panel>}
        {i===2&&<Panel style={{...box(0,0,420,220),padding:26,borderColor:"rgba(98,230,216,0.42)"}}>
          <Text size={22} color={C.muted}>持续事项 / 我的行程</Text>
          <div style={{marginTop:20,display:"flex",alignItems:"center",gap:8}}>
            {["航班","酒店","会议","接送"].map((s,j)=><React.Fragment key={s}>
              <div style={{padding:"9px 11px",borderRadius:12,background:j===0?C.cyan+"20":"rgba(255,255,255,0.05)",border:"1px solid "+(j===0?C.cyan+"77":"rgba(255,255,255,0.1)")}}><Text size={18} color={j===0?C.cyan:C.white}>{s}</Text></div>
              {j<3&&<Text size={18} color={C.cyan}>→</Text>}
            </React.Fragment>)}
          </div>
          <div style={{marginTop:22,display:"flex",justifyContent:"space-between",alignItems:"center"}}><Text size={20} color={C.muted}>状态持续更新</Text><Pill color={C.cyan}>进行中</Pill></div>
        </Panel>}
      </div>
      <Text size={33} weight={800} color={p.color} style={{marginTop:12}}>{p.title}</Text>
      <Text size={21} color={C.muted} style={{marginTop:12,lineHeight:1.45}}>{i===0?"交互结束，任务也结束。":i===1?"目标明确，完成后即可交付。":"离开对话之后，事项仍然存在。"}</Text>
    </div>)}
    <div style={{position:"absolute",left:610,top:520,fontSize:42,color:C.dim,opacity:0.6}}>→</div>
    <div style={{position:"absolute",left:1180,top:520,fontSize:42,color:C.dim,opacity:0.6}}>→</div>
  </SceneShell>;
};

export const Scene3:React.FC=()=>{
  const f=useCurrentFrame(); const d=540;
  const names=[
    ["理解","目标与约束"],
    ["保持","上下文与进度"],
    ["接入","真实服务"],
    ["授权","权限边界"],
    ["执行","处理异常"],
    ["交代","结果与风险"]
  ];
  const xs=[220,516,812,1108,1404,1700];
  const nodes=names.map((n,i)=>({x:xs[i],name:n[0],sub:n[1],active:reveal(f,26+i*58,24)}));
  return <SceneShell section="THE DELEGATION LOOP" index={3} progress={0.50} caption={"理解目标和约束；记住上下文和进度；接入真实服务；\n分清授权边界；可靠执行；最后交代结果和风险。"} frame={f} duration={d}>
    <div style={{position:"absolute",left:150,top:158}}>
      <Kicker>ONE MATTER / SIX CAPABILITIES</Kicker>
      <Text size={66} weight={800} style={{marginTop:18,letterSpacing:"-0.045em"}}>把一件事交出去，需要六步</Text>
      <Text size={27} color={C.muted} style={{marginTop:18}}>同一趟行程，从被理解到被真正交付。</Text>
    </div>
    <div style={{position:"absolute",left:150,top:495,width:1620,height:4,background:"rgba(142,160,182,0.18)"}}/>
    <div style={{position:"absolute",left:150,top:495,width:1620*reveal(f,18,430),height:4,background:"linear-gradient(90deg,"+C.cyan+","+C.violet+","+C.orange+")",boxShadow:"0 0 24px rgba(98,230,216,0.32)"}}/>
    {nodes.map((n,i)=><Node key={i} x={n.x} y={498} number={String(i+1).padStart(2,"0")} label={n.name} sub={n.sub} active={n.active} color={i===3?C.orange:i===5?C.violet:C.cyan}/>)}
    <div style={{position:"absolute",left:150,top:760,width:1620,display:"flex",justifyContent:"space-between",opacity:reveal(f,300,28)}}>
      <Pill color={C.cyan}>理解意图</Pill><Pill color={C.cyan}>保留状态</Pill><Pill color={C.cyan}>连接服务</Pill><Pill color={C.orange}>请求授权</Pill><Pill color={C.cyan}>执行闭环</Pill><Pill color={C.violet}>透明交代</Pill>
    </div>
  </SceneShell>;
};

export const Scene4:React.FC=()=>{
  const f=useCurrentFrame(); const d=377;
  const flight=reveal(f,10,20),hotel=reveal(f,78,22),meeting=reveal(f,125,22),car=reveal(f,150,22),permission=reveal(f,240,24),line=reveal(f,42,170);
  return <SceneShell section="ONE CHANGE / MANY CONSEQUENCES" index={4} progress={0.67} caption={"它不只要发现航班变了，还要判断酒店能不能改、会议是否冲突、接送是否需要调整。\n发现变化，只是开始。"} frame={f} duration={d}>
    <div style={{position:"absolute",left:150,top:155}}>
      <Kicker>THE SAME TRIP</Kicker>
      <Text size={62} weight={800} style={{marginTop:16}}>一条变化，会牵动整趟行程</Text>
    </div>
    <Panel style={{...box(170,390,420,230),padding:28,opacity:flight,transform:"translateY("+(1-flight)*20+"px)",borderColor:"rgba(255,179,107,0.4)"}}>
      <div style={{display:"flex",justifyContent:"space-between",alignItems:"center"}}><Kicker color={C.orange}>FLIGHT ALERT</Kicker><Pill color={C.orange}>延误 +2h</Pill></div>
      <Text size={36} weight={800} style={{marginTop:28}}>北京 → 曼谷</Text>
      <Text size={22} color={C.muted} style={{marginTop:12}}>08:30 → 10:30</Text>
      <Text size={20} color={C.orange} style={{marginTop:18}}>变化已发现</Text>
    </Panel>
    <svg style={{position:"absolute",inset:0}} width="1920" height="1080">
      <path d="M590 505 C740 505 750 340 910 340 S1090 340 1210 340" fill="none" stroke={C.cyan} strokeWidth="3" strokeDasharray="900" strokeDashoffset={900*(1-line)} opacity="0.7"/>
      <path d="M590 505 C760 505 780 540 930 540 S1090 540 1210 540" fill="none" stroke={C.violet} strokeWidth="3" strokeDasharray="900" strokeDashoffset={900*(1-line)} opacity="0.7"/>
      <path d="M590 505 C740 505 750 740 910 740 S1090 740 1210 740" fill="none" stroke={C.orange} strokeWidth="3" strokeDasharray="900" strokeDashoffset={900*(1-line)} opacity="0.7"/>
    </svg>
    {[
      {p:hotel,y:260,icon:"⌂",title:"酒店",desc:"是否能延迟入住？",color:C.cyan},
      {p:meeting,y:460,icon:"▣",title:"会议",desc:"是否与客户会议冲突？",color:C.violet},
      {p:car,y:660,icon:"↗",title:"接送",desc:"司机接机时间要不要改？",color:C.orange}
    ].map((item,i)=><Panel key={item.title} style={{...box(1210,item.y,500,150),padding:"24px 28px",opacity:item.p,transform:"translateX("+(1-item.p)*30+"px)"}}>
      <div style={{display:"flex",alignItems:"center",gap:18}}>
        <div style={{width:54,height:54,borderRadius:16,background:item.color+"1A",color:item.color,display:"flex",alignItems:"center",justifyContent:"center",fontSize:30}}>{item.icon}</div>
        <div style={{flex:1}}><Text size={29} weight={800}>{item.title}</Text><Text size={20} color={C.muted} style={{marginTop:6}}>{item.desc}</Text></div>
        <Dot color={item.color} size={12} glow={item.p>0.8}/>
      </div>
    </Panel>)}
    <div style={{position:"absolute",left:670,top:840,display:"flex",gap:20,opacity:permission}}>
      <Pill color={C.cyan}>可自动：重新检查时间</Pill>
      <Pill color={C.orange}>需确认：改酒店 / 改会议</Pill>
    </div>
    <div style={{position:"absolute",right:150,top:850,opacity:permission}}><Text size={25} color={C.orange} weight={700}>发现变化 ≠ 获得授权</Text></div>
  </SceneShell>;
};

export const Scene5:React.FC=()=>{
  const f=useCurrentFrame(); const d=367;
  const p1=reveal(f,12,24),p2=reveal(f,70,24),p3=reveal(f,140,24),p4=reveal(f,220,24);
  return <SceneShell section="ACTION IS NOT OUTCOME" index={5} progress={0.83} caption={"如果每一步都要你盯着、确认、补救，那你并没有把事情交出去。\n你只是多了一个需要管理的工具。调用工具，不等于能对结果负责。"} frame={f} duration={d}>
    <div style={{position:"absolute",left:150,top:155}}>
      <Kicker>THE TRUST GAP</Kicker>
      <Text size={66} weight={800} style={{marginTop:18}}>调用工具，不等于能对结果负责</Text>
    </div>
    <Panel style={{...box(150,330,690,430),padding:34,opacity:p1}}>
      <Kicker color={C.violet}>TOOL CALLS</Kicker>
      <Text size={39} weight={800} style={{marginTop:18}}>每一步都成功</Text>
      {["航班查询 API","酒店预订 API","日历读取 API"].map((s,i)=><div key={s} style={{display:"flex",alignItems:"center",gap:18,marginTop:26,opacity:reveal(f,40+i*25,18)}}>
        <div style={{width:42,height:42,borderRadius:13,background:C.violet+"20",color:C.violet,display:"flex",alignItems:"center",justifyContent:"center",fontSize:24}}>✓</div>
        <Text size={27}>{s}</Text><div style={{marginLeft:"auto"}}><Text size={19} color={C.green}>调用成功</Text></div>
      </div>)}
      <div style={{position:"absolute",left:34,right:34,bottom:30,borderTop:"1px solid "+C.line,paddingTop:20,opacity:p3}}><Text size={23} color={C.orange} weight={700}>但你仍然要判断、协调、补救。</Text></div>
    </Panel>
    <div style={{position:"absolute",left:870,top:520,fontSize:56,color:C.orange,opacity:p2}}>≠</div>
    <Panel style={{...box(1080,330,690,430),padding:34,opacity:p2,borderColor:"rgba(98,230,216,0.4)"}}>
      <Kicker color={C.cyan}>OUTCOME DELIVERY</Kicker>
      <Text size={39} weight={800} style={{marginTop:18}}>一件事真正完成</Text>
      <div style={{marginTop:30,position:"relative",paddingLeft:38}}>
        <div style={{position:"absolute",left:10,top:14,bottom:14,width:2,background:"linear-gradient("+C.cyan+","+C.violet+")"}}/>
        {["航班变化已同步","酒店方案已确认","会议时间已协调"].map((s,i)=><div key={s} style={{display:"flex",alignItems:"center",gap:18,marginBottom:26,opacity:reveal(f,80+i*34,20)}}>
          <div style={{position:"absolute",left:0,width:22,height:22,borderRadius:"50%",background:i===2?C.violet:C.cyan}}/>
          <Text size={26}>{s}</Text>
        </div>)}
      </div>
      <div style={{position:"absolute",left:34,right:34,bottom:30,borderTop:"1px solid "+C.line,paddingTop:20,opacity:p4}}><Pill color={C.cyan}>用户只在关键节点决策</Pill></div>
    </Panel>
  </SceneShell>;
};

export const Scene6:React.FC=()=>{
  const f=useCurrentFrame(); const d=397;
  const p=reveal(f,18,24),p2=reveal(f,100,28),p3=reveal(f,180,28),p4=reveal(f,255,30);
  const pillars=[
    {x:250,title:"模型能力",desc:"决定能做什么",color:C.cyan},
    {x:760,title:"服务连接",desc:"决定能接触什么",color:C.violet},
    {x:1270,title:"可靠性 × 授权",desc:"决定敢交给什么",color:C.orange}
  ];
  return <SceneShell section="THE REAL THRESHOLD" index={6} progress={1} caption={"模型能力决定它能做什么，服务连接决定它能接触什么；\n可靠性和授权边界，决定你敢交给它什么。"} frame={f} duration={d}>
    <div style={{position:"absolute",left:150,top:160}}>
      <Kicker>THE REAL THRESHOLD</Kicker>
      <Text size={72} weight={800} style={{marginTop:20,letterSpacing:"-0.045em"}}>真正的门槛，</Text>
      <Text size={72} color={C.cyan} weight={800} style={{marginTop:4,letterSpacing:"-0.045em"}}>不是更聪明。</Text>
    </div>
    <div style={{position:"absolute",left:150,right:150,top:520,height:2,background:"rgba(142,160,182,0.2)",opacity:p}}/>
    {pillars.map((item,i)=><div key={item.title} style={{position:"absolute",left:item.x,top:565,width:420,opacity:reveal(f,70+i*48,26),transform:"translateY("+(1-reveal(f,70+i*48,26))*22+"px)"}}>
      <div style={{width:74,height:74,borderRadius:24,background:item.color+"18",border:"1px solid "+item.color+"66",display:"flex",alignItems:"center",justifyContent:"center",color:item.color,fontSize:30,fontWeight:800}}>{["01","02","03"][i]}</div>
      <Text size={36} weight={800} style={{marginTop:24}}>{item.title}</Text>
      <Text size={26} color={item.color} style={{marginTop:12}}>{item.desc}</Text>
    </div>)}
    <div style={{position:"absolute",right:160,bottom:190,opacity:p4,transform:"translateY("+(1-p4)*20+"px)"}}>
      <Text size={96} weight={900} color={C.cyan} style={{letterSpacing:"-0.06em"}}>值得托付。</Text>
    </div>
    <svg width="1920" height="1080" style={{position:"absolute",inset:0,pointerEvents:"none",opacity:p3}}>
      <path d="M1450 780 C1570 780 1580 690 1690 690 S1780 620 1840 620" fill="none" stroke={C.cyan} strokeWidth="3" strokeLinecap="round"/>
      <circle cx="1840" cy="620" r="9" fill={C.cyan}/>
    </svg>
  </SceneShell>;
};

export const Outro:React.FC=()=>{
  const f=useCurrentFrame(); const p=reveal(f,0,24);
  return <div style={{position:"absolute",inset:0,overflow:"hidden",background:"radial-gradient(ellipse at 68% 50%,rgba(55,142,145,0.22),transparent 48%),linear-gradient(135deg,#080F1D,#0A1020)",fontFamily:"PingFang SC, sans-serif"}}>
    <div style={{position:"absolute",left:140,top:220,opacity:p}}>
      <Kicker>PERSONAL AGENT</Kicker>
      <Text size={54} color={C.muted} weight={600} style={{marginTop:36}}>真正的门槛，</Text>
      <Text size={120} color={C.cyan} weight={900} style={{marginTop:4,letterSpacing:"-0.06em"}}>值得托付。</Text>
      <Text size={26} color={C.muted} style={{marginTop:38,letterSpacing:"0.1em"}}>FROM ONE-OFF ANSWERS TO CONTINUOUS DELEGATION</Text>
      <Text size={22} color={C.dim} style={{marginTop:24}}>六步闭环为本片归纳的解释框架</Text>
    </div>
    <div style={{position:"absolute",right:180,top:390,width:360,height:360,borderRadius:"50%",border:"1px solid rgba(98,230,216,0.34)",boxShadow:"0 0 90px rgba(98,230,216,0.08)",opacity:p}}/>
    <div style={{position:"absolute",right:290,top:500,width:140,height:140,borderRadius:"50%",background:"rgba(98,230,216,0.12)",border:"2px solid "+C.cyan,display:"flex",alignItems:"center",justifyContent:"center",color:C.cyan,fontSize:34,fontWeight:800,opacity:p}}>一件事</div>
  </div>;
};
