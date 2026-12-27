import {useEffect,useRef} from 'react'
import * as ec from 'echarts/core'
import {BarChart,LineChart,ScatterChart} from 'echarts/charts'
import {TooltipComponent,GridComponent,LegendComponent,DataZoomComponent,MarkLineComponent} from 'echarts/components'
import {CanvasRenderer} from 'echarts/renderers'
ec.use([CanvasRenderer,BarChart,LineChart,ScatterChart,TooltipComponent,GridComponent,LegendComponent,DataZoomComponent,MarkLineComponent])
export default function Chart({option,height=260,click}:{option:any,height?:number,click?:(p:any)=>void}){
 const ref=useRef<HTMLDivElement>(null!)
 useEffect(()=>{const c=ec.init(ref.current,'dark',{devicePixelRatio:Math.min(devicePixelRatio,2)})
 const axis={axisLabel:{color:'#90a8bb',fontSize:10},splitLine:{lineStyle:{color:'#203043'}},axisLine:{lineStyle:{color:'#304154'}}}
 c.setOption({backgroundColor:'transparent',animation:false,color:['#48e0e5','#a394ff','#ffb763','#7ca1bb'],grid:{left:10,right:22,top:30,bottom:25,containLabel:true},tooltip:{trigger:'axis',backgroundColor:'#101c2a',textStyle:{color:'#e4f2fa'},confine:true},...option,xAxis:{...axis,...option.xAxis},yAxis:{...axis,...option.yAxis}})
 if(click)c.on('click',click)
 const obs=new ResizeObserver(()=>c.resize());obs.observe(ref.current);return ()=>{obs.disconnect();c.dispose()}},[option,click])
 return <div ref={ref} style={{height,width:'100%'}} role="img" aria-label={option.ariaLabel||'Interactive scientific plot'}/>
}
