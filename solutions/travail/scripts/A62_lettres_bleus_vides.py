"""A62 — ce que donnent les lettres des pions bleus, du jeton T et des 10 cases vides du plateau (enluminure 7).

Reprend le relevé et les 42 ordres de pose d'A53 (recopiés ici pour que le script soit autonome).
Tests :
  T1  ordre de lecture d'A53, groupes bleus / bleus illustrés / bleus nus / vides, avec ou sans T, X (10), V ou S (5) :
      anagrammes en un mot (liste ciblée, latin, communes, français, anglais) et en deux mots (latin, français).
  T2  les 42 ordres x 2 graphies : mêmes groupes contre la liste ciblée (dieux, planètes, jours, Templiers,
      Bernard, Hugues, Payns, lieux de la chasse...).
  T3  autres textes de 24 lettres : *Notre Père qui êtes aux cieux* (24 lettres), toutes les fenêtres de 24 lettres
      du Pater latin complet (dont la fin « ... libera nos a malo amen »), en ordre de lecture.
  T4  structure : quelle part de chaque mot du Pater tombe sous les bleus / les vides ; hasard de ce motif.
  T5  initiales : les lettres bleues comme initiales de listes de 7 dieux (planètes, jours, etc.).
  Monte-Carlo : même batterie sur des affectations aléatoires (7 R, 7 B, 10 vides), pour le bruit attendu.
Usage : python3 A62_lettres_bleus_vides.py fr_words.json communes.json [N_montecarlo]
"""
import json, random, sys, unicodedata, itertools
from collections import Counter
from math import comb

random.seed(62)

RELEVE = {
    (0, 0): 'B', (3, 0): 'R', (6, 0): 'B', (1, 1): 'B', (3, 1): 'B', (5, 1): '.', (2, 2): '.', (3, 2): '.',
    (4, 2): 'B', (0, 3): '.', (1, 3): 'R', (2, 3): '.', (4, 3): 'R', (5, 3): 'B', (6, 3): '.', (2, 4): '.',
    (3, 4): '.', (4, 4): '.', (1, 5): 'R', (3, 5): 'R', (5, 5): 'B', (0, 6): 'R', (3, 6): 'R', (6, 6): '.',
}
ILLUSTRES = {(0, 0), (6, 0), (1, 1)}
POINTS = sorted(RELEVE)
LECTURE = sorted(POINTS, key=lambda p: (p[1], p[0]))
PATER = 'PATERNOSTERQUIESINCAELIS'
PATER_COMPLET = ('PATER NOSTER QUI ES IN CAELIS SANCTIFICETUR NOMEN TUUM ADVENIAT REGNUM TUUM FIAT VOLUNTAS TUA '
                 'SICUT IN CAELO ET IN TERRA PANEM NOSTRUM QUOTIDIANUM DA NOBIS HODIE ET DIMITTE NOBIS DEBITA NOSTRA '
                 'SICUT ET NOS DIMITTIMUS DEBITORIBUS NOSTRIS ET NE NOS INDUCAS IN TENTATIONEM SED LIBERA NOS A MALO AMEN')


def norm(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s.upper() if 'A' <= c <= 'Z')


def key(s):
    return ''.join(sorted(norm(s)))


# ---------------- ordres de pose (identiques à A53) ----------------
def symetries(p):
    x, y = p
    return [(x, y), (6 - x, y), (x, 6 - y), (6 - x, 6 - y), (y, x), (6 - y, x), (y, 6 - x), (6 - y, 6 - x)]


