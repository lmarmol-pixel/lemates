"""
Generador de música lofi tranquila (100 % sintetizada, sin samples ni servicios externos).

Uso:
    python lofi.py --dur 60 --out lofi.wav [--seed 7] [--bpm 74]

Progresión: Fmaj9 - Em7 - Dm9 - Cmaj9 (IV - iii - ii - I en Do mayor), piano eléctrico
tipo Rhodes, bajo, batería con swing, melodía pentatónica escasa y crujido de vinilo.
"""
import argparse

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env_ad(n, attack, decay):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-t / decay)


def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def add(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


# ---------------------------------------------------------------- instrumentos
def rhodes(f, dur, vel, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.35) + 0.25           # brillo del ataque que se apaga
    mod = np.sin(2 * np.pi * f * t)
    tone = np.sin(2 * np.pi * f * t + idx * mod)
    tone += 0.18 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.4)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.2 * t + rng.uniform(0, 6.28))
    e = env_ad(n, 0.006, 2.2)
    rel = np.clip((dur - t) / 0.25, 0, 1)          # liberación suave
    return vel * tone * trem * e * rel


def bass(f, dur, vel):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    e = env_ad(n, 0.012, 1.4) * np.clip((dur - t) / 0.08, 0, 1)
    return vel * s * e


def kick(vel):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 48 + 75 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return vel * np.sin(ph) * np.exp(-t / 0.16)


def snare(vel, rng):
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    noise = bp(rng.standard_normal(n), 900, 5000) * np.exp(-t / 0.09)
    tone = np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)
    return vel * (0.55 * noise + 0.45 * tone)


def hat(vel, rng, open_=False):
    n = int((0.18 if open_ else 0.06) * SR)
    t = np.arange(n) / SR
    noise = hp(rng.standard_normal(n), 7000, 4)
    return vel * noise * np.exp(-t / (0.06 if open_ else 0.018))


def lead(f, dur, vel):
    n = int(dur * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.0 * t) * np.clip(t / 0.3, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    s = np.sin(ph) + 0.12 * np.sin(3 * ph)
    e = np.clip(t / 0.04, 0, 1) * np.exp(-t / 1.1) * np.clip((dur - t) / 0.15, 0, 1)
    return vel * s * e


def reverb_ir(seconds, seed):
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-t / (seconds / 4.5))
    ir = lp(ir, 4500)
    ir[0] = 0
    return ir / np.sqrt(np.sum(ir ** 2))


# ---------------------------------------------------------------- composición
CHORDS = [  # (bajo, voicing)
    (41, [57, 60, 64, 67]),   # Fmaj9
    (40, [55, 59, 62, 64]),   # Em7
    (38, [53, 57, 60, 64]),   # Dm9
    (36, [52, 55, 59, 62]),   # Cmaj9
]
PENTA = [72, 74, 76, 79, 81, 84]  # Do mayor pentatónica


