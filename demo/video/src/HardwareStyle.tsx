import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFonts} from './fonts';
export const C = {bg:'#061410', ink:'#f3eee3', muted:'#91aaa0', cyan:'#68e9e4', orange:'#ffad79', pink:'#ec88c6', lime:'#d5ed91'};
export const clamp = {extrapolateLeft:'clamp',extrapolateRight:'clamp'} as const;
export const Shell: React.FC<{chapter:string; title:string; subtitle:string; children:React.ReactNode}> = ({chapter,title,subtitle,children}) => {
 loadFonts(); const f=useCurrentFrame(); const {durationInFrames}=useVideoConfig();
 return <AbsoluteFill style={{background:C.bg,color:C.ink,fontFamily:'DMSans',opacity:interpolate(f,[0,12,durationInFrames-12,durationInFrames-1],[0,1,1,0],clamp)}}>
 <AbsoluteFill style={{backgroundImage:'linear-gradient(#21433833 1px, transparent 1px),linear-gradient(90deg,#21433833 1px,transparent 1px)',backgroundSize:'64px 64px',maskImage:'radial-gradient(ellipse,black,transparent 80%)'}}/>
 <div style={{position:'absolute',left:90,top:64,fontFamily:'DMMono',fontSize:21,color:C.cyan,letterSpacing:5}}>GROKBALL / {chapter}</div>
 <div style={{position:'absolute',left:90,top:112,fontFamily:'SpaceGrotesk',fontSize:64,letterSpacing:-2}}>{title}</div>
 <div style={{position:'absolute',left:94,top:198,fontSize:25,color:C.muted}}>{subtitle}</div>
 {children}
 <div style={{position:'absolute',bottom:35,left:90,right:90,display:'flex',justifyContent:'space-between',fontFamily:'DMMono',fontSize:17,color:C.muted,letterSpacing:2}}><span>HARDWARE DESIGN / HACKATHON 2026</span><span>DESIGN PROTOTYPE</span></div>
 <div style={{position:'absolute',bottom:0,height:3,width:interpolate(f,[0,durationInFrames],[0,1920]),background:C.cyan}}/>
 </AbsoluteFill>;
};
