from lib import *
import subprocess
# ---------- Vista general (paquetes con sus clases) ----------
def pkg(n,items,cols=1,pat=()):
    rows=''
    it=list(items)
    for i in range(0,len(it),cols):
        cells=''.join(f'<TD ALIGN="LEFT" BGCOLOR="{YEL[0] if x in pat else "white"}" BORDER="0">{e(x)}</TD>' for x in it[i:i+cols])
        rows+=f'<TR>{cells}</TR>'
    return f'{n} [shape=tab, style=filled, fillcolor="{LIL}", color="{PUR}", margin="0.12,0.08", label=<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2"><TR><TD COLSPAN="{cols}"><B>{n}</B></TD></TR>{rows}</TABLE>>];\n'
pat=('Episodio','EstadoEpisodio (+8 estados)')
s='digraph G{ rankdir=TB; nodesep=0.5; ranksep=0.75; splines=true; '+HDR('')
s+=pkg('controladores_web',['«boundary» InterfazWeb'])
s+=pkg('gestores',['«control» ControlAcceso','«control» GestorEpisodios','«control» GestorEscaleta','«control» GestorSuscripciones','«control» GestorComunidad','«control» GestorMetricas','«control» GestorNotificaciones'])
s+=pkg('dominio',['Usuario','Oyente','Suscriptor','Podcaster','Suscripcion','NivelSuscripcion','Notificacion','Episodio','EstadoEpisodio (+8 estados)','Escaleta','BloqueEscaleta','CambioEstado','Comentario','Sugerencia','Reproduccion'],2,pat)
s+=pkg('repositorios',['«interface» RepositorioUsuarios','«interface» RepositorioEpisodios','«interface» RepositorioSuscripciones','«interface» RepositorioComunidad','«interface» RepositorioNotificaciones','«interface» RepositorioReproducciones','«interface» RepositorioArchivos'])
s+=pkg('repositorios_mysql',['6 clases Repositorio…MySQL'])
s+=pkg('almacen_archivos',['RepositorioArchivosDisco'])
s+='edge [style=dashed, arrowhead=vee, fontsize=9];\ncontroladores_web -> gestores [label="usa"];\ngestores -> repositorios [label="usa"];\ngestores -> dominio [label="usa"];\nrepositorios -> dominio [label="usa"];\nrepositorios_mysql -> repositorios [arrowhead=onormal, label="implementa"];\nalmacen_archivos -> repositorios [arrowhead=onormal, label="implementa"];\n'
s+='{rank=same; gestores; dominio}\n}\n'
run('f_gen',s)

# ---------- Paquetes (capas) ----------
def pk(n,sub,x,y,w,h,fill=LIL,col=PUR):
    return f'{n} [shape=tab, style=filled, fillcolor="{fill}", color="{col}", fixedsize=true, width={w/72}, height={h/72}, pos="{x},{y}!", label=<<B>{n}</B><BR/><FONT POINT-SIZE="8">{sub}</FONT>>];\n'
def layer(n,label,x,y,w,h):
    return f'{n} [shape=box, style="dashed,rounded", color="#777777", fixedsize=true, width={w/72}, height={h/72}, pos="{x},{y}!", label=<<FONT POINT-SIZE="10">{label}</FONT>>, labelloc=t];\n'
s='digraph G{ splines=true; '+HDR('')
s+=layer('L1','Capa de presentación',175,445,340,110)+layer('L2','Capa de lógica de negocio',175,315,340,100)+layer('L3','Capa de acceso a datos',175,140,340,200)
s+=pk('vistas','plantillas HTML, CSS, Bootstrap',100,430,150,44)+pk('controladores_web','scripts PHP de entrada',255,430,150,44)
s+=pk('gestores','ControlAcceso, GestorEpisodios, GestorEscaleta,<BR/>GestorSuscripciones, GestorComunidad,<BR/>GestorMetricas, GestorNotificaciones',175,300,320,58)
s+=pk('repositorios','interfaces Repositorio*',175,195,190,44)+pk('repositorios_mysql','implementaciones PDO / MySQL',100,85,150,44)+pk('almacen_archivos','implementación en disco',255,85,150,44)
s+=pk('dominio','entidades, roles y<BR/>estados del episodio',420,300,110,62,'#fff7d6','#8a6d00')
s+='edge [style=dashed, arrowhead=vee, fontsize=8];\ncontroladores_web -> vistas [label="renderiza"];\ncontroladores_web -> gestores [label="usa"];\ngestores -> repositorios [label="usa"];\ngestores -> dominio [label="usa"];\nrepositorios -> dominio [label="usa"];\nrepositorios_mysql -> repositorios [arrowhead=onormal, label="implementa"];\nalmacen_archivos -> repositorios [arrowhead=onormal, label="implementa"];\n}\n'
run('f1',s,'neato')

# ---------- Componentes (vertical) ----------
def comp(n,label,sub,x,y,w=170,h=48):
    return f'{n} [shape=component, style=filled, fillcolor="{LIL}", color="{PUR}", fixedsize=true, width={w/72}, height={h/72}, pos="{x},{y}!", label=<<B>{label}</B><BR/><FONT POINT-SIZE="8">{sub}</FONT>>];\n'
def ball(n,l,x,y,dx=45):
    return f'{n} [shape=circle, style=filled, fillcolor="#fffbd1", color="{PUR}", fixedsize=true, width=0.22, label="", pos="{x},{y}!"];\n{n}_t [shape=plaintext, pos="{x+dx},{y}!", fixedsize=true, width=1.1, height=0.3, label=<<FONT POINT-SIZE="8">{l}</FONT>>];\n'
