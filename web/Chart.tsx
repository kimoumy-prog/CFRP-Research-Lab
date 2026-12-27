import {useEffect,useRef} from 'react'
import * as ec from 'echarts/core'
import {BarChart,LineChart,ScatterChart} from 'echarts/charts'
import {TooltipComponent,GridComponent,LegendComponent,DataZoomComponent,MarkLineComponent} from 'echarts/components'
import {CanvasRenderer} from 'echarts/renderers'
ec.use([CanvasRenderer,BarChart,LineChart,ScatterChart,TooltipComponent,GridComponent,LegendComponent,DataZoomComponent,MarkLineComponent])
export default function Chart({option,height=260,click}:{option:any,height?:number,click?:(p:any)=>void}){
 const ref=useRef<HTMLDivElement>(null!)
 useEffect(()=>{const c=ec.init(ref.current,{
  textStyle:{color:'#f5e7d3',fontFamily:'IBM Plex Mono,monospace'},
  legend:{textStyle:{color:'#ead8c2'}},
  tooltip:{backgroundColor:'#231f1c',borderColor:'#a57450',textStyle:{color:'#f8ead9'}},
  axisPointer:{lineStyle:{color:'#f5bb82'},label:{backgroundColor:'#764329'}}
 },{devicePixelRatio:Math.min(devicePixelRatio,2)})
 const axis={axisLabel:{color:'#c2b4a4',fontSize:10},splitLine:{lineStyle:{color:'#39342f'}},axisLine:{lineStyle:{color:'#574f47'}}}
 c.setOption({backgroundColor:'transparent',animation:false,color:['#ef9059','#efd3a5','#ca7270','#ba9878'],grid:{left:10,right:22,top:30,bottom:25,containLabel:true},tooltip:{trigger:'axis',backgroundColor:'#26221e',textStyle:{color:'#fff1d9'},confine:true},...option,xAxis:{...axis,...option.xAxis},yAxis:{...axis,...option.yAxis}})
 if(click)c.on('click',click)
 const obs=new ResizeObserver(()=>c.resize());obs.observe(ref.current);return ()=>{obs.disconnect();c.dispose()}},[option,click])
 return <div ref={ref} style={{height,width:'100%'}} role="img" aria-label={option.ariaLabel||'Interactive scientific plot'}/>
}
