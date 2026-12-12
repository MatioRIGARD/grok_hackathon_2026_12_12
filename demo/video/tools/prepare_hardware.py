# /// script
# requires-python = ">=3.11"
# dependencies = ["cairosvg>=2.8,<3"]
# ///
"""Stage original footage, routed KiCad layers and selected BOM facts."""
import csv
import cairosvg
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

VIDEO = Path(__file__).resolve().parents[1]
ROOT = VIDEO.parents[1]
OUT = VIDEO / 'public/assets/hardware'
OUT.mkdir(parents=True, exist_ok=True)
manifest = []
for board in ['head', 'base', 'micring', 'ledring', 'hall']:
    for source in sorted((ROOT / f'kicad/exports/pcb_{board}/routed').glob('*.svg')):
        shutil.copyfile(source, OUT / source.name)
        cairosvg.svg2png(url=str(source), write_to=str(OUT / source.with_suffix('.png').name), output_width=1000)
        manifest.append({'source': str(source.relative_to(ROOT)), 'file': source.name,
                         'sha256': hashlib.sha256(source.read_bytes()).hexdigest()})
source = ROOT / 'demo/out-final/grokball-face.mp4'
if source.read_bytes().startswith(b'version https://git-lfs'):
    raise SystemExit('Run git lfs pull before preparing the hardware film.')
shutil.copyfile(source, OUT / 'original-product.mp4')
manifest.append({'source': str(source.relative_to(ROOT)), 'file': 'original-product.mp4',
                 'sha256': hashlib.sha256(source.read_bytes()).hexdigest()})
rows = list(csv.DictReader((ROOT / 'specs/bom_frozen.csv').open(newline='')))
selected = {
    'MCU-01': ('COMPUTE', 'ESP32-S3-WROOM-1U'),
    'CAM-01': ('VISION', 'OV2640'),
    'AUD-01': ('MICROPHONES', 'MSM261DDB019'),
    'AUD-02': ('AUDIO AMP', 'MAX98357A'),
    'PWR-01': ('CHARGER', 'BQ24074'),
    'PWR-04': ('REGULATOR', 'TPS63802'),
    'MOT-02': ('MOTOR DRIVER', 'TMC2209'),
}
data = {'lineCount': len(rows), 'items': [
    {'id': r['item_id'], 'role': selected[r['item_id']][0],
     'part': selected[r['item_id']][1], 'qty': r['qty']}
    for r in rows if r['item_id'] in selected
], 'source': 'specs/bom_frozen.csv', 'status': 'FREEZE-CANDIDATE'}
(VIDEO / 'src/hardware-data.json').write_text(json.dumps(data, indent=2) + '\n')
(OUT / 'provenance.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(f'Staged {len(manifest)} assets; {len(rows)} BOM lines, {len(data["items"])} selected parts.')

for name, start, duration in [('product-opening',20,3),('product-closing',24,2)]:
    subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',str(source),'-t',str(duration),'-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-movflags','+faststart','-y',str(OUT / (name+'.mp4'))],check=True)
subprocess.run(['ffmpeg','-v','error','-ss','20','-i',str(source),'-frames:v','1','-y',str(OUT/'product-poster.jpg')],check=True)
