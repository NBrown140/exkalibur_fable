# Carte d'Europe du résumé en deux pages : la lame, les trois poses de la garde, l'étalon de 341 km,
# la croisée, l'Écosse et l'ultime traversée. Chaque tracé porte le numéro de son énigme.
# Usage : python3 carte_resume.py   → images/carte_resume_europe.jpg
import io, sys, time, urllib.request
from PIL import Image
_argv = sys.argv; sys.argv = sys.argv[:1]
import cartes_explication as ce
from cartes_explication import Map, P, C, carto
sys.argv = _argv

def get(u):
    for k in range(3):
        try:
            r = urllib.request.Request(u, headers={'User-Agent': 'carte-statique-script/1.0'})
            return Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=60).read())).convert('RGB')
        except Exception as e:
            print('retry', k, e, file=sys.stderr); time.sleep(1)
    return Image.new('RGB', (256, 256), 'white')
ce.get = get

GRIS = '#555555'

def badge(m, lat, lon, t, c, r=34):
    x, y = m.px(lat, lon)
    m.d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline='white', width=4)
    f = ce.F(40, True); w = m.d.textlength(t, font=f)
    m.d.text((x - w / 2, y - 24), t, font=f, fill='white')

def europe():
    m = Map(carto, 7, 38.9, 58.3, -8.7, 9.3, 256)
    # éclaircit le fond pour que les tracés ressortent
    m.im = Image.blend(m.im, Image.new('RGB', m.im.size, 'white'), 0.35); m.d = ce.ImageDraw.Draw(m.im)
    # la lame, fixe
    m.line([P['valence'], P['urquhart']], C['e1'], 8, dash=(26, 16))
    # l'étalon de 341 km : les 4 C, puis Tour de Londres → Battle → Sainte-Chapelle
    m.line([P['clermont'], P['cluny'], P['citeaux'], P['clairvaux']], C['e6'], 9)
    m.line([P['tourlondres'], P['battle'], P['stechapelle']], C['e6'], 7, dash=(16, 12))
    # le royaume, la croisée, l'Écosse, Payns
    m.line([P['carnac'], P['stonehenge']], C['e5'], 8)
    m.line([P['camors'], P['chartres']], C['e9'], 8)
    m.line([P['eilean'], P['machrie']], C['e10'], 9)
    m.line([P['stechapelle'], P['payns']], C['e8'], 6)
    # les trois poses de la garde, puis l'ultime traversée
    m.line([P['leon'], P['montsegur']], C['e1'], 16)
    m.line([P['tintagel'], P['silchester'], P['tourlondres']], C['e4'], 16)
    m.line([P['stechapelle'], P['rennes'], P['lorient']], C['e7'], 16)
    m.line([P['stpalais'], P['avalon']], C['e11'], 16)
    fs = 46
    def pt(k, label, dx, dy, c='black', r=10, bold=False): m.mark(*P[k], label, c, r, fs, dx, dy, bold=bold)
    pt('leon', 'León', -130, 18); pt('montsegur', 'Montségur', 16, -52)
    pt('valence', 'Valence (pommeau)', 20, -18); pt('urquhart', 'Urquhart (pointe)', 22, -22)
    pt('tintagel', 'Tintagel', -215, 10); pt('silchester', '', 0, 0, r=8)
    pt('tourlondres', 'Londres', 20, -50); pt('battle', '', 0, 0, GRIS, 7)
    pt('stechapelle', 'Sainte-Chapelle', 22, -46); pt('rennes', 'Rennes', -40, -92); pt('lorient', 'Lorient', -185, 14)
    pt('stonehenge', 'Stonehenge', -290, -70, GRIS); pt('carnac', 'Carnac', -110, 50, GRIS)
    pt('camors', '', 0, 0, r=11); pt('chartres', 'Chartres', -40, 22)
    pt('clermont', 'Clermont', -235, -6, GRIS); pt('cluny', 'Cluny', 20, -14, GRIS)
    pt('citeaux', 'Cîteaux', 20, -18, GRIS); pt('clairvaux', 'Clairvaux', 20, -28, GRIS)
    pt('lincoln', 'Lincoln', 18, -22, C['e8']); pt('payns', 'Payns', -70, 44, C['e8'])
    pt('eilean', 'Eilean Donan', -245, -74, GRIS); pt('machrie', 'Machrie Moor', -300, -6, GRIS)
    pt('stpalais', 'Saint-Palais', -300, -62, bold=True)
    m.mark(*P['avalon'], "tour d'Avalon", '#b8860b', 19, 54, -190, 38, star=True, bold=True)
    # les mots sur les tracés
    def mot(lat, lon, t, c, s=42, b=True): x, y = m.px(lat, lon); m.text(x, y, t, s, c, b)
    mot(41.9, -7.3, 'garde, pose 1 · 605 km', C['e1'])
    mot(54.6, -3.55, 'LAME', C['e1'], 50)
    mot(50.0, -6.6, 'pose 2 · 340 km', C['e4'])
    mot(49.35, -1.2, 'pose 3', C['e7'])
    mot(50.0, 1.5, '341 km', C['e6'])
    mot(47.35, 1.3, '4 C : 341 km', C['e6'])
    mot(49.3, -5.2, 'royaume', C['e5'])
    mot(47.55, -1.3, '341 km', C['e9'])
    mot(56.45, -8.4, '193,1 km', C['e10'])
    mot(43.82, 1.2, '193,1 × π = 606,7 km · cap 65°', C['e11'])
    # les numéros d'énigme
    for t, la, lo, c in (('1', 42.72, -1.9 - 1.6, 'e1'), ('1', 52.9, -3.38, 'e1'), ('4', 51.12, -2.2, 'e4'), ('5', 49.9, -2.33, 'e5'),
                         ('6', 50.15, 1.05, 'e6'), ('6', 46.85, 4.9, 'e6'), ('7', 48.55, 0.6, 'e7'), ('8', 48.63, 3.2, 'e8'),
                         ('9', 48.12, -0.9, 'e9'), ('10', 56.4, -5.42, 'e10'), ('11', 44.2, 1.9, 'e11')):
        badge(m, la, lo, t, C[c])
    badge(m, *P['tourlondres'], '2', '#444444', 30); badge(m, 50.36, -4.95, '3', '#444444', 30)
    m.scale(200)
    m.im.save(ce.OUT + 'carte_resume_europe.jpg', quality=88); print(m.im.size)

if __name__ == '__main__':
    europe()
