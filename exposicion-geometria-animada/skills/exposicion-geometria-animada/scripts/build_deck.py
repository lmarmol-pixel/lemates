"""Arma el .pptx a partir de una especificación JSON y de los videos renderizados.

    python build_deck.py PRESENTACION.json SALIDA.pptx

Usa assets/base.pptx (tema, maestro y diseños de la exposición original) y
CARPETA/media/meta.json (lo escribe render.py). Formato del JSON en
reference/presentacion.md. Nunca sobrescribe un archivo existente: si SALIDA
existe, se detiene.
"""
import datetime, json, os, re, sys, zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(HERE), "assets", "base.pptx")
spec_path, OUT = sys.argv[1], sys.argv[2]
if os.path.exists(OUT):
    sys.exit(f"ERROR: {OUT} ya existe. Elige otro nombre o bórralo a propósito.")
spec = json.load(open(spec_path, encoding="utf-8"))
media_dir = spec.get("media_dir") or os.path.join(os.path.dirname(os.path.abspath(spec_path)), "media")
if not os.path.isabs(media_dir):
    media_dir = os.path.join(os.path.dirname(os.path.abspath(spec_path)), media_dir)
meta = {m["id"]: m for m in json.load(open(os.path.join(media_dir, "meta.json"), encoding="utf-8"))}
REF = {k: tuple(v) for k, v in spec.get("refs", {}).items()}
TIPS = spec.get("tips", {})

INK, GOLD = "111111", "9C5B00"
NS = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
HDR = "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>\n"
BG = '<p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
GRP = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def run(text, size, bold=False, color=INK):
    return (f'<a:r><a:rPr sz="{size}" b="{1 if bold else 0}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="Calibri"/></a:rPr><a:t>{escape(text)}</a:t></a:r>')


def para(runs, after=600):
    return f'<a:p><a:pPr><a:spcAft><a:spcPts val="{after}"/></a:spcAft></a:pPr>{"".join(runs)}</a:p>'


def textbox(paras, off, ext):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="TextBox 1"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{off[0]}" y="{off[1]}"/><a:ext cx="{ext[0]}" cy="{ext[1]}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square"><a:spAutoFit/></a:bodyPr><a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>')


def slide_xml(shapes, timing=""):
    return (HDR + f'<p:sld {NS}><p:cSld>{BG}<p:spTree>{GRP}{shapes}</p:spTree></p:cSld>'
            f'<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>{timing}</p:sld>')


STYLE = ('<p:style><a:lnRef idx="1"><a:schemeClr val="accent1"/></a:lnRef><a:fillRef idx="3"><a:schemeClr val="accent1"/></a:fillRef>'
         '<a:effectRef idx="2"><a:schemeClr val="accent1"/></a:effectRef><a:fontRef idx="minor"><a:schemeClr val="lt1"/></a:fontRef></p:style>'
         '<p:txBody><a:bodyPr rtlCol="0" anchor="ctr"/><a:lstStyle/><a:p><a:pPr algn="ctr"/></a:p></p:txBody>')


def band(sid, y, h, color):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="Rectangle {sid - 1}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="0" y="{y}"/><a:ext cx="12192000" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill><a:ln w="0"><a:noFill/></a:ln></p:spPr>{STYLE}</p:sp>')


def video_slide(name, dur_ms, refs):
    pic = ('<p:pic><p:nvPicPr><p:cNvPr id="2" name="%s"><a:hlinkClick r:id="" action="ppaction://media"/></p:cNvPr>'
           '<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr><a:videoFile r:link="rId3"/><p:extLst>'
           '<p:ext uri="{DAA4B4D4-6D71-4841-9C94-3DE7FCFB9230}"><p14:media xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" r:embed="rId2"/></p:ext>'
           '</p:extLst></p:nvPr></p:nvPicPr><p:blipFill><a:blip r:embed="rId4"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
           '<p:spPr><a:xfrm><a:off x="1097280" y="0"/><a:ext cx="9997440" cy="5623560"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>') % escape(name)
    shapes = pic
    if refs:
        shapes += band(8, 5623560, 1234440, "FFFFFF") + band(9, 5623560, 12700, "C8CED6")
        ps = []
        for r in refs:
            b, t = REF[r]
            ps.append(f'<a:p><a:pPr><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="400"/></a:spcAft></a:pPr>'
                      f'{run(b, 1400, True)}{run(t, 1400)}</a:p>')
        shapes += (f'<p:sp><p:nvSpPr><p:cNvPr id="10" name="TextBox 9"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
                   f'<p:spPr><a:xfrm><a:off x="280000" y="5683560"/><a:ext cx="11632000" cy="1134440"/></a:xfrm>'
                   f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square"><a:spAutoFit/></a:bodyPr>'
                   f'<a:lstStyle/>{"".join(ps)}</p:txBody></p:sp>')
    timing = ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
              '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par>'
              '<p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>'
              '</p:stCondLst><p:childTnLst><p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
              '<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect">'
              '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr>'
              f'<p:cTn id="6" dur="{dur_ms}" fill="hold"/><p:tgtEl><p:spTgt spid="2"/></p:tgtEl></p:cBhvr></p:cmd></p:childTnLst>'
              '</p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
              '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
              '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
              '<p:video><p:cMediaNode vol="80000"><p:cTn id="7" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
              '<p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst></p:cTn>'
              '<p:tgtEl><p:spTgt spid="2"/></p:tgtEl></p:cMediaNode></p:video></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
    return slide_xml(shapes, timing)


