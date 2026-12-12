import React from 'react';
import {interpolate,useCurrentFrame} from 'remotion';
import {C,Shell,clamp} from './HardwareStyle';
const nodes=[
 {x:110,y:310,w:360,h:135,title:'VISION',part:'OV2640 camera',bus:'DVP + SCCB',color:C.cyan},
 {x:110,y:515,w:360,h:135,title:'VOICE INPUT',part:'4 × PDM microphones',bus:'PDM / I2S0',color:C.pink},
 {x:110,y:720,w:360,h:135,title:'ENERGY',part:'USB-C + BQ24074',bus:'VSYS → TPS63802 → 3V3',color:C.orange},
 {x:760,y:450,w:400,h:215,title:'COMPUTE / HEAD BOARD',part:'ESP32-S3-WROOM-1U',bus:'Wi-Fi · external antenna',color:C.lime},
 {x:1450,y:310,w:360,h:135,title:'DISPLAY',part:'466 × 466 AMOLED',bus:'QSPI',color:C.cyan},
 {x:1450,y:515,w:360,h:135,title:'VOICE OUTPUT',part:'MAX98357A → speaker',bus:'I2S1 → SPK±',color:C.pink},
 {x:1450,y:720,w:360,h:135,title:'MOTION / BASE BOARD',part:'TMC2209 + 15BY',bus:'UART · Hall home sensor',color:C.orange},
];
export const Architecture = () => {const f=useCurrentFrame();return <Shell chapter="01 / SYSTEM" title="Hardware. Connected." subtitle="Vision · voice · display · power · motion">
 <svg width={1920} height={1080} style={{position:'absolute'}}>
 {['M470 378 H610 V510 H760','M470 582 H760','M470 787 H640 V630 H760','M1160 510 H1300 V378 H1450','M1160 582 H1450','M1160 630 H1280 V787 H1450'].map((d,i)=><g key={d} opacity={interpolate(f,[4+i*2,12+i*2],[0,1],clamp)}><path d={d} fill="none" stroke={nodes[i<3?i:i+1].color} strokeWidth={2} opacity={0.3}/><path d={d} fill="none" stroke={nodes[i<3?i:i+1].color} strokeWidth={4} strokeDasharray="32 700" strokeDashoffset={-f*4+i*67}/></g>)}
 </svg>
 {nodes.map((n,i)=><div key={n.title} style={{position:'absolute',left:n.x,top:n.y,width:n.w,height:n.h,boxSizing:'border-box',padding:'22px 25px',background:'#0a211b',border:'1px solid '+n.color+'70',borderTop:'3px solid '+n.color,opacity:interpolate(f,[i*2,i*2+20],[0,1],clamp),translate:`0 ${interpolate(f,[i*2,i*2+22],[20,0],clamp)}px`,boxShadow:i===3?'0 0 85px #d5ed9110':undefined}}><div style={{fontFamily:'DMMono',fontSize:17,letterSpacing:2,color:n.color}}>{n.title}</div><div style={{fontFamily:'SpaceGrotesk',fontSize:i===3?30:28,marginTop:i===3?24:12}}>{n.part}</div><div style={{fontFamily:'DMMono',fontSize:17,color:C.muted,marginTop:12}}>{n.bus}</div></div>)}
 <div/>
 </Shell>};
