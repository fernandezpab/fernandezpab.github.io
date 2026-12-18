# Pablo Fernández · Rediseño v1 (borrador)
Fecha: 17 de diciembre de 2026.

## Vista previa
1. Descomprimir el ZIP en una carpeta separada.
2. Abrir `index.html` en el navegador. Las 13 páginas rediseñadas son HTML estático con enlaces relativos y funcionan sin ejecutar Jekyll. Los enlaces externos requieren Internet.
3. Para una prueba de servidor local: desde la carpeta raíz, ejecutar `python -m http.server 8000` y abrir http://localhost:8000.

## Qué cambió
- Portada bilingüe, navegación persistente, publicaciones, investigación, docencia, CV y datos/código.
- Estilos responsive en `assets/css/pablo.css`; foto y PDF originales.
- Se conservan las páginas académicas antiguas y la infraestructura Jekyll para las colecciones y rutas históricas.
- Las páginas Jekyll sustituidas se encuentran en `_redesign/original-pages/` y no se generan como páginas públicas.
- Los cuatro módulos docentes originales conservan sus enlaces PDF y temarios.
- Se conservan las rutas `/publicaciones/`, `/publications/`, `/teaching/`, `/cv/`, `/es/`, `/clases-mercado/`, `/about/`, `/about.html` y `/resume/`.
- Las páginas nuevas son archivos HTML estáticos; no requieren plugins adicionales. Los archivos previos del repositorio continúan bajo Jekyll.

## Editar
- Cambios de diseño: `assets/css/pablo.css`.
- Cambios de texto, navegación y páginas nuevas: `_redesign/build.py`.
- Publicaciones: `_redesign/papers.json` (datos copiados de `_data/papers.yml`; actualizar ambos si se usan páginas del tema anterior).
- Ejecutar `python _redesign/build.py` desde la raíz para regenerar todas las páginas rediseñadas.
- Actualizar los CV en `files/cv.pdf` y `files/cv_esp.pdf` cuando estén listos. Actualmente se usan los PDF originales.
- Revisar expresiones académicas y cargos, y confirmar qué proyectos en curso pueden difundirse.

## Publicación recomendada
No se ha publicado nada. Crear primero una rama `redesign-v1` en GitHub, aplicar el ZIP como versión del árbol completo (incluidos los archivos movidos de `_pages`) y comprobar el diff. No limitarse a agregar archivos: si se mantienen las antiguas páginas de `_pages` activas pueden producirse conflictos de rutas.
Con Git instalado y el repositorio clonado:
1. Crear rama de revisión: `git switch -c redesign-v1`.
2. Copiar los archivos modificados y nuevos del ZIP; mover las siete páginas antiguas tal como figura en el archivo.
3. Revisar `git status` y `git diff`; compilar con `bundle install` y `bundle exec jekyll build` en un entorno Ruby compatible.
4. Revisar localmente `bundle exec jekyll serve`; luego commit y push de la rama de prueba.
5. Solo después de aprobar el diseño, fusionar la rama y confirmar la publicación de GitHub Pages.

El ZIP original es el respaldo. No se cambió la configuración remota de GitHub Pages.

## Versión 2
- Portada sin fotografía, con diseño editorial claro, bloque compacto de formación y resultados de investigación más arriba.
- Se incorpora el Working Paper 177 de UdeSA (2026), con autores, enlace RePEc y PDF oficial; los datos proceden de https://ideas.repec.org/p/sad/wpaper/177.html.
- Los artículos académicos y documentos de trabajo quedan separados en la página de publicaciones.
- Se oculta la fotografía en las páginas estáticas y en el perfil de la plantilla Jekyll. El archivo de imagen original sigue en el repositorio por conservación histórica.
- Se añade contacto y se amplía el interés en finanzas públicas. La versión 1 sigue disponible como copia previa.
