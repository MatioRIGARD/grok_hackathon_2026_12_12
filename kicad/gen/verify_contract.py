
import sys; sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
from sx import parse, find, find1
E='/workspace/projects/orbe/kicad/exports'
def load(n):
    t=parse(open(f'{E}/netlist_{n}.net').read())[0]
    comps={}
    for c in find(find1(t,'components'),'comp'):
        ref=str(find1(c,'ref')[1]); val=str(find1(c,'value')[1]); comps[ref]=val
    pin2net={}; nets={}
    for n_ in find(find1(t,'nets'),'net'):
        name=str(find1(n_,'name')[1]).split('/')[-1]
        nodes=[(str(find1(x,'ref')[1]),str(find1(x,'pin')[1])) for x in find(n_,'node')]
        nets[name]=nodes
        for nd in nodes: pin2net[nd]=name
    return comps,pin2net,nets
ok=True
def chk(c,msg):
    global ok
    print(('OK   ' if c else 'FAIL ')+msg); ok&=bool(c)
hc,hp,hn=load('head'); bc,bp,bn=load('base'); mc,mp,mn=load('micring')
esp=[r for r,v in hc.items() if v.startswith('ESP32-S3')][0]
# WROOM-1 pad -> GPIO
PAD={'IO0':27,'IO1':39,'IO2':38,'IO3':15,'IO4':4,'IO5':5,'IO6':6,'IO7':7,'IO8':12,'IO9':17,'IO10':18,'IO11':19,'IO12':20,'IO13':21,'IO14':22,'IO15':8,'IO16':9,'IO17':10,'IO18':11,'IO19':13,'IO20':14,'IO21':23,'IO35':28,'IO36':29,'IO37':30,'IO38':31,'IO39':32,'IO40':33,'IO41':34,'IO42':35,'IO43':37,'IO44':36,'IO45':26,'IO46':16,'IO47':24,'IO48':25}
CONTRACT={'IO15':'CAM_XCLK','IO4':'I2C_SDA','IO5':'I2C_SCL','IO11':'CAM_D0','IO9':'CAM_D1','IO8':'CAM_D2','IO10':'CAM_D3','IO12':'CAM_D4','IO18':'CAM_D5','IO17':'CAM_D6','IO16':'CAM_D7','IO6':'CAM_VSYNC','IO7':'CAM_HREF','IO13':'CAM_PCLK',
 'IO21':'LCD_SCK','IO47':'LCD_CS','IO48':'LCD_D0','IO14':'LCD_D1','IO43':'LCD_D2','IO3':'LCD_D3','IO0':'IO0_BTN','IO46':'LCD_TE_MCU','IO41':'PDM_CLK_MCU','IO2':'PDM_DATA0','IO42':'PDM_DATA1','IO38':'I2S_BCLK','IO39':'I2S_LRCLK','IO40':'I2S_DOUT','IO44':'UART_TMC','IO45':'RING_DATA_MCU','IO1':'VSYS_SENSE','IO19':'USB_DN','IO20':'USB_DP'}
for g,net in CONTRACT.items():
    got=hp.get((esp,str(PAD[g])),'(NC)')
    chk(got==net or got.startswith('unconnected')==False and got==net, f'{g} -> {net} (netlist: {got})')
used=[hp.get((esp,str(PAD[g]))) for g in CONTRACT]
chk(len(set(used))==len(used),'aucun conflit GPIO (nets distincts)')
for g in ['IO35','IO36','IO37']: chk(hp.get((esp,str(PAD[g])),'').startswith('unconnected'),f'{g} PSRAM non connecte')
# series path checks
def via(nets,refvals,a,b):
    for r in refvals:
        pa=[p for (rr,p) in nets[a] if rr==r]; pb=[p for (rr,p) in nets[b] if rr==r]
        if pa and pb: return r
    return None
