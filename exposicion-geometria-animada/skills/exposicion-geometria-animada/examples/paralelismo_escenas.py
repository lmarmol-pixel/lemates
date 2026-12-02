import math
"""Content of the videos for Equipo 3 (Leal, cap. 4: Prop. 4.2 y 4.3)."""
import re
from engine import *

GR = {"al": "α", "be": "β", "ga": "γ", "de": "δ"}
PX, PY = 1100, 92          # panel title baseline
BODY_Y0, BODY_W, BODY_S, BODY_LH = 178, 770, 38, 51

# ================================================================ figures
def figT_geom(phi=-8.0):
    Q = (470.0, 640.0); mang = 75.0
    P = pt_on(Q, mang, 330)
    g = dict(P=P, Q=Q)
    g["l1"] = (pt_on(P, phi + 180, 470), pt_on(P, phi, 440))
    g["l2"] = (pt_on(Q, 180, 380), pt_on(Q, 0, 520))
    g["m"] = (pt_on(Q, mang + 180, 235), pt_on(Q, mang, 560))
    R1, U, L, D = phi % 360, mang, (phi + 180) % 360, mang + 180
    g["ang"] = {"al": (P, R1, U), "be": (P, U, L), "ga": (P, L, D), "de": (P, D, R1),
                "al2": (Q, 0, U), "be2": (Q, U, 180), "ga2": (Q, 180, D), "de2": (Q, D, 360)}
    return g


def mid(a0, a1):
    return a0 + ((a1 - a0) % 360) / 2


def gname(k):
    return "$" + GR[k[:2]] + ("′" if k.endswith("2") else "") + "$"


def figT(phi=-8.0):
    g = figT_geom(phi)
    e = {}
    e["T.l1"] = seg(*g["l1"], width=5)
    e["T.l2"] = seg(*g["l2"], width=5)
    e["T.m"] = seg(*g["m"], width=5)
    e["T.P"] = dot(g["P"]); e["T.Q"] = dot(g["Q"])
    e["T.Plab"] = label("$P$", pt_on(g["P"], 315, 30), size=32)
    e["T.Qlab"] = label("$Q$", pt_on(g["Q"], 315, 30), size=32)
    e["T.l1lab"] = label("$l_1$", (g["l1"][0][0] + 22, g["l1"][0][1] - 34), size=42)
    e["T.l2lab"] = label("$l_2$", (g["l2"][0][0] + 22, g["l2"][0][1] - 34), size=42)
    e["T.mlab"] = label("$m$", (g["m"][1][0] + 34, g["m"][1][1] + 14), size=42)
    for k, (v, a0, a1) in g["ang"].items():
        e["T.a." + k] = arc(v, a0, a1, r=50, width=4)
        e["T.L." + k] = label(gname(k), pt_on(v, mid(a0, a1), 90), size=40, color="blue")
    return e


def morphT(phi0, phi1):
    def fn(s, u):
        new = figT(phi0 + (phi1 - phi0) * u)
        for n, el in new.items():
            if n in s:
                for key in ("p1", "p2", "p", "v", "a0", "a1"):
                    if key in el:
                        s[n][key] = el[key]
    return Fn(fn)


# --- figure for Prop 4.3 (case R on the side of alpha')
U_P, U_Q, U_R = (330.0, 640.0), (690.0, 640.0), (450.0, 190.0)


def figU():
    P, Q, R = U_P, U_Q, U_R
    e = {}
    e["U.l"] = seg((60, 640), (1010, 640), width=5)
    e["U.l1"] = seg(lerp(P, R, -0.5), lerp(P, R, 1.25), width=5)
    e["U.l2"] = seg(lerp(Q, R, -0.5), lerp(Q, R, 1.25), width=5)
    e["U.P"] = dot(P); e["U.Q"] = dot(Q)
    e["U.Plab"] = label("$P$", pt_on(P, 140, 42), size=42)
    e["U.Qlab"] = label("$Q$", pt_on(Q, 45, 42), size=42)
    e["U.llab"] = label("$l$", (995, 605), size=42)
    e["U.l1lab"] = label("$l_1$", (lerp(P, R, -0.5)[0] - 34, lerp(P, R, -0.5)[1] - 6), size=42)
    e["U.l2lab"] = label("$l_2$", (lerp(Q, R, -0.5)[0] + 36, lerp(Q, R, -0.5)[1] - 6), size=42)
    a0 = dir_ang(P, lerp(P, R, -0.5))
    e["U.a.al"] = arc(P, a0, 360, r=50, width=4)
    e["U.L.al"] = label("$α$", pt_on(P, mid(a0, 360), 92), size=42, color="blue")
    b0 = dir_ang(Q, R)
    e["U.a.al2"] = arc(Q, b0, 180, r=50, width=4)
    e["U.L.al2"] = label("$α′$", pt_on(Q, mid(b0, 180), 96), size=42, color="blue")
    return e


