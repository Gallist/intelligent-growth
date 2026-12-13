import React,{useEffect,useLayoutEffect,useRef,useState} from "react";
import {useCurrentFrame,delayRender,continueRender,cancelRender,staticFile} from "remotion";
import * as THREE from "three";
import {RoomEnvironment} from "three/examples/jsm/environments/RoomEnvironment.js";
import {GLTFLoader} from "three/examples/jsm/loaders/GLTFLoader.js";
const smooth=(v:number)=>{const t=Math.max(0,Math.min(1,v));return t*t*(3-2*t)};
export const engineScreenPoint=(f:number)=>{
 const q=smooth((f-34)/42),e=smooth((f-54)/45),span=6.25+3.0*q;
 const cam=new THREE.OrthographicCamera(-span/2,span/2,span*9/32,-span*9/32,.01,100);
 cam.position.set(7.0,4.9+.35*q,8.8);cam.lookAt(.55*e,.58+.79*q,-.17*e);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
 const v=new THREE.Vector3(3.33*e,.39+.81*e,2.08-3.15*e).applyAxisAngle(new THREE.Vector3(0,1,0),-.14+.05*smooth(f/113)).project(cam);
 return {x:105+(v.x+1)*850,y:100+(1-v.y)*478};
};
type Part={obj:THREE.Object3D;pos:THREE.Vector3;kind:"shell"|"interior"|"wheel"|"base";name:string};
type Stage={r:THREE.WebGLRenderer;scene:THREE.Scene;camera:THREE.OrthographicCamera;group:THREE.Group;parts:Part[];engine:THREE.Group;env:THREE.WebGLRenderTarget};
const draw=(s:Stage,f:number)=>{
 const q=smooth((f-34)/42),w=smooth((f-47)/40),e=smooth((f-54)/45);
 for(const a of s.parts){a.obj.position.copy(a.pos);
 if(a.kind==="shell")a.obj.position.y+=q*1.48;
 if(a.kind==="interior")a.obj.position.y+=q*.51;
 if(a.kind==="base")a.obj.position.y-=q*.17;
 if(a.kind==="wheel"){a.obj.position.x+=Math.sign(a.pos.x)*w*.63;a.obj.position.y-=w*.04;}
 }
 s.engine.position.set(3.33*e,.39+.81*e,2.08-3.15*e);
 s.engine.scale.setScalar(.46+.42*e);
 s.engine.rotation.y=-.22+.55*e; s.engine.visible=e>.015;
 s.group.rotation.y=-.14+.05*smooth(f/113);
 const span=6.25+3.0*q;
 s.camera.left=-span/2;s.camera.right=span/2;s.camera.top=span*9/32;s.camera.bottom=-span*9/32;
 s.camera.position.set(7.0,4.9+.35*q,8.8);
 s.camera.lookAt(.55*e,.58+.79*q,-.17*e);
 s.camera.updateProjectionMatrix();
 s.r.render(s.scene,s.camera);
};
export const CarStageR13:React.FC=()=>{
 const f=useCurrentFrame(),last=useRef(f),canvas=useRef<HTMLCanvasElement>(null),stage=useRef<Stage|null>(null);
 const [hold]=useState(()=>delayRender("Load concept car and V6 engine"));
 last.current=f;useLayoutEffect(()=>{if(stage.current)draw(stage.current,f)},[f]);
 useEffect(()=>{let active=true;let renderer:THREE.WebGLRenderer|undefined;
 (async()=>{try{
 const loader=new GLTFLoader(),[car,eng]=await Promise.all([loader.loadAsync(staticFile("key-r09/car.glb")),loader.loadAsync(staticFile("key-r09/engine.glb"))]);
 if(!active)return;
 renderer=new THREE.WebGLRenderer({canvas:canvas.current!,alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:"low-power"});
 renderer.setSize(1280,720,false);renderer.setPixelRatio(1);renderer.setClearColor(0x000000,0);renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.04;
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
 const scene=new THREE.Scene(),room=new RoomEnvironment(),pm=new THREE.PMREMGenerator(renderer),env=pm.fromScene(room,.055);scene.environment=env.texture;scene.environmentIntensity=.95;room.dispose();pm.dispose();
 scene.add(new THREE.HemisphereLight(0xfffaf0,0x77736b,.65));
 const key=new THREE.DirectionalLight(0xfff7e6,2.35);key.position.set(-3.5,8,6);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-7;key.shadow.camera.right=7;key.shadow.camera.top=6;key.shadow.camera.bottom=-6;key.shadow.normalBias=.025;key.shadow.bias=-.0001;key.shadow.radius=6;scene.add(key);
 const fill=new THREE.DirectionalLight(0xdbe7f5,.85);fill.position.set(5,4,-6);scene.add(fill);
 const plane=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.ShadowMaterial({opacity:.09}));plane.rotation.x=-Math.PI/2;plane.position.y=-.08;plane.receiveShadow=true;scene.add(plane);
 const group=new THREE.Group();scene.add(group);group.add(car.scene);group.updateMatrixWorld(true);
 const root=car.scene.getObjectByName("BodyUnderside");if(!root)throw new Error("missing BodyUnderside");
 const pieces=[...root.children];const parts:Part[]=[];
 for(const obj of pieces){const name=obj.name;group.attach(obj);if(name==="Engine"){obj.visible=false;continue;}
 const kind=name.startsWith("Wheel")?"wheel":name.startsWith("Interior")?"interior":name==="Axles"?"base":"shell";
 parts.push({obj,pos:obj.position.clone(),kind,name});}
 parts.push({obj:root,pos:root.position.clone(),kind:"base",name:"BodyUnderside"});
 if(parts.filter(x=>x.kind==="wheel").length!==4)throw new Error("wheel hierarchy not found");
 const engine=new THREE.Group();engine.add(eng.scene);group.add(engine);
 const box=new THREE.Box3().setFromObject(eng.scene),center=box.getCenter(new THREE.Vector3());eng.scene.position.sub(center);
 group.traverse(o=>{if(o instanceof THREE.Mesh){o.castShadow=true;o.receiveShadow=true;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(m instanceof THREE.MeshStandardMaterial){
 if(/Paint [12]/.test(m.name)){m.color.set(/Paint 1/.test(m.name)?0xe6e5de:0x292f32);m.metalness=.55;m.roughness=.23;if(m instanceof THREE.MeshPhysicalMaterial){m.clearcoat=.78;m.clearcoatRoughness=.14;}}
 if(m.name==="Glass"){m.color.set(0x252b30);m.roughness=.13;m.transparent=false;m.opacity=1;if(m instanceof THREE.MeshPhysicalMaterial)m.transmission=0;}
 if(/Interior 3/.test(m.name))m.color.set(0x303234);
 }} }});
 const camera=new THREE.OrthographicCamera(-4,4,2.25,-2.25,.01,100);
 stage.current={r:renderer,scene,camera,group,parts,engine,env};draw(stage.current,last.current);continueRender(hold);
 }catch(err){cancelRender(err instanceof Error?err:new Error(String(err)));}})();
 return()=>{active=false;stage.current?.env.dispose();stage.current?.scene.traverse(o=>{if(o instanceof THREE.Mesh){o.geometry.dispose();for(const m of Array.isArray(o.material)?o.material:[o.material])m.dispose();}});renderer?.dispose();stage.current=null;};
 },[hold]);
 return <canvas ref={canvas} width={1280} height={720} style={{position:"absolute",inset:0,width:"100%",height:"100%"}}/>;
};

