"""Videos: Teorema 6.1 (Thales) y Teorema 6.2 (fundamental de proporcionalidad), Leal cap. 6."""
import math
from scene_helpers import *   # engine + begin, write, hl, hlseg, PANEL, mid...

VIDEOS = []


def video(vid, refs):
    def deco(f):
        VIDEOS.append(dict(id=vid, fn=f, refs=refs))
        return f
    return deco


def hlseg(name, p, q, color, width=14):
    return Create(name, seg(p, q, color=color, width=width, alpha=0.38, z=2))


# ================================================================ number line
NL_Y, X0, UNIT = 520, 150, 260   # x = X0 + UNIT * value


def nx(v):
    return X0 + UNIT * v


@video("I1", ["DENS", "CRIT"])
def I1(prev):
    st = begin(prev, "Criterio de igualdad")
    write(st, "¿Cómo se prueba que dos números reales $r$ y $s$ son **iguales**?")
    st.play(Create("N.line", seg((90, NL_Y), (1000, NL_Y), color="ink", width=4)), rt=0.9)
    st.play(Create("N.t0", seg((nx(0), NL_Y - 14), (nx(0), NL_Y + 14), color="ink", width=4)),
            FadeIn("N.l0", label("$0$", (nx(0), NL_Y + 50), size=40)), rt=0.5)
    r, s = 1.45, 2.4
    write(st, "Supongamos que fueran distintos, por ejemplo $r < s$.")
    st.play(Create("N.r", dot((nx(r), NL_Y), color="orange", r=10)), FadeIn("N.lr", label("$r$", (nx(r), NL_Y - 48), size=44, color="orange")), rt=0.6)
    st.play(Create("N.s", dot((nx(s), NL_Y), color="magenta", r=10)), FadeIn("N.ls", label("$s$", (nx(s), NL_Y - 48), size=44, color="magenta")), rt=0.6)
    write(st, "Por la **densidad de los racionales**, entre $r$ y $s$ hay un racional $q = \\f{a}{b}$.")
    q = 1.9
    st.play(Create("N.q", dot((nx(q), NL_Y), color="green", r=10)),
            FadeIn("N.lq", label("$q = \\f{a}{b}$", (nx(q), NL_Y + 70), size=40, color="green")), rt=0.7)
    write(st, "Entonces $q < s$ pero $q > r$: falla la equivalencia  «$q < r$ ⟺ $q < s$».")
    write(st, "**Conclusión:** si para todo racional $q$:  $q < r$ ⟺ $q < s$,  entonces $r = s$.", rt=2.0)
    write(st, "{c:gray}Así probaremos el Teorema de Thales: con dos números $r$, $s$ y racionales $q$.{/c}")
    return st


# ================================================================ Thales figure
LY = {1: 200.0, 2: 430.0, 3: 800.0}


def T1x(y):
    return 360 - 0.17 * (y - 200)


def T2x(y):
    return 640 + 0.30 * (y - 200)


def P1(y):
    return (T1x(y), y)


def P2(y):
    return (T2x(y), y)


def figH(y2=430.0):
    ys = {1: LY[1], 2: y2, 3: LY[3]}
    names = {1: "A", 2: "B", 3: "C"}
    e = {}
    for i, y in ys.items():
        e[f"H.l{i}"] = seg((60, y), (1010, y), width=5)
        e[f"H.l{i}lab"] = label(f"$l_{i}$", (985, y - 30), size=40)
    e["H.t1"] = seg(P1(95), P1(890), color="gray", width=4)
    e["H.t2"] = seg(P2(95), P2(890), color="gray", width=4)
    e["H.t1lab"] = label("$t_1$", (T1x(95) - 34, 100), size=40, color="gray")
    e["H.t2lab"] = label("$t_2$", (T2x(95) + 36, 100), size=40, color="gray")
    for i, y in ys.items():
        n = names[i]
        e[f"H.{n}"] = dot(P1(y)); e[f"H.{n}q"] = dot(P2(y))
        e[f"H.{n}lab"] = label(f"${n}$", (T1x(y) - 34, y - 26), size=40)
        e[f"H.{n}qlab"] = label(f"${n}′$", (T2x(y) + 38, y - 26), size=40)
    return e


