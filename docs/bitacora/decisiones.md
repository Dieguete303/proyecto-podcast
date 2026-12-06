# Bitácora de decisiones

| ID | Decisión | Alternativas y motivo | Fase |
|---|---|---|---|
| D1 | PHP, HTML, CSS y Bootstrap con MySQL | Restricción de E1 | E1 |
| D2 | Pago simulado, sin pasarela real (RF-25) ni aplicación móvil (RF-26) | Se descartan por alcance y por YAGNI | E1 |
| D3 | Cliente-servidor en capas con MVC en la presentación | Microservicios, eventos y multi-agente: complejidad no justificada | E3 |
| D4 | Repositorios con interfaz | Acceso directo a MySQL desde los gestores: acopla la lógica e impide probar con repositorios en memoria | E3 |
| D5 | Audio en disco, con la ruta en la base de datos | BLOB: penaliza el rendimiento (RNF-1) | E3 |
| D6 | Ciclo de vida del episodio con 8 estados, retroceso, cancelación y despublicación | Flujo lineal de E2 | E3 |
| D7 | Estado como enumeración con tabla de transiciones | Patrón State (E3): sobre-ingeniería, los estados no tenían comportamiento propio | E4 |
| D8 | Rol como enumeración asociada al usuario | Subclases (E3): impiden cambiar de rol sin cambiar de objeto; objeto Rol con permisos: los permisos son datos | E4 |
| D9 | ControlAcceso único (control) e InterfazWeb (frontera) | GestorAcceso y ControlAcceso duplicados (E2) | E3 |
| D10 | PHPUnit con repositorios en memoria y MySQL de pruebas | Solo pruebas manuales: no permiten regresión | E4 |
| D11 | Criterios propuestos donde E1 no fija valores | Dejarlos abiertos impide escribir casos verificables | E4 |
| D12 | Patrón de diseño del dossier final: pendiente | Observer o Strategy, con comportamiento distinto demostrado | E5 |
