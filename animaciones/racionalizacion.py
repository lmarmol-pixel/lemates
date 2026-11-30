"""
¿Qué es la racionalización?  (2D, vertical 1080x1920, fondo blanco)

    1/√2 = √2/2   y   6/√3 = 2√3

Renderizar:
    manim -qh racionalizacion.py Racionalizacion
"""
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = WHITE

INK = "#1E1E1E"
CYAN = "#3FB8DA"
CYAN_EDGE = "#1C7896"
RED_ = "#D9534F"
GREEN_ = "#2E9E5B"
GOLD = "#E0A800"
GOLD_EDGE = "#A57C00"
ORANGE_ = "#E8913A"
GREY_T = "#7A7A7A"

S2 = np.sqrt(2)
S3 = np.sqrt(3)


def tx(*parts, size=60, colors=None):
    m = MathTex(*parts, font_size=size, color=INK)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


class Racionalizacion(Scene):
    def say(self, text, wait=1.5):
        new = Tex(text, font_size=42, color=GREY_T)
        if new.width > 8.4:
            new.scale_to_fit_width(8.4)
        new.move_to(DOWN * 6.6)
        anims = [FadeIn(new, shift=UP * 0.2)]
        if self.cap is not None:
            anims.append(FadeOut(self.cap, shift=UP * 0.2))
        self.play(*anims, run_time=0.6)
        self.cap = new
        self.wait(wait)

    def clear_stage(self, keep=()):
        mobs = [m for m in self.mobjects if m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.7)
        if self.cap not in keep:
            self.cap = None

    def construct(self):
        self.cap = None
        title = Tex("Racionalización", font_size=86, color=INK).move_to(UP * 6.7)

        # ---------------------------------------------------------- 1. qué es
        self.play(Write(title), run_time=1.3)
        frac = tx("{1", "\\over", "\\sqrt{2}}", size=170).move_to(UP * 1.8)
        self.play(Write(frac), run_time=1.2)
        box = SurroundingRectangle(frac[2], color=RED_, buff=0.15, stroke_width=5)
        tag = Tex("raíz en el denominador", font_size=46, color=RED_).next_to(box, DOWN, buff=0.4)
        self.play(Create(box), frac[2].animate.set_color(RED_), FadeIn(tag, shift=UP * 0.2))
        self.say("Racionalizar es \\textbf{quitar la raíz del denominador}", 2.2)

        # ---------------------------------------------------------- 2. por qué molesta
        self.play(FadeOut(box), FadeOut(tag), frac.animate.scale(0.55).move_to(UP * 4.3))
        dec = tx("\\sqrt{2}", "=", "1.", "4", "1", "4", "2", "1", "3", "5", "6", "2", "3", "7", "\\ldots", size=72)
        dec.move_to(UP * 1.6)
        dec[0].set_color(RED_)
        self.play(Write(dec[:3]), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, shift=LEFT * 0.2) for d in dec[3:]], lag_ratio=0.18), run_time=2.4)
        self.say("Sus decimales \\textbf{nunca terminan}", 1.2)
        div = tx("1", "\\div", "1.41421356\\ldots", "=", "\\;?", size=64, colors={2: RED_, 4: RED_}).move_to(DOWN * 0.6)
        self.play(Write(div), run_time=1.2)
        self.say("Dividir entre un número así es incómodo", 1.5)
        good = tx("{\\sqrt{2}", "\\over", "2}", "=", "\\text{la mitad de } \\sqrt{2}", size=64, colors={2: GREEN_}).move_to(DOWN * 3.0)
        self.play(Write(good), run_time=1.2)
        self.say("Dividir entre 2 es fácil. ¿Cómo pasamos de uno a otro?", 2)
        self.clear_stage(keep=(title,))

        # ---------------------------------------------------------- 3. √2 · √2 = 2 (con áreas)
        u = 2.5
        Dp = np.array([0, 0.2, 0])
        A, B, C = Dp + UP * u, Dp + (UP + RIGHT) * u, Dp + RIGHT * u
        sq = Polygon(Dp, A, B, C, color=INK, stroke_width=4)
        l1a = MathTex("1", color=INK, font_size=50).next_to(Line(A, B), UP, buff=0.2)
        l1b = MathTex("1", color=INK, font_size=50).next_to(Line(B, C), RIGHT, buff=0.2)
        head = tx("\\sqrt{2}", "\\cdot", "\\sqrt{2}", "=", "\\;?", size=80, colors={0: CYAN_EDGE, 2: CYAN_EDGE}).move_to(UP * 4.5)
        self.play(Write(head))
        self.play(Create(sq), FadeIn(l1a), FadeIn(l1b), run_time=1.2)
        diag = Line(A, C, color=CYAN, stroke_width=7)
        ld = MathTex("\\sqrt{2}", color=CYAN_EDGE, font_size=52).move_to(diag.get_center() + (UP + RIGHT) * 0.42)
        self.play(Create(diag), FadeIn(ld))
        self.say("La diagonal de un cuadrado de lado 1 mide $\\sqrt{2}$", 1.6)

        tri = Polygon(A, C, Dp, color=CYAN_EDGE, fill_color=CYAN, fill_opacity=0.55, stroke_width=3)
        half = MathTex("\\tfrac12", color=INK, font_size=46).move_to(tri.get_center_of_mass() if hasattr(tri, "get_center_of_mass") else (A + C + Dp) / 3)
        self.play(FadeIn(tri), FadeIn(half))
        self.say("Este triángulo es medio cuadrado: área $\\tfrac12$", 1.4)
        copies = []
        for k in (1, 2, 3):
            c = VGroup(tri.copy(), half.copy())
            self.add(c)
            self.play(Rotate(c, k * PI / 2, about_point=Dp), run_time=0.9)
            c[1].rotate(-k * PI / 2)  # el número queda derecho
            copies.append(c)
        big = Polygon(C, A, Dp + LEFT * u, Dp + DOWN * u, color=GOLD_EDGE, stroke_width=6)
        self.play(Create(big))
        sides = VGroup(*[MathTex("\\sqrt{2}", color=CYAN_EDGE, font_size=46).move_to(m) for m in (
            (Dp + LEFT * u + A) / 2 + (UP + LEFT) * 0.38,
            (Dp + LEFT * u + Dp + DOWN * u) / 2 + (DOWN + LEFT) * 0.38,
            (Dp + DOWN * u + C) / 2 + (DOWN + RIGHT) * 0.38)])
        self.play(FadeIn(sides))
        self.say("4 medios cuadrados forman un cuadrado de lado $\\sqrt{2}$", 1.2)
        res = tx("\\sqrt{2}", "\\cdot", "\\sqrt{2}", "=", "4 \\cdot \\tfrac12", "=", "2",
                 size=80, colors={0: CYAN_EDGE, 2: CYAN_EDGE, 6: GREEN_}).move_to(UP * 4.5)
        self.play(ReplacementTransform(head, res))
        self.say("Su área es 2. Por eso $\\sqrt{2}\\cdot\\sqrt{2} = 2$", 2.4)
        self.clear_stage(keep=(title,))

        # ---------------------------------------------------------- 4. el truco: multiplicar por 1
        e1 = tx("{1", "\\over", "\\sqrt{2}}", "\\cdot", "{\\sqrt{2}", "\\over", "\\sqrt{2}}", size=110,
                colors={2: RED_, 4: CYAN_EDGE, 6: CYAN_EDGE}).move_to(UP * 4.0)
        self.play(Write(e1), run_time=1.4)
        br = Brace(e1[4:7], DOWN, color=GOLD_EDGE)
        one = MathTex("= 1", color=GOLD_EDGE, font_size=64).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), FadeIn(one))
        self.say("Multiplicamos por una fracción que vale 1: el valor no cambia", 2)
        e2 = tx("{1 \\cdot \\sqrt{2}", "\\over", "\\sqrt{2} \\cdot \\sqrt{2}}", size=100,
                colors={2: CYAN_EDGE}).move_to(DOWN * 0.6)
        self.play(Write(e2), run_time=1.3)
        self.say("Abajo queda $\\sqrt{2}\\cdot\\sqrt{2} = 2$", 1.2)
        e3 = tx("{\\sqrt{2}", "\\over", "2}", size=130, colors={2: GREEN_}).move_to(DOWN * 4.0)
        arrow = Arrow(e2.get_bottom(), e3.get_top(), color=GREY_T, buff=0.2, stroke_width=4)
        self.play(GrowArrow(arrow), Write(e3), run_time=1.3)
        ok = Tex("¡sin raíz abajo!", font_size=46, color=GREEN_).next_to(e3, DOWN, buff=0.35)
        self.play(Circumscribe(e3[2], color=GREEN_), FadeIn(ok))
        self.wait(1.5)
        self.clear_stage(keep=(title,))

        # ---------------------------------------------------------- 5. ¿es el mismo número? recta numérica
        U = 3.4
        nl = NumberLine(x_range=[0, 2, 0.5], length=2 * U, color=INK, include_numbers=False,
                        stroke_width=3, tick_size=0.1).move_to(DOWN * 2.2)
        nums = VGroup(*[MathTex(str(n), color=INK, font_size=44).next_to(nl.n2p(n), DOWN, buff=0.25) for n in (0, 1, 2)])
        q = tx("{1", "\\over", "\\sqrt{2}}", "\\overset{?}{=}", "{\\sqrt{2}", "\\over", "2}", size=86,
               colors={2: RED_, 6: GREEN_}).move_to(UP * 4.4)
        self.play(Write(q), Create(nl), FadeIn(nums), run_time=1.5)

        p = nl.n2p(1 / S2)
        dot = Dot(p, radius=0.11, color=GOLD)
        ldot = tx("{1", "\\over", "\\sqrt{2}}", size=50, colors={2: RED_}).next_to(dot, DOWN, buff=0.75)
        pin = Line(dot.get_bottom(), ldot.get_top(), color=GOLD_EDGE, stroke_width=2)
        self.play(FadeIn(dot, scale=2), Create(pin), FadeIn(ldot))
        self.say("Aquí está $1/\\sqrt{2} \\approx 0.707$", 1.2)

        o, one_p = nl.n2p(0), nl.n2p(1)
        usq = Square(side_length=U, color=GREY_T, stroke_width=3).move_to(o + (UP + RIGHT) * U / 2)
        self.play(Create(usq), run_time=1)
        d = Line(o, o + (UP + RIGHT) * U, color=CYAN, stroke_width=7)
        ld = MathTex("\\sqrt{2}", color=CYAN_EDGE, font_size=52)
        ld.add_updater(lambda m: m.move_to(d.get_center() + rotate_vector(d.get_unit_vector(), PI / 2) * 0.42))
        self.play(Create(d), FadeIn(ld))
        self.say("Construimos $\\sqrt{2}$ con la diagonal y la giramos hasta la recta", 0.3)
        trace = TracedPath(d.get_end, stroke_color=CYAN, stroke_width=2, dissipating_time=None)
        trace.set_stroke(opacity=0.6)
        self.add(trace)
        self.play(Rotate(d, -PI / 4, about_point=o), run_time=2.2)
        trace.clear_updaters()
        mk = Line(nl.n2p(S2) + UP * 0.18, nl.n2p(S2) + DOWN * 0.18, color=CYAN_EDGE, stroke_width=4)
        self.play(Create(mk), FadeOut(usq), run_time=0.7)
        self.wait(0.8)

        # partir √2 por la mitad
        h1 = Line(o, nl.n2p(S2 / 2), color=GREEN_, stroke_width=11).shift(UP * 0.35)
        h2 = Line(nl.n2p(S2 / 2), nl.n2p(S2), color=CYAN, stroke_width=11).shift(UP * 0.35)
        ld.clear_updaters()
        self.play(FadeOut(ld), d.animate.shift(UP * 0.35))
        self.play(ReplacementTransform(d.copy(), VGroup(h1, h2)), FadeOut(d), run_time=1.2)
        lh1 = tx("{\\sqrt{2}", "\\over", "2}", size=46, colors={2: GREEN_}).next_to(h1, UP, buff=0.2)
        lh2 = tx("{\\sqrt{2}", "\\over", "2}", size=46).set_color(CYAN_EDGE).next_to(h2, UP, buff=0.2)
        self.play(FadeIn(lh1), FadeIn(lh2))
        self.say("La mitad de $\\sqrt{2}$\\ldots", 0.6)
        self.play(h1.animate.shift(DOWN * 0.35), lh1.animate.shift(DOWN * 0.35),
                  FadeOut(h2), FadeOut(lh2), run_time=1.2)
        self.play(Flash(dot, color=GOLD, line_length=0.35, num_lines=12, flash_radius=0.35), run_time=0.9)
        q2 = tx("{1", "\\over", "\\sqrt{2}}", "=", "{\\sqrt{2}", "\\over", "2}", size=86,
                colors={2: RED_, 6: GREEN_}).move_to(UP * 4.4)
        self.play(ReplacementTransform(q, q2))
        self.say("¡Cae exactamente en el mismo punto! Es el mismo número.", 2.5)
        self.clear_stage(keep=(title,))

        # ---------------------------------------------------------- 6. otro ejemplo: 6/√3
        l1 = tx("{6", "\\over", "\\sqrt{3}}", "\\cdot", "{\\sqrt{3}", "\\over", "\\sqrt{3}}", "=",
                "{6\\sqrt{3}", "\\over", "3}", "=", "2\\sqrt{3}", size=72,
                colors={2: RED_, 4: CYAN_EDGE, 6: CYAN_EDGE, 10: GREEN_, 12: GOLD_EDGE}).move_to(UP * 4.0)
        lab = Tex("Otro ejemplo", font_size=50, color=GREY_T).next_to(l1, UP, buff=0.5)
        self.play(FadeIn(lab), Write(l1[:7]), run_time=1.5)
        self.wait(0.6)
        self.play(Write(l1[7:11]), run_time=1)
        self.wait(0.6)
        self.play(Write(l1[11:]), run_time=0.8)
        self.say("$\\sqrt{3}\\cdot\\sqrt{3} = 3$, y $6 \\div 3 = 2$", 1.6)

        U2 = 1.9
        nl2 = NumberLine(x_range=[0, 4, 1], length=4 * U2, color=INK, stroke_width=3, tick_size=0.1).move_to(DOWN * 1.0)
        nums2 = VGroup(*[MathTex(str(n), color=INK, font_size=40).next_to(nl2.n2p(n), DOWN, buff=0.25) for n in range(5)])
        self.play(Create(nl2), FadeIn(nums2))
        s1 = Line(nl2.n2p(0), nl2.n2p(S3), color=CYAN, stroke_width=11).shift(UP * 0.3)
        ls1 = MathTex("\\sqrt{3}", color=CYAN_EDGE, font_size=44).next_to(s1, UP, buff=0.15)
        self.play(Create(s1), FadeIn(ls1))
        s2 = s1.copy()
        ls2 = ls1.copy()
        self.play(VGroup(s2, ls2).animate.shift(RIGHT * S3 * U2).set_color(ORANGE_), run_time=1.3)
        brace = Brace(VGroup(s1, s2), UP, color=GOLD_EDGE).shift(UP * 0.45)
        lb = MathTex("2\\sqrt{3}", color=GOLD_EDGE, font_size=52).next_to(brace, UP, buff=0.15)
        self.play(GrowFromCenter(brace), FadeIn(lb))
        dot2 = Dot(nl2.n2p(6 / S3), radius=0.11, color=GOLD)
        ld2 = tx("{6", "\\over", "\\sqrt{3}}", size=46, colors={2: RED_}).next_to(dot2, DOWN, buff=0.8)
        pin2 = Line(dot2.get_bottom(), ld2.get_top(), color=GOLD_EDGE, stroke_width=2)
        self.play(FadeIn(dot2, scale=2), Create(pin2), FadeIn(ld2))
        self.play(Flash(dot2, color=GOLD, line_length=0.35, num_lines=12, flash_radius=0.35), run_time=0.9)
        self.say("Dos veces $\\sqrt{3}$ llega justo a $6/\\sqrt{3}$", 2.5)
        self.clear_stage(keep=(title,))

        # ---------------------------------------------------------- 7. resumen
        r1 = Tex("Racionalizar:", font_size=58, color=INK).move_to(UP * 4.2)
        r2 = Tex("multiplicar por una fracción que vale 1", font_size=46, color=INK).next_to(r1, DOWN, buff=0.45)
        r3 = Tex("para que el denominador quede sin raíz", font_size=46, color=INK).next_to(r2, DOWN, buff=0.25)
        gen = tx("{a", "\\over", "\\sqrt{b}}", "\\cdot", "{\\sqrt{b}", "\\over", "\\sqrt{b}}", "=",
                 "{a\\sqrt{b}", "\\over", "b}", size=100,
                 colors={2: RED_, 4: CYAN_EDGE, 6: CYAN_EDGE, 10: GREEN_}).move_to(DOWN * 0.6)
        fr = SurroundingRectangle(gen, color=GOLD, buff=0.35, stroke_width=4, corner_radius=0.1)
        self.play(FadeIn(r1, shift=UP * 0.2))
        self.play(FadeIn(r2, shift=UP * 0.2), FadeIn(r3, shift=UP * 0.2), run_time=1)
        self.play(Write(gen), run_time=2)
        self.play(Create(fr))
        self.wait(5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.5)
        self.wait(0.5)
