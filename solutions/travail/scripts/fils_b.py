# Figures des fils transversaux du groupe B (l'épée, les distances, les six C) pour 00_Intro.md.
# Lit les photos et écrit dans solutions/images/fils/ (<= 1 600 px, qualité 85).
# Usage : python3 fils_b.py [mesures] [crops] [poses] [sixc]
import math, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv = sys.argv; sys.argv = _argv[:1]   # cartes_explication exécute ses fonctions nommées sur la ligne de commande
import cartes_explication as ce
from cartes_explication import Map, carto, P, C, sph, G
sys.argv = _argv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PHOTOS = os.path.join(ROOT, 'Photos')
OUT = os.path.join(ROOT, 'solutions', 'images', 'fils')
os.makedirs(OUT, exist_ok=True)
ce.OUT = OUT + '/'   # les cartes de ce script vont dans images/fils/

P.update(chartreuse=(45.3647, 5.7930), sancerre=(47.3385, 2.7977))

def save(im, name, maxpx=1600):
    im = im.convert('RGB')
    if max(im.size) > maxpx:
        r = maxpx / max(im.size); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    im.save(os.path.join(OUT, name), quality=85); print(name, im.size)

# ---------- géométrie sphérique (R = 6 371,0088 km, comme sph) ----------
R = 6371.0088
def vec(p):
    la, lo = map(math.radians, p); return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def norm(a): n = math.sqrt(dot(a, a)); return tuple(x/n for x in a)
def ll(v): return (math.degrees(math.asin(v[2])), math.degrees(math.atan2(v[1], v[0])))
def inter(a, b, c, d, near):
    # intersection des grands cercles (a,b) et (c,d), la plus proche de near
    n1, n2 = cross(vec(a), vec(b)), cross(vec(c), vec(d)); x = norm(cross(n1, n2))
    cands = [ll(x), ll(tuple(-t for t in x))]; return min(cands, key=lambda p: sph(p, near))
def xtrack(a, b, p):
    # distance de p au grand cercle (a,b), en km
    n = norm(cross(vec(a), vec(b))); return abs(R * math.asin(dot(n, vec(p))))
def cap(a, b): return G.Inverse(a[0], a[1], b[0], b[1])['azi1'] % 360

def mesures():
    f = lambda k: f'{k:.1f}'
    print('garde E1 León → Montségur', f(sph(P['leon'], P['montsegur'])), 'km, cap', f'{cap(P["leon"],P["montsegur"]):.1f}')
    print('lame Valence → Urquhart', f(sph(P['valence'], P['urquhart'])), 'km, cap', f'{cap(P["valence"],P["urquhart"]):.1f}')
    print('193,1 × π =', f(193.1 * math.pi))
    print('Saint-Palais → château Bayard', f(sph(P['stpalais'], P['bayard'])), "; → tour d'Avalon", f(sph(P['stpalais'], P['avalon'])), 'cap', f'{cap(P["stpalais"],P["avalon"]):.2f}')
    print('Saint-Palais à la lame', f'{xtrack(P["valence"], P["urquhart"], P["stpalais"]):.2f}', 'km')
    print('Grande-Chartreuse à la traversée', f'{xtrack(P["stpalais"], P["avalon"], P["chartreuse"]):.2f}', 'km ; abscisse', f(sph(P['stpalais'], P['chartreuse'])))
    X1 = inter(P['leon'], P['montsegur'], P['valence'], P['urquhart'], P['croisement'])
    X4 = inter(P['tintagel'], P['westminster'], P['valence'], P['urquhart'], (51.07, -2.66))
    X7 = inter(P['stechapelle'], P['rennes'], P['valence'], P['urquhart'], (48.05, -1.97))
    for n, x in (('X1', X1), ('X4', X4), ('X7', X7)):
        print(n, f'{x[0]:.3f} {x[1]:.3f}', 'depuis Valence', f(sph(P['valence'], x)), 'km')
    print('Saint-Palais depuis Valence le long de la lame ≈', f(sph(P['valence'], P['stpalais'])), '; X1 → Saint-Palais', f(sph(X1, P['stpalais'])))
    print('X4 → Glastonbury Tor', f(sph(X4, (51.1444, -2.6986))))
    print('Tintagel → Tour de Londres', f(sph(P['tintagel'], P['tourlondres'])), '; Tintagel → Westminster', f(sph(P['tintagel'], P['westminster'])))
    print('Tintagel → Silchester', f(sph(P['tintagel'], P['silchester'])), '; 181 milia =', f(181 * 1.4815))
    chain = sph(P['clermont'], P['cluny']) + sph(P['cluny'], P['citeaux']) + sph(P['citeaux'], P['clairvaux'])
    print('4 C', f(chain), '; Tour → Sainte-Chapelle', f(sph(P['tourlondres'], P['stechapelle'])), '; Camors → Chartres', f(sph(P['camors'], P['chartres'])))
    print('X4 → X7', f(sph(X4, X7)), '; Stonehenge → Rennes', f(sph(P['stonehenge'], P['rennes'])), '; Tintagel → Lorient', f(sph(P['tintagel'], P['lorient'])), '; Tintagel → Camors', f(sph(P['tintagel'], P['camors'])))
    print('Montségur ↔ Rennes-le-Château', f(sph(P['montsegur'], P['rlc'])), '; 11 lieues de Paris =', f(11 * 3.248))
    print('666² pieds romains =', f(666**2 * 0.2957 / 1000), 'km ; 10 stades =', 10 * 185, 'm')
    print('Eilean Donan → Machrie Moor', f(sph(P['eilean'], P['machrie'])))
    print('Chartres au centre des 4 C', f(sph(P['chartres'], P['sancerre'])), '; rayons', [f(sph(P[k], P['sancerre'])) for k in ('clermont', 'cluny', 'citeaux', 'clairvaux')])
    print('traversée au centre des 4 C', f'{xtrack(P["stpalais"], P["avalon"], P["sancerre"]):.0f}', 'km')
    print('Grande-Chartreuse au centre', f(sph(P['chartreuse'], P['sancerre'])))
    print('Chartres → Grande-Chartreuse', f(sph(P['chartres'], P['chartreuse'])), 'cap', f'{cap(P["chartres"],P["chartreuse"]):.0f}')
    print('azimuts depuis le centre :', {k: f'{cap(P["sancerre"], P[k]):.0f}' for k in ('clermont', 'cluny', 'citeaux', 'clairvaux', 'chartres')})
    print('lame à Chartres', f'{xtrack(P["valence"], P["urquhart"], P["chartres"]):.0f}', '; lame à Clermont', f'{xtrack(P["valence"], P["urquhart"], P["clermont"]):.0f}')

