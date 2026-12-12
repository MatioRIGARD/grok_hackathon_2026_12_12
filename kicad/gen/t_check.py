
import sys; sys.path.insert(0,'/workspace/projects/orbe/kicad/gen')
from design import head, base, micring
for f in (head,base,micring):
    P=f(); P.annotate(); e=P.check(); print(P.name, len([p for p in P.parts]), 'errs', len(e)); [print('  ',x) for x in e[:40]]