V_P, V_Q, V_R = (330.0, 330.0), (690.0, 330.0), (560.0, 830.0)


def figV():
    P, Q, R = V_P, V_Q, V_R
    e = {}
    e["V.l"] = seg((60, 330), (1010, 330), width=5)
    e["V.l1"] = seg(lerp(P, R, -0.55), lerp(P, R, 1.2), width=5)
    e["V.l2"] = seg(lerp(Q, R, -0.55), lerp(Q, R, 1.2), width=5)
    e["V.tri"] = poly([P, Q, R], color="fill")
    e["V.P"] = dot(P); e["V.Q"] = dot(Q); e["V.R"] = dot(R)
    e["V.Plab"] = label("$P$", pt_on(P, 150, 44), size=42)
    e["V.Qlab"] = label("$Q$", pt_on(Q, 35, 44), size=42)
    e["V.Rlab"] = label("$R$", (R[0] - 48, R[1] - 6), size=42)
    e["V.llab"] = label("$l$", (995, 295), size=42)
    e["V.l1lab"] = label("$l_1$", (lerp(P, R, -0.55)[0] - 36, lerp(P, R, -0.55)[1] + 10), size=42)
    e["V.l2lab"] = label("$l_2$", (lerp(Q, R, -0.55)[0] + 38, lerp(Q, R, -0.55)[1] + 10), size=42)
    a0 = dir_ang(P, R)
    e["V.a.al"] = arc(P, a0, 360, r=50, width=4, color="magenta")
    e["V.L.al"] = label("$α$", pt_on(P, mid(a0, 360), 90), size=42, color="magenta")
    b0 = dir_ang(Q, lerp(Q, R, -0.55))
    e["V.a.al2"] = arc(Q, b0, 180, r=50, width=4, color="orange", fill="ofill", fill_alpha=1)
    e["V.L.al2"] = label("$α′$", pt_on(Q, mid(b0, 180), 94), size=42, color="orange")
    return e


# --- figure for example 2 (construction)
E_P, E_Q = (600.0, 300.0), (430.0, 700.0)


def figE():
    P, Q = E_P, E_Q
    tq = dir_ang(Q, P)
    e = {}
    e["E.l2"] = seg((60, 700), (1010, 700), width=5)
    e["E.l2lab"] = label("$l_2$", (985, 668), size=42)
    e["E.P"] = dot(P)
    e["E.Plab"] = label("$P$", (P[0] - 40, P[1] - 30), size=42)
    e["E.t"] = seg(pt_on(Q, tq + 180, 170), pt_on(P, tq, 230), width=5)
    e["E.tlab"] = label("$t$", (pt_on(P, tq, 230)[0] + 30, pt_on(P, tq, 230)[1] + 12), size=42)
    e["E.Q"] = dot(Q)
    e["E.Qlab"] = label("$Q$", (Q[0] + 40, Q[1] + 36), size=42)
    e["E.a.al2"] = arc(Q, 0, tq, r=56, width=4, color="orange", fill="ofill", fill_alpha=1)
    e["E.L.al2"] = label("$α′$", pt_on(Q, tq / 2, 100), size=42, color="orange")
    return e


# ================================================================ helpers
def plain(markup):
    s = markup.replace("**", "").replace("$", "")
    s = re.sub(r"\{/?c(:[a-z]+)?\}", "", s)
    s = s.replace("_1", "₁").replace("_2", "₂")
    return s


def begin(prev, title, extra_out=()):
    st = Step(prev)
    st.cursor = BODY_Y0
    st.texts = []
    outs = [FadeOut(k) for k in prev if k.startswith("b:")]
    outs += [FadeOut(k) for k in extra_out if k in prev]
    # reset highlights
    for k, e in prev.items():
        if e["k"] == "arc" and (e["fill_alpha"] > 0 or tuple(e["color"]) != tuple(e["base"])):
            outs.append(Set(k, color=e["base"], fill_alpha=0.0))
        if e["k"] == "text" and k.split(".")[1:2] == ["L"] and tuple(e["color"]) != tuple(e["base"]):
            outs.append(Set(k, color=e["base"]))
    tnew = "title:" + title
    if tnew not in prev:
        outs += [FadeOut(k) for k in prev if k.startswith("title:")]
    if outs:
        st.play(*outs, rt=0.45)
    if tnew not in prev:
        st.play(Create(tnew, label("**" + title + "**", (PX, PY), size=46, color="gold", anchor="l")), rt=0.9)
    return st


