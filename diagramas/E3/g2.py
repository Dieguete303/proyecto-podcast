from lib import *
# ===== Gestores y frontera (dos vistas) =====
G={'ControlAcceso':['+registrar(nombre: String, correo: String, clave: String): Oyente','+autenticar(correo: String, clave: String): Usuario','+cerrarSesion(u: Usuario): void','+modificarCredenciales(u: Usuario, correo: String, clave: String): void','+comprobarPermiso(u: Usuario, funcion: String): bool','+puedeReproducir(u: Usuario, ep: Episodio): bool'],
'GestorEpisodios':['+crear(titulo: String, p: Podcaster): Episodio','+cambiarEstado(id: int, evento: String, p: Podcaster): void','+adjuntarAudioYNotas(id: int, audio: String, notas: String): void','+publicar(id: int, fecha: DateTime): void','+historial(id: int): List<CambioEstado>','+progreso(): List<Episodio>','+reproducir(id: int, u: Usuario): String'],
'GestorEscaleta':['+añadirBloque(idEp: int, b: BloqueEscaleta): void','+editarBloque(idEp: int, b: BloqueEscaleta): void','+reordenar(idEp: int, b: BloqueEscaleta, pos: int): void','+eliminarBloque(idEp: int, b: BloqueEscaleta): void','+duracionTotal(idEp: int): int'],
'GestorSuscripciones':['+definirNivel(n: NivelSuscripcion): void','+suscribir(u: Usuario, n: NivelSuscripcion): Suscripcion','+cambiarNivel(u: Usuario, n: NivelSuscripcion): void','+cancelar(u: Usuario): void','+marcarAccesoAnticipado(idEp: int, n: NivelSuscripcion): void'],
'GestorComunidad':['+comentar(u: Usuario, idEp: int, texto: String): Comentario','+enviarSugerencia(o: Oyente, texto: String): Sugerencia','+ocultar(idItem: int): void','+eliminar(idItem: int): void'],
'GestorMetricas':['+registrarReproduccion(u: Usuario, idEp: int): void','+resumen(): Map<String,int>'],
'GestorNotificaciones':['+notificarPublicacion(ep: Episodio): void','+notificarSugerencia(s: Sugerencia): void']}
UIOPS=['+recibirAccion(accion: String, datos: Map<String,String>): void','+mostrarVista(vista: String, datos: Map<String,Object>): void']
def gest(name,title,show,stubs,edges,rows):
    s=H.replace('nodesep=0.3','nodesep=0.3').replace('ranksep=0.65','ranksep=0.8')
    s+='subgraph cluster_w{ label="«paquete» controladores_web"; style="rounded,dashed"; color="#777777"; fontsize=11;\nUI [label='+C('InterfazWeb',[],UIOPS,stereo='boundary',fill=YEL[0],border=YEL[1])+'];\n}\n'
    s+='subgraph cluster_g{ label="'+title+'"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for n in show: s+=f'{n} [label='+C(n,[],G[n],stereo='control',fill=GR[0],border=GR[1])+'];\n'
    s+='}\n'
    for n,st in stubs: s+=stub(n,st)
    for n in show+[x for x,_ in stubs]: s+=assoc('UI',n,'','1','1',', labeldistance=1.3')
    for a,b in edges: s+=assoc(a,b,'','1','1')
    for r in rows: s+='{rank=same; '+'; '.join(r)+'}\n'
    s+='}\n'; run(name,s)
gest('dG1','«paquete» gestores (vista A)',['ControlAcceso','GestorEpisodios','GestorEscaleta'],[('GestorNotificaciones','vista B')],[('GestorEpisodios','GestorNotificaciones')],[['ControlAcceso','GestorEpisodios','GestorEscaleta','GestorNotificaciones']])
gest('dG2','«paquete» gestores (vista B)',['GestorSuscripciones','GestorComunidad','GestorMetricas','GestorNotificaciones'],[],[('GestorComunidad','GestorNotificaciones')],[['GestorSuscripciones','GestorComunidad','GestorMetricas','GestorNotificaciones']])

