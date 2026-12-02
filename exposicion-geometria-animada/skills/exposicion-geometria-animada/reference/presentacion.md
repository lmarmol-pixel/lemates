# Formato de `presentacion.json` (para `build_deck.py`)

```json
{
  "title": "Exposición — Tema",          // propiedades del archivo
  "media_dir": "media",                   // carpeta con meta.json (relativa al JSON)
  "refs": { "D4.1": ["Definición 4.1 (Rectas paralelas): ", "dos rectas son paralelas si no se cortan."] },
  "tips": { "C2": "Sugerencia para el orador en el video C2." },
  "slides": [ ... ]
}
```

`refs`: rótulo en negrita + enunciado breve. Cada clave usada en `@video(id, refs)` debe existir aquí.

## Tipos de diapositiva

```json
{"type": "title", "kicker": "Exposición", "title": "…", "subtitle": "Autor, Libro", "detail": "Capítulo · resultados · págs.", "notes": "…"}
{"type": "index", "items": [["Bloque", "subtítulo"], …], "notes": "…"}
{"type": "defs", "title": "…", "body_size": 20, "blocks": [["Definición 4.1 (…)", "texto"], …], "notes": "…"}
{"type": "statement", "title": "Teorema 6.1 (…)", "size": 30, "top": false,
 "lines": ["enunciado", {"text": "versión simbólica", "gold": true}, {"label": "(a)", "text": "…"}], "notes": "…"}
{"type": "results", "items": ["Definición 2.6 (…): …", …], "notes": "…"}
{"type": "video", "id": "C2", "tip": "opcional"}
```

- `statement`: con más de 3 líneas o `"top": true` se coloca arriba (para listas largas como (a)–(j)).
- Los videos toman duración, recordatorios y «texto nuevo en pantalla» de `meta.json`.
- Calibri no trae algunos símbolos; PowerPoint los sustituye. Usa `l₁`, `∥`, `≅`, `∠` en Unicode y fracciones como `BC / B′C′`.
- Evita que la línea dorada sea tan larga que se parta en dos.
