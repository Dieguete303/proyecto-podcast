from lib import *
import re
def enum(n,lits,fill=LIL,border=PUR):
    rows=''.join(f'<TR><TD ALIGN="LEFT" BORDER="0">{x}</TD></TR>' for x in lits)
    return f'<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2" BGCOLOR="{fill}" COLOR="{border}"><TR><TD><FONT POINT-SIZE="8">«enumeration»</FONT></TD></TR><TR><TD><B>{n}</B></TD></TR><HR/>{rows}</TABLE>>'
def plain(a,b,l,m1,m2,extra=''):
    return f'{a} -> {b} [label="{l}", taillabel="{m1}", headlabel="{m2}", arrowhead=none, labeldistance=1.7, fontsize=9{extra}];\n'
ESTADOS=['BORRADOR','PLANIFICADO','GRABADO','EN_EDICION','LISTO_PARA_PUBLICAR','PUBLICADO','RETIRADO','CANCELADO']
EVENTOS=['AVANZAR','DEVOLVER_A_EDICION','PROGRAMAR','PUBLICAR','LLEGA_FECHA','DESPUBLICAR','REPUBLICAR','CANCELAR']
# ===== ANÁLISIS: modelo de dominio (sin tipos, compacto) =====
s='digraph G{ rankdir=TB; nodesep=0.15; ranksep=0.4; splines=true; node [shape=plaintext]; '+HDR('')
s+='Usuario [label='+C('Usuario',['-nombre','-correo','-claveHash','-fechaRegistro'])+'];\n'
s+='Rol [label='+enum('Rol',['OYENTE','SUSCRIPTOR','PODCASTER'])+'];\n'
s+='Suscripcion [label='+C('Suscripcion',['-fechaAlta','-fechaFin','-activa'])+'];\n'
s+='Nivel [label='+C('NivelSuscripcion',['-nombre','-descripcion','-rango'])+'];\n'
s+='Notif [label='+C('Notificacion',['-mensaje','-fecha','-leida'])+'];\n'
s+='Episodio [label='+C('Episodio',['-titulo','-descripcion','-audio','-notasPrograma','-accesoAnticipado','-fechaProgramada'])+'];\n'
s+='Estado [label='+enum('EstadoEpisodio',ESTADOS,YEL[0],YEL[1])+'];\n'
s+='Escaleta [label='+C('Escaleta')+'];\n'
s+='Bloque [label='+C('BloqueEscaleta',['-titulo','-descripcion','-duracionMin','-orden'])+'];\n'
s+='Cambio [label='+C('CambioEstado',['-fecha'])+'];\n'
s+='Comentario [label='+C('Comentario',['-texto','-fecha','-visible'])+'];\n'
s+='Sugerencia [label='+C('Sugerencia',['-texto','-fecha','-visible'])+'];\n'
s+='Repro [label='+C('Reproduccion',['-fecha'])+'];\n'
s+=plain('Usuario','Rol','rol','1','1')+plain('Usuario','Suscripcion','contrata','1','0..*')+plain('Suscripcion','Nivel','es de nivel','0..*','1')+plain('Episodio','Nivel','nivel mínimo','0..*','0..1')
s+=plain('Episodio','Estado','estado','1','1')
s+=plain('Episodio','Escaleta','tiene','1','1',', dir=both, arrowtail=diamond')+plain('Escaleta','Bloque','bloques {ordenados}','1','0..*',', dir=both, arrowtail=diamond')+plain('Episodio','Cambio','historial','1','0..*',', dir=both, arrowtail=diamond')
s+=plain('Cambio','Estado','anterior y nuevo','0..*','2')+plain('Cambio','Usuario','autor','0..*','1')
s+=plain('Comentario','Episodio','sobre','0..*','1')+plain('Comentario','Usuario','autor','0..*','1')+plain('Sugerencia','Usuario','autor','0..*','1')
s+=plain('Repro','Episodio','de','0..*','1')+plain('Repro','Usuario','realizada por','0..*','1')+plain('Notif','Usuario','destinatario','0..*','1')
s+='}\n'
run('a_dom',s)
# ===== paquetes (solo dependencias) =====
def pk(n,sub,x,y,w,h,fill=LIL,col=PUR):
    return f'{n} [shape=tab, style=filled, fillcolor="{fill}", color="{col}", fixedsize=true, width={w/72}, height={h/72}, pos="{x},{y}!", label=<<B>{n}</B><BR/><FONT POINT-SIZE="8">{sub}</FONT>>];\n'