def moveB(y0, y1):
    def fn(s, u):
        y = y0 + (y1 - y0) * u
        new = figH(y)
        for k in ("H.l2", "H.l2lab", "H.B", "H.Bq", "H.Blab", "H.Bqlab"):
            if k in s:
                for key in ("p1", "p2", "p"):
                    if key in new[k]:
                        s[k][key] = new[k][key]
    return Fn(fn)


@video("TH1", ["T6.1"])
def TH1(prev):
    outs = [k for k in prev if k.startswith("N.")]
    st = begin(prev, "Teorema 6.1 (Thales)", extra_out=outs)
    H = figH()
    write(st, "Sean $l_1$, $l_2$, $l_3$ tres rectas paralelas:  $l_1 ∥ l_2 ∥ l_3$.")
    st.play(*[Create(f"H.l{i}", H[f"H.l{i}"]) for i in (1, 2, 3)], rt=1.0, lag=0.25)
    st.play(*[FadeIn(f"H.l{i}lab", H[f"H.l{i}lab"]) for i in (1, 2, 3)], rt=0.4)
    write(st, "Dos secantes $t_1$ y $t_2$ las cortan en $A$, $B$, $C$ y en $A′$, $B′$, $C′$.")
    st.play(Create("H.t1", H["H.t1"]), Create("H.t2", H["H.t2"]), rt=1.0)
    st.play(*[Create(k, H[k]) for k in ("H.A", "H.B", "H.C", "H.Aq", "H.Bq", "H.Cq")],
            *[FadeIn(k, H[k]) for k in ("H.Alab", "H.Blab", "H.Clab", "H.Aqlab", "H.Bqlab", "H.Cqlab", "H.t1lab", "H.t2lab")], rt=0.7)
    write(st, "**Tesis:** los segmentos son proporcionales,")
    write(st, "$\\f{BC}{B′C′} = \\f{BA}{B′A′}$.", rt=1.0)
    st.play(hlseg("H.sBA", P1(LY[1]), P1(LY[2]), "orange"), hlseg("H.sBA2", P2(LY[1]), P2(LY[2]), "orange"), rt=0.6)
    st.play(hlseg("H.sBC", P1(LY[2]), P1(LY[3]), "magenta"), hlseg("H.sBC2", P2(LY[2]), P2(LY[3]), "magenta"), rt=0.6)
    return st


@video("TH2", ["S3", "E4.6a"])
def TH2(prev):
    st = begin(prev, "Teorema 6.1: los tres órdenes")
    write(st, "Por (S3), en $t_1$ se cumple uno, y sólo uno, de estos órdenes:")
    write(st, "(1) $A$-$B$-$C$     (2) $B$-$A$-$C$     (3) $A$-$C$-$B$.", rt=1.2)
    write(st, "Por el ejercicio 4.6, en $t_2$ se cumple **el mismo** orden: (1′), (2′) o (3′). Las paralelas conservan el orden.")
    st.play(Set("H.B", color=col("orange"), r=12), Set("H.Bq", color=col("orange"), r=12), rt=0.6)
    write(st, "Empezamos por el caso (1):  $A$-$B$-$C$  y  $A′$-$B′$-$C′$.")
    st.play(Set("H.B", color=col("ink"), r=9), Set("H.Bq", color=col("ink"), r=9), rt=0.5)
    return st


@video("TH3", ["CRIT"])
def TH3(prev):
    st = begin(prev, "Teorema 6.1: caso (1)")
    write(st, "Llamemos")
    write(st, "{c:magenta}$r = \\f{BC}{BA}${/c}    y    {c:magenta}$s = \\f{B′C′}{B′A′}$.{/c}", rt=1.2)
    write(st, "Hay que probar $r = s$. Por el criterio de igualdad, basta tomar un racional $q = \\f{a}{b} > 0$ y ver que:")
    write(st, "**(a)** si $q < r$, entonces $q < s$;", rt=1.0)
    write(st, "**(b)** si $q < s$, entonces $q < r$.", rt=1.0)
    return st


AY = [LY[1] + (LY[2] - LY[1]) * i / 3 for i in range(4)]       # A0..A3 (b = 3)
STEP = (LY[2] - LY[1]) / 3
BY = [LY[2] + STEP * i for i in range(5)]                     # B0..B4 (a = 4)


