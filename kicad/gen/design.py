
import sys; sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
from sch import Project
FP={'0402R':'Resistor_SMD:R_0402_1005Metric','0805R':'Resistor_SMD:R_0805_2012Metric','0402':'Capacitor_SMD:C_0402_1005Metric','0603':'Capacitor_SMD:C_0603_1608Metric',
    '0805':'Capacitor_SMD:C_0805_2012Metric','1210':'Capacitor_SMD:C_1210_3225Metric','FB0805':'Inductor_SMD:L_0805_2012Metric','LED0603':'LED_SMD:LED_0603_1608Metric',
    'TANT_A':'Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A','POLY_B':'Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B','POLY_D':'Capacitor_Tantalum_SMD:CP_EIA-7343-20_Kemet-V'}
RMPN={'10k':'0402WGF1002TCE (C25744)','1k':'0402WGF1001TCE (C11702)','5.1k':'0402WGF5101TCE (C25905)','560k':'RC0402FR-07560KL (C137958)','100k':'0402WGF1003TCE (C25741)','470':'0402WGF4700TCE (C25117)','0.75':'RL0805FR-070R75L (C728489)'}
CMPN={'100n':'CL05B104KO5NNNC (C1525)','10u':'CL10A106KP8NNNC (C19702)','10u/25V':'CL21A106KAYNNNE (C15850)','22u':'TCC0805X5R226M100FT (C380338)','1n':'0402B102K500NT (C1523)'}
def R(sh,val,a,b,near=None,dnp=False,fp='0402R',hyp=None,mpn=None):
    f={'HYP':hyp} if hyp else None
    return sh.add('Device','R','R',val,{'1':a,'2':b},fp=FP[fp],mpn=mpn or RMPN.get(val.replace('Ω','').replace(' ',''),'a definir @parts'),near=near,dnp=dnp,fields=f)
def C(sh,val,a,b='GND',near=None,fp='0402',dnp=False,mpn=None,hyp=None):
    f={'HYP':hyp} if hyp else None
    return sh.add('Device','C','C',val,{'1':a,'2':b},fp=FP[fp],mpn=mpn or CMPN.get(val,'a definir @parts'),near=near,dnp=dnp,fields=f)
def FB(sh,val,a,b,mpn,near=None):
    return sh.add('Device','FerriteBead_Small','FB',val,{'1':a,'2':b},fp=FP['FB0805'],mpn=mpn,near=near)
def CONN(sh,n,ref,val,nets,fp,mpn,dnp=False,fields=None):
    return sh.add('Connector_Generic',f'Conn_01x{n:02d}',ref,val,{str(i+1):v for i,v in enumerate(nets)},fp=fp,mpn=mpn,dnp=dnp,fields=fields)

PIVOT=['GND','VSYS','VSYS','GND','SPK+','SPK-','USB_DP','USB_DN','UART_TMC','HALL','VMOT_EN','RING_DATA','GND','GND']
JSH6='Connector_JST:JST_SH_SM06B-SRSS-TB_1x06-1MP_P1.00mm_Horizontal'

