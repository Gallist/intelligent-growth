from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"KeyReelR13.tsx").read_text().replace("KeyReelR13","KeyReelR14").replace("KeyReelPatchR13","KeyReelPatchR14").replace("patchIndices=[0,1,4,5,6]","patchIndices=[0,1,3,5]")
s=s.replace('import {CarStageR13} from "./CarStageR13";','import {CarStageR13,engineScreenPoint} from "./CarStageR13";')
s=s.replace('h=p(f,67,18);return','h=p(f,67,18),anchor=engineScreenPoint(f);return')
s=s.replace('<path d="M1618 415V488L1440 652" fill="none" stroke={I} strokeWidth="2.5"/><circle cx="1440" cy="652" r="4" fill={I}/>','<path d={`M1618 415V488L${anchor.x} ${anchor.y}`} fill="none" stroke={I} strokeWidth="2.5"/><circle cx={anchor.x} cy={anchor.y} r="4" fill={I}/>')
s=s.replace('mark=p(f,82,19),caption=p(f,104,12)','mark=p(f,75,17),caption=p(f,91,12)')
s=s.replace('big=f>=106,q=p(f,173,33)','big=f>=106,q=p(f,157,46)')
s=s.replace('num=p(f,173,9),previous=1-p(f,156,9)','num=p(f,159,10),previous=1-p(f,146,11)')
s=s.replace('const mark=p(f,73,13)','const mark=p(f,41,26)')
s=s.replace('width:w,height:w*575/1130,background:"white"','width:w,height:w*575/1130,transformOrigin:"58% 54%",transform:small?"none":`scale(${1+.075*p(f,14,74)})`,background:"white"')
s=s.replace('<T text="GPT-4 那时候" x={72} y={210} size={91} sx={.83}/>','<G f={f} t={0} enter="info" d={14} drift={false}><T text="GPT-4 那时候" x={72} y={210} size={91} sx={.83}/></G>')
s=s.replace('x={392} y={580}','x={380} y={580}')
# No blank interval between two headlines. The first title fades before the new numeral begins; the unit stays visible separately.
s=s.replace('<T text="1 格 = 4 分钟" x={6} y={122} size={53} color="#d5b376" sx={.93}/>','')
s=s.replace('{chart(1325,64,510,true)}','{chart(1325,64,510,true)}<T text="1 格 = 4 分钟" x={92} y={291} size={35} color="#d5b376" sx={.93}/>')
(t/"KeyReelR14.tsx").write_text(s)
p=t/"CarStageR13.tsx"
a=p.read_text()
helper='''export const engineScreenPoint=(f:number)=>{
 const q=smooth((f-34)/42),e=smooth((f-54)/45),span=6.25+3.0*q;
 const cam=new THREE.OrthographicCamera(-span/2,span/2,span*9/32,-span*9/32,.01,100);
 cam.position.set(7.0,4.9+.35*q,8.8);cam.lookAt(.55*e,.58+.79*q,-.17*e);cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
 const v=new THREE.Vector3(3.33*e,.39+.81*e,2.08-3.15*e).applyAxisAngle(new THREE.Vector3(0,1,0),-.14+.05*smooth(f/113)).project(cam);
 return {x:105+(v.x+1)*850,y:100+(1-v.y)*478};
};
'''
p.write_text(a.replace('type Part=',helper+'type Part='))
for src,dst in [('key-r13-entry.tsx','key-r14-entry.tsx')]:
 (t/dst).write_text((t/src).read_text().replace('R13','R14'))
(t/'key-r14-patch-entry.tsx').write_text((t/'key-r14-entry.tsx').read_text().replace('KeyReelR14,duration','KeyReelPatchR14,patchDuration').replace('HarnessKeyR14','HarnessKeyPatchR14').replace('component={KeyReelR14} durationInFrames={duration}','component={KeyReelPatchR14} durationInFrames={patchDuration}'))