@video("TH4", ["C5.8.2"])
def TH4(prev):
    st = begin(prev, "Caso (1), parte (a)")
    write(st, "Supongamos  $q = \\f{a}{b} < r = \\f{BC}{BA}$.  Por ejemplo, $a = 4$, $b = 3$.")
    write(st, "Por el Corolario 5.8.2, dividimos $AB$ en $b$ segmentos congruentes, de longitud $\\f{AB}{b}$:")
    for i in (1, 2):
        st.play(Create(f"H.A{i}", dot(P1(AY[i]), r=7)),
                FadeIn(f"H.A{i}lab", label(f"$A_{i}$", (T1x(AY[i]) - 36, AY[i] + 2), size=32)), rt=0.5)
    write(st, "$A_0 = A$,  $A_1$,  $A_2$,  …,  $A_b = B$.", rt=1.0)
    return st


@video("TH5", ["CS4"])
def TH5(prev):
    st = begin(prev, "Caso (1), parte (a)")
    write(st, "Por (CS4), desde $B$ llevamos $a$ segmentos de esa misma longitud sobre el rayo $BC$:  $B_1$, $B_2$, …, $B_a$.")
    for i in range(1, 5):
        lab = f"$B_{i}$" if i < 4 else "$B_4 = B_a$"
        st.play(Create(f"H.B{i}x", dot(P1(BY[i]), r=7)),
                FadeIn(f"H.B{i}xlab", label(lab, (T1x(BY[i]) - (36 if i < 4 else 82), BY[i] + 2), size=32)), rt=0.45)
    st.play(FadeOut("H.sBA"), FadeOut("H.sBC"), FadeOut("H.sBA2"), FadeOut("H.sBC2"), rt=0.3)
    st.play(hlseg("H.sBBa", P1(BY[0]), P1(BY[4]), "green", width=16), rt=0.7)
    write(st, "Entonces  {c:green}$BB_a = a · \\f{AB}{b} = \\f{a}{b} · BA$.{/c}", rt=1.4)
    return st


@video("TH6", ["C5.8.1", "E4.6a"])
def TH6(prev):
    st = begin(prev, "Caso (1), parte (a)")
    write(st, "Trazamos paralelas a $l_1$ por cada $A_i$ y por cada $B_i$.")
    an = []
    for i in (1, 2):
        an.append(Create(f"H.dA{i}", seg(P1(AY[i]), P2(AY[i]), color="lgray", width=3, dash=True)))
    for i in range(1, 5):
        an.append(Create(f"H.dB{i}", seg(P1(BY[i]), P2(BY[i]), color="lgray", width=3, dash=True)))
    st.play(*an, rt=0.8, lag=0.15)
    pts = []
    for i in (1, 2):
        pts += [Create(f"H.A{i}p", dot(P2(AY[i]), r=7)), FadeIn(f"H.A{i}plab", label(f"$A′_{i}$", (T2x(AY[i]) + 40, AY[i] + 2), size=32))]
    for i in range(1, 5):
        lab = f"$B′_{i}$" if i < 4 else "$B′_a$"
        pts += [Create(f"H.B{i}p", dot(P2(BY[i]), r=7)), FadeIn(f"H.B{i}plab", label(lab, (T2x(BY[i]) + 40, BY[i] + 2), size=32))]
    st.play(*pts, rt=0.7)
    write(st, "Por el Corolario 5.8.1, en $t_2$ también quedan segmentos congruentes entre sí, y por el ejercicio 4.6, en el mismo orden.")
    st.play(hlseg("H.sBBa2", P2(BY[0]), P2(BY[4]), "green", width=16), rt=0.7)
    write(st, "Como $B′B′_a$ tiene $a$ de esos segmentos y $B′A′$ tiene $b$:")
    write(st, "{c:green}$\\f{B′B′_a}{B′A′} = \\f{a}{b}$.{/c}", rt=1.0)
    return st


