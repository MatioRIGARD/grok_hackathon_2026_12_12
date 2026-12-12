
# Custom symbols / footprints for orbe (generated)
import copy
from sx import *
from libsym import get_symbol

def _font(): return ['effects',['font',['size','1.27','1.27']]]
def _prop(name,val,x,y,hide=False):
    eff=['effects',['font',['size','1.27','1.27']]]
    if hide: eff.append(['hide','yes'])
    return ['property',Q(name),Q(val),['at',fmt(x),fmt(y),'0'],eff]

def box_symbol(name, left, right, ref='U', value=None, fp='', desc='', top=None, bottom=None):
    """left/right: list of (num, pinname, type) or None for gap. top/bottom: list too."""
    value=value or name
    nl=len(left); nr=len(right)
    rows=max(nl,nr)
    maxl=max([len(p[1]) for p in left if p]+[1]); maxr=max([len(p[1]) for p in right if p]+[1])
    w=max(10.16, (maxl+maxr)*1.27+5.08)
    nt=len(top or []); nb=len(bottom or [])
    w=max(w,(max(nt,nb)+1)*2.54)
    w=round(w/5.08+0.4999)*5.08
    h=(rows+1)*2.54
    hw=w/2; y0=(rows-1)/2*2.54
    y0=round(y0/1.27)*1.27
    pins=[]
    def pin(num,nm,typ,x,y,a):
        pins.append(['pin',typ,'line',['at',fmt(x),fmt(y),str(a)],['length','2.54'],['name',Q(nm),_font()],['number',Q(num),_font()]])
    for i,p in enumerate(left):
        if p: pin(p[0],p[1],p[2],-hw-2.54,y0-i*2.54,0)
    for i,p in enumerate(right):
        if p: pin(p[0],p[1],p[2],hw+2.54,y0-i*2.54,180)
    ytop=y0+2.54; ybot=y0-rows*2.54
    for i,p in enumerate(top or []):
        if p:
            x=-((nt-1)/2)*2.54+i*2.54; x=round(x/1.27)*1.27
            pin(p[0],p[1],p[2],x,ytop+2.54,270)
    for i,p in enumerate(bottom or []):
        if p:
            x=-((nb-1)/2)*2.54+i*2.54; x=round(x/1.27)*1.27
            pin(p[0],p[1],p[2],x,ybot-2.54,90)
    node=['symbol',Q(name),['pin_names',['offset','1.016']],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],
        _prop('Reference',ref,0,ytop+1.27+ (2.54 if top else 0)), _prop('Value',value,0,ybot-1.27-(2.54 if bottom else 0)),
        _prop('Footprint',fp,0,0,True),_prop('Datasheet','',0,0,True),_prop('Description',desc,0,0,True),
        ['symbol',Q(name+'_0_1'),['rectangle',['start',fmt(-hw),fmt(ytop)],['end',fmt(hw),fmt(ybot)],['stroke',['width','0.254'],['type','default']],['fill',['type','background']]]],
        ['symbol',Q(name+'_1_1')]+pins]
    return node

P='power_in'; PO='power_out'; I='input'; O='output'; B='bidirectional'; PA='passive'; OC='open_collector'; NC='no_connect'

