import re,base64,os,shutil
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(HERE)
NM=os.environ.get('NM',os.path.join(ROOT,'node_modules'))+'/'
SRC=os.environ.get('SRC',os.path.join(ROOT,'src','sounding.html'))
OUT=os.path.join(ROOT,'dist')   # temporary output: zip and staging copy, ignored by git
DOCS=os.path.join(ROOT,'docs')  # the published site, served by GitHub Pages
CNAME='sounding.saltshell.dev'  # custom domain, GitHub Pages reads it from docs/CNAME
src=open(SRC,encoding='utf-8').read()
LICENSE=open(os.path.join(ROOT,'LICENSE'),encoding='utf-8').read()  # root LICENSE is the only copy
_L=[('xlsx-js-style 1.2.0 (based on SheetJS)','Apache-2.0','xlsx-js-style/LICENSE'),
    ('pdfmake 0.2.7','MIT','pdfmake/LICENSE'),
    ('PDF.js (pdfjs-dist 3.11.174)','Apache-2.0','pdfjs-dist/LICENSE'),
    ('Tesseract.js 5.1.1','Apache-2.0','tesseract.js/LICENSE.md'),
    ('tesseract.js-core 5.1.1','Apache-2.0','tesseract.js-core/LICENSE'),
    ('Inter (font, via @fontsource)','OFL-1.1','@fontsource/inter/LICENSE'),
    ('Space Grotesk (font, via @fontsource)','OFL-1.1','@fontsource/space-grotesk/LICENSE')]
NOTICES='This software bundles the following third-party components.\n\nEnglish trained data (eng.traineddata, tessdata_best int) is from the Tesseract OCR project, licensed under Apache-2.0.\n\n'
for name,lic,f in _L:
    NOTICES+='='*72+'\n'+name+' — '+lic+'\n'+'='*72+'\n'+open(NM+f,encoding='utf-8').read().strip()+'\n\n'

FILES={ # basename -> node_modules path
 'xlsx.bundle.js':'xlsx-js-style/dist/xlsx.bundle.js',
 'pdfmake.min.js':'pdfmake/build/pdfmake.min.js','vfs_fonts.js':'pdfmake/build/vfs_fonts.js',
 'pdf.min.js':'pdfjs-dist/build/pdf.min.js','pdf.worker.min.js':'pdfjs-dist/build/pdf.worker.min.js',
 'tesseract.min.js':'tesseract.js/dist/tesseract.min.js','tesseract-worker.min.js':'tesseract.js/dist/worker.min.js',
 'tesseract-core-simd-lstm.wasm.js':'tesseract.js-core/tesseract-core-simd-lstm.wasm.js',
 'eng.traineddata.b64.txt':'@tesseract.js-data/eng/4.0.0_best_int/eng.traineddata.gz'}
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/online/lib')
for b,pth in FILES.items():
    if b.endswith('.b64.txt'): open(OUT+'/online/lib/'+b,'w').write(base64.b64encode(open(NM+pth,'rb').read()).decode())
    else: shutil.copy(NM+pth,OUT+'/online/lib/'+b)
def safe(js): return js.replace('</script','<\\/script').replace('<!--','<\\!--')
blocks=[]
for b,pth in FILES.items():
    if b.endswith('.b64.txt'):
        blocks.append(f'<script type="text/plain" data-lib="{b}">{base64.b64encode(open(NM+pth,"rb").read()).decode()}</script>')
    else:
        blocks.append(f'<script type="text/plain" data-lib="{b}">{safe(open(NM+pth,encoding="utf-8").read())}</script>')
fonts=[('Inter',400,'inter'),('Inter',500,'inter'),('Inter',600,'inter'),('Space Grotesk',500,'space-grotesk'),('Space Grotesk',600,'space-grotesk')]
ff=[]
for fam,w,pk in fonts:
    for sub,rng in [('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'),('latin-ext','U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20CF,U+2113,U+2C60-2C7F,U+A720-A7FF')]:
        b=base64.b64encode(open(f'{NM}@fontsource/{pk}/files/{pk}-{sub}-{w}-normal.woff2','rb').read()).decode()
        ff.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}")
# Online version: the same fonts as files in lib/fonts/ instead of Google Fonts,
# so opening the page sends nothing to a third party.
os.makedirs(OUT+'/online/lib/fonts')
css=[]
for fam,w,pk in fonts:
    for sub,rng in [('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'),('latin-ext','U+0100-024F,U+0259,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20CF,U+2113,U+2C60-2C7F,U+A720-A7FF')]:
        fn=f'{pk}-{sub}-{w}-normal.woff2'
        shutil.copy(f'{NM}@fontsource/{pk}/files/{fn}',OUT+'/online/lib/fonts/'+fn)
        css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url({fn}) format('woff2');unicode-range:{rng}}}")
open(OUT+'/online/lib/fonts/fonts.css','w').write('\n'.join(css)+'\n')
onl=re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n','<link rel="stylesheet" href="lib/fonts/fonts.css">\n',src,count=1)
assert onl!=src and 'fonts.googleapis' not in onl
open(OUT+'/online/index.html','w',encoding='utf-8').write(onl)
off=re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n','<style>'+''.join(ff)+'</style>\n',src,count=1)
assert off!=src
off=off.replace('<title>Sounding tablosu</title>','<title>Sounding tablosu (offline)</title>')
off=off.replace('</body></html>','\n'.join(blocks)+'\n<!--\n'+LICENSE.replace('--','—')+'\n'+NOTICES.replace('--','—')+'\n-->\n</body></html>')
open(OUT+'/Sounding offline.html','w',encoding='utf-8').write(off)
print('offline MB',round(len(off)/1e6,2),' online lib MB',round(sum(os.path.getsize(OUT+'/online/lib/'+f) for f in os.listdir(OUT+'/online/lib'))/1e6,2))

shutil.copy(OUT+'/Sounding offline.html',OUT+'/online/Sounding-offline.html')
open(OUT+'/online/.nojekyll','w').write('')
open(OUT+'/online/LICENSE','w',encoding='utf-8').write(LICENSE)
open(OUT+'/online/THIRD-PARTY-NOTICES.txt','w',encoding='utf-8').write(NOTICES)
open(OUT+'/online/CNAME','w').write(CNAME)
# Keep the root copy of the notices in step with the published one.
open(os.path.join(ROOT,'THIRD-PARTY-NOTICES.txt'),'w',encoding='utf-8').write(NOTICES)
# Replace docs/ with a fresh copy of the staging folder.
# Safety: only ever delete the folder named docs inside this repo.
assert os.path.basename(DOCS)=='docs' and os.path.dirname(DOCS)==ROOT
shutil.rmtree(DOCS,ignore_errors=True)
shutil.copytree(OUT+'/online',DOCS)
print('docs/ written:',sum(len(f) for _,_,f in os.walk(DOCS)),'files')
shutil.make_archive(OUT+'/sounding-github','zip',OUT+'/online')
print('zip MB',round(os.path.getsize(OUT+'/sounding-github.zip')/1e6,2))
