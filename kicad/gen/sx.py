
import re
class Q(str):
    pass
_tok = re.compile(r'\s*(?:(\()|(\))|"((?:[^"\\]|\\.)*)"|([^\s()"]+))')
def parse(s):
    stack=[[]]; pos=0; n=len(s)
    while pos<n:
        m=_tok.match(s,pos)
        if not m:
            if s[pos:].strip()=='' : break
            raise ValueError(s[pos:pos+50])
        pos=m.end()
        if m.group(1): stack.append([])
        elif m.group(2):
            x=stack.pop(); stack[-1].append(x)
        elif m.group(3) is not None: stack[-1].append(Q(m.group(3).replace('\\"','"').replace('\\\\','\\')))
        elif m.group(4) is not None: stack[-1].append(m.group(4))
    return stack[0]
def esc(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
def dump(x, ind=0):
    if isinstance(x, Q): return esc(x)
    if isinstance(x, str): return x
    if isinstance(x,(int,float)): return fmt(x)
    simple = all(not isinstance(e,list) for e in x)
    if simple: return '('+' '.join(dump(e) for e in x)+')'
    out='('+' '.join(dump(e) for e in x if not isinstance(e,list))
    for e in x:
        if isinstance(e,list): out+='\n'+'\t'*(ind+1)+dump(e,ind+1)
    return out+'\n'+'\t'*ind+')' if any(isinstance(e,list) for e in x) else out+')'
def fmt(v):
    if isinstance(v,int): return str(v)
    s=('%.4f'%v).rstrip('0').rstrip('.')
    return '0' if s in('-0','') else s
def find(node, key):
    return [e for e in node if isinstance(e,list) and e and e[0]==key]
def find1(node,key):
    r=find(node,key); return r[0] if r else None
