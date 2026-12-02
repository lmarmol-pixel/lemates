"""Motor de animación con el estilo de las exposiciones (1920x1080, fondo
blanco, figura a la izquierda, panel de texto a la derecha).

Cada video es un `Step`: parte del estado final del video anterior, se le
agregan animaciones con `play()` y se renderiza a MP4 con ffmpeg.
Ver reference/api.md."""
import copy, glob, math, os, subprocess, sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(os.path.dirname(HERE), "assets", "fonts")
W, H, FPS = 1920, 1080, 30


def _find_font(names):
    """Busca la primera fuente disponible entre `names` en las carpetas
    habituales de Windows, macOS y Linux."""
    dirs = [os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts"),
            os.path.expanduser("~/AppData/Local/Microsoft/Windows/Fonts"),
            "/Library/Fonts", "/System/Library/Fonts", "/System/Library/Fonts/Supplemental",
            os.path.expanduser("~/Library/Fonts"), "/usr/share/fonts", os.path.expanduser("~/.fonts")]
    for n in names:
        for d in dirs:
            hits = glob.glob(os.path.join(d, "**", n), recursive=True) if d.startswith("/usr") or d.endswith(".fonts") else glob.glob(os.path.join(d, n))
            if hits:
                return hits[0]
    return None


def hexc(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


C = {
    "ink": hexc("111111"), "blue": hexc("0F65C7"), "fill": hexc("E7EFF8"),
    "gold": hexc("9C5B00"), "rule": hexc("B4B4B4"), "div": hexc("CFCFCF"),
    "orange": hexc("E2631B"), "magenta": hexc("C2185B"), "gray": hexc("8A8F96"),
    "green": hexc("2E7D32"), "lgray": hexc("9AA0A6"), "white": (1, 1, 1),
    "ofill": hexc("FBE3D3"), "mfill": hexc("F6D5E1"),
}

FONTS = {
    "rm": pymupdf.Font(fontfile=os.path.join(FONTDIR, "cmunrm.otf")),
    "it": pymupdf.Font(fontfile=os.path.join(FONTDIR, "cmunti.otf")),
    "bx": pymupdf.Font(fontfile=os.path.join(FONTDIR, "cmunbx.otf")),
    "bi": pymupdf.Font(fontfile=os.path.join(FONTDIR, "cmunbi.otf")),
}
# Símbolos (∠ ≅ △ ∥ ⟺ ′ …) y letras griegas: CMU no los trae, se toman del sistema.
_SYM = _find_font(["cambria.ttc", "Cambria.ttc", "STIXTwoMath-Regular.otf", "STIXTwoMath.otf",
                   "DejaVuSerif.ttf", "Arial Unicode.ttf"])
_GR = _find_font(["timesi.ttf", "Times New Roman Italic.ttf", "STIXTwoText-Italic.ttf", "DejaVuSerif-Italic.ttf"])
_GRB = _find_font(["timesbi.ttf", "Times New Roman Bold Italic.ttf", "STIXTwoText-BoldItalic.ttf", "DejaVuSerif-BoldItalic.ttf"])
if not _SYM:
    sys.stderr.write("AVISO: no encontré una fuente con símbolos matemáticos (Cambria/STIX/DejaVu).\n")
FONTS["sym"] = pymupdf.Font(fontfile=_SYM) if _SYM else FONTS["rm"]
FONTS["gr"] = pymupdf.Font(fontfile=_GR) if _GR else FONTS["it"]
FONTS["grb"] = pymupdf.Font(fontfile=_GRB) if _GRB else FONTS["bi"]
SYM_SCALE = 0.92

# ---------------------------------------------------------------- rich text
def _group(s, i):
    """s[i] == '{' -> (content, index after closing brace)."""
    depth, j = 0, i
    while True:
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1


def parse(markup, base_color="ink", bold=False, math_=False):
    """Markup: **bold**, $math$, {c:name}...{/c}. In math, letters/greek are
    italic, `_x` is a subscript, `\\f{num}{den}` a stacked fraction, and
    spaces are non-breaking."""
    out = []  # (char, style, color, sub, breakable)
    colors = [base_color]
    i = 0
    while i < len(markup):
        ch = markup[i]
        if math_ and markup.startswith("\\f{", i):
            num, j = _group(markup, i + 2)
            den, j = _group(markup, j)
            out.append(("F", "frac", colors[-1], (parse(num, colors[-1], bold, True),
                                                   parse(den, colors[-1], bold, True)), False))
            i = j
            continue
        if markup.startswith("**", i):
            bold = not bold; i += 2; continue
        if markup.startswith("{c:", i):
            j = markup.index("}", i); colors.append(markup[i + 3:j]); i = j + 1; continue
        if markup.startswith("{/c}", i):
            colors.pop(); i += 4; continue
        if ch == "$":
            math_ = not math_; i += 1; continue
        sub = False
        if math_ and ch == "_":
            sub = 2 if (out and out[-1][0] == "′") else True
            i += 1; ch = markup[i]
        if math_:
            if "α" <= ch <= "ω":
                style = "grb" if bold else "gr"
            elif ch.isalpha() and ch not in "áéíóúñ":
                style = "bi" if bold else "it"
            else:
                style = "bx" if bold else "rm"
        else:
            style = "bx" if bold else "rm"
        if not FONTS[style].has_glyph(ord(ch)) and ch != " ":
            style = "sym"
        brk = ch == " " and not math_
        if ch == " " and math_:
            ch = "\u2009"
            if not FONTS["rm"].has_glyph(0x2009):
                ch = " "
        out.append((ch, style, colors[-1], sub, brk))
        i += 1
    return out


def glyph_metrics(g, size):
    ch, style, color, sub, brk = g
    s = size * (0.7 if sub else 1.0) * (SYM_SCALE if style == "sym" else 1.0)
    f = FONTS[style]
    adv = f.text_length(ch, fontsize=s)
    dy = size * 0.22 if sub else 0.0
    return s, adv, dy


def tok_render(tok, size):
    """-> (advance, glyphs relative to (0, baseline), has_fraction)"""
    if tok[1] == "frac":
        s2 = size * 0.88
        parts = []
        for toks in tok[3]:
            xs, gs = 0.0, []
            for t in toks:
                adv, g2, _ = tok_render(t, s2)
                for g in g2:
                    g = dict(g); g["x"] += xs; gs.append(g)
                xs += adv
            parts.append((xs, gs))
        (nw, ng), (dw, dg) = parts
        pad = 0.12 * size
        w = max(nw, dw) + 2 * pad
        axis = -0.26 * size
        out = []
        for g in ng:
            g = dict(g); g["x"] += (w - nw) / 2; g["y"] += axis - 0.17 * size; out.append(g)
        for g in dg:
            g = dict(g); g["x"] += (w - dw) / 2; g["y"] += axis + 0.15 * size + 0.68 * s2; out.append(g)
        out.append(dict(ch=" ", style="rm", color=tok[2], size=size, x=pad * 0.4, y=axis, bar=w - pad * 0.8))
        return w + 0.06 * size, out, True
    s, adv, dy = glyph_metrics(tok, size)
    return adv, [dict(ch=tok[0], style=tok[1], color=tok[2], size=s, x=0.0, y=dy)], False


def layout(markup, x, y, size, width=None, lh=None, color="ink", gap=0):
    """Return list of glyph dicts {ch, style, color, size, x, y}. `markup`
    may contain '\n' for hard paragraph breaks (extra `gap`). Lines holding a
    fraction get extra room above and below."""
    lh = lh or size * 1.34
    extra = 0.42 * size
    res = []
    cy = y
    for para in markup.split("\n"):
        gl = parse(para, color)
        words, cur = [], []
        for g in gl:
            if g[4]:
                words.append(cur); words.append([g]); cur = []
            else:
                cur.append(g)
        words.append(cur)
        lines = [[[], False]]
        cx = x
        for w in words:
            if not w:
                continue
            rend = [tok_render(g, size) for g in w]
            wlen = sum(a for a, _, _ in rend)
            is_space = len(w) == 1 and w[0][4]
            if width and not is_space and cx + wlen > x + width and lines[-1][0]:
                lines.append([[], False]); cx = x
            if is_space and cx == x:
                continue
            prev_adv = 0.0
            for tok, (adv, gs, fr) in zip(w, rend):
                if tok[3] == 2:            # subscript right after a prime: tuck under it
                    x0 = cx - prev_adv * 0.85
                    for g in gs:
                        g["x"] += x0
                        lines[-1][0].append(g)
                    cx = max(cx, x0 + adv)
                    prev_adv = 0.0
                    continue
                for g in gs:
                    g["x"] += cx
                    lines[-1][0].append(g)
                lines[-1][1] |= fr
                cx += adv
                prev_adv = adv
        first = True
        for gs, fr in lines:
            if not first:
                cy += lh
            if fr:
                cy += extra
            for g in gs:
                g["y"] += cy
                res.append(g)
            if fr:
                cy += extra * 0.8
            first = False
        cy += lh + gap
    return res, cy


def text_width(markup, size):
    gl, _ = layout(markup, 0, 0, size)
    if not gl:
        return 0
    last = gl[-1]
    return last["x"] + FONTS[last["style"]].text_length(last["ch"], fontsize=last["size"])


# ---------------------------------------------------------------- geometry
def pt_on(v, ang, r):
    a = math.radians(ang)
    return (v[0] + r * math.cos(a), v[1] - r * math.sin(a))


def dir_ang(p, q):
    return math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])) % 360