chk(via(hn,hc,'LCD_TE_MCU','LCD_TE'),'IO46 -> LCD_TE via R 0 ohm (DNP)')
chk(via(hn,hc,'RING_DATA_MCU','RING_DATA'),'IO45 -> RING_DATA via 100 ohm')
chk(via(hn,hc,'PDM_CLK_MCU','PDM_CLK'),'IO41 -> PDM_CLK via 33 ohm')
# straps: resistors on strap nets
def res_to(nets,comps,net):
    out=[]
    for (r,p) in nets.get(net,[]):
        if r.startswith('R'):
            other=[n for n,nodes in nets.items() if (r,'2' if p=='1' else '1') in nodes]
            out.append((r,comps[r],other[0] if other else None))
    return out
rails={'3V3','3V3_DISP','3V3_CAM','VSYS'}
chk(not [x for x in res_to(hn,hc,'LCD_D3') if x[2] in rails],'IO3 (LCD_D3) : aucun pull externe')
chk(not [x for x in res_to(hn,hc,'LCD_TE_MCU') if x[2] in rails|{'GND'}],'IO46 : aucun pull externe (seulement R 0 DNP vers TE)')
chk(not [x for x in res_to(hn,hc,'RING_DATA_MCU') if x[2] in rails],'IO45 : pas de pull-up (pull-down 10k cote base)')
chk(any(x[2]=='GND' for x in res_to(bn,bc,'RING_DATA')),'RING_DATA pull-down en base')
chk(any(x[2]=='3V3' for x in res_to(hn,hc,'IO0_BTN')),'IO0 pull-up 10k vers 3V3')
chk(any(x[2]=='3V3_DISP' for x in res_to(hn,hc,'LCD_CS')),'CS dalle pull-up 10k (3V3_DISP)')
# pivot mirror
PIV=['GND','VSYS','VSYS','GND','SPK+','SPK-','USB_DP','USB_DN','UART_TMC','HALL','VMOT_EN','RING_DATA','GND','GND']
def conn(comps,val): return [r for r,v in comps.items() if v==val][0]
for side,(hv,bv,off) in {'A':('PIVOT_A_TETE','PIVOT_A_BASE',0),'B':('PIVOT_B_TETE','PIVOT_B_BASE',6)}.items():
    hj=conn(hc,hv); bj=conn(bc,bv)
    for n in range(1,7):
        bnet=bp.get((bj,str(n))); hnet=hp.get((hj,str(7-n)))
        chk(bnet==hnet==PIV[off+n-1], f'pivot {side} : base broche {n} = tete broche {7-n} = contact {off+n} {PIV[off+n-1]} (base {bnet}, tete {hnet})')
fj=conn(hc,'PIVOT_FPC14_CIBLE')
chk(all(hp.get((fj,str(i+1)))==PIV[i] for i in range(14)),'FPC 14 cible : ordre contrat 4.2')
# decoupling: every power net has >= 1 capacitor
for name,(comps,nets,pw) in {'head':(hc,hn,['VSYS','3V3','3V3_CAM','3V3_DISP','3V3_MIC','VSYS_MIC','AVDD_2V8','DVDD_1V2','VSYS_AMP']),'base':(bc,bn,['VBUS','VBAT','VSYS','3V3_B','VMOT','VSYS_RING','TMC_5V']),'micring':(mc,mn,['3V3_MIC'])}.items():
    for r in pw:
        caps=[x for (x,p) in nets.get(r,[]) if x.startswith('C')]
        chk(len(caps)>=1, f'{name} {r} : {len(caps)} condensateur(s)')
# micring <-> head FFC same order
mj=conn(mc,'FFC6'); hjm=conn(hc,'MICS_FFC6')
chk(all(mp.get((mj,str(i)))==hp.get((hjm,str(i))) for i in range(1,6)) and mp.get((mj,'6'))=='BTN' and hp.get((hjm,'6'))=='IO0_BTN','FFC 6 micros : 1-5 identiques, 6 = BTN (micros) -> IO0_BTN (tete)')
print('RESULTAT', 'TOUT OK' if ok else 'ECARTS')
