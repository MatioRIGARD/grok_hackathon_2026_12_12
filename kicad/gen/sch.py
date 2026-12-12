
import uuid, math, copy, os
from sx import *
from libsym import get_symbol, pins_of
from customlib import CUSTOM, power_symbol
ISR='$'+'{INTERSHEET_REFS}'
def U(): return str(uuid.uuid4())
G=1.27
def snap(v): return round(v/G)*G

class Part:
    def __init__(s, sheet, lib, sym, ref, value, nets, fp=None, mpn='', dnp=False, near=None, fields=None, side=None, h=None):
        s.sheet=sheet; s.lib=lib; s.sym=sym; s.prefix=ref; s.ref=None; s.value=value; s.nets=dict(nets)
        s.fp=fp; s.mpn=mpn; s.dnp=dnp; s.near=near; s.fields=fields or {}; s.side=side; s.h=h
        s.node = CUSTOM[sym] if lib=='orbe' else get_symbol(lib, sym)
        s.pins = pins_of(s.node)
        if not s.fp:
            f=[p for p in find(s.node,'property') if p[1]=='Footprint'][0][2]
            s.fp=str(f)
    @property
    def lib_id(s): return f'{s.lib}:{s.sym}'

class Sheet:
    def __init__(s, proj, name, title):
        s.proj=proj; s.name=name; s.title=title; s.parts=[]; s.notes=[]; s.uuid=U(); s.sheet_uuid=U()
    def add(s,*a,**k):
        p=Part(s,*a,**k); s.parts.append(p); s.proj.parts.append(p); return p
    def note(s, text): s.notes.append(text)

class Project:
    def __init__(s, name, title, power_nets):
        s.name=name; s.title=title; s.sheets=[]; s.parts=[]; s.power=set(power_nets)|{'GND'}; s.root_uuid=U(); s.readme=''
    def sheet(s,name,title):
        sh=Sheet(s,name,title); s.sheets.append(sh); return sh
    def annotate(s):
        cnt={}
        for p in s.parts:
            if p.ref: continue
            cnt[p.prefix]=cnt.get(p.prefix,0)+1; p.ref=f'{p.prefix}{cnt[p.prefix]}'
    def netmap(s):
        nets={}
        for p in s.parts:
            for num,n in p.nets.items():
                if n is None: continue
                nets.setdefault(n,[]).append((p.ref,num))
        return nets
    def check(s):
        errs=[]
        for p in s.parts:
            nums={pp['num'] for pp in p.pins}
            for num in p.nets:
                if num not in nums: errs.append(f'{p.ref} {p.sym}: pin {num} inexistant')
            for pp in p.pins:
                if pp['num'] not in p.nets and pp['type']!='no_connect':
                    same=[q for q in p.pins if q['num'] in p.nets and q['x']==pp['x'] and q['y']==pp['y']]
                    if same: p.nets[pp['num']]=p.nets[same[0]['num']]
                    else: errs.append(f'{p.ref} {p.sym}: pin {pp["num"]} {pp["name"]} non affecte')
        for n,l in s.netmap().items():
            if len(l)<2 and n not in s.power: errs.append(f'net {n} a une seule connexion {l}')
        return errs

def eff(just=None, hide=False, size=1.27):
    e=['effects',['font',['size',fmt(size),fmt(size)]]]
    if just: e.append(['justify']+just.split())
    if hide: e.append(['hide','yes'])
    return e

def pin_abs(part, pin, X, Y): return X+pin['x'], Y-pin['y']
def out_dir(pin): return (pin['a']+180)%360
def label_len(t): return len(t)*1.05+2.5

