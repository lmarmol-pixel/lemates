"""
Teorema de la división euclidiana  (2D, vertical 1080x1920, fondo blanco, con voz).

    Para a ∈ Z y b ∈ Z, b > 0, existen q, r ∈ Z únicos con a = bq + r y 0 ≤ r < b.

La animación se sincroniza con la voz usando voz/division_euclidiana_tiempos.json
(generado por voz/alinear.py a partir de los audios de cada bloque del guion).

Renderizar:
    manim -qh division_euclidiana.py DivisionEuclidiana
"""
import json
import os
import re
import sys

from manim import *

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lema_outro import lema_outro  # noqa: E402

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = WHITE

INK = "#1E1E1E"
B_COL = "#1C7896"    # b: tamaño del salto
B_LIGHT = "#3FB8DA"
Q_COL = "#D9731E"    # q: número de saltos
Q2 = "#EFA766"
R_COL = "#2E9E5B"    # r: lo que sobra
R2 = "#6CCB8F"
RED_ = "#D9534F"
GOLD = "#E0A800"
PURPLE = "#7B5CC9"
GREY_T = "#6E6E6E"
CANDY = ["#F26B8A", "#FFC93C", "#6FC3DF", "#B084CC", "#7ED957"]

TIM = json.load(open(os.path.join(HERE, "voz", "division_euclidiana_tiempos.json"), encoding="utf-8"))
LEAD, GAP = 0.8, 0.7
STARTS = []
_t = LEAD
for _s in TIM:
    STARTS.append(_t)
    _t += _s["dur"] + GAP


def norm(w):
    return re.sub(r"[¿¡?!.,:;…]", "", w.lower())


def wt(seg, word, k=1):
    n = 0
    for w in TIM[seg - 1]["words"]:
        if norm(w["w"]) == norm(word):
            n += 1
            if n == k:
                return STARTS[seg - 1] + w["t"]
    raise ValueError(f"palabra no encontrada: seg{seg} '{word}' #{k}")


def subtitles():
    subs = []
    for i, seg in enumerate(TIM):
        cur, t0 = [], None
        for w in seg["words"]:
            if t0 is None:
                t0 = STARTS[i] + w["t"]
            cur.append(w["w"])
            if re.search(r"[.?!…]$", w["w"]):
                subs.append([t0, " ".join(cur)])
                cur, t0 = [], None
        if cur:
            subs.append([t0, " ".join(cur)])
        subs.append([STARTS[i] + seg["dur"], None])
    out = []
    for (t0, txt), (t1, _) in zip(subs, subs[1:]):
        if txt:
            out.append((t0, t1, txt))
    return out


def wrap(text, n=34):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def mt(*parts, size=72, colors=None, color=INK):
    m = MathTex(*parts, font_size=size, color=color)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


def tx(text, size=48, color=INK):
    m = Tex(text, font_size=size, color=color)
    if m.width > 8.4:
        m.scale_to_fit_width(8.4)
    return m


def frog(scale=0.7):
    body = Ellipse(width=0.95, height=0.62, color="#24723F", stroke_width=3,
                   fill_color="#4CBB6C", fill_opacity=1)
    parts = [body]
    for dx in (-0.22, 0.22):
        eye = Circle(radius=0.15, color="#24723F", stroke_width=3, fill_color=WHITE, fill_opacity=1)
        eye.move_to(body.get_top() + np.array([dx, 0.02, 0]))
        pupil = Dot(eye.get_center() + np.array([0.02, 0.0, 0]), radius=0.065, color=INK)
        parts += [eye, pupil]
    mouth = Arc(radius=0.2, start_angle=PI + 0.55, angle=PI - 1.1, color="#1E5631", stroke_width=3)
    mouth.move_to(body.get_center() + DOWN * 0.08)
    parts.append(mouth)
    return VGroup(*parts).scale(scale)


def candy(color, r=0.16):
    return Circle(radius=r, color=WHITE, stroke_width=2, fill_color=color, fill_opacity=1)


def bag(x, y, dashed=False):
    b = RoundedRectangle(corner_radius=0.25, width=1.95, height=0.95, color="#8D6E63", stroke_width=4,
                         fill_color="#F5E6D3", fill_opacity=0.0 if dashed else 0.55)
    b.move_to([x, y, 0])
    return DashedVMobject(b, num_dashes=28) if dashed else b


