"""Plantilla de escenas. Copiar a la carpeta de trabajo y reemplazar el contenido.

Probar:   python <skill>/scripts/render.py escenas.py TRABAJO preview
Render:   python <skill>/scripts/render.py escenas.py TRABAJO render
"""
from scene_helpers import *

# ------------------------------------------------------------------ figura
# Una función que devuelve todos los elementos de la figura con nombres
# estables. Así cada video puede crear, resaltar o mover partes de ella.
A, B, C = (480.0, 160.0), (160.0, 800.0), (880.0, 800.0)


def figura():
    e = {}
    e["F.tri"] = poly([A, B, C], color="fill")
    e["F.AB"] = seg(A, B); e["F.BC"] = seg(B, C); e["F.CA"] = seg(C, A)
    for n, p, off in (("A", A, (0, -42)), ("B", B, (-38, 28)), ("C", C, (38, 28))):
        e[f"F.{n}"] = dot(p)
        e[f"F.{n}lab"] = label(f"${n}$", (p[0] + off[0], p[1] + off[1]), size=44)
    # ángulos interiores: arco de la dirección de un lado a la del otro (antihorario)
    for n, v, p, q in (("A", A, B, C), ("B", B, C, A), ("C", C, A, B)):
        a0, a1 = dir_ang(v, p), dir_ang(v, q)
        if (a1 - a0) % 360 > 180:
            a0, a1 = a1, a0
        e[f"F.a.{n}"] = arc(v, a0, a1, r=50)
        e[f"F.L.{n}"] = label(f"$∠{n}$", pt_on(v, mid(a0, a1), 95), size=38, color="blue")
    return e


# ------------------------------------------------------------------ videos
@video("V1", ["D1"])
def V1(prev):
    st = begin(prev, "Definición de ejemplo")
    F = figura()
    write(st, "Sea $△ABC$ un triángulo.")
    st.play(FadeIn("F.tri", F["F.tri"]), *appear(F, ["F.AB", "F.BC", "F.CA"]), rt=1.2)
    st.play(*appear(F, ["F.A", "F.B", "F.C", "F.Alab", "F.Blab", "F.Clab"]), rt=0.6)
    write(st, "Sus ángulos interiores son $∠A$, $∠B$ y $∠C$.")
    st.play(*appear(F, ["F.a.A", "F.a.B", "F.a.C"]), rt=0.6, lag=0.2)
    st.play(*appear(F, ["F.L.A", "F.L.B", "F.L.C"]), rt=0.4)
    return st


@video("V2", ["D1"])
def V2(prev):
    st = begin(prev, "Definición de ejemplo")        # mismo título: se conserva
    write(st, "Resaltamos $∠A$ en naranja y $∠B$ en magenta,", *hl("F", ["A"], "orange"), *hl("F", ["B"], "magenta"))
    write(st, "y escribimos una fracción:  $\\f{AB}{BC}$.", rt=1.0)
    st.play(hlseg("F.sAB", A, B, "orange"), rt=0.6)
    return st
