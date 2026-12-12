import React from 'react';
import {interpolate,useCurrentFrame} from 'remotion';
import data from './hardware-data.json';
import {C,Shell,clamp} from './HardwareStyle';
export const Bom=()=>{const f=useCurrentFrame();return <Shell chapter="03 / COMPONENTS" title="64 BOM line items." subtitle="Real components. Defined quantities.">
 <div style={{position:'absolute',left:100,top:330,width:430}}><div style={{fontFamily:'SpaceGrotesk',fontSize:190,lineHeight:1,color:C.lime}}>{Math.round(interpolate(f,[0,15],[0,data.lineCount],clamp))}</div><div style={{fontSize:31,marginTop:24}}>BOM line items</div><div style={{marginTop:42,fontFamily:'DMMono',fontSize:20,color:C.muted,lineHeight:1.8}}>Electronic components<br/>Connectors & interconnects<br/>Mechanical parts<br/>Assembly line items</div><div style={{marginTop:45,fontFamily:'DMMono',fontSize:18,color:C.orange}}>FREEZE CANDIDATE</div></div>
 <div style={{position:'absolute',left:650,top:310,width:1160}}><div style={{display:'grid',gridTemplateColumns:'170px 260px 1fr 80px',padding:'18px 24px',fontFamily:'DMMono',fontSize:18,color:C.muted,borderBottom:'1px solid #456257'}}><span>ITEM</span><span>FUNCTION</span><span>PART NUMBER</span><span>QTY</span></div>
 {data.items.map((r,i)=><div key={r.id} style={{display:'grid',gridTemplateColumns:'170px 260px 1fr 80px',padding:'23px 24px',borderBottom:'1px solid #234036',background:i%2?'#0c211a':'transparent',opacity:interpolate(f,[5+i*2,12+i*2],[0,1],clamp)}}><span style={{fontFamily:'DMMono',fontSize:20,color:C.cyan}}>{r.id}</span><span style={{fontSize:20,color:C.muted}}>{r.role}</span><span style={{fontFamily:'SpaceGrotesk',fontSize:25}}>{r.part}</span><span style={{fontFamily:'DMMono',fontSize:22,color:C.lime}}>{r.qty}</span></div>)}
 <div style={{fontFamily:'DMMono',fontSize:17,color:C.muted,marginTop:25}}>SOURCE / specs/bom_frozen.csv · not a production release</div></div>
 </Shell>};
