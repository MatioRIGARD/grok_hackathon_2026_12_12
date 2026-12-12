import { Composition } from "remotion";
import { Main } from "./Main";
export const RemotionRoot = () => (<>
  <Composition id="Grokball" component={Main} durationInFrames={720} fps={30} width={1920} height={1080} />
</>);
