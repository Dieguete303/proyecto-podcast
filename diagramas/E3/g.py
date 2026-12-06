from lib import *
# ===== Dominio A =====
s=H+'subgraph cluster_d{ label="«paquete» dominio (vista A: usuarios, roles y suscripciones)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Usuario [label='+C('Usuario',['-id: int','-nombre: String','-correo: String','-claveHash: String','-fechaRegistro: Date'],['+verificarClave(clave: String): bool'],abstract=True)+'];\n'
s+='Oyente [label='+C('Oyente',[],['+comentar(ep: Episodio, texto: String): Comentario','+enviarSugerencia(texto: String): Sugerencia'])+'];\n'
s+='Suscriptor [label='+C('Suscriptor',[],['+suscripcionActiva(): Suscripcion'])+'];\n'
s+='Podcaster [label='+C('Podcaster')+'];\n'
s+='Suscripcion [label='+C('Suscripcion',['-fechaAlta: Date','-fechaFin: Date','-activa: bool'],['+cubre(nivel: NivelSuscripcion): bool'])+'];\n'
s+='Nivel [label='+C('NivelSuscripcion',['-nombre: String','-descripcion: String','-rango: int'])+'];\n'
s+='Notif [label='+C('Notificacion',['-mensaje: String','-fecha: DateTime','-leida: bool'])+'];\n}\n'
s+=inh('Oyente','Usuario')+inh('Podcaster','Usuario')+inh('Suscriptor','Oyente')
s+=assoc('Usuario','Suscripcion','contrata','1','0..*')+assoc('Suscripcion','Nivel','es de nivel','0..*','1')+assoc('Notif','Usuario','destinatario','0..*','1')
s+='}\n'
run('dA',s)

# ===== Dominio B (episodios y escaleta) =====
s=H.replace('rankdir=TB','rankdir=LR').replace('nodesep=0.3','nodesep=0.25').replace('ranksep=0.65','ranksep=0.8')+'subgraph cluster_d{ label="«paquete» dominio (vista B: episodios y escaleta)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Episodio [label='+C('Episodio',['-titulo: String','-descripcion: String','-audio: String','-notasPrograma: String','-accesoAnticipado: bool','-fechaProgramada: DateTime','-estado: EstadoEpisodio'],['+avanzar(): void','+devolverAEdicion(): void','+programar(fecha: DateTime): void','+publicar(): void','+despublicar(): void','+republicar(): void','+cancelar(): void','+cambiarEstado(e: EstadoEpisodio): void','+tieneAudioYNotas(): bool'],fill=YEL[0],border=YEL[1])+'];\n'
s+='Estado [label='+C('EstadoEpisodio',[],['(operaciones: ver vista del patrón)'],abstract=True,stereo='abstract',fill=YEL[0],border=YEL[1])+'];\n'
s+='Escaleta [label='+C('Escaleta',[],['+duracionTotal(): int','+añadirBloque(b: BloqueEscaleta): void','+mover(b: BloqueEscaleta, pos: int): void','+eliminarBloque(b: BloqueEscaleta): void'])+'];\n'
s+='Bloque [label='+C('BloqueEscaleta',['-titulo: String','-descripcion: String','-duracionMin: int','-orden: int'])+'];\n'
s+='Cambio [label='+C('CambioEstado',['-estadoAnterior: String','-estadoNuevo: String','-fecha: DateTime'])+'];\n}\n'
s+=stub('Podcaster','vista A')+stub('Nivel','vista A','NivelSuscripcion')
s+=assoc('Episodio','Estado','estado','1','1',', arrowtail=odiamond, dir=both')
s+=assoc('Episodio','Escaleta','tiene','1','1',', arrowtail=diamond, dir=both')+assoc('Escaleta','Bloque','bloques {ordenados}','1','0..*',', arrowtail=diamond, dir=both')
s+=assoc('Episodio','Cambio','historial','1','0..*',', arrowtail=diamond, dir=both')+assoc('Episodio','Nivel','nivel mínimo','0..*','0..1')
s+=assoc('Cambio','Podcaster','autor','0..*','1')
s+='}\n'
run('dB',s)

# ===== Dominio C (comunidad y métricas) =====
s=H.replace('nodesep=0.3','nodesep=0.5')+'subgraph cluster_d{ label="«paquete» dominio (vista C: comunidad y reproducciones)"; style="rounded,dashed"; color="#777777"; fontsize=11;\n'
s+='Comentario [label='+C('Comentario',['-texto: String','-fecha: DateTime','-visible: bool'],['+ocultar(): void'])+'];\n'
s+='Sugerencia [label='+C('Sugerencia',['-texto: String','-fecha: DateTime','-visible: bool'],['+ocultar(): void'])+'];\n'
s+='Repro [label='+C('Reproduccion',['-fecha: DateTime'])+'];\n}\n'
s+=stub('Episodio','vista B')+stub('Usuario','vista A')+stub('Oyente','vista A')
s+=assoc('Comentario','Episodio','sobre','0..*','1')+assoc('Comentario','Usuario','autor','0..*','1')+assoc('Sugerencia','Oyente','autor','0..*','1')
s+=assoc('Repro','Episodio','de','0..*','1')+assoc('Repro','Usuario','realizada por','0..*','1')
s+='{rank=same; Comentario; Sugerencia; Repro}\n{rank=same; Episodio; Usuario; Oyente}\n}\n'
run('dC',s)
