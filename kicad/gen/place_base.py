
import sys, pickle
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
from pcbx import DBoard, K
P=pickle.load(open(f'{K}/gen/_base.pkl','rb'))
B=DBoard(P,'base',2,1.2,'grokball-base-board-outline-keepout.dxf'); B.zF=99
for p in P.parts: B.make(p)
B.holes_from_dxf()
def rules(e,g):
    if e.dxftype()=='CIRCLE':
        if e.dxf.radius>5: return ('FB',False,'KO_PIVOT' if e.dxf.radius>15 else 'KO_MOTEUR')
        return ('FB',True,'KO_FIXATION',False)
    return ('B',False,'KO_FACE_B')
B.keepouts_from_dxf(rules); B.zones_doc(); B.finalize_geom()
def ref(v,n=0): return [p.ref for p in P.parts if p.value==v][n]
B.put(ref('USB_C'),0,36.4,0,'F',check=False)
B.put(ref('220u',0),-29.0,-14.4,0,'F'); B.put(ref('220u',1),-29.0,-8.8,0,'F')
L=[p.ref for p in P.parts if p.sym=='L'][0]
B.put(L,20,24,0,'F'); B.put(ref('TPS61088RHLR'),14,23.5,0,'F'); B.put(ref('TMC2209-LA-T'),8.3,27.6,0,'F')
B.put(ref('PIVOT_A_BASE'),-21,9,90,'F'); B.put(ref('PIVOT_B_BASE'),-21,-9,90,'F')
B.put(ref('HALL_3P'),-31,12,90,'F')
B.put(ref('BATTERIE'),-21.45,-22.3,90,'F')
B.put(ref('MOTEUR_15BY'),17,15,90,'F')
B.put(ref('ANNEAU_LED_3P'),19.5,-14.5,0,'F')  # deplace 2 mm loin vis M2 az55 (retour cad 12/12)
big=[ref('USB_C'),L,ref('TPS61088RHLR'),ref('TMC2209-LA-T'),ref('PIVOT_A_BASE'),ref('PIVOT_B_BASE'),ref('HALL_3P'),ref('BATTERIE'),ref('MOTEUR_15BY'),ref('ANNEAU_LED_3P'),ref('220u',0),ref('220u',1)]
tg={'power':(-12,28),'motor':(14,30),'ui_audio':(10,-26),'pivot':(-26,0)}
for p in P.parts:
    if p.ref in big: continue
    if p.ref[0] in 'UJD':
        x,y=tg.get(p.sheet.name,(0,0)); B.autoplace(p.ref,x,y,'F'); big.append(p.ref)
B.place_satellites(big,lambda part: False)
B.gnd_zone(pcbnew.B_Cu,'GND_B')
ds=B.b.GetDesignSettings(); ds.m_MinThroughDrill=pcbnew.FromMM(0.2)
B.ref_silk()
B.text('orbe',-6,-25,2.5,pcbnew.F_SilkS); B.text('BASE rev. A',-6,-22,1.0,pcbnew.F_SilkS)
B.text('orbe BASE rev. A',0,-25,1.5,pcbnew.B_SilkS,mirror=True)
print('Z KO:',B.zcheck({'F':lambda f:6.2,'B':lambda f:0}))
B.finish(f'{K}/base/orbe_base.kicad_pcb'); print('OK',len(B.fps))
