"""A37 — inverse : azimut et distance (en unités de d_E10) de Winchester (et Pampelune, León)
vers les lieux « dernier chevalier » et autres confirmateurs ; quel siège de la Table correspond.
Usage : uv run --with pyproj python -I a37_inverse.py
"""
import math, importlib.util, sys, os
spec = importlib.util.spec_from_file_location('arr', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'a37_arrivees.py'))
arr = importlib.util.module_from_spec(spec); spec.loader.exec_module(arr)
G, D = arr.G, arr.D_E10
ang26 = arr.angles(26)
def seat(az):
    best = min(ang26.items(), key=lambda kv: min(abs(kv[1]-az), 360-abs(kv[1]-az)))
    return f"{best[0]} ({best[1]:.1f}°, écart {min(abs(best[1]-az), 360-abs(best[1]-az)):.1f}°)"
for mname in ['Winchester (Great Hall)', 'Pampelune (cathédrale)', 'León (cathédrale)']:
    mlat, mlon = arr.MONTS[mname]
    print('\n==', mname)
    for ln, (llat, llon) in arr.LIEUX.items():
        az, _, dd = G.inv(mlon, mlat, llon, llat)
        az %= 360; r = dd/1000/D
        print(f"{ln:36s} az={az:6.1f}  d={dd/1000:7.1f} km  ratio={r:6.3f}   siège le plus proche : {seat(az)}")