def layer(n,label,x,y,w,h): return f'{n} [shape=box, style="dashed,rounded", color="#777777", fixedsize=true, width={w/72}, height={h/72}, pos="{x},{y}!", label=<<FONT POINT-SIZE="10">{label}</FONT>>, labelloc=t];\n'
s='digraph G{ splines=true; '+HDR('')
s+=layer('L1','Capa de presentación',175,460,340,110)+layer('L2','Capa de lógica de negocio',175,325,340,120)+layer('L3','Capa de acceso a datos',175,140,340,200)
s+=pk('vistas','plantillas HTML, CSS, Bootstrap',100,445,150,44)+pk('controladores_web','scripts PHP de entrada',255,445,150,44)
s+=pk('gestores','ControlAcceso, GestorEpisodios, GestorEscaleta,<BR/>GestorSuscripciones, GestorComunidad, GestorMetricas,<BR/>GestorNotificaciones, RegistroHistorial,<BR/>NotificadorSuscriptores',175,305,320,72)
s+=pk('repositorios','interfaces Repositorio*',175,195,190,44)+pk('repositorios_mysql','implementaciones PDO / MySQL',100,85,150,44)+pk('almacen_archivos','implementación en disco',255,85,150,44)
s+=pk('dominio','entidades, enumeraciones,<BR/>TablaTransiciones y<BR/>ObservadorEpisodio',425,305,120,70,'#fff7d6','#8a6d00')
s+='edge [style=dashed, arrowhead=vee, fontsize=8];\ncontroladores_web -> vistas [label="usa"];\ncontroladores_web -> gestores [label="usa"];\ngestores -> repositorios [label="usa"];\ngestores -> dominio [label="usa"];\nrepositorios -> dominio [label="usa"];\nrepositorios_mysql -> repositorios [label="usa"];\nalmacen_archivos -> repositorios [label="usa"];\n}\n'
run('f1',s,'neato')
# ===== vistas de clases =====
UIOPS=['+recibirAccion(accion: String, datos: Map<String,String>): void','+mostrarVista(vista: String, datos: Map<String,Object>): void']
s=H+'subgraph cluster_d{ label="«paquete» dominio (vista A: usuarios y suscripciones)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Usuario [label='+C('Usuario',['-id: int','-nombre: String','-correo: String','-claveHash: String','-fechaRegistro: Date'],['+verificarClave(clave: String): bool','+cambiarRol(nuevo: Rol): void'])+'];\n'
s+='Rol [label='+enum('Rol',['OYENTE','SUSCRIPTOR','PODCASTER'])+'];\n'
s+='Suscripcion [label='+C('Suscripcion',['-fechaAlta: Date','-fechaFin: Date','-activa: bool'],['+cubre(nivel: NivelSuscripcion): bool'])+'];\n'
s+='Nivel [label='+C('NivelSuscripcion',['-nombre: String','-descripcion: String','-rango: int'])+'];\n'
s+='Notif [label='+C('Notificacion',['-mensaje: String','-fecha: DateTime','-leida: bool'])+'];\n}\n'
s+=assoc('Usuario','Rol','rol','1','1')+assoc('Usuario','Suscripcion','contrata','1','0..*')+assoc('Suscripcion','Nivel','es de nivel','0..*','1')+assoc('Notif','Usuario','destinatario','0..*','1')
s+='{rank=same; Rol; Suscripcion; Notif}\n}\n'
run('dA',s)
s=H.replace('rankdir=TB','rankdir=LR').replace('nodesep=0.3','nodesep=0.25').replace('ranksep=0.65','ranksep=0.8')+'subgraph cluster_d{ label="«paquete» dominio (vista B: episodios, estados y observadores)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Episodio [label='+C('Episodio',['-titulo: String','-descripcion: String','-audio: String','-notasPrograma: String','-accesoAnticipado: bool','-fechaProgramada: DateTime'],['+aplicar(evento: EventoEpisodio, ahora: DateTime, autor: Usuario): void','+tieneAudioYNotas(): bool','+adjuntar(o: ObservadorEpisodio): void','+quitar(o: ObservadorEpisodio): void','-notificar(c: CambioEstado): void'],fill=YEL[0],border=YEL[1])+'];\n'
s+='Obs [label='+C('ObservadorEpisodio',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],stereo='interface',fill=YEL[0],border=YEL[1])+'];\n'
s+='Estado [label='+enum('EstadoEpisodio',ESTADOS)+'];\n'
s+='Evento [label='+enum('EventoEpisodio',EVENTOS)+'];\n'
s+='Tabla [label='+C('TablaTransiciones',[],['+siguiente(origen: EstadoEpisodio, evento: EventoEpisodio): EstadoEpisodio [0..1]','+exigeAudioYNotas(origen: EstadoEpisodio, evento: EventoEpisodio): bool'])+'];\n'
s+='Escaleta [label='+C('Escaleta',[],['+duracionTotal(): int','+añadirBloque(b: BloqueEscaleta): void','+mover(b: BloqueEscaleta, pos: int): void','+eliminarBloque(b: BloqueEscaleta): void'])+'];\n'
s+='Bloque [label='+C('BloqueEscaleta',['-titulo: String','-descripcion: String','-duracionMin: int','-orden: int'])+'];\n'
s+='Cambio [label='+C('CambioEstado',['-fecha: DateTime'])+'];\n}\n'
s+=stub('Usuario','vista A')+stub('Nivel','vista A','NivelSuscripcion')
s+=assoc('Episodio','Estado','estado','1','1')+assoc('Episodio','Escaleta','tiene','1','1',', arrowtail=diamond, dir=both')+assoc('Escaleta','Bloque','bloques {ordenados}','1','0..*',', arrowtail=diamond, dir=both')
s+=assoc('Episodio','Cambio','historial','1','0..*',', arrowtail=diamond, dir=both')+assoc('Episodio','Nivel','nivel mínimo','0..*','0..1')
s+=assoc('Episodio','Obs','observadores','1','0..*')
s+=assoc('Cambio','Estado','estadoAnterior','0..*','1')+assoc('Cambio','Estado','estadoNuevo','0..*','1')+assoc('Cambio','Usuario','autor','0..*','1')
s+='Episodio -> Tabla [style=dashed, arrowhead=vee, label="usa"];\nTabla -> Evento [style=dashed, arrowhead=vee, label="usa"];\n}\n'
run('dB',s)
s=H.replace('nodesep=0.3','nodesep=0.5')+'subgraph cluster_d{ label="«paquete» dominio (vista C: comunidad y reproducciones)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Comentario [label='+C('Comentario',['-texto: String','-fecha: DateTime','-visible: bool'],['+ocultar(): void'])+'];\n'
s+='Sugerencia [label='+C('Sugerencia',['-texto: String','-fecha: DateTime','-visible: bool'],['+ocultar(): void'])+'];\n'
s+='Repro [label='+C('Reproduccion',['-fecha: DateTime'])+'];\n}\n'
s+=stub('Episodio','vista B')+stub('Usuario','vista A')
s+=assoc('Comentario','Episodio','sobre','0..*','1')+assoc('Comentario','Usuario','autor','0..*','1')+assoc('Sugerencia','Usuario','autor','0..*','1')+assoc('Repro','Episodio','de','0..*','1')+assoc('Repro','Usuario','realizada por','0..*','1')
s+='{rank=same; Comentario; Sugerencia; Repro}\n{rank=same; Episodio; Usuario}\n}\n'
run('dC',s)
G={'ControlAcceso':['+registrar(nombre: String, correo: String, clave: String): Usuario','+autenticar(correo: String, clave: String): Usuario','+cerrarSesion(u: Usuario): void','+modificarCredenciales(u: Usuario, correo: String, clave: String): void','+comprobarPermiso(u: Usuario, funcion: String): bool','+puedeReproducir(u: Usuario, ep: Episodio): bool'],
'GestorEpisodios':['+crear(titulo: String, autor: Usuario): Episodio','+cambiarEstado(id: int, evento: EventoEpisodio, autor: Usuario): void','+adjuntarAudioYNotas(id: int, audio: String, notas: String): void','+historial(id: int): List<CambioEstado>','+progreso(): List<Episodio>','+reproducir(id: int, u: Usuario): String'],
'GestorEscaleta':['+añadirBloque(idEp: int, b: BloqueEscaleta): void','+editarBloque(idEp: int, b: BloqueEscaleta): void','+reordenar(idEp: int, b: BloqueEscaleta, pos: int): void','+eliminarBloque(idEp: int, b: BloqueEscaleta): void','+duracionTotal(idEp: int): int'],
'GestorSuscripciones':['+definirNivel(n: NivelSuscripcion): void','+suscribir(u: Usuario, n: NivelSuscripcion): Suscripcion','+cambiarNivel(u: Usuario, n: NivelSuscripcion): void','+cancelar(u: Usuario): void','+marcarAccesoAnticipado(idEp: int, n: NivelSuscripcion): void'],
'GestorComunidad':['+comentar(u: Usuario, idEp: int, texto: String): Comentario','+enviarSugerencia(u: Usuario, texto: String): Sugerencia','+ocultar(idItem: int): void','+eliminar(idItem: int): void'],
'GestorMetricas':['+registrarReproduccion(u: Usuario, idEp: int): void','+resumen(): Map<String,int>'],
'GestorNotificaciones':['+notificarPublicacion(ep: Episodio): void','+notificarSugerencia(s: Sugerencia): void']}
def gest(name,title,show,edges,rows):
    s=H.replace('ranksep=0.65','ranksep=0.8')
    s+='subgraph cluster_w{ label="«paquete» controladores_web"; style="rounded,dashed"; color="#777777"; fontsize=11;\nUI [label='+C('InterfazWeb',[],UIOPS,stereo='boundary')+'];\n}\n'
    s+='subgraph cluster_g{ label="'+title+'"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for n in show: s+=f'{n} [label='+C(n,[],G[n],stereo='control',fill=GR[0],border=GR[1])+'];\n'
    s+='}\n'
    for n in show: s+=assoc('UI',n,'','1','1',', labeldistance=1.3')
    for a,b in edges: s+=assoc(a,b,'','1','1')
    for r in rows: s+='{rank=same; '+'; '.join(r)+'}\n'
    s+='}\n'; run(name,s)
