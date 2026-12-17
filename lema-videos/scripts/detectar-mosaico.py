"""Detecta fotogramas en mosaico (imagen repetida en cuadritos) en un MP4.
Uso: python3 detectar-mosaico.py video.mp4
Criterio: un fotograma en mosaico se parece a sí mismo desplazado una fracción
entera de su alto/ancho (autosimilitud periódica), cosa que una escena normal no hace."""
import subprocess, sys, numpy as np
W, H = 108, 192
UMBRAL = 0.6
ruta = sys.argv[1]
crudo = subprocess.run(['ffmpeg', '-v', 'error', '-i', ruta, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'],
                       capture_output=True, check=True).stdout
fr = np.frombuffer(crudo, np.uint8).reshape(-1, H, W).astype(np.float32)

def puntaje(im):
    # diferencia mínima normalizada entre la imagen y ella misma desplazada por H/k o W/k
    base = np.abs(np.diff(im, axis=0)).mean() + 1e-3
    mejores = []
    for k in range(2, 9):
        py, px = round(H / k), round(W / k)
        dy = np.abs(im[py:] - im[:-py]).mean()
        dx = np.abs(im[:, px:] - im[:, :-px]).mean()
        mejores.append(min(dy, dx) / base)
    return min(mejores)

ps = np.array([puntaje(f) for f in fr])
malos = np.where(ps < UMBRAL)[0]
print(f'fotogramas: {len(fr)}  en mosaico: {len(malos)} ({100*len(malos)/len(fr):.1f} %)')
if len(malos): print('índices:', malos.tolist()[:60])
print('puntaje mínimo de los buenos:', round(float(np.min(np.delete(ps, malos))) if len(malos) < len(ps) else 0, 2))
if '--histo' in sys.argv:
    print(np.histogram(ps, bins=[0, .1, .2, .3, .4, .5, .6, .8, 1, 1.2, 1.5, 2, 5, 100]))
