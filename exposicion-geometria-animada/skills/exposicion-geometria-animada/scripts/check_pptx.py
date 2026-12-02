"""Structural checks: every XML part parses, every relationship target exists,
every part has a content type, slide ids unique."""
import sys, zipfile, re, posixpath
from xml.dom import minidom
z = zipfile.ZipFile(sys.argv[1])
names = set(z.namelist())
bad = 0
ct = z.read("[Content_Types].xml").decode()
defaults = set(re.findall(r'Default Extension="([^"]+)"', ct))
overrides = set(re.findall(r'Override PartName="([^"]+)"', ct))
for n in names:
    if n.endswith((".xml", ".rels")):
        try:
            minidom.parseString(z.read(n))
        except Exception as e:
            print("XML ERROR", n, e); bad += 1
    if not n.endswith("/") and n != "[Content_Types].xml":
        ext = n.rsplit(".", 1)[-1]
        if "/" + n not in overrides and ext not in defaults:
            print("NO CONTENT TYPE", n); bad += 1
for o in overrides:
    if o[1:] not in names:
        print("OVERRIDE WITHOUT PART", o); bad += 1
for n in names:
    if n.endswith(".rels"):
        base = posixpath.dirname(posixpath.dirname(n))
        for tgt, mode in re.findall(r'Target="([^"]+)"(?:\s+TargetMode="(\w+)")?', z.read(n).decode()):
            if mode == "External" or tgt.startswith("http"):
                continue
            p = posixpath.normpath(posixpath.join(base, tgt)) if not tgt.startswith("/") else tgt[1:]
            if p not in names:
                print("MISSING TARGET", n, tgt); bad += 1
pres = z.read("ppt/presentation.xml").decode()
ids = re.findall(r'<p:sldId id="(\d+)"', pres)
print("slides:", len(ids), "unique ids:", len(set(ids)) == len(ids))
print("media:", len([n for n in names if n.startswith("ppt/media/")]))
print("problems:", bad)
