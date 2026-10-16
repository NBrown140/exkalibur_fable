"""A8 - anagrammes / chronogramme de « Dieu sut se montrer favorable » (E12).
Usage : python3 a8_anagram_dieu.py
Liste de mots constituée à la main (toponymes arthuriens, FR/UK/IE/ES/PT, mots courants).
"""
import itertools, unicodedata
from collections import Counter

PHRASE = "DIEU SUT SE MONTRER FAVORABLE"

def norm(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s.upper() if c.isalpha() and ord(c) < 128)

TARGET = Counter(norm(PHRASE))

WORDS = """
Fontevraud Fontevrault Saumur Tours Nantes Vannes Rennes Dol Dinan Brest Huelgoat Paimpont Tremelin Barenton
Comper Montfort Trehorenteuc Merlin Viviane Morgane Arthur Lancelot Tristan Avalon Avallon Glastonbury Tintagel
Winchester Lindisfarne Iona Bamburgh Alnwick Caerleon Carlisle Camlann Badon Dinas Bran Snowdon Cadbury Salisbury
Amesbury Stonehenge Avebury Avon Severn Tamar Loire Vilaine Rance Aulne Odet Blavet Oust Meu Lorient Quimper
Saint Malo Mont Michel Montsalvage Montserrat Montsegur Oviedo Leon Valence Valencia Burgos Tolede Santiago
Lisbonne Sintra Tomar Coimbra Guimaraes Bragance Aix Laon Soissons Reims Troyes Chartres Orleans Bourges Poitiers
Bordeaux Toulouse Carcassonne Narbonne Cormery Amboise Chinon Loches Azay Blois Chambord Rouen Bayeux Caen Falaise
Hastings Battle Londres Lincoln York Durham Edimbourg Stirling Perth Scone Dunfermline Inverness Urquhart Dublin
Tara Cashel Glendalough Clonmacnoise Armagh Galles Bretagne Armorique Cornouailles Brocéliande Broceliande
Fontaine Jouvence Val Retour Table Ronde Graal Saint Sainte Abbaye Abbatiale Tombe Tombeau Roi Reine Dame Lac
Mont Monts Bois Foret Forêt Source Rocher Roche Pierre Croix Tour Tours Tor Mere Mer Isle Ile Iles Lande Landes
Vortigern Uther Pendragon Ygraine Igraine Gauvain Perceval Galaad Bohort Keu Mordred Bedivere Bedevere Lionel
Ector Gareth Gaheris Agravain Yvain Erec Enide Iseut Yseult Guenievre Elaine Nimue Morgause Mabon Taliesin
Gwynedd Powys Dyfed Gwent Ceredigion Cardigan Aberystwyth Nanteos Strata Florida Brecon Abergavenny Monmouth
Tewkesbury Bath Wells Exeter Truro Bodmin Fowey Boscastle Padstow Dozmary Bodmin Moor Tremadoc Harlech
Beaumaris Conwy Bangor Anglesey Mona Ynys Avalon Afallon Annwn Abred Somerset Dorset Devon Wiltshire Kent
Sussex Essex Norfolk Suffolk Rutland Leicester Oxford Cambridge Windsor Westminster Silchester Calleva
Tower Thames Tamise Medway Dover Douvres Canterbury Rochester Ely Norwich Peterborough Stamford Boston
Beverley Whitby Ripon Fountains Rievaulx Melrose Dryburgh Jedburgh Kelso Roslin Rosslyn Abbotsford
Arbroath Dunkeld Scone Moray Elgin Fort Augustus Ness Loch Lomond Morar Mull Skye Eigg Rum Arran Bute
Orkney Shetland Hebrides Lewis Harris Uist Barra Staffa Fingal Oban Dunstaffnage Dunollie Eilean Donan
Galway Mayo Sligo Donegal Kerry Cork Limerick Clare Aran Burren Moher Cong Croagh Patrick Achill Clew
Waterford Wexford Wicklow Kildare Meath Tara Boyne Newgrange Knowth Dowth Kells Durrow Derry Ulster Munster
Leinster Connacht Connaught Erin Eire Avoca Shannon Liffey Lee Suir Barrow Nore Slaney Erne Foyle Bann
Saintes Maries Cavaillon Avignon Arles Nimes Orange Vaison Apt Gordes Senanque Lourmarin Manosque Forcalquier
Sisteron Digne Riez Moustiers Verdon Brignoles Barjols Tarascon Beaucaire Uzes Lodeve Beziers Agde Sete
Montpellier Lunel Gignac Aniane Gellone Guilhem Perpignan Elne Collioure Ceret Prades Canigou Cuxa Serrabona
Quillan Limoux Alet Arques Couiza Bugarach Puivert Puilaurens Peyrepertuse Queribus Termes Aguilar Lastours
Foix Tarascon Ussat Ornolac Lombrives Mirepoix Pamiers Lavelanet Roquefixade Montsegur Bram Fanjeaux
Prouille Castelnaudary Revel Sorez Albi Cordes Lavaur Rodez Conques Figeac Rocamadour Cahors Moissac Auch
Lourdes Tarbes Pau Bayonne Biarritz Roncevaux Roncevalles Pampelune Pamplona Jaca Huesca Saragosse Zaragoza
Teruel Albarracin Cuenca Toledo Avila Segovia Salamanca Zamora Astorga Ponferrada Lugo Orense Vigo Braga
Porto Aveiro Viseu Guarda Evora Beja Faro Sagres Lagos Silves Tavira Elvas Badajoz Merida Caceres Trujillo
Guadalupe Plasencia Yuste Covadonga Gijon Aviles Santander Bilbao Vitoria Logrono Najera Estella Sanguesa
Leyre Javier Olite Tudela Tarazona Veruela Calatayud Daroca Molina Siguenza Alcala Madrid Escorial Aranjuez
Andorre Andorra Urgell Seo Ripoll Vic Montserrat Barcelone Gerone Girona Figueres Empuries Roses Cadaques
Tarragone Poblet Santes Creus Lleida Lerida Tortosa Morella Peniscola Sagunto Xativa Alicante Elche Murcie
Grenade Granada Cordoue Cordoba Seville Sevilla Cadix Malaga Ronda Jaen Baeza Ubeda Almeria Cartagena
Burgondie Bourgogne Avallon Vezelay Auxerre Pontigny Cluny Citeaux Clairvaux Dijon Beaune Autun Bibracte
Alesia Semur Montbard Flavigny Saulieu Nevers Paray Macon Tournus Chalon Sens Troyes Provins Meaux
Chateau Chateaux Castel Castle Fort Abbey Priory Prieure Chapelle Eglise Cathedrale Basilique
Dieu Deus Dei Domine Favorable Favor Faveur Amour Terre Ciel Mort Vie Vert Verte Rouge Bleu Blanc Noir
Or Argent Fer Bronze Etain Ombre Lumiere Nuit Jour Aube Soleil Lune Etoile Arbre Souche Bouleau Hetre
Chene If Orme Aulne Saule Frene Tremble Tilleul Sureau Houx Rose Lys Fleur Fleurs Pomme Pommier Verger
Ruisseau Riviere Fleuve Etang Mare Lac Source Fontaine Pont Gue Passage Chemin Route Voie Sentier
Rempart Remparts Muraille Mur Tour Donjon Porte Herse Fosse Douve Douves
Mont Saint Michel Saint Malo Saint Brieuc Saint Pol Saint Davids Saint Albans Saint Andrews Saint Ives
Tumulus Dolmen Menhir Cromlech Allee Couverte Table Marchand Gavrinis Locmariaquer Erdeven Kerzerho
Morbihan Finistere Armor Arvor Belle Groix Houat Hoedic Sein Ouessant Molene Batz Brehat Arz Moines
Carnac Plouharnel Quiberon Auray Vannes Josselin Ploermel Mauron Concoret Gael Iffendic Monterfil Beignon
Guer Coetquidan Tremelin Folle Pensee Barenton Ponthus Comper Hardouinais Lohéac Loheac Redon Messac
Fougeres Vitre Combourg Dinard Cancale Erquy Fort Latte Lamballe Moncontour Quintin Guingamp Lannion
Treguier Perros Ploumanach Morlaix Roscoff Landerneau Brest Crozon Camaret Douarnenez Locronan Quimperle
Pontivy Rohan Baud Malestroit Rochefort Questembert Muzillac Guerande Batz Croisic Pornic Clisson Tiffauges
Puy Fou Epesses Herbiers Mortagne Cholet Vendee Lucon Fontenay Maillezais Nieul Talmont Olonne Noirmoutier
Yeu Oleron Re Rochelle Rochefort Saintes Cognac Angouleme Limoges Perigueux Sarlat Domme Beynac Castelnaud
Bonaguil Biron Monpazier Bergerac Libourne Blaye Bourg Soulac Cordouan Arcachon Dax Mont Marsan Orthez
TREVE ROBE DUNE AVE NOMS TERRE SERT FOU BOUT VENT SUD EST NORD OUEST MORT FEU AVENT
Rameau Ramure Racine Futaie Bois Bosquet Clairiere Jonction Fees Fee Enchantees Eaux Roche Souche Majeste
""".split()

