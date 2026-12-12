import React from 'react';
import {AbsoluteFill,OffthreadVideo,Sequence,staticFile} from 'remotion';
import {Architecture} from './Architecture';
import {Boards} from './Boards';
import {Bom} from './Bom';
import {Layers} from './Layers';
import {C} from './HardwareStyle';
import {loadFonts} from './fonts';
export const Product:React.FC<{closing?:boolean}> = ({closing=false})=>{loadFonts();return <AbsoluteFill style={{background:C.bg,color:C.ink,fontFamily:'SpaceGrotesk'}}><OffthreadVideo src={staticFile(closing?'assets/hardware/product-closing.mp4':'assets/hardware/product-opening.mp4')}  muted style={{width:'100%',height:'100%'}}/><div style={{position:'absolute',top:0,left:0,right:0,height:164,background:'#061410',padding:'48px 90px',boxSizing:'border-box',fontSize:42,letterSpacing:2}}>GROKBALL <span style={{color:C.cyan,fontFamily:'DMMono',fontSize:20,marginLeft:35}}>THE HARDWARE BEHIND THE OBJECT</span></div><div style={{position:'absolute',bottom:0,left:0,right:0,height:310,background:'linear-gradient(transparent,#061410 17%)',padding:'65px 90px 0',boxSizing:'border-box'}}><div style={{fontSize:64}}>{closing?'Designed from the inside out.':'Meet Grokball.'}</div><div style={{fontFamily:'DMMono',fontSize:24,color:C.cyan,marginTop:20}}>{closing?'MECHANICS / ELECTRONICS / INTEGRATION':'A DESKTOP COMPANION FOR GROK BOT'}</div><div style={{fontFamily:'DMMono',fontSize:17,color:C.muted,marginTop:23}}>HACKATHON 2026 · DESIGN PROTOTYPE</div></div></AbsoluteFill>};
export const HardwareFilm=()=> <AbsoluteFill style={{background:C.bg}}>
 <Sequence from={0} durationInFrames={90} name="3D product — original footage"><Product/></Sequence>
 <Sequence from={90} durationInFrames={120} name="Hardware architecture"><Architecture/></Sequence>
 <Sequence from={210} durationInFrames={90} name="Five physical boards"><Boards/></Sequence>
 <Sequence from={300} durationInFrames={90} name="Bill of materials"><Bom/></Sequence>
 <Sequence from={390} durationInFrames={150} name="PCB layer choreography"><Layers/></Sequence>
 <Sequence from={540} durationInFrames={60} name="Product closing"><Product closing/></Sequence>
 </AbsoluteFill>;