def write(st, para, *extra, rt=None, color="ink"):
    name = f"b:{len(st.anims)}:{st.cursor:.0f}"
    e = label(para, (PX, st.cursor), size=BODY_S, color=color, anchor="l", width=BODY_W, lh=BODY_LH)
    _, yend = layout(para, PX, st.cursor, BODY_S, width=BODY_W, lh=BODY_LH)
    if rt is None:
        rt = max(0.8, min(2.8, len(plain(para)) / 42))
    st.play(Create(name, e), *extra, rt=rt)
    st.cursor = yend + 20
    st.texts.append(plain(para))
    return name


def hl(prefix, keys, color):
    fill = {"orange": "ofill", "magenta": "mfill", "blue": "fill"}[color]
    out = []
    for k in keys:
        out.append(Set(f"{prefix}.a.{k}", color=col(color), fill=col(fill), fill_alpha=1.0))
        out.append(Set(f"{prefix}.L.{k}", color=col(color)))
    return out


def unhl(prefix, keys):
    out = []
    for k in keys:
        out.append(Set(f"{prefix}.a.{k}", color=col("blue"), fill_alpha=0.0))
        out.append(Set(f"{prefix}.L.{k}", color=col("blue")))
    return out


def create_all(elems, order=None, rt=1.0):
    return [Create(n, e) if e["k"] in ("seg", "arc", "dot") else FadeIn(n, e) for n, e in elems.items()]


PANEL = {
    "div": seg((1068, 40), (1068, 1040), color="div", width=3, z=0),
    "rule": seg((PX, 118), (1870, 118), color="rule", width=2, z=0),
}

# ================================================================ videos
VIDEOS = []  # list of dict(id, step, refs)


def video(vid, refs):
    def deco(f):
        VIDEOS.append(dict(id=vid, fn=f, refs=refs))
        return f
    return deco


@video("A1", ["D4.2"])
def A1(prev):
    st = begin(prev, "Definición 4.2 (Recta transversal)")
    T = figT()
    write(st, "Sean $l_1$ y $l_2$ dos rectas.")
    st.play(Create("T.l1", T["T.l1"]), Create("T.l2", T["T.l2"]), rt=1.2)
    st.play(FadeIn("T.l1lab", T["T.l1lab"]), FadeIn("T.l2lab", T["T.l2lab"]), rt=0.5)
    write(st, "Una recta $m$ es **transversal** a $l_1$ y $l_2$ si es distinta de cada una de ellas y las corta a ambas en dos puntos distintos, $P$ y $Q$.")
    st.play(Create("T.m", T["T.m"]), rt=1.1)
    st.play(FadeIn("T.mlab", T["T.mlab"]), Create("T.P", T["T.P"]), Create("T.Q", T["T.Q"]), rt=0.5)
    st.play(FadeIn("T.Plab", T["T.Plab"]), FadeIn("T.Qlab", T["T.Qlab"]), rt=0.5)
    write(st, "Decimos también que $l_1$ y $l_2$ están cortadas por una **secante** $m$ en $P$ y $Q$.")
    return st


@video("A2", ["P2.8"])
def A2(prev):
    st = begin(prev, "Los ocho ángulos")
    T = figT()
    write(st, "La transversal determina **ocho ángulos**: cuatro en $P$ y cuatro en $Q$.")
    keysP = ["al", "be", "ga", "de"]; keysQ = ["al2", "be2", "ga2", "de2"]
    st.play(*[Create("T.a." + k, T["T.a." + k]) for k in keysP], rt=0.5, lag=0.25)
    st.play(*[FadeIn("T.L." + k, T["T.L." + k]) for k in keysP], rt=0.4, lag=0.15)
    st.play(*[Create("T.a." + k, T["T.a." + k]) for k in keysQ], rt=0.5, lag=0.25)
    st.play(*[FadeIn("T.L." + k, T["T.L." + k]) for k in keysQ], rt=0.4, lag=0.15)
    write(st, "Forman cuatro pares de ángulos **opuestos por el vértice**, que por tanto son congruentes:")
    write(st, "$∠α ≅ ∠γ$,  $∠β ≅ ∠δ$,", *hl("T", ["al", "ga"], "orange"), *hl("T", ["be", "de"], "magenta"))
    write(st, "$∠α′ ≅ ∠γ′$,  $∠β′ ≅ ∠δ′$.", *hl("T", ["al2", "ga2"], "orange"), *hl("T", ["be2", "de2"], "magenta"))
    return st


