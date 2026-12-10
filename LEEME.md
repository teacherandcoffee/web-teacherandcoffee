# Web de Teacher & Coffee

Web estática (sin servidor). Se publica sola en Cloudflare cada vez que se guarda un cambio aquí.

- Todo lo publicado está en `public/`.
- `public/index.html` + `assets/` → la web principal.
- `juegos/` → página de juegos. **Las rutas de cada juego no se cambian nunca** (son las que se reparten): `/juegos/word-clash/`, `/juegos/thunder-catchers/`, `/juegos/spell-racers/`, `/juegos/galaxy-blasters/`, `/juegos/grammar-castle/`, `/juegos/gate-runner/`, `/juegos/sentence-heist/`, `/juegos/grammar-arena-1/`, `/juegos/grammar-arena-2/`, `/juegos/christmas-bingo/`.
- `legal/` → aviso legal, privacidad, cookies y condiciones (se generan con `_herramientas/legal.py`).
- `fonts/` → tipografías alojadas aquí (la web no se conecta a Google).
- La sección de recursos está en el código pero oculta (`#recursos` con `hidden`).
