import React,{useEffect,useLayoutEffect,useRef,useState} from "react";
import {Composition,registerRoot,useCurrentFrame,delayRender,continueRender,cancelRender} from "remotion";
import * as THREE from "three";
const smooth=(x:number)=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
const ids=Array.from({length:12},(_,i)=>"A"+String(i+1).padStart(2,"0"));
const hiring=[0,2,4,6,8,10],matched=[2,6,10];
type Stage={renderer:THREE.WebGLRenderer;scene:THREE.Scene;camera:THREE.OrthographicCamera;cards:THREE.Group[];materials:THREE.MeshStandardMaterial[];lights:THREE.DirectionalLight[]};
const pos=(station:number,k:number)=>new THREE.Vector3(-3.85+3.85*station+((k%3)-1)*.97,.23,Math.floor(k/3)*.62-1.0);
const update=(s:Stage,f:number)=>{
 const t=f/30;
 for(let i=0;i<12;i++){
  const card=s.cards[i],hi=hiring.indexOf(i),mi=matched.indexOf(i);
  const begin=pos(0,i),mid=pos(1,Math.max(0,hi)),end=pos(2,Math.max(0,mi));
  let a=hi<0?0:smooth((t-2.82-hi*.09)/.74),b=mi<0?0:smooth((t-4.04-mi*.13)/.9);
  card.position.copy(begin).lerp(mid,a).lerp(end,b);
  card.position.y+=.92*Math.sin(Math.PI*a)+.85*Math.sin(Math.PI*b);
  card.rotation.y=.12*Math.sin(Math.PI*a)-.1*Math.sin(Math.PI*b);
  card.rotation.z=.1*Math.sin(Math.PI*a);
  const c=new THREE.Color(hi<0&&t>3.5?0xb8ad96:mi<0&&hi>=0&&t>5.35?0xc6b28e:mi>=0&&b>.95?0x8ab29b:0xe6d4af);
  s.materials[i].color.copy(c);
 }
 const z=smooth((t-.3)/6.5);s.camera.position.set(.8-.5*z,10.5,11.8);s.camera.lookAt(0,.1,.05);s.camera.updateProjectionMatrix();s.renderer.render(s.scene,s.camera);
};
const Scene:React.FC=()=>{
 const f=useCurrentFrame(),last=useRef(f),cv=useRef<HTMLCanvasElement>(null),stage=useRef<Stage|null>(null);
 const [hold]=useState(()=>delayRender("Initialize original data sorting stage"));last.current=f;
 useLayoutEffect(()=>{if(stage.current)update(stage.current,f)},[f]);
 useEffect(()=>{let renderer:THREE.WebGLRenderer|undefined;try{
 renderer=new THREE.WebGLRenderer({canvas:cv.current!,antialias:true,alpha:false,preserveDrawingBuffer:true,powerPreference:"low-power"});
 renderer.setSize(1280,720,false);renderer.setPixelRatio(1);renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.1;
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
 const scene=new THREE.Scene();scene.background=new THREE.Color(0xeae5d7);
 scene.add(new THREE.HemisphereLight(0xfffaf1,0x827d70,2.1));
 const key=new THREE.DirectionalLight(0xfff0d8,3.1);key.position.set(-4,8,5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-9;key.shadow.camera.right=9;key.shadow.camera.top=6;key.shadow.camera.bottom=-6;key.shadow.bias=-.0005;scene.add(key);
 const fill=new THREE.DirectionalLight(0xd9e9ff,1.1);fill.position.set(5,5,-3);scene.add(fill);
 const floor=new THREE.Mesh(new THREE.PlaneGeometry(60,60),new THREE.MeshStandardMaterial({color:0xe9e4d7,roughness:.94}));floor.rotation.x=-Math.PI/2;floor.position.y=-.14;floor.receiveShadow=true;scene.add(floor);
 for(let j=0;j<3;j++){
  const tray=new THREE.Group();tray.position.set(-3.85+j*3.85,0,0);scene.add(tray);
  const mat=new THREE.MeshStandardMaterial({color:j===2?0x9db39d:0xc1aa82,metalness:.15,roughness:.61});
  const base=new THREE.Mesh(new THREE.BoxGeometry(3.12,.22,3.14),mat);base.position.y=0;base.castShadow=true;base.receiveShadow=true;tray.add(base);
  const rim=new THREE.MeshStandardMaterial({color:j===2?0x52765e:0x9e845b,metalness:.35,roughness:.4});
  for(const [x,z,w,d] of [[0,-1.58,3.18,.075],[0,1.58,3.18,.075],[-1.56,0,.075,3.15],[1.56,0,.075,3.15]]){
   const o=new THREE.Mesh(new THREE.BoxGeometry(w,.18,d),rim);o.position.set(x,.14,z);o.castShadow=true;tray.add(o);
  }
 }
 const cards:THREE.Group[]=[],materials:THREE.MeshStandardMaterial[]=[];
 for(let i=0;i<12;i++){
  const g=new THREE.Group();scene.add(g);cards.push(g);
  const mat=new THREE.MeshStandardMaterial({color:0xe6d4af,roughness:.55,metalness:.1});materials.push(mat);
  const body=new THREE.Mesh(new THREE.BoxGeometry(.86,.115,.53),mat);body.castShadow=true;body.receiveShadow=true;g.add(body);
  const canvas=document.createElement("canvas");canvas.width=384;canvas.height=224;const c=canvas.getContext("2d")!;
  c.fillStyle="#f7eddb";c.fillRect(0,0,384,224);c.fillStyle="#a08c61";c.fillRect(0,0,18,224);c.font="bold 105px Georgia";c.fillStyle="#302d24";c.fillText(ids[i],42,113);
  c.fillStyle=hiring.includes(i)?"#5e8768":"#b9ae99";c.fillRect(46,148,125,30);c.fillStyle=[1,2,5,6,7,10,11].includes(i)?"#5e8768":"#b9ae99";c.fillRect(198,148,125,30);
  const tex=new THREE.CanvasTexture(canvas);tex.colorSpace=THREE.SRGBColorSpace;
  const face=new THREE.Mesh(new THREE.PlaneGeometry(.83,.50),new THREE.MeshBasicMaterial({map:tex}));face.rotation.x=-Math.PI/2;face.position.y=.062;g.add(face);
 }
 const camera=new THREE.OrthographicCamera(-6.3,6.3,3.55,-3.55,.01,100);
 stage.current={renderer,scene,camera,cards,materials,lights:[key,fill]};update(stage.current,last.current);continueRender(hold);
 }catch(e){cancelRender(e instanceof Error?e:new Error(String(e)));}
 return()=>{stage.current?.scene.traverse(x=>{if(x instanceof THREE.Mesh){x.geometry.dispose();const mats=Array.isArray(x.material)?x.material:[x.material];mats.forEach(a=>a.dispose())}});renderer?.dispose();stage.current=null;};
 },[hold]);
 return <canvas ref={cv} width={1280} height={720} style={{width:"100%",height:"100%",display:"block"}}/>;
};
registerRoot(()=> <Composition id="OriginalDataSort" component={Scene} durationInFrames={214} fps={30} width={1920} height={1080}/>);

