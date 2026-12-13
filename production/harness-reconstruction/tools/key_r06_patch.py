from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"CarStage.tsx").read_text()
s=s.replace('import {GLTFLoader}', 'import {RoomEnvironment} from "three/examples/jsm/environments/RoomEnvironment.js";\nimport {GLTFLoader}')
s=s.replace('const q=ease((f-35)/45),wheel=ease((f-44)/43),eng=ease((f-51)/43);','const q=ease((f-34)/43),wheel=ease((f-48)/39),eng=ease((f-58)/43);')
s=s.replace('obj.position.copy(pos);obj.scale.copy(scale);','obj.position.copy(pos);obj.scale.copy(scale);obj.visible=![3,4,5,6,61,62,63,64,65].includes(id);')
s=s.replace('obj.position.y+=q*1.06','obj.position.y+=q*1.24').replace('wheel*.70','wheel*.47').replace('obj.position.y-=wheel*.22','obj.position.y-=wheel*.06')
s=s.replace('obj.position.y+=q*.28;','obj.position.y-=.22+(id===151||id===157?.12:0);obj.position.y+=q*.23;')
s=s.replace('const k=1+.55*eng','const k=1+.72*eng').replace('eng*2.72','eng*2.53').replace('eng*.48','eng*.70').replace('pos.z*k-eng*.72','pos.z*k-eng*1.11')
s=s.replace('obj.position.y-=q*.28','obj.position.y-=q*.16').replace('const span=7.3+2.6*q','const span=6.55+2.75*q').replace('s.camera.position.set(7.8+q*.5,4.7+q*.24,9.0-q*.45)','s.camera.position.set(7.7+q*.8,3.95+q*.56,9.0-q*.2)').replace('s.camera.lookAt(.60*eng, .84+q*.32,-.08*eng)','s.camera.lookAt(.42*eng, .82+q*.44,-.06*eng)')
s=s.replace('renderer.setSize(960,540,false);','renderer.setSize(1280,720,false);').replace('renderer.toneMappingExposure=1.03','renderer.toneMappingExposure=1.03;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap')
s=s.replace('const scene=new THREE.Scene();','''const scene=new THREE.Scene();
 const room=new RoomEnvironment();
 const pmrem=new THREE.PMREMGenerator(renderer);
 const env=pmrem.fromScene(room,.05);
 scene.environment=env.texture;scene.environmentIntensity=.77;
 room.dispose();pmrem.dispose();
 const ground=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.ShadowMaterial({opacity:.22}));
 ground.rotation.x=-Math.PI/2;ground.position.y=-.12;ground.receiveShadow=true;scene.add(ground);''')
s=s.replace('0x655f4e,1.40','0x655f4e,.65').replace('0xfff7e7,2.4','0xfff7e7,2.55').replace('key.position.set(3,9,5);scene.add(key);','key.position.set(3,9,5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-7;key.shadow.camera.right=7;key.shadow.camera.top=5;key.shadow.camera.bottom=-5;key.shadow.normalBias=.018;key.shadow.bias=-.0002;scene.add(key);')
s=s.replace('if(o instanceof THREE.Mesh){const mats=','if(o instanceof THREE.Mesh){o.castShadow=true;o.receiveShadow=true;const mats=')
s=s.replace('m.color.set(/Midnight/i.test(m.name)?0x3a3e40:0xd3d4d2);m.metalness=.08;m.roughness=.38;','m.color.set(/Midnight/i.test(m.name)?0x303639:0xdadbd8);m.metalness=.46;m.roughness=.24;')
s=s.replace('m.color.set(0x18252e);m.metalness=.05;m.roughness=.24;','m.color.set(0x10181f);m.metalness=.45;m.roughness=.13;')
s=s.replace('else {m.metalness=Math.min(m.metalness,.37);m.roughness=Math.max(m.roughness,.29);}', '''else if(/Engine Machined|Brushed Aluminum|Machined Chrome/i.test(m.name)){m.metalness=.72;m.roughness=.30;}
 else if(/Rubber|Sidewall/i.test(m.name)){m.color.set(0x171a1a);m.metalness=0;m.roughness=.82;}
 else {m.metalness=Math.min(m.metalness,.45);m.roughness=Math.max(m.roughness,.29);}''')
