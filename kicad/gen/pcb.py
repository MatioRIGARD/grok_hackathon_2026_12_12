
import sys, math, pickle, os
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
from sx import parse, find, find1
K='/workspace/projects/orbe/kicad'
FPDIR='/usr/share/kicad/footprints'
mm=pcbnew.FromMM
def V(x,y): return pcbnew.VECTOR2I(mm(float(x)),mm(float(y)))

def load_netlist(name):
    t=parse(open(f'{K}/exports/netlist_{name}.net').read())[0]
    pin2net={}
    for n_ in find(find1(t,'nets'),'net'):
        nm=str(find1(n_,'name')[1])
        for x in find(n_,'node'): pin2net[(str(find1(x,'ref')[1]),str(find1(x,'pin')[1]))]=nm
    return pin2net

def load_fp(fpid):
    lib,name=fpid.split(':',1)
    path=f'{K}/lib/orbe.pretty' if lib=='orbe' else f'{FPDIR}/{lib}.pretty'
    fp=pcbnew.FootprintLoad(path,name)
    if fp is None: raise RuntimeError('fp introuvable '+fpid)
    fp.SetFPID(pcbnew.LIB_ID(lib,name))
    return fp

class Board:
    def __init__(s, P, name, layers, thick):
        s.P=P; s.name=name
        s.b=pcbnew.BOARD()
        s.b.SetCopperLayerCount(layers)
        ds=s.b.GetDesignSettings(); ds.SetBoardThickness(mm(thick))
        s.pin2net=load_netlist(name)
        s.nets={}
        s.fps={}; s.boxes=[]; s.keepouts=[]; s.R=None
    def net(s,name):
        if name not in s.nets:
            ni=pcbnew.NETINFO_ITEM(s.b,name); s.b.Add(ni); s.nets[name]=ni
        return s.nets[name]
    def outline_circle(s,r,notch=None):
        s.R=r
        if not notch:
            c=pcbnew.PCB_SHAPE(s.b); c.SetShape(pcbnew.SHAPE_T_CIRCLE); c.SetCenter(V(0,0)); c.SetEnd(V(r,0)); c.SetLayer(pcbnew.Edge_Cuts); c.SetWidth(mm(0.1)); s.b.Add(c)
        else:
            x0,x1,yb=notch  # notch from x0..x1, from circle top down to yb
            ya0=-math.sqrt(r*r-x0*x0); ya1=-math.sqrt(r*r-x1*x1)
            # arc from (x1,ya1) clockwise around to (x0,ya0)
            a=pcbnew.PCB_SHAPE(s.b); a.SetShape(pcbnew.SHAPE_T_ARC)
            a.SetArcGeometry(V(x1,ya1),V(0,r),V(x0,ya0)); a.SetLayer(pcbnew.Edge_Cuts); a.SetWidth(mm(0.1)); s.b.Add(a)
            for (p,q) in [((x0,ya0),(x0,yb)),((x0,yb),(x1,yb)),((x1,yb),(x1,ya1))]:
                l=pcbnew.PCB_SHAPE(s.b); l.SetShape(pcbnew.SHAPE_T_SEGMENT); l.SetStart(V(*p)); l.SetEnd(V(*q)); l.SetLayer(pcbnew.Edge_Cuts); l.SetWidth(mm(0.1)); s.b.Add(l)
            s.notch=notch
    def inside(s,x1,y1,x2,y2,margin=0.4):
        for (x,y) in [(x1,y1),(x1,y2),(x2,y1),(x2,y2)]:
            if math.hypot(x,y)>s.R-margin: return False
        n=getattr(s,'notch',None)
        if n and x2>n[0]-0.3 and x1<n[1]+0.3 and y1<n[2]+0.3: return False
        for k in s.keepouts:
            if k[0]=='circle':
                cx,cy,rr=k[1:]
                nx=min(max(cx,x1),x2); ny=min(max(cy,y1),y2)
                if math.hypot(nx-cx,ny-cy)<rr: return False
            else:
                kx1,ky1,kx2,ky2=k[1:]
                if x2>kx1 and x1<kx2 and y2>ky1 and y1<ky2: return False
        return True
    def bbox(s,fp):
        try:
            fp.BuildCourtyardCaches()
            lay=pcbnew.B_CrtYd if fp.IsFlipped() else pcbnew.F_CrtYd
            bb=fp.GetCourtyard(lay).BBox()
            if bb.GetWidth()<=0: raise Exception()
        except Exception:
            bb=fp.GetBoundingBox(False)
        return (pcbnew.ToMM(bb.GetLeft()),pcbnew.ToMM(bb.GetTop()),pcbnew.ToMM(bb.GetRight()),pcbnew.ToMM(bb.GetBottom()))
    def free(s,box,side,ign=None):
        for (b,sd,r) in s.boxes:
            if sd!=side or r==ign: continue
            if box[2]+0.15>b[0] and box[0]-0.15<b[2] and box[3]+0.15>b[1] and box[1]-0.15<b[3]: return False
        return True
    def make(s,part):
        fp=load_fp(part.fp)
        fp.SetReference(part.ref); fp.SetValue(part.value)
        fp.SetPath(pcbnew.KIID_PATH(f'/{part.sheet.sheet_uuid}/{part.uuid}'))
        try: fp.SetSheetname(part.sheet.name); fp.SetSheetfile(part.sheet.name+'.kicad_sch')
        except Exception: pass
        if part.dnp:
            try: fp.SetDNP(True)
            except Exception: pass
        for f,v in part.fields.items():
            pass
        for pad in fp.Pads():
            n=s.pin2net.get((part.ref,pad.GetNumber()))
            if n: pad.SetNet(s.net(n))
        for t in [fp.Reference()]:
            t.SetTextSize(V(0.5,0.5)); t.SetTextThickness(mm(0.08))
        fp.Value().SetVisible(False)
        s.b.Add(fp); s.fps[part.ref]=(fp,part)
        return fp
    def put(s,ref,x,y,rot=0,side='F',check=True):
        fp,part=s.fps[ref]
        fp.SetOrientationDegrees(rot)
        if side=='B' and not fp.IsFlipped(): fp.Flip(fp.GetPosition(),pcbnew.FLIP_DIRECTION_LEFT_RIGHT) if hasattr(pcbnew,'FLIP_DIRECTION_LEFT_RIGHT') else fp.Flip(fp.GetPosition(),False)
        fp.SetPosition(V(x,y))
        box=s.bbox(fp)
        s.boxes.append((box,side,ref)); fp._side=side
        if check and not s.inside(*box,margin=0.2): print('WARN hors zone',ref,box)
        return box
    def _flip_to(s,fp,sd):
        if (sd=='B')!=fp.IsFlipped(): fp.Flip(fp.GetPosition(),pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    def autoplace(s,ref,tx,ty,side,allow_other=False,maxr=18):
        fp,part=s.fps[ref]
        for sd in ([side,('F' if side=='B' else 'B')] if allow_other else [side]):
            s._flip_to(fp,sd)
            rel={}
            for rot in (0,90):
                fp.SetOrientationDegrees(rot); fp.SetPosition(V(0,0)); rel[rot]=s.bbox(fp)
            step=0.3; best=None; rad=0.0
            while rad<maxr and not best:
                n=max(1,int(2*math.pi*rad/step))
                for k in range(n):
                    a=2*math.pi*k/n
                    x=round((tx+rad*math.cos(a))/0.05)*0.05; y=round((ty+rad*math.sin(a))/0.05)*0.05
                    for rot in (0,90):
                        r_=rel[rot]; box=(r_[0]+x,r_[1]+y,r_[2]+x,r_[3]+y)
                        if s.free(box,sd) and s.inside(*box):
                            best=(box,rot,x,y); break
                    if best: break
                rad+=step
            if best:
                fp.SetOrientationDegrees(best[1]); fp.SetPosition(V(best[2],best[3]))
                s.boxes.append((best[0],sd,ref)); fp._side=sd; return True
        print('ECHEC placement',ref); return False
    def pad_pos(s,ref,net):
        fp,_=s.fps[ref]
        for pad in fp.Pads():
            if pad.GetNetname()==net or pad.GetNetname().split('/')[-1]==net:
                p=pad.GetPosition(); return pcbnew.ToMM(p.x),pcbnew.ToMM(p.y)
        return None
    def place_satellites(s, big_refs, f_ok):
        # each remaining part: target = pad of a big part sharing a signal net (else rail net)
        placed=set(r for (_,_,r) in s.boxes)
        rest=[r for r in s.fps if r not in placed]
        def netsof(ref):
            fp,_=s.fps[ref]; return [p.GetNetname() for p in fp.Pads() if p.GetNetname()]
        order=sorted(rest,key=lambda r:(0 if any('GND' not in n for n in netsof(r)) else 1))
        for ref in order:
            fp,part=s.fps[ref]
            nets=[n for n in netsof(ref) if not n.endswith('GND')]
            target=None; side='F'
            for n in nets:
                for br in big_refs:
                    if br==ref or br not in placed: continue
                    if s.fps[br][1].sheet is not part.sheet and not n.startswith('/'): pass
                    pp=s.pad_pos(br,n)
                    if pp and (s.fps[br][1].sheet is part.sheet or target is None):
                        target=pp; side=s.fps[br][0]._side
                        if s.fps[br][1].sheet is part.sheet: break
                if target: break
            if not target: target=(0,0)
            ok=s.autoplace(ref,target[0],target[1],side,allow_other=f_ok(part))
            placed.add(ref)
    def hole(s,x,y):
        fp=load_fp('MountingHole:MountingHole_2.2mm_M2_Pad')
        s._h=getattr(s,'_h',0)+1
        fp.SetReference(f'H{s._h}'); fp.SetValue('M2'); fp.SetPosition(V(x,y))
        fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
        fp.SetAttributes(fp.GetAttributes()|pcbnew.FP_BOARD_ONLY|pcbnew.FP_EXCLUDE_FROM_BOM|pcbnew.FP_EXCLUDE_FROM_POS_FILES)
        for pad in fp.Pads(): pad.SetNet(s.net('GND'))
        s.b.Add(fp); box=s.bbox(fp); s.boxes.append((box,'F','H')); s.boxes.append((box,'B','H'))
    def zone(s,layer,net,r,keep=None,name=''):
        z=pcbnew.ZONE(s.b); z.SetLayer(layer); z.SetNet(s.net(net))
        ol=z.Outline(); ol.NewOutline()
        for k in range(72):
            a=2*math.pi*k/72; ol.Append(mm((r)*math.cos(a)),mm((r)*math.sin(a)))
        z.SetLocalClearance(mm(0.25)); z.SetMinThickness(mm(0.2)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_NEVER)
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); z.SetZoneName(name or f'{net}_{layer}')
        s.b.Add(z); return z
    def rule_area(s,poly,no_fp=True,no_copper=True,layers=None,name='keepout'):
        z=pcbnew.ZONE(s.b); z.SetIsRuleArea(True)
        ls=pcbnew.LSET();
        for l in (layers or [pcbnew.F_Cu,pcbnew.B_Cu]+([pcbnew.In1_Cu,pcbnew.In2_Cu] if s.b.GetCopperLayerCount()>2 else [])): ls.AddLayer(l)
        z.SetLayerSet(ls)
        z.SetDoNotAllowTracks(no_copper); z.SetDoNotAllowVias(no_copper); z.SetDoNotAllowCopperPour(no_copper); z.SetDoNotAllowPads(no_copper); z.SetDoNotAllowFootprints(no_fp)
        z.SetZoneName(name)
        ol=z.Outline(); ol.NewOutline()
        for (x,y) in poly: ol.Append(mm(float(x)),mm(float(y)))
        s.b.Add(z)
    def text(s,t,x,y,size,layer,mirror=False,bold=True):
        tx=pcbnew.PCB_TEXT(s.b); tx.SetText(t); tx.SetPosition(V(x,y)); tx.SetLayer(layer)
        tx.SetTextSize(V(size,size)); tx.SetTextThickness(mm(size*0.15)); tx.SetBold(bold)
        if mirror: tx.SetMirrored(True)
        s.b.Add(tx)
    def drawing(s,shape,layer,**k):
        d=pcbnew.PCB_SHAPE(s.b); d.SetLayer(layer); d.SetWidth(mm(k.get('w',0.12)))
        if shape=='circle': d.SetShape(pcbnew.SHAPE_T_CIRCLE); d.SetCenter(V(k['cx'],k['cy'])); d.SetEnd(V(k['cx']+k['r'],k['cy']))
        if shape=='rect': d.SetShape(pcbnew.SHAPE_T_RECT); d.SetStart(V(k['x1'],k['y1'])); d.SetEnd(V(k['x2'],k['y2']))
        s.b.Add(d)
    def finish(s,path):
        s.b.BuildListOfNets()
        s.b.SetFileName(path)
        pcbnew.SaveBoard(path,s.b)
        b2=pcbnew.LoadBoard(path)
        b2.BuildConnectivity()
        f=pcbnew.ZONE_FILLER(b2); f.Fill(b2.Zones())
        pcbnew.SaveBoard(path,b2)
