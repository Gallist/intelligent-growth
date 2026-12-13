import React,{useEffect,useLayoutEffect,useRef,useState} from "react";
import {useCurrentFrame,delayRender,continueRender,cancelRender,staticFile} from "remotion";
import * as THREE from "three";
import {RoomEnvironment} from "three/examples/jsm/environments/RoomEnvironment.js";
import {GLTFLoader} from "three/examples/jsm/loaders/GLTFLoader.js";
const ease=(n:number)=>{const t=Math.max(0,Math.min(1,n));return t*t*(3-2*t)};
type Part={obj:THREE.Object3D;pos:THREE.Vector3;scale:THREE.Vector3;id:number};
type Stage={renderer:THREE.WebGLRenderer;scene:THREE.Scene;camera:THREE.OrthographicCamera;model:THREE.Group;parts:Part[]};
const draw=(s:Stage,f:number)=>{
 const q=ease((f-34)/43),wheel=ease((f-48)/39),eng=ease((f-58)/43);
 for(const {obj,pos,scale,id} of s.parts){
  obj.position.copy(pos);obj.scale.copy(scale);obj.visible=![3,4,5,6,61,62,63,64,65].includes(id);
  if((id>=1&&id<=65)||(id>=166&&id<=181)||[244,248,256].includes(id)){obj.position.y+=q*1.24; }
  else if(id>=66&&id<=137){obj.position.z+=(pos.z>=0?1:-1)*wheel*.47;obj.position.y-=wheel*.06;}
  else if((id>=138&&id<=165)||id===262){obj.position.y-=.22+(id===151||id===157?.12:0);obj.position.y+=q*.23;}
  else if(id>=229&&id<=234){const k=1+.72*eng;obj.position.set(1.4+(pos.x-1.4)*k+eng*2.53,.88+(pos.y-.88)*k+eng*.70,pos.z*k-eng*1.11);obj.scale.multiplyScalar(k);}
  else if(id>=182&&id<=240){obj.position.y-=q*.16;}
 }
 const span=6.55+2.75*q; const aspect=16/9;
 s.camera.left=-span/2;s.camera.right=span/2;s.camera.top=span/(2*aspect);s.camera.bottom=-span/(2*aspect);
 s.camera.position.set(7.7+q*.8,3.95+q*.56,9.0-q*.2);
 s.camera.lookAt(.42*eng, .82+q*.44,-.06*eng);s.camera.updateProjectionMatrix();
 s.model.rotation.y=-.10+.11*ease(f/112);
 s.renderer.render(s.scene,s.camera);
};
export const CarStageR06:React.FC=()=>{
 const frame=useCurrentFrame(),last=useRef(frame),canvas=useRef<HTMLCanvasElement>(null),stage=useRef<Stage|null>(null);
 const [hold]=useState(()=>delayRender("Load CC0 sports car model"));
 last.current=frame;
 useLayoutEffect(()=>{if(stage.current)draw(stage.current,frame)},[frame]);
 useEffect(()=>{
 let active=true;let renderer:THREE.WebGLRenderer|undefined;
 let loaded:THREE.Group|undefined;
 const dispose=()=>{if(loaded)loaded.traverse(o=>{if(o instanceof THREE.Mesh){o.geometry.dispose();for(const m of (Array.isArray(o.material)?o.material:[o.material]))m.dispose();}});renderer?.dispose();stage.current=null;};
 (async()=>{
 try{
 const gltf=await new GLTFLoader().loadAsync(staticFile("key-r04/car.glb"));
 if(!active)return;
 loaded=gltf.scene;
 renderer=new THREE.WebGLRenderer({canvas:canvas.current!,alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:"low-power"});
 renderer.setSize(1280,720,false);renderer.setPixelRatio(1);renderer.setClearColor(0x000000,0);renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.03;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
 const scene=new THREE.Scene();
 const room=new RoomEnvironment();
 const pmrem=new THREE.PMREMGenerator(renderer);
 const env=pmrem.fromScene(room,.05);
 scene.environment=env.texture;scene.environmentIntensity=.77;
 room.dispose();pmrem.dispose();
 const ground=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.ShadowMaterial({opacity:.22}));
 ground.rotation.x=-Math.PI/2;ground.position.y=-.12;ground.receiveShadow=true;scene.add(ground);
 scene.add(new THREE.HemisphereLight(0xffffff,0x655f4e,.65));
 const key=new THREE.DirectionalLight(0xfff7e7,2.55);key.position.set(3,9,5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-7;key.shadow.camera.right=7;key.shadow.camera.top=5;key.shadow.camera.bottom=-5;key.shadow.normalBias=.018;key.shadow.bias=-.0002;scene.add(key);
 const fill=new THREE.DirectionalLight(0xe8f1ff,.9);fill.position.set(-4,3,-5);scene.add(fill);
 const rim=new THREE.DirectionalLight(0xffffff,1.10);rim.position.set(-6,6,2);scene.add(rim);
 const parts:Part[]=[];
 for(const obj of loaded.children){const id=gltf.parser.associations.get(obj)?.nodes;if(id!==undefined)parts.push({obj,pos:obj.position.clone(),scale:obj.scale.clone(),id});}
 if(parts.length<220)throw new Error("GLB part classification incomplete: "+parts.length);
 loaded.traverse(o=>{if(o instanceof THREE.Mesh){o.castShadow=true;o.receiveShadow=true;const mats=Array.isArray(o.material)?o.material:[o.material];for(const m of mats){if(m instanceof THREE.MeshStandardMaterial){
 if(/Spectral.Blue|Midnight.Blue/i.test(m.name)){m.color.set(/Midnight/i.test(m.name)?0x303639:0xdadbd8);m.metalness=.46;m.roughness=.24;}
 else if(/Smoked/i.test(m.name)){m.color.set(0x10181f);m.metalness=.45;m.roughness=.13;m.transparent=false;m.opacity=1;}
 else if(/Engine Machined|Brushed Aluminum|Machined Chrome/i.test(m.name)){m.metalness=.72;m.roughness=.30;}
 else if(/Rubber|Sidewall/i.test(m.name)){m.color.set(0x171a1a);m.metalness=0;m.roughness=.82;}
 else {m.metalness=Math.min(m.metalness,.45);m.roughness=Math.max(m.roughness,.29);}
 }} }});
 for(const {obj,id} of parts){if([3,4,5,6,182,183,184].includes(id)){obj.traverse(o=>{if(o instanceof THREE.Mesh){const arr=(Array.isArray(o.material)?o.material:[o.material]).map(m=>{const n=m.clone();if(n instanceof THREE.MeshStandardMaterial){n.color.set(id<10?0x555857:0x454947);n.metalness=.12;n.roughness=.52;}return n;});o.material=arr.length===1?arr[0]:arr;}});}}
 scene.add(loaded);
 const camera=new THREE.OrthographicCamera(-4,4,2.25,-2.25,.01,80);
 stage.current={renderer,scene,camera,model:loaded,parts};draw(stage.current,last.current);continueRender(hold);
 }catch(err){cancelRender(err instanceof Error?err:new Error(String(err)));}
 })();
 return ()=>{active=false;dispose()};
 },[hold]);
 return <canvas ref={canvas} width={1280} height={720} style={{position:"absolute",left:0,top:0,width:"100%",height:"100%"}}/>;
};