def lerp(a, b, u):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a + (b - a) * u
    if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)) and len(a) == len(b):
        return type(a)(lerp(x, y, u) for x, y in zip(a, b))
    return b if u >= 1 else a


def inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(d) < 1e-9:
        return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


# ---------------------------------------------------------------- elements
def col(c):
    return C[c] if isinstance(c, str) else c


def seg(p1, p2, color="blue", width=6, dash=False, alpha=1.0, z=3):
    return dict(k="seg", p1=p1, p2=p2, color=col(color), width=width, dash=dash, alpha=alpha, prog=1.0, z=z)


def poly(pts, color="fill", alpha=1.0, z=1):
    return dict(k="poly", pts=pts, color=col(color), alpha=alpha, z=z)


def dot(p, color="ink", r=9, alpha=1.0, z=6):
    return dict(k="dot", p=p, color=col(color), r=r, alpha=alpha, z=z)


def arc(v, a0, a1, r=46, color="blue", width=4, fill="ofill", fill_alpha=0.0, fr=None, alpha=1.0, z=2):
    return dict(k="arc", v=v, a0=a0, a1=a1, r=r, color=col(color), width=width, fill=col(fill),
                fill_alpha=fill_alpha, fr=fr or r, alpha=alpha, prog=1.0, z=z, base=col(color))


