"""
Genera subtítulos .ass (frase a frase) a partir de los tiempos de la voz.

Uso:
    python subtitulos.py tiempos.json salida.ass [--lead 0.8] [--gap 0.7]
"""
import argparse
import json
import re


def ts(t):
    t = max(t, 0)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Latin Modern Roman,50,&H003A3A3A,&H003A3A3A,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,1,3,0,2,90,90,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tiempos")
    ap.add_argument("salida")
    ap.add_argument("--lead", type=float, default=0.8)
    ap.add_argument("--gap", type=float, default=0.7)
    a = ap.parse_args()
    T = json.load(open(a.tiempos, encoding="utf-8"))
    t, starts = a.lead, []
    for s in T:
        starts.append(t)
        t += s["dur"] + a.gap

    events = []
    for i, seg in enumerate(T):
        cur, t0 = [], None
        sents = []
        for w in seg["words"]:
            if t0 is None:
                t0 = starts[i] + w["t"]
            cur.append(w["w"])
            if re.search(r"[.?!…]$", w["w"]):
                sents.append([t0, " ".join(cur)])
                cur, t0 = [], None
        if cur:
            sents.append([t0, " ".join(cur)])
        seg_end = starts[i] + seg["end"] + 0.25
        for k, (s0, txt) in enumerate(sents):
            s1 = sents[k + 1][0] - 0.12 if k + 1 < len(sents) else seg_end
            events.append((s0 - 0.1, s1, txt))

    with open(a.salida, "w", encoding="utf-8") as f:
        f.write(HEADER)
        for s0, s1, txt in events:
            f.write(f"Dialogue: 0,{ts(s0)},{ts(s1)},Sub,,0,0,0,,{txt}\n")
    print(f"{len(events)} subtítulos -> {a.salida}")


if __name__ == "__main__":
    main()
