import {Composition,Folder} from 'remotion';
import {Main} from './Main';
import {HardwareFilm} from './HardwareFilm';
import {Architecture} from './Architecture';
import {Boards} from './Boards';
import {Bom} from './Bom';
import {Layers} from './Layers';
export const RemotionRoot=()=> <>
 <Composition id="GrokballHardware" component={HardwareFilm} durationInFrames={600} fps={30} width={1920} height={1080}/>
 <Folder name="Hardware-scenes">
 <Composition id="Architecture" component={Architecture} durationInFrames={120} fps={30} width={1920} height={1080}/>
 <Composition id="Boards" component={Boards} durationInFrames={90} fps={30} width={1920} height={1080}/>
 <Composition id="BOM" component={Bom} durationInFrames={90} fps={30} width={1920} height={1080}/>
 <Composition id="Layers" component={Layers} durationInFrames={150} fps={30} width={1920} height={1080}/>
 </Folder>
 <Composition id="Grokball" component={Main} durationInFrames={720} fps={30} width={1920} height={1080}/>
 </>;
