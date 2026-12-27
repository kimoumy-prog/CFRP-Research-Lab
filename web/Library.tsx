import {demo,request,fileRoot,sampleFile} from './data'
import {useEffect,useState} from 'react'
import Markdown from 'react-markdown'
import gfm from 'remark-gfm'
import {useLab,Pane} from './shared'
const guide = new URL('../docs/CFRP_Research_Lab_Maitrise_Scientifique.pdf', import.meta.url).href
export default function Library(){
 const {d}=useLab(),[doc,set]=useState('EXPERIMENTAL_PROTOCOL.md'),[text,read]=useState('')
 useEffect(()=>{const c=new AbortController();read('');fetch(fileRoot+doc,{signal:c.signal}).then(r=>r.text()).then(read).catch(()=>{if(!c.signal.aborted)read('Report unavailable.')});return ()=>c.abort()},[doc])
 return <><div className="tools"><a href="https://doi.org/10.5281/zenodo.14776947" target="_blank">Zenodo · Duda 2025 ↗</a><a href="https://doi.org/10.3390/polym17192701" target="_blank">Published experiment ↗</a></div>
 <Pane title="Guide de maîtrise scientifique et technique" tag="FR · PDF · 17 PAGES"><div className="tools"><a href={guide} target="_blank" rel="noopener" lang="fr">Lire le guide ↗</a><a download="CFRP_Research_Lab_Maitrise_Scientifique.pdf" href={guide} lang="fr">Télécharger le PDF ↓</a></div></Pane>
 <Pane title="Local reports" tag="PROJECT EVIDENCE"><div className="tools"><select aria-label="Report" value={doc} onChange={e=>set(e.target.value)}>{d.files.filter((x:string)=>x.endsWith('.md')).map((x:string)=><option key={x} value={x}>{x.split('.')[0].replaceAll('_',' ')}</option>)}</select><a download href={fileRoot+doc}>Download Markdown</a></div>
 <div className="markdown"><Markdown remarkPlugins={[gfm]} components={{a:({href='',children})=>href.startsWith('https://')?<a href={href}>{children}</a>:d.files.includes(href)?<a href={fileRoot+href}>{children}</a>:<span>{children}</span>,img:()=>null}}>{text}</Markdown></div></Pane>
 <Pane title="Figure archive"><div className="gallery">{d.files.filter((x:string)=>x.endsWith('.png')).map((x:string)=><div key={x}><img loading="lazy" src={fileRoot+x} alt={x}/><a download href={fileRoot+x}>{x.split('/').pop()} ↓</a>　{d.files.includes(x.replace('.png','.svg'))&&<a download href={fileRoot+x.replace('.png','.svg')}>SVG ↓</a>}</div>)}</div></Pane></>
}
