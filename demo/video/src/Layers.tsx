import React from 'react';
import {interpolate,useCurrentFrame} from 'remotion';
import {C,Shell,clamp} from './HardwareStyle';
import {Mask} from './Boards';
const layers=[['B.Cu',C.orange,'Back copper'],['In2.Cu',C.pink,'Inner copper 2'],['In1.Cu',C.lime,'Inner copper 1'],['F.Cu',C.cyan,'Front copper'],['F.Silkscreen',C.ink,'Component markings']];
export const Layers=()=>{const f=useCurrentFrame(); const gap=interpolate(f,[0,30,85,135,149],[0,92,92,2,2],clamp);return <Shell chapter="04 / PCB LAYERS" title="Inside the head board." subtitle="Four copper layers. One head board.">
 <div style={{position:'absolute',left:180,top:395,width:850,height:620,perspective:1800}}><div style={{position:'absolute',inset:0,transformStyle:'preserve-3d',transform:`rotateX(53deg) rotateZ(${interpolate(f,[0,149],[-27,12])}deg)`}}>
 {layers.map(([name,color],i)=><div key={name} style={{position:'absolute',inset:0,transform:`translateZ(${i*gap}px)`,opacity:interpolate(f,[i*3,i*3+12],[0,1],clamp),filter:`drop-shadow(0 0 4px ${color}60)`}}><Mask board="head" layer="Edge.Cuts" color={color} style={{opacity:0.28}}/><Mask board="head" layer={name} color={color}/></div>)}
 </div></div>
 <div style={{position:'absolute',left:1230,top:320,width:590}}>{[...layers].reverse().map(([name,color,label],i)=><div key={name} style={{display:'flex',gap:24,alignItems:'center',padding:'19px 0',borderBottom:'1px solid #254136',opacity:interpolate(f,[3+i*3,12+i*3],[0,1],clamp)}}><div style={{height:10,width:40,background:color,boxShadow:`0 0 20px ${color}55`}}/><div><div style={{fontFamily:'DMMono',fontSize:29,color}}>{name}</div><div style={{fontSize:23,color:C.muted,marginTop:8}}>{label}</div></div></div>)}<div style={{marginTop:35,fontFamily:'DMMono',fontSize:18,color:C.muted,lineHeight:1.7}}>ROUTED KICAD GEOMETRY<br/>Concept routing · validation pending</div></div>
 </Shell>};
