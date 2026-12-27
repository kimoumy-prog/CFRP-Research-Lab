import {demo,request,fileRoot,sampleFile} from './data'
import React,{useContext,createContext,useEffect,useState,lazy,Suspense} from 'react'
import {X} from 'lucide-react'
export type Row=Record<string,any>
export const Lab=createContext<Row>({})
export const useLab=()=>useContext(Lab)
export const Chart=lazy(()=>import('./Chart'))
export const fmt=(v:any)=>typeof v==='number'?v.toLocaleString('en-US',{maximumFractionDigits:4}):v===null?'—':String(v)
export function useData(path:string){
 const [state,set]=useState<Row>({})
 useEffect(()=>{const c=new AbortController();request(path,c.signal).then(data=>set({path,data})).catch(e=>{if(!c.signal.aborted)set({path,error:e.message})});return ()=>c.abort()},[path])
 if(state.path===path&&state.error)throw Error(state.error)
 return state.path===path?state.data:null
}
export function Pane({title,tag,children,cls=''}:{title:string,tag?:string,children:React.ReactNode,cls?:string}){
 return <section className={'pane '+cls}><header><h2>{title}</h2><small>{tag}</small></header>{children}</section>
}
export function Source({path,label}:{path:string,label?:string}){
 return <a className="source" href={fileRoot+path} target="_blank" rel="noreferrer">{label||path.split('/').pop()} ↗</a>
}
export function Session({value,change,all=false}:{value?:string,change?:(x:string)=>void,all?:boolean}){
 const {d,sid,setSid}=useLab()
 return <select aria-label="Acquisition interval" value={value??sid} onChange={e=>(change||setSid)(e.target.value)}>{all&&<option value="">All intervals</option>}{d.sessions.map((s:Row)=><option key={s.session} value={s.session}>{s.session} · {s.source.replace('.pridb','')}</option>)}</select>
}
export function Table({rows,cols,inspect=false}:{rows:Row[],cols:string[],inspect?:boolean}){
 const {select}=useLab()
 return <div className="scroll"><table><thead><tr>{cols.map(k=><th key={k}>{k.replaceAll('_',' ')}</th>)}</tr></thead><tbody>{rows.map((r,i)=><tr key={i}>{cols.map(k=><td key={k}>{k==='SetID'&&inspect?<button className="link" onClick={()=>select(r)}>{r[k]} ↗</button>:k==='signature'?'ABC'[r[k]]:fmt(r[k])}</td>)}</tr>)}</tbody></table>{!rows.length&&<p>No matching records.</p>}</div>
}
export function Inspect({row}:{row:Row}){
 const {select}=useLab(),d=useData('hit/'+row.session+'/'+row.SetID)
 useEffect(()=>{const f=(e:KeyboardEvent)=>{if(e.key==='Escape')select(null)};window.addEventListener('keydown',f);return ()=>window.removeEventListener('keydown',f)},[select])
 return <div className="shade" onClick={()=>select(null)}><aside role="dialog" aria-modal="true" aria-label="Event evidence" onClick={e=>e.stopPropagation()}><button autoFocus className="float-right" aria-label="Close" onClick={()=>select(null)}><X/></button><small>EVENT EVIDENCE / {row.session}</small><h1>SetID {row.SetID}</h1>
 {d&&<><p>{d.event.source} · Channel {d.event.channel}</p>{d.event.Status!==0&&<p className="warn">Instrument code present. Meaning unresolved.</p>}
 {Object.entries({...d.event,...d.sample[0]}).map(([k,v])=><div className="kv" key={k}><span>{k}</span><b>{k==='signature'?'ABC'[Number(v)]:String(v)}</b></div>)}
 <p>{d.sample.length?'Sampled fit · mixture uncertainty is separate from the signature assignment.':'Outside the capped sample. No LOF vote available.'}</p><Source path="FEATURE_DICTIONARY.md"/></>}</aside></div>
}
export class Boundary extends React.Component<{children:React.ReactNode,fallback?:React.ReactNode},{failed:boolean}>{
 state={failed:false}
 static getDerivedStateFromError(){return {failed:true}}
 render(){return this.state.failed?this.props.fallback||<div className="pane">View unavailable. Check the local service. <button onClick={()=>location.reload()}>Retry</button></div>:<Suspense fallback={<p className="load">Loading laboratory…</p>}>{this.props.children}</Suspense>}
}