def C(w): return Counter(norm(w))

words = sorted({norm(w) for w in WORDS if norm(w)})
cand = [w for w in words if not (C(w) - TARGET)]
print(f"{len(words)} mots, {len(cand)} tiennent dans la cible ({sum(TARGET.values())} lettres)")

def sub(a, b):
    r = a.copy(); r.subtract(b); return r

results_exact, results_near = [], []
cc = {w: C(w) for w in cand}
def rec(start, remaining, chosen, depth):
    left = sum(remaining.values())
    if left == 0:
        results_exact.append(list(chosen)); return
    if depth == 4:
        if left <= 6 and len(chosen) >= 1 and sum(len(x) for x in chosen) >= 12:
            results_near.append((left, list(chosen), "".join(sorted(remaining.elements()))))
        return
    if left <= 6 and len(chosen) >= 1 and sum(len(x) for x in chosen) >= 12:
        results_near.append((left, list(chosen), "".join(sorted(remaining.elements()))))
    for i in range(start, len(cand)):
        w = cand[i]
        if not (cc[w] - remaining):
            chosen.append(w)
            rec(i, sub(remaining, cc[w]), chosen, depth + 1)
            chosen.pop()
rec(0, TARGET, [], 0)

print("\n== Anagrammes exactes (1 à 4 mots) ==")
for r in results_exact: print(" ", " ".join(r))
print(f"\n== Quasi-anagrammes (reste <= 6 lettres, >= 12 lettres utilisées) : {len(results_near)} ==")
for left, ch, rest in sorted(results_near, key=lambda x: (x[0], -max(len(w) for w in x[1])))[:120]:
    print(f"  reste {left}: {' + '.join(ch)}  | reste = {rest}")

# Toponymes isolés qui tiennent (longs)
print("\n== Mots longs (>=7) contenus dans la phrase ==")
for w in sorted(cand, key=len, reverse=True):
    if len(w) >= 7: print("  ", w, "| reste:", "".join(sorted(sub(TARGET, C(w)).elements())))

# Chronogramme
vals = dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)
s = norm(PHRASE)
tot_u = sum(vals.get('V' if c == 'U' else c, 0) for c in s)
tot = sum(vals.get(c, 0) for c in s)
print("\n== Chronogramme ==")
print("  lettres numérales (U=V) :", [c for c in s if ('V' if c=='U' else c) in vals], "->", tot_u)
print("  lettres numérales (U ignoré) :", [c for c in s if c in vals], "->", tot)