def ordres():
    out = {}
    noms = ['lignes G→D, haut→bas', 'lignes D→G, haut→bas', 'lignes G→D, bas→haut', 'lignes D→G, bas→haut',
            'colonnes haut→bas, G→D', 'colonnes bas→haut, G→D', 'colonnes haut→bas, D→G', 'colonnes bas→haut, D→G']
    for i, nom in enumerate(noms):
        out[nom] = sorted(POINTS, key=lambda p: (symetries(p)[i][1], symetries(p)[i][0]))
    for axe in (1, 0):
        grp = {}
        for p in POINTS:
            grp.setdefault(p[axe], []).append(p)
        seq = []
        for k, a in enumerate(sorted(grp)):
            r = sorted(grp[a], key=lambda p: p[1 - axe])
            seq += r if k % 2 == 0 else r[::-1]
        out['serpentin en ' + ('lignes' if axe == 1 else 'colonnes')] = seq

    def ring(n):
        a, b, m = n, 6 - n, 3
        return [(a, a), (m, a), (b, a), (b, m), (b, b), (m, b), (a, b), (a, m)]
    dn = ['coin HG', 'milieu H', 'coin HD', 'milieu D', 'coin BD', 'milieu B', 'coin BG', 'milieu G']
    for sens in ('horaire', 'antihoraire'):
        for s in range(8):
            for oc, nc in (((0, 1, 2), 'ext→int'), ((2, 1, 0), 'int→ext')):
                seq = []
                for n in oc:
                    r = ring(n)
                    r = r[s:] + r[:s]
                    if sens == 'antihoraire':
                        r = [r[0]] + r[1:][::-1]
                    seq += r
                out[f'carrés {nc}, {sens}, départ {dn[s]}'] = seq
    return out


ORDRES = ordres()
assert len(ORDRES) == 42 and ORDRES['lignes G→D, haut→bas'] == LECTURE


def groupes(order, texte):
    lab = dict(zip(order, texte))
    g = {'B': '', 'Bill': '', 'Bnus': '', 'V': '', 'R': ''}
    for p in LECTURE:          # lettres listées dans l'ordre de lecture (sans effet sur les anagrammes)
        c = RELEVE[p]
        if c == 'B':
            g['B'] += lab[p]
            g['Bill' if p in ILLUSTRES else 'Bnus'] += lab[p]
        elif c == '.':
            g['V'] += lab[p]
        else:
            g['R'] += lab[p]
    return g


EXTRAS = ['', 'T', 'X', 'TX', 'V', 'S', 'TV', 'TS', 'TVX']
GROUPES = ['B', 'Bill', 'Bnus', 'V']


