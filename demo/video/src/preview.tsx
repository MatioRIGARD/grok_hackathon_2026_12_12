import React, {useRef} from 'react';
import {createRoot} from 'react-dom/client';
import {Player,PlayerRef} from '@remotion/player';
import {HardwareFilm} from './HardwareFilm';
const App=()=>{const ref=useRef<PlayerRef>(null);return <main><header><div className="eyebrow">GROKBALL / HACKATHON 2026</div><h1>The hardware behind the object.</h1><p>20 seconds · 3D product, architecture, components and real PCB layers.</p></header><Player ref={ref} component={HardwareFilm} durationInFrames={600} fps={30} compositionWidth={1920} compositionHeight={1080} controls style={{width:'100%',borderRadius:12,overflow:'hidden'}}/><nav>{[['Product',0],['Architecture',90],['Five boards',210],['BOM',300],['PCB layers',390],['Closing',540]].map(([label,frame])=><button key={label} onClick={()=>{ref.current?.seekTo(Number(frame)+5);ref.current?.play();}}>{label}</button>)}</nav><footer>Built from the original product film, routed KiCad SVG exports and repository BOM. Design prototype.</footer></main>};
createRoot(document.getElementById('root')!).render(<App/>);