# =================== HEAD ===================
def head():
    P=Project('orbe_head','orbe - carte TETE (O45 HYP, 4 couches)',['VSYS','3V3','3V3_CAM','3V3_DISP','3V3_MIC','VSYS_MIC','AVDD_2V8','DVDD_1V2','VSYS_AMP'])
    # ---- pivot
    s=P.sheet('pivot','Pivot tete : 2 x JST-SH 6 (cables inverses) + FPC 14 cible (DNP)')
    CONN(s,6,'J','PIVOT_A_TETE',[PIVOT[6-n] for n in range(1,7)],JSH6,'SM06B-SRSS-TB(LF)(SN) (C160405)',fields={'Note':'broche n tete = broche 7-n base (cable A06SR06SR30K102A inverse)'})
    CONN(s,6,'J','PIVOT_B_TETE',[PIVOT[6+6-n] for n in range(1,7)],JSH6,'SM06B-SRSS-TB(LF)(SN) (C160405)',fields={'Note':'broche n tete = contact 13-n du contrat'})
    CONN(s,14,'J','PIVOT_FPC14_CIBLE',PIVOT,'Connector_FFC-FPC:Hirose_FH12-14S-0.5SH_1x14-1MP_P0.50mm_Horizontal','FPC 14P 0.5 (cible spirale, HYP)',dnp=True,fields={'HYP':'FPC spirale cible, ordre contrat 4.2'})
    C(s,'100u','VSYS',fp='TANT_A',mpn='T55A107M6R3C0070 (C3151610)')
    C(s,'100n','VSYS')
    s.note('Contrat 4.2 : 1 GND 2 VSYS 3 VSYS 4 GND 5 SPK+ 6 SPK- 7 USB_DP 8 USB_DN 9 UART_TMC 10 HALL 11 VMOT_EN 12 RING_DATA 13 GND 14 GND.\nProto : J1 = contacts 1-6, J2 = 7-12, cables inverses : broche n tete = broche 7-n base. 13/14 sur FPC cible seulement.\nTampon VSYS tete 100 uF apres le pivot (contrat 6.6).')
    # ---- power
    s=P.sheet('power','Alimentation tete : TPS63802 3V3 2 A + mesure VSYS')
    u=s.add('orbe','TPS63802','U','TPS63802DLAR',{'10':'VSYS','1':'VSYS','2':'GND','9':'BB_L1','6':'3V3','4':'FB_3V3','5':None,'7':'BB_L2','3':'GND','8':'GND'},mpn='TPS63802DLAR (C2845237)',fields={'HYP':'empreinte VSON-HR approximative'})
    s.add('Device','L','L','0.47u',{'1':'BB_L1','2':'BB_L2'},fp='Inductor_SMD:L_Cenker_CKCS5020',mpn='CKCS5020-0.47uH/N (C5120874)',near=u.ref if False else None)
    for v,n in [('10u','VSYS'),('10u','VSYS'),('100n','VSYS'),('22u','3V3'),('22u','3V3'),('100n','3V3')]: C(s,v,n,fp='0805' if v=='22u' else ('0603' if v=='10u' else '0402'))
    R(s,'511k','3V3','FB_3V3',hyp='fiche TI 511k/91k = 3,31 V')
    R(s,'91k','FB_3V3','GND')
    R(s,'100k','VSYS','VSYS_SENSE'); R(s,'100k','VSYS_SENSE','GND'); C(s,'100n','VSYS_SENSE')
    s.note('VOUT = 0,5 V x (1 + 511k/91k) = 3,31 V (table TI). MODE = GND : PFM/PWM auto. PG non utilise.\nVSYS_SENSE = VSYS/2 vers IO1 (ADC1), max 2,2 V.')
    # ---- mcu
    s=P.sheet('mcu','ESP32-S3-WROOM-1U-N16R8 (antenne FPC deportee U.FL) : straps, EN, BOOT, USB')
    m=s.add('orbe','ESP32-S3-WROOM-1U','U','ESP32-S3-WROOM-1U-N16R8',{'2':'3V3','1':'GND','3':'ESP_EN','27':'IO0_BTN','39':'VSYS_SENSE','38':'PDM_DATA0','15':'LCD_D3','4':'I2C_SDA','5':'I2C_SCL','6':'CAM_VSYNC','7':'CAM_HREF','12':'CAM_D2','17':'CAM_D1','18':'CAM_D3','19':'CAM_D0','20':'CAM_D4','21':'CAM_PCLK','22':'LCD_D1','8':'CAM_XCLK','9':'CAM_D7','37':'LCD_D2','36':'UART_TMC','10':'CAM_D6','11':'CAM_D5','13':'USB_DN','14':'USB_DP','23':'LCD_SCK','28':None,'29':None,'30':None,'31':'I2S_BCLK','32':'I2S_LRCLK','33':'I2S_DOUT','34':'PDM_CLK_MCU','35':'PDM_DATA1','26':'RING_DATA_MCU','16':'LCD_TE_MCU','24':'LCD_CS','25':'LCD_D0'},fp='RF_Module:ESP32-S3-WROOM-1U',mpn='ESP32-S3-WROOM-1U-N16R8 (C3013946 a confirmer @parts)',fields={'Antenne':'FPC 2,4 GHz AIWF019 (MCU-03-OPT) sur coque, cable IPEX ~100 mm (HYP)'})
    C(s,'22u','3V3',fp='0805'); C(s,'100n','3V3'); C(s,'100n','3V3')
    R(s,'10k','3V3','ESP_EN'); C(s,'1u','ESP_EN',mpn='CL05A105KA5NQNC (C52923) a confirmer')
    s.add('Switch','SW_Push','SW','RESET',{'1':'ESP_EN','2':'GND'},fp='Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A',mpn='TS-1187A-B-A-B (C318884)')
    R(s,'10k','3V3','IO0_BTN')
    s.add('Switch','SW_Push','SW','BOOT',{'1':'IO0_BTN','2':'GND'},fp='Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A',mpn='TS-1187A-B-A-B (C318884)')
    s.add('Power_Protection','USBLC6-2SC6','U','USBLC6-2SC6-ES',{'1':'USB_DP','6':'USB_DP','3':'USB_DN','4':'USB_DN','5':'3V3','2':'GND'},fp='Package_TO_SOT_SMD:SOT-23-6',mpn='USBLC6-2SC6-ES (C5180249)')
    R(s,'10k','3V3','UART_TMC')
    R(s,'100','RING_DATA_MCU','RING_DATA',hyp='100 ohm serie cote emetteur (contrat 4.4)')
    R(s,'0','LCD_TE_MCU','LCD_TE',dnp=True,hyp='TE sur IO46 en option, DNP par defaut')
    s.note('Straps : IO0 pull-up 10k + BOOT + bouton parler/muet (carte micros, via FFC6 broche 6 = BTN) (appui au boot = telechargement). IO3 = LCD_D3 sans pull. IO45 = RING_DATA (pull-down 10k en base, pas de pull-up). IO46 = TE via R 0 ohm DNP, sans pull.\nIO35-37 PSRAM octale : NC. Console USB-Serial-JTAG (IO43 = LCD_D2, IO44 = UART_TMC avec pull-up 10k).')
    # ---- camera
    s=P.sheet('camera','Camera OV2640 DVP (FPC 24, mapping S3-EYE) + 3V3_CAM + LED ambre')
    CONN(s,24,'J','OV2640_FPC24',[None,'GND','I2C_SDA','AVDD_2V8','I2C_SCL','CAM_RESET','CAM_VSYNC','GND','CAM_HREF','DVDD_1V2','3V3','CAM_D7','CAM_XCLK','CAM_D6','GND','CAM_D5','CAM_PCLK','CAM_D4','CAM_D0','CAM_D3','CAM_D1','CAM_D2',None,None],
         'Connector_FFC-FPC:Hirose_FH12-24S-0.5SH_1x24-1MP_P0.50mm_Horizontal','HC-FPC-0.5-24P-FHH20 (C19273940)',fields={'HYP':'brochage FPC24 ESP32-CAM standard ; PWDN (8) a GND'})
    C(s,'100n','3V3')
    sw=s.add('orbe','SIP32431','U','SIP32431DR3',{'4':'3V3','3':'CAM_EN','1':'3V3_CAM','6':None,'2':'GND','5':'GND'},mpn='SIP32431DR3-T1GE3 (C141606)')
    C(s,'100n','3V3'); C(s,'100n','3V3_CAM'); C(s,'1u','3V3_CAM',mpn='CL05A105KA5NQNC (C52923) a confirmer')
    R(s,'470','3V3_CAM','PRIV_LED_A',mpn='0402WGF4700TCE (C25117)')
    s.add('Device','LED','D','AMBRE_PRIVACY',{'1':'GND','2':'PRIV_LED_A'},fp=FP['LED0603'],mpn='LED ambre 0603 Vf~2,0 V a definir @parts',fields={'HYP':'LED ambre 3 mA, Vf 2,0 V'})
    s.add('Regulator_Linear','TLV70012_SOT23-5','U','TLV70028DDCR',{'1':'3V3_CAM','3':'3V3_CAM','2':'GND','5':'AVDD_2V8'},fp='Package_TO_SOT_SMD:SOT-23-5',mpn='TLV70028DDCR (C507266)')
    C(s,'1u','3V3_CAM',mpn='CL05A105KA5NQNC (C52923) a confirmer'); C(s,'1u','AVDD_2V8',mpn='CL05A105KA5NQNC (C52923) a confirmer'); C(s,'100n','AVDD_2V8')
    s.add('Regulator_Linear','TLV70012_SOT23-5','U','RT9013-12GB',{'1':'3V3_CAM','3':'3V3_CAM','2':'GND','5':'DVDD_1V2'},fp='Package_TO_SOT_SMD:SOT-23-5',mpn='RT9013-12GB (C58464)',fields={'HYP':'brochage RT9013 = TLV700 SOT-23-5'})
    C(s,'1u','DVDD_1V2',mpn='CL05A105KA5NQNC (C52923) a confirmer'); C(s,'100n','DVDD_1V2')
    R(s,'10k','3V3_CAM','CAM_RESET',hyp='RC sur 3V3_CAM (reset relache apres CAM_EN)'); C(s,'100n','CAM_RESET')
    R(s,'4.7k','3V3','I2C_SDA',mpn='0402WGF4701TCE a confirmer'); R(s,'4.7k','3V3','I2C_SCL',mpn='0402WGF4701TCE a confirmer')
    s.note('DOVDD toujours sur 3V3 (bus SCCB/I2C partage). AVDD 2,8 V et DVDD 1,2 V (coeur OV2640 1,2 V) uniquement depuis 3V3_CAM.\nLED de confidentialite AMBRE sur 3V3_CAM, R 470 ohm (contrat 6.3) : capteur alimente => LED allumee, sans firmware.')
    # ---- display
    s=P.sheet('display','AMOLED NoseDisplay ND018AMC466466-B02 QSPI (CO5300), FPC 24 + 3V3_DISP')
    CONN(s,24,'J','ND018_B02_24P',['TP_VCC','TP_INT','TP_SDA','TP_SCL','TP_RST','GND','LCD_CS','LCD_D0','LCD_D3','GND','LCD_SCK','GND','LCD_D1','LCD_D2','LCD_RST','LCD_TE',None,'GND','3V3_DISP','3V3_DISP',None,None,None,None],
         'orbe:B2B_AXE524127_24P_P0.4mm_HYP','AXE524127 (Panasonic, HYP @parts)',fields={'HYP':'embase 24P pas 0,4 AXE524127, empreinte approx.'})
    sw=s.add('orbe','SIP32431','U','SIP32431DR3',{'4':'3V3','3':'DISP_EN','1':'3V3_DISP','6':None,'2':'GND','5':'GND'},mpn='SIP32431DR3-T1GE3 (C141606)')
    C(s,'100n','3V3'); C(s,'10u','3V3_DISP',fp='0603'); C(s,'100n','3V3_DISP'); C(s,'100n','3V3_DISP')
    R(s,'10k','3V3_DISP','LCD_CS',hyp='pull-up CS : dalle deselectionnee au reset')
    R(s,'0','ESP_EN','LCD_RST',hyp='RST lie a EN (contrat)')
    R(s,'0','EXP_P7','LCD_RST',dnp=True,hyp='option : RST pilote par expandeur P7')
    R(s,'0','3V3_DISP','TP_VCC',dnp=True,hyp='tactile CST820 non cable (option DNP)')
    R(s,'0','I2C_SDA','TP_SDA',dnp=True); R(s,'0','I2C_SCL','TP_SCL',dnp=True)
    R(s,'0','EXP_P5','TP_INT',dnp=True); R(s,'0','EXP_P6','TP_RST',dnp=True)
    s.note('Brochage ND018 B02 : 1 TP_VCC 2 TP_INT 3 TP_SDA 4 TP_SCL 5 TP_RST 6 GND 7 CS 8 IO0 9 IO3 10 GND 11 CLK 12 GND 13 IO1 14 IO2 15 RST 16 TE 17 SWIRE(NC) 18 GND 19 IO_VCC 20 VCC 21 NC 22 ELVDD(NC, genere) 23 ELVSS(NC, genere) 24 MTP_PWR(NC).\nTactile CST820 non cable : options 0 ohm DNP vers I2C partage et P5/P6. 3V3_DISP coupe par DISP_EN (pull-down 10k).')
    # ---- audio
    s=P.sheet('audio','Audio : couronne 4 micros PDM (FFC 6) + MAX98357A I2S1')
    CONN(s,6,'J','MICS_FFC6',['3V3_MIC','GND','PDM_CLK','PDM_DATA0','PDM_DATA1','IO0_BTN'],'orbe:FFC_6P_P0.5mm_FHH20_HYP','HC-FPC-0.5-6P-FHH20 (C19273937)')
    R(s,'33','PDM_CLK_MCU','PDM_CLK',hyp='22-33 ohm serie CLK')
    FB(s,'600R@100M','VSYS','VSYS_MIC','GZ2012D601TF (C1017)')
    s.add('Regulator_Linear','ME6211C33M5','U','ME6211C33M5G-N',{'1':'VSYS_MIC','3':'MIC_EN','2':'GND','5':'3V3_MIC'},mpn='ME6211C33M5G-N (C82942)',fields={'HYP':'entree depuis VSYS filtre (PSRR)'})
    C(s,'10u','VSYS_MIC',fp='0603'); C(s,'10u','3V3_MIC',fp='0603'); C(s,'100n','3V3_MIC')
    a=s.add('Audio','MAX98357A','U','MAX98357AETE+T',{'1':'I2S_DOUT','16':'I2S_BCLK','14':'I2S_LRCLK','4':'AMP_SD','2':None,'3':'GND','7':'VSYS_AMP','17':'GND','9':'AMP_OUTP','10':'AMP_OUTN'},mpn='MAX98357AETE+T (C910544)')
    FB(s,'600R@100M','VSYS','VSYS_AMP','GZ2012D601TF (C1017)')
    C(s,'22u','VSYS_AMP',fp='0805'); C(s,'100n','VSYS_AMP')
    R(s,'47k','VSYS_AMP','AMP_SD',hyp='SD_MODE > 1,4 V : canal gauche fixe (mono)',mpn='0402WGF4702TCE a confirmer')
    FB(s,'600R 2A','AMP_OUTP','SPK+','PBY201209T-601Y-N (C108304)'); FB(s,'600R 2A','AMP_OUTN','SPK-','PBY201209T-601Y-N (C108304)')
    C(s,'1n','SPK+'); C(s,'1n','SPK-')
    s.note('PDM : I2S0 RX, CLK IO41 (33 ohm), DATA0 IO2, DATA1 IO42. 3V3_MIC coupe par MIC_EN (muet materiel).\nMAX98357A : BCLK IO38, LRCLK IO39, DIN IO40 ; GAIN_SLOT ouvert = 9 dB (HYP) ; sorties filtrees ferrite + 1 nF vers le pivot.')
    # ---- io
    s=P.sheet('io','Expandeur I2C PCA9554 (0x20)')
    s.add('orbe','PCA9554PW','U','PCA9554PW',{'16':'3V3','15':'I2C_SDA','14':'I2C_SCL','13':None,'1':'GND','2':'GND','3':'GND','4':'CAM_EN','5':'MIC_EN','6':'VMOT_EN_EXP','7':'HALL','9':'DISP_EN','10':'EXP_P5','11':'EXP_P6','12':'EXP_P7','8':'GND'},mpn='PCA9554PW (BOM : TCA6408APWR a remplacer)',fields={'HYP':'PCA9554 retenu (arbitrage), adresse 0x20'})
    C(s,'100n','3V3')
    for n in ['CAM_EN','MIC_EN','DISP_EN','VMOT_EN_EXP']: R(s,'10k',n,'GND')
    R(s,'100','VMOT_EN_EXP','VMOT_EN',hyp='100 ohm serie emetteur')
    s.note('P0 CAM_EN, P1 MIC_EN, P2 VMOT_EN, P3 HALL (entree), P4 DISP_EN, P5/P6 tactile option, P7 option RST dalle.\nPull-down 10k sur les sorties : le PCA9554 a des pull-up internes 100k, il faut 10k pour garantir 0 au demarrage (VMOT_EN : ecart vs 100k base seul).')
    return P