# ---------------- lexiques ----------------
CIBLES = {
    'dieux romains': 'Jupiter Iuppiter Juppiter Diespiter Iovis Jovis Juno Iuno Junon Minerva Minerve Mars Mavors Venus Apollo '
                     'Apollon Phoebus Diana Diane Mercurius Mercure Vulcanus Vulcain Vesta Ceres Neptunus Neptune Pluto Pluton '
                     'Dis Saturnus Saturne Ianus Janus Bacchus Liber Cupido Cupidon Amor Sol Luna Lune Caelus Coelus Tellus '
                     'Terra Ops Faunus Pan Priapus Priape Proserpina Proserpine Aurora Aurore Fortuna Victoria Quirinus '
                     'Terminus Pomona Flora Hercule Hercules Esculape Aesculapius Bellona Pales Vertumne Sylvain Silvanus',
    'dieux grecs': 'Zeus Hera Athena Athena Ares Aphrodite Apollon Artemis Hermes Hephaistos Hestia Demeter Poseidon Hades '
                   'Dionysos Cronos Kronos Ouranos Uranus Gaia Gaea Rhea Eros Helios Selene Eos Pan Persephone Hecate '
                   'Nemesis Nike Tyche Priape Atlas Prometheus Promethee Titan Titans Thetis Triton Iris Hypnos Thanatos',
    'dieux gaulois': 'Teutates Toutatis Esus Taranis Belenos Belenus Lug Lugh Lugus Cernunnos Epona Ogmios Sucellus Nantosuelta '
                     'Borvo Grannus Sirona Rosmerta Smertrios Sequana Dagda Brigit Brigid Belisama',
    'dieux nordiques': 'Odin Wotan Woden Thor Donar Tyr Tiw Tiwaz Frigg Freyja Freya Freyr Frey Loki Baldr Balder Heimdall '
                       'Njord Bragi Idunn Hel Sif Ull Vidar Vali Forseti Hodr',
    'dieux égyptiens': 'Ra Re Amon Amun Aton Osiris Isis Horus Seth Set Thot Thoth Anubis Ptah Hathor Bastet Maat Nout Geb '
                       'Sekhmet Apis Serapis Khepri Atoum Atum',
    'dieu biblique': 'Dieu Deus Dominus Seigneur Elohim Adonai Yahve Iahve Jehovah Sabaoth Emmanuel Messie Christus Christ Jesus '
                     'Iesus Pater Pere Filius Fils Spiritus Esprit Trinitas Trinite Paraclet Logos Verbum',
    'planètes et jours': 'Soleil Lune Mars Mercure Jupiter Venus Saturne Terre Lundi Mardi Mercredi Jeudi Vendredi Samedi Dimanche '
                         'Sunday Monday Tuesday Wednesday Thursday Friday Saturday Sun Moon Mercury Saturn Earth Planete Planetes '
                         'Planeta Planetae Sept Septem Seven',
    'Templiers, Bernard, E8': 'Bernard Bernardus Clairvaux Claravallis Citeaux Cistercium Hugues Hugo Payns Payens Paganus Troyes '
                              'Trecae Temple Templum Templier Templiers Templarii Templarius Milites Militia Christi Salomon Solomon '
                              'Baudouin Godefroy Montbard Andre Omer Archambaud Rossal Gondemare Geoffroy Bisol Nivard Tescelin '
                              'Aleth Fontaine Fontaines Molesme Robert Etienne Harding Albert Lincoln Graal Coupe Calice Cena '
                              'Sion Jerusalem Acre Tortose Baucent Beauceant Tau Croix Crux Pauvres Pauperes Commilitones',
    'Pierre, Église': 'Pierre Petrus Petri Petro Petrum Petre Peter Simon Cephas Kephas Petra Petram Pape Papa Pontife Pontifex '
                      'Urbain Urbanus Gregoire Leon Rome Roma Latran Vatican Clef Clefs Cles Claves Clavis Eglise Ecclesia Apotre '
                      'Apostolus Saint Sainte Sanctus Sancta Pietas Piete Priere Oratio Pretre Presbyter Sacerdos Moine Monachus '
                      'Abbe Abbas Abbaye Abbatia Eveque Episcopus Concile Concilium Croisade Crucesignatus',
    'lieux de la chasse': 'Clermont Cluny Clairvaux Citeaux Paris Cite Lutece Battle Hastings Senlac Londres London Tower Tour '
                          'Sepulcre Sepulcrum Krak Avalon Avallon Glastonbury Camelot Tintagel Winchester Westminster Carnac '
                          'Stonehenge Rennes Dol Lincoln Chartres Valence Leon Montsegur Urquhart Montsalvage Brocéliande Paimpont '
                          'Vezelay Saintes Sens Reims Tours Rouen Caen Nantes Troie Troia Nova Oxford Ely Iona Pise Pisa '
                          'Tyr Tripoli Antioche Edesse Nicee Ascalon Damiette Tunis Saint-Denis Senlis Etampes Provins',
    'chevalerie, Arthur': 'Arthur Artus Merlin Lancelot Perceval Percival Galaad Gauvain Bohort Tristan Iseut Yvain Keu Ector '
                          'Hector Mordred Morgane Viviane Guenievre Excalibur Escalibor Preux Chevalier Miles Eques Roi Rex Reine '
                          'Regina Harold Guillaume Willelmus Pater Patre Patrie Patria Terre Terra Ciel Cieux Caelum Caeli',
}
LISTE = {}
for theme, mots in CIBLES.items():
    for m in mots.split():
        if len(norm(m)) >= 3:
            LISTE.setdefault(key(m), set()).add(f'{m} [{theme}]')