@video("TH7", ["E4.6a"])
def TH7(prev):
    st = begin(prev, "Caso (1), parte (a)")
    write(st, "Como $\\f{a}{b} < \\f{BC}{BA}$:   $BB_a = \\f{a}{b} · BA < BC$.", rt=1.4)
    write(st, "Luego $B_a$ queda antes de $C$:  $B$-$B_a$-$C$.")
    st.play(Set("H.B4x", color=col("green"), r=11), Set("H.C", color=col("magenta"), r=11), rt=0.6)
    write(st, "Por el ejercicio 4.6:  $B′$-$B′_a$-$C′$,  es decir,  $B′B′_a < B′C′$.")
    st.play(Set("H.B4p", color=col("green"), r=11), Set("H.Cq", color=col("magenta"), r=11), rt=0.6)
    write(st, "Así  $\\f{a}{b} · B′A′ < B′C′$,  o sea,  $\\f{a}{b} < \\f{B′C′}{B′A′} = s$.", rt=1.6)
    write(st, "{c:green}Queda probada la parte (a).{/c}", rt=0.8)
    return st


@video("TH8", ["CRIT"])
def TH8(prev):
    clean = [k for k in prev if k.startswith(("H.A1", "H.A2", "H.dA", "H.dB", "H.sBB")) or
             (k.startswith("H.B") and k[3:4].isdigit())]
    st = begin(prev, "Caso (1): conclusión", extra_out=clean)
    st.play(Set("H.C", color=col("ink"), r=9), Set("H.Cq", color=col("ink"), r=9), rt=0.3)
    write(st, "**(b)** se prueba igual, intercambiando los papeles de $t_1$ y $t_2$.")
    st.play(Set("H.t2", color=col("orange"), width=6), rt=0.5)
    st.play(Set("H.t2", color=col("gray"), width=4), Set("H.t1", color=col("orange"), width=6), rt=0.5)
    st.play(Set("H.t1", color=col("gray"), width=4), rt=0.4)
    write(st, "Por el criterio de igualdad,  $r = s$:")
    write(st, "{c:gold}$\\f{BC}{BA} = \\f{B′C′}{B′A′}$.{/c}", rt=1.0)
    st.play(hlseg("H.sBA", P1(LY[1]), P1(LY[2]), "orange"), hlseg("H.sBA2", P2(LY[1]), P2(LY[2]), "orange"),
            hlseg("H.sBC", P1(LY[2]), P1(LY[3]), "magenta"), hlseg("H.sBC2", P2(LY[2]), P2(LY[3]), "magenta"), rt=0.8)
    return st


@video("TH9", ["PROP", "INT"])
def TH9(prev):
    outs = [k for k in prev if k.startswith("H.s")]
    st = begin(prev, "Caso (2):  B-A-C", extra_out=outs)
    write(st, "Si el orden es $B$-$A$-$C$, el punto del medio es $A$:")
    st.play(moveB(LY[2], 140.0), rt=1.6)
    write(st, "El caso (1), con $A$ en el medio, da   $\\f{AC}{AB} = \\f{A′C′}{A′B′}$.", rt=1.4)
    write(st, "Sumando 1:   $\\f{AC + AB}{AB} = \\f{A′C′ + A′B′}{A′B′}$.", rt=1.4)
    write(st, "Como $B$-$A$-$C$,  $AC + AB = BC$:   $\\f{BC}{BA} = \\f{B′C′}{B′A′}$.", rt=1.5)
    return st


@video("TH10", ["PROP", "INT"])
def TH10(prev):
    st = begin(prev, "Caso (3):  A-C-B")
    write(st, "Si el orden es $A$-$C$-$B$, el punto del medio es $C$:")
    st.play(moveB(140.0, 860.0), rt=2.0)
    write(st, "El caso (1) da  $\\f{CB}{CA} = \\f{C′B′}{C′A′}$,  es decir,  $\\f{CA}{CB} = \\f{C′A′}{C′B′}$.", rt=1.6)
    write(st, "Sumando 1 y como $CA + CB = AB$:   $\\f{BA}{BC} = \\f{B′A′}{B′C′}$.", rt=1.5)
    write(st, "Invirtiendo:   $\\f{BC}{BA} = \\f{B′C′}{B′A′}$.", rt=1.2)
    return st