@video("A3", ["D4.3"])
def A3(prev):
    st = begin(prev, "Definición 4.3")
    write(st, "**Ángulos internos:** los cuatro que contienen a la vez los dos puntos de corte:  $∠γ$, $∠δ$, $∠β′$, $∠α′$.")
    st.play(*hl("T", ["ga", "de", "be2", "al2"], "orange"), rt=0.8)
    write(st, "**Ángulos externos:** los otros cuatro:  $∠α$, $∠β$, $∠γ′$, $∠δ′$.")
    st.play(*hl("T", ["al", "be", "ga2", "de2"], "magenta"), rt=0.8)
    write(st, "{c:gray}Los internos quedan «entre» $l_1$ y $l_2$; los externos, «fuera».{/c}")
    return st


PAIRS = [
    ("Internos alternos", [("ga", "al2"), ("de", "be2")]),
    ("Internos a un mismo lado", [("ga", "be2"), ("de", "al2")]),
    ("Externos alternos", [("al", "ga2"), ("be", "de2")]),
    ("Externos a un mismo lado", [("al", "de2"), ("be", "ga2")]),
    ("Correspondientes", [("al", "al2"), ("be", "be2"), ("ga", "ga2"), ("de", "de2")]),
]


def pair_txt(p):
    return f"$(∠{GR[p[0][:2]]}{'′' if p[0].endswith('2') else ''}, ∠{GR[p[1][:2]]}′)$"


@video("A4", ["D4.4-8"])
def A4(prev):
    st = begin(prev, "Pares distinguidos (Def. 4.4–4.8)")
    prevkeys = []
    for name, pairs in PAIRS:
        txt = f"**{name}:** " + ", ".join(pair_txt(p) for p in pairs) + "."
        anims = unhl("T", prevkeys)
        cols = ["orange", "magenta", "orange", "magenta"]
        for p, c in zip(pairs, cols):
            anims += hl("T", list(p), c)
        write(st, txt, *anims, rt=1.5)
        st.wait(1.0)
        prevkeys = [k for p in pairs for k in p]
    return st


# ---------------------------------------------------------------- Prop 4.2
@video("B1", ["D2.6"])
def B1(prev):
    st = begin(prev, "Proposición 4.2")
    write(st, "Sea $m$ transversal a $l_1$ y $l_2$ en $P$ y $Q$. Basta con fijarnos en dos números:")
    write(st, "{c:orange}$x = m∠γ${/c}    y    {c:magenta}$x′ = m∠α′$.{/c}",
          *hl("T", ["ga"], "orange"), *hl("T", ["al2"], "magenta"), rt=1.2)
    write(st, "{c:gray}No suponemos que $l_1$ y $l_2$ sean paralelas: $x$ y $x′$ pueden ser distintos.{/c}")
    return st


TAB = dict(a1=(60, 955), b1=(470, 955), a2=(60, 1018), b2=(470, 1018))


@video("B2", ["P2.8", "D2.6"])
def B2(prev):
    st = begin(prev, "Proposición 4.2")
    write(st, "Por la Proposición 2.8, $∠α ≅ ∠γ$ y $∠γ′ ≅ ∠α′$ (opuestos por el vértice), de modo que:",
          *hl("T", ["ga", "al"], "orange"), *hl("T", ["al2", "ga2"], "magenta"))
    write(st, "{c:orange}$m∠α = m∠γ = x${/c},   {c:magenta}$m∠γ′ = m∠α′ = x′$.{/c}", rt=1.2)
    st.play(FadeIn("tab:a1", label("$m∠α = m∠γ = x$", TAB["a1"], size=36, anchor="l", color="orange")),
            FadeIn("tab:a2", label("$m∠α′ = m∠γ′ = x′$", TAB["a2"], size=36, anchor="l", color="magenta")), rt=0.7)
    return st


