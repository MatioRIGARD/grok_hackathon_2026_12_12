
import sys; sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
from libsym import *
for lib,s in [('RF_Module','ESP32-S3-WROOM-1'),('Battery_Management','BQ24074RGT'),('Driver_Motor','TMC2209-LA'),('Audio','MAX98357A'),('Regulator_Linear','ME6211C33M5'),('Regulator_Linear','TLV70012_SOT23-5'),('Power_Protection','USBLC6-2SC6'),('74xGxx','74AHCT1G125'),('Connector','USB_C_Receptacle_USB2.0_16P'),('Device','R'),('Device','C'),('Device','L'),('Device','LED'),('Device','FerriteBead_Small'),('Switch','SW_Push'),('power','GND'),('power','PWR_FLAG'),('power','+3V3'),('Connector_Generic','Conn_01x06'),('Device','C_Polarized'),('Device','D_TVS')]:
    n=get_symbol(lib,s); ps=pins_of(n)
    fp=[p for p in find(n,'property') if p[1]=='Footprint'][0][2]
    print('==',lib,s,len(ps),'fp=',fp, 'hidden:',[p['num'] for p in ps if p['hidden']])
    if len(ps)<=50: print('  ', ' '.join(f"{p['num']}:{p['name']}:{p['type'][:5]}@{p['x']:g},{p['y']:g},{p['a']}" for p in ps))
