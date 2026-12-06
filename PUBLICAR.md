# Cómo publicar este repositorio (una sola vez)

Estos pasos crean el repositorio con tu usuario. El historial de commits mostrará la fecha real en que los hagas: no se debe modificar, porque el profesor evalúa la constancia del trabajo.

1. Instala Git (https://git-scm.com) y configura tu identidad:

       git config --global user.name "Tu Nombre"
       git config --global user.email "tu_correo@ejemplo.es"

2. Crea una cuenta en GitHub (o en la plataforma que indique el profesor) y un repositorio nuevo llamado `proyecto-podcast`, vacío (sin README ni .gitignore). Si lo haces privado, dale acceso al profesor.

3. Abre una terminal en esta carpeta y ejecuta, línea a línea, para dejar un commit por fase:

       git init
       git add README.md .gitignore PUBLICAR.md
       git commit -m "Estructura inicial del repositorio"
       git add docs/E1-requisitos
       git commit -m "E1: requisitos y casos de uso"
       git tag E1
       git add docs/E2-analisis diagramas/E2
       git commit -m "E2: modelos de análisis"
       git tag E2
       git add docs/E3-diseno diagramas/E3
       git commit -m "E3: dossier de diseño"
       git tag E3
       git add docs/E4-pruebas-y-guia docs/bitacora diagramas/E4
       git commit -m "E4: plan de pruebas, guía de implementación y bitácora"
       git tag E4
       git branch -M main
       git remote add origin https://github.com/TU_USUARIO/proyecto-podcast.git
       git push -u origin main --tags

4. Copia la URL del repositorio en la sección 6.2 del documento E4 (sustituye el texto «COMPLETAR…»), guarda y entrega.

5. A partir de aquí, trabaja con commits pequeños y mensajes claros (`git add .`, `git commit -m "..."`, `git push`) y crea la etiqueta `E5` con la entrega final.
