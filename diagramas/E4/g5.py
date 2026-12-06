from lib import *
# ---------- Diseño corregido ----------
def enum(n,lits,fill=LIL,border=PUR):
    rows=''.join(f'<TR><TD ALIGN="LEFT" BORDER="0">{x}</TD></TR>' for x in lits)
    return f'<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2" BGCOLOR="{fill}" COLOR="{border}"><TR><TD><FONT POINT-SIZE="8">«enumeration»</FONT></TD></TR><TR><TD><B>{n}</B></TD></TR><HR/>{rows}</TABLE>>'
s='digraph G{ rankdir=TB; nodesep=0.35; ranksep=0.7; splines=true; node [shape=plaintext]; '+HDR('')
s+='Usuario [label='+C('Usuario',['-id: int','-nombre: String','-correo: String','-claveHash: String','-fechaRegistro: Date'],['+verificarClave(clave: String): bool','+cambiarRol(nuevo: Rol): void'])+'];\n'
s+='Rol [label='+enum('Rol',['OYENTE','SUSCRIPTOR','PODCASTER'])+'];\n'
s+='Suscripcion [label='+C('Suscripcion',['-fechaAlta: Date','-fechaFin: Date','-activa: bool'],['+cubre(nivel: NivelSuscripcion): bool'])+'];\n'
s+='Nivel [label='+C('NivelSuscripcion',['-nombre: String','-descripcion: String','-rango: int'])+'];\n'
s+='Episodio [label='+C('Episodio',['-titulo: String','-audio: String','-notasPrograma: String','-accesoAnticipado: bool','-fechaProgramada: DateTime'],['+aplicar(evento: EventoEpisodio, ahora: DateTime): void','+tieneAudioYNotas(): bool'])+'];\n'
s+='Estado [label='+enum('EstadoEpisodio',['BORRADOR','PLANIFICADO','GRABADO','EN_EDICION','LISTO_PARA_PUBLICAR','PUBLICADO','RETIRADO','CANCELADO'],YEL[0],YEL[1])+'];\n'
s+='Evento [label='+enum('EventoEpisodio',['AVANZAR','DEVOLVER_A_EDICION','PROGRAMAR','PUBLICAR','LLEGA_FECHA','DESPUBLICAR','REPUBLICAR','CANCELAR'],YEL[0],YEL[1])+'];\n'
s+='Tabla [label='+C('TablaTransiciones',[],['+siguiente(origen: EstadoEpisodio, evento: EventoEpisodio): EstadoEpisodio [0..1]','+exigeAudioYNotas(origen: EstadoEpisodio, evento: EventoEpisodio): bool'],fill=YEL[0],border=YEL[1])+'];\n'
s+='Cambio [label='+C('CambioEstado',['-fecha: DateTime'])+'];\n'
s+=assoc('Usuario','Rol','rol','1','1')+assoc('Usuario','Suscripcion','contrata','1','0..*')+assoc('Suscripcion','Nivel','es de nivel','0..*','1')+assoc('Episodio','Nivel','nivel mínimo','0..*','0..1')
s+=assoc('Episodio','Estado','estado','1','1')
s+=assoc('Episodio','Cambio','historial','1','0..*',', arrowtail=diamond, dir=both')
s+=assoc('Cambio','Estado','estadoAnterior','0..*','1')+assoc('Cambio','Estado','estadoNuevo','0..*','1')+assoc('Cambio','Usuario','autor','0..*','1')
s+='Episodio -> Tabla [style=dashed, arrowhead=vee, label="usa"];\nTabla -> Evento [style=dashed, arrowhead=vee, label="usa"];\nTabla -> Estado [style=dashed, arrowhead=vee, label="usa"];\n'
s+='{rank=same; Usuario; Episodio}\n{rank=same; Rol; Suscripcion; Cambio; Tabla}\n{rank=same; Nivel; Estado; Evento}\n}\n'
run('c1',s)
# ---------- CFG de puedeReproducir ----------
s='digraph G{ rankdir=TB; nodesep=0.5; ranksep=0.45; '+HDR('')
box=lambda n,l: f'{n} [shape=box, style="rounded,filled", fillcolor="{LIL}", color="{PUR}", label="{l}"];\n'
dec=lambda n,l: f'{n} [shape=diamond, style=filled, fillcolor="#fff7d6", color="#8a6d00", label="{l}", margin="0.02,0.02"];\n'
s+=dec('A','episodio.estado\\n== PUBLICADO ?')+box('B','return true')+dec('C','episodio.accesoAnticipado\\n== false ?')+box('D','return false')+dec('E','suscripción activa\\n== null ?')+box('F','return false')+box('G','return suscripcion.cubre(nivelMínimo)')
s+='H [shape=circle, style=filled, fillcolor="#611bb8", label="", width=0.2, fixedsize=true];\n'
s+='A -> B [label="sí"]; A -> C [label="no"]; C -> D [label="sí"]; C -> E [label="no"]; E -> F [label="sí"]; E -> G [label="no"]; B -> H; D -> H; F -> H; G -> H;\n}\n'
run('c2',s)
