import {demo,request,fileRoot,sampleFile} from './data'
import React,{lazy,useState,useEffect,useMemo} from 'react'
import {createRoot} from 'react-dom/client'
import {MotionConfig,motion,useReducedMotion} from 'motion/react'
import {Activity,Box,Layers,AudioLines,Orbit,ScanSearch,Timer,ClipboardCheck,BookOpen,Menu,ChevronLeft,ChevronRight,Maximize,Play,Pause,X,ArrowUpRight,MonitorPlay,Rotate3D} from 'lucide-react'
import {Lab,useLab,Boundary,useData,Pane,Source,Inspect,fmt,Row,Chart} from './shared'
import {Events,Review,Replay,Validation,Signatures} from './Views'
import type {Props} from './Scene'
import '@fontsource-variable/manrope'
import '@fontsource/ibm-plex-mono/400.css'
import './style.css'
import './copper.css'
const Scene=lazy(()=>import('./Scene')),Library=lazy(()=>import('./Library'))
const titles=['Overview','Composite explorer','Experimental rig','Acoustic data','Signatures','Anomaly review','Temporal replay','Validation','Research library']
const icons=[Activity,Layers,Box,AudioLines,Orbit,ScanSearch,Timer,ClipboardCheck,BookOpen]
const topics=['Carbon fibers','Epoxy matrix','Laminate layers','Fiber orientation','Filament winding','Matrix cracking','Interfacial debonding','Delamination','Fiber rupture']
const lessons=['Continuous carbon filaments carry loads most efficiently along their axes.','The polymer surrounds the fibers and transfers shear between them.','Stacking plies changes directional stiffness. This three-ply teaching example is separate from the published tube.','Anisotropy means response depends on direction. Compare the crosswise middle ply to the outer plies.','A rotating mandrel and an advancing tow produce a helical path. The published orientation is 30°. The illustrated passes are schematic.','The amber line illustrates a matrix discontinuity across the resin surface.','An elevated strand illustrates local separation from the surrounding matrix.','The tilted top ply illustrates opening between adjacent layers.','Interrupted amber strands illustrate loss of fiber continuity.']
function Logo(){
 return <div className="logo">
  <svg width="45" height="46" viewBox="0 0 48 48" fill="none" aria-hidden="true">
   <path fill="#efa473" d="M3 14 24 3l21 11-7 4-14-7-14 7z"/>
   <path fill="#f9dfb9" d="m3 18 7 4v8l14 7 14-7 7 4-21 11L3 34z"/>
   <path fill="#bb6438" d="m14 20 10-5 10 5-10 5zM14 24l10 5 14-7 7 4-21 7-10-5z"/>
  </svg><div>CFRP<small>RESEARCH LAB</small></div>
 </div>
}
function Dial(){
 return <svg className="dial" viewBox="-200 -200 400 400" aria-hidden="true">
  {[128,155,164].map(r=><circle key={r} r={r} fill="none" stroke="currentColor" strokeWidth=".65" strokeDasharray={r===128?'2 5':undefined}/>)}
  {Array.from({length:120},(_,i)=><path key={i} transform={'rotate('+3*i+')'} d={'M0 -164v'+(i%10?4:14)} stroke="currentColor" strokeWidth={i%10?.7:1.5}/>)}
  <path d="M-180 0H180M0 -180V180" stroke="currentColor" strokeDasharray="2 6"/>
 </svg>
}
function Flat(p:Props){
 const pl=p.kind==='plies',rig=p.kind==='rig'
 return <svg viewBox="0 0 560 350" className="flat" aria-label="Schematic section"><defs><pattern id="tow" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#272420"/><path d="M0 0L12 12M12 0L0 12" stroke="#bd7f54"/></pattern></defs>
 {pl?[0,1,2].map(i=><g key={i} transform={'translate(0,'+(i-1)*(22+70*(p.explode||0))+')'}><path d="M70 175 330 95 490 170 230 256Z" opacity={p.alpha} fill="url(#tow)" stroke={i===p.layer?'white':'#f8bc8d'}/></g>):<g transform={rig?'rotate(-38 280 175)':'rotate(-20 280 175)'}><path d="M110 90H435A42 85 0 0 1 435 260H110Z" fill="url(#tow)" stroke="#d69c69"/><ellipse cx="110" cy="175" rx="44" ry="85" stroke="#dc9866" strokeWidth="10" fill="#100f0e"/>{rig&&<><path stroke="#ffead0" strokeWidth="6" d="M20 175h50m405 0h55"/><circle cx="280" cy="90" r="15" fill="orange"/></>}</g>}</svg>
}
function Model(props:Partial<Props>&{kind:string}){
 const {preset}=useLab(),p={...props,preset}
 return <div className="model">{preset==='2D'?<Flat {...p}/>:<Boundary fallback={<Flat {...p}/>}><Scene {...p}/></Boundary>}</div>
}
function Overview(){
 const {d,go,present}=useLab(),pc=d.variance[0]+d.variance[1]
 return <><div className="hero"><div className="copy"><small>COMPOSITES　/　FATIGUE STUDY</small><h1>Acoustic emission<br/><span>in carbon fiber</span></h1><p>Explore recorded activity in filament-wound CFRP tubes under multiaxial laboratory loading.</p><button className="primary" onClick={()=>go(3)}>Explore data <ArrowUpRight/></button></div>
 <div className="art"><Dial/><Model kind={present?'flight':'tube'}/><small><Rotate3D/> {present?'ILLUSTRATIVE AIRCRAFT':'TUBE SCHEMATIC'}　/　DRAG TO ORBIT</small></div></div>
 <div className="kpis">{[['Acoustic hits',d.hits,'phase2/sessions.csv'],['Databases',d.sources,'phase2/sessions.csv'],['Acquisition intervals',d.sessions.length,'phase2/sessions.csv'],['Active / total bins',fmt(d.active)+' / '+fmt(d.windows),'phase3/v1/monitor.csv']].map(([k,v,path],i)=><a key={k} href={fileRoot+path} title={'Source: '+path}><small>0{i+1}　{k} ↗</small><strong>{fmt(v)}</strong></a>)}</div>
 <div className="split"><Pane title="Acquisition activity" tag="HITS · LOG SCALE"><Chart height={205} click={p=>go(6,d.sessions[p.dataIndex].session)} option={{xAxis:{type:'category',data:d.sessions.map((s:Row)=>s.session)},yAxis:{type:'log',min:1},series:[{name:'Hits',type:'bar',barWidth:'55%',data:d.sessions.map((s:Row)=>s.hits),itemStyle:{borderRadius:[3,3,0,0]}}]}}/><Source path="phase2/sessions.csv" label="Recorded hits by interval"/></Pane>
 <Pane title="Signature mix" tag={d.groups.length+' GROUPS'}><div className="stack">{d.groups.map((n:number,i:number)=><i key={i} className={'c'+i} style={{width:n/d.hits*100+'%'}}/>)}</div>{d.groups.map((n:number,i:number)=><div key={i} className="kv"><span><i className={'dot c'+i}/>Signature {'ABC'[i]}</span><b>{fmt(n)}　{(100*n/d.hits).toFixed(1)}%</b></div>)}<Source path="phase3/population.csv"/></Pane></div>
 <Pane title="Validation snapshot" tag="RETROSPECTIVE"><p>PC1 + PC2 explain {(100*pc).toFixed(2)}% of sample variance. Grouped holdouts cover intervals and databases. Specimen identities remain unresolved.</p><Source path="phase3/v1/event_variance.csv"/>　<Source path="ROBUSTNESS_VALIDATION.md"/></Pane>
 <Pane title="Aerospace research context"><p>Future inspection studies could align acoustic bursts with independent ultrasound and stiffness measurements, then test transfer across known components and operating conditions. No aircraft data, certification, safety decisions or remaining-life predictions are provided.</p></Pane></>
}
function Learn({rig=false}:{rig?:boolean}){
 const [topic,t]=useState(0),[explode,e]=useState(.5),[alpha,a]=useState(.65),[layer,l]=useState(1)
 return <><div className="split"><div className="stage"><Dial/><small>{rig?'SCHEMATIC RIG':'EDUCATIONAL MODEL'}　/　DRAG · ZOOM</small><Model kind={rig?'rig':topic===4?'tube':'plies'} topic={topic} explode={rig?0:explode} alpha={rig?1:alpha} layer={rig?undefined:layer}/></div>
 {rig?<Pane title="Published protocol" tag="STUDY LEVEL"><h3>Axial force + torque</h3><p>Ivory arrows show axial loading. Copper arcs indicate torsion. The amber pickup connects to the acquisition unit.</p><p>PX35 carbon · LY1564 epoxy · Aradur 3474. Two wound layers at 30°, 1/1 mosaic, manufactured on a 20 mm mandrel.</p><p>MTS 809 · 6 Hz · R = −1, 0.05 or 0.5 · phase 0°, 45° or 90°. Individual assignments remain unknown.</p><p>VS150-M · 50–600 kHz → Vallen system → thresholded hit descriptors.</p><Source path="EXPERIMENTAL_PROTOCOL.md"/></Pane>:<Pane title="Material atlas" tag="ILLUSTRATION"><select className="w-full" aria-label="Learning topic" value={topic} onChange={v=>{t(+v.target.value);l(+v.target.value===4?1:2)}}>{topics.map((s,i)=><option key={s} value={i}>{s}</option>)}</select><p>{lessons[topic]}</p>
 <label>Layer separation<input className="w-full" type="range" min="0" max="1" step=".05" value={explode} onChange={v=>e(+v.target.value)}/></label><label>Matrix opacity<input className="w-full" type="range" min=".05" max="1" step=".05" value={alpha} onChange={v=>a(+v.target.value)}/></label><div className="tools">{[0,1,2].slice(0,topic===4?2:3).map(i=><button key={i} className={layer===i?'active':''} onClick={()=>l(i)}>Layer {i+1}</button>)}</div></Pane>}</div>
 <Pane title={rig?'Geometry and evidence':'Interpretation boundary'}><p>{rig?'Wall thickness, gauge length, fixture proportions and pickup position are schematic. The mandrel diameter is a manufacturing parameter. No calibrated stress field is shown.':'These mechanisms explain possible material behavior. None has been assigned to a statistical signature. The simplified 2D view shows layer structure only.'}</p></Pane></>
}
const chapters=[0,1,2,3,4,5,7],names=['Aerospace motivation','Composite science','Laboratory setup','Acoustic emissions','Machine learning','Anomaly investigation','Findings & limits']
function App(){
 const d=useData('summary'),reduced=useReducedMotion()
 const [preset,quality]=useState(()=>localStorage.graphics||(!document.createElement('canvas').getContext('webgl2')?'2D':'Balanced'))
 const [intro,show]=useState(!sessionStorage.visited&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&preset!=='2D')
 const [page,set]=useState(0),[sid,setSid]=useState(''),[selected,select]=useState<Row|null>(null),[open,menu]=useState(false)
 const [chapter,ch]=useState(-1),[paused,pause]=useState(false),present=chapter>=0
 function go(i:number,s?:string){set(i);if(s)setSid(s);menu(false);select(null);window.scrollTo(0,0)}
 function move(i:number){(document.activeElement as HTMLElement)?.blur();ch(i>=7?-1:i);if(i>=0&&i<7)go(chapters[i]);else if(document.fullscreenElement)document.exitFullscreen()}
 function skip(){sessionStorage.visited='1';show(false)}
 useEffect(()=>{if(!intro)return;const timer=setTimeout(skip,30000);return ()=>clearTimeout(timer)},[intro])
 useEffect(()=>{if(!present||paused||selected)return;const timer=setTimeout(()=>move(chapter+1),14000);return ()=>clearTimeout(timer)},[chapter,paused,selected])
 useEffect(()=>{const f=(e:KeyboardEvent)=>{if(e.key==='Escape'){if(selected)select(null);else if(intro)skip();else if(present)move(-1);else menu(false)}
 if(!present||selected||['SELECT','INPUT'].includes((e.target as HTMLElement).tagName))return
 if(e.key==='ArrowRight')move(chapter+1);if(e.key==='ArrowLeft')move(Math.max(0,chapter-1));if(e.key===' '){e.preventDefault();pause(!paused)}}
 window.addEventListener('keydown',f);return ()=>window.removeEventListener('keydown',f)})
 if(!d)return <p className="load">Opening experimental records…</p>
 const s=d.sessions.find((x:Row)=>x.session===sid)||d.sessions.reduce((x:Row,y:Row)=>x.hits>y.hits?x:y)
 const views=[<Overview/>,<Learn/>,<Learn rig/>,<Events/>,<Signatures/>,<Review/>,<Replay/>,<Validation/>,<Library/>]
 return <Lab.Provider value={{d,preset,s,sid:s.session,setSid,select,go,present}}>
 {intro?<div className="intro"><Model kind="intro" onFinish={skip}/><div><Logo/><small>ILLUSTRATIVE AIRCRAFT　/　LABORATORY TUBE STUDY</small></div><div className="reel" aria-hidden="true">
 <span>01　/　Airframe</span><span>02　/　Wound tube</span><span>03　/　Fiber architecture</span></div><button onClick={skip}>Skip intro <ChevronRight/></button></div>:<>
 <nav className={open?'open':''}><Logo/>{titles.map((v,i)=>{const Icon=icons[i];return <React.Fragment key={v}>{[0,3,7].includes(i)&&<small>{i===0?'LABORATORY':i===3?'ANALYSIS':'EVIDENCE'}</small>}<button aria-current={page===i?'page':undefined} onClick={()=>{ch(-1);go(i)}}><Icon/>{v}</button></React.Fragment>})}<div className="bottom"><button onClick={()=>{pause(false);move(0)}}><MonitorPlay/>Presentation</button><button onClick={()=>{menu(false);show(true)}} disabled={preset==='2D'||!!reduced}><Play/>Replay intro</button></div></nav>
 <main><div className="top"><button className="hamb" aria-label="Navigation" onClick={()=>menu(!open)}><Menu/></button><small className="live">{demo?'STATIC DEMO':'LOCAL DATA'}</small><span className="grow"/><small className="desktop version">GRAPHITE &amp; COPPER　 /　 1.1</small><small className="desktop">GRAPHICS</small><select aria-label="Graphics" value={preset} onChange={e=>{quality(e.target.value);localStorage.graphics=e.target.value}}>{['Performance','Balanced','Cinematic','2D'].map(k=><option key={k}>{k}</option>)}</select></div>
 <article>{demo&&<div className="edition">Precomputed demonstration · No live Python. Event filters, CSV and anomaly rankings use the {fmt(d.sample)}-hit sample only. Totals and playback cover all recorded bins. <a href="./DATA_LICENSE.md">Sources</a> / <a href="./THIRD_PARTY_NOTICES.md">Credits</a></div>}<div className="heading" aria-live="polite"><h1>{titles[page]}</h1><small>RESEARCH PROTOTYPE　/　0{page+1}</small></div>
 <motion.div key={page} initial={reduced?false:{opacity:0,y:14}} animate={{opacity:1,y:0}} transition={{duration:reduced?0:.48,ease:[.21,.78,.29,1]}}><Boundary key={page+':'+s.session}><React.Fragment>{views[page]}</React.Fragment></Boundary></motion.div>
 <footer>Laboratory observations only　·　No flight safety or maintenance decisions</footer></article></main>
 {present&&<div className="deck"><small>{chapter+1}/7　{names[chapter]}</small><button aria-label="Previous chapter" onClick={()=>move(Math.max(0,chapter-1))}><ChevronLeft/></button><button aria-label="Pause presentation" onClick={()=>pause(!paused)}>{paused?<Play/>:<Pause/>}</button><button aria-label="Next chapter" onClick={()=>move(chapter+1)}><ChevronRight/></button><button aria-label="Fullscreen" onClick={()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}><Maximize/></button><button aria-label="End presentation" onClick={()=>move(-1)}><X/></button></div>}
 {selected&&<Boundary><Inspect row={selected}/></Boundary>}</>}</Lab.Provider>
}
createRoot(document.getElementById('root')!).render(<MotionConfig reducedMotion="user"><Boundary><App/></Boundary></MotionConfig>)
