
import sys, pickle
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
from pcbx import DBoard, K, height
P=pickle.load(open(f'{K}/gen/_head.pkl','rb'))
B=DBoard(P,'head',4,1.2,'grokball-head-board-outline-keepout.dxf'); B.zF=2.0
for p in P.parts: B.make(p)
B.holes_from_dxf()
def rules(e,g):
    if e.dxftype()=='CIRCLE': return ('FB',True,'KO_FIXATION',False)
    return ('B',False,'KO_CABLE_IPEX')
B.keepouts_from_dxf(rules); B.zones_doc(); B.finalize_geom()
def ref(v): return [p.ref for p in P.parts if p.value==v][0]
esp=ref('ESP32-S3-WROOM-1U-N16R8')
B.put(esp,-1,1.4,0,'B')
B.put(ref('PIVOT_A_TETE'),-6.0,15.9,0,'B'); B.put(ref('PIVOT_B_TETE'),6.0,15.9,0,'B')
B.put(ref('MICS_FFC6'),0,-18.9,180,'B')
B.put(ref('ND018_B02_24P'),0,16.8,0,'F')
B.put(ref('OV2640_FPC24'),0,-15.45,180,'F')
B.put(ref('TPS63802DLAR'),-7,8,0,'F'); B.put([p.ref for p in P.parts if p.value=='0.47u'][0],-11.8,8,0,'F')
B.put(ref('MAX98357AETE+T'),8,8,0,'F')
big=[esp,ref('PIVOT_A_TETE'),ref('PIVOT_B_TETE'),ref('MICS_FFC6'),ref('ND018_B02_24P'),ref('OV2640_FPC24'),ref('TPS63802DLAR'),ref('MAX98357AETE+T')]
tg={'camera':(-8,-9,'F'),'display':(5,10,'F'),'audio':(10,4,'F'),'mcu':(10,-6,'B'),'io':(-12,-4,'B'),'power':(-8,4,'F'),'pivot':(0,10,'B')}
for p in P.parts:
    if p.ref in big: continue
    if p.ref.startswith('U') or p.ref.startswith('J') or p.ref.startswith('SW'):
        x,y,sd=tg.get(p.sheet.name,(0,0,'B'))
        B.autoplace(p.ref,x,y,sd,allow_other=True); big.append(p.ref)
B.place_satellites(big,lambda part: True)
B.gnd_zone(pcbnew.In1_Cu,'GND_In1'); B.gnd_zone(pcbnew.In2_Cu,'GND_In2')
for pad in B.fps[ref('ND018_B02_24P')][0].Pads(): pad.SetLocalClearance(pcbnew.FromMM(0.08))
ds=B.b.GetDesignSettings(); ds.m_MinThroughDrill=pcbnew.FromMM(0.2)
B.ref_silk()
B.text('orbe',0,-3,2.2,pcbnew.F_SilkS); B.text('TETE rev. A',0,-0.5,0.9,pcbnew.F_SilkS)
B.text('orbe TETE rev. A',0,-12,1.0,pcbnew.B_SilkS,mirror=True)
print('Z KO:',B.zcheck({'F':lambda f:2.0,'B':lambda f:5.0}))
B.finish(f'{K}/head/orbe_head.kicad_pcb'); print('OK',len(B.fps))
