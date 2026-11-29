# Estilo de video: «Cubo giratorio»

Estilo de referencia para los videos de LeMates. Sale de un video de referencia de 8 s
(vertical 9:16, 720×1280, 25 fps): un cubo tipo Rubik de 3×3 cuyas caras son
ilustraciones de marca flotando en un plató gris claro, girando y moviendo sus capas.

Se copia **el método** (forma, luz, cámara, ritmo), no el contenido: las caras del cubo
llevan siempre contenido propio de LeMates (números, fórmulas, ilustraciones, logo).

## Medidas de la referencia

| Medida | Valor |
|---|---|
| Duración | 7,9 s, un solo plano, sin cortes |
| Formato | vertical 9:16 |
| Movimiento | 100 % de los fotogramas; la cámara está quieta y se mueve el objeto |
| Golpes de movimiento | cada ~2 s (picos en 2,0 · 4,1 · 5,9 s) |
| Brillo / contraste | alto (178/255) y suave (36) |
| Saturación global | baja (9 %): fondo neutro, el color lo pone solo el cubo |
| Temperatura | neutra, un pelo cálida |

Paleta de la referencia: fondo gris perla `#c0bebc` (≈80 % del cuadro), y en el cubo
azul tinta `#334051`, frambuesa `#b74648`, gris azulado `#898d9a`, blanco roto `#dad8d9`
y melocotón `#dea18d`, más verde bosque y naranja. Para LeMates se usa una paleta propia
de la misma familia: fondo neutro claro y 5-6 colores sólidos con un acento.

## Cómo se construye

- **Protagonista único**: un cubo 3×3 de 27 piezas centrado, ocupa ~60 % del ancho y
  queda en el centro óptico (un poco por encima de la mitad). Nada más en el cuadro.
- **Piezas**: cubitos con **bisel redondeado** y una ranura oscura fina entre ellos
  (se lee la separación). Cada cara de cada pieza es una **tesela ilustrada distinta**:
  patrones planos, iconos, texto pequeño, un código QR, el logo. Colores planos saturados
  sobre un acabado de **plástico satinado** (brillo especular suave, sin reflejos de espejo).
- **Las caras cuentan algo**: al girar, el cubo enseña caras nuevas. Cada cara es un
  "panel" del mensaje (en LeMates: un número, una cuenta, una ilustración, el logo LeMa).
- **Plató**: fondo **infinito gris claro** con un degradado muy suave (más oscuro hacia el
  horizonte, a media altura). Sin suelo visible, el cubo flota. Sombra de contacto muy
  difusa debajo, apenas insinuada.
- **Luz**: de estudio, grande y suave desde arriba-delante (caja de luz), relleno pareja,
  sin lado claro marcado. Brillos suaves en las aristas biseladas. Nada de neón ni contraste
  cálido/frío fuerte: es un estilo limpio, de producto, luminoso.
- **Cámara**: fija o con una deriva mínima; encuadre cerrado, ligera vista desde arriba
  (se ve la cara superior). Profundidad de campo suave: el cubo nítido, el fondo liso.
- **Movimiento** (lo que lo hace vivo):
  1. El cubo **siempre está rotando** sobre sí mismo (giro libre en varios ejes, cambia de
     dirección en cada golpe).
  2. Cada ~2 s hay un **golpe**: una capa (fila o columna) gira 90° de forma rápida con
     **easing fuerte** (arranca y frena seco, con un pequeño rebote), mientras el cubo
     entero da un giro rápido.
  3. **Desenfoque de movimiento marcado** en los giros rápidos (las teselas se emborronan)
     y nítido en los tramos lentos, para que se puedan leer las caras.
  4. Termina en una pose limpia de tres cuartos donde se leen bien tres caras.
- **Ritmo**: lento-rápido-lento cada ~2 s; nunca se para del todo. Sin cortes.
- **Texto**: no lleva rótulos encima; todo el texto vive **dentro de las teselas**.

## Reglas para los videos de LeMates con este estilo

- Vertical 9:16, 1080×1920, un solo plano continuo (o varios planos del mismo cubo).
- Marca de agua «LeMa» arriba a la izquierda todo el video, sin animar y sin taparla.
- Las teselas llevan el contenido del guion: dígitos, operaciones, fórmulas en LaTeX
  (renderizadas como textura), ilustraciones planas y el logo. Un mensaje a la vez: cada
  golpe deja de frente la cara que corresponde a la frase de la voz en ese momento.
- Sincroniza los golpes de giro con los momentos fuertes de la narración (cada 2-3 s).
- Paleta: fondo gris claro neutro + colores sólidos de LeMates; un solo acento.

## Cómo hacerlo con la skill motion-3d

- Cubo: 27 piezas `ctx.caja` (con bisel) agrupadas, cada una con 6 materiales de
  `ctx.textura2d` (una ilustración por cara) sobre plástico satinado
  (`roughness` ≈ 0,35, algo de `clearcoat`).
- Giro de capa: agrupa las 9 piezas de la capa en un `Group` temporal y gíralo 90° con
  easing (`ease.anticipa` o `ctx.muelle`); calcula las posiciones solo a partir de `t`.
- Plató: `ctx.fondo({ tipo: 'radial' })` en grises claros, `ctx.luces.estudio`,
  `ctx.sombraContacto` muy suave, `apertura` ≈ 0,3, motion blur en calidad final.
- Postproceso: tone mapping `neutro` (para que los colores de marca salgan exactos),
  bloom casi apagado, grano y viñeta mínimos.
