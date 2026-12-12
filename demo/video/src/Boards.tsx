import React from 'react';
import {interpolate,staticFile,useCurrentFrame} from 'remotion';
import {C,Shell,clamp} from './HardwareStyle';
export const Mask:React.FC<{board:string;layer:string;color:string;style?:React.CSSProperties}> = ({board,layer,color,style}) => <div style={{position:'absolute',inset:0,backgroundColor:color,maskImage:`url(${staticFile(`assets/hardware/${board}_routed_${layer}.png`)})`,maskSize:'contain',maskRepeat:'no-repeat',maskPosition:'center',...style}}/>;
const boards=[['head','HEAD','Compute · vision · display',C.cyan],['base','BASE','Charge · motor driver · power',C.orange],['micring','MIC ARRAY','Four PDM microphones',C.pink],['ledring','LIGHT RING','Eight RGB status LEDs',C.lime],['hall','HOME SENSOR','Magnetic pivot reference',C.cyan]];
export const Boards=()=>{const f=useCurrentFrame();return <Shell chapter="02 / ELECTRONICS" title="Five boards." subtitle="Compute / power / microphones / light / motion">
 {boards.map(([id,title,sub,color],i)=><div key={id} style={{position:'absolute',left:90+i*354,top:320,width:325,opacity:interpolate(f,[i*3,i*3+10],[0,1],clamp),translate:`0 ${interpolate(f,[i*3,i*3+15],[45,0],clamp)}px`}}>
 <div style={{fontFamily:'DMMono',fontSize:20,color,letterSpacing:3}}>0{i+1}</div><div style={{position:'relative',height:350,marginTop:35,transform:`rotate(${Math.sin(f/90+i)*3}deg)`}}><Mask board={id} layer="Edge.Cuts" color={color}/><Mask board={id} layer="B.Cu" color={color} style={{opacity:0.3}}/><Mask board={id} layer="F.Cu" color={color}/><Mask board={id} layer="F.Silkscreen" color={C.ink}/></div>
 <div style={{marginTop:38,fontFamily:'SpaceGrotesk',fontSize:26}}>{title}</div><div style={{marginTop:16,fontSize:20,color:C.muted,lineHeight:1.5,width:290,whiteSpace:'normal'}}>{sub}</div></div>)}
 </Shell>};