s='digraph G{ splines=true; '+HDR('')
s+=f'CL [shape=box, style="dashed,rounded", color="#777777", fixedsize=true, width={250/72}, height={380/72}, pos="170,225!", label=<<FONT POINT-SIZE="10">Aplicación web (PHP)</FONT>>, labelloc=t];\n'
s+=comp('Navegador','Navegador','HTML, CSS, Bootstrap',170,500)
s+=comp('Controladores','Controladores web','scripts PHP',170,380)+comp('Gestores','Gestores','lógica de negocio',170,255)+comp('Repositorios','Repositorios','acceso a datos',170,105)
s+=comp('MySQL','Base de datos','MySQL',400,140,150)+comp('Audio','Almacén de audio','ficheros en disco',400,50,150)
s+=ball('b1','HTTPS',170,440,60)+ball('b2','API de gestores',170,318,75)+ball('b3','API de repositorios',170,180,85)+ball('b4','SQL (PDO)',285,140,0).replace('pos="285,160!"','pos="285,160!"')+ball('b5','Ficheros',285,50,0)
s=s.replace('b4_t [shape=plaintext, pos="285,140!"','b4_t [shape=plaintext, pos="285,160!"').replace('b5_t [shape=plaintext, pos="285,50!"','b5_t [shape=plaintext, pos="285,70!"')
s+='edge [arrowhead=none];\nControladores -> b1; Gestores -> b2; Repositorios -> b3; MySQL -> b4; Audio -> b5;\nedge [style=dashed, arrowhead=vee];\nNavegador -> b1; Controladores -> b2; Gestores -> b3; Repositorios -> b4; Repositorios -> b5;\n}\n'
run('f2',s,'neato')

# ---------- Despliegue (vertical) ----------
def node3(title,sub,arts):
    rows=''.join(f'<TR><TD PORT="{p}" BORDER="1" BGCOLOR="{LIL}" COLOR="{PUR}" CELLPADDING="4">{t}</TD></TR>' for p,t in arts)
    return f'<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="6"><TR><TD><B>{title}</B>{('<BR/><FONT POINT-SIZE="8">'+sub+'</FONT>') if sub else ''}</TD></TR>{rows}</TABLE>>'
s='digraph G{ rankdir=TB; nodesep=0.5; ranksep=0.9; '+HDR('')
s+=f'N1 [shape=box3d, color="{PUR}", margin="0.15,0.1", label={node3("«dispositivo» Equipo del usuario","PC o móvil",[("nav","Navegador web<BR/><FONT POINT-SIZE=\'8\'>HTML, CSS, Bootstrap</FONT>")])}];\n'
s+=f'N2 [shape=box3d, color="{PUR}", margin="0.15,0.1", label={node3("«servidor web» Apache + PHP","Alojamiento web",[("app","aplicacion_web<BR/><FONT POINT-SIZE=\'8\'>controladores, gestores, dominio, repositorios</FONT>"),("aud","almacen_audio/<BR/><FONT POINT-SIZE=\'8\'>ficheros de audio</FONT>")])}];\n'
s+=f'N3 [shape=box3d, color="{PUR}", margin="0.15,0.1", label={node3("«servidor de base de datos» MySQL","",[("bd","podcast_db<BR/><FONT POINT-SIZE=\'8\'>tablas del sistema</FONT>")])}];\n'
s+='N1:nav -> N2:app [dir=both, label="  HTTPS", arrowhead=vee, arrowtail=vee];\nN2:app -> N3:bd [dir=both, label="  TCP/IP (MySQL)", arrowhead=vee, arrowtail=vee];\n}\n'
run('f3',s)

# ---------- Estados ----------
s='digraph G{ rankdir=TB; compound=true; nodesep=0.5; ranksep=0.5; splines=true; '+HDR('')
st=lambda n,l: f'{n} [shape=box, style="rounded,filled", fillcolor="{LIL}", color="{PUR}", label="{l}", margin="0.14,0.08"];\n'
s+='ini [shape=circle, style=filled, fillcolor="#111111", label="", width=0.2, fixedsize=true];\nfin [shape=doublecircle, style=filled, fillcolor="#111111", label="", width=0.16, fixedsize=true];\n'
s+='subgraph cluster_prod{ label="En producción"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'+st('B','Borrador')+st('P','Planificado')+st('G','Grabado')+st('E','En edición')+st('L','Listo para publicar')+'}\n'
s+=st('Pub','Publicado')+st('R','Retirado')+st('C','Cancelado')
s+='ini -> B [label="crear / asignar escaleta base"];\nB -> P [label="avanzar"]; P -> G [label="avanzar"]; G -> E [label="avanzar"];\nE -> L [label="avanzar [audio ∧ notas]"];\nE -> E [label="avanzar [falta audio o notas]\\n/ mostrar error"];\nL -> E [label="devolverAEdicion", constraint=false];\nL -> L [label="programar(fecha)\\n[fecha > ahora]"];\nL -> Pub [label="publicar [audio ∧ notas]\\n/ registrar y notificar"];\nL -> Pub [label="fechaProgramada alcanzada\\n[fechaProgramada ≤ ahora]", constraint=false];\nPub -> R [label="despublicar"]; R -> Pub [label="republicar [audio ∧ notas]", constraint=false];\nB -> C [ltail=cluster_prod, label="cancelar [no publicado]"];\nC -> fin;\n}\n'
run('f7',s)