@video("B3", ["P5d", "D2.12"])
def B3(prev):
    st = begin(prev, "Proposición 4.2")
    write(st, "Por el Postulado 5(d), $∠β$ y $∠δ$ forman par lineal con $∠γ$; y $∠β′$ y $∠δ′$, con $∠α′$. Luego:",
          *hl("T", ["be", "de"], "orange"), *hl("T", ["be2", "de2"], "magenta"))
    write(st, "{c:orange}$m∠β = m∠δ = 180 − x$,{/c}", rt=1.0)
    write(st, "{c:magenta}$m∠β′ = m∠δ′ = 180 − x′$.{/c}", rt=1.0)
    st.play(FadeIn("tab:b1", label("$m∠β = m∠δ = 180 − x$", TAB["b1"], size=36, anchor="l", color="orange")),
            FadeIn("tab:b2", label("$m∠β′ = m∠δ′ = 180 − x′$", TAB["b2"], size=36, anchor="l", color="magenta")), rt=0.7)
    write(st, "Las ocho medidas dependen sólo de $x$ y de $x′$.")
    write(st, "**Idea de la prueba:** cada afirmación, de (a) a (j), equivale a la igualdad  $x = x′$.")
    return st


def cat_video(vid, refs, head, l1, l2, close, pairs):
    @video(vid, refs)
    def f(prev):
        st = begin(prev, "Proposición 4.2")
        write(st, head)
        a = []
        for p in pairs[0]:
            a += hl("T", list(p), "orange")
        write(st, "{c:orange}" + l1 + "{/c}", *a, rt=1.8)
        st.wait(0.4)
        a = []
        for p in pairs[1]:
            a += hl("T", list(p), "magenta")
        write(st, "{c:magenta}" + l2 + "{/c}", *a, rt=2.2)
        st.wait(0.4)
        write(st, close)
        return st
    return f


cat_video("B4", ["D4.4", "D2.6"], "**(a), (b) Internos alternos:**  $(∠γ, ∠α′)$ y $(∠δ, ∠β′)$.",
          "$∠γ ≅ ∠α′$ $⟺ x = x′$.",
          "$∠δ ≅ ∠β′$ $⟺ 180 − x = 180 − x′$ $⟺ x = x′$.",
          "Así, «un par» (a) o «los dos pares» (b) son congruentes  $⟺ x = x′$.",
          [[("ga", "al2")], [("de", "be2")]])
cat_video("B5", ["D4.5", "D2.12"], "**(c), (d) Internos a un mismo lado:**  $(∠γ, ∠β′)$ y $(∠δ, ∠α′)$.",
          "$m∠γ + m∠β′ = 180$ $⟺ x + (180 − x′) = 180$ $⟺ x = x′$.",
          "$m∠δ + m∠α′ = 180$ $⟺ (180 − x) + x′ = 180$ $⟺ x = x′$.",
          "Luego (c) y (d) también equivalen a  $x = x′$.",
          [[("ga", "be2")], [("de", "al2")]])
cat_video("B6", ["D4.6", "D2.6"], "**(e), (f) Externos alternos:**  $(∠α, ∠γ′)$ y $(∠β, ∠δ′)$.",
          "$∠α ≅ ∠γ′$ $⟺ x = x′$.",
          "$∠β ≅ ∠δ′$ $⟺ 180 − x = 180 − x′$ $⟺ x = x′$.",
          "Luego (e) y (f) equivalen a  $x = x′$.",
          [[("al", "ga2")], [("be", "de2")]])
cat_video("B7", ["D4.7", "D2.12"], "**(g), (h) Externos a un mismo lado:**  $(∠α, ∠δ′)$ y $(∠β, ∠γ′)$.",
          "$m∠α + m∠δ′ = 180$ $⟺ x + (180 − x′) = 180$ $⟺ x = x′$.",
          "$m∠β + m∠γ′ = 180$ $⟺ (180 − x) + x′ = 180$ $⟺ x = x′$.",
          "Luego (g) y (h) equivalen a  $x = x′$.",
          [[("al", "de2")], [("be", "ga2")]])
cat_video("B8", ["D4.8", "D2.6"], "**(i), (j) Correspondientes:**  $(∠α, ∠α′)$, $(∠β, ∠β′)$, $(∠γ, ∠γ′)$, $(∠δ, ∠δ′)$.",
          "$∠α ≅ ∠α′$ $⟺ x = x′$;   $∠γ ≅ ∠γ′$ $⟺ x = x′$.",
          "$∠β ≅ ∠β′$ $⟺ 180 − x = 180 − x′$ $⟺ x = x′$;  igual para $∠δ$ y $∠δ′$.",
          "Un par (i) o los cuatro pares (j):  $⟺ x = x′$.",
          [[("al", "al2"), ("ga", "ga2")], [("be", "be2"), ("de", "de2")]])