def label(text, p, size=44, color="ink", anchor="c", alpha=1.0, z=8, width=None, lh=None):
    return dict(k="text", text=text, p=p, size=size, color=col(color), anchor=anchor, alpha=alpha,
                reveal=1.0, z=z, width=width, lh=lh, base=col(color))


def rect(p, q, color="ink", width=3, alpha=1.0, fill=None, fill_alpha=0.0, z=2):
    return dict(k="rect", p=p, q=q, color=col(color), width=width, alpha=alpha,
                fill=col(fill) if fill else None, fill_alpha=fill_alpha, z=z)


def chevron(p, ang, size=18, color="ink", width=4, alpha=1.0, z=5):
    return dict(k="chev", p=p, ang=ang, size=size, color=col(color), width=width, alpha=alpha, z=z)


# ---------------------------------------------------------------- drawing


def draw_state(state):
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    els = sorted(state.items(), key=lambda kv: kv[1].get("z", 0))
    sh = page.new_shape()
    writers = {}

    def flush():
        nonlocal sh
        sh.commit()
        sh = page.new_shape()

    for name, e in els:
        a = e.get("alpha", 1.0)
        if a <= 0.003:
            continue
        k = e["k"]
        if k == "seg":
            if e["prog"] <= 0.001:
                continue
            p1 = e["p1"]; p2 = lerp(e["p1"], e["p2"], e["prog"])
            sh.draw_line(p1, p2)
            sh.finish(color=col(e["color"]), width=e["width"], stroke_opacity=a, lineCap=1,
                      dashes="[22 14] 0" if e["dash"] else None)
        elif k == "poly":
            sh.draw_polyline(list(e["pts"]) + [e["pts"][0]])
            sh.finish(color=None, fill=col(e["color"]), fill_opacity=a, closePath=True, width=0)
        elif k == "dot":
            if e["r"] > 0.3:
                sh.draw_circle(e["p"], e["r"])
                sh.finish(color=None, fill=col(e["color"]), fill_opacity=a, width=0)
        elif k == "rect":
            r = pymupdf.Rect(e["p"], e["q"])
            sh.draw_rect(r)
            sh.finish(color=col(e["color"]) if e["width"] else None, width=e["width"],
                      fill=col(e["fill"]) if e["fill"] else None,
                      fill_opacity=e["fill_alpha"] * a, stroke_opacity=a)
        elif k == "chev":
            p, ang, s = e["p"], e["ang"], e["size"]
            tip = pt_on(p, ang, s * 0.5)
            b1 = pt_on(tip, ang + 150, s)
            b2 = pt_on(tip, ang - 150, s)
            sh.draw_polyline([b1, tip, b2])
            sh.finish(color=col(e["color"]), width=e["width"], stroke_opacity=a, lineCap=1, lineJoin=1, closePath=False)
        elif k == "arc":
            a0, a1 = e["a0"], e["a1"]
            if a1 < a0:
                a1 += 360
            span = (a1 - a0)
            if e["fill"] and e["fill_alpha"] > 0.003:
                n = max(8, int(span / 3))
                pts = [e["v"]] + [pt_on(e["v"], a0 + span * i / n, e["fr"]) for i in range(n + 1)]
                sh.draw_polyline(pts + [e["v"]])
                sh.finish(color=None, fill=col(e["fill"]), fill_opacity=e["fill_alpha"] * a, closePath=True, width=0)
            if e["prog"] > 0.001 and e["width"] > 0:
                sp = span * e["prog"]
                n = max(6, int(sp / 3))
                pts = [pt_on(e["v"], a0 + sp * i / n, e["r"]) for i in range(n + 1)]
                sh.draw_polyline(pts)
                sh.finish(color=col(e["color"]), width=e["width"], stroke_opacity=a, lineCap=1, closePath=False)
        elif k == "text":
            flush()
            draw_text(page, e, a)
    sh.commit()
    pix = page.get_pixmap(alpha=False)
    return pix


