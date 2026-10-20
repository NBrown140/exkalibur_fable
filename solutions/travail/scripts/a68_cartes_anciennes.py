"""A68 - Mosaïques WMTS (Géoplateforme publique) : Cassini, état-major 1820-1866, orthophotos 1950-1965,
SCAN 25 (clé ign_scan_ws), orthophoto actuelle. Usage :
python3 -I a68_cartes_anciennes.py <sortie_dir> <couche> <zoom> <lat_min> <lat_max> <lon_min> <lon_max>
"""
import io, math, os, sys, time, urllib.request
from PIL import Image

LAYERS = {
    "cassini": ("https://data.geopf.fr/wmts", "BNF-IGNF_GEOGRAPHICALGRIDSYSTEMS.CASSINI", "PM_6_14", "image/png"),
    "em40": ("https://data.geopf.fr/wmts", "GEOGRAPHICALGRIDSYSTEMS.ETATMAJOR40", "PM_6_15", "image/jpeg"),
    "ortho1950": ("https://data.geopf.fr/wmts", "ORTHOIMAGERY.ORTHOPHOTOS.1950-1965", "PM_0_18", "image/png"),
    "ortho": ("https://data.geopf.fr/wmts", "ORTHOIMAGERY.ORTHOPHOTOS", "PM_0_19", "image/jpeg"),
    "scan25": ("https://data.geopf.fr/private/wmts?apikey=ign_scan_ws&", "GEOGRAPHICALGRIDSYSTEMS.MAPS.SCAN25TOUR", "PM", "image/jpeg"),
}


def tile(lat, lon, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def mosaic(out, layer, z, la0, la1, lo0, lo1):
    base, name, tms, fmt = LAYERS[layer]
    x0, y0 = tile(la1, lo0, z); x1, y1 = tile(la0, lo1, z)
    W = (int(x1) - int(x0) + 1) * 256; H = (int(y1) - int(y0) + 1) * 256
    img = Image.new("RGB", (W, H), "white")
    for ty in range(int(y0), int(y1) + 1):
        for tx in range(int(x0), int(x1) + 1):
            sep = "&" if base.endswith("&") else "?"
            url = (f"{base}{'' if base.endswith('&') else '?'}SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={name}"
                   f"&STYLE=normal&TILEMATRIXSET={tms}&TILEMATRIX={z}&TILEROW={ty}&TILECOL={tx}&FORMAT={fmt}")
            req = urllib.request.Request(url, headers={"Referer": "https://www.geoportail.gouv.fr/", "User-Agent": "Mozilla/5.0"})
            for k in range(4):
                try:
                    b = urllib.request.urlopen(req, timeout=60).read()
                    t = Image.open(io.BytesIO(b)).convert("RGB")
                    img.paste(t, ((tx - int(x0)) * 256, (ty - int(y0)) * 256))
                    break
                except Exception:
                    time.sleep(2 * (k + 1))
    # recadrage exact
    l = int((x0 - int(x0)) * 256); t_ = int((y0 - int(y0)) * 256)
    r = int((x1 - int(x0)) * 256); b_ = int((y1 - int(y0)) * 256)
    img = img.crop((l, t_, r, b_))
    fn = os.path.join(out, f"{layer}_z{z}_{la0:.4f}_{lo0:.4f}.jpg")
    img.save(fn, quality=90)
    print(fn, img.size)
    return fn


if __name__ == "__main__":
    a = sys.argv
    mosaic(a[1], a[2], int(a[3]), *map(float, a[4:8]))