CUSTOM = {}
def reg(n): CUSTOM[n[1]]=n
reg(box_symbol('TPS63802',[('10','VIN',P),('1','EN',I),('2','MODE',I),None,('9','L1',PA)],[('6','VOUT',PO),('4','FB',I),('5','PG',OC),None,('7','L2',PA)],bottom=[('3','AGND',P),('8','GND',P)],fp='orbe:TI_VSON-HR-10_3x2mm_P0.5mm_HYP',desc='Buck-boost 2 A'))
reg(box_symbol('TPS61088',[('9','VIN',P),('2','EN',I),('13','MODE',I),('10','SS',PA),('1','VCC',PO),None,('3','FSW',PA)],[('4','SW',PA),('5','SW',PA),('6','SW',PA),('7','SW',PA),('8','BOOT',PA),('14','VOUT',PO),('15','VOUT',PA),('16','VOUT',PA),('17','FB',I),('18','COMP',PA),('19','ILIM',PA)],bottom=[('11','NC',PA),('12','NC',PA),('20','AGND',P),('21','PGND',P)],fp='Package_DFN_QFN:Texas_VQFN-RHL-20',desc='Boost 10 A'))
reg(box_symbol('PCA9554PW',[('16','VCC',P),('15','SDA',B),('14','SCL',I),('13','~{INT}',OC),None,('1','A0',I),('2','A1',I),('3','A2',I)],[('4','P0',B),('5','P1',B),('6','P2',B),('7','P3',B),('9','P4',B),('10','P5',B),('11','P6',B),('12','P7',B)],bottom=[('8','GND',P)],fp='Package_SO:TSSOP-16_4.4x5mm_P0.65mm',desc='I2C 8-bit GPIO expander'))
reg(box_symbol('SIP32431',[('4','IN',P),('3','ON/OFF',I)],[('1','OUT',PO),('6','NC',PA)],bottom=[('2','GND',P),('5','GND',PA)],fp='Package_TO_SOT_SMD:SOT-363_SC-70-6',desc='Load switch 1.2 A'))
reg(box_symbol('SY6280AAC',[('5','IN',P),('4','EN',I)],[('1','OUT',PO),('3','ISET',PA)],bottom=[('2','GND',P)],fp='Package_TO_SOT_SMD:SOT-23-5',desc='Current-limited switch'))
reg(box_symbol('DRV5032FA',[('1','VCC',P)],[('2','OUT',O)],bottom=[('3','GND',P)],ref='U',fp='Package_TO_SOT_SMD:SOT-23',desc='Hall omnipolar push-pull'))
reg(box_symbol('MSM261DDB019',[('5','VDD',P),('4','CLK',I),('2','L/R',I)],[('1','DATA','tri_state')],bottom=[('3','GND',P)],ref='MK',fp='Sensor_Audio:Knowles_LGA-5_3.5x2.65mm',desc='PDM MEMS mic (pad map HYP)'))
reg(box_symbol('XL-1615RGBC-2812B',[('3','VDD',P),('2','DIN',I)],[('4','DOUT',O)],bottom=[('1','GND',P)],ref='LED',fp='orbe:LED_XL-1615_1.6x1.5mm_HYP',desc='Addressable RGB LED'))

def power_symbol(netname):
    n=copy.deepcopy(get_symbol('power','+3V3'))
    n[1]=Q(netname)
    for e in n:
        if isinstance(e,list) and e[0]=='property' and e[1]=='Value': e[2]=Q(netname)
        if isinstance(e,list) and e[0]=='property' and e[1]=='Description': e[2]=Q('Power symbol '+netname)
        if isinstance(e,list) and e[0]=='symbol':
            e[1]=Q(e[1].replace('+3V3',netname,1))
            for p in find(e,'pin'):
                nm=find1(p,'name'); nm[1]=Q(netname)
    return n

# ---------- footprints ----------
def _pad(num,typ,shape,x,y,w,h,layers):
    return f'  (pad "{num}" {typ} {shape} (at {fmt(x)} {fmt(y)}) (size {fmt(w)} {fmt(h)}) (layers {layers}))\n'
SMD='"F.Cu" "F.Paste" "F.Mask"'
def fp_text(name, pads, cy, desc, model=None):
    xs=[]; ys=[]
    for (n,x,y,w,h) in pads: xs+= [x-w/2,x+w/2]; ys+=[y-h/2,y+h/2]
    x1,x2,y1,y2=min(xs)-cy,max(xs)+cy,min(ys)-cy,max(ys)+cy
    s=f'(footprint "{name}"\n  (version 20241229)\n  (generator "orbe_gen")\n  (layer "F.Cu")\n  (descr "{desc}")\n  (attr smd)\n'
    s+=f'  (property "Reference" "REF**" (at 0 {fmt(y1-1)} 0) (layer "F.SilkS") (effects (font (size 0.6 0.6) (thickness 0.1))))\n'
    s+=f'  (property "Value" "{name}" (at 0 {fmt(y2+1)} 0) (layer "F.Fab") (effects (font (size 0.6 0.6) (thickness 0.1))))\n'
    s+=f'  (fp_rect (start {fmt(x1)} {fmt(y1)}) (end {fmt(x2)} {fmt(y2)}) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))\n'
    s+=f'  (fp_rect (start {fmt(x1+cy/2)} {fmt(y1+cy/2)}) (end {fmt(x2-cy/2)} {fmt(y2-cy/2)}) (stroke (width 0.1) (type solid)) (fill no) (layer "F.Fab"))\n'
    s+=f'  (fp_circle (center {fmt(x1-0.3)} {fmt(y1-0.3)}) (end {fmt(x1-0.15)} {fmt(y1-0.3)}) (stroke (width 0.12) (type solid)) (fill yes) (layer "F.SilkS"))\n'
    for (n,x,y,w,h) in pads: s+=_pad(n,'smd','roundrect' if w<1.5 else 'rect',x,y,w,h,SMD).replace('))\n',') (roundrect_rratio 0.25))\n') if w<1.5 else _pad(n,'smd','rect',x,y,w,h,SMD)
    if model: s+=f'  (model "{model}" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n'
    return s+')\n'

