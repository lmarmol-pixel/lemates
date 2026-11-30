# Guion · Tres sombras de un punto (seno, coseno y tangente)

Short vertical de unos 73 s para lemates2.71, con el estilo de los videos de referencia. Es una forma poco común de explicar el círculo unitario: seno, coseno y tangente son **tres sombras de un mismo punto**. Para los ángulos notables uso el truco de la escalerita $\frac{\sqrt n}{2}$. La narración es la voz clonada de Lewys (eleven_v4), acelerada un 15 %.

## Escenas

1. **Gancho:** «3 sombras de un punto». Un punto da vueltas en el círculo y salen las tres sombras: la rosada en la pared (seno), la azul en el piso (coseno) y el láser amarillo (tangente).
2. **Bucle abierto:** «¿dónde se rompe la tangente?» queda como etiqueta en la esquina.
3. **Círculo de radio 1:** se dibuja el círculo con el radio 1 y aparece el ángulo θ.
4. **Lámpara arriba:** la luz cae vertical y la sombra del punto en el piso es el coseno.
5. **Lámpara al lado:** la luz va horizontal y la sombra en la pared es el seno.
6. **Láser:** sale desde el centro, pasa por el punto y choca con la pared pegada al círculo ($x=1$). La altura del choque es la tangente.
7. **Ángulos notables:** los puntos de 0°, 30°, 45°, 60° y 90° proyectan sus senos, que forman una escalerita $\frac{\sqrt0}{2}, \frac{\sqrt1}{2}, \frac{\sqrt2}{2}, \frac{\sqrt3}{2}, \frac{\sqrt4}{2}$. Se simplifican a $0, \frac12, \frac{\sqrt2}{2}, \frac{\sqrt3}{2}, 1$.
8. **Coseno:** la misma escalera, pero al revés (barras azules).
9. **Tangente:** $\tan\theta=\frac{\operatorname{sen}\theta}{\cos\theta}$. El láser choca a 0.58 en 30°, a 1 en 45° y a 1.73 en 60°.
10. **Se cierra el bucle:** en 90° el láser apunta hacia arriba, paralelo a la pared, y nunca choca. Por eso $\tan 90^\circ$ no existe.
11. **Reto:** «Ahora tú: sen 150° = ?». La pista es mirar la sombra en la pared. La respuesta es $\frac12$.

## Datos que respeta el video

* La sombra «desde arriba» es la proyección sobre el eje $x$ (coseno). La sombra «desde el lado» es la proyección sobre el eje $y$ (seno).
* La tangente es la altura donde la recta del ángulo corta la recta tangente $x=1$. Por triángulos semejantes, $\tan\theta=\frac{\operatorname{sen}\theta}{\cos\theta}$.
* $\tan 30^\circ=\frac{1}{\sqrt3}\approx0.577$ y $\tan 60^\circ=\sqrt3\approx1.732$.

## Narración (ElevenLabs, eleven_v4, una sola toma)

[excited] Seno, coseno y tangente no son fórmulas raras: son tres sombras de un mismo punto. [pause] Y al final te enseño el ángulo donde la tangente se rompe. [pause] Mira: un círculo de radio uno, y un punto que da vueltas. [pause] Prende una lámpara arriba: la sombra del punto en el piso es el coseno. [pause] Pon la lámpara al lado: la sombra en la pared es el seno. [pause] Y la tangente: un láser desde el centro, que choca con otra pared pegada al círculo. La altura donde choca es la tangente. [pause] [curious] Ahora, los ángulos famosos, con un truco que casi nadie enseña. El seno de cero, treinta, cuarenta y cinco, sesenta y noventa grados es raíz de cero, raíz de uno, raíz de dos, raíz de tres y raíz de cuatro… todo entre dos. [pause] Una escalerita: cero, un medio, raíz de dos entre dos, raíz de tres entre dos, y uno. [pause] El coseno es la misma escalera, pero al revés. [pause] ¿Y la tangente? Seno entre coseno. En treinta da cero coma cincuenta y ocho, en cuarenta y cinco da uno exacto, y en sesenta, uno coma setenta y tres. [pause] ¿Y en noventa? El láser apunta derechito hacia arriba, paralelo a la pared… y nunca choca. Por eso la tangente de noventa no existe. [pause] Ahora tú: ¿cuánto es el seno de ciento cincuenta grados? Pista: mira la sombra en la pared. Escríbelo en los comentarios.

## Versión con el porqué (`tres-sombras-de-un-punto-con-el-porque.mp4`, 151 s)

Al video original le inserté cinco momentos de fundamento, sin rehacerlo. Así cada truco queda demostrado:

1. **Después de la tangente:** por qué las sombras son seno y coseno. $\operatorname{sen}\theta=\frac{\text{op}}{\text{hip}}$ y la hipotenusa es el radio, que mide 1, así que el seno es la altura y el coseno la base. En el triángulo grande que llega a la pared, el adyacente mide 1, y por eso $\tan\theta=\frac{\text{op}}{\text{ady}}=\frac{h}{1}=h$.
2. **Después de la escalerita:** de dónde salen los valores. El triángulo equilátero de lado 1 partido a la mitad tiene base $\frac12$ y, por Pitágoras, altura $h=\sqrt{1-\frac14}=\frac{\sqrt3}{2}$, lo que da 30° y 60°. Para 45°, $x^2+x^2=1\Rightarrow x=\frac{\sqrt2}{2}$. La escalera es solo para recordar.
3. **Después del coseno:** por qué va al revés. $30^\circ+60^\circ=90^\circ$, así que $\cos\theta=\operatorname{sen}(90^\circ-\theta)$: lo que para un ángulo es la altura, para el otro es la base.
4. **Después de la tangente notable:** $\tan30^\circ=\frac{1/2}{\sqrt3/2}=\frac{1}{\sqrt3}\approx0.58$, $\tan45^\circ=1$ y $\tan60^\circ=\sqrt3\approx1.73$.
5. **Después de 90°:** $\tan90^\circ=\frac{\operatorname{sen}90^\circ}{\cos90^\circ}=\frac{1}{0}$, que no existe porque no se divide entre cero.

Narración de los insertos (una sola toma, eleven_v4):

[curious] ¿Y por qué estas sombras son el seno y el coseno? En un triángulo rectángulo, el seno es cateto opuesto entre hipotenusa, y el coseno es cateto adyacente entre hipotenusa. Aquí la hipotenusa es el radio, y mide uno. Dividir entre uno no cambia nada: el seno es la altura, y el coseno es la base. Y la tangente es opuesto entre adyacente: en el triángulo grande, que llega a la pared, el adyacente mide uno, así que la tangente es justo esa altura. [pause] [curious] Pero ojo: la escalera es solo para recordar. El porqué viene de dos triángulos. Para treinta y sesenta, toma un triángulo equilátero de lado uno y pártelo a la mitad: el lado corto mide un medio, y por Pitágoras, la altura mide raíz de uno menos un cuarto: raíz de tres entre dos. Para cuarenta y cinco, los dos catetos son iguales: equis al cuadrado más equis al cuadrado es uno, así que equis es raíz de dos entre dos. [pause] ¿Y por qué al revés? Porque en ese mismo triángulo, treinta y sesenta suman noventa: lo que para uno es la altura, para el otro es la base. [pause] Sale de dividir: un medio entre raíz de tres sobre dos da uno entre raíz de tres. En cuarenta y cinco, seno y coseno son iguales, y da uno. Y en sesenta, raíz de tres. [pause] Y la cuenta lo confirma: el coseno de noventa es cero, y entre cero no se puede dividir.
