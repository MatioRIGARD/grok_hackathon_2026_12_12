
import copy, os
from sx import *
STD='/usr/share/kicad/symbols'
_cache={}
def load_lib(name):
    if name not in _cache:
        tree=parse(open(f'{STD}/{name}.kicad_sym').read())[0]
        _cache[name]={e[1]:e for e in tree if isinstance(e,list) and e[0]=='symbol'}
    return _cache[name]
def get_symbol(libname, sym):
    syms=load_lib(libname); node=copy.deepcopy(syms[sym])
    ext=find1(node,'extends')
    if ext:
        parent=get_symbol(libname, ext[1])
        pname=parent[1]
        props={p[1]:p for p in find(node,'property')}
        new=[ 'symbol', Q(sym)]
        for e in parent[2:]:
            if isinstance(e,list) and e[0]=='property' and e[1] in props: new.append(props.pop(e[1]))
            elif isinstance(e,list) and e[0]=='symbol':
                e=copy.deepcopy(e); e[1]=Q(e[1].replace(pname, sym, 1)); new.append(e)
            else: new.append(e)
        for p in props.values(): new.insert(len([x for x in new if not isinstance(x,list) or x[0]!='symbol'])-0, p)
        node=new
    return node
def pins_of(node, unit=1):
    name=node[1]; out=[]
    for s in find(node,'symbol'):
        parts=s[1].rsplit('_',2)
        u=int(parts[-2])
        if u not in (0,unit): continue
        for p in find(s,'pin'):
            at=find1(p,'at'); ln=find1(p,'length')
            hidden = ('hide' in p) or any(isinstance(e,list) and e[0]=='hide' and e[1]=='yes' for e in p)
            out.append(dict(type=p[1], x=float(at[1]), y=float(at[2]), a=int(float(at[3])) if len(at)>3 else 0,
                 L=float(ln[1]), name=str(find1(p,'name')[1]), num=str(find1(p,'number')[1]), hidden=hidden))
    return out
