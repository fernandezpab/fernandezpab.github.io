# Pablo Fernández · Grafito
Las páginas públicas se sirven directamente en HTML. Las rutas de la versión 3 se conservan. La carpeta _redesign contiene las fuentes y copias históricas del sitio académico.

- Editar contenido y navegación en _redesign/build.py. Actualizar los trabajos en _redesign/papers.json y la lista histórica en _data/papers.yml.
- Para regenerar las páginas, ejecutar python _redesign/build.py con Python 3.12 desde la raíz. Los archivos generados ya están incluidos para subirlos desde el navegador.
- Para producir una vista previa independiente, ejecutar python _redesign/preview.py ../Vista.html.
- La hoja de estilos está en assets/css/pablo.css. El fondo relief.png es una ilustración de curvas de nivel sin datos geográficos reales.
- El paquete incremental se aplica a la versión 3 o 4. Extraer y subir el contenido a la raíz de una rama de revisión conservando la estructura de carpetas.