def compose(dur, bpm=74, seed=7):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    bar = 4 * beat
    swing = 0.16 * beat                     # retraso de las corcheas débiles
    total = int((dur + 3) * SR)
    keys, bassb, drums, mel = (np.zeros(total) for _ in range(4))

    nbars = int(np.ceil(dur / bar))
    for b in range(nbars):
        t0 = b * bar
        root, voicing = CHORDS[b % 4]
        section = b // 4                    # cada 4 compases = una vuelta
        last = b >= nbars - 2
        drums_on = 1 <= section and not last
        mel_on = section >= 2 and not last

        # piano: acorde en el 1 (arpegiado suave) y re-ataque en el "y" del 2
        for k, m in enumerate(voicing):
            add(keys, rhodes(mtof(m), bar * 0.98, rng.uniform(0.16, 0.22), rng),
                t0 + k * rng.uniform(0.012, 0.03))
        if b % 2 == 1:
            for k, m in enumerate(voicing[1:]):
                add(keys, rhodes(mtof(m), beat * 1.4, rng.uniform(0.07, 0.1), rng),
                    t0 + 1.5 * beat + swing + k * 0.015)

        # bajo
        if section >= 1 or b >= 2:
            add(bassb, bass(mtof(root), beat * 2.3, 0.55), t0)
            add(bassb, bass(mtof(root + (7 if b % 2 else 12)), beat * 0.9, 0.35), t0 + 2.5 * beat + swing)

        # batería con swing
        if drums_on:
            add(drums, kick(0.9), t0)
            add(drums, kick(0.6), t0 + 1.5 * beat + swing)
            add(drums, kick(0.75), t0 + 2.5 * beat + swing)
            add(drums, snare(0.42, rng), t0 + beat + rng.uniform(0, 0.012))
            add(drums, snare(0.45, rng), t0 + 3 * beat + rng.uniform(0, 0.012))
            for e8 in range(8):
                tt = t0 + e8 * beat / 2 + (swing if e8 % 2 else 0)
                add(drums, hat(rng.uniform(0.05, 0.09) * (0.7 if e8 % 2 else 1.0), rng,
                               open_=(e8 == 7 and b % 4 == 3)), tt)

        # melodía escasa: notas del acorde dentro de la pentatónica
        if mel_on and rng.random() < 0.8:
            chord_pcs = {m % 12 for m in voicing}
            pool = [p for p in PENTA if p % 12 in chord_pcs] or PENTA
            pos = sorted(rng.choice([0, 1, 1.5, 2, 2.5, 3], size=rng.integers(2, 4), replace=False))
            for p in pos:
                note = int(rng.choice(pool))
                add(mel, lead(mtof(note), beat * rng.uniform(0.9, 1.8), 0.11),
                    t0 + p * beat + (swing if p % 1 else 0))

    # ---------------- mezcla
    ir_l, ir_r = reverb_ir(2.4, seed + 1), reverb_ir(2.4, seed + 2)
    keys = lp(keys, 3200)
    mel = lp(mel, 4000)
    wet_src = keys + 0.8 * mel
    wet_l = fftconvolve(wet_src, ir_l)[:total]
    wet_r = fftconvolve(wet_src, ir_r)[:total]
    bassb = lp(bassb, 400)
    drums = lp(drums, 7500)

    L = keys + mel + bassb + 0.9 * drums + 0.3 * wet_l
    R = keys + mel + bassb + 0.9 * drums + 0.3 * wet_r

    # vinilo: crujido + siseo
    crackle = np.zeros(total)
    nclick = int(dur * 9)
    pos = rng.integers(0, total - 200, nclick)
    crackle[pos] = rng.uniform(-1, 1, nclick) * rng.uniform(0.05, 0.4, nclick) ** 2
    crackle = bp(crackle, 1500, 9000) * 0.5
    hiss = lp(hp(rng.standard_normal(total), 3000), 9000) * 0.0035
    L += crackle + hiss
    R += np.roll(crackle, 37) + hiss[::-1]

    # ondulación de cinta (wow) y filtro cálido general
    t = np.arange(total) / SR
    d = 0.0018 * np.sin(2 * np.pi * 0.45 * t) + 0.0006 * np.sin(2 * np.pi * 1.3 * t)
    L = np.interp(t + d, t, L)
    R = np.interp(t + d, t, R)
    L, R = lp(L, 9000), lp(R, 9000)
    L, R = hp(L, 35), hp(R, 35)

    # recorte y fundidos
    n = int(dur * SR)
    L, R = L[:n], R[:n]
    fade_in, fade_out = int(1.5 * SR), int(4 * SR)
    for ch in (L, R):
        ch[:fade_in] *= np.linspace(0, 1, fade_in)
        ch[-fade_out:] *= np.linspace(1, 0, fade_out) ** 1.5

    st = np.stack([L, R], axis=1)
    st = np.tanh(st * 1.2) / np.tanh(1.2)          # saturación suave tipo cinta
    st *= 10 ** (-1 / 20) / np.max(np.abs(st))
    return st


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--bpm", type=float, default=74)
    a = ap.parse_args()
    audio = compose(a.dur, a.bpm, a.seed)
    wavfile.write(a.out, SR, (audio * 32767).astype(np.int16))
    print(f"ok {a.out} {a.dur:.1f}s")
