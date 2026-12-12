
import sys, pickle, math
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
from pcbx import DBoard, K, V
which=sys.argv[1]
def npth_pos(fp):
    for p in fp.Pads():
        if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH: q=p.GetPosition(); return pcbnew.ToMM(q.x),pcbnew.ToMM(q.y)
if which=='micring':
    P=pickle.load(open(f'{K}/gen/_micring.pkl','rb'))
    B=DBoard(P,'micring',2,1.0,'grokball-mics-board-outline-keepout.dxf')
    for p in P.parts: B.make(p)
    for e in B.E('HOLES'):
        if e.dxf.radius>0.5: c=e.dxf.center; B.npth(c[0],-c[1],2*e.dxf.radius)
    B.keepouts_from_dxf(lambda e,g: ('FB',True,'KO_FIXATION',False) if e.dxf.radius>1.6 else None)
    B.zones_doc(); B.finalize_geom(0.3)
    mics=[p.ref for p in P.parts if p.value=='MSM261DDB019']
    holes=[(10.11,-10.11),(-10.11,-10.11),(-10.11,10.11),(10.11,10.11)]  # K coords az 45/135/225/315 (cad y inverse)
    for r,(hx,hy) in zip(mics,holes):
        phi=math.degrees(math.atan2(hy,hx)); a=90-(phi+90)
        fp=B.fps[r][0]; B._flip_to(fp,'B'); fp.SetOrientationDegrees(a); fp.SetPosition(V(hx,hy))
        nx,ny=npth_pos(fp); fp.SetPosition(V(2*hx-nx,2*hy-ny))
        B.boxes.append((B.bbox(fp),'B',r)); fp._side='B'
    B.put([p.ref for p in P.parts if p.value=='FFC6'][0],0,-9,0,'B')
    B.put([p.ref for p in P.parts if p.value=='PARLER_MUET'][0],0,0,0,'F')
    big=[p.ref for p in P.parts if p.value in ('MSM261DDB019','FFC6','PARLER_MUET')]
    for p in P.parts:
        if p.ref in big: continue
        B.autoplace(p.ref,0,4,'B')
    B.gnd_zone(pcbnew.F_Cu,'GND_F')
    B.ref_silk(); B.text('orbe MICROS rev. A',0,5.5,0.8,pcbnew.B_SilkS,mirror=True); B.text('orbe',0,-6,1.2,pcbnew.F_SilkS)
    out=f'{K}/micring/orbe_micring.kicad_pcb'
elif which=='hall':
    P=pickle.load(open(f'{K}/gen/_hall.pkl','rb'))
    B=DBoard(P,'hall',2,1.0,'grokball-hall-board-outline.dxf'); B.holes_from_dxf(); B.zones_doc(); B.finalize_geom(0.1)
    for p in P.parts: B.make(p)
    rv={p.value:p.ref for p in P.parts}
    B.put(rv['DRV5032FADBZR'],1.5,0,0,'F',check=False); B.put(rv['100n'],-0.95,0,90,'F',check=False); B.put(rv['HALL_3P'],0.9,0,0,'B',check=False)
    B.gnd_zone(pcbnew.B_Cu,'GND_B'); B.text('HALL A',-2.5,2.2,0.5,pcbnew.F_SilkS)
    out=f'{K}/hall/orbe_hall.kicad_pcb'
else:
    P=pickle.load(open(f'{K}/gen/_ledring.pkl','rb'))
    B=DBoard(P,'ledring',2,1.0,'grokball-led-ring-outline.dxf')
    for p in P.parts: B.make(p)
    B.keepouts_from_dxf(lambda e,g: ('FB',False,'KO_BRAS_ROULEMENT'))
    B.zones_doc(); B.finalize_geom(0.1)
    def at(ref,az,r=49.0,side='F'):
        x=r*math.sin(math.radians(az)); y=-r*math.cos(math.radians(az)); phi=math.degrees(math.atan2(y,x))
        B.put(ref,x,y,-(phi+90),side,check=False)
    leds=[p.ref for p in P.parts if p.value=='WS2812B']; caps=[p.ref for p in P.parts if p.value=='100n']
    for i,(l,c) in enumerate(zip(leds,caps)): at(l,22.5+45*i); at(c,22.5+45*i+6.5)
    at([p.ref for p in P.parts if p.value=='ANNEAU_LED_3P'][0],45); at([p.ref for p in P.parts if p.value=='10u'][0],52)
    B.gnd_zone(pcbnew.B_Cu,'GND_B'); B.ref_silk(); B.text('orbe ANNEAU rev. A',0,-49,1.0,pcbnew.F_SilkS)
    out=f'{K}/ledring/orbe_ledring.kicad_pcb'
ds=B.b.GetDesignSettings(); ds.m_MinThroughDrill=pcbnew.FromMM(0.2)
B.finish(out); print('OK',which,len(B.fps))
