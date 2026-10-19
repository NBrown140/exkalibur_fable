# A47 : positions Machrie Moor. Sources : Canmore Points (HES ArcGIS inspire.hes.scot, NGR 1 m sauf MM6/MM8 10 m),
# OSM Overpass (pierres de MM4 et MM5), Wikidata. Entrée/sortie : voir a47_mm_angles.py
import json, numpy as np
from pyproj import Transformer, Geod
G = Geod(ellps="WGS84")
T27 = Transformer.from_crs(27700, 4326, always_xy=True)   # OSGB36 -> WGS84 (grille OSTN15 si dispo)
T4 = Transformer.from_crs(4326, 27700, always_xy=True)
# nom: (E, N, précision m)
MM = {
 "MM1": (191196, 632399, 1), "MM2": (191130, 632420, 1), "MM3": (191006, 632457, 1),
 "MM4": (191001, 632355, 1), "MM5": (190878, 632353, 1), "MM6": (190730, 632370, 10),
 "MM7": (190641, 632538, 1), "MM8": (190570, 632370, 10), "MM9": (190534, 632432, 1),
 "MM10": (190058, 632655, 1), "MM11": (191213, 632426, 1),
}
EXTRA = {"MM12": (191068, 632427, 1)}   # cercle enfoui (géophysique 2025), Canmore 387010
# rayons (m) : Wikipedia/HES/Canmore ; MM1 ellipse 12.7x14.6, MM2 d=13.7, MM5 d=12.0 (int.) et 18.0 (ext.), MM11 d~13
RAYON = {"MM1": "ellipse 12,7 x 14,6 m (r 6,4 à 7,3)", "MM2": "d 13,7 (r 6,85)", "MM3": "ovoide, d non publié (Canmore)",
         "MM4": "4 granites, d non publié ; OSM r~6", "MM5": "int. d 12,0 (r 6,0) ; ext. d 18,0 (r 9,0)", "MM11": "d ~13 (r 6,5) ; ellipse axe 48/228"}
def ll(name, d=MM):
    e, n, _ = d[name]; lon, lat = T27.transform(e, n); return lat, lon
def brg(a, b):
    az, _, dist = G.inv(a[1], a[0], b[1], b[0]); return az % 360, dist
def vangle(v, a, b):
    d = abs(brg(v, a)[0] - brg(v, b)[0]) % 360; return min(d, 360 - d)
