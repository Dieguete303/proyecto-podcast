import subprocess
from PIL import Image
FONT="DejaVu Sans"
def act(name, nodes, edges):
    s=f'''digraph G{{ rankdir=TB; nodesep=0.25; ranksep=0.28; splines=true;
 node [fontname="{FONT}", fontsize=10, margin="0.10,0.05"]; edge [fontname="{FONT}", fontsize=9, arrowsize=0.6, color="#333333"];\n'''
    for nid,(kind,actor,text) in nodes.items():
        text=text.replace('\\n','\\n')
        if kind=='start': s+=f'{nid} [shape=circle, style=filled, fillcolor="#111111", label="", width=0.22, fixedsize=true];\n'
        elif kind=='end': s+=f'{nid} [shape=doublecircle, style=filled, fillcolor="#111111", label="", width=0.18, fixedsize=true];\n'
        elif kind=='dec': s+=f'{nid} [shape=diamond, style=filled, fillcolor="#fff7d6", color="#8a6d00", label="{text}", margin="0.02,0.02"];\n'
        else:
            k='sis' if actor=='sis' else 'usr'
            col={'sis':'"#e8eef5"','usr':'"#f3ecfb"'}[k]; bc={'sis':'"#44546a"','usr':'"#611bb8"'}[k]
            who={'sis':'Sistema','usr':actor}[actor] if actor in('sis',) else actor
            s+=f'{nid} [shape=box, style="rounded,filled", fillcolor={col}, color={bc}, label=<<B>{WHO[nid]}</B><BR/>{text.replace(chr(92)+"n","<BR/>")}>];\n'
    for e in edges:
        a,b=e[0],e[1]; l=e[2] if len(e)>2 else ''
        s+=f'{a} -> {b}'+(f' [label=" {l}"]' if l else '')+';\n'
    s+='}\n'
    open(name+'.dot','w').write(s)
    subprocess.run(['dot','-Tpng','-Gdpi=220',name+'.dot','-o',name+'.png'],check=True)
    im=Image.open(name+'.png'); print(name, round(im.width/220,2),'x',round(im.height/220,2),'in')

WHO={}
def N(d,nid,kind,actor,text=''):
    d[nid]=(kind,actor,text); WHO[nid]=actor if actor!='sis' else 'Sistema'

# --- Actividad 1
n={}
N(n,'s','start','')
N(n,'p1','act','Podcaster','Crear episodio')
N(n,'s2','act','sis','Crear episodio en Borrador y\\nasignar escaleta base')
N(n,'p2','act','Podcaster','Seleccionar nuevo estado')
N(n,'d1','dec','','¿Transición\\nválida?')
N(n,'s3','act','sis','Rechazar el cambio y mostrar\\nla transición válida')
N(n,'d2','dec','','¿Nuevo estado =\\nListo para publicar?')
N(n,'d3','dec','','¿Audio y notas\\nadjuntos?')
N(n,'s4','act','sis','Mostrar error indicando\\nqué elemento falta')
N(n,'s5','act','sis','Actualizar estado y registrar\\nfecha y usuario en el historial')
N(n,'d4','dec','','¿Estado =\\nListo para publicar?')
N(n,'p3','act','Podcaster','Confirmar publicación\\ninmediata o programada')
N(n,'s6','act','sis','Publicar el episodio y\\nnotificar a los suscriptores')
N(n,'e','end','')
act('act1',n,[('s','p1'),('p1','s2'),('s2','p2'),('p2','d1'),('d1','s3','No'),('s3','p2'),('d1','d2','Sí'),('d2','d3','Sí'),('d2','s5','No'),('d3','s4','No'),('s4','p2'),('d3','s5','Sí'),('s5','d4'),('d4','p2','No'),('d4','p3','Sí'),('p3','s6'),('s6','e')])

# --- Actividad 2
n={}
N(n,'s','start','')
N(n,'o1','act','Oyente','Iniciar sesión')
N(n,'o2','act','Oyente','Seleccionar nivel de suscripción')
N(n,'o3','act','Oyente','Confirmar suscripción simulada')
N(n,'s2','act','sis','Activar la suscripción sin\\nrealizar ningún cargo real')
N(n,'s3','act','sis','Asignar rol de Suscriptor\\ncon el nivel elegido')
N(n,'o4','act','Suscriptor','Seleccionar un episodio\\nen acceso anticipado')
N(n,'d1','dec','','¿Suscripción\\nactiva?')
N(n,'d2','dec','','¿Nivel\\nsuficiente?')
N(n,'s4','act','sis','Denegar la reproducción e\\nindicar el nivel necesario')
N(n,'s5','act','sis','Permitir la reproducción y\\nregistrar la reproducción')
N(n,'e','end','')
act('act2',n,[('s','o1'),('o1','o2'),('o2','o3'),('o3','s2'),('s2','s3'),('s3','o4'),('o4','d1'),('d1','s4','No'),('d1','d2','Sí'),('d2','s4','No'),('d2','s5','Sí'),('s5','e'),('s4','e')])

# --- Actividad 3
n={}
N(n,'s','start','')
N(n,'o1','act','Oyente','Acceder al formulario de sugerencias')
N(n,'o2','act','Oyente','Escribir y enviar la propuesta')
N(n,'d1','dec','','¿Sesión iniciada y\\ncontenido válido?')
N(n,'s2','act','sis','Mostrar error de validación')
N(n,'s3','act','sis','Almacenar la propuesta asociada\\nal usuario y notificarla en el\\npanel de administración')
N(n,'p1','act','Podcaster','Revisar comentarios y\\nsugerencias en el panel')
N(n,'d2','dec','','¿Infringe las\\nnormas?')
N(n,'p3','act','Podcaster','Mantener visible')
N(n,'p2','act','Podcaster','Elegir ocultar o eliminar')
N(n,'s5','act','sis','Ocultar o eliminar del\\nlistado público')
N(n,'e','end','')
act('act3',n,[('s','o1'),('o1','o2'),('o2','d1'),('d1','s2','No'),('d1','s3','Sí'),('s3','p1'),('p1','d2'),('d2','p3','No'),('d2','p2','Sí'),('p2','s5'),('s2','e'),('p3','e'),('s5','e')])
