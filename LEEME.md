# Web de Teacher & Coffee

Web estática (sin servidor). Se publica sola en Cloudflare cada vez que se guarda un cambio aquí.

- Todo lo publicado está en `public/`.
- `public/index.html` + `assets/` → la web principal.
- `juegos/` → página de juegos. **Las rutas de cada juego no se cambian nunca** (son las que se reparten): `/juegos/word-clash/`, `/juegos/thunder-catchers/`, `/juegos/spell-racers/`, `/juegos/galaxy-blasters/`, `/juegos/grammar-castle/`, `/juegos/gate-runner/`, `/juegos/sentence-heist/`, `/juegos/grammar-arena-1/`, `/juegos/grammar-arena-2/`, `/juegos/christmas-bingo/`.
- `legal/` → aviso legal, privacidad, cookies y condiciones (se generan con `_herramientas/legal.py`).
- `fonts/` → tipografías alojadas aquí (la web no se conecta a Google).
- La sección de recursos está en el código pero oculta (`#recursos` con `hidden`).

## Recursos descargables (10 dic)
- /recursos/ = página de material descargable, generada con `python3 _herramientas/build_recursos.py` (ejecutar después de build_juegos.py).
- Juegos ligeros: las imágenes de los 7 juegos van en public/juegos/_img/ (compartidas, una por fichero). Si se sustituye el index.html de un juego por una versión nueva con imágenes dentro, ejecutar `python3 _herramientas/aligerar_juegos.py` antes de publicar.
- Archivos en public/assets/banco/<id>/ (solo recursos de acceso libre; nunca subir aquí los packs de pago). Ascensor de mates (37 MB) va por Drive porque pasa del límite de 25 MB.

## Publicación (desde el 11 dic 2026)
La web se publica en GitHub Pages con `.github/workflows/pages.yml` en cada push a main: https://teacherandcoffee.com/
Se dejó Cloudflare porque en España las operadoras bloquean sus IPs en días de partido (LaLiga) y algunas redes de centros bloquean *.workers.dev.
Al conectar el dominio propio: poner `BASE` vacío y `SITE` con el dominio en el workflow, y añadir el dominio en Settings → Pages → Custom domain.
