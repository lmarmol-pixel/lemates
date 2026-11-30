"""
Animación (sin sonido): Suma de cubos  a³ + b³ = (a + b)(a² − ab + b²)

Renderizar:
    manim -qh suma_de_cubos.py SumaDeCubos
"""
from manim import *

A_COL = BLUE
B_COL = GREEN
SIGN_COL = YELLOW
CAP_COL = GREY_A


def tint(m, cmap=None):
    """Colorea las letras a (azul) y b (verde) dentro de un MathTex."""
    cmap = cmap or {"a": A_COL, "b": B_COL}
    for part in m:
        s = part.tex_string.replace("\\cdot", "·")
        chars = [c for c in s if c not in "^{} "]
        if len(chars) != len(part):
            continue
        for c, glyph in zip(chars, part):
            if c in cmap:
                glyph.set_color(cmap[c])
    return m


def colored(parts, colors, font_size=54):
    m = MathTex(*parts, font_size=font_size)
    for i, col in colors.items():
        m[i].set_color(col)
    return m


def badge(n, scale=1.0):
    c = Circle(radius=0.22, color=SIGN_COL, fill_color=SIGN_COL, fill_opacity=1)
    t = Text(str(n), font_size=24, color=BLACK, weight=BOLD).move_to(c)
    return VGroup(c, t).scale(scale)


