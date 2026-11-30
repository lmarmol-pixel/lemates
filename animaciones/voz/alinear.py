"""
Alineador aproximado texto-voz (sin servicios externos).

Detecta pausas en el audio (ffmpeg silencedetect), las empareja con los signos de
puntuación del guion y reparte el tiempo entre anclas en proporción al número de
letras. Devuelve el instante aproximado en que empieza cada palabra.

Uso:
    python alinear.py guion.json carpeta_audio salida.json
"""
import json
import re
import subprocess
import sys


def pauses(path, noise="-34dB", dur=0.14):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af",
                          f"silencedetect=noise={noise}:d={dur}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    return list(zip(st, en))


def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", path], capture_output=True, text=True).stdout)


def align(text, path):
    D = duration(path)
    ps = pauses(path)
    speech_start = ps[0][1] if ps and ps[0][0] < 0.05 else 0.0
    speech_end = ps[-1][0] if ps and ps[-1][1] > D - 0.05 else D
    inner = [(a, b) for a, b in ps if a > speech_start + 0.05 and b < speech_end - 0.05]

    words = [(m.start(), m.group()) for m in re.finditer(r"\S+", text)]
    letters = lambda s: len(re.sub(r"[^\wáéíóúñü]", "", s, flags=re.I))
    # posición (en letras) al final de cada palabra con puntuación
    cum, ends = 0, []
    for _, w in words:
        cum += max(letters(w), 1)
        ends.append(cum)
    total = cum
    punct = [i for i, (_, w) in enumerate(words) if re.search(r"[,.;:!?…]$", w) and i < len(words) - 1]

    # emparejamiento monótono pausas <-> puntuación (programación dinámica)
    m, n = len(inner), len(punct)
    span = speech_end - speech_start
    pf = [((a + b) / 2 - speech_start) / span for a, b in inner]
    kf = [ends[k] / total for k in punct]
    SKIP_P, SKIP_K = 0.06, 0.02          # penalización por pausa o puntuación sin pareja
    INF = float("inf")
    dp = [[INF] * (n + 1) for _ in range(m + 1)]
    bk = [[None] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0
    for i in range(m + 1):
        for j in range(n + 1):
            if dp[i][j] == INF:
                continue
            c = dp[i][j]
            if i < m and j < n and c + abs(pf[i] - kf[j]) < dp[i + 1][j + 1]:
                dp[i + 1][j + 1], bk[i + 1][j + 1] = c + abs(pf[i] - kf[j]), (i, j, "match")
            if i < m and c + SKIP_P < dp[i + 1][j]:
                dp[i + 1][j], bk[i + 1][j] = c + SKIP_P, (i, j, "skip_p")
            if j < n and c + SKIP_K < dp[i][j + 1]:
                dp[i][j + 1], bk[i][j + 1] = c + SKIP_K, (i, j, "skip_k")
    pairs, i, j = [], m, n
    while (i, j) != (0, 0):
        pi, pj, kind = bk[i][j]
        if kind == "match":
            pairs.append((pi, pj))
        i, j = pi, pj
    pairs.reverse()
    anchors = [(0, speech_start)]
    for pi, pj in pairs:
        a, b = inner[pi]
        anchors.append((ends[punct[pj]], a, b))
    anchors.append((total, speech_end))

    # tramos: (letra_ini, t_ini) -> (letra_fin, t_fin)
    pts = [(0, speech_start)]
    for an in anchors[1:-1]:
        pts.append((an[0], an[1]))      # fin de palabra -> inicio de pausa
        pts.append((an[0] + 1e-6, an[2]))  # siguiente palabra -> fin de pausa
    pts.append((total, speech_end))
    pts.sort()

    def t_of(c):
        for (c0, t0), (c1, t1) in zip(pts, pts[1:]):
            if c0 <= c <= c1:
                return t0 + (t1 - t0) * (c - c0) / max(c1 - c0, 1e-9)
        return pts[-1][1]

    res, start_c = [], 0
    for (_, w), e in zip(words, ends):
        res.append({"w": w, "t": round(t_of(start_c + 1e-6 if start_c else 0), 2)})
        start_c = e
    return {"dur": round(D, 3), "start": round(speech_start, 2), "end": round(speech_end, 2), "words": res}


if __name__ == "__main__":
    guion = json.load(open(sys.argv[1], encoding="utf-8"))
    folder, out = sys.argv[2], sys.argv[3]
    data = [align(t, f"{folder}/seg{i + 1}.mp3") for i, t in enumerate(guion)]
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, d in enumerate(data):
        print(f"seg{i + 1}: {d['dur']}s")
        print("   " + " ".join(f"{x['w']}@{x['t']}" for x in d["words"]))
