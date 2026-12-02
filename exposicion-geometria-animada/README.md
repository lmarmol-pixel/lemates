# Exposición de geometría animada (skill para Claude)

Convierte un tema de **cualquier libro de geometría en PDF** en una presentación de PowerPoint con:

- diapositivas de texto (portada, índice, enunciados, «Resultados que usaremos», resumen);
- una diapositiva por paso de la demostración con un **video animado** que dibuja la figura, escribe el texto con letra de LaTeX y queda congelado al final;
- recordatorios al pie y notas del orador en todas las diapositivas.

El estilo es el de la exposición «Exposicion_completa» (Leal, *Geometría métrica plana*).

## Cómo se usa

Con la skill instalada, en Claude:

> Haz una exposición del Teorema de Pitágoras del libro `C:\ruta\MiLibro.pdf`.

> Usa este libro y el reparto adjunto, y haz solo los temas del grupo 2.

El libro **no** va en este repositorio: lo indicas cada vez (adjunto o con su ruta). Funciona con PDFs con texto. Los escaneados necesitan OCR primero y conviene revisar las fórmulas.

## Requisitos

- Python 3.10 o superior y la librería PyMuPDF:
  ```
  python -m pip install --user pymupdf
  ```
- ffmpeg (en Windows: `winget install Gyan.FFmpeg`).
- Fuentes de símbolos del sistema: en Windows ya están (Cambria y Times). En macOS o Linux, STIX o DejaVu.
- Opcional: PowerPoint en Windows, para la verificación visual automática.

## Instalación

**Claude Code (como plugin, desde GitHub):**
```
/plugin marketplace add TU_USUARIO/exposicion-geometria-animada
/plugin install exposicion-geometria-animada@exposicion-geometria-animada
```

**Claude Code (copia local):** copia `skills/exposicion-geometria-animada` a `~/.claude/skills/` (en Windows, `C:\Users\TU_USUARIO\.claude\skills\`).

**claude.ai:** comprime la carpeta `skills/exposicion-geometria-animada` en un .zip y súbela en *Configuración → Capacidades → Skills*.

## Contenido

```
skills/exposicion-geometria-animada/
  SKILL.md                  instrucciones que sigue Claude
  scripts/
    pdf_tools.py            buscar y leer páginas del libro
    engine.py               motor de animación (PyMuPDF + ffmpeg)
    scene_helpers.py        utilidades para escribir los videos
    render.py               vista previa y render de los videos
    build_deck.py           arma el .pptx desde un JSON
    check_pptx.py           verificación de estructura del .pptx
    export_slides.ps1       abre con PowerPoint y exporta capturas (Windows)
  assets/
    base.pptx               tema y diseños de la presentación original (sin diapositivas)
    fonts/                  CMU Serif (licencia SIL OFL, ver OFL.txt)
  reference/                estilo, API del motor, formato del JSON
  templates/                plantilla de escenas y de presentación
  examples/                 paralelismo (Prop. 4.2–4.3) y Thales (Teoremas 6.1–6.2)
```

## Licencias

- Fuentes CMU Serif (Computer Modern Unicode): SIL Open Font License 1.1 (`assets/fonts/OFL.txt`).
- Los ejemplos citan brevemente enunciados del libro de Leal con fines educativos. Si el repositorio será público, revisa si quieres conservarlos.
