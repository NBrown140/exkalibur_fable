import markdown, os, re, sys, subprocess, pathlib
src=pathlib.Path(sys.argv[1]).resolve(); out=pathlib.Path(sys.argv[2]).resolve()
htmlpath=pathlib.Path(sys.argv[3]).resolve() if len(sys.argv)>3 else out.with_suffix('.html')
md=src.read_text()
m=re.search(r'^# (.+)$',md,re.M); title=m.group(1).strip() if m else src.stem
html=markdown.markdown(md,extensions=['tables','fenced_code','md_in_html'])
# un lien vers un fichier du dossier (01_….md, F05_….md) pointe, dans la page HTML, vers sa page HTML (pour un navigateur) ;
# dans le PDF, il devient plus bas un lien GoToR relatif vers son PDF (Aperçu, Safari, Acrobat)
html=re.sub(r'href="([0-9A-Z][^"/:#]*?)\.md(#[^"]*)?"',r'href="travail/html/\1.html\2"',html)
# tableau « Éléments utilisables » : chaque ligne prend la classe local ou transversal selon sa source (2e colonne), avec une légende
LEGENDE='<p class="legende-elements"><span class="cle local"></span>propre à l\'énigme : texte, enluminure, indice <span class="cle transversal"></span>transversal : un fil qui relie plusieurs énigmes</p>'
def marquer_elements(m):
    t=m.group(0)
    if not re.search(r'<th>Élément</th>\s*<th>Source</th>',t): return t
    t=re.sub(r'<tr>(\s*<td>(?:(?!</td>).)*</td>\s*<td>)(transversal)?',
             lambda r:f'<tr class="{"transversal" if r.group(2) else "local"}">{r.group(1)}{r.group(2) or ""}',t,flags=re.S)
    return LEGENDE+t.replace('<table>','<table class="elements">',1)