class SheetWriter:
    def __init__(s, sheet, global_nets):
        s.sh=sheet; s.items=[]; s.gn=global_nets; s.libs={}
    def libsym(s, key, node):
        if key not in s.libs:
            n=copy.deepcopy(node); n[1]=Q(key); s.libs[key]=n
    def _inst(s, ref):
        p=s.sh.proj
        return ['instances',['project',Q(p.name),['path',Q(f'/{p.root_uuid}/{s.sh.sheet_uuid}'),['reference',Q(ref)],['unit','1']]]]
    def power(s, net, x, y, rot=0):
        key='power:GND' if net=='GND' else 'orbe:'+net
        node=get_symbol('power','GND') if net=='GND' else power_symbol(net)
        s.libsym(key,node)
        p=s.sh.proj; p._pwr=getattr(p,'_pwr',0)+1
        ref=f'#PWR0{p._pwr:03d}'
        vy = y+5.08 if net=='GND' else y-3.81
        if rot==180: vy = y-5.08 if net=='GND' else y+3.81
        s.items.append(['symbol',['lib_id',Q(key)],['at',fmt(x),fmt(y),str(rot)],['unit','1'],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],['dnp','no'],['uuid',Q(U())],
            ['property',Q('Reference'),Q(ref),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['property',Q('Value'),Q(net),['at',fmt(x),fmt(vy),'0'],eff()],
            ['property',Q('Footprint'),Q(''),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['property',Q('Datasheet'),Q(''),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['pin',Q('1'),['uuid',Q(U())]], s._inst(ref)])
    def pwrflag(s, x, y):
        key='power:PWR_FLAG'; s.libsym(key,get_symbol('power','PWR_FLAG'))
        p=s.sh.proj; p._flg=getattr(p,'_flg',0)+1; ref=f'#FLG0{p._flg:03d}'
        s.items.append(['symbol',['lib_id',Q(key)],['at',fmt(x),fmt(y),'0'],['unit','1'],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],['dnp','no'],['uuid',Q(U())],
            ['property',Q('Reference'),Q(ref),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['property',Q('Value'),Q('PWR_FLAG'),['at',fmt(x),fmt(y-3.81),'0'],eff()],
            ['property',Q('Footprint'),Q(''),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['property',Q('Datasheet'),Q(''),['at',fmt(x),fmt(y),'0'],eff(hide=True)],
            ['pin',Q('1'),['uuid',Q(U())]], s._inst(ref)])
    def wire(s,x1,y1,x2,y2):
        s.items.append(['wire',['pts',['xy',fmt(x1),fmt(y1)],['xy',fmt(x2),fmt(y2)]],['stroke',['width','0'],['type','default']],['uuid',Q(U())]])
    def label(s, net, x, y, d):
        just={0:'left bottom',90:'left bottom',180:'right bottom',270:'right bottom'}[d]
        if net in s.gn:
            gj={0:'left',90:'left',180:'right',270:'right'}[d]
            s.items.append(['global_label',Q(net),['shape','bidirectional'],['at',fmt(x),fmt(y),str(d)],['fields_autoplaced','yes'],eff(gj),['uuid',Q(U())],
               ['property',Q('Intersheetrefs'),Q(ISR),['at',fmt(x),fmt(y),'0'],eff(hide=True)]])
        else:
            s.items.append(['label',Q(net),['at',fmt(x),fmt(y),str(d)],['fields_autoplaced','yes'],eff(just),['uuid',Q(U())]])
    def nc(s,x,y): s.items.append(['no_connect',['at',fmt(x),fmt(y)],['uuid',Q(U())]])
    def text(s,t,x,y,size=1.27):
        s.items.append(['text',Q(t),['exclude_from_sim','no'],['at',fmt(x),fmt(y),'0'],eff('left top',size=size),['uuid',Q(U())]])
    def place(s, part, X, Y):
        pr=s.sh.proj
        s.libsym(part.lib_id, part.node)
        xs=[pp['x'] for pp in part.pins] or [0]; ys=[pp['y'] for pp in part.pins] or [0]
        twopin = len(part.pins)==2 and part.lib=='Device'
        if twopin and part.pins[0]['x']==0:
            rx,ry,vx,vy,j=X+2.54,Y-1.27,X+2.54,Y+1.27,'left'
        elif twopin:
            rx,ry,vx,vy,j=X,Y-3.81,X,Y+3.81,None
        else:
            rx,ry,vx,vy,j=X+min(xs)+2.54,Y-max(ys)-3.81,X+min(xs)+2.54,Y-min(ys)+3.81,'left'
        props=[['property',Q('Reference'),Q(part.ref),['at',fmt(rx),fmt(ry),'0'],eff(j)],
               ['property',Q('Value'),Q(part.value),['at',fmt(vx),fmt(vy),'0'],eff(j)],
               ['property',Q('Footprint'),Q(part.fp),['at',fmt(X),fmt(Y),'0'],eff(hide=True)],
               ['property',Q('Datasheet'),Q(''),['at',fmt(X),fmt(Y),'0'],eff(hide=True)],
               ['property',Q('Description'),Q(''),['at',fmt(X),fmt(Y),'0'],eff(hide=True)]]
        f=dict(part.fields)
        if part.mpn: f['MPN']=part.mpn
        for k,v in f.items(): props.append(['property',Q(k),Q(v),['at',fmt(X),fmt(Y),'0'],eff(hide=True)])
        part.uuid=U()
        node=['symbol',['lib_id',Q(part.lib_id)],['at',fmt(X),fmt(Y),'0'],['unit','1'],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],['dnp','yes' if part.dnp else 'no'],['fields_autoplaced','yes'],['uuid',Q(part.uuid)]]+props
        for pp in part.pins: node.append(['pin',Q(pp['num']),['uuid',Q(U())]])
        node.append(s._inst(part.ref))
        s.items.append(node)
        done=set()
        for pp in part.pins:
            x,y=pin_abs(part,pp,X,Y); key=(round(x,3),round(y,3))
            if key in done: continue
            net=part.nets.get(pp['num'])
            if pp['type']=='no_connect' and net is None: continue
            done.add(key)
            d=out_dir(pp)
            if net is None: s.nc(x,y); continue
            if net in pr.power:
                if d in (0,180):
                    x2=x+(2.54 if d==0 else -2.54); s.wire(x,y,x2,y); s.power(net,x2,y,0 if net=='GND' else 0)
                elif d==270: s.power(net,x,y,0 if net=='GND' else 180)
                else: s.power(net,x,y,180 if net=='GND' else 0)
            else:
                s.label(net,x,y,d)

def part_extent(part):
    xs=[pp['x'] for pp in part.pins]; ys=[pp['y'] for pp in part.pins]
    L=R=T=Bt=0
    for pp in part.pins:
        net=part.nets.get(pp['num']); d=out_dir(pp)
        ln = 0 if net is None else (7 if net in part.sheet.proj.power else label_len(net))
        if d==180: L=max(L,ln)
        if d==0: R=max(R,ln)
        if d==90: T=max(T,ln)
        if d==270: Bt=max(Bt,ln)
    twopin = len(part.pins)==2 and part.lib=='Device'
    vert = twopin and part.pins[0]['x']==0
    x1=min(xs)-L; x2=max(xs)+R+(10 if vert else 0)
    y1=-max(ys)-T-(2 if twopin else 6); y2=-min(ys)+Bt+(2 if twopin else 6)
    return x1,y1,x2,y2

PAPERS=[('A4',297,210),('A3',420,297),('A2',594,420),('A1',841,594)]
def layout_sheet(sh):
    groups=[]; idx={}
    for p in sh.parts:
        if p.near and p.near in idx: groups[idx[p.near]].append(p)
        else:
            idx[p.ref]=len(groups); groups.append([p])
    blocks=[]
    for g in groups:
        main=g[0]; x1,y1,x2,y2=part_extent(main)
        w_main=x2-x1; h_main=y2-y1
        rows=[]; cur=[]; cw=0; maxw=max(w_main,70)
        for sp in g[1:]:
            e=part_extent(sp); w=e[2]-e[0]+2.54
            if cur and cw+w>maxw: rows.append(cur); cur=[]; cw=0
            cur.append((sp,e)); cw+=w
        if cur: rows.append(cur)
        rw=max([sum(e[2]-e[0]+2.54 for _,e in r) for r in rows]+[0])
        rh=[max(e[3]-e[1] for _,e in r)+2.54 for r in rows]
        blocks.append(dict(main=(main,(x1,y1,x2,y2)),rows=list(zip(rows,rh)),W=max(w_main,rw)+8,H=h_main+sum(rh)+8))
    for name,PW,PH in PAPERS:
        x=20; y=25; rowh=0; pos=[]
        for b in blocks:
            if x+b['W']>PW-15 and x>20: x=20; y+=rowh; rowh=0
            pos.append((x,y)); x+=b['W']; rowh=max(rowh,b['H'])
        if y+rowh<PH-45: break
    return name,PW,PH,blocks,pos

def write_sheet(sh, global_nets, path):
    w=SheetWriter(sh,global_nets)
    paper,PW,PH,blocks,pos=layout_sheet(sh)
    for b,(bx,by) in zip(blocks,pos):
        main,(x1,y1,x2,y2)=b['main']
        w.place(main,snap(bx-x1+2),snap(by-y1+2))
        cy=by+(y2-y1)+4
        for row,rh in b['rows']:
            cx=bx+2
            for sp,e in row:
                w.place(sp,snap(cx-e[0]),snap(cy-e[1])); cx+=e[2]-e[0]+2.54
            cy+=rh
    w.text(sh.title,15,12,2.5)
    if sh.notes: w.text('\n'.join(sh.notes),15,PH-42,1.27)
    fx=snap(PW-140); fy=snap(PH-32)
    for net in getattr(sh,'flags',[]):
        w.pwrflag(fx,fy); w.wire(fx,fy,fx,fy+3.81)
        w.power(net,fx,fy+3.81,0 if net=='GND' else 180); fx+=12.7
    root=['kicad_sch',['version','20250114'],['generator',Q('eeschema')],['generator_version',Q('9.0')],['uuid',Q(sh.uuid)],['paper',Q(paper)],
          ['title_block',['title',Q(f'{sh.proj.title} - {sh.title}')],['date',Q('2026-12-12')],['rev',Q('A')],['company',Q('orbe (Grokball)')],['comment','1',Q('G3-a, genere par kicad/gen ; HYP = hypothese')]],
          ['lib_symbols']+list(w.libs.values())]+w.items
    open(path,'w').write(dump(root)+'\n')
    return paper

def write_project(proj, outdir):
    os.makedirs(outdir,exist_ok=True)
    proj.annotate()
    errs=proj.check()
    nets=proj.netmap()
    where={}
    for p in proj.parts:
        for n in p.nets.values():
            if n is None or n in proj.power: continue
            where.setdefault(n,set()).add(p.sheet.name)
    gn={n for n,s in where.items() if len(s)>1}
    for net in sorted(proj.power):
        if net not in nets: continue
        drv=any(p.nets.get(pp['num'])==net and pp['type']=='power_out' for p in proj.parts for pp in p.pins)
        if not drv:
            sh=next(p.sheet for p in proj.parts if net in p.nets.values())
            sh.flags=getattr(sh,'flags',[])+[net]
    papers={}
    for sh in proj.sheets:
        papers[sh.name]=write_sheet(sh,gn,f'{outdir}/{sh.name}.kicad_sch')
    items=[]; x=20; y=40
    for i,sh in enumerate(proj.sheets):
        items.append(['sheet',['at',fmt(x),fmt(y)],['size','60','20'],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],['dnp','no'],['fields_autoplaced','yes'],
            ['stroke',['width','0.1524'],['type','solid']],['fill',['color','0','0','0','0.0000']],['uuid',Q(sh.sheet_uuid)],
            ['property',Q('Sheetname'),Q(sh.name),['at',fmt(x),fmt(y-0.7),'0'],eff('left bottom')],
            ['property',Q('Sheetfile'),Q(f'{sh.name}.kicad_sch'),['at',fmt(x),fmt(y+20.6),'0'],eff('left top')],
            ['instances',['project',Q(proj.name),['path',Q(f'/{proj.root_uuid}'),['page',Q(str(i+2))]]]]])
        items.append(['text',Q(sh.title),['exclude_from_sim','no'],['at',fmt(x+2),fmt(y+8),'0'],eff('left top'),['uuid',Q(U())]])
        x+=75
        if x>330: x=20; y+=40
    items.append(['text',Q(proj.readme),['exclude_from_sim','no'],['at','20',fmt(y+40),'0'],eff('left top'),['uuid',Q(U())]])
    root=['kicad_sch',['version','20250114'],['generator',Q('eeschema')],['generator_version',Q('9.0')],['uuid',Q(proj.root_uuid)],['paper',Q('A3')],
          ['title_block',['title',Q(proj.title)],['date',Q('2026-12-12')],['rev',Q('A')],['company',Q('orbe (Grokball)')]],
          ['lib_symbols']]+items+[['sheet_instances',['path',Q('/'),['page',Q('1')]]]]
    open(f'{outdir}/{proj.name}.kicad_sch','w').write(dump(root)+'\n')
    return errs, gn, papers
