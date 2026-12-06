import subprocess, html
from PIL import Image
from common import *
YEL=('#fff7d6','#8a6d00'); GR=(GRY,'#44546a'); STUB=('#f2f2f2','#888888')
def e(s): return html.escape(s,quote=False)
def run(name,s,eng='dot'):
    open(name+'.dot','w').write(s)
    cmd=[eng]+(['-n'] if eng=='neato' else [])+['-Tpng','-Gdpi=200',name+'.dot','-o',name+'.png']
    subprocess.run(cmd,check=True)
    im=Image.open(name+'.png'); print(name,round(im.width/200,2),'x',round(im.height/200,2))
def wrap(op,limit=44):
    if len(op)<=limit or ', ' not in op: return e(op)
    parts=op.split(', '); lines=[]; cur=parts[0]
    for p in parts[1:]:
        if len(cur)+2+len(p)>limit: lines.append(cur+','); cur='    '+p
        else: cur+=', '+p
    lines.append(cur)
    return '<BR ALIGN="LEFT"/>'.join(e(l).replace('    ','&nbsp;&nbsp;&nbsp;&nbsp;') for l in lines)
def C(name,attrs=(),ops=(),stereo=None,abstract=False,fill=LIL,border=PUR):
    return cls(name,[e(a) for a in attrs],[wrap(o) for o in ops],stereo,abstract,fill,border)
def stub(n,st,label=None): return f'{n} [label='+cls(label or n,[],[],stereo=st,fill=STUB[0],border=STUB[1])+'];\n'
def assoc(a,b,l,m1,m2,extra=''):
    return f'{a} -> {b} [label="{l}", taillabel="{m1}", headlabel="{m2}", arrowhead=vee, labeldistance=1.7, fontsize=9{extra}];\n'
def inh(child,parent): return f'{parent} -> {child} [dir=back, arrowtail=onormal, arrowhead=none];\n'
H='digraph G{ rankdir=TB; nodesep=0.3; ranksep=0.65; splines=true; compound=true; node [shape=plaintext]; '+HDR('')

