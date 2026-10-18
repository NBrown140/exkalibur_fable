"""A37 — angles des 24 sièges de la Table ronde de Winchester, mesurés sur la photo Commons
(King_Arthur's_Round_Table_at_Winchester_Castle...png, 1550x1550, fond transparent).
Usage : uv run --with pyproj --with numpy --with pillow python -I a37_table_angles.py <table.png>
Sortie : largeur des secteurs, angle (azimut depuis le haut = place du roi) du centre de chaque siège.
"""
import sys, math
import numpy as np
from PIL import Image

KNIGHTS = ["Galahallt","Launcelot","Gauen","Percyvale","Lyonell","Trystram","Garethe","Bedwere",
           "Blubrys","Lacotemale Tayle","Lucane","Plomyde","Lamorak","Bors","Safer","Pelleus","Kay",
           "Ectorde Marys","Dagonet","Degore","Brumear","Lybyus Dysconyus","Alynore","Mordrede"]

def main(path):
    ima = Image.open(path)
    rgb = np.array(ima.convert('RGB')).astype(int)
    A = np.array(ima.split()[-1]) > 0
    B = A & ~(np.roll(A,1,0)&np.roll(A,-1,0)&np.roll(A,1,1)&np.roll(A,-1,1))
    by, bx = np.nonzero(B)
    M = np.c_[2*bx, 2*by, np.ones(len(bx))]
    sol = np.linalg.lstsq(M, bx**2+by**2, rcond=None)[0]
    cx, cy = sol[0], sol[1]; R = math.sqrt(sol[2]+cx**2+cy**2)
    def green(th, rr):
        x = cx+rr*R*math.sin(math.radians(th)); y = cy-rr*R*math.cos(math.radians(th))
        r, g, b = rgb[int(round(y)), int(round(x))]
        return 1 if (g-r > 8 and g-b > 8) or (r < 130 and g < 150 and b < 130) else 0
    ths = np.arange(0, 360, 0.1)
    votes = np.array([1 if sum(green(t, rr) for rr in np.linspace(0.45, 0.78, 12)) >= 6 else 0 for t in ths])
    bnd = [ths[i] for i in range(len(ths)) if votes[i] != votes[i-1]]
    clean = []
    for b in bnd:
        if clean and b-clean[-1] < 4: clean.pop()
        else: clean.append(b)
    # secteurs lisibles hors panneau du roi : de ~27° (début Launcelot) à ~332° (début Mordrede)
    inside = [b for b in clean if 20 < b < 340]
    widths = np.diff(inside)
    w = (inside[-1]-inside[0])/(len(inside)-1)
    print(f"centre=({cx:.1f},{cy:.1f}) R={R:.1f}  frontières lisibles={len(inside)}  largeur moyenne={w:.2f}°  (360/26={360/26:.2f}, 360/25={360/25:.2f}, 360/24=15)")
    print("largeurs individuelles:", np.round(widths, 1))
    # modèle : 24 sièges de 360/26 ; place du roi = 2 unités centrées sur 0°
    u = 360/26
    print("\nModèle 26 unités (roi = 2 unités en haut) — azimut du centre de chaque siège :")
    for k, n in enumerate(KNIGHTS, 1):
        start = u + (k-1)*u
        print(f"{k:2d} {n:18s} secteur [{start:6.1f}, {start+u:6.1f}]  centre {start+u/2:6.1f}°")
    # modèle alternatif : 25 unités (roi = 1 unité)
    u = 360/25
    print("\nModèle 25 unités (roi = 1 unité) — azimut du centre :")
    for k, n in enumerate(KNIGHTS, 1):
        start = u/2 + (k-1)*u
        print(f"{k:2d} {n:18s} centre {start+u/2:6.1f}°")

if __name__ == '__main__':
    main(sys.argv[1])