@video("TH11", [])
def TH11(prev):
    st = begin(prev, "Teorema 6.1: conclusión")
    st.play(moveB(860.0, LY[2]), rt=1.2)
    write(st, "En los tres casos,  $\\f{BC}{BA} = \\f{B′C′}{B′A′}$,  que es lo mismo que")
    write(st, "{c:gold}$\\f{BC}{B′C′} = \\f{BA}{B′A′}$.   ∎{/c}", rt=1.0)
    st.play(hlseg("H.sBA", P1(LY[1]), P1(LY[2]), "orange"), hlseg("H.sBA2", P2(LY[1]), P2(LY[2]), "orange"),
            hlseg("H.sBC", P1(LY[2]), P1(LY[3]), "magenta"), hlseg("H.sBC2", P2(LY[2]), P2(LY[3]), "magenta"), rt=0.8)
    write(st, "Como $B$ no tiene nada especial, también   $\\f{AC}{A′C′} = \\f{AB}{A′B′}$   y   $\\f{CB}{C′B′} = \\f{CA}{C′A′}$.", rt=1.8)
    return st


# ================================================================ Teorema 6.2
FA, FB, FC = (480.0, 140.0), (150.0, 840.0), (900.0, 840.0)


def onAB(t):
    return lerp(FA, FB, t)


def onAC(t):
    return lerp(FA, FC, t)


def line_through(p, q, x0=40, x1=1020):
    if abs(q[0] - p[0]) < 1e-6:
        return (p[0], 40), (p[0], 1040)
    m = (q[1] - p[1]) / (q[0] - p[0])
    return (x0, p[1] + m * (x0 - p[0])), (x1, p[1] + m * (x1 - p[0]))


def figF(td=0.4, te=0.4):
    D, E = onAB(td), onAC(te)
    e = {}
    e["F.tri"] = poly([FA, FB, FC], color="fill")
    e["F.AB"] = seg(FA, FB, width=5); e["F.AC"] = seg(FA, FC, width=5); e["F.BC"] = seg(FB, FC, width=5)
    e["F.A"] = dot(FA); e["F.B"] = dot(FB); e["F.C"] = dot(FC)
    e["F.Alab"] = label("$A$", (FA[0], FA[1] - 40), size=42)
    e["F.Blab"] = label("$B$", (FB[0] - 36, FB[1] + 26), size=42)
    e["F.Clab"] = label("$C$", (FC[0] + 36, FC[1] + 26), size=42)
    e["F.l"] = seg(*line_through(D, E), color="ink", width=4)
    e["F.llab"] = label("$l$", (995, line_through(D, E)[1][1] - 30), size=42)
    e["F.D"] = dot(D); e["F.E"] = dot(E)
    e["F.Dlab"] = label("$D$", (D[0] - 40, D[1] - 26), size=42)
    e["F.Elab"] = label("$E$", (E[0] + 40, E[1] - 26), size=42)
    return e


def setF(td, te):
    """Fn helper: move D/E (and l) to new parameters."""
    def fn_factory(td0, te0):
        def fn(s, u):
            new = figF(td0 + (td - td0) * u, te0 + (te - te0) * u)
            for k in ("F.l", "F.llab", "F.D", "F.E", "F.Dlab", "F.Elab"):
                if k in s:
                    for key in ("p1", "p2", "p"):
                        if key in new[k]:
                            s[k][key] = new[k][key]
        return fn
    return fn_factory


@video("F1", ["E4.6b"])
def F1(prev):
    outs = [k for k in prev if k.startswith("H.")]
    st = begin(prev, "Teorema 6.2 (fundamental)", extra_out=outs)
    F = figF()
    write(st, "Sea $△ABC$ un triángulo y $l$ una recta que corta $AB$ en $D$ y $AC$ en $E$, distintos de los vértices.")
    st.play(FadeIn("F.tri", F["F.tri"]), Create("F.AB", F["F.AB"]), Create("F.AC", F["F.AC"]), Create("F.BC", F["F.BC"]), rt=1.0)
    st.play(*[Create(k, F[k]) for k in ("F.A", "F.B", "F.C")], *[FadeIn(k, F[k]) for k in ("F.Alab", "F.Blab", "F.Clab")], rt=0.5)
    st.play(Create("F.l", F["F.l"]), rt=0.9)
    st.play(*[Create(k, F[k]) for k in ("F.D", "F.E")], *[FadeIn(k, F[k]) for k in ("F.Dlab", "F.Elab", "F.llab")], rt=0.5)
    write(st, "**Teorema:**   $l ∥ BC$   si, y sólo si,   $\\f{DB}{DA} = \\f{EC}{EA}$.   (∗)", rt=1.6)
    D, E = onAB(0.4), onAC(0.4)
    st.play(hlseg("F.sDA", FA, D, "orange"), hlseg("F.sEA", FA, E, "orange"), rt=0.5)
    st.play(hlseg("F.sDB", D, FB, "magenta"), hlseg("F.sEC", E, FC, "magenta"), rt=0.5)
    write(st, "{c:gray}Es un criterio de paralelismo «aritmético»: sólo usa longitudes.{/c}")
    return st


