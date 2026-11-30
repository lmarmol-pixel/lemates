"""
Cierre reutilizable para los vídeos de LeMates:
logo con entrada suave + botón "Seguir" que un cursor pulsa.

Uso dentro de cualquier Scene:
    from lema_outro import lema_outro
    lema_outro(self)
"""
import os

from manim import *

LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "lema_logo.png")
LEMA_GREEN = "#33B54A"
LEMA_YELLOW = "#FFD100"
LEMA_BLACK = "#111111"


def _cursor():
    pts = [(0, 0), (0, -1.0), (0.27, -0.76), (0.46, -1.16), (0.62, -1.09), (0.43, -0.69), (0.78, -0.69)]
    c = Polygon(*[np.array([x, y, 0]) for x, y in pts], color=WHITE, stroke_width=3,
                fill_color=LEMA_BLACK, fill_opacity=1)
    c.scale(0.75, about_point=ORIGIN)
    return c


def lema_outro(scene, center=UP * 1.6, hold=2.2):
    logo = ImageMobject(LOGO).set_height(4.2).move_to(center)
    halo = Circle(radius=2.35, stroke_width=0, fill_color=LEMA_YELLOW, fill_opacity=0.0).move_to(center)

    # entrada suave del logo
    scene.add(halo)
    scene.play(FadeIn(logo, scale=0.88), halo.animate.set_fill(opacity=0.10), run_time=1.3, rate_func=smooth)

    # botón Seguir
    btn_bg = RoundedRectangle(corner_radius=0.5, width=4.8, height=1.05, stroke_width=0,
                              fill_color=LEMA_BLACK, fill_opacity=1)
    plus = Text("+", font_size=46, color=WHITE, weight=BOLD)
    lbl = Text("Seguir", font_size=42, color=WHITE, weight=BOLD)
    content = VGroup(plus, lbl).arrange(RIGHT, buff=0.25)
    btn = VGroup(btn_bg, content).next_to(logo, DOWN, buff=0.9)
    content.move_to(btn_bg)
    scene.play(FadeIn(btn, shift=UP * 0.25), run_time=0.6)

    # cursor entra y hace clic
    cur = _cursor().move_to(btn_bg.get_center() + np.array([2.6, -2.2, 0]), aligned_edge=UL)
    target = btn_bg.get_center() + np.array([0.55, -0.05, 0])
    scene.play(FadeIn(cur), run_time=0.3)
    scene.play(cur.animate.move_to(target, aligned_edge=UL), run_time=0.9, rate_func=smooth)
    ripple = Circle(radius=0.08, color=LEMA_YELLOW, stroke_width=5).move_to(target)
    scene.play(cur.animate.scale(0.85, about_point=target), btn.animate.scale(0.95), run_time=0.12)
    scene.add(ripple)

    done_bg = btn_bg.copy().set_fill(LEMA_GREEN)
    check = Text("✓", font_size=44, color=WHITE, weight=BOLD)
    lbl2 = Text("Siguiendo", font_size=42, color=WHITE, weight=BOLD)
    content2 = VGroup(check, lbl2).arrange(RIGHT, buff=0.25)
    btn2 = VGroup(done_bg, content2.move_to(done_bg))
    btn2.scale(0.95).move_to(btn)
    scene.play(cur.animate.scale(1 / 0.85, about_point=target),
               ripple.animate.scale(9).set_stroke(opacity=0),
               ReplacementTransform(btn, btn2), run_time=0.5)
    scene.play(btn2.animate.scale(1 / 0.95),
               logo.animate.scale(1.05), halo.animate.set_fill(opacity=0.16), run_time=0.3)
    scene.play(logo.animate.scale(1 / 1.05), run_time=0.35)
    scene.play(cur.animate.shift(np.array([1.4, -1.2, 0])).set_opacity(0), run_time=0.6)
    scene.remove(ripple)
    scene.wait(hold)
    scene.play(FadeOut(logo), FadeOut(btn2), FadeOut(halo), run_time=1.0)
