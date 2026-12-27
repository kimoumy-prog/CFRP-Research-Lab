import {demo,request,fileRoot,sampleFile} from './data'
import {useState,useEffect,useRef} from 'react'
import {Download,Play,Pause,ChevronLeft,ChevronRight} from 'lucide-react'
import {useData,useLab,Pane,Source,Session,Chart,fmt,Row,Table} from './shared'
const features=['energy_eu','amplitude_uV','duration_us']
const labels=['Energy · eu','Amplitude · µV','Duration · µs']
const fields=['SetID','session','time_s',...features,'Status']
const metrics=['method','k','seed','groups','coverage','silhouette','DB','CH','ARI','AIC','BIC','uncertainty']
export function Events(){
 const {d,s}=useLab(),[status,st]=useState(''),[feature,ft]=useState(features[0]),[min,mn]=useState(''),[page,pg]=useState(0),[order,sort]=useState('SetID')
 const url='events/'+s.session+'?feature='+feature+'&order='+order+'&minimum='+Math.max(0,Number(min)||0)+(status?'&status='+status:'')
 const a=useData(url+'&page='+page)
 return <><div className="tools"><Session/><select aria-label="Feature" value={feature} onChange={e=>{ft(e.target.value);pg(0)}}>{features.map((f,i)=><option key={f} value={f}>{labels[i]}</option>)}</select>
 <input aria-label="Minimum value" type="number" min={0} placeholder="Minimum" value={min} onChange={e=>{mn(e.target.value);pg(0)}}/>
 <select aria-label="Status" value={status} onChange={e=>{st(e.target.value);pg(0)}}><option value="">All status codes</option>{d.status.map((v:number)=><option value={v} key={v}>Status {v}</option>)}</select>
 <button onClick={()=>{sort(order==='SetID'?'energy_eu':'SetID');pg(0)}}>{order==='SetID'?'By SetID':'Highest energy'}</button>
 <a className="btn" download href={demo?sampleFile:'/api/'+url+'&export=true'}><Download/>{demo?'All sample CSV':'Filtered CSV'}</a></div>
 <div className="split"><Pane title="Recorded distribution" tag="LOG BINS · HITS">{a?<Chart option={{xAxis:{type:'category',data:a.hist.map((x:number[])=>x[0].toPrecision(3)+'–'+x[1].toPrecision(3))},series:[{type:'bar',data:a.hist.map((x:number[])=>x[2]),name:labels[features.indexOf(feature)]}]}}/>:<p>Querying interval…</p>}</Pane>
 <Pane title="Acquisition record" tag={s.session}><p>{s.resume_local}</p>{[['Database',s.source],['Marker span',fmt(s.seconds)+' s'],['Threshold · µV',s.thresholds_uV.split('|').map(Number).map(fmt).join(' → ')],['Nonzero status',fmt(s.flagged)],['Core hit fields','Complete'],['Missing on hits','PCTA · PCTD · PA0']].map(([k,v])=><div className="kv" key={k}><span>{k}</span><b>{v}</b></div>)}<Source path="phase2/statistics.csv"/></Pane></div>
 {a&&<Pane title={fmt(a.total)+' matching hits'} tag="SELECT SETID TO INSPECT"><Table rows={a.rows} cols={[...fields,'Counts','rise_us','rms_uV']} inspect/><div className="tools"><button disabled={!page} aria-label="Previous page" onClick={()=>pg(page-1)}><ChevronLeft/></button>Page {page+1} / {Math.max(1,Math.ceil(a.total/30))}<button disabled={(page+1)*30>=a.total} aria-label="Next page" onClick={()=>pg(page+1)}><ChevronRight/></button></div></Pane>}</>
}
export function Signatures(){
 const {d,select}=useLab(),[space,sp]=useState('PC'),[filter,fl]=useState(''),[group,gp]=useState(-1)
 const points=useData('map'),m=useData('models/event')
 if(!points||!m)return <p>Preparing sampled projections…</p>
 const rows=points.filter((r:Row)=>(!filter||r.session===filter)&&(group<0||group===r.signature))
 return <><div className="tools">{['PC','U'].map(k=><button key={k} className={space===k?'active':''} onClick={()=>sp(k)}>{k==='PC'?'PCA':'UMAP'}</button>)}<Session all value={filter} change={fl}/><small>{fmt(rows.length)} / {fmt(d.sample)} SAMPLED HITS</small></div>
 <div className="split"><Pane title="Descriptor space" tag="SELECT A POINT"><Chart height={400} click={p=>select(p.data[2])} option={{tooltip:{trigger:'item',formatter:(p:any)=>{const r=p.data[2];return r.session+' · SetID '+r.SetID+'<br/>Status '+r.Status+' · GMM ambiguity '+fmt(r.gmm_uncertainty)}},dataZoom:[{type:'inside'}],xAxis:{name:space+'1',nameLocation:'middle',nameGap:22},yAxis:{name:space+'2'},series:[0,1,2].map(i=>({type:'scatter',symbolSize:6,data:rows.filter((r:Row)=>r.signature===i).map((r:Row)=>[r[space+1],r[space+2],r])}))}}/></Pane>
 <Pane title="Acoustic signatures" tag="ALL HITS">{d.groups.map((n:number,i:number)=><button key={i} className={'band '+(group===i?'active':'')} onClick={()=>gp(group===i?-1:i)}><span className={'dot c'+i}/>Signature {'ABC'[i]}<b>{fmt(n)}</b><em style={{width:n/d.hits*100+'%'}}/></button>)}<p>Filter by band to inspect recurrent patterns. The three-center reference preserves a middle group. Two centers score higher on silhouette.</p><p>Colors represent statistical assignments. Physical mechanisms remain unverified.</p><Source path="CLUSTER_INTERPRETATION.md"/></Pane></div>
 <div className="split"><Pane title="Sample medians"><Table rows={d.profiles} cols={['signature',...features,'Counts']}/></Pane><Pane title="PCA axis weights" tag="ZERO-BASED PC"><Table rows={m.axes.map((r:Row)=>({...r,feature:r['Unnamed: 0']}))} cols={['feature','0','1','2']}/></Pane></div>
 <details className="pane"><summary>Keyboard point inspection · first 100 matching points</summary><Table rows={rows.slice(0,100)} cols={['SetID','session','signature','PC1','PC2','U1','U2','Status']} inspect/></details><Pane title="Reference seed comparison"><Table rows={m.models.filter((r:Row)=>r.seed===m.models[0].seed)} cols={metrics}/><Source path="MODEL_COMPARISON.md"/></Pane></>
}
export function Review(){
 const {d}=useLab(),[filter,fl]=useState(''),[method,set]=useState('votes'),[flag,toggle]=useState(false)
 const a=useData('review?session='+filter+'&method='+method+'&flagged='+flag)
 return <><div className="split"><Pane title="Agreement screen" tag="CAPPED SAMPLE"><div className="big warn">{d.flagged} <span>/ {d.votes}</span></div><p>Hits with nonzero status among those flagged by at least two detectors. Review the codes and possible clipping before physical interpretation.</p><Source path="ANOMALY_ANALYSIS.md"/></Pane>
 <Pane title="Review sequence"><p>01　Check the empirical top percentile for each method.</p><p>02　Inspect status, amplitude ceiling and acquisition threshold via SetID.</p><p>03　Keep physical origin unresolved until independent evidence is available. A status code alone does not establish a fault.</p></Pane></div>
 <div className="tools"><Session all value={filter} change={fl}/><select aria-label="Review method" value={method} onChange={e=>set(e.target.value)}>{['votes','forest','lof','robust','energy_eu'].map((v,i)=><option key={v} value={v}>{['Two or more votes','Isolation Forest','Local Outlier Factor','Robust deviation',demo?'Sample energy':'High energy · review queue'][i]}</option>)}</select><label><input type="checkbox" checked={flag} onChange={()=>toggle(!flag)}/> Nonzero status</label></div>
 {a&&<Pane title={method==='energy_eu'&&!demo?'Population review queue':'Sample inspection'} tag={'SHOWING '+a.rows.length+' / '+a.total}><Table rows={a.rows} cols={[...fields,'forest','robust',...(method==='energy_eu'&&!demo?[]:['lof','votes'])]} inspect/><p>{method==='energy_eu'&&!demo?'All status flags plus chunk-wise extremes. Use Acoustic Data for a complete energy sort.':'Scores indicate relative unusualness in the reference sample. No defect probability is estimated.'}</p></Pane>}</>
}
export function Replay(){
 const {s}=useLab(),w=useData('monitor/'+s.session),[idx,set]=useState(0),[play,toggle]=useState(false),[speed,rate]=useState(600),[metric,choose]=useState('AAI')
 const clock=useRef(0)
 useEffect(()=>{if(!play||!w)return
 let last=performance.now()
 const timer=setInterval(()=>{const now=performance.now();clock.current+=(now-last)*speed/1000;last=now
 const k=w.findIndex((r:Row)=>r.end_s>clock.current)
 if(k===-1){set(w.length-1);toggle(false)}else set(k)},70)
 return ()=>clearInterval(timer)},[play,w,speed])
 if(!w)return <p>Reading recorded bins…</p>
 const r=w[idx],cols=metric==='ABC'?['A','B','C']:metric==='AAI'?['AAI','rolling']:[metric]
 function seek(k:number){toggle(false);clock.current=w[k].start_s;set(k)}
 return <><div className="tools"><Session/><button className="primary" onClick={()=>{if(!clock.current||clock.current>=s.end_s){clock.current=s.start_s;set(0)}toggle(!play)}}>{play?<Pause/>:<Play/>}{play?'Pause':'Play'}</button>
 <select aria-label="Replay speed" value={speed} onChange={e=>rate(+e.target.value)}>{[60,600,3600,14400].map(n=><option key={n}>{n}</option>)}</select>×
 <select aria-label="Replay metric" value={metric} onChange={e=>choose(e.target.value)}>{['AAI','hits_per_s','cum_eu','ABC','forest','energy_eu'].map((k,i)=><option value={k} key={k}>{['Activity index','Hit rate · s⁻¹','Cumulative energy · eu','Signature shares','Mean forest score','Window energy · eu'][i]}</option>)}</select></div>
 <Pane title={'Bin '+(idx+1)+' / '+w.length} tag={fmt(r.start_s)+' – '+fmt(r.end_s)+' s'}><Chart height={330} click={p=>seek(p.dataIndex)} option={{legend:{top:0},xAxis:{type:'category',data:w.map((v:Row)=>fmt(v.end_s)+' s')},series:cols.map((k,i)=>({name:k,type:'line',showSymbol:w.length<100,data:w.map((v:Row)=>v[k]),markLine:i?undefined:{symbol:'none',label:{show:false},data:[{xAxis:idx,lineStyle:{color:'white',width:2}},...w.flatMap((v:Row,j:number)=>v.change?[{xAxis:j,lineStyle:{color:'#edab50',opacity:.45}}]:[])]}}))}}/>
 <input aria-label="Window" className="w-full" type="range" min="0" max={w.length-1} value={idx} onChange={e=>seek(+e.target.value)}/>
 <div className="stats">{[['Hits / s',r.hits_per_s],['Cumulative eu',r.cum_eu],['AAI',r.AAI],['Trailing median',r.rolling]].map(([k,v])=><div key={k}><small>{k}</small><h2>{fmt(v)}</h2></div>)}</div><p className={r.change?'warn':''}>{r.change?'Candidate transition at this bin. ':''}Amber lines mark offline candidates. Values summarize full recorded bins. Gaps in shares indicate no hits. AAI is dimensionless and has no damage calibration.</p><Source path="ACOUSTIC_ACTIVITY_INDEX.md"/></Pane></>
}
export function Validation(){
 const {d}=useLab(),[level,set]=useState('event'),m=useData('models/'+level)
 if(!m)return <p>Reading grouped evaluations…</p>
 const v=level==='event'?d.variance:d.windowVariance
 return <><div className="tools">{['event','window'].map(l=><button key={l} className={l===level?'active':''} onClick={()=>set(l)}>{l} model</button>)}<Source path="ROBUSTNESS_VALIDATION.md"/></div>
 <div className="split"><Pane title="Explained variance" tag="PCA · %"><Chart option={{xAxis:{type:'category',data:v.map((_:any,i:number)=>'PC'+(i+1))},series:[{type:'bar',name:'Variance %',data:v.map((x:number)=>+(100*x).toFixed(2))}]}}/></Pane>
 <Pane title="Evidence limits"><p>Hold out one interval or database. Fit scaling and centers on training groups only. Test distances describe transfer. Agreement compares with the full retrospective fit.</p><p>Specimen overlap remains unknown. No independent specimen validation. S09 has a trigger change and one channel precludes localization.</p><p>Log scaling limits extreme leverage. Standard scaling uses mean and deviation, robust scaling uses median and quartiles.</p></Pane></div>
 <Pane title="Quality and seed stability"><Table rows={m.models} cols={metrics}/><p>Higher silhouette, CH and seed agreement (ARI) suggest separation or stability. Lower DB favors compact groups. Compare AIC and BIC only between mixtures in the same design. HDBSCAN scores exclude noise.</p></Pane>
 <Pane title="Preprocessing sensitivity"><Table rows={m.sensitivity} cols={['case','n','ARI','silhouette','DB','CH']}/></Pane>
 <Pane title="Grouped holdouts"><Table rows={m.folds} cols={['grouping','held','n','train','test','agreement','silhouette']}/></Pane>
 <Pane title="Methods in brief">{['PCA rotates features toward variance. Incremental PCA processes blocks. UMAP emphasizes neighborhoods and can distort distances.','K-means assigns nearest centers. MiniBatch updates them in batches. Gaussian mixtures estimate soft membership. HDBSCAN finds dense regions and can leave noise unassigned.','Isolation Forest measures ease of isolation. LOF compares neighborhood densities. Robust deviations measure distance from the median in MAD units.'].map(t=><p key={t}>{t}</p>)}</Pane></>
}