@video("B9", [])
def B9(prev):
    st = begin(prev, "Proposición 4.2")
    write(st, "Cada una de las afirmaciones (a)–(j), sea sobre **un** par o sobre **todos** los pares de su tipo, equivale a la misma igualdad")
    write(st, "{c:gold}**$x = x′$.**{/c}", rt=0.8)
    st.play(FadeIn("tab:box", rect((40, 905), (950, 1050), color="gold", width=3)), rt=0.8)
    write(st, "Por tanto, las diez afirmaciones son equivalentes entre sí.  ∎")
    write(st, "{c:gray}(El libro deja esta prueba al lector; esta es una manera de hacerla.){/c}")
    return st


# ---------------------------------------------------------------- Prop 4.3
@video("C1", ["D4.2", "D4.4"])
def C1(prev):
    outs = [k for k in prev if k.startswith(("T.", "tab:"))]
    st = begin(prev, "Proposición 4.3", extra_out=outs)
    U = figU()
    P, Q, R = U_P, U_Q, U_R
    l1 = dict(U["U.l1"]); l1["p2"] = lerp(P, R, 0.49)
    l2 = dict(U["U.l2"]); l2["p2"] = lerp(Q, R, 0.49)
    write(st, "Sea $l$ una transversal a $l_1$ y $l_2$ en $P$ y $Q$.")
    st.play(Create("U.l", U["U.l"]), rt=0.9)
    st.play(Create("U.l1", l1), Create("U.l2", l2), rt=1.0)
    st.play(Create("U.P", U["U.P"]), Create("U.Q", U["U.Q"]),
            *[FadeIn(k, U[k]) for k in ("U.Plab", "U.Qlab", "U.llab", "U.l1lab", "U.l2lab")], rt=0.6)
    write(st, "Supongamos que un par de ángulos **internos alternos** son congruentes:")
    st.play(Create("U.a.al", U["U.a.al"]), Create("U.a.al2", U["U.a.al2"]), rt=0.7)
    st.play(FadeIn("U.L.al", U["U.L.al"]), FadeIn("U.L.al2", U["U.L.al2"]), rt=0.4)
    write(st, "$∠α ≅ ∠α′$.", *hl("U", ["al", "al2"], "orange"), rt=0.9)
    write(st, "Queremos probar que  $l_1 ∥ l_2$.")
    return st


@video("C2", ["D4.1"])
def C2(prev):
    st = begin(prev, "Proposición 4.3")
    U = figU()
    write(st, "Lo haremos **por reducción al absurdo**.")
    write(st, "Supongamos que $l_1$ y $l_2$ **no** son paralelas. Entonces se cortan en un punto $R$.")
    st.play(Set("U.l1", p2=U["U.l1"]["p2"]), Set("U.l2", p2=U["U.l2"]["p2"]), rt=1.3)
    st.play(Create("U.R", dot(U_R)), FadeIn("U.Rlab", label("$R$", (U_R[0] + 46, U_R[1] + 4), size=42)), rt=0.5)
    st.play(FadeIn("U.tri", poly([U_P, U_Q, U_R], color="fill")), rt=0.8)
    write(st, "Así obtenemos el triángulo  $△PQR$.")
    return st


@video("C3", ["D3.5", "D3.6"])
def C3(prev):
    st = begin(prev, "Proposición 4.3")
    a0 = dir_ang(U_P, U_R)
    write(st, "$∠α$ forma un par lineal con $∠RPQ$: es un **ángulo externo** de $△PQR$ en $P$.",
          *hl("U", ["al"], "orange"))
    st.play(Create("U.a.int", arc(U_P, 0, a0, r=38, width=3, color="gray")), rt=0.8)
    write(st, "$∠α′ = ∠PQR$ es un ángulo del triángulo con otro vértice: es **interno no contiguo** a $∠α$.",
          *hl("U", ["al2"], "magenta"))
    return st


@video("C4", ["T3.3", "D2.15"])
def C4(prev):
    st = begin(prev, "Proposición 4.3")
    write(st, "Por el **Teorema del ángulo externo** (3.3), $∠α$ es más grande que $∠α′$:",
          *hl("U", ["al"], "orange"), *hl("U", ["al2"], "magenta"))
    write(st, "$m∠α > m∠α′$.", rt=0.8)
    st.play(FadeIn("ann", label("$m∠α > m∠α′$", (80, 990), size=50, color="magenta", anchor="l")), rt=0.7)
    write(st, "Pero esto **contradice** la hipótesis  $∠α ≅ ∠α′$,  es decir,  $m∠α = m∠α′$.")
    return st