# latin courant (formes fréquentes ; liste faite à la main, non exhaustive : sert à mesurer le bruit, pas à prouver)
LATIN = set(norm(w) for w in '''
a ab ad et in es est sunt sum sit erat ego tu nos vos qui quae quod quis sed non ne nec si ut ubi ibi ita iam tam
pater patris patrem patre patres patri mater frater soror filius filii deus dei deo deum dii di dominus domini rex regis regem
ter bis semel tres tria unus una duo septem decem quinque sex octo novem centum mille primus tertius tertia
peto petis petit petimus petunt petet petent petere petiit petivit petierit petite petitio repeto repetit repetere
iter itera itinere it eo ire iit ite itis ibit ire
terra terrae terram caelum caeli caelis caelo coelum sol solis luna stella stellae ignis aqua aer ventus mare
pes pedis pede pedes petra petrae petram petrus petri petro petre pietas pie pius pia pii
rete retia ritus rite tres rei rem re per pro prae post ante inter intra extra super sub sine cum de ex e
tenet tenere tene teneo tentat tento trit tritus tero terit terere teret tere trite
nisi sine sin sinit sinite sino sine nos noster nostri nostra nostro nostrum nosse novi
esse ens esto este sis sint simus estis eris erit ero erunt
spes spei sentio sensi senes senex sensus sonis sonus sonos onus onere
equus eques equites equi eo eos eis ea eas iis
pire pirus tripes tripus pater tripes
ter petit petet petite petiit
tepet tepor tepidus
pietate pietatis
orat oro oramus oratio prece preces precor
mors mortis vita vitae lux lucis tenebrae nox noctis dies diei die
crux crucis cruce sanguis corpus caput cor cordis
ira iram irae tri tria tribus
etsi etiam ergo igitur nunc tunc semper
insons insontes sons sonte
nonne non nonnisi
quies quietes quiete quiesse
sequens sequi sequor sequitur
nexi nexus
ossi os ossa ossis
sinus sinu nossi isne
esse esses essent
'''.split())


def charger(fr_path, com_path):
    fr = {}
    for w in json.load(open(fr_path)):
        n = norm(w)
        if len(n) >= 3 and '-' not in w and "'" not in w:
            fr.setdefault(key(n), set()).add(w)
    com = {}
    for d in json.load(open(com_path)):
        n = norm(d['nom'])
        if len(n) >= 4:
            com.setdefault(key(n), set()).add(d['nom'])
    en = {}
    for w in open('/usr/share/dict/words'):
        w = w.strip()
        if w.islower() and len(w) >= 5:
            en.setdefault(key(w), set()).add(w)
    la = {}
    for w in LATIN:
        if len(w) >= 2:
            la.setdefault(key(w), set()).add(w.lower())
    return fr, com, en, la


def sous(k, lettres):
    """k (clé triée) est-il un sous-multiensemble de lettres (Counter) ?"""
    c = Counter(k)
    return all(lettres[x] >= n for x, n in c.items())


def moins(lettres, k):
    c = lettres.copy()
    c.subtract(Counter(k))
    return ''.join(sorted(c.elements()))


def deux_mots(s, lex, minlen=2, limite=8):
    L = Counter(s)
    out = []
    for k in lex:
        if len(k) < minlen or len(k) > len(s) - minlen or not sous(k, L):
            continue
        r = moins(L, k)
        if r in lex and k <= r:
            out.append(f'{"/".join(sorted(lex[k]))[:20]} + {"/".join(sorted(lex[r]))[:20]}')
            if len(out) >= limite:
                break
    return out


