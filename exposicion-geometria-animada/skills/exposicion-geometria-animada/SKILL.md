---
name: exposicion-geometria-animada
description: Crea exposiciones de geometría en PowerPoint con videos animados paso a paso (estilo "Exposicion_completa": figura a la izquierda, texto LaTeX a la derecha, recordatorio al pie, notas del orador) a partir de cualquier libro en PDF que el usuario indique. Úsala cuando pidan una exposición, presentación o diapositivas animadas de un teorema, demostración, definición o capítulo de un libro de geometría, o el reparto de una exposición por temas.
---

# Exposición de geometría animada

Convierte un tema de un libro (PDF del usuario) en un `.pptx` con:
- diapositivas de texto (portada, índice, enunciado, «Resultados que usaremos (sin demostración)», resumen) en Calibri, títulos dorados `9C5B00`;
- una diapositiva por paso de la demostración, cada una con un **video MP4** que arranca solo, dibuja la figura, escribe el texto letra a letra (fuente LaTeX CMU) y queda congelado al final;
- banda de **recordatorio** al pie con las definiciones/teoremas que usa ese paso;
- **notas del orador** en todas las diapositivas.

Detalles visuales y de estructura: `reference/estilo.md`. API del motor: `reference/api.md`. Formato del JSON de la presentación: `reference/presentacion.md`. Ejemplos completos: `examples/` (paralelismo, Prop. 4.2–4.3; Thales, Teoremas 6.1–6.2).

## Entradas

1. **El libro**: ruta a un PDF que el usuario adjunta o indica. Puede ser cualquier libro; nunca copies el PDF dentro de la skill ni en la salida.
2. **El tema**: teorema, sección, rango de proposiciones o un documento de reparto (docx/pdf) del que se toma la parte que pide el usuario. Si es ambiguo (p. ej. dos teoremas que se llaman parecido), elige el que mejor responde y dilo, o haz ambos si son consecutivos y cortos.
3. **Salida**: por defecto un `.pptx` nuevo junto a sus otros archivos (p. ej. Descargas). **Nunca sobrescribas ni modifiques una presentación existente** si el usuario no lo pidió explícitamente; si piden solo un texto o una lista (p. ej. un reparto), respóndelo en el chat sin tocar archivos.

## Requisitos (comprobar una vez)

- Python 3.10+ con `pymupdf` (`python -m pip install --user pymupdf`).
- `ffmpeg` en el PATH (Windows: `winget install Gyan.FFmpeg`).
- Las fuentes CMU vienen en `assets/fonts/`. Los símbolos (∠ ≅ △ ∥ ⟺) y las letras griegas se toman del sistema (Cambria y Times en Windows; STIX o DejaVu en otros sistemas). Si el motor avisa que no encuentra fuente de símbolos, díselo al usuario.
- Instalar paquetes o descargar fuentes es una descarga: pide permiso antes.

Ejecuta los scripts de `scripts/` con la ruta completa. Escribe los archivos de trabajo (escenas, JSON, media, vistas previas) en una carpeta de trabajo propia (scratchpad), no dentro de la skill.

## Flujo de trabajo

### 1. Leer el libro
```
python scripts/pdf_tools.py info LIBRO.pdf
python scripts/pdf_tools.py buscar LIBRO.pdf "Teorema 6\.1|Thales"
python scripts/pdf_tools.py paginas LIBRO.pdf 151-154 CARPETA
```
- `info` dice si el PDF tiene texto. Si **parece escaneado**, hace falta OCR (por ejemplo con la skill de PDF disponible); avisa que las fórmulas OCR pueden traer errores y revísalas contra las imágenes de página.
- Lee el enunciado y la prueba completos, y mira las imágenes de página para copiar la **disposición de la figura** del libro.
- Lista cada resultado previo que cita la prueba (definiciones, postulados, proposiciones, ejercicios) y búscalo en el libro para citarlo con **su número y su enunciado** (parafraseado y breve). Respeta siempre la numeración de ese libro.
- Si el libro deja la prueba al lector, redacta una prueba propia, rigurosa y con los resultados del libro, y dilo en la presentación y al usuario.

### 2. Guionizar
Estructura típica (ver `reference/estilo.md`):
portada → índice → (repaso de definiciones + videos) → por cada resultado: enunciado → resultados que usaremos → videos de la prueba (uno por paso) → ejemplos → resumen.
- Un paso lógico por video, 5–18 s. El panel de texto se vacía en cada video; la figura se conserva y evoluciona.
- Casos de la prueba que el libro omite o solo dibuja uno: añádelos y señálalos.
- Recordatorio al pie: los 1–3 resultados que usa ese paso.
- Ejemplos numéricos al final cuando ayuden a entender.

### 3. Escribir las escenas
Copia `templates/escenas_plantilla.py` a la carpeta de trabajo y escribe un `@video(id, refs)` por paso. Usa funciones constructoras de figura (como `figT()` o `figH()` en los ejemplos) para que la misma figura se reutilice entre videos. Markup de texto: `**negrita**`, `$matemática$`, `_1` subíndice, `\\f{num}{den}` fracción, `{c:orange}…{/c}` color.

### 4. Vista previa y revisión
```
python scripts/render.py ESCENAS.py TRABAJO preview
```
Mira **cada** `TRABAJO/preview/*_end.png` (y algunos `_mid`). Busca: etiquetas encima de líneas, textos que se cortan o se desbordan del panel (el script avisa), colores que no corresponden, figuras fuera del cuadro. Corrige y repite solo los videos cambiados (`preview ID1,ID2`).

### 5. Render
```
python scripts/render.py ESCENAS.py TRABAJO render
```
Tarda ~10–25 s por video. Ejecútalo en segundo plano si son muchos. Si un video tarda muchísimo, probablemente el equipo se suspendió; sigue esperando.

### 6. Armar el PowerPoint
Escribe `TRABAJO/presentacion.json` (formato en `reference/presentacion.md`; ejemplo en `examples/thales_presentacion.json`) con los recordatorios (`refs`), sugerencias para el orador (`tips`) y la lista de diapositivas. Luego:
```
python scripts/build_deck.py TRABAJO/presentacion.json SALIDA.pptx
python scripts/check_pptx.py SALIDA.pptx
```
`check_pptx.py` debe terminar con `problems: 0`.

### 7. Verificación visual
En Windows con PowerPoint instalado:
```
powershell -File scripts/export_slides.ps1 SALIDA.pptx CARPETA 1,2,3
```
Abre la presentación con PowerPoint, exporta esas diapositivas a PNG y confirma que abre. Revisa las de texto (líneas que se parten mal, títulos muy largos). Si no hay PowerPoint, dilo: la estructura está verificada, la vista final no.

### 8. Entregar
Di dónde quedó el archivo, cuántas diapositivas y videos tiene, qué tema cubre (con números de página del libro), qué añadiste por tu cuenta (pruebas propias, casos extra, ejemplos) y qué no pudiste verificar (por ejemplo, que no se proyectó en modo presentación).

## Reglas

- Contenido fiel al libro: mismo orden lógico, misma numeración, mismos nombres de puntos cuando sea razonable.
- No reproduzcas párrafos largos del libro: enunciados breves y parafraseados.
- No modifiques archivos del usuario que no pidió cambiar.
- Si el pedido es solo una opinión, clasificación o reparto, responde en texto.
