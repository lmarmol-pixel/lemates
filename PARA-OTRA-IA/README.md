# Para otra IA: cómo se hacen los videos de lemates2.71

Este es el resumen de todo lo aprendido en una larga conversación con Lewys (creador de lemates2.71). No es la conversación literal: tiene lo necesario para seguir haciendo videos **con el mismo estilo, proceso y calidad** sin repetir errores. Lee también `../CLAUDE.md`, que guarda las reglas fijas.

---

## 1. Qué se hace

Shorts verticales de matemáticas (1080×1920, 30 fps, de 60 a 150 s) para TikTok, Reels y Shorts, en español dominicano. Cada video tiene:

- **Narración** con la voz clonada de Lewys en ElevenLabs.
- **Animación** hecha con código (HTML/SVG; three.js solo en los primeros), renderizada cuadro por cuadro con Playwright.
- **Subtítulos karaoke** sincronizados palabra por palabra.
- **Efectos de sonido y música** sintetizados con Python, mezclados con ffmpeg.

## 2. Estilo visual (obligatorio)

Lewys mostró dos videos suyos de referencia; el estilo sale de ahí. Los tres primeros videos de esta carpeta **no** lo siguen, porque se hicieron antes de conocer la referencia.

- **Fondo:** azul marino con degradado radial (`#243566` → `#18224a` → `#0d1330`), franjas de luz diagonales suaves y números o símbolos tenues flotando, con opacidad de ~4.5 %.
- **Marca de agua:** la palabra «LeMa» en serif (EB Garamond 500, 72 px). La L y la M van en blanco, la *e* en verde `#34b44a` cursiva y la *a* en amarillo `#ffd200` cursiva. Opacidad 0.62, `left:50px; top:192px` (ocupa aprox. x 50–203, y 210–255). Siempre fija, nunca animada y nunca tapada. **No es el logo circular** (ese error ya pasó; ver §8).
- **Composición:**
  - Título de la escena arriba (y≈350, 62 px) con la palabra clave en amarillo.
  - Dibujo en el centro (y≈550–1200).
  - Fórmula en un recuadro amarillo (y≈1240–1330).
  - Píldora de subtítulos karaoke en y≈1452.
  - **El tercio de abajo queda libre** para la interfaz de las apps.
- **Subtítulos karaoke:** grupos de hasta 4 palabras que se cortan en la puntuación. La palabra que suena va en **amarillo**, las ya dichas en blanco y las que vienen en gris `#7f8aa6`. Van en una píldora oscura.
- **Letra:** tipo LaTeX, Computer Modern (KaTeX_Main-Bold). Las fórmulas se escriben con KaTeX.
- **Colores:** azul `#4da3ff`, rosado `#ff6fae`, amarillo `#ffd200`, verde `#34b44a`. En trigonometría, coseno va en azul y seno en rosado.
- **Notación dominicana:** «sen» (no «sin») y punto decimal (0.58).
- **Reto final:** recuadro rosado «Ahora tú: … = ?» y una burbuja blanca «Escribe tu respuesta en los comentarios».

## 3. Voz (ElevenLabs)

- **Voz:** la clonada «**Voz de Lewys**». Búscala con `creative_list_voices`; aparece como categoría `cloned` y acento `es-dominican`. **Nunca inventes un voice_id.**
- **Modelo y toma:** `eleven_v4`, una sola toma (`generations_count: 1`), con etiquetas como `[excited]`, `[curious]`, `[pause]`, `[warm]` y `[laughs softly]`.
- **Velocidad:** Lewys la quiere «con ánimo y un poco rápida». Se acelera con `ffmpeg -af atempo=1.15` (sin cambiar el tono). Una vez se usó 1.2 y quedó al límite.
- **Tiempos por palabra:** se transcribe la misma toma con `creative_transcribe_audio` (`eleven_scribe_v1`, `connect_from` = nodo del audio). No gasta créditos y da los tiempos de cada palabra.
  - En la animación se trabaja en «tiempo de narración» `o = t × 1.15`, donde `t` es el tiempo del video.
  - Las palabras del JSON van a `words.js` como `window.WORDS=[[texto, inicio, fin], ...]`, sin las etiquetas `[...]`.
- **Descarga:** el audio se baja de `elevenlabsusercontent.com`. Ese host tuvo que añadirse a la red permitida del entorno.
- **Costo:** cada narración de ~75 s costó entre 1 000 y 1 500 créditos.

## 4. Audio (preferencias explícitas de Lewys)

- Los **whooshes** de transición van a la **mitad** del volumen que tenían en el video del logaritmo (factor `W=0.5`).
- **Ningún efecto tapa la voz:** los efectos y la música bajan solos con `sidechaincompress` contra la voz (ver `herramientas/mezcla.sh`). Los efectos fuertes (golpes, errores, timbres de «¡correcto!») se ponen **en las pausas**, nunca encima de una palabra.
- **Música:** arpegios suaves de pluck (Karplus-Strong) en Do mayor, 96–112 bpm, al 14 %. Viene en `herramientas/sfx_base.py`.
- **Volumen final:** `loudnorm I=-14 TP=-1.5`.

## 5. Proceso que le funciona a Lewys

1. **Si da solo un tema**, la IA escribe el guion: gancho que se mueve desde el primer cuadro, bucle abierto que se cierra antes del final, números antes que letras, explicación honesta y un reto con un dato concreto (sin revelar la respuesta).
2. **Si dice «extiende la idea» o «sigue la idea para ver»**, primero se **propone** el enfoque (escenas, datos y fórmulas) y se espera su «hazlo». Si dice «haz el video a ver», se produce directo.
3. **Honestidad matemática:** su profesor es matemático puro, así que nada de «trucos» sin su porqué.
   - Si hay un truco (la escalerita √n/2, por ejemplo), se dice que es para recordar y se demuestra: triángulos, Pitágoras, complementarios.
   - Si el tema exagera («sin Pitágoras no habría internet»), se admite la exageración en el video.
   - Los datos reales llevan su fuente en pantalla (por ejemplo, Bartoš et al., 2023).