s=s.replace('export const CarStage:','export const CarStageR06:').replace('width={960} height={540}','width={1280} height={720}')
(t/"CarStageR06.tsx").write_text(s)
r=(t/"KeyReelR05.tsx").read_text().replace('import {CarStage} from "./CarStage";','import {CarStageR06} from "./CarStageR06";').replace('<CarStage/>','<CarStageR06/>').replace('KeyReelR05:React.FC','KeyReelR06:React.FC')
r=r.replace('h=p(f,79,18)','h=p(f,67,18)').replace('x={70} y={484} size={101}','x={58} y={536} size={104}').replace('x={90} y={608}','x={72} y={650}').replace('x={1447} y={285} size={49}','x={1510} y={290} size={48}').replace('x={1455} y={351}','x={1510} y={355}').replace('M426 565H472V742','M408 620H460V762').replace('M1530 374V459L1538 547','M1605 390V457L1512 557')
# Redesign outer ring as a persistent inner system plus progressively drawn outer boundary and 4 divisions.
a=r.index('const Outer:');b=r.index('const Evidence:',a)
r=r[:a]+'''const Outer:React.FC=()=>{
 const f=useCurrentFrame(),cx=1030,cy=595,rx=332,ry=218,orx=610,ory=365;
 const trace=p(f,5,38),boundary=p(f,43,50);
 const sectors=[{t:"约束",sub:"constraints",start:99,a:-Math.PI/2,x:1530,y:310},{t:"告知",sub:"context",start:117,a:0,x:1530,y:805},{t:"验证",sub:"verification",start:135,a:Math.PI/2,x:530,y:805},{t:"纠正",sub:"correction",start:151,a:Math.PI,x:530,y:310}];
 const pt=(x:number,y:number,a:number)=>[cx+x*Math.cos(a),cy+y*Math.sin(a)].join(" ");
 const cards=[["看图","vision",-1.95],["上网","web",-1.05],["跑命令","shell",.18],["改文件","edit",1.55],["列计划","plan",2.96]] as const;
 return <AbsoluteFill><Bg/>
 <svg width="1920" height="1080" style={{position:"absolute"}}>
 <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#403a30" strokeWidth="4"/>
 {sectors.map((z,i)=>{const v=p(f,z.start,14),a=z.a,b=a+Math.PI/2;return <path key={z.t} d={`M${pt(orx,ory,a)} A${orx} ${ory} 0 0 1 ${pt(orx,ory,b)} L${pt(rx,ry,b)} A${rx} ${ry} 0 0 0 ${pt(rx,ry,a)} Z`} fill={i===0?"#ccb15c":"#d1bb81"} opacity={v*(.22+.10*(1-p(f,z.start+15,12)))} />})}
 <ellipse cx={cx} cy={cy} rx={orx} ry={ory} fill="none" stroke={I} strokeWidth="5" pathLength="1" strokeDasharray={`${trace} 1`} transform={`rotate(-8 ${cx} ${cy})`}/>
 {sectors.map((z,i)=>{const q=p(f,44+i*11,19),a=z.a;return <line key={z.t} x1={cx+rx*Math.cos(a)} y1={cy+ry*Math.sin(a)} x2={cx+(rx+(orx-rx)*q)*Math.cos(a)} y2={cy+(ry+(ory-ry)*q)*Math.sin(a)} stroke="#655b49" strokeWidth={3} opacity={boundary}/>})}
 {cards.map((z,i)=>{const a=z[2]+.45+f*.012;return <g key={i} transform={`translate(${cx+rx*Math.cos(a)} ${cy+ry*Math.sin(a)}) rotate(${Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI})`}><path d="M-12 -8 L6 0 L-12 8" fill="none" stroke="#8b233a" strokeWidth="4" opacity=".9"/></g>})}
 </svg>
 {prop("car-engine",cx-157,cy-155,314,290,{filter:"drop-shadow(5px 18px 13px #0005)"})}
 {cards.map(([n,sub,a],i)=><Card key={n} title={n} sub={sub} x={cx+rx*Math.cos(a)} y={cy+ry*Math.sin(a)} w={177} h={100} f={f} at={-20} rot={i%2?-2:2}/>)}
 {sectors.map(z=>{const q=e(f,z.start,13);return <div key={z.t} style={{position:"absolute",left:z.x-128,top:z.y-57,width:256,height:113,opacity:q,transform:`translateY(${(1-q)*20}px) rotate(-2deg)`,background:"linear-gradient(145deg,#f5efdc,#e9dab3)",boxShadow:"3px 10px 15px #30271e22",borderLeft:"5px solid #ac8950"}}>
 <T text={z.t} x={128} y={6} size={66} align="c" sx={.82}/><EnBack text={z.sub} x={128} y={84} size={21} align="c"/></div>})}
 <T text="外面还得再包一层" x={62} y={64} size={72} sx={.83}/>
 <G f={f} t={45} enter="info" d={14} drift={false}><T text="我习惯分成" x={65} y={180} size={62} sx={.8}/><T text="四样" x={394} y={163} size={108} sx={.8} color={RED}/></G>
 </AbsoluteFill>;
};
'''+r[b:]
# Document delivery is a repeated physical action, not a stationary sequence of text.
a=r.index('const Flow:');b=r.index('const Scene:',a)
r=r[:a]+'''const Flow:React.FC=()=>{
 const f=useCurrentFrame(),shift=p(f,132,14),rules=["规矩","窍门","检查"],rounds=[138,162,186];
 const active=rounds.map(t=>p(f,t+8,18)*(1-p(f,t+26,7)));
 return <AbsoluteFill><Bg dark/>
 <div style={{opacity:1-shift,position:"absolute",inset:0}}>
 <T text="Codex 给模型的说明" x={96} y={225} size={80} color={WHITE} sx={.85}/>
 <G f={f} t={30} enter="info" d={13} drift={false}><TitleFX text="270+" x={105} y={385} size={265} font={FONT.didone} preset="gold" glow={0} depth={3}/><T text="行" x={715} y={565} size={99} color={WHITE}/></G>
 <div style={{position:"absolute",left:1040,top:115,transform:`rotate(${-4+4*p(f,65,21)}deg)`,transformOrigin:"50% 50%"}}><Doc x={0} y={0} w={485} h={745}/>
 {rules.map((z,i)=>{const q=e(f,84+i*17,13);return <div key={z} style={{position:"absolute",left:460+70*(1-q),top:165+i*155,opacity:q,width:205,padding:"11px 14px",background:["#8e1934","#b8a46e","#dac39a"][i],boxShadow:"5px 10px 13px #0005",fontFamily:FONT.song,fontSize:53,fontWeight:900,color:i===0?WHITE:I}}>{z}</div>})}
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
'''+r[b:]
r+='\nexport const patchIndices=[0,2,6];\nexport const patchDuration=patchIndices.reduce((n,i)=>n+clips[i].b-clips[i].a,0);\nexport const KeyReelPatchR06:React.FC=()=>{let start=0;return <AbsoluteFill>{patchIndices.map(idx=>{const v=clips[idx],a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};\n'
(t/"KeyReelR06.tsx").write_text(r)
entry=(t/"key-r05-entry.tsx").read_text().replace("KeyReelR05,duration","KeyReelPatchR06,patchDuration").replace("./KeyReelR05","./KeyReelR06").replace("HarnessKeyR05","HarnessKeyPatchR06").replace("component={KeyReelR05} durationInFrames={duration}","component={KeyReelPatchR06} durationInFrames={patchDuration}")
(t/"key-r06-patch-entry.tsx").write_text(entry)
(t/"key-r06-entry.tsx").write_text((t/"key-r05-entry.tsx").read_text().replace("KeyReelR05","KeyReelR06").replace("HarnessKeyR05","HarnessKeyR06"))

