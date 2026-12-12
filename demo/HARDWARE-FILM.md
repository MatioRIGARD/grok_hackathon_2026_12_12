# Grokball hardware film

20 seconds, authored at 1920 × 1080, exported at 1280 × 720, 30 fps. All authored titles are English.

The new `GrokballHardware` composition reuses the existing `grokball-face.mp4`, then adds independently editable Remotion scenes. The original `Grokball` composition and both original MP4s are retained.

| Time | Content |
| --- | --- |
| 00:00–00:03 | Original 3D product footage with English title bands |
| 00:03–00:07 | Animated architecture: compute, camera, display, audio, power and motion |
| 00:07–00:10 | Five actual routed PCB exports and their roles |
| 00:10–00:13 | BOM: 64 source rows and seven selected component entries |
| 00:13–00:18 | Head PCB: four copper layers plus silkscreen, exploded and reassembled |
| 00:18–00:20 | Original product footage and English closing |

## Sources

- Footage: `demo/out-final/grokball-face.mp4`. The archived public source asset is byte-identical. The opening uses source seconds 20–23; the closing uses seconds 24–26. These short H.264 derivatives have fast-start metadata and begin at frame zero, so playback requires no initial seek. English bands cover the baked-in French titles.
- Geometry: `kicad/exports/pcb_{head,base,micring,ledring,hall}/routed/*.svg`. The staged SVGs remain byte-identical; 1000px PNG derivatives provide fast alpha masks; CSS assigns the presentation colors. All layers of each board retain their original shared viewBox. Layer spacing is illustrative.
- Architecture: `specs/electrical-contract.md`, checked against the later KiCad head and base schematic sheets. The ESP32-S3-WROOM-1U choice comes from the actual MCU sheet and BOM, superseding the earlier contract proposal. Connections are a functional overview, not a wiring diagram.
- BOM: `specs/bom_frozen.csv`; quantities and row count are read with Python's CSV parser. The film labels the BOM a freeze candidate. No price, battery-life or fabrication-readiness claim is made.
- `video/public/assets/hardware/provenance.json` records source paths and SHA256 hashes.

## Run

Install Git LFS, Node.js and uv first. From the repository root:

```bash
git lfs pull
cd demo/video
npm ci
npm run prepare:hardware
npm run typecheck
npm run preview:build
npm run preview
```

Open `http://127.0.0.1:8794` for the rendered film. `interactive.html` provides the Remotion player with chapter navigation. The Python preview server uses HTTP Range responses so the original MP4 can seek to the product shots.

To edit the timeline:

```bash
cd demo/video
npm run studio -- src/index.ts --no-open
```

Select `GrokballHardware` or one of the four compositions in `Hardware-scenes`. The original `Grokball` composition requires its CAD GLBs to be downloaded through LFS.

To export when requested:

```bash
cd demo/video
nice -n 19 npm run render -- src/index.ts GrokballHardware \
  ../out-final/grokball-hardware.mp4 --concurrency=2 --scale=0.6666666666666666
```

## Local verification

TypeScript checks, preview build, Remotion stills for each new scene and the product footage, source/hash checks, and GUI browser playback at desktop and phone widths. No repository prek configuration is present. The final 20-second MP4 is exported at `demo/out-final/grokball-hardware.mp4`; the Canvas page serves a byte-identical copy at `video/public/grokball-hardware.mp4`.
