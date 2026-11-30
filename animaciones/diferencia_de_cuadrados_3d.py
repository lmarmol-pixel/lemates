"""
Diferencia de cuadrados en 3D (vertical 1080x1920, fondo blanco).

Prueba geométrica: a^2 - b^2 = (a + b)(a - b)

Renderizar:
    manim -qh diferencia_de_cuadrados_3d.py DiferenciaDeCuadrados3D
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
CYAN_2 = "#8AD6EC"
ORANGE_ = "#E8913A"
ORANGE_EDGE = "#A35A16"
GOLD = "#E0A800"
GREY_T = "#8C8C8C"

A, B = 3.2, 1.3
T = 0.28  # grosor de las placas
OFF = np.array([A / 2, A / 2, 0])


def tile(x0, x1, y0, y1, fill, edge, opacity=0.85):
    p = Prism(dimensions=[x1 - x0, y1 - y0, T])
    p.set_fill(fill, opacity=opacity)
    p.set_stroke(edge, width=2.2, opacity=1)
    p.move_to(np.array([(x0 + x1) / 2, (y0 + y1) / 2, T / 2]) - OFF)
    return p


def eq(*parts, colors=None, size=60):
    m = MathTex(*parts, font_size=size, color=INK)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


def lbl(tex, pos, color=INK, size=56):
    return MathTex(tex, color=color, font_size=size).move_to(np.array(pos) - OFF)


class DiferenciaDeCuadrados3D(ThreeDScene):
    def fix(self, m):
        self.renderer.camera.add_fixed_in_frame_mobjects(m)
        return m

    def swap(self, old, new, rt=1.0):
        self.fix(new)
        self.play(FadeOut(old, shift=UP * 0.3), FadeIn(new, shift=UP * 0.3), run_time=rt)
        return new

    def show_labels(self, *ls):
        self.add_fixed_orientation_mobjects(*ls)
        self.remove(*ls)
        self.play(*[FadeIn(l) for l in ls], run_time=0.8)
        return VGroup(*ls)

    def construct(self):
        self.set_camera_orientation(phi=58 * DEGREES, theta=-65 * DEGREES, zoom=1.22)
        self.begin_ambient_camera_rotation(rate=0.07)

        title = self.fix(Tex("Diferencia de cuadrados", font_size=72, color=INK).move_to(UP * 6.6))
        self.play(Write(title), run_time=1.5)

        # ---------- 1. el cuadrado a^2 (formado por 3 piezas)
        R1 = tile(0, A, 0, A - B, CYAN, CYAN_EDGE)            # a x (a-b)
        R2 = tile(0, A - B, A - B, A, CYAN, CYAN_EDGE)        # (a-b) x b
        C = tile(A - B, A, A - B, A, CYAN, CYAN_EDGE)         # b x b
        square = VGroup(R1, R2, C)
        e = self.fix(eq("a^2", colors={0: CYAN_EDGE}, size=90).move_to(DOWN * 5.0))
        self.play(LaggedStart(*[FadeIn(p, shift=IN * 0.6) for p in square], lag_ratio=0.12),
                  Write(e), run_time=2)
        la = self.show_labels(lbl("a", [A / 2, -0.5, 0], CYAN_EDGE),
                              lbl("a", [-0.5, A / 2, 0], CYAN_EDGE))
        self.wait(2.5)

        # ---------- 2. quitar b^2
        lb = VGroup(lbl("b", [A - B / 2, A + 0.45, T], ORANGE_EDGE),
                    lbl("b", [A + 0.45, A - B / 2, T], ORANGE_EDGE))
        self.play(C.animate.set_fill(ORANGE_, opacity=0.9).set_stroke(ORANGE_EDGE), run_time=1)
        self.add_fixed_orientation_mobjects(*lb)
        self.remove(*lb)
        self.play(FadeIn(lb), run_time=0.8)
        e = self.swap(e, eq("a^2", "-", "b^2", colors={0: CYAN_EDGE, 2: ORANGE_EDGE}, size=90).move_to(DOWN * 5.0))
        self.wait(1.2)
        self.play(FadeOut(lb), C.animate.shift(OUT * 2.2), run_time=1.4)
        self.play(C.animate.shift(OUT * 1.5 + RIGHT * 3 + UP * 2).set_opacity(0), run_time=1.4)
        self.remove(C)
        self.wait(1.5)

        # ---------- 3. cortar la L en dos rectángulos
        self.play(FadeOut(la), R2.animate.set_fill(CYAN_2).set_stroke(GOLD, width=3.2),
                  R1.animate.set_stroke(GOLD, width=3.2), run_time=1)
        cut = self.fix(Tex("Cortamos la figura en dos rectángulos", font_size=44, color=GREY_T)
                       .next_to(e, DOWN, buff=0.45))
        self.play(FadeIn(cut, shift=UP * 0.2))
        self.play(R2.animate.shift(OUT * 0.6), R1.animate.shift(IN * 0.2), run_time=1)
        self.play(R2.animate.shift(IN * 0.6), R1.animate.shift(OUT * 0.2), run_time=1)
        self.wait(1)

        # ---------- 4. mover R2 al lado de R1
        target = np.array([A + B / 2, (A - B) / 2, T / 2]) - OFF
        self.play(FadeOut(cut), R2.animate.shift(OUT * 2.0), run_time=1.3)
        self.play(Rotate(R2, angle=-PI / 2, axis=OUT), run_time=1.6)
        self.play(R2.animate.move_to(target + OUT * 2.0), run_time=1.6)
        self.play(R2.animate.move_to(target), run_time=1.3)
        self.play(VGroup(R1, R2).animate.set_stroke(CYAN_EDGE, width=2.2).shift(LEFT * B / 2), run_time=1.0)

        lr = self.show_labels(lbl("a+b", [A / 2, -0.55, 0], INK, 52),
                              lbl("a-b", [-0.6 - B / 2, (A - B) / 2, 0], INK, 52))
        e = self.swap(e, eq("(a+b)", "(a-b)", size=90).move_to(DOWN * 5.0))
        self.wait(3)

        # ---------- 5. resultado
        final = eq("a^2", "-", "b^2", "=", "(a+b)", "(a-b)",
                   colors={0: CYAN_EDGE, 2: ORANGE_EDGE}, size=76).move_to(DOWN * 5.0)
        frame = SurroundingRectangle(final, color=GOLD, buff=0.3, stroke_width=4)
        self.renderer.camera.add_fixed_in_frame_mobjects(final, frame)
        self.play(FadeOut(e, shift=UP * 0.3), FadeIn(final, shift=UP * 0.3), run_time=1.3)
        self.play(Create(frame), run_time=1.2)
        self.wait(3)

        # ---------- 6. ejemplo rápido
        ej = self.fix(eq("51^2 - 49^2", "=", "(100)(2)", "=", "200", size=58).next_to(frame, DOWN, buff=0.6))
        ej[4].set_color(GOLD)
        self.play(Write(ej), run_time=2)
        self.wait(4)
        self.play(FadeOut(VGroup(ej, final, frame, title)), FadeOut(lr), FadeOut(VGroup(R1, R2)), run_time=1.8)
        self.wait(0.5)
