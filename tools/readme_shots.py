"""Take the README screenshots from docs/ in English and Turkish.

Usage (from the repo root, after `npm run build`):
    python3 tools/readme_shots.py

Writes assets/en/*.png and assets/tr/*.png. Needs Firefox, LibreOffice
(soffice) and pdftoppm. Everything else (copy of docs/, sample PDF, Excel
file, browser and LibreOffice profiles) lives in a temporary folder that is
deleted at the end, so nothing from the user's own browser is used and no
sample file ends up in the repo.

Only the program's own sample data and a made-up "SAMPLE FO 3S" table are
shown. The app is driven through its UI, as a user would.
"""
import base64, functools, http.server, os, shutil, socket, subprocess, sys, tempfile, threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bidi import Browser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
ASSETS = os.path.join(ROOT, "assets")
LANGS = ["en", "tr"]

# Helpers that run inside the page
H = """const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const setv=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))};
const box=(e,pad=0,full=true)=>{const r=e.getBoundingClientRect();return full?[0,Math.max(0,Math.round(r.top+scrollY-pad)),1280,Math.round(r.height+2*pad)]:[Math.round(r.left+scrollX-pad),Math.max(0,Math.round(r.top+scrollY-pad)),Math.round(r.width+2*pad),Math.round(r.height+2*pad)]};
const notoast=async()=>{$('#toast').classList.remove('on');await sleep(400)};
const row=name=>$$('#groups tr').find(r=>r.textContent.includes(name));
const ready=async()=>{for(let i=0;i<50&&!$('#groups .grp');i++)await sleep(100);await sleep(400)};
"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def sample_pdf(tmp, lo_profile):
    """A made-up calibration table, clearly marked as a sample."""
    trims = [1, 0, -1, -2, -3]
    rows = []
    for u in range(0, 1201, 50):
        r = [u]
        for t in trims:
            v = round(612 * (max(0, 1250 - u + t * 4) / 1250) ** 1.05, 2)
            if v == int(v):
                v += 0.01  # the app shows whole numbers without decimals
            r.append(v)
        rows.append(r)
    head = "".join(f"<th>TRIM {t:+g} m</th>".replace("+0", "0") for t in trims)
    body = "".join("<tr>" + "".join(f"<td>{v:.2f}</td>" if i else f"<td>{v}</td>" for i, v in enumerate(r)) + "</tr>" for r in rows)
    html = ('<html><head><meta charset="utf-8"><style>td,th{border:1px solid #000;padding:2px 8px;text-align:right;font:11pt Arial}'
            'table{border-collapse:collapse}</style></head><body>'
            '<h3>SAMPLE FO 3S - SAMPLE CALIBRATION TABLE (NOT A REAL SHIP)</h3>'
            f'<table><tr><th>ULLAGE (cm)</th>{head}</tr>{body}</table></body></html>')
    src = os.path.join(tmp, "SAMPLE-FO-3S.html")
    open(src, "w", encoding="utf-8").write(html)
    soffice(lo_profile, "pdf:writer_web_pdf_Export", src, tmp)
    return os.path.join(tmp, "SAMPLE-FO-3S.pdf")


def soffice(profile, fmt, src, outdir):
    subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{profile}", "--convert-to", fmt,
                    "--outdir", outdir, src], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


def lo_profile(tmp):
    """LibreOffice profile that recalculates formulas when it opens an xlsx file."""
    p = os.path.join(tmp, "lo")
    os.makedirs(os.path.join(p, "user"))
    open(os.path.join(p, "user", "registrymodifications.xcu"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">\n'
        '<item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse">'
        '<value>0</value></prop></item>\n</oor:items>\n')
    return p


def desktop(url, lang, out, tmp, rport):
    b = Browser(os.path.join(tmp, "ff-" + lang), size=(1280, 800), port=rport)
    try:
        b.go(url)
        b.js(H + "await ready();" + ("$('#lang').click();await sleep(400);" if lang == "en" else "") + "return 1")

        # Main screen: ROB summary and the first tank group
        b.shot(f"{out}/main.png", *b.js(H + "location.hash='#olcum';await sleep(500);const r=$('#groups .grp').getBoundingClientRect();return [0,0,1280,Math.round(r.bottom+scrollY+16)]"))

        # Reports: three noon reports on three days with falling ROB
        b.js(H + """location.hash='#olcum';await sleep(300);const date=$$('#v-olcum input').find(e=>e.type==='date');
          for(const [d,fo,mgo] of [['2026-12-10',295,289],['2026-12-11',330,300],['2026-12-12',362,311]]){setv(date,d);await sleep(150);
            setv(row('FO 1P').querySelector('[data-f=s]'),String(fo));setv(row('MGO TANK').querySelector('[data-f=s]'),String(mgo));await sleep(200);
            $('#rsave').click();await sleep(400)}return 1""")
        b.shot(f"{out}/reports.png", *b.js(H + """location.hash='#raporlar';await sleep(600);const c=$$('#rl .card');
          const t=c[0].getBoundingClientRect(),e=c[1].getBoundingClientRect();await notoast();return [0,Math.round(t.top+scrollY-10),1280,Math.round(e.bottom-t.top+18)]"""))

        # Bunker: free space check for an Ordered Quantity of 150 MT
        b.shot(f"{out}/bunker.png", *b.js(H + "location.hash='#bunker';await sleep(500);setv($('[data-b=ordered]'),'150');await sleep(800);await notoast();return box($('#bw section'),12)"))

        # Excel: catch the file the Excel button makes instead of downloading it
        x = b.js(H + """let blob=null;const oc=URL.createObjectURL;URL.createObjectURL=o=>{blob=o;return oc.call(URL,o)};
          const ac=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(!this.download)return ac.call(this)};
          location.hash='#olcum';await sleep(300);$('#bx').click();for(let i=0;i<60&&!blob;i++)await sleep(250);
          URL.createObjectURL=oc;HTMLAnchorElement.prototype.click=ac;if(!blob)return null;
          const u8=new Uint8Array(await blob.arrayBuffer());let s='';for(let i=0;i<u8.length;i+=32768)s+=String.fromCharCode(...u8.subarray(i,i+32768));return btoa(s)""")
        xlsx = os.path.join(tmp, f"excel-{lang}.xlsx")
        open(xlsx, "wb").write(base64.b64decode(x))

        # Import: load the sample PDF and show the review screen
        b.shot(f"{out}/import.png", *b.js(H + """location.hash='#tablolar';await sleep(400);
          const f=new File([await (await fetch('SAMPLE-FO-3S.pdf')).blob()],'SAMPLE-FO-3S.pdf',{type:'application/pdf'});
          const dt=new DataTransfer();dt.items.add(f);const inp=$('#file');inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
          for(let i=0;i<80&&!$('#rvl > *');i++)await sleep(250);await sleep(600);await notoast();return box($('.rvb'),0,false)"""))
    finally:
        b.close()
    return xlsx


def phone(base, lang, out, tmp, rport):
    """The app inside a 390 px wide iframe, rendered at 2x like a phone screen."""
    b = Browser(os.path.join(tmp, "ffp-" + lang), size=(800, 900), dpr=2, port=rport)
    try:
        b.go(base + "phone.html")
        b.js("""const sleep=ms=>new Promise(r=>setTimeout(r,ms));const f=document.getElementById('f');
          for(let i=0;i<50&&!(f.contentDocument&&f.contentDocument.querySelector('#groups .grp'));i++)await sleep(200);await sleep(500);
          const st=f.contentDocument.createElement('style');st.textContent='*{scrollbar-width:none!important}';f.contentDocument.head.append(st);await sleep(150);""" +
             ("f.contentDocument.getElementById('lang').click();await sleep(500);" if lang == "en" else "") + "return 1")
        b.shot(f"{out}/phone.png", 0, 0, 390, 720)
    finally:
        b.close()


def excel_png(xlsx, out, tmp, lo):
    """First sheet (ROB) as LibreOffice renders it, 1280 px wide."""
    d = os.path.join(tmp, "xl-" + os.path.basename(out))
    os.makedirs(d)
    soffice(lo, 'pdf:calc_pdf_Export:{"SinglePageSheets":{"type":"boolean","value":"true"}}', xlsx, d)
    pdf = os.path.join(d, os.path.splitext(os.path.basename(xlsx))[0] + ".pdf")
    subprocess.run(["pdftoppm", "-png", "-f", "1", "-l", "1", "-scale-to-x", "1280", "-scale-to-y", "-1", pdf, os.path.join(d, "x")], check=True)
    shutil.move(os.path.join(d, "x-1.png"), os.path.join(out, "excel.png"))


def main():
    for tool in ["firefox", "soffice", "pdftoppm"]:
        if not shutil.which(tool):
            sys.exit(f"{tool} not found")
    tmp = tempfile.mkdtemp(prefix="sounding-shots-")
    try:
        site = os.path.join(tmp, "site")
        shutil.copytree(DOCS, site)
        lo = lo_profile(tmp)
        shutil.copy(sample_pdf(tmp, lo), site)
        open(os.path.join(site, "phone.html"), "w").write(
            '<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0}iframe{border:0;width:390px;height:844px;display:block}</style>'
            '<iframe id="f" src="index.html"></iframe>')
        port, rport = free_port(), free_port()
        handler = functools.partial(Quiet, directory=site)
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{port}/"
        try:
            for lang in LANGS:
                out = os.path.join(ASSETS, lang)
                os.makedirs(out, exist_ok=True)
                xlsx = desktop(base, lang, out, tmp, rport)
                phone(base, lang, out, tmp, rport)
                excel_png(xlsx, out, tmp, lo)
                print(lang, sorted(os.listdir(out)))
        finally:
            srv.shutdown()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