def text_glyphs(e):
    size = e["size"]
    gl, _ = layout(e["text"], 0, 0, size, width=e.get("width"), lh=e.get("lh"), color=e["color"], gap=e.get("gap", 0))
    if not gl:
        return gl
    x, y = e["p"]
    if e["anchor"] == "c":
        wdt = max(g["x"] + (g["bar"] if "bar" in g else FONTS[g["style"]].text_length(g["ch"], fontsize=g["size"])) for g in gl)
        x -= wdt / 2
        top = min(g["y"] - 0.7 * g["size"] for g in gl if "bar" not in g)
        bot = max(g["y"] + 0.05 * g["size"] for g in gl if "bar" not in g)
        y -= (top + bot) / 2
    elif e["anchor"] == "lc":
        y += size * 0.34
    for g in gl:
        g["x"] += x; g["y"] += y
    return gl


def draw_text(page, e, a):
    gl = text_glyphs(e)
    n = len(gl)
    if n == 0:
        return
    rv = e.get("reveal", 1.0)
    win = max(6.0, n * 0.12)
    k = rv * (n + win)
    groups = {}
    bars = []
    for i, g in enumerate(gl):
        ga = 1.0 if rv >= 1 else max(0.0, min(1.0, (k - i) / win))
        ga *= a
        if ga <= 0.003:
            continue
        if "bar" in g:
            bars.append((g, ga))
            continue
        if g["ch"].strip() == "":
            continue
        q = round(ga * 12) / 12
        key = (g["color"] if isinstance(g["color"], str) else tuple(g["color"]), q)
        groups.setdefault(key, []).append(g)
    for (c, q), gs in groups.items():
        if q <= 0:
            continue
        tw = pymupdf.TextWriter(page.rect)
        for g in gs:
            tw.append((g["x"], g["y"]), g["ch"], font=FONTS[g["style"]], fontsize=g["size"])
        tw.write_text(page, color=col(c), opacity=q)
    if bars:
        sh = page.new_shape()
        for g, ga in bars:
            sh.draw_line((g["x"], g["y"]), (g["x"] + g["bar"], g["y"]))
            sh.finish(color=col(g["color"]), width=max(1.6, g["size"] * 0.045), stroke_opacity=ga)
        sh.commit()


