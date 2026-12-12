
import sys, math
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew, ezdxf
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely.prepared import prep
from pcb import Board, V, mm, load_fp, K
DXF='/workspace/projects/orbe/cad/board/'
# hauteurs nominales (mm) par motif d'empreinte, pour le controle Z (HYP fiches)
HEIGHTS=[('WROOM-1U',3.3),('SM06B',4.4),('SM04B',4.3),('SM03B',4.3),('SM02B',4.3),('S2B-PH',6.2),('USB_C',3.3),('FH12-24',2.0),('FFC_6P',2.0),('AXE524127',1.0),
 ('TS-1187A',1.5),('7343-20',2.0),('3216-18',1.8),('SWPA6045',4.5),('D_SMB',2.4),('1210',2.0),('0805',1.25),('0603',0.9),('0402',0.55),('SOT-23',1.2),('SOT-363',1.0),('TSSOP',1.2),
 ('QFN',1.0),('VQFN',1.0),('VSON',1.0),('DFN',0.8),('LGA-5',0.98),('WS2812B',1.6),('MountingHole',0),('NPTH',0)]
def height(fpname):
    for k,h in HEIGHTS:
        if k in fpname: return h
    return 1.0
class DBoard(Board):
    def __init__(s,P,name,layers,thick,dxf):
        Board.__init__(s,P,name,layers,thick)
        s.doc=ezdxf.readfile(DXF+dxf); s.msp=s.doc.modelspace()
        s.ko={'F':[],'B':[]}; s.R=99
        s.outline=None; s._load_outline()
    def E(s,layer): return [e for e in s.msp if e.dxf.layer==layer]
    def _seg(s,p,q,layer=pcbnew.Edge_Cuts,w=0.1):
        if abs(p[0]-q[0])<1e-3 and abs(p[1]-q[1])<1e-3: return
        l=pcbnew.PCB_SHAPE(s.b); l.SetShape(pcbnew.SHAPE_T_SEGMENT); l.SetStart(V(p[0],-p[1])); l.SetEnd(V(q[0],-q[1])); l.SetLayer(layer); l.SetWidth(mm(w)); s.b.Add(l)
    def _circ(s,c,r,layer=pcbnew.Edge_Cuts,w=0.1):
        d=pcbnew.PCB_SHAPE(s.b); d.SetShape(pcbnew.SHAPE_T_CIRCLE); d.SetCenter(V(c[0],-c[1])); d.SetEnd(V(c[0]+r,-c[1])); d.SetLayer(layer); d.SetWidth(mm(w)); s.b.Add(d)
    def _load_outline(s):
        polys=[]
        for e in s.E('BOARD_OUTLINE'):
            if e.dxftype()=='CIRCLE':
                c=e.dxf.center; r=e.dxf.radius; s._circ(c,r); polys.append(Point(c[0],-c[1]).buffer(r,256))
            elif e.dxftype()=='LWPOLYLINE':
                pts=[(p[0],p[1]) for p in e.get_points()]
                for i in range(len(pts)): s._seg(pts[i],pts[(i+1)%len(pts)])
                polys.append(Polygon([(x,-y) for x,y in pts]))
        # anneau : plus grand moins les autres
        polys.sort(key=lambda p:-p.area)
        o=polys[0]
        for p in polys[1:]:
            if o.contains(p): o=o.difference(p)
        s.outline=o
    def holes_from_dxf(s,ko_rule=True):
        for e in s.E('HOLES'):
            c=e.dxf.center; r=e.dxf.radius; s.npth(c[0],-c[1],2*r)
    def npth(s,x,y,d):
        fp=pcbnew.FOOTPRINT(s.b); s._h=getattr(s,'_h',0)+1
        fp.SetReference(f'H{s._h}'); fp.SetValue(f'NPTH {d:.1f}'); fp.SetFPID(pcbnew.LIB_ID('orbe',f'NPTH_{d:.1f}'))
        pad=pcbnew.PAD(fp); pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        pad.SetSize(V(d,d)); pad.SetDrillSize(V(d,d)); pad.SetLayerSet(pad.UnplatedHoleMask()); pad.SetNumber('')
        fp.Add(pad); fp.SetPosition(V(x,y))
        fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
        fp.SetAttributes(pcbnew.FP_BOARD_ONLY|pcbnew.FP_EXCLUDE_FROM_BOM|pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        s.b.Add(fp)
        for sd in 'FB': s.ko[sd].append(Point(x,y).buffer(d/2+0.3))
    def keepouts_from_dxf(s,rules):
        # rules: fonction(entity)->(sides, no_copper, name) ou None
        for e in s.E('KEEPOUT_ALL'):
            if e.dxftype()=='CIRCLE':
                c=e.dxf.center; r=e.dxf.radius; g=Point(c[0],-c[1]).buffer(r,64)
            elif e.dxftype()=='LWPOLYLINE':
                g=Polygon([(p[0],-p[1]) for p in e.get_points()])
            else: continue
            rr=rules(e,g)
            if not rr: continue
            sides,no_cu,name=rr[:3]; nofp=rr[3] if len(rr)>3 else True
            for sd in sides: s.ko[sd].append(g)
            lay=[]
            for sd in sides: lay.append(pcbnew.F_Cu if sd=='F' else pcbnew.B_Cu)
            if no_cu and s.b.GetCopperLayerCount()>2: lay+=[pcbnew.In1_Cu,pcbnew.In2_Cu]
            s.rule(g,lay,no_fp=nofp,no_cu=no_cu,name=name)
    def rule(s,g,layers,no_fp=True,no_cu=False,name='KO'):
        z=pcbnew.ZONE(s.b); z.SetIsRuleArea(True)
        ls=pcbnew.LSET()
        for l in layers: ls.AddLayer(l)
        z.SetLayerSet(ls)
        z.SetDoNotAllowTracks(no_cu); z.SetDoNotAllowVias(no_cu); z.SetDoNotAllowCopperPour(no_cu); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(no_fp)
        z.SetZoneName(name)
        ol=z.Outline(); ol.NewOutline()
        for (x,y) in list(g.exterior.coords)[:-1]: ol.Append(mm(float(x)),mm(float(y)))
        s.b.Add(z)
    def zones_doc(s):
        for lay,kl in (('ZONE_F',pcbnew.Dwgs_User),('ZONE_B',pcbnew.Cmts_User)):
            for e in s.E(lay):
                pts=[(p[0],p[1]) for p in e.get_points()]
                for i in range(len(pts)): s._seg(pts[i],pts[(i+1)%len(pts)],kl,0.08)
        for e in s.E('TEXT'):
            t=e.dxf.text; ins=e.dxf.insert
            tx=pcbnew.PCB_TEXT(s.b); tx.SetText(t); tx.SetPosition(V(ins[0],-ins[1])); tx.SetLayer(pcbnew.Cmts_User)
            tx.SetTextSize(V(0.6,0.6)); tx.SetTextThickness(mm(0.08)); tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT); s.b.Add(tx)
    def finalize_geom(s,margin=0.35):
        s.allowed={}
        inner=s.outline.buffer(-margin)
        for sd in 'FB':
            a=inner.difference(unary_union(s.ko[sd])) if s.ko[sd] else inner
            s.allowed[sd]=prep(a)
    def ok(s,b,sd):
        return s.allowed[sd].contains(sbox(*b))
    def put(s,ref,x,y,rot=0,side='F',check=True):
        fp,part=s.fps[ref]
        s._flip_to(fp,side); fp.SetOrientationDegrees(rot); fp.SetPosition(V(x,y))
        b=s.bbox(fp); s.boxes.append((b,side,ref)); fp._side=side
        if check:
            if not s.ok(b,side): print('WARN hors zone',ref,[round(v,2) for v in b])
            for (bb,sd,r) in s.boxes[:-1]:
                if sd==side and r!=ref and b[2]>bb[0] and b[0]<bb[2] and b[3]>bb[1] and b[1]<bb[3]: print('WARN chevauchement',ref,r)
        return b
    def autoplace(s,ref,tx,ty,side,allow_other=False,maxr=40,step=0.3):
        fp,part=s.fps[ref]
        zF=getattr(s,'zF',99)
        if side=='F' and height(str(fp.GetFPID().GetLibItemName()))>zF: side='B'; allow_other=False
        sides=[side]+([('F' if side=='B' else 'B')] if allow_other else [])
        for sd in sides:
            s._flip_to(fp,sd); rel={}
            for rot in (0,90):
                fp.SetOrientationDegrees(rot); fp.SetPosition(V(0,0)); rel[rot]=s.bbox(fp)
            rad=0.0
            while rad<maxr:
                n=max(1,int(2*math.pi*rad/step))
                for k in range(n):
                    a=2*math.pi*k/n
                    x=round((tx+rad*math.cos(a))/0.05)*0.05; y=round((ty+rad*math.sin(a))/0.05)*0.05
                    for rot in (0,90):
                        r_=rel[rot]; bx=(r_[0]+x,r_[1]+y,r_[2]+x,r_[3]+y)
                        if s.free(bx,sd) and s.ok(bx,sd):
                            fp.SetOrientationDegrees(rot); fp.SetPosition(V(x,y))
                            s.boxes.append((bx,sd,ref)); fp._side=sd; return True
                rad+=step
        print('ECHEC placement',ref); return False
    def gnd_zone(s,layer,name):
        z=pcbnew.ZONE(s.b); z.SetLayer(layer); z.SetNet(s.net('GND'))
        g=s.outline.buffer(-0.3)
        ol=z.Outline(); ol.NewOutline()
        for (x,y) in list(g.exterior.coords)[:-1]: ol.Append(mm(float(x)),mm(float(y)))
        for h in g.interiors:
            ol.NewHole()
            for (x,y) in list(h.coords)[:-1]: ol.Append(mm(float(x)),mm(float(y)))
        z.SetLocalClearance(mm(0.3)); z.SetMinThickness(mm(0.2)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_NEVER)
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); z.SetZoneName(name); s.b.Add(z)
    def ref_silk(s):
        for ref,(fp,p) in s.fps.items():
            t=fp.Reference(); t.SetVisible(True); t.SetTextSize(V(0.6,0.6)); t.SetTextThickness(mm(0.1))
    def zcheck(s,zmax):
        # zmax: {'F':h,'B':h} ; zones locales via fonction optionnelle
        out=[]
        for ref,(fp,p) in s.fps.items():
            h=height(str(fp.GetFPID().GetLibItemName())); sd=getattr(fp,'_side','F')
            if h>zmax[sd](fp): out.append((ref,str(fp.GetFPID().GetLibItemName()),sd,h,zmax[sd](fp)))
        return out