def crops():
    # le pommeau peint (enluminure 1) et la fissure de la lame peinte (photo HD)
    im = Image.open(os.path.join(PHOTOS, 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg'))
    save(im.crop((1410, 1040, 1766, 1480)), 'epee_pommeau_peint.jpg', 900)
    im = Image.open(os.path.join(PHOTOS, 'epee_lame_fissure_hd.jpg'))
    save(im.crop((430, 60, 1120, 1990)), 'epee_fissure_lame.jpg', 1400)

def composites():
    # l'épée peinte : pommeau peint, pommeau réel, garde au calice (hauteurs alignées) ; la fissure, lame couchée
    IM = os.path.join(ROOT, 'solutions', 'images')
    a = Image.open(os.path.join(OUT, 'epee_pommeau_peint.jpg'))
    b = Image.open(os.path.join(IM, 'intro_epee_pommeau.jpg')).crop((150, 80, 1300, 800))
    c = Image.open(os.path.join(IM, 'e12_fable_planche_garde_calice.jpg'))
    H = 520; parts = [im.resize((round(im.width * H / im.height), H), Image.LANCZOS) for im in (a, b, c)]
    gap = 14; W = sum(p.width for p in parts) + gap * (len(parts) - 1)
    out = Image.new('RGB', (W, H), 'white'); x = 0
    for p in parts: out.paste(p, (x, 0)); x += p.width + gap
    save(out, 'epee_peinte_pommeaux_garde.jpg', 1600)
    f = Image.open(os.path.join(OUT, 'epee_fissure_lame.jpg')).rotate(90, expand=True)   # la garde à gauche, la pointe à droite
    save(f, 'epee_fissure_lame_couchee.jpg', 1600)

def poses():
    # les quatre poses de la garde sur la lame (énigmes 1, 4, 7, 11)
    m = Map(carto, 6, 38.9, 58.6, -9.5, 10.6, 256)
    m.line([P['valence'], P['urquhart']], C['e1'], 5, dash=(18, 12))
    m.line([P['leon'], P['montsegur']], C['e1'], 9)
    m.line([P['tintagel'], P['silchester'], P['westminster']], C['e4'], 9)
    m.line([P['stechapelle'], P['rennes'], P['lorient']], C['e7'], 9)
    m.line([P['stpalais'], P['avalon']], C['e11'], 9)
    X1 = inter(P['leon'], P['montsegur'], P['valence'], P['urquhart'], P['croisement'])
    X4 = inter(P['tintagel'], P['westminster'], P['valence'], P['urquhart'], (51.07, -2.66))
    X7 = inter(P['stechapelle'], P['rennes'], P['valence'], P['urquhart'], (48.05, -1.97))
    for x, l, dx, dy in ((X1, 'X1', 12, 10), (X4, 'X4', 12, 8), (X7, 'X7', -56, 10)):
        m.mark(x[0], x[1], l, '#c0392b', 9, 24, dx, dy, bold=True)
    m.mark(*P['stpalais'], 'Saint-Palais, sur la lame', '#c0392b', 9, 24, -300, -40, bold=True)
    m.mark(*P['leon'], 'León', 'black', 7, 22, -60, 10); m.mark(*P['montsegur'], 'Montségur', 'black', 7, 22, 12, -30)
    m.mark(*P['valence'], 'Valence (pommeau)', 'black', 7, 22, 12, -4); m.mark(*P['urquhart'], 'Urquhart (pointe)', 'black', 7, 22, 12, -10)
    m.mark(*P['tintagel'], 'Tintagel', 'black', 7, 22, -100, 10); m.mark(*P['westminster'], 'Westminster', 'black', 7, 22, 12, -28)
    m.mark(*P['stechapelle'], 'Sainte-Chapelle', 'black', 7, 22, 12, -6); m.mark(*P['rennes'], 'Rennes', 'black', 7, 22, 10, -30); m.mark(*P['lorient'], 'Lorient', 'black', 7, 22, -100, 8)
    m.mark(*P['avalon'], "tour d'Avalon", '#b8860b', 10, 26, 14, -12, star=True, bold=True)
    for t, p, c in (('1', (42.2, -3.2), C['e1']), ('2', (50.95, -2.95), C['e4']), ('3', (48.6, 0.5), C['e7']), ('4', (44.75, 2.4), C['e11'])):
        x, y = m.px(*p); m.d.ellipse([x-22, y-22, x+22, y+22], fill=c, outline='white', width=3); m.text(x-9, y-19, t, 30, 'white', True, halo=c)
    m.legend([(C['e1'], "1  énigme 1 : la garde León → Montségur, 604,9 km ; la lame (tirets)"),
              (C['e4'], '2  énigme 4 : les quillons sur le chemin royal, Tintagel → Westminster'),
              (C['e7'], '3  énigme 7 : la nouvelle garde, Sainte-Chapelle → Rennes → Lorient'),
              (C['e11'], "4  énigme 11 : l'ultime traversée, Saint-Palais → Avalon, 606,7 km")], 30, 70, 22, 760)
    m.text(30, 220, 'X1, X4, X7, Saint-Palais : où chaque pose coupe la lame', 22, '#c0392b', True)
    m.scale(200); m.save('epee_quatre_poses.jpg', "Les quatre poses de la garde sur la lame")
    im = Image.open(OUT + '/epee_quatre_poses.jpg'); save(im, 'epee_quatre_poses.jpg', 1600)

def sixc():
    # les six C : la chaîne des 4 C, Chartres, la Grande-Chartreuse sur l'ultime traversée ; le cercle des 4 C
    m = Map(carto, 7, 42.2, 49.7, -3.8, 8.5, 256)
    m.line([P['valence'], P['urquhart']], C['e1'], 4, dash=(16, 12))
    # cercle des 4 C
    pts = []
    for i in range(241):
        g = G.Direct(P['sancerre'][0], P['sancerre'][1], i * 1.5, 174.6e3); pts.append(m.px(g['lat2'], g['lon2']))
    m.poly(pts, '#888888', 3, dash=(10, 8))
    m.line([P['clermont'], P['cluny'], P['citeaux'], P['clairvaux']], C['e6'], 8)
    m.line([P['clairvaux'], P['chartres']], '#aaaaaa', 3, dash=(12, 10))
    m.line([P['camors'], P['chartres']], C['e9'], 7)
    m.line([P['stpalais'], P['avalon']], C['e11'], 7)
    m.mark(*P['sancerre'], 'centre du cercle des 4 C (Sancerrois)', '#888888', 6, 20, 12, -6)
    for k, l, dx, dy in (('clermont', '1  Clermont', -24, 12), ('cluny', '2  Cluny', 14, -8), ('citeaux', '3  Cîteaux', 14, -10), ('clairvaux', '4  Clairvaux', 14, -30), ('chartres', '5  Chartres (énigme 9)', 14, -34)):
        m.mark(*P[k], l, C['e6'] if k != 'chartres' else C['e9'], 9, 24, dx, dy, bold=True)
    m.mark(*P['chartreuse'], '6  Grande-Chartreuse (énigme 11)', 'black', 9, 24, -420, -16, bold=True)
    m.mark(*P['camors'], 'croisée (énigme 9)', 'black', 6, 20, 10, 10)
    m.mark(*P['stpalais'], 'Saint-Palais', 'black', 7, 22, -40, 14)
    m.mark(*P['avalon'], "tour d'Avalon", '#b8860b', 10, 26, 16, 6, star=True, bold=True)
    lx, ly = m.px(46.6, -2.0); m.text(lx + 10, ly, "lame de l'épée (énigme 1)", 20, C['e1'])
    m.legend([(C['e6'], 'énigme 6 : les 4 C reliés une à une, 341,1 km'), (C['e9'], 'énigme 9 : de la croisée, 341 km vers l\'est, le cinquième C'),
              (C['e11'], 'énigme 11 : l\'ultime traversée passe sur le sixième C'), ('#888888', 'le cercle qui passe par les 4 C (rayon 174,6 km)')], m.im.width-700, m.im.height-200, 22, 680)
    m.scale(100); m.save('six_c.jpg', 'Les six C')
    im = Image.open(OUT + '/six_c.jpg'); save(im, 'six_c.jpg', 1600)

if __name__ == '__main__':
    for fn in (sys.argv[1:] or ['mesures', 'crops', 'composites', 'poses', 'sixc']): globals()[fn]()
