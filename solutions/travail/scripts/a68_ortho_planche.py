"""A68 - Orthophotos IGN (WMS-R HR.ORTHOIMAGERY.ORTHOPHOTOS) +-100 m autour de chaque jonction du secteur 85-112 deg
(<= 2 600 m de la tour) et de points de référence ; planches contact annotées (cercle 15 m et 50 m).
Usage : python3 -I a68_ortho_planche.py <a64_jonctions.json> <canopee.json> <dossier_sortie>
"""
import io, json, math, os, sys, time, urllib.request
from PIL import Image, ImageDraw, ImageFont

J = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2])); OUT = sys.argv[3]
os.makedirs(OUT, exist_ok=True)
HALF = 100.0; PX = 600
URL = ("https://data.geopf.fr/wms-r?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=HR.ORTHOIMAGERY.ORTHOPHOTOS"
       "&STYLES=&CRS=EPSG:4326&BBOX={a},{b},{c},{d}&WIDTH={w}&HEIGHT={w}&FORMAT=image/jpeg")


def get(lat, lon, fn):
    if os.path.exists(fn):
        return Image.open(fn)
    dy = HALF / 111132.0; dx = HALF / (111320 * math.cos(math.radians(lat)))
    u = URL.format(a=lat - dy, b=lon - dx, c=lat + dy, d=lon + dx, w=PX)
    for k in range(5):
        try:
            b = urllib.request.urlopen(u, timeout=60).read(); im = Image.open(io.BytesIO(b)).convert("RGB"); im.save(fn); return im
        except Exception:
            time.sleep(3 * (k + 1))


sel = sorted([j for j in J if 85 <= j["az_tour"] <= 112 and j["d_tour"] <= 2600], key=lambda j: j["d_tour"])
items = []
for k, j in enumerate(sel):
    c = C.get(f"J{k:02d}", {})
    lab = f"J{k:02d} {j['d_tour']} m {j['az_tour']}° eau {j['d_hydro']} bât {j['d_bat']} vis {j['vis_tour']:+.1f} trouée {c.get('trouee_m2','?')} m²"
    items.append((f"J{k:02d}", j["lat"], j["lon"], lab))
for nm in ("K1", "K2", "K4", "N1", "TireLoup_BDTOPO"):
    c = C[nm]; items.append((nm, c["lat"], c["lon"], f"{nm} trouée {c['trouee_m2']} m² MNH {c['h_pt']} m"))
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 22)
except Exception:
    font = ImageFont.load_default()
tiles = []
for nm, la, lo, lab in items:
    im = get(la, lo, os.path.join(OUT, f"ortho_{nm}.jpg")).copy()
    d = ImageDraw.Draw(im); s = PX / (2 * HALF)
    for r, col in ((15, "yellow"), (50, "cyan")):
        d.ellipse([PX / 2 - r * s, PX / 2 - r * s, PX / 2 + r * s, PX / 2 + r * s], outline=col, width=3)
    d.rectangle([0, 0, PX, 30], fill="black"); d.text((6, 3), lab, fill="white", font=font)
    tiles.append(im)
n = 0
for p in range(0, len(tiles), 12):
    sheet = Image.new("RGB", (4 * PX, 3 * PX), "white")
    for i, t in enumerate(tiles[p:p + 12]):
        sheet.paste(t, ((i % 4) * PX, (i // 4) * PX))
    fn = os.path.join(OUT, f"planche_{n}.jpg"); sheet.save(fn, quality=85); print(fn); n += 1
