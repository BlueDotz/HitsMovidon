# ★ HitsMovidón

Juego de líneas temporales para jugar en grupo con éxitos del pop español, desde la Movida de los 80 hasta el indie de hoy. Es el hermano de **EuroBongue**: funciona igual, pero sin países. Cada carta tiene solo **año, título y cantante**.

Una pantalla grande (tele u ordenador) hace de "mesa" y reproduce la música; cada jugador juega desde su móvil.

## Cómo se juega

- **Pantalla de juego (`tv.html`)**: crea la sala y muestra un QR. Ahí se ven los equipos, sus cartas y sus tokens, y suena la música.
- **Móviles (`play.html`)**: cada jugador escanea el QR, escribe su nombre y elige equipo (de 2 a 4). El primero en entrar es el **anfitrión**: configura la partida y la empieza.
- Cada equipo empieza con una carta descubierta y 2 tokens.
- En cada turno sale una carta y suena una canción: primero unos segundos de escucha y después **60 segundos** de cuenta atrás.
- Todo el equipo vota dónde va la canción y el **capitán** decide. Si la posición es correcta, el equipo se queda la carta. Dos canciones del mismo año valen en cualquier orden.
- **+1 token** por acertar el **título y el cantante**. Se aceptan pequeñas faltas y no hace falta poner tildes.
- **Año exacto** (opcional): +1 token más si el capitán clava el año. Si falla no pierde nada.
- **Saltar canción**: cuesta 1 token. Si sale un anuncio o no suena, el anfitrión la salta gratis.
- **Canjear tokens**: con 3 tokens, el capitán los cambia por una carta, fuera de su turno.
- Máximo **5 tokens** por equipo. Gana el primer equipo que junta **12 cartas** (se puede cambiar).
- **Handicap por equipo**: cartas menos para ganar, tokens extra, una pista en cada canción (cantante, título o una al azar) y modo experto (para quedarse la carta también hay que acertar el cantante).
- **Modos**: todas las canciones, por décadas (80, 90, 00, 10 y 20), clásicos de los 80 y 90, desde el año 2000, solo indie y nuevas voces, y solo las canciones de tus listas.

## Catálogo

`js/songs.js` lo genera `tools/build.py` a partir de:

- `tools/songs_src.py`: éxitos del pop español desde 1980, elegidos a mano (sin clásicos como Raphael).
- `tools/apple_indie.tsv`: tu lista **Indie** de Apple Music, exportada desde la app Música del Mac.
- `tools/spotify_todo_indie.html`: la lista **Todo Indie** de Spotify (la página "embed" de una lista pública).
- `tools/spotify_cool_list.json`: tu lista **Cool List** de Spotify. Es privada, así que se leyó desde la web de Spotify con tu sesión iniciada; para actualizarla, pídeselo a Claude.

Para cada canción, el script saca el año de salida (lo compara entre Spotify, iTunes y Apple Music y se queda con el más antiguo, para no coger el de una reedición) y la previsualización de 30 s de iTunes o Spotify (sin anuncios). También busca hasta 3 vídeos de YouTube de reserva que se pueden poner dentro de la web. Si un título sale con dos artistas (una versión o un tributo), se queda el original. Las búsquedas se guardan en `tools/cache/`.

La música suena en este orden: iTunes, después Spotify y por último YouTube con el vídeo tapado.

### Añadir canciones

- **A mano**: añade líneas `año|artista|título|pop` (o `indie`) en `tools/songs_src.py`.
- **Una lista de Apple Music**: pídele a Claude que la exporte desde la app Música del Mac a `tools/apple_NOMBRE.tsv` (una canción por línea: título, artista, año y disco, separados por tabuladores).

- **Una lista de Spotify**: copia su enlace y guarda la página embed (cambia `ID` por el código que va después de `/playlist/`):

```bash
curl -sL -A "Mozilla/5.0" "https://open.spotify.com/embed/playlist/ID" -o tools/spotify_NOMBRE.html
```

Después ejecuta:

```bash
SSL_CERT_FILE=$(python3 -m certifi) python3 tools/build.py
```

O pídeselo a Claude. Al terminar, sube la versión (ver abajo).

## Probar en tu ordenador

```bash
python3 -m http.server 8766 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8766/tv.html?local` y, en otras pestañas, `play.html?room=CÓDIGO&local&p=1`, `&p=2`, etc. Con `?local` el juego funciona solo entre pestañas del mismo navegador.

## Firebase (para jugar con móviles)

HitsMovidón usa **la misma base de datos de Firebase que EuroBongue** (`js/firebase-config.js`), así que no hay que configurar nada nuevo. Cada sala guarda de qué juego es (`meta.app`): un móvil de HitsMovidón no entra en una sala de EuroBongue, y al revés la pantalla tampoco recupera una sala del otro juego.

Si prefieres tenerlos separados, crea otro proyecto de Firebase siguiendo los pasos del README de EuroBongue y cambia `js/firebase-config.js`.

## Publicar en GitHub Pages

1. En GitHub, crea un repositorio **público** llamado `hitsmovidon`.
2. Sube todos los archivos de esta carpeta menos `tools/cache/`.
3. **Settings → Pages → Deploy from a branch**, rama `main`, carpeta `/ (root)`.
4. En uno o dos minutos estará en `https://TU_USUARIO.github.io/hitsmovidon/` (tele: `…/hitsmovidon/tv.html`).

## Versiones

Cada vez que publiques cambios, sube el número en `js/common.js` (`VERSION`) y en `version.json`. La tele se actualiza sola si no hay partida en marcha, y los móviles avisan si su versión no coincide.

HitsMovidón es un proyecto de aficionados para jugar en casa. Las canciones son de sus autores; el juego solo usa las previsualizaciones públicas de iTunes y Spotify y vídeos de YouTube que se pueden insertar.
