# Estilo de video: «Plató claro»

Estilo visual por defecto de los videos de LeMates. Sale de un video de referencia de 8 s
(vertical 9:16, 25 fps). **Se copia la forma de hacer el motion y el aspecto de los gráficos,
nunca el objeto de la referencia** (era un cubo tipo Rubik: no se usa). Cada video
construye sus propios objetos según el tema: una montaña de bloques para el gradiente,
una balanza para ecuaciones, etc.

## Medidas de la referencia

| Medida | Valor |
|---|---|
| Duración | ~8 s, un solo plano continuo, sin cortes |
| Formato | vertical 9:16 |
| Movimiento | 100 % de los fotogramas; la cámara casi quieta, se mueven los objetos |
| Golpes de movimiento | cada ~2 s (en la referencia: 2,0 · 4,1 · 5,9 s) |
| Brillo / contraste | alto (178/255) y suave (36) |
| Saturación global | baja (9 %): el fondo es neutro y el color lo ponen solo los objetos |
| Temperatura | neutra, apenas cálida |

## El aspecto (los gráficos)

- **Plató**: fondo infinito **gris perla** (`#cfccc8` aprox.) con un degradado radial muy
  suave; sin suelo visible. Los objetos **flotan**, con una sombra de contacto muy difusa.
- **Objetos**: piezas sólidas con **bisel redondeado** y ranuras finas entre piezas.
  Acabado de **plástico satinado** (brillo suave, nada de espejo ni metal).
- **Color**: colores **planos y sólidos** sobre las piezas (azul tinta, melocotón, verde
  bosque, frambuesa, pizarra, crema) con **un acento** (ámbar). El resto del cuadro, neutro.
- **Gráficos y texto impresos en los objetos**: ilustraciones planas, patrones, fórmulas
  e iconos van pegados en las caras de las piezas como si fueran impresos. No hay rótulos
  flotando encima de la imagen: si hay que escribir algo, va sobre una pieza (una tarjeta,
  una placa, la cara de un bloque).
- **Luz**: de estudio, grande y suave desde arriba-delante, relleno parejo, sin contraste
  cálido/frío fuerte ni neón. Imagen limpia y luminosa.

## El movimiento (cómo está hecho el motion)

1. **Nada está quieto nunca**: el protagonista gira despacio todo el tiempo.
2. **Golpes cada ~2 s**: un movimiento rápido con **easing fuerte** (arranca y frena seco,
   con un pequeño rebote): un giro brusco, una pieza que salta, una tarjeta que se voltea.
3. **Ritmo lento-rápido-lento**: entre golpes hay calma para leer.
4. **Desenfoque de movimiento** marcado en los golpes, nítido en la calma (solo sale con
   tarjeta gráfica).
5. **Un solo plano**, la cámara fija o con una deriva mínima, encuadre cerrado y un poco
   desde arriba.
6. Termina en una **pose limpia** de tres cuartos.

## Reglas para LeMates

- Vertical 9:16, 1080×1920. Marca de agua «LeMa» arriba a la izquierda todo el video, sin animar.
- Un mensaje a la vez; cada golpe trae el mensaje siguiente.
- Matemática con tipografía de LaTeX (fuentes KaTeX de `algebra/katex/fonts`).
- Con la skill motion-3d: `ctx.fondo` radial gris, `ctx.luces.estudio` suave,
  `ctx.caja` con bisel y `ctx.mat.plastico` (`roughness` ≈ 0,35, algo de `clearcoat`),
  `ctx.textura2d` para los gráficos impresos, `tonemap: 'neutro'`, bloom casi apagado.
