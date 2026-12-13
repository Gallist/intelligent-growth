from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"KeyReelR07.tsx").read_text().replace("KeyReelR07:React.FC","KeyReelR08:React.FC").replace("KeyReelPatchR07:React.FC","KeyReelPatchR08:React.FC").replace("patchIndices=[1,2]","patchIndices=[2]")
a=s.index("const Outer:");b=s.index("const Evidence:",a)
o=s[a:b]
o=o.replace('const move=section;', '''const move=section;
 const at=(rx:number,ry:number,a:number)=>[cx+rx*Math.cos(a),cy+ry*Math.sin(a)].join(" ");
 const quarter=(a:number,q:number)=>{const b=a+Math.PI/2*Math.max(.002,q);return `M${at(orx,ory,a)} A${orx} ${ory} 0 0 1 ${at(orx,ory,b)} L${at(rx,ry,b)} A${rx} ${ry} 0 0 0 ${at(rx,ry,a)} Z`};''')
o=o.replace('<ellipse cx={cx} cy={cy} rx={orx} ry={ory} fill="none" stroke={I} strokeWidth="4.5" pathLength="1" strokeDasharray={`${trace} 1`} transform="rotate(-90 960 582)"/>','''{sectors.map((z,i)=>{const q=p(f,starts[i],13);return <path key={z[0]+"-sector"} d={quarter(z[2],q)} fill="#bfa057" opacity={q*(.31-.13*p(f,starts[i]+15,12))} stroke="#96763d" strokeWidth="2"/>})}
 <path d={`M${cx} ${cy-ory} A${orx} ${ory} 0 1 1 ${cx} ${cy+ory} A${orx} ${ory} 0 1 1 ${cx} ${cy-ory}`} fill="none" stroke={I} strokeWidth="4.5" pathLength="1" strokeDasharray={`${trace} 1`}/>''')
o=o.replace('size={71} align="c" sx={.82} color={I}','size={78} align="c" sx={.82} color={i===0?RED:I}')
s=s[:a]+o+s[b:]
(t/"KeyReelR08.tsx").write_text(s)
for src,dst in [("key-r07-patch-entry.tsx","key-r08-patch-entry.tsx"),("key-r07-entry.tsx","key-r08-entry.tsx")]:
 (t/dst).write_text((t/src).read_text().replace("R07","R08"))

