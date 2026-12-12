import raw from "../assets.json";
export const assets = raw;
export const layerColor = (n: string) => n.includes("Cu") ? "#5CE1E6" : n.includes("Silk") ? "#ECE8DE" : n.includes("Mask") ? "#2f6b5a" : n.includes("Edge") ? "#dce98d" : "#9aa";
