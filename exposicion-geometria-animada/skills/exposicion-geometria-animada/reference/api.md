# API del motor (`scripts/engine.py` + `scripts/scene_helpers.py`)

Un archivo de escenas empieza con `from scene_helpers import *` (`render.py` agrega `scripts/` al path).

## Coordenadas

Píxeles de un cuadro de 1920×1080, origen arriba a la izquierda, y hacia abajo. La figura vive en x 0–1040.
Ángulos en grados, **antihorario visual** (0° = derecha, 90° = arriba).

- `pt_on(v, ang, r)`: punto a distancia r de v en la dirección ang.
- `dir_ang(p, q)`: dirección de p hacia q.
- `lerp(a, b, u)`: interpola números, puntos y colores.
- `inter(p1, p2, p3, p4)`: intersección de las rectas p1p2 y p3p4 (None si son paralelas).
- `mid(a0, a1)`: bisectriz del arco de a0 a a1.

## Elementos (diccionarios; el nombre es la clave del estado)

| Constructor | Uso |
|---|---|
| `seg(p1, p2, color="blue", width=6, dash=False, alpha=1, z=3)` | rectas, lados, guías punteadas |
| `poly(pts, color="fill", alpha=1, z=1)` | relleno de triángulos/polígonos |
| `dot(p, color="ink", r=9)` | puntos |
| `arc(v, a0, a1, r=46, color="blue", width=4, fill="ofill", fill_alpha=0)` | ángulos (de a0 a a1, antihorario) |
| `label(text, p, size=44, color="ink", anchor="c")` | texto; `anchor`: `c` centro, `l` inicio en la línea base, `lc` inicio centrado vertical |
| `rect(p, q, color, width, fill=None, fill_alpha=0)` | marcos |
| `chevron(p, ang, size=18, color)` | marca de paralelas |

Colores con nombre: `ink blue fill gold rule div orange magenta gray green lgray white ofill mfill`, o tupla RGB 0–1.

Convención de nombres: `X.a.k` para el arco del ángulo k de la figura X y `X.L.k` para su etiqueta (así funcionan `hl`, `unhl` y el reinicio de resaltados de `begin`). Los nombres `b:…` son del panel y `title:…` del título.

## Markup de texto

`**negrita**`, `$matemática$` (letras en cursiva, espacios que no cortan), `_x` subíndice de un carácter (tras ′ se coloca debajo de la prima), `\\f{num}{den}` fracción (dentro de `$`), `{c:orange}…{/c}` color. En Python escribe `\\f` dentro de cadenas normales. Para que un texto largo con matemática pueda cortar línea, sepáralo en varios `$…$` con espacios entre ellos.

## Animaciones

- `Create(nombre, elem)`: dibuja (segmentos y arcos crecen, puntos aparecen, texto se escribe).
- `FadeIn(nombre, elem)` / `FadeOut(nombre)`.
- `Set(nombre, prop=valor, …)`: interpola propiedades (color, p1, p2, r, a0, alpha, width…).
- `Fn(f)`: `f(estado, u)` con u de 0 a 1, para movimientos compuestos (rotar una recta, deslizar un punto y recalcular intersecciones).

## Un video

```python
@video("C2", ["D4.1"])            # id único y recordatorios al pie
def C2(prev):
    st = begin(prev, "Proposición 4.3", extra_out=[...])   # limpia panel; quita lo listado
    write(st, "Supongamos que $l_1$ y $l_2$ se cortan en $R$.")
    st.play(Set("U.l1", p2=(480, 77)), Set("U.l2", p2=(412, 77)), rt=1.3)
    st.play(Create("U.R", dot(R)), FadeIn("U.Rlab", label("$R$", (R[0] + 46, R[1]))), rt=0.5)
    write(st, "Así obtenemos el triángulo $△PQR$.", *hl("U", ["al"], "orange"))
    return st
```

- `st.play(*anims, rt=dur, lag=0)`: ejecuta en paralelo (con `lag`, escalonadas).
- `st.wait(s)`.
- `write(st, texto, *anims, rt=None, color="ink")`: escribe un párrafo y avanza el cursor.
- `hl(prefijo, claves, "orange"|"magenta"|"blue")`, `unhl(prefijo, claves)`.
- `hlseg(nombre, p, q, color)`: banda translúcida sobre un segmento.
- `appear(elems, claves)`: Create/FadeIn según el tipo.

El archivo de escenas debe exponer `build_all()` (lo trae `scene_helpers`).