class DivisionEuclidiana(Scene):
    # ------------------------------------------------------------------ tiempo
    def at(self, seg, word, k=1, off=0.0):
        target = wt(seg, word, k) + off
        dt = target - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def until(self, t):
        dt = t - self.renderer.time
        if dt > 0.02:
            self.wait(dt)

    def seg_end(self, seg):
        self.until(STARTS[seg - 1] + TIM[seg - 1]["dur"])

    def clear(self, keep=(), rt=0.5):
        mobs = [m for m in self.mobjects if m is not self.sub and m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=rt)

    # ------------------------------------------------------------------ rana
    def put(self, fr, nl, x):
        fr.move_to(nl.n2p(x) + UP * (fr.height / 2 + 0.03))

    def hop(self, fr, nl, x0, x1, color=B_LIGHT, rt=0.55, trace=True, dashed=False, extra=()):
        p0, p1 = nl.n2p(x0), nl.n2p(x1)
        off = UP * (fr.height / 2 + 0.03)
        ang = -PI * 0.6 if x1 > x0 else PI * 0.6
        path = ArcBetweenPoints(p0 + off, p1 + off, angle=ang)
        arc = ArcBetweenPoints(p0, p1, angle=ang, color=color, stroke_width=5)
        if dashed:
            arc = DashedVMobject(arc, num_dashes=14)
        anims = [MoveAlongPath(fr, path, rate_func=smooth)]
        if trace:
            anims.append(Create(arc))
        self.play(*anims, *extra, run_time=rt)
        return arc

    def nline(self, x0, x1, unit, y, labels, size=36, label_fn=str):
        nl = NumberLine(x_range=[x0, x1, 1], length=(x1 - x0) * unit, color=INK, stroke_width=3,
                        tick_size=0.07, include_numbers=False)
        nl.move_to([0, y, 0])
        labs = VGroup(*[MathTex(label_fn(v), font_size=size, color=INK).next_to(nl.n2p(v), DOWN, buff=0.2)
                        for v in labels])
        return nl, labs

    def marker(self, nl, x, text, color=GOLD, h=1.25):
        p = nl.n2p(x)
        ln = Line(p + DOWN * 0.15, p + UP * h, color=color, stroke_width=4)
        lb = MathTex(text, font_size=44, color=INK).next_to(ln, UP, buff=0.12)
        return VGroup(ln, lb)

    # ------------------------------------------------------------------ escena
    def construct(self):
        # subtítulos sincronizados
        subs = subtitles()
        built = []
        for t0, t1, txt in subs:
            g = VGroup(*[Tex(l, font_size=38, color="#3A3A3A") for l in wrap(txt)]).arrange(DOWN, buff=0.12)
            g.move_to(DOWN * 6.85)
            built.append(g)
        blank = Dot(DOWN * 6.85).set_opacity(0)
        self.sub = blank.copy()
        state = {"i": -2, "clock": 0.0}

        def upd(m, dt):
            state["clock"] += dt
            t = state["clock"]
            idx = next((i for i, (a, b, _) in enumerate(subs) if a - 0.15 <= t < b), -1)
            if idx != state["i"]:
                state["i"] = idx
                m.become(built[idx] if idx >= 0 else blank)

        self.sub.add_updater(upd)
        self.add(self.sub)

        self.seg1()
        self.seg2()
        self.seg3()
        self.seg4_5()
        self.seg6()
        self.seg7()
        self.seg8()
        self.sub.clear_updaters()
        self.remove(self.sub)
        lema_outro(self)

    # ------------------------------------------------------------------ 1. gancho
    def seg1(self):
        self.until(STARTS[0])
        d17 = MathTex("17", font_size=130, color=INK).move_to([-1.35, 3.6, 0])
        d5 = MathTex("5", font_size=130, color=B_COL).move_to([1.05, 3.6, 0])
        vl = Line([0.15, 4.35, 0], [0.15, 2.75, 0], color=INK, stroke_width=6)
        hl = Line([0.15, 2.75, 0], [2.1, 2.75, 0], color=INK, stroke_width=6)
        q3 = MathTex("3", font_size=130, color=Q_COL).move_to([1.05, 1.95, 0])
        m15 = MathTex("-15", font_size=110, color=INK).move_to([-1.5, 2.1, 0])
        ul = Line([-2.5, 1.45, 0], [-0.4, 1.45, 0], color=INK, stroke_width=4)
        r2 = MathTex("2", font_size=130, color=R_COL).move_to([-0.95, 0.65, 0])
        self.play(Write(d17), Write(d5), Create(vl), Create(hl), run_time=1.6)
        self.at(1, "tres")
        self.play(Write(q3), run_time=0.4)
        self.at(1, "sobran")
        self.play(Write(m15), Create(ul), run_time=0.5)
        self.at(1, "dos")
        self.play(Write(r2), run_time=0.4)
        galera = VGroup(d17, d5, vl, hl, q3, m15, ul, r2)
        self.at(1, "fácil")
        chk = MathTex(r"\checkmark", font_size=150, color=R_COL).move_to([2.7, 0.8, 0])
        self.play(FadeIn(chk, scale=1.6), run_time=0.4)
        self.at(1, "pero")
        qm = MathTex("?", font_size=300, color=GOLD).move_to([0, 0.6, 0])
        self.play(FadeOut(chk), galera.animate.scale(0.45).move_to([-2.4, 5.6, 0]), run_time=0.6)
        self.at(1, "¿alguna")
        self.play(FadeIn(qm, scale=0.5), run_time=0.5)
        self.at(1, "funciona")
        divs = VGroup(*[mt(s, r"\;=\;", "?", size=70, colors={2: GOLD}) for s in
                        (r"23 \div 4", r"100 \div 7", r"9875 \div 13", r"1\,000\,003 \div 97")])
        divs.arrange(DOWN, buff=0.45).move_to([0, 1.2, 0])
        self.play(FadeOut(qm), LaggedStart(*[FadeIn(d, shift=LEFT * 0.4) for d in divs], lag_ratio=0.25),
                  run_time=1.1)
        self.at(1, "existe")
        s1 = tx("¿Siempre existen?", 72).move_to([0, 3.2, 0])
        self.play(FadeOut(divs), FadeIn(s1, shift=UP * 0.3), run_time=0.5)
        self.at(1, "cociente")
        cq = VGroup(RoundedRectangle(corner_radius=0.3, width=3.6, height=1.1, stroke_width=0,
                                     fill_color=Q_COL, fill_opacity=0.18),
                    tx("cociente $q$", 54, Q_COL)).move_to([-2.0, 1.3, 0])
        cq[1].move_to(cq[0])
        self.play(FadeIn(cq, scale=0.8), run_time=0.4)
        self.at(1, "residuo")
        cr = VGroup(RoundedRectangle(corner_radius=0.3, width=3.6, height=1.1, stroke_width=0,
                                     fill_color=R_COL, fill_opacity=0.18),
                    tx("residuo $r$", 54, R_COL)).move_to([2.0, 1.3, 0])
        cr[1].move_to(cr[0])
        self.play(FadeIn(cr, scale=0.8), run_time=0.4)
        self.at(1, "únicos")
        s2 = tx("¿Y son únicos?", 72).move_to([0, -0.7, 0])
        self.play(FadeIn(s2, shift=UP * 0.3), run_time=0.5)
        self.at(1, "teorema", 1)
        self.play(FadeOut(VGroup(s1, s2, cq, cr, galera)), run_time=0.5)
        self.at(1, "teorema", 2)
        title = tx(r"Teorema de la\\ \textbf{división euclidiana}", 80).move_to([0, 2.6, 0])
        und = Line(title.get_corner(DL) + DOWN * 0.25, title.get_corner(DR) + DOWN * 0.25, color=GOLD, stroke_width=6)
        self.play(Write(title), run_time=1.6)
        self.play(Create(und), run_time=0.4)
        self.at(1, "hoy")
        fr = frog(1.4).move_to([0, -1.6, 0])
        self.play(FadeIn(fr, shift=UP * 0.6), run_time=0.6)
        self.at(1, "paso", 1)
        for _ in range(2):
            self.play(fr.animate.shift(UP * 0.5), run_time=0.22, rate_func=there_and_back)
            self.play(fr.animate.shift(DOWN * 0.0), run_time=0.05)
        self.at(1, "niño")
        self.play(fr.animate.scale(1.15), run_time=0.3, rate_func=there_and_back)
        self.seg_end(1)
        self.clear()

    # ------------------------------------------------------------------ 2. enunciado
    def seg2(self):
        self.until(STARTS[1])
        head = tx("El teorema", 54, GREY_T).move_to([0, 6.5, 0])
        self.play(FadeIn(head), run_time=0.4)
        l1 = mt("a", r"\in \mathbb{Z},", r"\qquad", "b", r"\in \mathbb{Z},\; b > 0", size=68,
                colors={3: B_COL, 4: B_COL}).move_to([0, 5.0, 0])
        self.at(2, "entero", 1)
        self.play(Write(l1[:2]), run_time=0.6)
        self.at(2, "b", 1)
        self.play(Write(l1[2:]), run_time=0.8)
        self.at(2, "existen")
        l2 = mt(r"\text{existen }", "q", r"\text{ y }", "r", r"\text{ enteros tales que}", size=56,
                colors={1: Q_COL, 3: R_COL}).move_to([0, 3.8, 0])
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.6)
        self.at(2, "igual", 1, -0.25)
        l3 = mt("a", "=", "b", r"\cdot", "q", "+", "r", size=130, colors={2: B_COL, 4: Q_COL, 6: R_COL})
        l3.move_to([0, 2.2, 0])
        self.play(Write(l3), run_time=1.0)
        chips = VGroup(
            tx("$a$: lo que repartes", 40, INK),
            tx("$b$: tamaño de cada grupo", 40, B_COL),
            tx("$q$: cuántos grupos", 40, Q_COL),
            tx("$r$: lo que sobra", 40, R_COL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in chips], lag_ratio=0.35), run_time=1.4)
        self.at(2, "mayor", 2, -0.1)
        l4 = mt("0", r"\le", "r", "<", "b", size=110, colors={2: R_COL, 4: B_COL}).move_to([0, -2.3, 0])
        self.play(Write(l4), run_time=1.4)
        self.play(Circumscribe(l4, color=R_COL, buff=0.15), run_time=0.8)
        self.at(2, "esos")
        l5 = mt("q", r"\text{ y }", "r", r"\text{ son \textbf{únicos}}", size=64, colors={0: Q_COL, 2: R_COL})
        l5.move_to([0, -4.1, 0])
        box = SurroundingRectangle(l5, color=GOLD, buff=0.25, stroke_width=4)
        self.play(FadeIn(l5, shift=UP * 0.2), run_time=0.6)
        self.play(Create(box), run_time=0.5)
        self.seg_end(2)
        self.clear()

    # ------------------------------------------------------------------ 3. caramelos
    def seg3(self):
        self.until(STARTS[2])
        rng = np.random.default_rng(3)
        cs = VGroup(*[candy(CANDY[i % 5]) for i in range(17)])
        for i, c in enumerate(cs):
            row, col = (0, i) if i < 9 else (1, i - 9)
            c.move_to([(col - (8 if row == 0 else 7) / 2) * 0.48, 4.5 - row * 0.5, 0])
        self.at(3, "caramelos", 1)
        self.play(LaggedStart(*[FadeIn(c, scale=0.3) for c in cs], lag_ratio=0.06), run_time=1.1)
        self.at(3, "diecisiete")
        l17 = tx("17 caramelos", 52).move_to([0, 5.55, 0])
        self.play(FadeIn(l17, shift=DOWN * 0.2), run_time=0.4)
        xs = [-3.2, -1.07, 1.07, 3.2]
        yb = 1.6
        bags = [bag(x, yb) for x in xs[:3]]
        lb = tx("bolsitas de $5$", 50, B_COL).move_to([0, 3.0, 0])
        self.at(3, "bolsitas", 1)
        self.play(FadeIn(lb, shift=UP * 0.2), run_time=0.4)

        def fill(k):
            grp = cs[5 * k:5 * k + 5]
            self.play(FadeIn(bags[k]), *[c.animate.move_to([xs[k] - 0.7 + 0.35 * j, yb, 0])
                                          for j, c in enumerate(grp)], run_time=0.7)

        self.at(3, "llenamos")
        fill(0)
        self.at(3, "otra", 1)
        fill(1)
        self.at(3, "otra", 2)
        fill(2)
        self.at(3, "alcanza")
        b4 = bag(xs[3], yb, dashed=True)
        left = cs[15:17]
        self.play(Create(b4), *[c.animate.move_to([xs[3] - 0.7 + 0.35 * j, yb, 0]) for j, c in enumerate(left)],
                  run_time=0.7)
        self.at(3, "cuarta")
        falta = tx("¡faltan 3!", 44, RED_).next_to(b4, DOWN, buff=0.25)
        self.play(FadeIn(falta, scale=1.3), Wiggle(b4), run_time=0.7)
        self.at(3, "hicimos")
        self.play(FadeOut(falta), FadeOut(b4), FadeOut(lb),
                  *[c.animate.move_to([xs[3] - 0.2 + 0.4 * j, yb, 0]) for j, c in enumerate(left)], run_time=0.6)
        self.at(3, "tres")
        br = Brace(VGroup(*bags), DOWN, color=Q_COL)
        lq = tx("3 bolsitas", 48, Q_COL).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), FadeIn(lq), run_time=0.6)
        self.at(3, "cociente")
        lq2 = tx("$q = 3$ \\;(cociente)", 48, Q_COL).move_to(lq)
        self.play(ReplacementTransform(lq, lq2), run_time=0.5)
        self.at(3, "sobran")
        ring = SurroundingRectangle(left, color=R_COL, buff=0.15, corner_radius=0.2, stroke_width=4)
        lr = tx("sobran 2", 48, R_COL).next_to(ring, DOWN, buff=0.35)
        self.play(Create(ring), FadeIn(lr), run_time=0.6)
        self.at(3, "residuo")
        lr2 = tx("$r = 2$", 48, R_COL).move_to(lr)
        self.play(ReplacementTransform(lr, lr2), run_time=0.4)
        eq = mt("17", "=", "5", r"\cdot", "3", "+", "2", size=120, colors={2: B_COL, 4: Q_COL, 6: R_COL})
        eq.move_to([0, -1.6, 0])
        self.play(Write(eq), run_time=1.0)
        self.at(3, "sobra")
        lt = mt("r", "=", "2", "<", "5", size=90, colors={0: R_COL, 2: R_COL, 4: B_COL}).move_to([0, -3.3, 0])
        self.play(Write(lt), run_time=0.8)
        self.at(3, "sobraran")
        ghosts = VGroup(*[Circle(radius=0.16, color=GOLD, stroke_width=3).set_fill(GOLD, 0.15) for _ in range(3)])
        for j, g in enumerate(ghosts):
            g.move_to([xs[3] - 0.2 + 0.4 * (j + 2), yb, 0])
        fivegrp = VGroup(*left, *ghosts)
        self.play(FadeIn(ghosts, scale=0.5), run_time=0.5)
        self.play(fivegrp.animate.arrange(RIGHT, buff=0.03).move_to([xs[3], yb - 1.2 - 0.35, 0]).scale(0.9),
                  FadeOut(ring), FadeOut(lr2), run_time=0.6)
        self.at(3, "¡podríamos")
        b5 = bag(xs[3], yb - 1.55, dashed=True)
        otra = tx("¡otra bolsita!", 46, GOLD).next_to(b5, DOWN, buff=0.2)
        self.play(Create(b5), FadeIn(otra, scale=1.2), run_time=0.7)
        self.seg_end(3)
        self.clear()

    # ------------------------------------------------------------------ 4 y 5. la rana
    def seg4_5(self):
        self.until(STARTS[3])
        nl, labs = self.nline(0, 20, 0.4, 1.4, [0, 5, 10, 15, 20])
        self.at(4, "recta")
        self.play(Create(nl), FadeIn(labs), run_time=1.0)
        fr = frog(0.62)
        self.put(fr, nl, 0)
        self.at(4, "rana")
        self.play(FadeIn(fr, shift=DOWN * 0.3), run_time=0.5)
        self.at(4, "tamaño")
        lb = tx("saltos de tamaño $b = 5$", 50, B_COL).move_to([0, 4.4, 0])
        self.play(FadeIn(lb, shift=UP * 0.2), run_time=0.4)
        arcs = VGroup()
        self.at(4, "cinco")
        arcs.add(self.hop(fr, nl, 0, 5))
        self.at(4, "diez")
        arcs.add(self.hop(fr, nl, 5, 10))
        self.at(4, "quince")
        arcs.add(self.hop(fr, nl, 10, 15))
        self.at(4, "los")
        mk = self.marker(nl, 17, "a = 17", GOLD, h=1.55)
        self.play(FadeIn(mk, shift=DOWN * 0.3), run_time=0.5)
        self.at(4, "pasarían")
        ghost = fr.copy().set_opacity(0.35)
        self.add(ghost)
        garc = self.hop(ghost, nl, 15, 20, color=RED_, dashed=True, rt=0.7)
        pasa = tx("¡se pasa!", 46, RED_).move_to(nl.n2p(20) + UP * 2.4 + LEFT * 0.3)
        self.play(FadeIn(pasa, scale=1.2), run_time=0.4)
        self.at(4, "así")
        self.play(FadeOut(ghost), FadeOut(garc), FadeOut(pasa), run_time=0.4)
        self.at(4, "último")
        circ = Circle(radius=0.22, color=Q_COL, stroke_width=5).move_to(nl.n2p(15))
        self.play(Create(circ), Indicate(fr, color=Q_COL, scale_factor=1.15), run_time=0.7)
        self.at(4, "múltiplo")
        mults = VGroup(*[MathTex(t, font_size=36, color=B_COL).next_to(labs[i], DOWN, buff=0.15)
                         for i, t in enumerate(["0", "b", "2b", "3b", "4b"])])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in mults], lag_ratio=0.2), run_time=1.0)
        self.at(4, "menor")
        le = mt("b", r"\cdot", "q", r"\le", "a", size=80, colors={0: B_COL, 2: Q_COL}).move_to([0, -1.4, 0])
        self.play(Write(le), run_time=0.8)
        self.at(4, "llamamos")
        nums = VGroup(*[MathTex(str(i + 1), font_size=40, color=Q_COL).move_to(a.point_from_proportion(0.5) + UP * 0.32)
                        for i, a in enumerate(arcs)])
        self.play(LaggedStart(*[FadeIn(n, scale=1.4) for n in nums], lag_ratio=0.25), run_time=0.8)
        lq = mt("q = 3", r"\;\Rightarrow\;", r"b\cdot q = 15", size=64, colors={0: Q_COL, 2: Q_COL}).move_to([0, -2.5, 0])
        self.play(FadeIn(lq, shift=UP * 0.2), run_time=0.5)
        self.at(4, "distancia")
        rseg = Line(nl.n2p(15), nl.n2p(17), color=R_COL, stroke_width=12)
        rlab = MathTex("r", font_size=52, color=R_COL).move_to(nl.n2p(16) + DOWN * 0.95 + RIGHT * 0.05)
        self.play(Create(rseg), FadeIn(rlab), run_time=0.8)
        self.at(4, "residuo")
        self.play(Indicate(rseg, color=R_COL), Indicate(rlab, color=R_COL), run_time=0.7)
        self.at(4, "igual")
        req = mt("r", "=", "a", "-", r"b\cdot q", "=", "17 - 15", "=", "2", size=72,
                 colors={0: R_COL, 4: Q_COL, 8: R_COL}).move_to([0, -3.7, 0])
        self.play(Write(req), run_time=1.4)
        self.seg_end(4)

        # ---------- 5. por qué 0 ≤ r < b, y buen orden
        self.play(FadeOut(VGroup(le, lq, req, lb, nums)), run_time=0.5)
        self.until(STARTS[4])
        z1 = mt(r"r \ge 0\;?", size=80, color=R_COL).move_to([0, -1.3, 0])
        self.play(FadeIn(z1, shift=UP * 0.2), run_time=0.4)
        self.at(5, "salto", 1)
        z2 = mt(r"b\cdot q", r"\le", "a", r"\;\Rightarrow\;", "r = a - b\\cdot q", r"\ge 0", size=62,
                colors={0: Q_COL, 4: R_COL, 5: R_COL}).move_to([0, -2.4, 0])
        arr = Arrow(nl.n2p(15) + UP * 0.05, nl.n2p(17) + UP * 0.05, buff=0, color=R_COL, stroke_width=5,
                    max_tip_length_to_length_ratio=0.3).shift(DOWN * 0.45)
        self.play(Write(z2), GrowArrow(arr), run_time=1.0)
        self.at(5, "¿y")
        z3 = mt(r"r < b\;?", size=80, color=R_COL).move_to([0, -3.6, 0])
        self.play(FadeIn(z3, shift=UP * 0.2), run_time=0.4)
        self.at(5, "supongamos")
        self.play(FadeOut(VGroup(z1, z2, z3, arr)), run_time=0.4)
        ghost = fr.copy().set_opacity(0.4)
        self.put(ghost, nl, 10)
        gseg = DashedLine(nl.n2p(10), nl.n2p(17), color=R_COL, stroke_width=8)
        self.play(FadeIn(ghost), Create(gseg), run_time=0.6)
        self.at(5, "fuera")
        h1 = mt(r"\text{si se detuviera en } 10:", size=52, color=GREY_T).move_to([0, -1.4, 0])
        h2 = mt("r", "= 17 - 10 = 7", r"\;\ge\;", "5", size=68, colors={0: R_COL, 1: R_COL, 3: B_COL}).move_to([0, -2.4, 0])
        self.play(FadeIn(h1), Write(h2), run_time=0.9)
        self.at(5, "entonces")
        self.play(Indicate(ghost, scale_factor=1.2), run_time=0.5)
        self.at(5, "dar")
        garc = self.hop(ghost, nl, 10, 15, color=Q_COL, dashed=True, rt=0.8)
        nopasa = tx("¡un salto más sin pasarse!", 44, Q_COL).move_to([0, -3.5, 0])
        self.play(FadeIn(nopasa), run_time=0.4)
        self.at(5, "¡contradicción")
        contra = tx("¡Contradicción!", 90, RED_).move_to([0, -4.7, 0])
        self.play(FadeIn(contra, scale=1.6), run_time=0.4)
        self.play(Wiggle(contra), run_time=0.8)
        self.at(5, "tanto")
        self.play(FadeOut(VGroup(ghost, gseg, garc, h1, h2, nopasa, contra)), run_time=0.5)
        res = mt("0", r"\le", "r", "<", "b", size=110, colors={2: R_COL, 4: B_COL}).move_to([0, -2.6, 0])
        rbox = SurroundingRectangle(res, color=GOLD, buff=0.3, stroke_width=5)
        self.play(Write(res), run_time=0.8)
        self.play(Create(rbox), run_time=0.5)
        self.at(5, "principio")
        po = tx(r"\textbf{Principio del buen orden}", 56, GOLD).move_to([0, -1.6, 0])
        self.play(FadeOut(VGroup(res, rbox)), FadeIn(po, shift=UP * 0.2), run_time=0.6)
        self.at(5, "todo")
        po2 = tx(r"Todo conjunto de naturales no vacío\\ tiene un elemento \textbf{más pequeño}", 44).move_to([0, -2.9, 0])
        self.play(FadeIn(po2, shift=UP * 0.2), run_time=0.6)
        self.at(5, "pequeño", 1, 0.3)
        self.play(FadeOut(VGroup(po, po2)), run_time=0.4)
        self.at(5, "nuestro")
        sdef = mt("S", "=", r"\{\, a - b\cdot k \ge 0 \,\}", size=70, colors={0: PURPLE}).move_to([0, -1.5, 0])
        self.play(Write(sdef), FadeOut(circ), FadeOut(rseg), FadeOut(rlab), run_time=0.7)
        # la rana va hasta a y salta hacia atrás restando b
        self.play(MoveAlongPath(fr, ArcBetweenPoints(fr.get_center(), nl.n2p(17) + UP * (fr.height / 2 + 0.03),
                                                       angle=-PI * 0.6)), run_time=0.4)
        dots = VGroup(Dot(nl.n2p(17), radius=0.1, color=PURPLE))
        self.add(dots)
        back = VGroup()
        for x0 in (17, 12, 7):
            back.add(self.hop(fr, nl, x0, x0 - 5, color=PURPLE, rt=0.45))
            d = Dot(nl.n2p(x0 - 5), radius=0.1, color=PURPLE)
            dots.add(d)
            self.add(d)
        self.at(5, "todos")
        sset = mt("S", "=", r"\{17,\ 12,\ 7,\ 2\}", size=66, colors={0: PURPLE}).move_to([0, -2.6, 0])
        self.play(FadeIn(sset, shift=UP * 0.2), run_time=0.5)
        self.at(5, "números", 2)
        minc = Circle(radius=0.25, color=R_COL, stroke_width=6).move_to(nl.n2p(2))
        rmin = mt("r", "=", r"\min S", "=", "2", size=80, colors={0: R_COL, 4: R_COL}).move_to([0, -3.8, 0])
        self.play(Create(minc), Write(rmin), run_time=0.9)
        self.seg_end(5)
        self.clear()

    # ------------------------------------------------------------------ 6. unicidad
    def seg6(self):
        self.until(STARTS[5])
        e1 = mt("a", "=", "b", "q", "+", "r", r",\quad 0 \le ", "r", "<", "b", size=66,
                colors={2: B_COL, 3: Q_COL, 5: R_COL, 7: R_COL, 9: B_COL}).move_to([0, 5.4, 0])
        self.play(Write(e1), run_time=1.0)
        self.at(6, "forma", 1, 0.45)
        e2 = mt("a", "=", "b", "q'", "+", "r'", r",\quad 0 \le ", "r'", "<", "b", size=66,
                colors={2: B_COL, 3: Q2, 5: R2, 7: R2, 9: B_COL}).move_to([0, 4.3, 0])
        self.play(Write(e2), run_time=1.0)
        self.at(6, "restamos")
        e3 = mt("0", "=", "b", "(q - q')", "+", "(r - r')", size=66,
                colors={2: B_COL, 3: Q_COL, 5: R_COL}).move_to([0, 3.15, 0])
        self.play(Write(e3), run_time=1.0)
        self.at(6, "queda")
        e4 = mt("b", "(q - q')", "=", "r' - r", size=84, colors={0: B_COL, 1: Q_COL, 3: R_COL}).move_to([0, 1.95, 0])
        b4 = SurroundingRectangle(e4, color=GOLD, buff=0.2, stroke_width=4)
        self.play(Write(e4), run_time=0.9)
        self.play(Create(b4), run_time=0.4)

        U = 1.9
        nl = NumberLine(x_range=[-2, 2, 1], length=4 * U, color=INK, stroke_width=3, tick_size=0.12,
                        include_numbers=False).move_to([0, -0.6, 0])
        ext = VGroup(DashedLine(nl.n2p(-2) + LEFT * 0.45, nl.n2p(-2), color=INK, stroke_width=3),
                     DashedLine(nl.n2p(2), nl.n2p(2) + RIGHT * 0.45, color=INK, stroke_width=3))
        labs = VGroup(*[MathTex(t, font_size=42, color=B_COL).next_to(nl.n2p(v), DOWN, buff=0.22)
                        for v, t in zip(range(-2, 3), ["-2b", "-b", "0", "b", "2b"])])
        self.at(6, "lado")
        self.play(Create(nl), Create(ext), FadeIn(labs), run_time=0.8)
        self.at(6, "múltiplo", 1)
        mdots = VGroup(*[Dot(nl.n2p(v), radius=0.11, color=B_COL) for v in range(-2, 3)])
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in mdots], lag_ratio=0.15), run_time=0.8)
        self.at(6, "saltos")
        jarcs = VGroup(*[ArcBetweenPoints(nl.n2p(v), nl.n2p(v + 1), angle=-PI * 0.6, color=B_LIGHT, stroke_width=4)
                         for v in range(-2, 2)])
        self.play(LaggedStart(*[Create(a) for a in jarcs], lag_ratio=0.2), run_time=0.9)
        self.at(6, "residuos", 2)
        band = Rectangle(width=U, height=0.7, stroke_width=0, fill_color=R_COL, fill_opacity=0.18)
        band.move_to((nl.n2p(0) + nl.n2p(1)) / 2)
        win = MathTex(r"[\,0,\ b\,)", font_size=44, color=R_COL).next_to(band, UP, buff=0.75)
        self.play(FadeOut(jarcs), FadeIn(band), FadeIn(win), run_time=0.6)
        self.at(6, "ventanita")
        pr, pr2 = nl.n2p(0.28), nl.n2p(0.78)
        dr = Dot(pr, radius=0.11, color=R_COL)
        dr2 = Dot(pr2, radius=0.11, color=R2)
        lr = MathTex("r", font_size=44, color=R_COL).next_to(dr, UP, buff=0.12)
        lr2 = MathTex("r'", font_size=44, color=R2).next_to(dr2, UP, buff=0.12)
        self.play(FadeIn(dr, scale=2), FadeIn(dr2, scale=2), FadeIn(lr), FadeIn(lr2), run_time=0.6)
        self.at(6, "diferencia", 3)
        dseg = Line(pr, pr2, color=PURPLE, stroke_width=10).shift(DOWN * 0.55)
        dl = MathTex("r'-r", font_size=40, color=PURPLE).next_to(dseg, DOWN, buff=0.12).shift(DOWN * 0.45)
        self.play(Create(dseg), FadeIn(dl), FadeOut(labs[2:4]), run_time=0.7)
        self.at(6, "salto", 1)
        jb = Line(nl.n2p(0), nl.n2p(1), color=B_COL, stroke_width=10).shift(UP * 1.55)
        jl = MathTex(r"b \text{ (un salto)}", font_size=40, color=B_COL).next_to(jb, UP, buff=0.12)
        ineq = mt(r"|r' - r|", "<", "b", size=74, colors={0: PURPLE, 2: B_COL}).move_to([0, -2.9, 0])
        self.play(FadeOut(win), Create(jb), FadeIn(jl), Write(ineq), run_time=0.9)
        self.at(6, "único")
        self.play(FadeIn(labs[2:4]), FadeOut(dl), FadeOut(dseg), run_time=0.4)
        zone = Rectangle(width=2 * U, height=0.5, stroke_width=0, fill_color=GOLD, fill_opacity=0.18).move_to(nl.n2p(0))
        crosses = VGroup(*[Cross(mdots[i], stroke_color=RED_, stroke_width=5, scale_factor=1.8) for i in (0, 1, 3, 4)])
        self.play(FadeIn(zone), Create(crosses), run_time=0.8)
        self.at(6, "cero", 3)
        zz = mt("b", "(q - q')", "=", "0", size=74, colors={0: B_COL, 1: Q_COL, 3: GOLD}).move_to([0, -3.9, 0])
        self.play(Flash(mdots[2], color=GOLD, line_length=0.3, flash_radius=0.3), Write(zz), run_time=0.8)
        self.at(6, "entonces")
        self.play(dr2.animate.move_to(pr), lr2.animate.next_to(lr, RIGHT, buff=0.1), run_time=0.9)
        self.at(6, "iguales")
        eqr = mt("r = r'", size=70, color=R_COL).move_to([-1.8, -4.9, 0])
        self.play(FadeIn(eqr, scale=1.3), run_time=0.4)
        self.at(6, "cocientes", 2)
        eqq = mt("q = q'", size=70, color=Q_COL).move_to([1.8, -4.9, 0])
        self.play(FadeIn(eqq, scale=1.3), run_time=0.4)
        self.at(6, "¡son")
        uni = tx(r"\textbf{¡Son únicos!}", 70, GOLD).move_to([0, -5.75, 0])
        self.play(FadeIn(uni, scale=1.4), run_time=0.5)
        self.seg_end(6)
        self.clear()

    # ------------------------------------------------------------------ 7. a negativo
    def seg7(self):
        self.until(STARTS[6])
        nl, labs = self.nline(-10, 4, 0.55, 1.4, [-9, -6, -3, 0, 3])
        self.at(7, "negativo")
        self.play(Create(nl), FadeIn(labs), run_time=0.8)
        mk = self.marker(nl, -7, "a = -7", GOLD, h=1.55)
        self.play(FadeIn(mk, shift=DOWN * 0.3), run_time=0.5)
        lb = tx("$b = 3$", 52, B_COL).move_to([0, 4.4, 0])
        fr = frog(0.6)
        self.put(fr, nl, 0)
        self.at(7, "rana")
        self.play(FadeIn(fr), FadeIn(lb), run_time=0.4)
        self.at(7, "atrás")
        arcs = VGroup(self.hop(fr, nl, 0, -3, rt=0.45))
        arcs.add(self.hop(fr, nl, -3, -6, rt=0.45))
        arcs.add(self.hop(fr, nl, -6, -9, rt=0.45))
        self.at(7, "izquierda")
        circ = Circle(radius=0.24, color=Q_COL, stroke_width=5).move_to(nl.n2p(-9))
        self.play(Create(circ), run_time=0.4)
        self.at(7, "menos", 1)
        d1 = mt(r"-7 \div 3", size=80).move_to([0, -1.2, 0])
        self.play(Write(d1), run_time=0.6)
        self.at(7, "cociente")
        nums = VGroup(*[MathTex(str(i + 1), font_size=40, color=Q_COL).move_to(a.point_from_proportion(0.5) + UP * 0.32)
                        for i, a in enumerate(arcs)])
        d2 = mt("q", "=", "-3", size=80, colors={0: Q_COL, 2: Q_COL}).move_to([0, -2.3, 0])
        self.play(FadeIn(nums), Write(d2), run_time=0.7)
        self.at(7, "residuo", 1)
        rseg = Line(nl.n2p(-9), nl.n2p(-7), color=R_COL, stroke_width=12)
        d3 = mt("r", "=", "2", size=80, colors={0: R_COL, 2: R_COL}).move_to([0, -3.4, 0])
        self.play(Create(rseg), Write(d3), run_time=0.7)
        self.at(7, "porque")
        d4 = mt("-7", "=", "3", r"\cdot", "(-3)", "+", "2", size=96, colors={2: B_COL, 4: Q_COL, 6: R_COL})
        d4.move_to([0, -4.6, 0])
        self.play(Write(d4), run_time=1.2)
        self.at(7, "sigue")
        d5 = mt(r"0 \le 2 < 3 \;\checkmark", size=72, color=R_COL).move_to([0, -5.7, 0])
        self.play(FadeIn(d5, shift=UP * 0.2), run_time=0.5)
        self.seg_end(7)
        self.clear()

    # ------------------------------------------------------------------ 8. cierre
    def seg8(self):
        self.until(STARTS[7])
        t1 = mt("a", "=", "b", r"\cdot", "q", "+", "r", size=110, colors={2: B_COL, 4: Q_COL, 6: R_COL})
        t2 = mt("0", r"\le", "r", "<", "b", size=90, colors={2: R_COL, 4: B_COL})
        thm = VGroup(t1, t2).arrange(DOWN, buff=0.4).move_to([0, 4.4, 0])
        frame = SurroundingRectangle(thm, color=GOLD, buff=0.35, stroke_width=5, corner_radius=0.15)
        self.play(Write(thm), run_time=1.0)
        self.play(Create(frame), run_time=0.5)
        self.at(8, "existen")
        c1 = tx(r"$\checkmark$ existen", 56, R_COL).move_to([-2.0, 2.0, 0])
        self.play(FadeIn(c1, scale=1.3), run_time=0.4)
        self.at(8, "únicos")
        c2 = tx(r"$\checkmark$ son únicos", 56, R_COL).move_to([2.0, 2.0, 0])
        self.play(FadeIn(c2, scale=1.3), run_time=0.4)
        self.at(8, "acuérdate")
        nl, labs = self.nline(0, 20, 0.4, -1.0, [0, 5, 10, 15, 20])
        mk = self.marker(nl, 17, "a", GOLD, h=1.45)
        fr = frog(0.62)
        self.put(fr, nl, 0)
        self.play(Create(nl), FadeIn(labs), FadeIn(mk), FadeIn(fr), run_time=0.7)
        self.at(8, "saltos")
        for x in (0, 5, 10):
            self.hop(fr, nl, x, x + 5, rt=0.38)
        self.at(8, "último")
        circ = Circle(radius=0.22, color=Q_COL, stroke_width=5).move_to(nl.n2p(15))
        self.play(Create(circ), run_time=0.4)
        self.at(8, "sobra")
        rseg = Line(nl.n2p(15), nl.n2p(17), color=R_COL, stroke_width=12)
        rl = MathTex("r", font_size=50, color=R_COL).move_to(nl.n2p(16) + DOWN * 0.95)
        self.play(Create(rseg), FadeIn(rl), run_time=0.6)
        self.at(8, "menor")
        jb = Line(nl.n2p(15), nl.n2p(20), color=B_COL, stroke_width=10).shift(DOWN * 1.9)
        jl = MathTex("b", font_size=50, color=B_COL).next_to(jb, DOWN, buff=0.12)
        rb = rseg.copy().shift(DOWN * 1.45)
        self.play(Create(jb), FadeIn(jl), TransformFromCopy(rseg, rb), run_time=0.7)
        fin = mt("r", "<", "b", size=96, colors={0: R_COL, 2: B_COL}).move_to([0, -4.6, 0])
        self.play(Write(fin), run_time=0.6)
        self.seg_end(8)
        self.wait(0.8)
        self.clear(rt=0.8)