# =================== BASE ===================
def base():
    P=Project('orbe_base','orbe - carte BASE (O62 HYP, 2 couches)',['VBUS','VBAT','VSYS','3V3_B','VMOT','VSYS_RING','TMC_5V'])
    s=P.sheet('pivot','Pivot base : 2 x JST-SH 6 (contacts 1-6 et 7-12)')
    CONN(s,6,'J','PIVOT_A_BASE',PIVOT[0:6],JSH6,'SM06B-SRSS-TB(LF)(SN) (C160405)')
    CONN(s,6,'J','PIVOT_B_BASE',PIVOT[6:12],JSH6,'SM06B-SRSS-TB(LF)(SN) (C160405)')
    R(s,'100k','VMOT_EN','GND')
    R(s,'10k','RING_DATA','GND',hyp='pull-down : IO45 strap a 0 respecte')
    s.note('Base : broche n = contact n du contrat 4.2 (J1 = 1-6, J2 = 7-12). Cote tete en miroir (broche 7-n).')
    s=P.sheet('power','USB-C, chargeur BQ24074, batterie 1C, tampon VSYS, 3V3_B')
    s.add('Connector','USB_C_Receptacle_USB2.0_16P','J','USB_C',{'S1':'GND','A1':'GND','A4':'VBUS','A5':'CC1','B5':'CC2','A7':'USB_DN','B7':'USB_DN','A6':'USB_DP','B6':'USB_DP','A8':None,'B8':None},fp='Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12',mpn='TYPE-C-31-M-12 (C165948)')
    R(s,'5.1k','CC1','GND'); R(s,'5.1k','CC2','GND')
    s.add('Power_Protection','USBLC6-2SC6','U','USBLC6-2SC6',{'1':'USB_DP','6':'USB_DP','3':'USB_DN','4':'USB_DN','5':'VBUS','2':'GND'},fp='Package_TO_SOT_SMD:SOT-23-6',mpn='USBLC6-2SC6 (C7519)')
    s.add('Battery_Management','BQ24074RGT','U','BQ24074RGTR',{'15':None,'4':'GND','14':None,'6':'GND','5':'VSYS','12':'BQ_ILIM','16':'BQ_ISET','13':'VBUS','17':'GND','8':'GND','10':'VSYS','2':'VBAT','1':'BQ_TS','7':None,'9':None},mpn='BQ24074RGTR (C54313)')
    C(s,'10u/25V','VBUS',fp='0805'); C(s,'10u','VBAT',fp='0603'); C(s,'22u','VSYS',fp='0805')
    C(s,'220u','VSYS',fp='POLY_D',mpn='6TPE220M (C427187)'); C(s,'220u','VSYS',fp='POLY_D',mpn='6TPE220M (C427187)')
    R(s,'1.78k','BQ_ISET','GND',mpn='0402WGF1781TCE a confirmer',hyp='ICHG 0,5 A'); R(s,'1.62k','BQ_ILIM','GND',mpn='0402WGF1621TCE a confirmer',hyp='ILIM 1,0 A')
    R(s,'10k','BQ_TS','GND',hyp='cellule AM7559 sans NTC : TS = 10k fixe monte')
    CONN(s,2,'J','BATTERIE',['VBAT','GND'],'Connector_JST:JST_PH_B2B-PH-SM4-TB_1x02-1MP_P2.00mm_Vertical','B2B-PH-SM4-TB(LF)(SN) (a confirmer @parts)',fields={'HYP':'JST-PH 2P vertical (contrat Z/O, H 6,0 <= 6,2 ; horizontal trop large entre trou M2 et encoche HP), cellule AM7559 604050 1600 mAh a sertir PHR-2'})
    CONN(s,2,'J','NTC',['BQ_TS','GND'],'Connector_JST:JST_SH_SM02B-SRSS-TB_1x02-1MP_P1.00mm_Horizontal','SM02B-SRSS-TB(LF)(SN) (C160402)',dnp=True,fields={'HYP':'entree NTC optionnelle (retirer R TS si NTC)'})
    s.add('Regulator_Linear','ME6211C33M5','U','ME6211C33M5G-N',{'1':'VSYS','3':'VSYS','2':'GND','5':'3V3_B'},mpn='ME6211C33M5G-N (C82942)')
    C(s,'1u','VSYS',mpn='CL05A105KA5NQNC (C52923) a confirmer'); C(s,'1u','3V3_B',mpn='CL05A105KA5NQNC (C52923) a confirmer')
    s.note('BQ24074 : ICHG = 890/1,78k = 0,5 A ; ILIM = 1610/1,62k = 1,0 A ; EN2 = 1, EN1 = 0 ; CE = 0 ; TMR et ITERM ouverts (defauts fiche).\nTampon VSYS (contrat 6.6) : 2 x 220 uF polymere 6,3 V + 22 uF pres de OUT. TS : NTC 10k (J) ou R 10k DNP.')
    s=P.sheet('motor','Moteur : boost TPS61088 8 V, TMC2209 UART, connecteurs moteur 4P et Hall 3P')
    s.add('orbe','TPS61088','U','TPS61088RHLR',{'9':'VSYS','2':'VMOT_EN','13':None,'10':'BST_SS','1':'BST_VCC','3':'BST_FSW','4':'BST_SW','5':'BST_SW','6':'BST_SW','7':'BST_SW','8':'BST_BOOT','14':'VMOT','15':'VMOT','16':'VMOT','17':'BST_FB','18':'BST_COMP','19':'BST_ILIM','11':'GND','12':'GND','20':'GND','21':'GND'},mpn='TPS61088RHLR (C87357)')
    s.add('Device','L','L','1u',{'1':'VSYS','2':'BST_SW'},fp='orbe:L_Sunlord_SWPA6045S_HYP',mpn='SWPA6045S1R0NT (C96955)')
    C(s,'10u/25V','VSYS',fp='0805'); C(s,'10u/25V','VSYS',fp='0805'); C(s,'10u/25V','VMOT',fp='0805'); C(s,'10u/25V','VMOT',fp='0805')
    C(s,'100n','BST_BOOT','BST_SW'); C(s,'2.2u','BST_VCC',mpn='a definir @parts'); C(s,'47n','BST_SS',hyp='soft-start')
    R(s,'301k','BST_FSW','BST_SW',hyp='fsw ~ 560 kHz (eq. 5 fiche)'); R(s,'240k','BST_ILIM','GND',hyp='ILIM = 1,19e6/240k = 5 A')
    R(s,'560k','VMOT','BST_FB',mpn='RC0402FR-07560KL (C137958)'); R(s,'100k','BST_FB','GND')
    R(s,'20k','BST_COMP','BST_RC',hyp='compensation a calculer (WEBENCH)'); C(s,'10n','BST_RC',hyp='compensation'); C(s,'47p','BST_COMP',hyp='compensation')
    s.add('Device','D_TVS','D','SMBJ9.0A',{'1':'GND','2':'VMOT'},fp='Diode_SMD:D_SMB',mpn='SMBJ9.0A (C353325)')
    s.add('Driver_Motor','TMC2209-LA','U','TMC2209-LA-T',{'16':'GND','19':'GND','13':'GND','14':'TMC_UART','9':'GND','10':'GND','7':'GND','2':'GND','20':'GND','11':None,'12':None,'15':'3V3_B','22':'VMOT','3':'GND','25':None,'6':'TMC_VCP','8':'TMC_5V','17':'GND','4':'TMC_CPO','5':'TMC_CPI','24':'MOT_A1','21':'MOT_A2','26':'MOT_B1','1':'MOT_B2','23':'TMC_BRA','27':'TMC_BRB'},mpn='TMC2209-LA-T (C2150710)',fields={'HYP':'VREF a GND : courant nul tant que l UART n a pas configure i_scale_analog=0'})
    C(s,'100u','VMOT',fp='1210',mpn='100uF 16V 1210 a definir @parts'); C(s,'100n','VMOT'); C(s,'100n','3V3_B')
    C(s,'22n','TMC_CPO','TMC_CPI',mpn='a definir @parts'); C(s,'100n','TMC_VCP','VMOT'); C(s,'4.7u','TMC_5V',fp='0603',mpn='a definir @parts')
    R(s,'0.75','TMC_BRA','GND',fp='0805R'); R(s,'0.75','TMC_BRB','GND',fp='0805R')
    R(s,'1k','UART_TMC','TMC_UART',hyp='1k serie cote TMC (UART 1 fil)')
    CONN(s,4,'J','MOTEUR_15BY',['MOT_A1','MOT_A2','MOT_B1','MOT_B2'],'Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal','SM04B-SRSS-TB(LF)(SN) (C160404)',fields={'HYP':'JST-SH 4P A1 A2 B1 B2 ; courant phase <= 0,5 A (SH 1 A/contact)'})
    CONN(s,3,'J','HALL_3P',['3V3_B','HALL_OUT','GND'],'Connector_JST:JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal','SM03B-SRSS-TB(LF)(SN) (C160403)',fields={'HYP':'vers carte Hall 8x6 (DRV5032FA)'})
    C(s,'100n','3V3_B'); R(s,'100','HALL_OUT','HALL',hyp='100 ohm serie emetteur')
    s.note('VMOT = 1,204 V x (1 + 560k/100k) = 7,95 V. EN = VMOT_EN (pull-down 100k). MODE ouvert = PFM.\nTMC2209 : UART seul adresse 0 (MS1=MS2=0), STEP/DIR/EN/SPREAD/STDBY/CLK a GND, Rsense 2 x 0,75 ohm, CS <= 20 firmware.')
    s=P.sheet('ui_audio','Alim/donnees anneau LED (limiteur 250 mA, tampon) + sortie HP')
    s.add('orbe','SY6280AAC','U','SY6280AAC',{'5':'VSYS','4':'VSYS','1':'VSYS_RING','3':'RING_ISET','2':'GND'},mpn='SY6280AAC (C55136)',fields={'HYP':'EN a VSYS ; coupure < 3,6 V par firmware (contrat 6.5)'})
    C(s,'1u','VSYS',mpn='CL05A105KA5NQNC (C52923) a confirmer'); C(s,'10u','VSYS_RING',fp='0603'); R(s,'27k','RING_ISET','GND',hyp='Ilim = 6800/27k = 252 mA')
    s.add('74xGxx','74AHCT1G125','U','74AHCT1G125W5-7',{'1':'GND','2':'RING_DATA','3':'GND','5':'VSYS','4':'RING_BUF'},fp='Package_TO_SOT_SMD:SOT-23-5',mpn='74AHCT1G125W5-7 (C842287)',fields={'HYP':'AHCT specifie 4,5-5,5 V ; SN74LV1T125 compatible broche a broche recommande'})
    C(s,'100n','VSYS'); R(s,'100','RING_BUF','LED_DIN1')
    CONN(s,3,'J','ANNEAU_LED_3P',['VSYS_RING','LED_DIN1','GND'],'Connector_JST:JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal','SM03B-SRSS-TB(LF)(SN) (C160403)',fields={'HYP':'vers carte anneau 8 x WS2812B'})
    FB(s,'600R 2A','SPK+','HP+','PBY201209T-601Y-N (C108304)'); FB(s,'600R 2A','SPK-','HP-','PBY201209T-601Y-N (C108304)')
    C(s,'1n','HP+'); C(s,'1n','HP-')
    CONN(s,2,'J','HP_8R',['HP+','HP-'],'Connector_JST:JST_SH_SM02B-SRSS-TB_1x02-1MP_P1.00mm_Horizontal','SM02B-SRSS-TB(LF)(SN) (C160402)')
    s.note('Anneau deporte (carte annulaire 8 x WS2812B) sur VSYS_RING (limiteur SY6280 252 mA). Donnees : RING_DATA -> tampon 74AHCT1G125 (VSYS) -> 100 ohm -> J ANNEAU_LED_3P.\nHP 28 mm 8 ohm : ferrite + 1 nF cote base en plus du filtre cote tete.')
    return P

