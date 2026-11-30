"""
Suma de cubos en 3D (vertical 1080x1920, fondo blanco, sin sonido).

Prueba geométrica: (a+b)^3 = a^3 + b^3 + 3ab(a+b)
              =>   a^3 + b^3 = (a+b)(a^2 - ab + b^2)

Renderizar:
    manim -qh suma_de_cubos_3d.py SumaDeCubos3D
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
GREY_FILL = "#E4E4E4"
GREY_EDGE = "#8C8C8C"
GOLD = "#E0A800"

A, B = 2.2, 1.3
S = A + B
RANGES = [(0, A), (A, S)]


def box(i, j, k, fill, edge, opacity=0.78):
    xr, yr, zr = RANGES[i], RANGES[j], RANGES[k]
    p = Prism(dimensions=[xr[1] - xr[0], yr[1] - yr[0], zr[1] - zr[0]])
    p.set_fill(fill, opacity=opacity)
    p.set_stroke(edge, width=2.2, opacity=1)
    p.move_to([(xr[0] + xr[1]) / 2 - S / 2, (yr[0] + yr[1]) / 2 - S / 2, (zr[0] + zr[1]) / 2 - S / 2])
    return p


def eq(*parts, colors=None, size=56):
    m = MathTex(*parts, font_size=size, color=INK)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


class SumaDeCubos3D(ThreeDScene):
    def fix(self, m):
        self.renderer.camera.add_fixed_in_frame_mobjects(m)
        return m

    def swap(self, old, new, rt=1.0):
        self.fix(new)
        self.play(FadeOut(old, shift=UP * 0.3), FadeIn(new, shift=UP * 0.3), run_time=rt)
        return new

    def construct(self):
        self.set_camera_orientation(phi=66 * DEGREES, theta=-50 * DEGREES, zoom=1.2)
        self.begin_ambient_camera_rotation(rate=0.10)

        # ---------- piezas
        cells = {}
        for i in (0, 1):
            for j in (0, 1):
                for k in (0, 1):
                    if (i, j, k) == (0, 0, 0):
                        cells[(i, j, k)] = box(i, j, k, CYAN, CYAN_EDGE)
                    elif (i, j, k) == (1, 1, 1):
                        cells[(i, j, k)] = box(i, j, k, ORANGE_, ORANGE_EDGE)
                    else:
                        cells[(i, j, k)] = box(i, j, k, GREY_FILL, GREY_EDGE, opacity=0.55)
        cubeA, cubeB = cells[(0, 0, 0)], cells[(1, 1, 1)]
        a_pos, b_pos = cubeA.get_center(), cubeB.get_center()
        slabs = [
            (VGroup(cells[(0, 0, 1)], cells[(0, 1, 1)]), np.array([-1, 0, 1])),
            (VGroup(cells[(1, 0, 0)], cells[(1, 0, 1)]), np.array([1, -1, 0])),
            (VGroup(cells[(0, 1, 0)], cells[(1, 1, 0)]), np.array([0, 1, -1])),
        ]
        others = [c for key, c in cells.items() if key not in ((0, 0, 0), (1, 1, 1))]

        # ---------- título
        title = self.fix(Tex("Suma de cubos", font_size=80, color=INK).move_to(UP * 6.6))
        self.play(Write(title), run_time=1.2)

        # ---------- 1. a^3 y b^3
        cubeA.move_to(LEFT * 1.7)
        cubeB.move_to(RIGHT * 2.2)
        e = self.fix(eq("a^3", "+", "b^3", colors={0: CYAN_EDGE, 2: ORANGE_EDGE}, size=80).move_to(DOWN * 5.0))
        self.play(FadeIn(cubeA, scale=0.4), FadeIn(cubeB, scale=0.4), Write(e), run_time=1.6)
        self.wait(2.5)

        # ---------- 2. completar el cubo (a+b)^3
        self.play(cubeA.animate.move_to(a_pos), cubeB.animate.move_to(b_pos), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in others], lag_ratio=0.15), run_time=2.2)

        la1 = MathTex("a", color=CYAN_EDGE, font_size=60).move_to([A / 2 - S / 2, -S / 2 - 0.45, -S / 2])
        lb1 = MathTex("b", color=ORANGE_EDGE, font_size=60).move_to([A + B / 2 - S / 2, -S / 2 - 0.45, -S / 2])
        la2 = MathTex("a", color=CYAN_EDGE, font_size=60).move_to([-S / 2 - 0.45, -S / 2, A / 2 - S / 2])
        lb2 = MathTex("b", color=ORANGE_EDGE, font_size=60).move_to([-S / 2 - 0.45, -S / 2, A + B / 2 - S / 2])
        labels = VGroup(la1, lb1, la2, lb2)
        self.add_fixed_orientation_mobjects(*labels)
        self.remove(*labels)
        self.play(FadeIn(labels), run_time=0.8)
        e = self.swap(e, eq("(a+b)^3", colors={}, size=80).move_to(DOWN * 5.0))
        self.wait(2)

        # ---------- 3. explotar y volver
        allp = list(cells.values())
        dirs = [c.get_center() * 0.42 for c in allp]
        self.play(FadeOut(labels), *[c.animate.shift(d) for c, d in zip(allp, dirs)], run_time=1.8)
        e = self.swap(e, eq("(a+b)^3", "=", "a^3", "+", "b^3", "+", "3a^2b", "+", "3ab^2",
                            colors={2: CYAN_EDGE, 4: ORANGE_EDGE}).move_to(DOWN * 5.0))
        self.wait(2.5)
        self.play(*[c.animate.shift(-d) for c, d in zip(allp, dirs)], run_time=1.8)
        self.wait(0.5)

        # ---------- 4. agrupar en 3 placas ab(a+b)
        hl = []
        for g, _ in slabs:
            hl.append(g.animate.set_stroke(GOLD, width=3.2))
        self.play(*hl, run_time=0.8)
        self.play(*[g.animate.shift(d * 0.75) for g, d in slabs], run_time=2.0)
        e = self.swap(e, eq("(a+b)^3", "=", "a^3", "+", "b^3", "+", "3", "ab(a+b)",
                            colors={2: CYAN_EDGE, 4: ORANGE_EDGE, 6: GOLD, 7: GOLD}).move_to(DOWN * 5.0))
        sub = self.fix(Tex("3 placas de $a \\times b \\times (a+b)$", font_size=46, color=GREY_EDGE)
                       .next_to(e, DOWN, buff=0.4))
        self.play(FadeIn(sub, shift=UP * 0.2))
        self.wait(3)

        # ---------- 5. quitar las placas
        self.play(*[g.animate.shift(d * 2.2).set_opacity(0) for g, d in slabs], FadeOut(sub), run_time=2.0)
        self.remove(*[g for g, _ in slabs])
        e = self.swap(e, eq("a^3", "+", "b^3", "=", "(a+b)^3", "-", "3ab(a+b)",
                            colors={0: CYAN_EDGE, 2: ORANGE_EDGE, 6: GOLD}).move_to(DOWN * 4.2))
        self.wait(2.5)

        # ---------- 6. álgebra
        l1 = self.fix(eq("=", "(a+b)", "\\left[(a+b)^2 - 3ab\\right]", size=50).next_to(e, DOWN, buff=0.45))
        self.play(Write(l1), run_time=1.5)
        self.wait(1.8)
        l2 = self.fix(eq("=", "(a+b)", "(a^2 + 2ab + b^2 - 3ab)", size=50).next_to(l1, DOWN, buff=0.4))
        self.play(Write(l2), run_time=1.5)
        self.wait(1.8)
        l3 = self.fix(eq("=", "(a+b)", "(a^2 - ab + b^2)", size=50).next_to(l2, DOWN, buff=0.4))
        self.play(Write(l3), run_time=1.5)
        self.wait(2)

        # ---------- 7. resultado final
        final = eq("a^3", "+", "b^3", "=", "(a+b)", "(a^2 - ab + b^2)",
                   colors={0: CYAN_EDGE, 2: ORANGE_EDGE}, size=60).move_to(DOWN * 5.2)
        frame = SurroundingRectangle(final, color=GOLD, buff=0.3, stroke_width=4)
        self.fix(final)
        self.fix(frame)
        self.play(FadeOut(VGroup(e, l1, l2)), ReplacementTransform(l3, final), run_time=1.5)
        self.play(Create(frame),
                  cubeA.animate.move_to(LEFT * 1.4 + IN * 0.0),
                  cubeB.animate.move_to(RIGHT * 2.0), run_time=1.8)
        self.wait(5)
        self.play(FadeOut(VGroup(final, frame, title)), FadeOut(cubeA), FadeOut(cubeB), run_time=1.5)
