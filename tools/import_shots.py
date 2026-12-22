"""Take the before/after screenshots of the PDF import.

Usage (from the repo root, after `npm run build`):
    python3 tools/import_shots.py [folder]

Writes import-before.png, import-after.png and import-progress.png to
assets/en/ and assets/tr/, or to en/ and tr/ in the given folder. "Before" is
the published site of commit BEFORE, read from git. Both versions get the
same file: a made-up 15-page scan of one tank, built here with invented
values. Needs Firefox, LibreOffice (soffice) and pdftoppm. Everything else
lives in a temporary folder that is deleted at the end.
"""
import concurrent.futures, functools, http.server, io, os, shutil, subprocess, sys, tarfile, tempfile, threading, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bidi import Browser
from readme_shots import ASSETS, DOCS, LANGS, H, ROOT, Quiet, free_port, lo_profile, soffice

BEFORE = "f643f5a"
PAGES, ROWS = 15, 32
NAME = "SAMPLE FO 3S.pdf"


def scan_pdf(tmp, lo, rotated=(), pages=PAGES):
    """One invented tank on 15 scanned pages. Pages in `rotated` lie sideways."""
    trims = [1, 0, -1, -2]
    top = pages * ROWS
    body = ""
    for p in range(pages):
        rows = ""
        for u in range(p * ROWS, (p + 1) * ROWS):
            v = [812.35 * ((top + 40 - u + t * 1.5) / (top + 40)) ** 1.04 for t in trims]
            rows += f"<tr><td>{u}</td>" + "".join(f"<td>{x:.2f}</td>" for x in v) + "</tr>"
        body += (f'<div><p{" style='page-break-before:always'" if p else ""}>SAMPLE YARD No.0000 &nbsp; SHEET_{p + 1}</p>'
                 "<p>NOT A REAL SHIP</p><table><tr><th>ULLAGE (cm)</th>" +
                 "".join(f"<th>TRIM {t}</th>" for t in trims) + f"</tr>{rows}</table></div>")
    src = os.path.join(tmp, "scan.html")
    open(src, "w", encoding="utf-8").write(
        '<html><head><meta charset="utf-8"><style>@page{size:21cm 29.7cm;margin:1.5cm}table{border-collapse:collapse}td,th{padding:0 16px;text-align:right;font:11pt Arial}'
        f"p{{font:11pt Arial;margin:0 0 6px}}</style></head><body>{body}</body></html>")
    soffice(lo, "pdf:writer_web_pdf_Export", src, tmp)
    subprocess.run(["pdftoppm", "-r", "200", "-gray", "-jpeg", os.path.join(tmp, "scan.pdf"), os.path.join(tmp, "scan")], check=True)
    jpgs = sorted(f for f in os.listdir(tmp) if f.startswith("scan-") and f.endswith(".jpg"))
    if len(jpgs) != pages:
        sys.exit(f"sample PDF has {len(jpgs)} pages, expected {pages}")
    out = os.path.join(tmp, NAME)
    image_pdf([open(os.path.join(tmp, j), "rb").read() for j in jpgs], out, rotated)
    return out


def jpeg_size(b):
    i = 2
    while b[i + 1] not in (0xC0, 0xC1, 0xC2):
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")


def image_pdf(images, path, rotated=()):
    """Write a PDF that holds only one picture per page, like a scanner does."""
    objs = [b"<</Type/Catalog/Pages 2 0 R>>", b""]
    kids = []
    for n, img in enumerate(images, 1):
        w, h = jpeg_size(img)
        side = n in rotated
        box = "842 595" if side else "595 842"
        cm = b"q 0 595 -842 0 842 0 cm /I Do Q" if side else b"q 595 0 0 842 0 0 cm /I Do Q"
        k = len(objs) + 1
        kids.append(f"{k} 0 R")
        objs += [f"<</Type/Page/Parent 2 0 R/MediaBox[0 0 {box}]/Contents {k + 1} 0 R/Resources<</XObject<</I {k + 2} 0 R>>>>>>".encode(),
                 b"<</Length %d>>stream\n%s\nendstream" % (len(cm), cm),
                 (f"<</Type/XObject/Subtype/Image/Width {w}/Height {h}/ColorSpace/DeviceGray/BitsPerComponent 8"
                  f"/Filter/DCTDecode/Length {len(img)}>>stream\n").encode() + img + b"\nendstream"]
    objs[1] = f"<</Type/Pages/Count {len(images)}/Kids[{' '.join(kids)}]>>".encode()
    b, at = io.BytesIO(), []
    b.write(b"%PDF-1.4\n")
    for i, o in enumerate(objs, 1):
        at.append(b.tell())
        b.write(b"%d 0 obj\n%s\nendobj\n" % (i, o))
    x = b.tell()
    b.write(b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1) + b"".join(b"%010d 00000 n \n" % a for a in at))
    b.write(b"trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, x))
    open(path, "wb").write(b.getvalue())


def serve(folder):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=folder))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