def t1(fr, com, en, la):
    print('=== T1 — ordre de lecture d\'A53 ===')
    g = groupes(LECTURE, PATER)
    print('  bleus', g['B'], '| illustrés', g['Bill'], '| nus', g['Bnus'], '| vides', g['V'], '| rouges', g['R'])
    nb = 0
    for grp in GROUPES:
        for ex in EXTRAS:
            s = ''.join(sorted(g[grp] + ex))
            if len(s) < 3:
                continue
            nb += 1
            res = []
            for nom, lex in (('cible', LISTE), ('latin', la), ('commune', com), ('français', fr), ('anglais', en)):
                if s in lex:
                    res.append(f'{nom}: {", ".join(sorted(lex[s])[:6])}')
            d_la = deux_mots(s, la, 2) if len(s) >= 5 else []
            d_cl = deux_mots(s, {**{k: v for k, v in la.items()}, **LISTE}, 3) if len(s) >= 6 else []
            if res or d_la:
                print(f'  {grp:5s}+{ex:4s} {s:12s} ' + ' ; '.join(res) + (f' ; latin 2 mots: {d_la[:6]}' if d_la else ''))
            if d_cl and not d_la:
                print(f'  {grp:5s}+{ex:4s} {s:12s} cible/latin 2 mots: {d_cl[:4]}')
    print(f'  ({nb} combinaisons groupe x extra)')


def hits_cible(g):
    out = []
    for grp in GROUPES:
        for ex in EXTRAS:
            s = ''.join(sorted(g[grp] + ex))
            if len(s) >= 3 and s in LISTE:
                out.append((grp, ex, sorted(LISTE[s])))
    return out


def t2():
    print('\n=== T2 — 42 ordres x 2 graphies, liste ciblée (dieux, Templiers, lieux…) ===')
    n_ess, n_hit = 0, 0
    for tn, texte in (('caelis', PATER), ('coelis', 'PATERNOSTERQUIESINCOELIS')):
        for on, o in ORDRES.items():
            n_ess += 1
            h = hits_cible(groupes(o, texte))
            if h:
                n_hit += 1
                print(f'  [{tn}] {on}: ' + ' ; '.join(f'{a}+{b} -> {", ".join(c)}' for a, b, c in h))
    print(f'  essais : {n_ess} ordres x {len(GROUPES)} groupes x {len(EXTRAS)} extras ; ordres avec au moins un nom : {n_hit}')
    return n_ess, n_hit


def t3(com):
    print('\n=== T3 — autres textes de 24 lettres, ordre de lecture ===')
    textes = {'Notre Père qui êtes aux cieux': 'NOTREPEREQUIETESAUXCIEUX'}
    flat = norm(PATER_COMPLET)
    for i in range(len(flat) - 23):
        textes[f'Pater, fenêtre {i + 1}-{i + 24}'] = flat[i:i + 24]
    assert len(textes['Notre Père qui êtes aux cieux']) == 24
    n_hit = 0
    for tn, t in textes.items():
        g = groupes(LECTURE, t)
        res = []
        for grp in ['R', 'B', 'V']:
            for ex in (['', 'V', 'VX', 'X', 'S', 'SX'] if grp == 'R' else ['', 'T', 'X', 'TX']):
                s = ''.join(sorted(g[grp] + ex))
                if s in LISTE:
                    res.append(f'{grp}+{ex}: {", ".join(sorted(LISTE[s]))}')
        if res:
            n_hit += 1
        if res or tn.startswith('Notre') or i_fin(tn, flat):
            print(f'  {tn:34s} {t}  R={g["R"]} B={g["B"]} V={g["V"]}  ' + ('; '.join(res) if res else '—'))
    print(f'  {len(textes)} textes testés ; {n_hit} avec un nom de la liste ciblée (rouges, bleus ou vides)')


def i_fin(tn, flat):
    return tn.endswith(f'{len(flat) - 23}-{len(flat)}') or tn.endswith(f'{len(flat) - 27}-{len(flat) - 4}') or tn.endswith('1-24')


