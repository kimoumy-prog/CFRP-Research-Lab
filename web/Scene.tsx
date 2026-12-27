import React,{useMemo,useRef,useEffect} from 'react'
import {Canvas,useFrame,useThree} from '@react-three/fiber'
import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'

export type Props={kind:string,preset:string,explode?:number,alpha?:number,layer?:number,topic?:number,onFinish?:()=>void}
function Controls(){
 const {camera,gl}=useThree()
 useEffect(()=>{const c=new OrbitControls(camera,gl.domElement);c.enablePan=false;c.minDistance=2;c.maxDistance=16;c.enableDamping=false;return ()=>c.dispose()},[camera,gl])
 return null
}
function Box({pos,size,color='#85756a',rot=0}:{pos:number[],size:number[],color?:string,rot?:number}){
 return <mesh position={pos as [number,number,number]} rotation-y={rot}><boxGeometry args={size as [number,number,number]}/><meshStandardMaterial color={color} metalness={.62} roughness={.35}/></mesh>
}
function Line({points,color,width=.012}:{points:T.Vector3[],color:string,width?:number}){
 const curve=useMemo(()=>new T.CatmullRomCurve3(points),[points])
 return <mesh><tubeGeometry args={[curve,Math.max(12,points.length),width,6,false]}/><meshStandardMaterial color={color} emissive={color} emissiveIntensity={.22}/></mesh>
}
function Weave({r,n,sign,selected,opacity}:{r:number,n:number,sign:number,selected:boolean,opacity:number}){
 const geo=useMemo(()=>{
 const vertices:number[]=[]
 for(let i=0;i<n;i++)for(let j=0;j<42;j++)for(const k of [j,j+1]){
 const y=k/42*4.6-2.3,a=i*2*Math.PI/n+sign*y*Math.tan(Math.PI/6)/r
 vertices.push(r*Math.cos(a),y,r*Math.sin(a))}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(vertices,3));return g
 },[r,n,sign])
 return <lineSegments geometry={geo}><lineBasicMaterial color={selected?'#e5ac7e':'#957960'} transparent opacity={opacity}/></lineSegments>
}
// A periodic over-under tow texture, independent of all measured descriptors.
function useTwill(){
 const map=useMemo(()=>{
  const n=256, bytes=new Uint8Array(n*n*4)
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
   const a=(x+y)*4/n,b=(x-y)*4/n
   const u=(Math.floor(a)+Math.floor(b))%2?a:b
   const arch=Math.sin(Math.PI*(u-Math.floor(u)))
   const value=33+arch*(70+10*Math.cos(42*Math.PI*u)+14*Math.sin(4*Math.PI*u))
   bytes.set([value*1.06,value,value*.95,255],4*(y*n+x))
  }
  const t=new T.DataTexture(bytes,n,n)
  t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(9,4.15)
  t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter
  t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.needsUpdate=true
  return t
 },[])
 useEffect(()=>()=>map.dispose(),[map])
 return map
}
function Tube(p:Props){
 const twill=useTwill()
 const rig=p.kind==='rig', exp=p.explode||0, detail=p.preset==='Cinematic'?160:80
 return <group rotation={rig?[.15,.2,-.23]:[.36,-.52,-1.04]} scale={rig?.77:1}>
 {[0,1].map(i=>{const r=.82+i*(.095+exp*.42);const selected=p.layer===undefined||p.layer===i
 return <group key={i} position-y={i*exp*.85}>
 <mesh><cylinderGeometry args={[r,r,4.6,detail,1,true]}/><meshStandardMaterial side={T.DoubleSide} map={twill} bumpMap={twill} bumpScale={.018} color={selected?'#fff8ed':'#827973'} metalness={.38} roughness={.36} transparent opacity={p.alpha??1}/></mesh>
 {[-1,1].map(d=><Weave key={d} n={18} sign={d} r={r+.008} selected={selected&&d===1} opacity={selected?.38:.12}/>)}
 {[-1,1].map(d=><group key={d} position-y={d*2.27}>
   <mesh><cylinderGeometry args={[r+.012,r+.012,.065,detail,1,true]}/><meshStandardMaterial color="#bf7140" roughness={.3} metalness={.65}/></mesh>
   <mesh position-y={-d*.105}><cylinderGeometry args={[r+.01,r+.01,.012,detail,1,true]}/><meshStandardMaterial color="#ffcf94"/></mesh>
 </group>)}
 {[-1,1].map(d=><mesh key={d} position-y={d*2.3} rotation-x={Math.PI/2}><ringGeometry args={[r-.087,r+.01,detail]}/><meshStandardMaterial color={selected?'#d29664':'#725642'} side={T.DoubleSide} metalness={.65}/></mesh>)}
 </group>})}
 {rig&&[-1,1].map(d=><group key={d} position-y={d*2.58}>
 <mesh><cylinderGeometry args={[1.14,1.14,.62,48]}/><meshStandardMaterial color="#8d857c" metalness={.8}/></mesh>
 <mesh position-y={d*.6}><cylinderGeometry args={[.47,.47,.7,32]}/><meshStandardMaterial color="#cdc1ae"/></mesh>
 <mesh position-y={d*1.3} rotation-z={d<0?Math.PI:0}><coneGeometry args={[.2,.55,16]}/><meshBasicMaterial color="#fff2d1"/></mesh>
 <mesh rotation-x={Math.PI/2}><torusGeometry args={[1.38,.028,8,50,4.8]}/><meshBasicMaterial color="#ffb45e"/></mesh>
 <mesh position-x={1.38} rotation-x={-Math.PI/2}><coneGeometry args={[.1,.33,12]}/><meshBasicMaterial color="#ffb45e"/></mesh>
 </group>)}
 {rig&&<><mesh position={[.42,0,.9]} rotation-x={1.57}><cylinderGeometry args={[.24,.24,.35,24]}/><meshStandardMaterial color="#fdaf48"/></mesh>
 <Line points={[[.42,0,1],[1,.45,1.2],[1.9,.3,.6],[2.6,-.55,0]].map(v=>new T.Vector3(...v))} color="#ffc175" width={.035}/>
 <Box pos={[3,-.55,0]} size={[.9,1,.72]}/><Box pos={[3,-.4,.38]} size={[.64,.23,.04]} color="#ffd098"/></>}
 </group>
}
function Plies(p:Props){
 const mode=p.topic||0, gap=p.explode??.55
 return <group rotation={[.48,-.58,.07]}>
 {[0,1,2].map(i=><group key={i} position-y={(i-1)*(.24+gap)+(i===2&&mode===7?.42:0)} rotation-z={mode===7&&i===2?.16:0}>
 <mesh><boxGeometry args={[4.6,.18,2.65]}/><meshPhysicalMaterial color={mode===1?'#eaae72':'#876245'} transparent opacity={p.alpha??.55} roughness={.32}/></mesh>
 <group rotation-y={i===1?Math.PI/2:0}>
 {Array.from({length:i===1?40:24},(_,j)=>{
 const z=(j-(i===1?19.5:11.5))*.108,L=i===1?1.29:2.27, broken=mode===8&&i===2&&j>7&&j<16
 return <group key={j} position-z={z}>{(broken?[-1,1]:[0]).map(d=>
 <mesh key={d} position={[d*1.24,mode===6&&i===2&&j===11?.33:.09,0]} rotation-z={Math.PI/2+d*.045}>
 <cylinderGeometry args={[.046,.046,d?1.98:L*2,8]}/><meshStandardMaterial color={broken?'#ffb654':i===p.layer?'#ffb47e':'#786858'} metalness={.48} roughness={.28}/></mesh>)}</group>})}
 </group>
 {mode===5&&i===2&&<Line points={[-1.3,-.6,0,.48,1.3].map((z,j)=>new T.Vector3(j%2?.21:-.13,.159,z))} color="#ffa744" width={.045}/>}
 </group>)}
 </group>
}
function Wing({side}:{side:number}){
 const shape=useMemo(()=>{const s=new T.Shape();s.moveTo(0,-1);s.lineTo(5,1.45);s.lineTo(5,1.85);s.lineTo(0,1.2);s.closePath();return s},[])
 return <group scale-x={side}>
 <mesh rotation-x={Math.PI/2}><extrudeGeometry args={[shape,{depth:.08,bevelSize:.05,bevelThickness:.04,bevelSegments:2}]}/><meshStandardMaterial color="#dfd5c9"/></mesh>
 <group position={[2.1,-.53,-.25]} rotation-x={Math.PI/2}>
 <mesh><cylinderGeometry args={[.34,.42,1.55,32]}/><meshStandardMaterial color="#a74b26"/></mesh>
 <mesh position-y={-.78}><cylinderGeometry args={[.33,.33,.02,32]}/><meshStandardMaterial color="#15120f"/></mesh>
 <mesh position-y={-.81} rotation-x={Math.PI/2}><torusGeometry args={[.375,.052,12,32]}/><meshStandardMaterial color="#e2c199"/></mesh>
 </group>
 <Box pos={[2.1,-.26,.3]} size={[.14,.5,.65]}/>
 <Box pos={[1.04,.32,4.5]} size={[2.2,.07,.7]} rot={-.4}/>
 </group>
}
function Flight(){
 const body=useMemo(()=>[[0,-5.6],[.33,-5.4],[.58,-5],[.73,-4.35],[.76,-3.6],[.76,2.8],[.6,3.7],[.25,4.9],[.04,5.6]].map(([x,y])=>new T.Vector2(x,y)),[])
 return <group>
 <Box pos={[0,-1.6,0]} size={[32,.15,32]} color="#2b2724"/>
 <Box pos={[0,2.5,12]} size={[20,12,.15]} color="#312a24"/>
 {[-1,1].map(d=><group key={d}>
  <Box pos={[d*8.2,2,0]} size={[.1,8,28]} color="#413830"/>
  <Box pos={[d*3,-1.51,0]} size={[.075,.015,25]} color="#dc9553"/>
  <Box pos={[d*.76,-.03,-.4]} size={[.018,.072,6.6]} color="#b96032"/>
  <mesh position={[d*1.24,-1.24,1]} rotation-z={Math.PI/2}><cylinderGeometry args={[.28,.28,.28,24]}/><meshStandardMaterial color="#151414"/></mesh>
  <Box pos={[d*1.24,-.62,1]} size={[.09,1.05,.1]}/>
 </group>)}
 <mesh position={[0,-1.33,-3.7]} rotation-z={Math.PI/2}><cylinderGeometry args={[.2,.2,.2,20]}/><meshStandardMaterial color="#171514"/></mesh>
 <Box pos={[0,-.9,-3.7]} size={[.095,.68,.1]}/>
 <mesh rotation-x={-Math.PI/2} position-y={-1.505}><ringGeometry args={[5.8,5.86,96]}/><meshBasicMaterial color="#a26539"/></mesh>
 {Array.from({length:12},(_,i)=><group key={i} position-z={i*2-11}>
 {[-1,1].map(d=><group key={d}><Box pos={[d*8,2,0]} size={[.18,8,.2]}/><Box pos={[d*4,5,0]} size={[8.2,.28,.18]}/><mesh position={[d*5,4.8,0]}><boxGeometry args={[3,.08,.1]}/><meshBasicMaterial color="#ffe1b3"/></mesh></group>)}
 </group>)}
 <mesh rotation-x={Math.PI/2}><latheGeometry args={[body,48]}/><meshStandardMaterial color="#e4dfd6" metalness={.4} roughness={.32}/></mesh>
 <mesh position={[0,.38,-4.82]} scale={[.58,.18,.4]}><sphereGeometry/><meshStandardMaterial color="#312820"/></mesh>
 {[-1,1].map(d=><group key={d}><Wing side={d}/>{Array.from({length:20},(_,j)=><Box key={j} pos={[d*.746,.14,j*.31-3.4]} size={[.026,.15,.105]} color="#181511"/>)}</group>)}
 <group position={[0,1.1,4.55]} rotation-x={.48}><Box pos={[0,0,0]} size={[.1,2.15,.96]} color="#ae532d"/></group>
 </group>
}
function Intro(p:Props){
 const plane=useRef<T.Group>(null!),tube=useRef<T.Group>(null!),plies=useRef<T.Group>(null!),key=useRef<T.PointLight>(null!)
 const start=useRef<number|null>(null)
 useFrame(({clock,camera,gl})=>{
 const t=clock.elapsedTime-(start.current??=clock.elapsedTime)
 const frame=gl.domElement.closest<HTMLElement>('.intro')
 if(frame){
  const shot=t<4.8?'air':t<7.25?'tube':'fiber'
  if(frame.dataset.shot!==shot)frame.dataset.shot=shot
  frame.style.setProperty('--progress',String(Math.min(1,t/10.8)))
 }
 if(t>=10.8)p.onFinish?.()
 const smooth=(v:number)=>T.MathUtils.smootherstep(v,0,1)
 plane.current.visible=t<4.8;tube.current.visible=t>=4.8&&t<7.25;plies.current.visible=t>=7.25
 key.current.position.set(4*Math.sin(t*1.65),2.3,t<4.8?-3:2)
 if(t<4.8){
  const a=smooth(t/4.8)
  camera.position.set(1.8+5.9*Math.sin(a*2.7),.55+3.4*Math.sin(a*2.9),-15+14.4*a)
  camera.lookAt(2.6*a,0,-.8)
 } else if(t<7.25){
  const a=smooth((t-4.8)/2.45)
  camera.position.set(2-3*a,1.6-1.4*a,7.8-4.9*a);camera.lookAt(0,0,0)
  tube.current.rotation.y=.8-a*1.7
 } else {
  const a=smooth((t-7.25)/2.9)
  camera.position.set(-2+3*a,1.1+a,4+3.5*a);camera.lookAt(0,0,0)
  plies.current.children[0].children.forEach((ply,i)=>{ply.position.y=(i-1)*(.27+.72*a)})
  plies.current.rotation.y=-.4+.6*a
 }
 })
 return <><pointLight ref={key} color="#ffbc7d" intensity={32}/><group ref={plane}><Flight/></group><group ref={tube}><Tube {...p}/></group><group ref={plies}><Plies {...p} layer={2}/></group></>
}
export default function Scene(p:Props){
 return <Canvas dpr={p.preset==='Cinematic'?1.8:p.preset==='Balanced'?1.25:1} gl={{antialias:p.preset!=='Performance',preserveDrawingBuffer:true}} camera={{position:[0,0,7],fov:42}} frameloop={p.kind==='intro'?'always':'demand'}>
 <hemisphereLight args={['#fff0cf','#905139',1.15]}/>
 <directionalLight position={[4,6,4]} color="#fff2dc" intensity={3.3}/>
 <directionalLight position={[-4,1,-3]} color="#ff9856" intensity={4.2}/>
 <directionalLight position={[-1,-3,3]} color="#ffdfb6" intensity={1.15}/>
 {p.kind==='intro'?<Intro {...p}/>:<><Controls/>{p.kind==='plies'?<Plies {...p}/>:p.kind==='flight'?<group rotation-y={2.5} scale={.48}><Flight/></group>:<Tube {...p}/>}</>}
 </Canvas>
}