# ---------------------------------------------------------------- animation
def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


class Anim:
    def __init__(self, kind, name, elem=None, props=None, fn=None, ease=smooth):
        self.kind, self.name, self.elem, self.props, self.fn, self.ease = kind, name, elem, props or {}, fn, ease
        self.t0 = self.t1 = 0
        self.snap = None

    def apply(self, s, t):
        u = 1.0 if self.t1 <= self.t0 else (t - self.t0) / (self.t1 - self.t0)
        u = self.ease(max(0.0, min(1.0, u)))
        if self.kind == "create":
            if self.name not in s:
                s[self.name] = copy.deepcopy(self.elem)
            e = s[self.name]
            if e["k"] in ("seg", "arc"):
                e["prog"] = u
                if e["k"] == "arc" and "fill_target" in e:
                    pass
            elif e["k"] == "text":
                e["reveal"] = u
            elif e["k"] == "dot":
                e["r"] = self.elem["r"] * u
            else:
                e["alpha"] = self.elem["alpha"] * u
        elif self.kind == "fadein":
            if self.name not in s:
                s[self.name] = copy.deepcopy(self.elem)
            s[self.name]["alpha"] = self.elem["alpha"] * u
        elif self.kind == "fadeout":
            if self.name in s:
                if u >= 1:
                    del s[self.name]
                else:
                    s[self.name]["alpha"] = self.snap["alpha"] * (1 - u)
        elif self.kind == "set":
            if self.name in s:
                e = s[self.name]
                for kk, v in self.props.items():
                    e[kk] = lerp(self.snap[kk], v, u)
        elif self.kind == "fn":
            self.fn(s, u)


def Create(name, elem):
    return Anim("create", name, elem)


def FadeIn(name, elem):
    return Anim("fadein", name, elem)


def FadeOut(name):
    return Anim("fadeout", name)


def Set(name, **props):
    return Anim("set", name, props=props)


def Fn(fn):
    return Anim("fn", None, fn=fn)


class Step:
    """One video. Starts from `init` (end state of the previous video)."""

    def __init__(self, init):
        self.init = copy.deepcopy(init)
        self.anims = []
        self.t = 0.0

    def play(self, *anims, rt=1.0, lag=0.0):
        for i, a in enumerate(anims):
            a.t0 = self.t + i * lag
            a.t1 = a.t0 + rt
            self.anims.append(a)
        self.t += rt + lag * max(0, len(anims) - 1)
        return self

    def wait(self, s=0.5):
        self.t += s
        return self

    def state_at(self, t, upto=None):
        s = copy.deepcopy(self.init)
        for a in self.anims[:upto]:
            if t >= a.t0:
                a.apply(s, t)
        return s

    def prepare(self):
        self.anims.sort(key=lambda a: a.t0)
        for i, a in enumerate(self.anims):
            if a.kind in ("set", "fadeout"):
                s = self.state_at(a.t0, i)
                if a.name in s:
                    a.snap = copy.deepcopy(s[a.name])
                else:
                    a.snap = {}
                    if a.kind == "set":
                        raise KeyError(f"Set on missing element {a.name}")

    def duration(self):
        return max([self.t] + [a.t1 for a in self.anims]) + 0.6

    def end_state(self):
        self.prepare()
        return self.state_at(1e9)

    def render(self, mp4, poster=None):
        self.prepare()
        dur = self.duration()
        n = int(math.ceil(dur * FPS))
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        last = None
        for f in range(n):
            st = self.state_at(f / FPS)
            pix = draw_state(st)
            p.stdin.write(pix.samples)
            last = pix
        p.stdin.close()
        p.wait()
        if p.returncode:
            raise RuntimeError("ffmpeg failed")
        if poster:
            last.save(poster, jpg_quality=92) if poster.endswith(".jpg") else last.save(poster)
        return n / FPS