class SumaDeCubos(Scene):
    def construct(self):
        self.cap = None
        self.intro()
        self.que_es()
        F = self.formula()
        self.por_que(F)
        self.ejemplo(
            "Ejemplo 1",
            [
                (["x^3", "+", "8"], {0: A_COL, 2: B_COL}),
                (["=", "x^3", "+", "2^3"], {1: A_COL, 3: B_COL}),
                (["=", "(", "x", "+", "2", ")", "(", "x^2", "-", "x", "\\cdot", "2", "+", "2^2", ")"],
                 {2: A_COL, 4: B_COL, 7: A_COL, 9: A_COL, 11: B_COL, 13: B_COL}),
                (["=", "(", "x", "+", "2", ")", "(", "x^2", "-", "2x", "+", "4", ")"],
                 {2: A_COL, 4: B_COL}),
            ],
            ("a = x", "b = 2"),
            "8 = 2³, así que escribimos cada término como un cubo",
        )
        self.ejemplo(
            "Ejemplo 2",
            [
                (["8m^3", "+", "27"], {0: A_COL, 2: B_COL}),
                (["=", "(2m)^3", "+", "3^3"], {1: A_COL, 3: B_COL}),
                (["=", "(", "2m", "+", "3", ")", "(", "(2m)^2", "-", "(2m)", "(3)", "+", "3^2", ")"],
                 {2: A_COL, 4: B_COL, 7: A_COL, 9: A_COL, 10: B_COL, 12: B_COL}),
                (["=", "(", "2m", "+", "3", ")", "(", "4m^2", "-", "6m", "+", "9", ")"],
                 {2: A_COL, 4: B_COL}),
            ],
            ("a = 2m", "b = 3"),
            "8m³ = (2m)³  y  27 = 3³",
        )
        self.resumen()

    # ---------------------------------------------------------------- utilidades
    def say(self, text, wait=2.0):
        new = Text(text, font_size=30, color=CAP_COL)
        if new.width > 12.5:
            new.scale_to_fit_width(12.5)
        new.to_edge(DOWN, buff=0.55)
        if self.cap is not None:
            self.play(FadeOut(self.cap, shift=UP * 0.2), FadeIn(new, shift=UP * 0.2), run_time=0.7)
        else:
            self.play(FadeIn(new, shift=UP * 0.2), run_time=0.7)
        self.cap = new
        self.wait(wait)

    def clear_cap(self):
        if self.cap is not None:
            self.play(FadeOut(self.cap), run_time=0.5)
            self.cap = None

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        self.cap = None

    # ---------------------------------------------------------------- 1. título
    def intro(self):
        title = Text("Suma de cubos", font_size=72, weight=BOLD)
        sub = Text("Factorización paso a paso", font_size=34, color=GREY_B).next_to(title, DOWN, buff=0.4)
        f = tint(MathTex("a^3 + b^3", font_size=80)).next_to(sub, DOWN, buff=0.7)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(sub, shift=UP * 0.3))
        self.play(Write(f))
        self.wait(1.5)
        self.play(FadeOut(title, sub, f))

    # ---------------------------------------------------------------- 2. qué es
    def que_es(self):
        header = Text("¿Qué es una suma de cubos?", font_size=42).to_edge(UP, buff=0.5)
        self.play(Write(header))

        expr = MathTex("a^3", "+", "b^3", font_size=100).shift(UP * 1.0)
        tint(expr)
        self.play(Write(expr))
        br1 = Brace(expr[0], DOWN)
        br2 = Brace(expr[2], DOWN)
        t1 = Text("un cubo", font_size=28, color=A_COL).next_to(br1, DOWN)
        t2 = Text("otro cubo", font_size=28, color=B_COL).next_to(br2, DOWN)
        self.play(GrowFromCenter(br1), GrowFromCenter(br2), FadeIn(t1), FadeIn(t2))
        self.say("Dos términos que son cubos perfectos, unidos por una suma")

        cubos = MathTex("1=1^3", ",\\;", "8=2^3", ",\\;", "27=3^3", ",\\;", "64=4^3", ",\\;",
                        "125=5^3", ",\\;", "8x^3=(2x)^3", font_size=40)
        lbl = Text("Cubos perfectos:", font_size=30, color=GREY_B)
        row = VGroup(lbl, cubos).arrange(DOWN, buff=0.3).next_to(VGroup(t1, t2), DOWN, buff=0.6)
        self.play(FadeIn(lbl), LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in cubos], lag_ratio=0.25))
        self.say("Un cubo perfecto es un número o expresión elevado a la 3", wait=2.5)
        self.clear_all()

    # ---------------------------------------------------------------- 3. fórmula
    def formula(self):
        header = Text("La fórmula", font_size=42).to_edge(UP, buff=0.5)
        self.play(Write(header))

        F = MathTex("a^3", "+", "b^3", "=", "(", "a", "+", "b", ")",
                    "(", "a^2", "-", "ab", "+", "b^2", ")", font_size=76)
        tint(F).shift(UP * 0.4)
        self.play(Write(F), run_time=2.5)
        self.wait(1)

        # binomio / trinomio
        b1, b2 = Brace(F[4:9], DOWN), Brace(F[9:16], DOWN)
        t1 = Text("binomio", font_size=28).next_to(b1, DOWN)
        t2 = Text("trinomio", font_size=28).next_to(b2, DOWN)
        self.play(GrowFromCenter(b1), FadeIn(t1))
        self.play(GrowFromCenter(b2), FadeIn(t2))
        self.say("El resultado es un binomio multiplicado por un trinomio")
        self.play(FadeOut(b1, b2, t1, t2))

        # de dónde salen a y b
        arr1 = CurvedArrow(F[0].get_top() + UP * 0.1, F[5].get_top() + UP * 0.1, angle=-PI / 2.5, color=A_COL)
        arr2 = CurvedArrow(F[2].get_top() + UP * 0.1, F[7].get_top() + UP * 0.1, angle=-PI / 2.5, color=B_COL)
        self.play(Create(arr1), Create(arr2))
        self.say("Paso 1: a y b son las raíces cúbicas de cada término", wait=2.5)
        self.play(FadeOut(arr1, arr2))

        # factor 1
        rect = SurroundingRectangle(F[4:9], color=YELLOW, buff=0.12)
        self.play(Create(rect))
        self.say("Paso 2: el binomio es la SUMA de las raíces:  a + b", wait=2.5)

        # factor 2, término a término
        steps = [
            (F[10], "Paso 3: la primera raíz al cuadrado:  a²"),
            (F[11:13], "Paso 4: MENOS el producto de las raíces:  − ab"),
            (F[13:15], "Paso 5: MÁS la segunda raíz al cuadrado:  + b²"),
        ]
        for target, txt in steps:
            self.play(Transform(rect, SurroundingRectangle(target, color=YELLOW, buff=0.12)))
            self.say(txt, wait=2.5)
        self.play(FadeOut(rect))
        self.clear_cap()

        # regla de los signos
        signs = [F[6], F[11], F[13]]
        badges = VGroup(*[badge(i + 1).next_to(s, UP, buff=0.45) for i, s in enumerate(signs)])
        self.play(*[s.animate.set_color(SIGN_COL).scale(1.3) for s in signs])
        self.play(LaggedStart(*[GrowFromCenter(b) for b in badges], lag_ratio=0.3))

        rules = VGroup(
            VGroup(badge(1, 0.8), Text("Mismo signo que la expresión original  (+)", font_size=28)),
            VGroup(badge(2, 0.8), Text("Signo opuesto  (−)", font_size=28)),
            VGroup(badge(3, 0.8), Text("Siempre positivo  (+)", font_size=28)),
        )
        for r in rules:
            r.arrange(RIGHT, buff=0.3)
        rules.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(F, DOWN, buff=0.8)
        for r in rules:
            self.play(FadeIn(r, shift=RIGHT * 0.3))
            self.wait(1.2)
        self.wait(2)

        self.play(FadeOut(rules, badges, header), *[s.animate.scale(1 / 1.3) for s in signs])
        return F

    # ---------------------------------------------------------------- 4. comprobación
    def por_que(self, F):
        self.play(F.animate.scale(0.7).to_edge(UP, buff=0.4))
        header_box = SurroundingRectangle(F, color=GREY_B, buff=0.2)
        self.play(Create(header_box))
        self.say("¿Por qué funciona? Multipliquemos el lado derecho", wait=1.5)

        fs = 50
        rhs = tint(MathTex("(", "a", "+", "b", ")", "(", "a^2", "-", "ab", "+", "b^2", ")", font_size=fs))
        L2 = tint(MathTex("=", "a", "(a^2-ab+b^2)", "+", "b", "(a^2-ab+b^2)", font_size=fs))
        L3 = tint(MathTex("=", "a^3", "-", "a^2b", "+", "ab^2", "+", "a^2b", "-", "ab^2", "+", "b^3", font_size=fs))
        L4 = tint(MathTex("=", "a^3", "+", "b^3", font_size=fs + 6))
        col = VGroup(rhs, L2, L3, L4).arrange(DOWN, buff=0.45).next_to(header_box, DOWN, buff=0.45)

        self.play(TransformFromCopy(F[4:16], rhs), run_time=1.5)
        self.play(Write(L2), run_time=1.5)
        self.say("Distribuimos: a por todo el trinomio, y b por todo el trinomio", wait=2)
        self.play(Write(L3), run_time=2)
        self.say("Multiplicamos cada término", wait=1.5)

        p1 = [L3[2:4], L3[6:8]]
        p2 = [L3[4:6], L3[8:10]]
        self.say("Los términos opuestos se cancelan", wait=0.5)
        r1 = VGroup(*[SurroundingRectangle(m, color=RED, buff=0.06) for m in p1])
        self.play(Create(r1))
        self.play(*[Create(Cross(m, stroke_color=RED, stroke_width=5)) for m in p1], FadeOut(r1))
        self.wait(0.8)
        r2 = VGroup(*[SurroundingRectangle(m, color=ORANGE, buff=0.06) for m in p2])
        self.play(Create(r2))
        self.play(*[Create(Cross(m, stroke_color=ORANGE, stroke_width=5)) for m in p2], FadeOut(r2))
        self.wait(1)

        self.play(Write(L4))
        box = SurroundingRectangle(L4, color=YELLOW, buff=0.15)
        self.play(Create(box))
        self.say("¡Queda exactamente a³ + b³!  La fórmula es correcta.", wait=3)
        self.clear_all()

    # ---------------------------------------------------------------- 5. ejemplos
    def ejemplo(self, title, specs, ab, first_caption):
        header = Text(title, font_size=42).to_edge(UP, buff=0.5)
        self.play(Write(header))

        lines = [colored(p, c) for p, c in specs]
        l1, l2, l3, l4 = lines
        l2.next_to(l1, RIGHT, buff=0.2)
        for prev, cur in ((l2, l3), (l3, l4)):
            cur.next_to(prev, DOWN, buff=0.5)
            cur.shift((l2[0].get_x() - cur[0].get_x()) * RIGHT)
        block = VGroup(*lines)
        block.move_to(ORIGIN + UP * 0.2)
        if block.get_right()[0] > 6.6:
            block.shift(LEFT * (block.get_right()[0] - 6.6))

        abm = VGroup(MathTex(ab[0], color=A_COL, font_size=46), MathTex(ab[1], color=B_COL, font_size=46))
        abm.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        abbox = VGroup(SurroundingRectangle(abm, color=GREY_B, buff=0.25), abm).to_corner(UR, buff=0.5)

        self.say("Factoriza:", wait=0.3)
        self.play(Write(l1))
        self.wait(1)
        self.say(first_caption, wait=0.3)
        self.play(Write(l2))
        self.wait(1.5)
        self.say("Identificamos las raíces cúbicas a y b", wait=0.3)
        self.play(FadeIn(abbox, shift=LEFT * 0.3))
        self.wait(1.5)
        self.say("Sustituimos en  (a + b)(a² − ab + b²)", wait=0.3)
        self.play(Write(l3), run_time=2)
        self.wait(2)
        self.say("Simplificamos", wait=0.3)
        self.play(Write(l4), run_time=1.5)
        box = SurroundingRectangle(l4[1:], color=YELLOW, buff=0.12)
        self.play(Create(box))
        self.wait(3)
        self.clear_all()

    # ---------------------------------------------------------------- 6. resumen
    def resumen(self):
        header = Text("Resumen", font_size=46, weight=BOLD).to_edge(UP, buff=0.5)
        F = tint(MathTex("a^3", "+", "b^3", "=", "(", "a", "+", "b", ")",
                         "(", "a^2", "-", "ab", "+", "b^2", ")", font_size=70))
        F.next_to(header, DOWN, buff=0.7)
        for i in (6, 11, 13):
            F[i].set_color(SIGN_COL)
        box = SurroundingRectangle(F, color=YELLOW, buff=0.3, corner_radius=0.1)

        tips = VGroup(
            Text("1. Saca la raíz cúbica de cada término:  a  y  b", font_size=28),
            Text("2. Binomio:  (a + b)", font_size=28),
            Text("3. Trinomio:  a²,  menos ab,  más b²", font_size=28),
            Text("Signos:  mismo · opuesto · siempre positivo", font_size=28, color=SIGN_COL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(box, DOWN, buff=0.6)

        self.play(Write(header))
        self.play(Write(F), run_time=2)
        self.play(Create(box))
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tips], lag_ratio=0.5), run_time=3)
        self.wait(5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.5)