def custom_footprints():
    F={}
    # TPS63802 DLA VSON-HR-10 3x2 : pins 1-5 left column, 6-10 right column (HYP land pattern)
    pads=[]
    for i in range(5):
        pads.append((str(i+1),-1.0,-1.0+i*0.5,0.7,0.28))
        pads.append((str(10-i),1.0,-1.0+i*0.5,0.7,0.28))
    F['TI_VSON-HR-10_3x2mm_P0.5mm_HYP']=fp_text('TI_VSON-HR-10_3x2mm_P0.5mm_HYP',pads,0.25,'TPS63802 DLA HotRod, land pattern HYP (a remplacer par TI DLA0010A)')
    F['L_Sunlord_SWPA6045S_HYP']=fp_text('L_Sunlord_SWPA6045S_HYP',[('1',-2.3,0,1.8,5.4),('2',2.3,0,1.8,5.4)],0.3,'Sunlord SWPA6045S 6x6 HYP')
    F['LED_XL-1615_1.6x1.5mm_HYP']=fp_text('LED_XL-1615_1.6x1.5mm_HYP',[('1',-0.55,0.45,0.5,0.45),('2',0.55,0.45,0.5,0.45),('3',0.55,-0.45,0.5,0.45),('4',-0.55,-0.45,0.5,0.45)],0.25,'XINGLIGHT XL-1615RGBC-2812B 1 GND 2 DIN 3 VDD 4 DOUT, pads HYP')
    pads=[]
    for i in range(12):
        x=-2.2+i*0.4
        pads.append((str(2*i+1),x,-1.1,0.23,0.8)); pads.append((str(2*i+2),x,1.1,0.23,0.8))
    pads += [('MP',-3.4,0,0.7,1.8),('MP',3.4,0,0.7,1.8)]
    F['B2B_AXE524127_24P_P0.4mm_HYP']=fp_text('B2B_AXE524127_24P_P0.4mm_HYP',pads,0.25,'Embase carte-a-carte 24P pas 0,4 Panasonic AXE524127 (HYP), land pattern approximatif')
    F['SolderPads_1x02_P3.0mm']=fp_text('SolderPads_1x02_P3.0mm',[('1',-1.5,0,2.0,3.0),('2',1.5,0,2.0,3.0)],0.25,'Pastilles a souder fils 2 contacts')
    F['SolderPads_1x04_P2.5mm']=fp_text('SolderPads_1x04_P2.5mm',[(str(i+1),-3.75+i*2.5,0,1.8,2.8) for i in range(4)],0.25,'Pastilles a souder fils 4 contacts')
    # FFC 6P 0.5 mm flip-lock H2.0 (HC-FPC-0.5-6P-FHH20) : corps 8.0 x 3.6 (contrat Z/O), land pattern HYP
    F['FFC_6P_P0.5mm_FHH20_HYP']=fp_text('FFC_6P_P0.5mm_FHH20_HYP',[(str(i+1),-1.25+i*0.5,-1.9,0.3,1.1) for i in range(6)]+[('MP',-3.35,0.6,1.0,1.8),('MP',3.35,0.6,1.0,1.8)],0.3,'FFC 6P 0.5 mm flip H2.0, HYP (corps 8.0x3.6)')
    return F

# WROOM-1U symbol (WROOM-1U symbol) : copie du symbole KiCad ESP32-S3-WROOM-1 (brochage identique), renomme
import copy as _copy
from libsym import get_symbol as _gs
def _rename(n,a,b):
    if isinstance(n,list): return [_rename(x,a,b) for x in n]
    if isinstance(n,str) and n.startswith(a+'_'): return type(n)(b+n[len(a):]) if not isinstance(n,Q) else Q(b+str(n)[len(a):])
    return n
_w=_rename(_copy.deepcopy(_gs('RF_Module','ESP32-S3-WROOM-1')),'ESP32-S3-WROOM-1','ESP32-S3-WROOM-1U')
_w[1]='ESP32-S3-WROOM-1U'
for _p in _w:
    if isinstance(_p,list) and _p and _p[0]=='property':
        if str(_p[1])=='Footprint': _p[2]=Q('RF_Module:ESP32-S3-WROOM-1U')
        if str(_p[1])=='Value': _p[2]=Q('ESP32-S3-WROOM-1U')
        if str(_p[1])=='Description': _p[2]=Q('ESP32-S3-WROOM-1U-N16R8, connecteur U.FL antenne externe (brochage = WROOM-1)')
reg(_w)
