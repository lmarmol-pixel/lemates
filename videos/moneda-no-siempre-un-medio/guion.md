# Guion · ¿Cara? No siempre es un medio

Short vertical de unos 83 s para lemates2.71, con el estilo de los videos de referencia. La narración es la voz clonada de Lewys (eleven_v4), acelerada un 15 %.

## Escenas

1. **Gancho:** una moneda gira. «¿50 %? ¿½?», y el ½ se agrieta: «¿siempre?».
2. **La física (dato real):** el contador sube hasta 350 757 lanzamientos. La moneda cae del mismo lado con que empezó el **50.8 %** de las veces, contra 49.2 %, con la línea del 50 % marcada. Se ve $P(\text{mismo lado})\approx0.508\neq\tfrac12$. Fuente en pantalla: Bartoš et al., 2023.
3. **Lo que sabes:** $P(\text{cara}\mid\text{lo que sabes})$.
4. **El frasco:** hay 10 monedas y 1 tiene dos caras (dorada). Sacas una al azar y salen C, C, C. ¿Y la próxima?
5. **Modelo de áreas (Bayes):** la trucada empieza en 10 % y las normales en 90 %. Con tres caras, la parte normal se reduce a ⅛ y la trucada se queda entera. Al reescalar quedan 47 % y 53 %:
   $P(\text{trucada}\mid CCC)=\dfrac{0.1}{0.1+0.9\cdot\frac18}\approx0.47$.
6. **La próxima:** toda la parte trucada es cara y la normal es mitad y mitad:
   $0.47\cdot1+0.53\cdot\tfrac12\approx0.735$, o sea **73.5 %**, y el ½ queda tachado.
7. **Teorema de Bayes:** $P(A\mid B)=\dfrac{P(B\mid A)\,P(A)}{P(B)}$. Lo que sabías se convierte en lo que sabes.
8. **Sin memoria:** con una moneda justa, aunque salgan cinco caras seguidas, $P(C\mid CCCCC)=\tfrac12$.
9. **Reto:** ¿qué tarda más en promedio en salir, CC o CX? La respuesta, que no sale en el video, es que CC tarda 6 lanzamientos y CX tarda 4.

## Datos que respeta el video

* F. Bartoš et al. (2023), *Fair coins tend to land on the same side they started*: 350 757 lanzamientos, 50.8 % del mismo lado con que empezó. Confirma la predicción de Diaconis, Holmes y Montgomery (2007). El sesgo es hacia **el lado de inicio**, no hacia «cara».
* $P(\text{trucada}\mid CCC)=\frac{0.1}{0.2125}=0.4706$ y $P(C)=0.4706+0.5294\cdot0.5=0.7353$.
* En una moneda justa, los lanzamientos son independientes (la falacia del jugador).

## Narración (ElevenLabs, eleven_v4, una sola toma)

[excited] ¿Cuál es la probabilidad de que una moneda salga cara? ¿Cincuenta por ciento? ¿Un medio? [pause] ¿Y si te digo que no siempre? [pause] Primero, la física. En el dos mil veintitrés, unos investigadores lanzaron monedas más de trescientas cincuenta mil veces. ¿El resultado? La moneda cae del mismo lado con que empezó el cincuenta coma ocho por ciento de las veces. No es un medio exacto: la moneda real se tambalea un poquito. [pause] Pero lo más interesante no está en la moneda: está en lo que tú sabes. [pause] Mira: en un frasco hay diez monedas, y una de ellas tiene dos caras. Sacas una al azar, la lanzas tres veces… y salen tres caras. ¿Cuál es la probabilidad de que la próxima sea cara? [pause] Con una moneda normal, tres caras seguidas pasan una vez de cada ocho. Con la trucada, pasan siempre. [pause] Así que la trucada pasa de ser una entre diez… a casi la mitad de los casos: cuarenta y siete por ciento. [pause] Y ahora sí: cuarenta y siete por ciento de cara segura, más cincuenta y tres por ciento de mitad y mitad… da setenta y tres coma cinco por ciento. ¡No es un medio! [pause] Esto es el teorema de Bayes: la probabilidad cambia con lo que sabes. [pause] [curious] Pero ojo: si sabes que la moneda es justa y salen cinco caras seguidas, la próxima sigue siendo un medio. La moneda no tiene memoria. [pause] Ahora tú: lanza una moneda hasta que salga cara, cara. Después, hasta que salga cara, cruz. ¿Cuál crees que tarda más en promedio? Escríbelo en los comentarios.