@video("F2", ["P4.1", "T6.1"])
def F2(prev):
    st = begin(prev, "Teorema 6.2:  (⇒)")
    write(st, "Supongamos que  $l ∥ BC$.")
    write(st, "Tomemos la recta $l_1$ paralela a $BC$ por $A$.")
    st.play(Create("F.l1", seg((40, FA[1]), (1020, FA[1]), color="ink", width=4)),
            FadeIn("F.l1lab", label("$l_1$", (995, FA[1] - 30), size=42)), rt=1.0)
    write(st, "Las rectas $l_1$, $l$ y $BC$ son paralelas, y $AB$, $AC$ son dos secantes.")
    st.play(Set("F.AB", color=col("gray")), Set("F.AC", color=col("gray")), rt=0.4)
    st.play(Set("F.AB", color=col("blue")), Set("F.AC", color=col("blue")), rt=0.4)
    write(st, "Por el **Teorema de Thales**:")
    write(st, "{c:gold}$\\f{DB}{DA} = \\f{EC}{EA}$.{/c}", rt=1.0)
    return st


def c_prime(te):
    D, E = onAB(0.4), onAC(te)
    d = (E[0] - D[0], E[1] - D[1])
    return inter(FB, (FB[0] + d[0], FB[1] + d[1]), FA, FC)


@video("F3", ["E4.6b", "T6.1"])
def F3(prev):
    outs = [k for k in prev if k.startswith(("F.l1", "F.s"))]
    st = begin(prev, "Teorema 6.2:  (⇐)", extra_out=outs)
    write(st, "Ahora supongamos que  $\\f{DB}{DA} = \\f{EC}{EA}$.  Aún **no** sabemos si $l ∥ BC$.")
    te = 0.47
    st.play(Fn(setF(0.4, te)(0.4, 0.4)), rt=1.2)
    Cp = c_prime(te)
    D, E = onAB(0.4), onAC(te)
    write(st, "Tomemos $l_1$ paralela a $l$ por $B$; corta al rayo $AC$ en un punto $C′$.")
    p1, p2 = line_through(FB, (FB[0] + (E[0] - D[0]), FB[1] + (E[1] - D[1])))
    st.play(Create("F.l1", seg(p1, p2, color="ink", width=4)), rt=1.0)
    st.play(Create("F.ACx", seg(FC, lerp(FA, FC, 1.25), color="blue", width=3, dash=True)), rt=0.5)
    st.play(Create("F.Cp", dot(Cp, color="orange")), FadeIn("F.Cplab", label("$C′$", (Cp[0] - 46, Cp[1] + 40), size=42, color="orange")),
            FadeIn("F.l1lab", label("$l_1$", (75, p1[1] - 32), size=42)), rt=0.6)
    write(st, "Por el ejercicio 4.6, $A$-$E$-$C′$. Aplicando (⇒) al triángulo $△ABC′$:")
    write(st, "$\\f{DB}{DA} = \\f{EC′}{EA}$.", rt=1.0)
    st.play(hlseg("F.sEC2", E, Cp, "orange"), rt=0.6)
    return st