4. **«No lo hagas de nuevo, solo agrega…»:** no se vuelve a renderizar todo.
   - Se genera solo la narración nueva (una toma), se transcribe y se renderizan **solo los cuadros nuevos**.
   - Se empalman con los cuadros viejos mediante symlinks numerados y se **vuelve a mezclar todo el audio**, para que la música no salte.
   - Ver `herramientas/plan_insertos_ejemplo.py` y `herramientas/render_insertos.js` (insertos en medio) y el cierre «mándaselo a ese amigo» de `videos/pitagoras-e-internet` (cola al final).
5. **Antes del render completo**, se revisan cuadros sueltos con `stills.js` y una hoja de contacto (`sheet.py`), y se corrige lo que se encime, se corte o no se lea.
6. Al terminar, todo se sube a git: el video, `guion.md` (escenas, datos, narración), la narración original y la carpeta `fuente/`.

## 6. Pipeline técnico

```bash
# instalar (una vez)
cd herramientas && npm i            # katex, fuentes; three solo para escenas 3D
# Playwright y Chromium ya venían instalados en el entorno.
```

1. Escribe la escena en un HTML con una función determinista `renderAt(t)` y `window.frame(t)`. Toma de base `plantilla/escena-ejemplo.html`, que trae fondo, marca, karaoke, `lab()`/`form()` con KaTeX y títulos por escena. El HTML usa `node_modules/` relativo: crea un symlink `node_modules` en la carpeta de build.
2. Prueba cuadros: `OUT=stills node stills.js 3.0 12.5 40` y luego `python3 sheet.py hoja.jpg stills/*.jpg`.
3. Render en paralelo (4 procesos): `node render.js INICIO FIN frames`. El total de cuadros es `ceil(DURACIÓN_o / 1.15 × 30)`.
4. Efectos y música: copia `sfx_base.py` hasta antes de `# --- table clacks`, define tu lista de eventos `(tiempo_o, sonido, ganancia)` y llama `add(sfx, t0/1.15, x, g)`. Añade la sección de música del mismo archivo; genera `sfx.wav` y `music.wav`.
5. Mezcla y codifica: `herramientas/mezcla.sh voz.wav music.wav sfx.wav DUR frames salida.mp4`.

Cada carpeta `videos/*/fuente/` tiene el HTML exacto, `words.js` y el script de efectos de ese video, para copiarlos.

## 7. Videos hechos

| Carpeta | Tema | Estilo | Notas |
|---|---|---|---|
| `mesa-que-cojea` | Mesa coja y teorema de Bolzano | 3D (three.js), estilo «plano que se despliega» | Sin marca de agua |
| `chismoso-codigo-barras` | Dígito de control EAN-13 | 3D, estudio en corte | Marca de agua **incorrecta** (logo circular) |
| `logaritmo-rascacielos` | Logaritmos (sismos, dB, pH) | 3D, ciudad de datos | Marca **incorrecta**; dos etiquetas cortadas en los bordes |
| `multiplicar-con-rayitas` | Multiplicación con rayitas («método chino») | **Estilo de referencia** | Primer video en el estilo correcto |
| `seno-coseno-tangente` | Seno, coseno y tangente como «3 sombras de un punto» + ángulos notables | Estilo de referencia | Versión de 73 s y versión «con el porqué» de 151 s (5 insertos de fundamento) |
| `moneda-no-siempre-un-medio` | Probabilidad: física de la moneda (50.8 %), Bayes con frasco (73.5 %), sin memoria | Estilo de referencia | Modelo de áreas en lugar de árbol |
| `pitagoras-e-internet` | QAM/WiFi y distancia euclidiana | Estilo de referencia | Cierre «mándaselo a ese amigo» añadido después |

**Pendiente que Lewys no ha respondido:** corregir la marca de agua de los videos del código de barras y del logaritmo (y las etiquetas cortadas del logaritmo).

## 8. Errores ya cometidos (no los repitas)

- **Filtros SVG** (glow) en líneas perfectamente horizontales o verticales: con la región por defecto (`objectBoundingBox`) la línea **desaparece**. Usa `filterUnits="userSpaceOnUse" x=0 y=0 width=1080 height=1920`.
- **Marca de agua:** se usó el logo circular cuando Lewys usa la palabra «LeMa». Revisa siempre `CLAUDE.md`.
- **Encuadres:** con la cámara 3D en vertical, los objetos a ±2.4 unidades se cortan. Calcula el ancho visible: `2·d·tan(fov/2)·(9/16)`.
- **Encimados:** las fórmulas con fracciones (~150 px de alto) chocan con la píldora de subtítulos si empiezan por debajo de y≈1260.
- **Etiquetas que se salen del cuadro:** usa `white-space:nowrap` y verifica los bordes en las hojas de contacto.
- **Comandos de borrado:** `rm` con comodines lo bloquea el entorno. Usa carpetas nuevas (`OUT=s2`) en vez de borrar.
- **WebGL:** para three.js en Chromium headless usa los argumentos `--use-angle=swiftshader --enable-unsafe-swiftshader`. Va a unos 0.5 s por cuadro; las escenas solo SVG van mucho más rápido.
- **Números en KaTeX:** los espacios desaparecen dentro de KaTeX; usa `\,` como separador de miles.
- **Emojis:** Chromium headless puede no tener fuente de emojis. Evítalos en la animación.
