"""
Suma de cuadrados con números complejos (vertical 1080x1920, fondo blanco, sin sonido).

    a^2 + b^2 = (a + bi)(a - bi)

Ejemplo visual con a = 3, b = 4 (medidas exactas en la cuadrícula).

Renderizar:
    manim -qh suma_de_cuadrados_complejos_3d.py SumaDeCuadradosComplejos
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
ORANGE_ = "#E8913A"
ORANGE_EDGE = "#A35A16"
VIOLET = "#7B5CC9"
GOLD = "#E0A800"
GOLD_EDGE = "#A57C00"
GREY_T = "#7A7A7A"

U = 0.55                      # 1 unidad de la cuadrícula
O0 = np.array([-0.8, -1.2, 0])
T = 0.12                      # grosor de las placas
AV, BV = 3, 4                 # a = 3, b = 4
THETA = np.arctan2(BV, AV)


def eq(*parts, colors=None, size=60):
    m = MathTex(*parts, font_size=size, color=INK)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


class SumaDeCuadradosComplejos(ThreeDScene):
    # ------------------------------------------------------------ utilidades
    def fix(self, m):
        self.renderer.camera.add_fixed_in_frame_mobjects(m)
        return m

    def swap(self, old, new, rt=0.9):
        self.fix(new)
        anims = [FadeIn(new, shift=UP * 0.3)]
        if old is not None:
            anims.append(FadeOut(old, shift=UP * 0.3))
        self.play(*anims, run_time=rt)
        return new

    def label(self, tex, pos_fn, color=INK, size=44, bg=True):
        """Etiqueta que siempre mira a la cámara y viaja pegada a su pieza."""
        m = MathTex(tex, color=color, font_size=size)
        if bg:
            m.add_background_rectangle(color=WHITE, opacity=0.75, buff=0.06)
        m.move_to(pos_fn())
        m.add_updater(lambda mm: mm.move_to(pos_fn()))
        self.renderer.camera.add_fixed_orientation_mobjects(m)
        return m

    def say(self, text, wait=1.5):
        new = Tex(text, font_size=42, color=GREY_T)
        if new.width > 8.4:
            new.scale_to_fit_width(8.4)
        new.move_to(DOWN * 6.4)
        self.cap = self.swap(self.cap, new, rt=0.7)
        self.wait(wait)

    def tile(self, x0, x1, y0, y1, fill, edge, opacity=0.7):
        P = self.plane.c2p
        a, b = P(x0, y0), P(x1, y1)
        p = Prism(dimensions=[abs(b[0] - a[0]), abs(b[1] - a[1]), T])
        p.set_fill(fill, opacity=opacity).set_stroke(edge, width=2.2)
        p.move_to((a + b) / 2 + OUT * T / 2)
        return p

    # ------------------------------------------------------------ escena
    def construct(self):
        self.cap = None
        self.set_camera_orientation(phi=52 * DEGREES, theta=-90 * DEGREES, zoom=1.0)
        cam = self.renderer.camera
        clock = [0.0]

        def sway(m, dt):
            clock[0] += dt
            m.set_value(-90 * DEGREES + 16 * DEGREES * np.sin(clock[0] * 0.17))

        cam.theta_tracker.add_updater(sway)
        self.add(cam.theta_tracker)

        # ---------- 0. título y pregunta
        title = self.fix(Tex("Suma de cuadrados", font_size=78, color=INK).move_to(UP * 6.7))
        sub = self.fix(Tex("con números complejos", font_size=48, color=GREY_T).next_to(title, DOWN, buff=0.25))
        self.play(Write(title), FadeIn(sub, shift=UP * 0.2), run_time=1.5)
        e = self.swap(None, eq("a^2", "+", "b^2", colors={0: CYAN_EDGE, 2: ORANGE_EDGE}, size=96).move_to(DOWN * 5.0))
        self.say("¿Se puede factorizar?", 1.5)
        self.say("Con números reales\\ldots\\ no.", 1.5)
        self.say("Con números complejos\\ldots\\ ¡sí! Veámoslo.", 1.2)

        # ---------- 1. plano complejo
        plane = NumberPlane(
            x_range=[-8, 28, 1], y_range=[-8, 9, 1], x_length=36 * U, y_length=17 * U,
            background_line_style={"stroke_color": "#8FA6BE", "stroke_width": 1.6, "stroke_opacity": 0.6},
            axis_config={"stroke_color": INK, "stroke_width": 3},
            faded_line_ratio=1,
        )
        plane.shift(O0 - plane.c2p(0, 0))
        self.plane = plane
        P = plane.c2p
        re_l = self.label("\\mathrm{Re}", lambda: P(7.4, 0.55), GREY_T, 40)
        im_l = self.label("\\mathrm{Im}", lambda: P(0.75, 7.6), GREY_T, 40)
        self.play(Create(plane), run_time=2)
        self.play(FadeIn(re_l), FadeIn(im_l))

        # ---------- 2. i^2 = -1  (girar 90° dos veces)
        e = self.swap(e, eq("i", "=", "\\text{girar } 90^\\circ", colors={0: VIOLET}, size=72).move_to(DOWN * 5.0))
        v = Arrow(P(0, 0), P(1, 0), buff=0, color=VIOLET, stroke_width=7, max_tip_length_to_length_ratio=0.4)
        lv = self.label("1", lambda: v.get_end() + 0.45 * normalize(v.get_end() - P(0, 0)), VIOLET, 48)
        self.play(GrowArrow(v), FadeIn(lv))
        self.wait(0.8)
        arc1 = Arc(radius=U, start_angle=0, angle=PI / 2, arc_center=P(0, 0), color=GOLD, stroke_width=4)
        self.play(Rotate(v, PI / 2, axis=OUT, about_point=P(0, 0)), Create(arc1), run_time=1.4)
        li = self.label("i", lambda: v.get_end() + 0.45 * normalize(v.get_end() - P(0, 0)), VIOLET, 48)
        self.play(FadeOut(lv), FadeIn(li), run_time=0.6)
        self.wait(0.8)
        arc2 = Arc(radius=U, start_angle=PI / 2, angle=PI / 2, arc_center=P(0, 0), color=GOLD, stroke_width=4)
        self.play(Rotate(v, PI / 2, axis=OUT, about_point=P(0, 0)), Create(arc2), run_time=1.4)
        lm = self.label("-1", lambda: v.get_end() + 0.5 * normalize(v.get_end() - P(0, 0)), VIOLET, 48)
        self.play(FadeOut(li), FadeIn(lm), run_time=0.6)
        e = self.swap(e, eq("i", "\\cdot", "i", "=", "i^2", "=", "-1", colors={0: VIOLET, 2: VIOLET, 4: VIOLET, 6: GOLD_EDGE}, size=80).move_to(DOWN * 5.0))
        self.say("Girar dos veces $90^\\circ$ es dar media vuelta", 2.2)
        self.play(FadeOut(v), FadeOut(lm), FadeOut(arc1), FadeOut(arc2), run_time=0.8)

        # ---------- 3. z = 3 + 4i
        legA = Line(P(0, 0), P(AV, 0), color=CYAN, stroke_width=10)
        legB = Line(P(AV, 0), P(AV, BV), color=ORANGE_, stroke_width=10)
        z = Arrow(P(0, 0), P(AV, BV), buff=0, color=INK, stroke_width=7, max_tip_length_to_length_ratio=0.12)
        la = self.label("a = 3", lambda: legA.get_center() + DOWN * 0.42, CYAN_EDGE)
        lb = self.label("b = 4", lambda: legB.get_center() + RIGHT * 0.62, ORANGE_EDGE)
        e = self.swap(e, eq("z", "=", "a", "+", "b", "i", colors={2: CYAN_EDGE, 4: ORANGE_EDGE}, size=84).move_to(DOWN * 5.0))
        self.play(Create(legA), FadeIn(la), run_time=1.2)
        self.play(Create(legB), FadeIn(lb), run_time=1.2)
        lz = self.label("z = 3 + 4i", lambda: z.get_end() + np.array([0.15, 0.42, 0]), INK)
        self.play(GrowArrow(z), FadeIn(lz), run_time=1.2)
        e = self.swap(e, eq("z", "=", "3", "+", "4", "i", colors={2: CYAN_EDGE, 4: ORANGE_EDGE}, size=84).move_to(DOWN * 5.0))
        self.say("3 pasos en el eje real y 4 en el imaginario", 2)

        # ---------- 4. Pitágoras: |z|^2 = a^2 + b^2
        lmod = self.label("|z| = 5", lambda: z.get_center() + np.array([0.42, -0.32, 0]), INK, 40)
        self.play(FadeIn(lmod))
        tA = self.tile(0, AV, -AV, 0, CYAN, CYAN_EDGE)
        tB = self.tile(AV, AV + BV, 0, BV, ORANGE_, ORANGE_EDGE)
        tH = Prism(dimensions=[5 * U, 5 * U, T]).set_fill(GOLD, opacity=0.45).set_stroke(GOLD_EDGE, width=2.2)
        tH.rotate(THETA, axis=OUT).move_to(P(-0.5, 3.5) + OUT * T / 2)
        lA = self.label("a^2 = 9", lambda: tA.get_center() + DOWN * 0.25, CYAN_EDGE, 46)
        lB = self.label("b^2 = 16", lambda: tB.get_center() + RIGHT * 0.25, ORANGE_EDGE, 46)
        lH = self.label("|z|^2 = 25", lambda: tH.get_center(), GOLD_EDGE, 46)
        self.play(FadeIn(tA, shift=OUT * 0.8), FadeIn(lA), run_time=1.3)
        self.play(FadeIn(tB, shift=OUT * 0.8), FadeIn(lB), run_time=1.3)
        self.play(FadeIn(tH, shift=OUT * 0.8), FadeIn(lH), run_time=1.3)
        e = self.swap(e, eq("|z|^2", "=", "a^2", "+", "b^2", colors={0: GOLD_EDGE, 2: CYAN_EDGE, 4: ORANGE_EDGE}, size=80).move_to(DOWN * 5.0))
        self.say("Pitágoras: $25 = 9 + 16$", 2.5)
        self.play(FadeOut(tA, tB, tH, lA, lB, lH, lmod), run_time=1)

        # ---------- 5. el conjugado: voltear el triángulo en 3D
        e = self.swap(e, eq("\\bar z", "=", "a", "-", "b", "i", colors={0: VIOLET, 2: CYAN_EDGE, 4: ORANGE_EDGE}, size=84).move_to(DOWN * 5.0))
        self.say("El conjugado: reflejamos $z$ sobre el eje real", 0.3)
        legB2 = legB.copy().set_stroke(opacity=0.75)
        zb = z.copy().set_color(VIOLET)
        lb2 = self.label("b", lambda: legB2.get_center() + RIGHT * 0.45, ORANGE_EDGE)
        lzb = self.label("\\bar z", lambda: zb.get_end() + np.array([0.15, 0.42 * np.sign(zb.get_end()[1] - P(0, 0)[1] + 1e-6), 0]), VIOLET)
        self.add(legB2, zb)
        self.play(FadeIn(lb2), FadeIn(lzb), run_time=0.5)
        self.play(Rotate(VGroup(legB2, zb), PI, axis=RIGHT, about_point=P(0, 0)), run_time=2.6)
        lb2n = self.label("-b = -4", lambda: legB2.get_center() + RIGHT * 0.75, ORANGE_EDGE)
        lzbn = self.label("\\bar z = 3 - 4i", lambda: zb.get_end() + np.array([0.35, -0.5, 0]), VIOLET)
        self.play(FadeOut(lb2), FadeIn(lb2n), FadeOut(lzb), FadeIn(lzbn), run_time=0.8)
        e = self.swap(e, eq("\\bar z", "=", "3", "-", "4", "i", colors={0: VIOLET, 2: CYAN_EDGE, 4: ORANGE_EDGE}, size=84).move_to(DOWN * 5.0))
        self.wait(1.5)

        # ---------- 6. multiplicar: los ángulos se cancelan
        arcZ = Arc(radius=1.4 * U, start_angle=0, angle=THETA, arc_center=P(0, 0), color=INK, stroke_width=4)
        arcZb = Arc(radius=1.4 * U, start_angle=0, angle=-THETA, arc_center=P(0, 0), color=VIOLET, stroke_width=4)
        lt = self.label("\\theta", lambda: P(2.0 * np.cos(THETA / 2), 2.0 * np.sin(THETA / 2)), INK, 44)
        ltb = self.label("-\\theta", lambda: P(2.1 * np.cos(THETA / 2), -2.1 * np.sin(THETA / 2)), VIOLET, 44)
        self.play(FadeOut(la), FadeOut(lb), FadeOut(lb2n), Create(arcZ), Create(arcZb), FadeIn(lt), FadeIn(ltb), run_time=1.2)
        e = self.swap(e, eq("z", "\\cdot", "\\bar z", colors={2: VIOLET}, size=90).move_to(DOWN * 5.0))
        self.say("Al multiplicar, los ángulos se suman: $\\theta + (-\\theta) = 0$", 2.2)

        prod = z.copy().set_color(GOLD)
        self.add(prod)
        self.play(Rotate(prod, -THETA, axis=OUT, about_point=P(0, 0)), run_time=2.2)
        lp = self.label("5", lambda: prod.get_end() + np.array([0.0, 0.42, 0]), GOLD_EDGE, 46)
        self.play(FadeIn(lp))
        self.say("¡Cae sobre el eje real! Sin parte imaginaria.", 2)
        self.say("Y las longitudes se multiplican: $5 \\cdot 5 = 25$", 0.5)

        # alejar la cámara (escalar el mundo) para que quepa el 25
        self.play(FadeOut(arcZ, arcZb, lt, ltb, lp, lz, lzbn, re_l, im_l), run_time=0.7)
        world = VGroup(plane, legA, legB, legB2, z, zb, prod)
        self.play(world.animate.scale(0.36, about_point=P(0, 0)).shift(LEFT * 1.6 + UP * 2.2), run_time=2)
        new_prod = Arrow(P(0, 0), P(25, 0), buff=0, color=GOLD, stroke_width=8, max_tip_length_to_length_ratio=0.05)
        self.play(Transform(prod, new_prod), run_time=2)
        l25 = self.label("z \\cdot \\bar z = 25", lambda: prod.get_end() + np.array([-0.35, 0.55, 0]), GOLD_EDGE, 46)
        self.play(FadeIn(l25))

        # 25 = 9 + 16 : las placas a^2 y b^2 se convierten en longitudes
        tA2 = self.tile(0, AV, -AV, 0, CYAN, CYAN_EDGE, 0.8)
        tB2 = self.tile(AV, AV + BV, 0, BV, ORANGE_, ORANGE_EDGE, 0.8)
        self.play(FadeIn(tA2, shift=OUT * 0.3), FadeIn(tB2, shift=OUT * 0.3), run_time=1)
        segA = Line(P(0, -2.4), P(9, -2.4), color=CYAN, stroke_width=12)
        segB = Line(P(9, -2.4), P(25, -2.4), color=ORANGE_, stroke_width=12)
        self.play(Transform(tA2, segA), Transform(tB2, segB), run_time=2)
        lsA = self.label("a^2 = 9", lambda: segA.get_center() + DOWN * 0.45, CYAN_EDGE, 44)
        lsB = self.label("b^2 = 16", lambda: segB.get_center() + DOWN * 0.45, ORANGE_EDGE, 44)
        self.play(FadeIn(lsA), FadeIn(lsB))
        e = self.swap(e, eq("z", "\\cdot", "\\bar z", "=", "a^2", "+", "b^2",
                            colors={2: VIOLET, 4: CYAN_EDGE, 6: ORANGE_EDGE}, size=84).move_to(DOWN * 5.0))
        self.say("$25 = 9 + 16$", 2.5)

        # ---------- 7. el álgebra
        self.play(FadeOut(self.cap), FadeOut(e), run_time=0.6)
        self.cap = None
        L1 = self.fix(eq("(a+bi)(a-bi)", "=", "a^2", "-abi", "+abi", "-b^2 i^2", size=52).move_to(DOWN * 4.1))
        L1[2].set_color(CYAN_EDGE)
        self.play(Write(L1), run_time=2)
        cr = self.fix(VGroup(Cross(L1[3], stroke_color=RED, stroke_width=4), Cross(L1[4], stroke_color=RED, stroke_width=4)))
        self.play(Create(cr), run_time=1)
        self.wait(0.8)
        L2 = self.fix(eq("=", "a^2", "-", "b^2", "i^2", colors={1: CYAN_EDGE, 3: ORANGE_EDGE, 4: VIOLET}, size=56)
                      .next_to(L1, DOWN, buff=0.4))
        self.play(Write(L2), run_time=1.2)
        note = self.fix(eq("i^2 = -1", colors={0: VIOLET}, size=44).next_to(L2, RIGHT, buff=0.5))
        self.play(FadeIn(note, shift=LEFT * 0.2), Indicate(L2[4], color=VIOLET), run_time=1.2)
        L3 = self.fix(eq("=", "a^2", "-", "b^2", "(-1)", colors={1: CYAN_EDGE, 3: ORANGE_EDGE, 4: VIOLET}, size=56)
                      .next_to(L2, DOWN, buff=0.4))
        self.play(Write(L3), run_time=1.2)
        L4 = self.fix(eq("=", "a^2", "+", "b^2", colors={1: CYAN_EDGE, 3: ORANGE_EDGE}, size=60)
                      .next_to(L3, DOWN, buff=0.4))
        self.play(Write(L4), run_time=1.2)
        self.wait(2)

        # ---------- 8. resultado
        final = eq("a^2", "+", "b^2", "=", "(a+bi)", "(a-bi)", colors={0: CYAN_EDGE, 2: ORANGE_EDGE, 5: VIOLET}, size=70).move_to(DOWN * 4.6)
        frame = SurroundingRectangle(final, color=GOLD, buff=0.3, stroke_width=4)
        ex = eq("3^2", "+", "4^2", "=", "(3+4i)", "(3-4i)", "=", "25", colors={0: CYAN_EDGE, 2: ORANGE_EDGE, 5: VIOLET, 7: GOLD_EDGE}, size=50)
        ex.next_to(frame, DOWN, buff=0.55)
        self.renderer.camera.add_fixed_in_frame_mobjects(final, frame, ex)
        self.play(FadeOut(VGroup(L1, cr, L2, note, L3, L4)), FadeIn(final, shift=UP * 0.3), run_time=1.2)
        self.play(Create(frame), run_time=1)
        self.play(Write(ex), run_time=1.5)
        self.wait(5)
        self.play(FadeOut(VGroup(final, frame, ex, title, sub, lsA, lsB, l25)), FadeOut(world), FadeOut(tA2), FadeOut(tB2), run_time=1.8)
        self.wait(0.5)