gest('dG1','«paquete» gestores (vista A)',['ControlAcceso','GestorEpisodios','GestorEscaleta'],[],[['ControlAcceso','GestorEpisodios','GestorEscaleta']])
gest('dG2','«paquete» gestores (vista B)',['GestorSuscripciones','GestorComunidad','GestorMetricas','GestorNotificaciones'],[('GestorComunidad','GestorNotificaciones')],[['GestorSuscripciones','GestorComunidad','GestorMetricas','GestorNotificaciones']])
s=H.replace('rankdir=TB','rankdir=LR').replace('ranksep=0.65','ranksep=0.9')
s+='subgraph cluster_g{ label="«paquete» gestores (vista C: observadores)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Reg [label='+C('RegistroHistorial',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],stereo='observer',fill=YEL[0],border=YEL[1])+'];\n'
s+='Not [label='+C('NotificadorSuscriptores',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],stereo='observer',fill=YEL[0],border=YEL[1])+'];\n}\n'
s+=stub('GestorEpisodios','control')+stub('GestorNotificaciones','control')+stub('Obs','interface','ObservadorEpisodio')+stub('RepoEp','interface','RepositorioEpisodios')
s+='Reg -> Obs [style=dashed, arrowhead=onormal];\nNot -> Obs [style=dashed, arrowhead=onormal];\n'
s+=assoc('Reg','RepoEp','','1','1')+assoc('Not','GestorNotificaciones','','1','1')
s+='GestorEpisodios -> Reg [style=dashed, arrowhead=vee, label="crea y adjunta"];\nGestorEpisodios -> Not [style=dashed, arrowhead=vee, label="crea y adjunta"];\n{rank=same; Reg; Not}\n}\n'
run('dG3',s)
R={'RepositorioUsuarios':['+buscarPorCorreo(correo: String): Usuario','+guardar(u: Usuario): void'],
'RepositorioEpisodios':['+obtener(id: int): Episodio','+guardar(ep: Episodio): void','+guardarCambio(c: CambioEstado): void','+historial(id: int): List<CambioEstado>','+listarProximos(): List<Episodio>'],
'RepositorioSuscripciones':['+activaDe(u: Usuario): Suscripcion','+guardar(s: Suscripcion): void','+niveles(): List<NivelSuscripcion>'],
'RepositorioComunidad':['+guardarComentario(c: Comentario): void','+guardarSugerencia(s: Sugerencia): void','+ocultar(idItem: int): void','+eliminar(idItem: int): void'],
'RepositorioNotificaciones':['+guardar(n: Notificacion): void','+pendientes(u: Usuario): List<Notificacion>'],
'RepositorioReproducciones':['+registrar(r: Reproduccion): void','+contar(idEp: int): int'],
'RepositorioArchivos':['+guardarAudio(idEp: int, datos: byte[]): String','+obtenerAudio(ruta: String): byte[]']}
IM={'RepositorioUsuarios':'RepositorioUsuariosMySQL','RepositorioEpisodios':'RepositorioEpisodiosMySQL','RepositorioSuscripciones':'RepositorioSuscripcionesMySQL','RepositorioComunidad':'RepositorioComunidadMySQL','RepositorioNotificaciones':'RepositorioNotificacionesMySQL','RepositorioReproducciones':'RepositorioReproduccionesMySQL','RepositorioArchivos':'RepositorioArchivosDisco'}
ded={'ControlAcceso':['RepositorioUsuarios','RepositorioSuscripciones'],'GestorEpisodios':['RepositorioEpisodios','RepositorioArchivos'],'GestorEscaleta':['RepositorioEpisodios'],'GestorSuscripciones':['RepositorioSuscripciones','RepositorioUsuarios'],'GestorComunidad':['RepositorioComunidad'],'GestorMetricas':['RepositorioReproducciones','RepositorioComunidad'],'GestorNotificaciones':['RepositorioNotificaciones','RepositorioUsuarios'],'RegistroHistorial':['RepositorioEpisodios']}
def repos(name,gest,ifs,extra=None):
    s='digraph G{ rankdir=LR; nodesep=0.2; ranksep=1.0; splines=true; node [shape=plaintext]; '+HDR('')
    for n in gest: s+=stub(n,'observer' if n=='RegistroHistorial' else 'control')
    s+='subgraph cluster_r{ label="«paquete» repositorios"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for n in ifs: s+=f'{n} [label='+C(n,[],R[n],stereo='interface')+'];\n'
    s+='}\n'
    if extra: s+=stub(extra,'interface')
    s+='subgraph cluster_m{ label="«paquete» repositorios_mysql / almacen_archivos"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for r in ifs: s+=stub(IM[r],'implementación')
    s+='}\n'
    for g in gest:
        for r in ded[g]:
            if r in ifs or r==extra: s+=f'{g} -> {r} [arrowhead=vee, headlabel="1", labeldistance=1.4, fontsize=9];\n'
    for r in ifs: s+=f'{r} -> {IM[r]} [dir=back, arrowtail=onormal, arrowhead=none, style=dashed];\n'
    s+='{rank=same; '+'; '.join(gest)+'}\n{rank=same; '+'; '.join(ifs+([extra] if extra else []))+'}\n{rank=same; '+'; '.join(IM[r] for r in ifs)+'}\n}\n'
    run(name,s)
