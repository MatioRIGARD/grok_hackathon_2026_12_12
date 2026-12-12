
import sys, json, subprocess, os, math
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
import pcbnew
K='/workspace/projects/orbe/kicad'
name=sys.argv[1]; d=sys.argv[2] if len(sys.argv)>2 else name
pcb=f'{K}/{d}/orbe_{name}.kicad_pcb'; pro=pcb.replace('.kicad_pcb','.kicad_pro')
CFG={
 'head':dict(remove=['GND_In2'],readd=[('In2','GND_In2')],pw=0.4,pw2=0.4),
 'base':dict(remove=['GND_B'],readd=[('B','GND_B'),('F','GND_F')],pw=0.6,pw2=0.8),
}.get(name,dict(remove=['GND_F','GND_B'],readd=[('B','GND_B'),('F','GND_F')],pw=0.4,pw2=0.4))
def cls(n,w,clr=0.15,dpw=0.2,dpg=0.15):
    return {"bus_width":12,"clearance":clr,"diff_pair_gap":dpg,"diff_pair_via_gap":0.25,"diff_pair_width":dpw,"line_style":0,"microvia_diameter":0.3,"microvia_drill":0.1,"name":n,"pcb_color":"rgba(0, 0, 0, 0.000)","priority":(2147483647 if n=='Default' else len(n)),"schematic_color":"rgba(0, 0, 0, 0.000)","track_width":w,"via_diameter":0.5,"via_drill":0.25,"wire_width":6}
j=json.load(open(pro))
j['net_settings']['classes']=[cls('Default',0.15),cls('PWR',CFG['pw']),cls('PWRH',CFG['pw2']),cls('USB',0.2)]
pats=[('PWRH',p) for p in ['VMOT','VBUS','VBAT','/motor/BST_SW','*BST_SW','VSYS']]+[('PWR',p) for p in ['VSYS*','3V3*','*VSYS*','TMC_5V','HP*','SPK*','MOT_*','*/BB_L*','AVDD*','DVDD*']]+[('USB',p) for p in ['USB_D*','*USB_D*']]
j['net_settings']['netclass_patterns']=[{"netclass":c,"pattern":p} for c,p in pats]
json.dump(j,open(pro,'w'),indent=2)
import re, shutil
def strip_tracks(txt):
    out=[];i=0;n=len(txt)
    pat=re.compile(r'\n\t\((segment|via|arc)[\s\n]')
    while True:
        m=pat.search(txt,i)
        if not m: out.append(txt[i:]); break
        out.append(txt[i:m.start()+1]); k=m.start()+2; dep=0
        for k in range(m.start()+2,n):
            if txt[k]=='(': dep+=1
            elif txt[k]==')':
                dep-=1
                if dep==0: break
        i=k+1
    return ''.join(out)
clean=pcb.replace('.kicad_pcb','_clean.kicad_pcb')
open(clean,'w').write(strip_tracks(open(pcb).read())); shutil.copy(pro,clean.replace('.kicad_pcb','.kicad_pro'))
b=pcbnew.LoadBoard(clean)
dsn=f'/tmp/{name}.dsn'; ses=f'/tmp/{name}.ses'
if os.environ.get('MODE')=='prep':
    rm=[z for z in b.Zones() if z.GetZoneName() in CFG['remove'] or (z.GetIsRuleArea() and not z.GetDoNotAllowTracks())]
    for z in rm: b.Remove(z)
    print('dsn',pcbnew.ExportSpecctraDSN(b,dsn))
    from shapely.geometry import Polygon
    import ezdxf
    from shapely.geometry import Point
    DX={'head':'head-board-outline-keepout','base':'base-board-outline-keepout','micring':'mics-board-outline-keepout','hall':'hall-board-outline','ledring':'led-ring-outline'}[name]
    polys=[]
    for e in ezdxf.readfile('/workspace/projects/orbe/cad/board/grokball-'+DX+'.dxf').modelspace():
        if e.dxf.layer!='BOARD_OUTLINE': continue
        if e.dxftype()=='CIRCLE': polys.append(Point(float(e.dxf.center[0]),-float(e.dxf.center[1])).buffer(float(e.dxf.radius),256))
        else: polys.append(Polygon([(float(p[0]),-float(p[1])) for p in e.get_points()]))
    polys.sort(key=lambda p:-p.area); poly=polys[0]
    for p in polys[1:]: poly=poly.difference(p)
    g=poly.buffer(-0.4)
    if g.geom_type!='Polygon': g=max(g.geoms,key=lambda x:x.area)
    def dsn_pts(c): return '  '.join(f'{x*1000:.1f} {-y*1000:.1f}' for x,y in list(c)[:-1])
    t=open(dsn).read(); i=t.index('(boundary'); dep=0
    for k in range(i,len(t)):
        if t[k]=='(': dep+=1
        elif t[k]==')':
            dep-=1
            if dep==0: break
    nb='(boundary (path pcb 0  '+dsn_pts(g.exterior.coords)+'))'
    lays=[l for l in ['F.Cu','In1.Cu','In2.Cu','B.Cu'] if ('(layer '+l) in t]
    for h in g.interiors:
        for l in lays: nb+='\n    (keepout "" (polygon '+l+' 0  '+dsn_pts(h.coords)+'))\n    (via_keepout "" (polygon '+l+' 0  '+dsn_pts(h.coords)+'))'
    t=t[:i]+nb+t[k+1:]
    open(dsn,'w').write(t)
if os.environ.get('MODE')=='prep': sys.exit(0)
if not os.path.exists(ses): sys.exit('pas de SES')
print('ses',pcbnew.ImportSpecctraSES(b,ses))
# re-add GND zones
import pickle
from shapely.geometry import Polygon
L={'F':pcbnew.F_Cu,'B':pcbnew.B_Cu,'In1':pcbnew.In1_Cu,'In2':pcbnew.In2_Cu}
ref=[z for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname()=='GND']
src=ref[0] if ref else None
for lay,nm in CFG['readd']:
    if any(z.GetZoneName()==nm for z in b.Zones()): continue
    if src is None: break
    z=src.Duplicate(); z.SetLayer(L[lay]); z.SetZoneName(nm); b.Add(z)
gnd=b.FindNet('GND')
for z in b.Zones():
    if not z.GetIsRuleArea(): z.SetMinThickness(pcbnew.FromMM(0.2)); z.SetLocalClearance(pcbnew.FromMM(0.2)); z.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.3)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if name in ('micring','hall','ledring') else pcbnew.ZONE_CONNECTION_THERMAL)
b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard(pcb,b)
print('tracks',b.GetTracks().size() if hasattr(b.GetTracks(),'size') else 0)
