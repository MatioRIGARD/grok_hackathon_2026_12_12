import { staticFile, continueRender, delayRender } from "remotion";
const faces: [string, string][] = [["SpaceGrotesk", "fonts/SpaceGrotesk.ttf"], ["DMSans", "fonts/DMSans.ttf"], ["DMMono", "fonts/DMMono.ttf"]];
let loaded = false;
export const loadFonts = () => {
  if (loaded || typeof document === "undefined") return; loaded = true;
  const h = delayRender("fonts");
  Promise.all(faces.map(([n, f]) => { const ff = new FontFace(n, `url(${staticFile(f)})`); return ff.load().then((x) => document.fonts.add(x)); }))
    .then(() => continueRender(h)).catch(() => continueRender(h));
};