@video("F4", ["CS4", "P4.5"])
def F4(prev):
    st = begin(prev, "Teorema 6.2:  (⇐)")
    write(st, "Juntando con la hipótesis:   $\\f{EC′}{EA} = \\f{EC}{EA}$,   es decir,   $EC′ = EC$.", rt=1.6)
    write(st, "$C$ y $C′$ están en el mismo rayo desde $E$ y a la misma distancia: por (CS4),  $C′ = C$.")
    te0 = 0.47

    def collapse(s, u):
        te = te0 + (0.4 - te0) * u
        setF(0.4, te)(0.4, te0)(s, 1.0)
        D, E = onAB(0.4), onAC(te)
        p1, p2 = line_through(FB, (FB[0] + (E[0] - D[0]), FB[1] + (E[1] - D[1])))
        s["F.l1"]["p1"], s["F.l1"]["p2"] = p1, p2
        s["F.l1lab"]["p"] = (75, p1[1] - 32)
        Cp = c_prime(te)
        s["F.Cp"]["p"] = Cp
        s["F.Cplab"]["p"] = (Cp[0] - 46 + 90 * u, Cp[1] + 40 - 80 * u)
        if "F.sEC2" in s:
            s["F.sEC2"]["p1"], s["F.sEC2"]["p2"] = E, Cp
    st.play(Fn(collapse), rt=2.0)
    st.play(FadeOut("F.ACx"), FadeOut("F.sEC2"), rt=0.4)
    write(st, "Así $BC$ está contenida en $l_1$; y como $l_1 ∥ l$, concluimos:")
    write(st, "{c:gold}$l ∥ BC$.   ∎{/c}", rt=0.9)
    st.play(Set("F.BC", color=col("gold"), width=7), Set("F.l1", color=col("gold")), rt=0.6)
    return st


@video("F5", ["PROP"])
def F5(prev):
    outs = [k for k in prev if k.startswith(("F.l1", "F.Cp"))]
    st = begin(prev, "Consecuencias de (∗)", extra_out=outs)
    st.play(Set("F.BC", color=col("blue"), width=5), rt=0.3)
    D, E = onAB(0.4), onAC(0.4)
    write(st, "De  $\\f{DB}{DA} = \\f{EC}{EA}$  salen otras proporciones. Por ejemplo, sumando 1:", rt=1.4)
    write(st, "$\\f{DB + DA}{DA} = \\f{EC + EA}{EA}$,   es decir,   {c:gold}$\\f{AB}{AD} = \\f{AC}{AE}$.{/c}", rt=1.6)
    st.play(hlseg("F.sAB", FA, FB, "orange", width=18), hlseg("F.sAC", FA, FC, "orange", width=18), rt=0.6)
    write(st, "Del mismo modo:   $\\f{AD}{AB} = \\f{AE}{AC}$,   $\\f{BA}{BD} = \\f{CA}{CE}$,   $\\f{BD}{CE} = \\f{AB}{AC}$.", rt=1.8)
    write(st, "{c:gray}De cualquiera de ellas se obtienen todas las demás.{/c}")
    return st


@video("F6", ["T6.2"])
def F6(prev):
    outs = [k for k in prev if k.startswith("F.s")]
    st = begin(prev, "Ejemplo", extra_out=outs)
    t = 3 / 8
    st.play(Fn(setF(t, t)(0.4, 0.4)), rt=0.8)
    D, E = onAB(t), onAC(t)
    write(st, "En la figura $l ∥ BC$, con  $AD = 3$,  $DB = 5$  y  $AE = 4,5$. ¿Cuánto mide $EC$?")
    m1, m2, m3, m4 = lerp(FA, D, .5), lerp(D, FB, .5), lerp(FA, E, .5), lerp(E, FC, .5)
    st.play(FadeIn("F.v1", label("$3$", (m1[0] - 36, m1[1]), size=40, color="orange")),
            FadeIn("F.v2", label("$5$", (m2[0] - 36, m2[1]), size=40, color="magenta")),
            FadeIn("F.v3", label("$4,5$", (m3[0] + 52, m3[1]), size=40, color="orange")),
            FadeIn("F.v4", label("$x$", (m4[0] + 36, m4[1]), size=40, color="magenta")), rt=0.8)
    write(st, "Por el Teorema 6.2:   $\\f{DB}{DA} = \\f{EC}{EA}$,   o sea,   $\\f{5}{3} = \\f{x}{4,5}$.", rt=1.5)
    write(st, "$x = \\f{5 · 4,5}{3} = 7,5$.", rt=1.0)
    st.play(Set("F.v4", color=col("gold")), rt=0.3)
    write(st, "Y al revés: si  $DA = 2$, $DB = 3$, $EA = 4$, $EC = 6$,  como  $\\f{3}{2} = \\f{6}{4}$,  la recta es paralela a $BC$.", rt=1.8)
    return st


def build_all():
    state = dict(PANEL)
    out = []
    for v in VIDEOS:
        st = v["fn"](state)
        out.append((v, st))
        state = st.end_state()
    return out