def t4():
    print('\n=== T4 — les mots du Pater et les couleurs (ordre de lecture) ===')
    mots = [('PATER', 1, 5), ('NOSTER', 6, 11), ('QUI', 12, 14), ('ES', 15, 16), ('IN', 17, 18), ('CAELIS', 19, 24)]
    col = {i + 1: RELEVE[p] for i, p in enumerate(LECTURE)}
    for m, a, b in mots:
        c = ''.join(col[i] for i in range(a, b + 1))
        print(f'  {m:7s} n°{a:2d}-{b:2d}  {c}   rouges {c.count("R")}, bleus {c.count("B")}, vides {c.count(".")}')
    # hasard : rouges imposés (CLAIRVAUX), bleus = 7 des 17 autres cases au hasard.
    # Motif observé : toutes les lettres non rouges de PATER (n° 1, 3, 4, 5) sont bleues.
    p = comb(13, 3) / comb(17, 7)
    print(f'  P(les 4 cases non rouges de PATER toutes bleues | rouges fixés) = C(13,3)/C(17,7) = {p:.4f}')
    # motif « un mot entier du Pater (hors lettres rouges, >= 3 cases) d'une seule couleur, bleu ou vide »
    nonrouges = [i for i in range(1, 25) if col[i] != 'R']
    mots_nr = [[i for i in range(a, b + 1) if col[i] != 'R'] for m, a, b in mots]
    mots_nr = [w for w in mots_nr if len(w) >= 3]
    N, ok = 200000, 0
    for _ in range(N):
        bl = set(random.sample(nonrouges, 7))
        if any(all(i in bl for i in w) or all(i not in bl for i in w) for w in mots_nr):
            ok += 1
    print(f'  P(au moins un mot du Pater, hors rouges, >= 3 cases, entièrement bleu ou entièrement vide) ≈ {ok / N:.3f} '
          f'(mots testés : {[len(w) for w in mots_nr]} cases)')


def t5():
    print('\n=== T5 — lettres bleues comme initiales de 7 dieux ===')
    bleus = 'PTERTIE'
    listes = {
        'planètes (fr)': 'Soleil Lune Mars Mercure Jupiter Venus Saturne',
        'planètes (la)': 'Sol Luna Mars Mercurius Iuppiter Venus Saturnus',
        'jours (fr)': 'Lundi Mardi Mercredi Jeudi Vendredi Samedi Dimanche',
        'jours (la)': 'Lunae Martis Mercurii Iovis Veneris Saturni Solis',
        'jours (en, dieux)': 'Sun Moon Tiw Woden Thor Frigg Saturn',
        'ordre chaldéen depuis Jupiter (fr)': 'Jupiter Mars Soleil Venus Mercure Lune Saturne',
        'triade de Lucain + 4': 'Teutates Esus Taranis Lug Belenos Cernunnos Epona',
        'Dii Consentes (12, fr)': 'Jupiter Junon Minerve Mars Venus Apollon Diane Mercure Vulcain Vesta Ceres Neptune',
        'Olympiens (12, gr)': 'Zeus Hera Athena Ares Aphrodite Apollon Artemis Hermes Hephaistos Hestia Demeter Poseidon',
    }
    for nom, l in listes.items():
        ini = Counter(norm(w)[0] for w in l.split())
        b = Counter(bleus)
        commun = sum((b & ini).values())
        print(f'  {nom:36s} initiales {"".join(sorted(ini.elements()))} : {commun}/7 en commun avec P T E R T I E')


def montecarlo(N):
    print(f'\n=== Monte-Carlo ({N} affectations aléatoires 7 R / 7 B / 10 vides, liste ciblée, mêmes groupes et extras) ===')
    lettres = list(PATER)
    hit = 0
    for _ in range(N):
        random.shuffle(lettres)
        order = dict(zip(LECTURE, lettres))
        g = groupes(LECTURE, ''.join(order[p] for p in LECTURE))
        # tirage des couleurs à la place du relevé : on permute les lettres, ce qui revient au même
        if hits_cible(g):
            hit += 1
    p = hit / N
    print(f'  P(au moins un nom ciblé, pour un ordre) = {p:.4f} ; attendu sur 84 ordres x graphies : {84 * p:.1f} ordres')
    return p


def main():
    fr, com, en, la = charger(sys.argv[1], sys.argv[2])
    N = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    print(f'lexiques : cible {len(LISTE)} clés, latin {len(la)}, communes {len(com)}, français {len(fr)}, anglais {len(en)}')
    t1(fr, com, en, la)
    t2()
    t3(com)
    t4()
    t5()
    montecarlo(N)


if __name__ == '__main__':
    main()