# =================== MIC RING ===================
def micring():
    P=Project('orbe_micring','orbe - carte micros + bouton parler/muet O33 x 1,0',['3V3_MIC'])
    s=P.sheet('mics','4 x MSM261DDB019, 2 paires L/R, CLK commun')
    CONN(s,6,'J','FFC6',['3V3_MIC','GND','PDM_CLK','PDM_DATA0','PDM_DATA1','BTN'],'orbe:FFC_6P_P0.5mm_FHH20_HYP','HC-FPC-0.5-6P-FHH20 (C19273937)')
    for i,(d,lr) in enumerate([('PDM_DATA0','GND'),('PDM_DATA0','3V3_MIC'),('PDM_DATA1','GND'),('PDM_DATA1','3V3_MIC')]):
        s.add('orbe','MSM261DDB019','MK','MSM261DDB019',{'5':'3V3_MIC','4':'PDM_CLK','2':lr,'1':d,'3':'GND'},mpn='MSM261DDB019 (C51928210)',fields={'Azimut':f'{45+90*i} deg','HYP':'L/R : GND = gauche, VDD = droite'})
        C(s,'100n','3V3_MIC'); C(s,'10u','3V3_MIC',fp='0603')
    s.add('Switch','SW_Push','SW','PARLER_MUET',{'1':'BTN','2':'GND'},fp='Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A',mpn='TS-1187A-B-A-B (C318884)',fields={'HYP':'tact 5,1x5,1 face F (coque), BTN = GPIO0 tete (pull-up 10k tete)'})
    C(s,'100n','BTN',hyp='anti-rebond/ESD leger, DNP possible')
    s.note('MK1/MK2 sur DATA0 (L/R), MK3/MK4 sur DATA1. Azimuts 45/135/225/315 deg, face B.\nBouton parler/muet face F -> BTN (FFC6 broche 6) -> IO0 tete, en parallele de BOOT.')
    return P