def start(b, url, lang, name=NAME):
    """Open the app, log every progress text and hand it the PDF."""
    b.go(url)
    b.js(H + "await ready();" + ("$('#lang').click();await sleep(400);" if lang == "en" else "") + f"""
      window.LOG=[];const add=()=>{{const pg=$('#pg'),t=pg&&!pg.hidden?$('#pgt').textContent+' | '+$('#pgb i').style.width:$('#toast').textContent;if(LOG[LOG.length-1]!==t)LOG.push(t)}};
      new MutationObserver(add).observe(document.body,{{subtree:true,childList:true,characterData:true,attributes:true}});
      location.hash='#tablolar';await sleep(400);
      const f=new File([await (await fetch({name!r})).blob()],{name!r},{{type:'application/pdf'}});
      const dt=new DataTransfer();dt.items.add(f);const i=$('#file');i.files=dt.files;i.dispatchEvent(new Event('change',{{bubbles:true}}));return 1""")


def wait(b, cond, limit=900):
    end = time.time() + limit
    while time.time() < end:
        if b.js(f"return !!({cond})"):
            return
        time.sleep(0.15)
    raise RuntimeError("timeout: " + cond)


REVIEW = "!document.querySelector('#rv').hidden"


def shots(url, lang, out, tmp, old):
    """One version in one language: import the PDF, add the tables, show the tank list."""
    b = Browser(os.path.join(tmp, f"ff-{lang}-{'old' if old else 'new'}"), size=(1000, 900), port=free_port())
    try:
        start(b, url, lang)
        if not old:
            wait(b, "/6\\/15/.test(document.querySelector('#pgt').textContent)&&parseFloat(document.querySelector('#pgb i').style.width)>35")
            b.shot(f"{out}/import-progress.png", *b.js(H + "return box($('#pg'),16,false)"))
        wait(b, REVIEW)
        n = b.js("return document.querySelectorAll('#rvl .rc').length")
        b.js(H + "$('#rva').click();await sleep(400);await notoast();return 1")
        b.shot(f"{out}/import-{'before' if old else 'after'}.png", *b.js(H + "const r=box($('.tg'),12,false);r[3]=Math.min(r[3],620);return r"))
        return f"{lang} {'before' if old else 'after'}: {n} tables"
    finally:
        b.close()


def main():
    outroot = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ASSETS
    tmp = tempfile.mkdtemp(prefix="sounding-import-")
    servers = []
    try:
        old = subprocess.run(["git", "-C", ROOT, "archive", BEFORE, "docs"], check=True, stdout=subprocess.PIPE).stdout
        tarfile.open(fileobj=io.BytesIO(old)).extractall(os.path.join(tmp, "old"), filter="data")
        shutil.copytree(DOCS, os.path.join(tmp, "new"))
        pdf = scan_pdf(tmp, lo_profile(tmp))
        urls = []
        for d in [os.path.join(tmp, "old", "docs"), os.path.join(tmp, "new")]:
            shutil.copy(pdf, d)
            srv, url = serve(d)
            servers.append(srv)
            urls.append(url)
        for lang in LANGS:
            os.makedirs(os.path.join(outroot, lang), exist_ok=True)
        with concurrent.futures.ThreadPoolExecutor(4) as ex:
            jobs = [ex.submit(shots, urls[0 if old else 1], lang, os.path.join(outroot, lang), tmp, old)
                    for lang in LANGS for old in (True, False)]
            for j in jobs:
                print(j.result())
    finally:
        for s in servers:
            s.shutdown()
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
