# Bitácora de decisiones

| ID | Decisión | Alternativas y motivo | Fase |
|---|---|---|---|
| D1 | PHP, HTML, CSS y Bootstrap con MySQL | Restricción del enunciado de requisitos | E1 |
| D2 | Pago simulado, sin pasarela real (RF-25) ni aplicación móvil (RF-26) | Se descartan por alcance y por YAGNI | E1 |
| D3 | Cliente-servidor en capas con MVC en la presentación | Microservicios, eventos y multi-agente: complejidad no justificada | E3 |
| D4 | Repositorios con interfaz | Acceso directo a MySQL desde los gestores: acopla la lógica e impide probar con repositorios en memoria | E3 |
| D5 | Audio en disco, con la ruta en la base de datos | BLOB: penaliza el rendimiento (RNF-1) | E3 |
| D6 | Ciclo de vida del episodio con 8 estados, retroceso, cancelación y despublicación | Flujo lineal de E2 | E3 |
| D7 | Estado como enumeración con tabla de transiciones | Patrón State (E3): sobre-ingeniería, los estados no tenían comportamiento propio | E4 |
| D8 | Rol como enumeración asociada al usuario | Subclases (E3): impiden cambiar de rol sin cambiar de objeto; objeto Rol con permisos: los permisos son datos | E4 |
| D9 | ControlAcceso único (control) e InterfazWeb (frontera) | GestorAcceso y ControlAcceso duplicados (E2) | E3 |
| D10 | PHPUnit (equivalente en PHP de JUnit) con repositorios en memoria y MySQL de pruebas | JUnit o pytest obligarían a cambiar de lenguaje; solo pruebas manuales no permiten regresión | E4 |
| D11 | Supuestos de prueba S1 y S2 donde la especificación no concreta la regla | Dejarlos abiertos impide escribir casos verificables; no son requisitos nuevos | E4 |
| D12 | Patrón Observer sobre el cambio de estado del episodio | Strategy para la política de acceso: la selección seguiría siendo un condicional; State: descartado en D7 | E5 |
| D13 | Implementación con TDD | Escribir las pruebas al final: los fallos se descubren tarde | E4 |
| D14 | Integración continua con GitHub Actions al subir código | Ejecutar las pruebas a mano: no detecta pronto las regresiones | E4 |
| D15 | Visitante como actor y HU-13 (reproducir episodios y comentar) | Sin ellos, HU-1 usaba un actor no definido y RF-19 quedaba sin caso de uso | E2 y E5 |
| D16 | Dominio con 11 clases y enumeraciones Rol y EstadoEpisodio | Roles como subclases: 14 clases, fuera de la banda de 6 a 12 | E5 |
