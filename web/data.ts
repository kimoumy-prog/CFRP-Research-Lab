import type {Row} from './shared'
export const demo = import.meta.env.MODE==='demo'
export const fileRoot=demo?'./data/file/':'/api/file/'
export const sampleFile='./data/events.csv'
let records:Promise<Row[]>|undefined
async function read(key:string){
 const response=await fetch('./data/'+key+'.json')
 if(!response.ok)throw Error('Demo file unavailable: '+key)
 return response.json()
}
export async function request(path:string,signal:AbortSignal){
 if(!demo){
  const r=await fetch('/api/'+path,{signal})
  if(!r.ok)throw Error('Request failed: '+r.status)
  return r.json()
 }
 const [key,q]=path.split('?'), params=new URLSearchParams(q)
 const [route,sid,id]=key.split('/')
 if(!['hit','events','review'].includes(route))return read(key)
 const all:Row[]=await (records??=read('sample'))
 if(route==='hit'){
  const hit=all.find(r=>r.session===sid&&r.SetID===Number(id))
  if(!hit)throw Error('Outside demonstration sample')
  return {event:hit,sample:[hit]}
 }
 if(route==='review'){
  const method=params.get('method')||'votes'
  const a=all.filter(r=>(!params.get('session')||params.get('session')===r.session)
   &&(params.get('flagged')!=='true'||r.Status!==0)&&(method!=='votes'||r.votes>=2))
  a.sort((a,b)=>b[method]-a[method])
  return {total:a.length,rows:a.slice(0,100)}
 }
 const f=params.get('feature')||'energy_eu',start=Number(params.get('page'))*30
 const a=all.filter(r=>r.session===sid&&r[f]>=Number(params.get('minimum'))&&(!params.has('status')||r.Status===Number(params.get('status'))))
 a.sort((a,b)=>params.get('order')==='SetID'?a.SetID-b.SetID:b.energy_eu-a.energy_eu)
 const z=a.map(r=>Math.log10(r[f])),low=Math.min(...z),step=(Math.max(...z)-low||1)/32
 const hist=a.length?Array.from({length:32},(_,i)=>[10**(low+i*step),10**(low+(i+1)*step),0]):[]
 z.forEach(x=>hist[Math.min(31,Math.floor((x-low)/step))][2]++)
 return {total:a.length,rows:a.slice(start,start+30),hist}
}