@video("C5", ["T3.3", "D3.5"])
def C5(prev):
    outs = [k for k in prev if k.startswith("U.") or k == "ann"]
    st = begin(prev, "Proposición 4.3", extra_out=outs)
    write(st, "¿Y si $R$ quedara del otro lado de $l$, del lado de $∠α$?")
    V = figV()
    st.play(*[FadeIn(k, e) for k, e in V.items()], rt=1.0)
    write(st, "Entonces $∠α′$ es el **ángulo externo** de $△PQR$ en $Q$, y $∠α = ∠QPR$ es interno no contiguo.")
    write(st, "Por el mismo teorema, $m∠α′ > m∠α$: de nuevo una contradicción.")
    st.play(FadeIn("ann", label("$m∠α′ > m∠α$", (80, 990), size=50, color="orange", anchor="l")), rt=0.7)
    return st


@video("C6", ["D4.1", "D2.6"])
def C6(prev):
    outs = [k for k in prev if k.startswith("V.") or k == "ann"]
    st = begin(prev, "Proposición 4.3", extra_out=outs)
    U = figU()
    keep = {k: e for k, e in U.items()}
    write(st, "En los dos casos llegamos a una contradicción. Así, $l_1$ y $l_2$ **no se cortan**:")
    st.play(*[FadeIn(k, e) for k, e in keep.items()], rt=0.8)
    st.play(*hl("U", ["al", "al2"], "orange"), rt=0.5)
    P, Q, R = U_P, U_Q, U_R
    th0 = dir_ang(Q, R); th1 = dir_ang(P, R)
    L1 = 1.25 * ((R[0] - Q[0]) ** 2 + (R[1] - Q[1]) ** 2) ** 0.5
    L2 = (Q[1] - 77.5) / math.sin(math.radians(th1))
    L0 = 0.5 * ((R[0] - Q[0]) ** 2 + (R[1] - Q[1]) ** 2) ** 0.5

    def rot(s, u):
        th = th0 + (th1 - th0) * u
        s["U.l2"]["p1"] = pt_on(Q, th + 180, L0)
        s["U.l2"]["p2"] = pt_on(Q, th, L1 + (L2 - L1) * u)
        s["U.a.al2"]["a0"] = th
        s["U.L.al2"]["p"] = pt_on(Q, mid(th, 180), 96)
        s["U.l2lab"]["p"] = (pt_on(Q, th + 180, L0)[0] + 36, pt_on(Q, th + 180, L0)[1] - 6)
    st.play(Fn(rot), rt=2.0)
    c1 = pt_on(P, th1, 330); c2 = pt_on(Q, th1, 330)
    st.play(FadeIn("U.ch1", chevron(c1, th1)), FadeIn("U.ch2", chevron(c2, th1)), rt=0.5)
    write(st, "$l_1 ∥ l_2$.   ∎", rt=0.8)
    st.play(FadeIn("ann", label("$l_1 ∥ l_2$", (80, 990), size=50, color="gold", anchor="l")), rt=0.6)
    write(st, "{c:gray}Con $∠α ≅ ∠α′$, las rectas quedan paralelas.{/c}")
    return st


# ---------------------------------------------------------------- Obs 4.1 + examples
@video("D1", ["P4.2", "P4.3"])
def D1(prev):
    outs = [k for k in prev if k.startswith("U.") or k == "ann"]
    st = begin(prev, "Observación 4.1", extra_out=outs)
    T = figT()
    st.play(*[FadeIn(k, e) for k, e in T.items()], rt=0.9)
    write(st, "Por la Prop. 4.2, cada condición equivale a (a); y por la Prop. 4.3, implica  $l_1 ∥ l_2$:")
    items = [("(a) un par de internos a un mismo lado, suplementarios;", ("ga", "be2")),
             ("(b) un par de externos alternos, congruentes;", ("al", "ga2")),
             ("(c) un par de externos a un mismo lado, suplementarios;", ("al", "de2")),
             ("(d) un par de correspondientes, congruentes.", ("al", "al2"))]
    prevk = []
    for txt, p in items:
        write(st, txt, *unhl("T", prevk), *hl("T", list(p), "orange"), rt=1.3)
        st.wait(0.5)
        prevk = list(p)
    st.play(*unhl("T", prevk), rt=0.4)
    write(st, "{c:gray}Si se cumple alguna, las rectas resultan paralelas:{/c}")
    st.play(morphT(-8.0, 0.0), rt=2.0)
    g = figT_geom(0.0)
    st.play(FadeIn("T.ch1", chevron((860, g["P"][1]), 0)), FadeIn("T.ch2", chevron((860, g["Q"][1]), 0)), rt=0.5)
    return st


