"""Utilidades comunes para escribir los guiones de video (archivos de escenas).

Un archivo de escenas importa esto con:

    from scene_helpers import *

y define videos con el decorador @video(id, refs). Ver templates/escenas_plantilla.py
y reference/api.md.
"""
import math, re
from engine import *

# Panel de texto (derecha)
PX, PY = 1100, 92                       # línea base del título del panel
BODY_Y0, BODY_W, BODY_S, BODY_LH = 178, 770, 38, 51

PANEL = {
    "div": seg((1068, 40), (1068, 1040), color="div", width=3, z=0),
    "rule": seg((PX, 118), (1870, 118), color="rule", width=2, z=0),
}

VIDEOS = []


def video(vid, refs=()):
    """Registra una función `f(prev_state) -> Step` como video.
    `refs`: claves de recordatorios (definidas en el archivo de la presentación)
    que irán en la banda al pie de esa diapositiva (máximo 3)."""
    def deco(f):
        VIDEOS.append(dict(id=vid, fn=f, refs=list(refs)))
        return f
    return deco


def mid(a0, a1):
    """Ángulo bisector (en grados) del arco que va de a0 a a1 en sentido antihorario."""
    return a0 + ((a1 - a0) % 360) / 2


def plain(markup):
    """Texto sin marcas, para las notas del orador."""
    s = markup.replace("**", "").replace("$", "")
    s = re.sub(r"\{/?c(:[a-z]+)?\}", "", s)
    s = re.sub(r"\\f\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s)
    s = s.replace("_1", "₁").replace("_2", "₂").replace("_3", "₃").replace("_a", "ₐ").replace("_", "")
    return s


def begin(prev, title, extra_out=()):
    """Comienza un video: borra el texto del panel, quita resaltados, cambia el
    título si es otro y desvanece los elementos listados en `extra_out`."""
    st = Step(prev)
    st.cursor = BODY_Y0
    st.texts = []
    outs = [FadeOut(k) for k in prev if k.startswith("b:")]
    outs += [FadeOut(k) for k in extra_out if k in prev]
    for k, e in prev.items():
        if k in extra_out:
            continue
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
    """Escribe un párrafo en el panel (letra por letra). `extra`: animaciones
    simultáneas (por ejemplo resaltar ángulos mientras se escribe)."""
    name = f"b:{len(st.anims)}:{st.cursor:.0f}"
    e = label(para, (PX, st.cursor), size=BODY_S, color=color, anchor="l", width=BODY_W, lh=BODY_LH)
    _, yend = layout(para, PX, st.cursor, BODY_S, width=BODY_W, lh=BODY_LH)
    if yend > 1060:
        sys.stderr.write(f"AVISO: el panel se desborda (y={yend:.0f}). Divide el texto en otro video.\n")
    if rt is None:
        rt = max(0.8, min(2.8, len(plain(para)) / 42))
    st.play(Create(name, e), *extra, rt=rt)
    st.cursor = yend + 20
    st.texts.append(plain(para))
    return name


def hl(prefix, keys, color):
    """Resalta ángulos `{prefix}.a.{k}` y sus etiquetas `{prefix}.L.{k}`."""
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


def hlseg(name, p, q, color, width=14):
    """Banda translúcida sobre un segmento (para señalar longitudes)."""
    return Create(name, seg(p, q, color=color, width=width, alpha=0.38, z=2))


def appear(elems, keys=None):
    """Animaciones para que aparezcan elementos: trazos se dibujan, el resto se desvanece."""
    keys = keys or list(elems)
    return [Create(k, elems[k]) if elems[k]["k"] in ("seg", "arc", "dot") else FadeIn(k, elems[k]) for k in keys]


def build_all():
    state = dict(PANEL)
    out = []
    for v in VIDEOS:
        st = v["fn"](state)
        out.append((v, st))
        state = st.end_state()
    return out