# ===== Repositorios (dos vistas) =====
R={'RepositorioUsuarios':['+buscarPorCorreo(correo: String): Usuario','+guardar(u: Usuario): void'],
'RepositorioEpisodios':['+obtener(id: int): Episodio','+guardar(ep: Episodio): void','+listarProximos(): List<Episodio>'],
'RepositorioSuscripciones':['+activaDe(u: Usuario): Suscripcion','+guardar(s: Suscripcion): void','+niveles(): List<NivelSuscripcion>'],
'RepositorioComunidad':['+guardarComentario(c: Comentario): void','+guardarSugerencia(s: Sugerencia): void','+ocultar(idItem: int): void','+eliminar(idItem: int): void'],
'RepositorioNotificaciones':['+guardar(n: Notificacion): void','+pendientes(u: Usuario): List<Notificacion>'],
'RepositorioReproducciones':['+registrar(r: Reproduccion): void','+contar(idEp: int): int'],
'RepositorioArchivos':['+guardarAudio(idEp: int, datos: byte[]): String','+obtenerAudio(ruta: String): byte[]']}
IM={'RepositorioUsuarios':'RepositorioUsuariosMySQL','RepositorioEpisodios':'RepositorioEpisodiosMySQL','RepositorioSuscripciones':'RepositorioSuscripcionesMySQL','RepositorioComunidad':'RepositorioComunidadMySQL','RepositorioNotificaciones':'RepositorioNotificacionesMySQL','RepositorioReproducciones':'RepositorioReproduccionesMySQL','RepositorioArchivos':'RepositorioArchivosDisco'}
ded={'ControlAcceso':['RepositorioUsuarios','RepositorioSuscripciones'],'GestorEpisodios':['RepositorioEpisodios','RepositorioArchivos'],'GestorEscaleta':['RepositorioEpisodios'],'GestorSuscripciones':['RepositorioSuscripciones','RepositorioUsuarios'],'GestorComunidad':['RepositorioComunidad'],'GestorMetricas':['RepositorioReproducciones','RepositorioComunidad'],'GestorNotificaciones':['RepositorioNotificaciones','RepositorioUsuarios']}
def repos(name,gest,ifs,extra_stub=None,title=''):
    s='digraph G{ rankdir=LR; nodesep=0.2; ranksep=1.0; splines=true; node [shape=plaintext]; '+HDR('')
    for n in gest: s+=stub(n,'control')
    s+='subgraph cluster_r{ label="«paquete» repositorios"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for n in ifs: s+=f'{n} [label='+C(n,[],R[n],stereo='interface')+'];\n'
    s+='}\n'
    if extra_stub: s+=stub(extra_stub,'interface')
    s+='subgraph cluster_m{ label="«paquete» repositorios_mysql / almacen_archivos"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
    for r in ifs: s+=stub(IM[r],'implementación')
    s+='}\n'
    for g in gest:
        for r in ded[g]:
            if r in ifs or r==extra_stub: s+=f'{g} -> {r} [arrowhead=vee, headlabel="1", labeldistance=1.4, fontsize=9];\n'
    for r in ifs: s+=f'{r} -> {IM[r]} [dir=back, arrowtail=onormal, arrowhead=none, style=dashed];\n'
    s+='{rank=same; '+'; '.join(gest)+'}\n{rank=same; '+'; '.join(ifs+([extra_stub] if extra_stub else []))+'}\n{rank=same; '+'; '.join(IM[r] for r in ifs)+'}\n}\n'
    run(name,s)
repos('dR1',['ControlAcceso','GestorEpisodios','GestorEscaleta','GestorSuscripciones'],['RepositorioUsuarios','RepositorioEpisodios','RepositorioSuscripciones','RepositorioArchivos'])
repos('dR2',['GestorComunidad','GestorMetricas','GestorNotificaciones'],['RepositorioComunidad','RepositorioNotificaciones','RepositorioReproducciones'],'RepositorioUsuarios')

# ===== Patrón State (vista parcial) =====
s='digraph G{ rankdir=LR; nodesep=0.12; ranksep=0.9; splines=true; node [shape=plaintext]; '+HDR('')
s+='Ep [label='+C('Episodio',['-estado: EstadoEpisodio'],['+avanzar(): void','+devolverAEdicion(): void','+programar(fecha: DateTime): void','+publicar(): void','+despublicar(): void','+republicar(): void','+cancelar(): void','+cambiarEstado(e: EstadoEpisodio): void','+tieneAudioYNotas(): bool'],stereo='contexto',fill=YEL[0],border=YEL[1])+'];\n'
s+='St [label='+C('EstadoEpisodio',[],['+nombre(): String','+avanzar(ctx: Episodio): void','+devolverAEdicion(ctx: Episodio): void','+programar(ctx: Episodio, fecha: DateTime): void','+publicar(ctx: Episodio): void','+despublicar(ctx: Episodio): void','+republicar(ctx: Episodio): void','+cancelar(ctx: Episodio): void','+permiteEditarEscaleta(): bool','+permiteSustituirAudio(): bool'],abstract=True,stereo='abstract',fill=YEL[0],border=YEL[1])+'];\n'
Cc=[('Borrador',['avanzar(ctx: Episodio): void','cancelar(ctx: Episodio): void','permiteEditarEscaleta(): bool']),('Planificado',['avanzar(ctx: Episodio): void','cancelar(ctx: Episodio): void','permiteEditarEscaleta(): bool']),('Grabado',['avanzar(ctx: Episodio): void','cancelar(ctx: Episodio): void']),('EnEdicion',['avanzar(ctx: Episodio): void  [audio y notas]','cancelar(ctx: Episodio): void']),('ListoParaPublicar',['devolverAEdicion(ctx: Episodio): void','programar(ctx: Episodio, fecha: DateTime): void','publicar(ctx: Episodio): void  [audio y notas]','cancelar(ctx: Episodio): void']),('Publicado',['despublicar(ctx: Episodio): void']),('Retirado',['republicar(ctx: Episodio): void  [audio y notas]']),('Cancelado',[])]
for n,o in Cc: s+=f'{n} [label='+C(n,[],['+'+x for x in o],fill=YEL[0],border=YEL[1])+'];\n'
s+='Ep -> St [arrowhead=none, arrowtail=odiamond, dir=both, label="estado", taillabel="1", headlabel="1", labeldistance=1.8, fontsize=9];\n'
s+='edge [dir=back, arrowtail=onormal, arrowhead=none];\n'+''.join(f'St -> {n};\n' for n,_ in Cc)
s+='{rank=same; '+'; '.join(n for n,_ in Cc)+'}\n}\n'
run('dS',s)