repos('dR1',['ControlAcceso','GestorEpisodios','GestorEscaleta','GestorSuscripciones','RegistroHistorial'],['RepositorioUsuarios','RepositorioEpisodios','RepositorioSuscripciones','RepositorioArchivos'])
repos('dR2',['GestorComunidad','GestorMetricas','GestorNotificaciones'],['RepositorioComunidad','RepositorioNotificaciones','RepositorioReproducciones'],'RepositorioUsuarios')
s='digraph G{ rankdir=LR; nodesep=0.3; ranksep=1.0; splines=true; node [shape=plaintext]; '+HDR('')
s+='Ep [label='+C('Episodio',['-observadores: List<ObservadorEpisodio>'],['+aplicar(evento: EventoEpisodio, ahora: DateTime, autor: Usuario): void','+adjuntar(o: ObservadorEpisodio): void','+quitar(o: ObservadorEpisodio): void','-notificar(c: CambioEstado): void'],stereo='sujeto',fill=YEL[0],border=YEL[1])+'];\n'
s+='Obs [label='+C('ObservadorEpisodio',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],stereo='interface',fill=YEL[0],border=YEL[1])+'];\n'
s+='Reg [label='+C('RegistroHistorial',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],fill=YEL[0],border=YEL[1])+'];\n'
s+='Not [label='+C('NotificadorSuscriptores',[],['+actualizar(cambio: CambioEstado, episodio: Episodio): void'],fill=YEL[0],border=YEL[1])+'];\n'
s+='Cambio [label='+C('CambioEstado',['-fecha: DateTime'],[])+'];\n'
s+='Ep -> Obs [arrowhead=vee, label="observadores", taillabel="1", headlabel="0..*", labeldistance=1.8, fontsize=9];\n'
s+='Reg -> Obs [style=dashed, arrowhead=onormal];\nNot -> Obs [style=dashed, arrowhead=onormal];\nObs -> Cambio [style=dashed, arrowhead=vee, label="recibe"];\n{rank=same; Reg; Not}\n}\n'
run('dO',s)
