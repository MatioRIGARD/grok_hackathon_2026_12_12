
import sys, pickle, math
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
from pcb import Board, K
P=pickle.load(open(f'{K}/gen/_head.pkl','rb'))
B=Board(P,'head',4,1.0)
B.outline_circle(22.5,notch=(-10.5,10.5,-14.2))
for p in P.parts: B.make(p)
def ref(val,n=0):
    r=[p.ref for p in P.parts if p.value==val]; return r[n]
def bysheet(sheet,val,n=0):
    r=[p.ref for p in P.parts if p.value==val and p.sheet.name==sheet]; return r[n]
esp=ref('ESP32-S3-WROOM-1-N16R8')
# module : antenna at top, flush with the notch
B.put(esp,0,-7.65,0,'B',check=False)
B.boxes[-1]=((-9.3,-20.6,9.3,5.4),'B',esp)
B.keepouts.append(('rect',-23,-23,23,-14.2))
B.put(ref('PIVOT_A_TETE'),-5.6,15.8,180,'B')
B.put(ref('PIVOT_B_TETE'),5.6,15.8,180,'B')
B.put(ref('ND018_B02_24P'),0,4.0,0,'F')
B.put(ref('PIVOT_FPC14_CIBLE'),0,16.5,180,'F')
B.put(ref('OV2640_FPC24'),-14.5,0.5,270,'B')
B.put(ref('MICS_FFC6'),16.3,-1.0,90,'B')
B.put(ref('BOUTON_POLE'),12.8,-10.4,90,'B')
B.put(ref('RESET'),-13.0,9.0,0,'B'); B.put(ref('BOOT'),13.0,9.0,0,'B')
for (x,y) in [(-16.5,-11.5),(18.2,-8.5),(19.0,6.5)]: B.hole(x,y)
B.put(ref('TPS63802DLAR'),-6.5,10.5,0,'B'); B.put(bysheet('power','0.47u'),-9.5,14.6,0,'B')
B.put(ref('MAX98357AETE+T'),7.0,9.0,0,'F')
B.put(ref('PCA9554PW'),1.0,9.5,90,'B')
# ICs autoplace near their connectors
big=[esp,ref('PIVOT_A_TETE'),ref('PIVOT_B_TETE'),ref('ND018_B02_24P'),ref('OV2640_FPC24'),ref('MICS_FFC6'),ref('TPS63802DLAR'),ref('MAX98357AETE+T'),ref('PCA9554PW'),ref('BOUTON_POLE')]
ics=[p.ref for p in P.parts if p.ref.startswith('U') and p.ref not in big]
for r in ics:
    p=B.fps[r][1]
    tgt={'camera':(-11,-2),'display':(3,1),'audio':(12,-3),'mcu':(9,14)}.get(p.sheet.name,(0,10))
    side='F' if p.sheet.name=='display' else 'B'
    B.autoplace(r,tgt[0],tgt[1],side,allow_other=True)
    big.append(r)
def f_ok(part):
    fpn=part.fp
    return any(k in fpn for k in ['0402','0603','LED_0603','SOT-363','L_0805'])
B.place_satellites(big,f_ok)
# keepout under / around antenna (Espressif: no copper near antenna) HYP
B.rule_area([(-23,-23),(23,-23),(23,-14.2),(-23,-14.2)],no_fp=True,name='ANTENNE_KEEPOUT_HYP')
# GND planes on In1, In2 ; B.Cu partial GND
B.zone(pcbnew.In1_Cu,'GND',22.3,name='GND_In1')
B.zone(pcbnew.In2_Cu,'GND',22.3,name='GND_In2')
# silk
B.text('orbe',0,-9.5,2.0,pcbnew.B_SilkS,mirror=True)
B.text('TETE rev. A',0,-6.7,1.0,pcbnew.B_SilkS,mirror=True)
B.text('orbe tete A',0,-11.5,0.8,pcbnew.F_SilkS)
B.text('cote dalle (F) : h <= 1,0 mm',0,15.0,0.6,pcbnew.F_Fab,bold=False)
B.drawing('circle',pcbnew.Dwgs_User,cx=0,cy=0,r=23.0,w=0.1)  # AMOLED 46 env.
B.finish(f'{K}/head/orbe_head.kicad_pcb')
print('placed',len(B.boxes))