html=re.sub(r'<table>.*?</table>',marquer_elements,html,flags=re.S)
# les signes du zodiaque en glyphe de texte, pas en emoji
html=re.sub('([\u2648-\u2653])(?!\ufe0e)','\\1\ufe0e',html)
base=src.parent.as_uri()+'/'
css="""
@page { size: A4; margin: 16mm 14mm 18mm; @bottom-center { content: counter(page) " / " counter(pages); font-family: Helvetica, Arial, sans-serif; font-size: 8.5pt; color: #777; } }
@page :first { @bottom-center { content: none; } }
body { font-family: Helvetica, Arial, sans-serif; font-size: 10.5pt; line-height: 1.38; color:#111; }
h1 { font-size: 22pt; margin-top:0; } h2 { font-size: 16pt; margin-top: 26pt; border-bottom: 2px solid #b8860b; padding-bottom:3pt; page-break-after: avoid; }
h3 { font-size: 12.5pt; margin-top: 16pt; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; margin: 8pt 0; page-break-inside: auto; }
th, td { border: 1px solid #999; padding: 3pt 5pt; vertical-align: top; } th { background: #f1e9d2; }
tr { page-break-inside: avoid; }
img { max-width: 100%; max-height: 185mm; display:block; margin: 8pt auto; page-break-inside: avoid; }
em { color:#444; } blockquote { border-left: 3px solid #b8860b; margin: 8pt 0; padding: 2pt 10pt; color:#333; background:#faf6ea; }
code { font-family: Menlo, monospace; font-size: 9pt; background:#f3f3f3; padding: 0 2pt; }
hr { border:0; border-top:1px solid #ccc; margin: 14pt 0; }
.pb { break-before: page; page-break-before: always; height: 0; }
img[alt^="Enluminure"] { max-height: 125mm; }
img[alt^="Clochers"] { max-height: 55mm; }
img[alt^="Le plateau"] { max-height: 86mm; }
img[alt="Les 4 C"] { max-height: 136mm; }
img[alt^="Le frontispice"] { max-height: 48mm; }
img[alt^="L'épée posée"] { max-height: 150mm; }
img[alt^="Les deux créatures"] { max-height: 60mm; }
img[alt^="Enluminure 11 : les quatre"] { max-height: 105mm; }
img[alt^="Carte 3"] { max-height: 225mm; width: 100%; }
img[alt^="Enluminure 9 : la Tour"] { max-height: 75mm; }
img[alt^="Le ciel de l'enluminure 9"] { max-height: 80mm; }
img[alt="Carte détail"] { max-height: 120mm; }
img[alt^="Les heures de la parabole"] { max-height: 88mm; }
img[alt^="L'aube vue"] { max-height: 100mm; }
img[alt^="Le préambule"] { max-height: 110mm; }
img[alt^="Le chemin de pierres"] { max-height: 95mm; }
img[alt^="La rose des vents"] { max-height: 70mm; }
img[alt^="Les lettrines"] { max-height: 120mm; }
img[alt^="La garde de l'épée"] { max-height: 60mm; }
h3 + p, h3 + ul { page-break-before: avoid; }
.sous-titre { font-size: 11pt; color:#444; margin-top:-6pt; }
.solution { border: 2px solid #2e6b3a; background:#f2f7f0; padding: 6pt 12pt; margin: 10pt 0; page-break-inside: avoid; }
.solution p { margin: 4pt 0; } .solution ul { margin: 4pt 0; padding-left: 16pt; }
.solution table { background: white; }
.fiche { display:flex; align-items:center; gap:10pt; margin: 4pt 0 12pt; padding: 5pt 8pt; border: 1px solid #e0d4ad; background:#faf6ea; page-break-inside: avoid; }
.fiche img { width: 19mm; height: 19mm; margin: 0; border: 1px solid #c9b98a; }
.fiche p { margin: 2pt 0; font-size: 10pt; color:#333; }
.pastille { display:inline-block; width: 8pt; height: 8pt; border-radius: 50%; border: 1px solid #777; vertical-align: -0.5pt; margin: 0 1pt; }
.legende-elements { font-size: 8.4pt; color:#555; margin: 4pt 0 -2pt; }
.cle { display:inline-block; width: 11pt; height: 8pt; vertical-align: -0.5pt; margin-right: 3pt; }
.cle.local { background:#fdf9ee; border-left: 3px solid #c9a227; } .cle.transversal { background:#edf2f8; border-left: 3px solid #6f8bb3; margin-left: 10pt; }
table.elements tr.local td { background:#fdf9ee; } table.elements tr.local td:first-child { border-left: 3px solid #c9a227; }
table.elements tr.transversal td { background:#edf2f8; } table.elements tr.transversal td:first-child { border-left: 3px solid #6f8bb3; }
img[alt^="Carte sommaire"] { max-height: 215mm; }
p:has(> img) { break-after: avoid; page-break-after: avoid; }
"""
doc=f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><base href="{base}"><title>{title}</title><style>{css}</style></head><body>{html}</body></html>'
htmlpath.parent.mkdir(parents=True,exist_ok=True); htmlpath.write_text(doc)
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
r=subprocess.run([chrome,'--headless=new','--disable-gpu','--no-pdf-header-footer','--run-all-compositor-stages-before-draw','--virtual-time-budget=20000',f'--print-to-pdf={out}',htmlpath.as_uri()],capture_output=True,text=True,timeout=180)
print(r.returncode, r.stderr[-600:]); print(out, out.stat().st_size if out.exists() else 'NO PDF')
# Chrome écrit ces liens en URL absolues file:///…/travail/html/X.html, que les lecteurs PDF bloquent ou cassent
# quand le dossier bouge : on les remplace par des liens GoToR vers X.pdf, relatifs au dossier du PDF
if out.exists():
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, TextStringObject, DictionaryObject, ArrayObject, NumberObject
    w=PdfWriter(clone_from=PdfReader(out)); n=0
    for page in w.pages:
        for a in page.get('/Annots') or []:
            a=a.get_object(); act=a.get('/A')
            act=act.get_object() if act else None
            if not act or act.get('/S')!='/URI': continue
            lien=re.match(r'file://.*/travail/html/([^/#]+)\.html(?:#.*)?$',str(act['/URI']))
            if not lien: continue
            a[NameObject('/A')]=DictionaryObject({NameObject('/S'):NameObject('/GoToR'),NameObject('/F'):TextStringObject(lien.group(1)+'.pdf'),
                                                  NameObject('/D'):ArrayObject([NumberObject(0),NameObject('/Fit')])})
            n+=1
    if n:
        tmp=out.with_suffix('.tmp.pdf'); w.write(tmp); tmp.replace(out); print(n,'liens GoToR', out.stat().st_size)