def notes_xml(lines):
    ps = "".join(f"<a:p><a:r><a:t>{escape(l)}</a:t></a:r></a:p>" if l else "<a:p/>" for l in lines)
    return (HDR + f'<p:notes {NS}><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder 1"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            '<p:nvPr><p:ph type="sldImg" idx="2"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>'
            '<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f'<p:nvPr><p:ph type="body" idx="3" sz="quarter"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>{ps}</p:txBody></p:sp>'
            '<p:sp><p:nvSpPr><p:cNvPr id="4" name="Slide Number Placeholder 3"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            '<p:nvPr><p:ph type="sldNum" idx="5" sz="quarter"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp></p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>')


# ------------------------------------------------------------------ diseños de texto
def L_title(s):
    ps = [para([run(s.get("kicker", "Exposición"), 2200, False, GOLD)], 600),
          para([run(s["title"], 4000, True)], 1200),
          para([run(s.get("subtitle", ""), 2600, True, GOLD)], 1600),
          para([run(s.get("detail", ""), 2000)], 400)]
    return textbox(ps, (900000, 1400000), (10400000, 4400000))


def L_index(s):
    ps = [para([run(s.get("title", "De qué vamos a hablar"), 3000, True, GOLD)], 1600)]
    items = s["items"]
    for i, (a, b) in enumerate(items, 1):
        ps.append(para([run(f"{i}.  ", 2600, True, GOLD), run(a, 2600, True)], 200))
        ps.append(para([run(b, 2000)], 1200 if i < len(items) else 400))
    return textbox(ps, (700000, 500000), (10800000, 6000000))


def L_defs(s):
    body = int(s.get("body_size", 22) * 100)
    ps = [para([run(s["title"], 4400, True)], 1000)]
    for h, t in s["blocks"]:
        ps.append(para([run(h, 2600, True, GOLD)], 600))
        ps.append(para([run(t, body)], 1000))
    return textbox(ps, (800000, 700000), (10600000, 5600000))


def L_statement(s):
    size = int(s.get("size", 30) * 100)
    ps = [para([run(s["title"], 4800 if len(s["title"]) < 40 else 4400, True)], 600)]
    for l in s["lines"]:
        if isinstance(l, str):
            ps.append(para([run(l, size)], 600))
        elif "label" in l:
            ps.append(para([run(l["label"] + "  ", size, True, GOLD), run(l["text"], size)], int(l.get("after", 200))))
        else:
            ps.append(para([run(l["text"], size, False, GOLD if l.get("gold") else INK)], 600))
    top = s.get("top", len(s["lines"]) > 3)
    return textbox(ps, (900000 if not top else 800000, 1500000 if not top else 400000), (10400000, 5600000))


def L_results(s):
    ps = [para([run(s.get("title", "Resultados que usaremos (sin demostración)"), 3000, True, GOLD)], 600)]
    for t in s["items"]:
        ps.append(para([run(t, 1700)], 600))
    return textbox(ps, (700000, 600000), (10800000, 6000000))


LAYOUTS = dict(title=L_title, index=L_index, defs=L_defs, statement=L_statement, results=L_results)

# ------------------------------------------------------------------ paquete
zin = zipfile.ZipFile(BASE)
ct = zin.read("[Content_Types].xml").decode("utf8")
prels = zin.read("ppt/_rels/presentation.xml.rels").decode("utf8")
pres = zin.read("ppt/presentation.xml").decode("utf8")
zout = zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED)
sld_ids, new_rels, overrides = [], [], []
nvideos = 0
try:
    for i, s in enumerate(spec["slides"], 1):
        srels = [f'<Relationship Id="rId1" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout7.xml"/>']
        if s["type"] == "video":
            vid = s["id"]
            if vid not in meta:
                raise SystemExit(f"ERROR: falta el video {vid} en meta.json (¿lo renderizaste?)")
            m = meta[vid]
            for r in m["refs"]:
                if r not in REF:
                    raise SystemExit(f"ERROR: el video {vid} usa el recordatorio '{r}', que no está en 'refs'.")
            mp4n, jpgn = f"media{i}.mp4", f"image{i}.jpg"
            zout.write(m["mp4"], f"ppt/media/{mp4n}")
            zout.write(m["jpg"], f"ppt/media/{jpgn}")
            nvideos += 1
            xml = video_slide(f"{vid}.mp4", int(round(m["dur"] * 1000)), m["refs"])
            srels += [f'<Relationship Id="rId2" Type="http://schemas.microsoft.com/office/2007/relationships/media" Target="../media/{mp4n}"/>',
                      f'<Relationship Id="rId3" Type="{REL}/video" Target="../media/{mp4n}"/>',
                      f'<Relationship Id="rId4" Type="{REL}/image" Target="../media/{jpgn}"/>',
                      f'<Relationship Id="rId5" Type="{REL}/notesSlide" Target="../notesSlides/notesSlide{i}.xml"/>']
            notes = ["Texto nuevo en pantalla: " + " ".join(m["texts"])]
            if m["refs"]:
                notes += ["", "Recordatorio al pie:"] + ["• " + REF[r][0] + REF[r][1] for r in m["refs"]]
            if s.get("tip") or vid in TIPS:
                notes += ["", "Sugerencia: " + (s.get("tip") or TIPS[vid])]
            notes += ["", "Al terminar queda congelado; explique y avance con clic."]
        else:
            xml = slide_xml(LAYOUTS[s["type"]](s))
            srels.append(f'<Relationship Id="rId2" Type="{REL}/notesSlide" Target="../notesSlides/notesSlide{i}.xml"/>')
            notes = [s.get("notes", "")]
        zout.writestr(f"ppt/slides/slide{i}.xml", xml)
        zout.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", HDR + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(srels) + "</Relationships>")
        zout.writestr(f"ppt/notesSlides/notesSlide{i}.xml", notes_xml(notes))
        zout.writestr(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", HDR + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                      f'<Relationship Id="rId1" Type="{REL}/notesMaster" Target="../notesMasters/notesMaster1.xml"/>'
                      f'<Relationship Id="rId2" Type="{REL}/slide" Target="../slides/slide{i}.xml"/></Relationships>')
        rid = f"rId{1000 + i}"
        sld_ids.append(f'<p:sldId id="{255 + i}" r:id="{rid}"/>')
        new_rels.append(f'<Relationship Id="{rid}" Type="{REL}/slide" Target="slides/slide{i}.xml"/>')
        overrides.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
        overrides.append(f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>')

    pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", "<p:sldIdLst>" + "".join(sld_ids) + "</p:sldIdLst>", pres, flags=re.S)
    prels = prels.replace("</Relationships>", "".join(new_rels) + "</Relationships>")
    ct = ct.replace("</Types>", "".join(overrides) + "</Types>")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    n = len(spec["slides"])
    for name in zin.namelist():
        data = zin.read(name)
        if name == "[Content_Types].xml":
            data = ct.encode("utf8")
        elif name == "ppt/_rels/presentation.xml.rels":
            data = prels.encode("utf8")
        elif name == "ppt/presentation.xml":
            data = pres.encode("utf8")
        elif name == "docProps/core.xml":
            s = data.decode("utf8")
            s = re.sub(r"<dc:title>[^<]*</dc:title>", f"<dc:title>{escape(spec.get('title', ''))}</dc:title>", s)
            s = re.sub(r"(<dcterms:created[^>]*>)[^<]*", r"\g<1>" + now, s)
            s = re.sub(r"(<dcterms:modified[^>]*>)[^<]*", r"\g<1>" + now, s)
            data = s.encode("utf8")
        elif name == "docProps/app.xml":
            s = data.decode("utf8")
            s = re.sub(r"<Slides>\d+</Slides>", f"<Slides>{n}</Slides>", s)
            s = re.sub(r"<Notes>\d+</Notes>", f"<Notes>{n}</Notes>", s)
            s = re.sub(r"<MMClips>\d+</MMClips>", f"<MMClips>{nvideos}</MMClips>", s)
            data = s.encode("utf8")
        zout.writestr(name, data)
    zout.close()
except BaseException:
    zout.close()
    os.remove(OUT)
    raise
print(f"{n} diapositivas ({nvideos} con video) -> {OUT}")
