# Guion · ¿Sin Pitágoras, sin internet?

Short vertical de unos 67 s para lemates2.71, con el estilo de los videos de referencia. La narración es la voz clonada de Lewys (eleven_v4), acelerada un 15 %.

## Escenas

1. **Gancho:** un triángulo rectángulo con sus cuadrados a², b² y c² se convierte en el ícono del WiFi. «Este video te llegó gracias a un triángulo de hace 2500 años».
2. **¿Es cierto?:** sale el sello «Exagerado…» y luego «…pero».
3. **Ondas:** «0110 1001» tachado. El WiFi manda una onda con dos perillas, coseno y seno.
4. **Cada onda es un punto:** (cos, sen) en un plano.
5. **La constelación:** 16 puntos (16-QAM), cada uno con 4 bits en código Gray, por ejemplo 1001.
6. **El ruido:** la onda rebota en las paredes y llega movida. El punto recibido (1.7, 0.6) ya no cae exacto.
7. **Pitágoras al rescate:** la cámara se acerca y salen triángulos rectángulos del punto recibido a cada candidato. Las distancias son 0.81, 1.36, 1.75 y 2.06, con $d=\sqrt{(\Delta x)^2+(\Delta y)^2}$. Gana el más cercano: el punto 1111.
8. **Escala:** el WiFi 6 usa 1024-QAM, con 1024 puntos de 10 bits cada uno, y la cuenta se hace millones de veces por segundo.
9. **Cierre honesto:** alguien lo habría descubierto de otra forma, pero el internet que tienes en la mano está construido sobre $a^2+b^2=c^2$.
10. **Reto:** recibiste (2, 2.5). ¿Te mandaron (1, 3) o (3, 1)? La respuesta, que no sale en el video: $d^2=1+0.25=1.25$ contra $1+2.25=3.25$, así que te mandaron **(1, 3)**.

11. **Cierre (añadido):** «Y mándaselo a ese amigo que siempre dice: ¿y el teorema de Pitágoras para qué sirve?». Aparece un chat: el amigo pregunta «¿Pitágoras pa’ qué sirve?» y la respuesta es este video.

## Datos que respeta el video

* El WiFi, el 4G/5G y los módems de cable usan modulación QAM: cada símbolo es un punto (I, Q) que equivale a amplitudes de coseno y seno.
* El receptor decide el símbolo más probable con la distancia euclidiana (Pitágoras). En la práctica compara $d^2$ sin sacar la raíz, y sigue siendo la misma idea.
* WiFi 6 (802.11ax) incluye 1024-QAM, con 10 bits por símbolo.
* La afirmación «sin Pitágoras no habría internet» se presenta como exageración. El video aclara que la idea se habría descubierto por otro camino.

## Narración (ElevenLabs, eleven_v4, una sola toma)

[excited] Este video te llegó gracias a un triángulo de hace dos mil quinientos años. [pause] ¿Sin el teorema de Pitágoras no existiría el internet? Exagerado… pero escucha esto. [pause] Tu WiFi no manda ceros y unos así nomás. Manda una onda con dos perillas: una de coseno y una de seno. [pause] Cada combinación de perillas es un punto en un plano. [pause] Y el WiFi usa una cuadrícula de puntos: con dieciséis puntos, cada punto vale cuatro bits. [pause] Pero la onda viaja por el aire, rebota en las paredes… y llega movida. El punto ya no cae exacto. [pause] [curious] ¿Cómo sabe tu celular cuál punto le mandaron? Mide la distancia a cada punto de la cuadrícula… con Pitágoras: raíz de equis al cuadrado más ye al cuadrado. Y gana el más cercano. [pause] El WiFi seis usa hasta mil veinticuatro puntos, y tu celular hace esta cuenta millones de veces por segundo. [pause] Así que sin Pitágoras, ¿no habría internet? Alguien lo habría descubierto de otra forma. Pero el internet que tienes en la mano está construido sobre a al cuadrado más be al cuadrado igual a ce al cuadrado. [pause] Ahora tú: tu celular recibió el punto dos, dos coma cinco. ¿Cuál le mandaron: el uno, tres, o el tres, uno? Escríbelo en los comentarios.

Cierre (toma aparte, misma voz): [warm] Y mándaselo a ese amigo que siempre dice: «¿y el teorema de Pitágoras para qué sirve?» [laughs softly]
