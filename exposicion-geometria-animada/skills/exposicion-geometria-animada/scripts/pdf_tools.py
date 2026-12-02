"""Herramientas para leer el libro (cualquier PDF).

    python pdf_tools.py info   LIBRO.pdf
        Número de páginas, si tiene texto o es escaneado, y el índice (si lo trae).
    python pdf_tools.py buscar LIBRO.pdf "Teorema 6\\.1|Thales"
        Busca una expresión regular; muestra página del PDF y contexto.
    python pdf_tools.py paginas LIBRO.pdf 149,150,151 CARPETA
        Imprime el texto de esas páginas y guarda CARPETA/pag_N.png para ver figuras.

Las páginas son las del PDF (empiezan en 1), que suelen no coincidir con la
numeración impresa del libro: usa `buscar` para encontrar el desfase.
"""
import os, re, sys
import pymupdf

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def info(path):
    d = pymupdf.open(path)
    sample = range(0, d.page_count, max(1, d.page_count // 15))
    chars = sum(len(d[i].get_text().strip()) for i in sample)
    print(f"páginas: {d.page_count}")
    print(f"texto promedio por página (muestra): {chars // max(1, len(sample))} caracteres")
    if chars // max(1, len(sample)) < 80:
        print("PARECE ESCANEADO: hace falta OCR antes de buscar (ver SKILL.md).")
    toc = d.get_toc()
    if toc:
        print("índice del PDF:")
        for lvl, title, page in toc[:120]:
            print("  " * (lvl - 1) + f"- {title}  (pág. PDF {page})")


def buscar(path, pattern, ctx=220, maxhits=40):
    d = pymupdf.open(path)
    pat = re.compile(pattern, re.I)
    n = 0
    for i, p in enumerate(d):
        t = p.get_text()
        for m in pat.finditer(t):
            s = max(0, m.start() - ctx)
            print(f"--- pág. PDF {i + 1}: …{t[s:m.end() + ctx].replace(chr(10), ' ')}…")
            n += 1
            if n >= maxhits:
                print("(más resultados omitidos)")
                return


def paginas(path, pages, outdir):
    d = pymupdf.open(path)
    os.makedirs(outdir, exist_ok=True)
    for n in pages:
        p = d[n - 1]
        print(f"===== pág. PDF {n} =====")
        print(p.get_text())
        out = os.path.join(outdir, f"pag_{n}.png")
        p.get_pixmap(dpi=110).save(out)
        print(f"[imagen: {out}]")


if __name__ == "__main__":
    cmd, path = sys.argv[1], sys.argv[2]
    if cmd == "info":
        info(path)
    elif cmd == "buscar":
        buscar(path, sys.argv[3])
    elif cmd == "paginas":
        pages = []
        for part in sys.argv[3].split(","):
            if "-" in part:
                a, b = part.split("-"); pages += list(range(int(a), int(b) + 1))
            else:
                pages.append(int(part))
        paginas(path, pages, sys.argv[4] if len(sys.argv) > 4 else ".")
    else:
        sys.exit(__doc__)