@video("D2", ["D4.5", "D2.12", "O4.1a"])
def D2(prev):
    st = begin(prev, "Ejemplo 1")
    g = figT_geom(0.0)
    write(st, "Supongamos que  $m∠γ = 75$  y  $m∠β′ = 105$.",
          *hl("T", ["ga"], "orange"), *hl("T", ["be2"], "magenta"))
    P, Q = g["P"], g["Q"]
    st.play(FadeIn("T.v1", label("$75°$", pt_on(P, 217.5, 150), size=38, color="orange")),
            FadeIn("T.v2", label("$105°$", pt_on(Q, 127.5, 155), size=38, color="magenta")), rt=0.6)
    write(st, "$∠γ$ y $∠β′$ son **internos a un mismo lado**, y  $75 + 105 = 180$:  son suplementarios.")
    write(st, "Por la Observación 4.1(a),  $l_1 ∥ l_2$.")
    st.play(Set("T.ch1", color=col("gold")), Set("T.ch2", color=col("gold")), rt=0.6)
    write(st, "{c:gray}(Equivalentemente: el alterno de $∠β′$ es $∠δ$, con $m∠δ = 180 − 75 = 105$, y se aplica la Prop. 4.3.){/c}")
    return st


@video("D3", ["P5b", "P4.3"])
def D3(prev):
    outs = [k for k in prev if k.startswith("T.")]
    st = begin(prev, "Ejemplo 2: construir una paralela", extra_out=outs)
    E = figE()
    P, Q = E_P, E_Q
    tq = dir_ang(Q, P)
    write(st, "Dados una recta $l_2$ y un punto $P$ fuera de ella.")
    st.play(Create("E.l2", E["E.l2"]), FadeIn("E.l2lab", E["E.l2lab"]), rt=1.0)
    st.play(Create("E.P", E["E.P"]), FadeIn("E.Plab", E["E.Plab"]), rt=0.5)
    write(st, "Trazamos por $P$ una recta $t$ que corte a $l_2$ en $Q$. Sea $∠α′$ el ángulo que forma con $l_2$.")
    st.play(Create("E.t", E["E.t"]), rt=1.0)
    st.play(Create("E.Q", E["E.Q"]), FadeIn("E.Qlab", E["E.Qlab"]), FadeIn("E.tlab", E["E.tlab"]), rt=0.5)
    st.play(Create("E.a.al2", E["E.a.al2"]), FadeIn("E.L.al2", E["E.L.al2"]), rt=0.8)
    write(st, "Por el Postulado 5(b), construimos en $P$, del otro lado de $t$, un rayo con  $∠α ≅ ∠α′$.")
    pq = dir_ang(P, Q)
    ray = seg(P, pt_on(P, pq, 380), width=5, color="orange")
    st.play(Create("E.ray", ray), rt=0.6)
    st.play(FadeIn("E.a.al", arc(P, pq, pq, r=56, width=4, color="orange", fill="ofill", fill_alpha=1)),
            FadeIn("E.L.al", label("$α$", pt_on(P, pq - 33.5, 100), size=42, color="orange")), rt=0.3)

    def sweep(s, u):
        a = pq - (pq - 180) * u
        s["E.ray"]["p2"] = pt_on(P, a, 380)
        s["E.a.al"]["a0"] = a
        s["E.L.al"]["p"] = pt_on(P, mid(a, pq), 100)
    st.play(Fn(sweep), rt=1.8)
    write(st, "Sea $l_1$ la recta de ese rayo. $∠α$ y $∠α′$ son internos alternos congruentes; por la Prop. 4.3,  $l_1 ∥ l_2$.")
    st.play(Create("E.l1", seg((60, 300), (1010, 300), width=5)), rt=1.0)
    st.play(FadeOut("E.ray"), FadeIn("E.l1lab", label("$l_1$", (85, 268), size=42)), rt=0.5)
    st.play(FadeIn("E.ch1", chevron((860, 300), 0, color="gold")), FadeIn("E.ch2", chevron((860, 700), 0, color="gold")), rt=0.5)
    return st


def build_all():
    state = dict(PANEL)
    out = []
    for v in VIDEOS:
        st = v["fn"](state)
        out.append((v, st))
        state = st.end_state()
    return out
