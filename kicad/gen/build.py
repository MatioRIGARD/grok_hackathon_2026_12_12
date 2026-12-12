
import sys, os, json, pickle
sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
from design import head, base, micring, hall, ledring
from sch import write_project
from customlib import CUSTOM, custom_footprints
from sx import dump, Q
K='/workspace/projects/orbe/kicad'
PRJ='$'+'{KIPRJMOD}'
os.makedirs(f'{K}/lib/orbe.pretty',exist_ok=True)
from customlib import power_symbol
PW=['VSYS','3V3','3V3_CAM','3V3_DISP','3V3_MIC','VSYS_MIC','AVDD_2V8','DVDD_1V2','VSYS_AMP','VBUS','VBAT','3V3_B','VMOT','VSYS_RING','TMC_5V']
lib=['kicad_symbol_lib',['version','20241209'],['generator',Q('orbe_gen')],['generator_version',Q('9.0')]]+list(CUSTOM.values())+[power_symbol(n) for n in PW]
open(f'{K}/lib/orbe.kicad_sym','w').write(dump(lib)+'\n')
for n,t in custom_footprints().items(): open(f'{K}/lib/orbe.pretty/{n}.kicad_mod','w').write(t)
sub={'head':head,'base':base,'micring':micring,'hall':hall,'ledring':ledring}
res={}
for d,f in sub.items():
    P=f()
    out=f'{K}/{d}'
    P.readme=P.title+'\nProjet genere par kicad/gen/build.py (source unique). Voir kicad/README.md. HYP = hypothese a confirmer.'
    errs,gn,papers=write_project(P,out)
    pro={"meta":{"filename":f"{P.name}.kicad_pro","version":3},"sheets":[[sh.sheet_uuid,sh.name] for sh in P.sheets],"text_variables":{}}
    if not os.path.exists(f'{out}/{P.name}.kicad_pro'): json.dump(pro,open(f'{out}/{P.name}.kicad_pro','w'),indent=2)
    open(f'{out}/sym-lib-table','w').write(f'(sym_lib_table\n  (version 7)\n  (lib (name "orbe")(type "KiCad")(uri "{PRJ}/../lib/orbe.kicad_sym")(options "")(descr "orbe custom"))\n)\n')
    open(f'{out}/fp-lib-table','w').write(f'(fp_lib_table\n  (version 7)\n  (lib (name "orbe")(type "KiCad")(uri "{PRJ}/../lib/orbe.pretty")(options "")(descr "orbe custom"))\n)\n')
    res[d]=dict(name=P.name,errs=errs,papers=papers,nparts=len(P.parts))
    pickle.dump(P,open(f'{K}/gen/_{d}.pkl','wb'))
print(json.dumps(res,indent=1))
