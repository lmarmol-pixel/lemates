"""Vista previa o render de los videos de un archivo de escenas.

    python render.py ESCENAS.py CARPETA preview [ID,ID,...]
    python render.py ESCENAS.py CARPETA render  [ID,ID,...]

preview: guarda en CARPETA/preview/ un cuadro a mitad y el cuadro final de cada video.
render:  escribe CARPETA/media/<ID>.mp4 y <ID>.jpg (cuadro final) y actualiza
         CARPETA/media/meta.json, que usa build_deck.py.
"""
import importlib.util, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import draw_state  # noqa: E402

scenes_path, outdir, mode = sys.argv[1], sys.argv[2], sys.argv[3]
only = sys.argv[4].split(",") if len(sys.argv) > 4 else None
sys.path.insert(0, os.path.dirname(os.path.abspath(scenes_path)))
spec = importlib.util.spec_from_file_location("escenas", scenes_path)
scenes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scenes)

os.makedirs(os.path.join(outdir, "preview"), exist_ok=True)
os.makedirs(os.path.join(outdir, "media"), exist_ok=True)
built = scenes.build_all()
ids = [v["id"] for v, _ in built]
if len(set(ids)) != len(ids):
    sys.exit("ERROR: hay IDs de video repetidos.")
meta = []
for v, st in built:
    vid = v["id"]
    if only and vid not in only:
        continue
    t = time.time()
    if mode == "preview":
        st.prepare()
        d = st.duration()
        for frac, tag in [(0.5, "mid"), (1.0, "end")]:
            draw_state(st.state_at(d * frac)).save(os.path.join(outdir, "preview", f"{vid}_{tag}.png"))
        print(vid, f"dura {d:.1f}s", flush=True)
    else:
        mp4 = os.path.join(outdir, "media", f"{vid}.mp4")
        jpg = os.path.join(outdir, "media", f"{vid}.jpg")
        dur = st.render(mp4, jpg)
        meta.append(dict(id=vid, mp4=os.path.abspath(mp4), jpg=os.path.abspath(jpg), dur=dur,
                         refs=v["refs"], texts=getattr(st, "texts", [])))
        print(vid, f"{dur:.1f}s, renderizado en {time.time() - t:.0f}s", flush=True)
if mode == "render":
    mp = os.path.join(outdir, "media", "meta.json")
    old = {m["id"]: m for m in json.load(open(mp, encoding="utf-8"))} if os.path.exists(mp) else {}
    for m in meta:
        old[m["id"]] = m
    json.dump([old[i] for i in ids if i in old], open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
