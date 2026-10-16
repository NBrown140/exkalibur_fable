"""Géométrie Lux in tenebris (royaume Carnac–Stonehenge) et Consummatum est (angle du dernier chevalier).
Ellipsoïde WGS84 (pyproj.Geod) — MyMaps mesure sur la sphère : écart < 0,5 %.
Usage :
  python3 a2_geo.py                      # royaume + table des angles
  python3 a2_geo.py LAT LON DIST_KM       # point d'arrivée E11 depuis Montsalvage, pour chaque angle candidat,
                                          # avec DIST_KM = distance d'Omnia vincit amor (x16 appliqué ici)
"""
import sys
from pyproj import Geod
G = Geod(ellps="WGS84")

STONEHENGE = (51.17886, -1.82622)          # centre du cercle de sarsens
CARNAC = {
    "Ménec (cromlech ouest)":        (47.5935, -3.0840),
    "Ménec (valeur du brief)":       (47.593, -3.084),
    "Kermario (centre)":             (47.5953, -3.0697),
    "Kerlescan (cromlech)":          (47.6000, -3.0600),
    "Carnac bourg (église)":         (47.5838, -3.0780),
}

def inv(a, b):
    az1, az2, d = G.inv(a[1], a[0], b[1], b[0])
    return az1 % 360, (az2 + 180) % 360, d / 1000

def fwd(a, az, km):
    lon, lat, _ = G.fwd(a[1], a[0], az, km * 1000)
    return lat, lon

def midpoint(a, b):
    az, _, d = inv(a, b)
    return fwd(a, az, d / 2)

def royaume():
    print("=== Royaume « de l'Armorique à la Bretagne » ===")
    for name, c in CARNAC.items():
        az, baz, d = inv(c, STONEHENGE)
        m = midpoint(c, STONEHENGE)
        print(f"{name:<26} -> Stonehenge : {d:7.2f} km, azimut départ {az:6.2f}°, "
              f"milieu {m[0]:.5f}, {m[1]:.5f} (rayon cercle-diamètre {d/2:.2f} km)")
    c = CARNAC["Ménec (valeur du brief)"]
    az, baz, d = inv(c, STONEHENGE)
    print("\nDroite prolongée (géodésique) au-delà des deux pierres, pas de 100 km :")
    for k in range(-3, 0):
        p = fwd(c, (az + 180) % 360, -k * 100)
        print(f"  {k*100:5d} km côté Armorique : {p[0]:.4f}, {p[1]:.4f}")
    for k in range(1, 4):
        p = fwd(STONEHENGE, az + (inv(c, STONEHENGE)[1] - az), k * 100)  # continuer dans l'azimut d'arrivée
        print(f"  +{k*100:4d} km au-delà de Stonehenge : {p[0]:.4f}, {p[1]:.4f}")

# Table de Winchester : 25 secteurs (roi + 24 chevaliers), 14,4° chacun ; le roi en haut (nord),
# Galahallt à sa droite pour le spectateur, la numérotation suit le sens horaire vu de face.
WIN = ["galahallt","launcelot deulake","gauen","pcyvale","lyonell","trystram delyens","garethe","bedwere",
       "blubrys","lacotemale tayle","lucane","plomyd","lamorak","bors de ganys","safer","pelleus","kay",
       "ectorde marys","dagonet","degore","brumear","lybyus dysconyus","alynore","mordrede"]
STEP = 360 / 25

def angles():
    print("\n=== Table de Winchester : azimut du siège (roi au nord, sens horaire) ===")
    for i, n in enumerate(WIN, 1):
        c = i * STEP
        print(f"{i:>2} {n:<18} centre {c:6.1f}°  bords [{c-STEP/2:6.1f}° ; {c+STEP/2:6.1f}°]  "
              f"(sens antihoraire : {(-c) % 360:6.1f}°)")

# Modèle « table réelle » (mesuré sur la photo Wikimedia Commons Winchester_Round_Table_2014-09-02.jpg,
# voir a2_table_mesure.py) : secteurs des chevaliers de ~13,9° (= 360/26), la place du roi en couvre deux.
STEP26 = 360 / 26
def real_seat(k):            # k = 1..24 ; bords [k*STEP26 ; (k+1)*STEP26], roi sur [-STEP26 ; +STEP26]
    return k * STEP26, (k + 0.5) * STEP26, (k + 1) * STEP26

CANDIDATS = {  # libellé : azimut
    "Mordrede n°24, centre du siège (proposition principale)": 24 * STEP,
    "Mordrede n°24, rayon-bord côté roi": 24 * STEP + STEP / 2,
    "Mordrede n°24, rayon-bord côté Alynore": 24 * STEP - STEP / 2,
    "Mordrede lu en sens antihoraire": (-24 * STEP) % 360,
    "Mordrede, table réelle (26 divisions), centre": real_seat(24)[1],
    "Mordrede, table réelle, bord côté roi": real_seat(24)[2],
    "Mordrede, table réelle, bord côté Alynore": real_seat(24)[0],
    "Launcelot n°2 (valet de trèfle)": 2 * STEP,
    "Ectorde marys n°18 (valet de carreau)": 18 * STEP,
    "Bedwere n°8 (dernier survivant chez Malory)": 8 * STEP,
    "Blubrys n°9 (dernier chevalier du code de Lux)": 9 * STEP,
}

if __name__ == "__main__":
    if len(sys.argv) == 4:
        lat, lon, dist = map(float, sys.argv[1:])
        print(f"Départ Montsalvage {lat}, {lon} ; distance Omnia {dist} km ; x16 = {16*dist:.3f} km")
        for k, az in CANDIDATS.items():
            p = fwd((lat, lon), az, 16 * dist)
            print(f"  {k:<55} az {az:6.1f}° -> {p[0]:.6f}, {p[1]:.6f}")
    else:
        royaume()
        angles()
        print("\n=== Modèle table réelle (26 divisions, roi = 2 divisions) ===")
        for i, n in enumerate(WIN, 1):
            a, c, b = real_seat(i)
            print(f"{i:>2} {n:<18} centre {c:6.1f}°  bords [{a:6.1f}° ; {b:6.1f}°]")