# =================== HALL ===================
def hall():
    P=Project('orbe_hall','orbe - carte Hall 8 x 6 (DRV5032FA)',['3V3_B'])
    s=P.sheet('hall','Capteur Hall repere 0 deg')
    s.add('orbe','DRV5032FA','U','DRV5032FADBZR',{'1':'3V3_B','2':'HALL_OUT','3':'GND'},mpn='DRV5032FADBZR (C140921)')
    C(s,'100n','3V3_B')
    CONN(s,3,'J','HALL_3P',['3V3_B','HALL_OUT','GND'],'Connector_JST:JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal','SM03B-SRSS-TB(LF)(SN) (C160403)',fields={'HYP':'meme brochage que J HALL_3P base (cable droit)'})
    s.note('DRV5032FA push-pull, 3V3_B depuis la base. Aimant O3x1 dans le plateau de tete, entrefer 1,7 mm (contrat Z/O 7).')
    return P

# =================== LED RING ===================
def ledring():
    P=Project('orbe_ledring','orbe - anneau LED O104/92, 8 x WS2812B',['VSYS_RING'])
    s=P.sheet('ring','8 x WS2812B chainees')
    CONN(s,3,'J','ANNEAU_LED_3P',['VSYS_RING','LED_DIN1','GND'],'Connector_JST:JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal','SM03B-SRSS-TB(LF)(SN) (C160403)',fields={'HYP':'meme brochage que J ANNEAU_LED_3P base (cable droit)'})
    C(s,'10u','VSYS_RING',fp='0603')
    for i in range(8):
        s.add('LED','WS2812B','LED','WS2812B',{'1':'VSYS_RING','4':f'LED_DIN{i+1}','2':(f'LED_DIN{i+2}' if i<7 else None),'3':'GND'},fp='LED_SMD:LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm',mpn='WS2812B-B/W (C2761795) HYP',fields={'Azimut':f'{22.5+45*i} deg'})
        C(s,'100n','VSYS_RING')
    s.note('VSYS_RING limite a 252 mA par le SY6280 de la base. Donnees tamponnees 74AHCT1G125 + 100 ohm cote base.')
    return P
