#!/usr/bin/env python3
"""Serveur local des cartes de terrain, avec écriture du cap dans l'EXIF des photos.

    python3 solutions/carte_terrain/serveur_carte.py   # puis http://localhost:8765/terrain_2026-11-10/carte_photos_K7.html

Sert le dossier solutions/carte_terrain. Pour chaque sortie (un sous-dossier qui contient photos/) :
  GET  /<sortie>/api/caps        -> {fichier: {"v": cap, "ref": "M"|"T", "orig": {...} | null}}
  POST /<sortie>/api/cap         {"f": fichier, "cap": degrés vrais}
       écrit GPSImgDirection = cap et GPSImgDirectionRef = "T" (nord vrai) dans
       <sortie>/photos/<f> et, s'il existe, <sortie>/originaux/<f>.
L'écriture est sans perte : seuls les 10 octets de la valeur sont réécrits, l'image n'est pas réencodée.
La première valeur EXIF de chaque photo est conservée dans <sortie>/caps_origine.json.
"""
import json, os, re, struct, sys, tempfile
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

RACINE = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
NOM_OK = re.compile(r'^[\w.-]+\.jpe?g$', re.I)


# ---------- EXIF : localisation des champs GPSImgDirection(Ref) ----------

def _gps_cap_offsets(data):
    """Renvoie (endian, off_ref, off_val) : positions absolues dans le fichier
    de la valeur ASCII de GPSImgDirectionRef (2 octets) et du RATIONAL de GPSImgDirection (8 octets)."""
    if data[:2] != b'\xff\xd8':
        raise ValueError('pas un JPEG')
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            raise ValueError('JPEG mal formé')
        marker = data[i + 1]
        size = struct.unpack('>H', data[i + 2:i + 4])[0]
        if marker == 0xE1 and data[i + 4:i + 10] == b'Exif\x00\x00':
            t = i + 10  # début de l'en-tête TIFF
            e = '<' if data[t:t + 2] == b'II' else '>'
            u16 = lambda o: struct.unpack(e + 'H', data[t + o:t + o + 2])[0]
            u32 = lambda o: struct.unpack(e + 'I', data[t + o:t + o + 4])[0]

            def entries(ifd):
                n = u16(ifd)
                for k in range(n):
                    o = ifd + 2 + 12 * k
                    yield u16(o), u16(o + 2), u32(o + 4), o + 8  # tag, type, count, offset du champ valeur

            gps = next((u32(vo) for tag, _, _, vo in entries(u32(4)) if tag == 0x8825), None)
            if gps is None:
                raise ValueError('pas de bloc GPS')
            off_ref = off_val = None
            for tag, typ, cnt, vo in entries(gps):
                if tag == 0x0010 and typ == 2 and cnt <= 4:
                    off_ref = t + vo
                elif tag == 0x0011 and typ == 5 and cnt == 1:
                    off_val = t + u32(vo)
            if off_ref is None or off_val is None:
                raise ValueError('pas de champ GPSImgDirection')
            return e, off_ref, off_val
        if marker == 0xDA:
            break
        i += 2 + size
    raise ValueError('pas de bloc EXIF')


def lire_cap(path):
    data = open(path, 'rb').read()
    e, off_ref, off_val = _gps_cap_offsets(data)
    num, den = struct.unpack(e + 'II', data[off_val:off_val + 8])
    return {'v': round(num / den, 2) if den else None, 'ref': data[off_ref:off_ref + 1].decode('ascii', 'replace')}


def ecrire_cap(path, cap):
    data = bytearray(open(path, 'rb').read())
    e, off_ref, off_val = _gps_cap_offsets(bytes(data))
    data[off_ref:off_ref + 2] = b'T\x00'
    data[off_val:off_val + 8] = struct.pack(e + 'II', int(round(cap * 100)) % 36000, 100)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix='.tmp')
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
    os.replace(tmp, path)


# ---------- serveur ----------

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=RACINE, **k)

    def _sortie(self, suffixe):
        m = re.match(r'^/([\w.-]+)/api/' + suffixe + r'$', self.path.split('?')[0])
        if not m:
            return None
        d = os.path.join(RACINE, m.group(1))
        return d if os.path.isdir(os.path.join(d, 'photos')) else None

    def _json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(b)

    def end_headers(self):
        if self.path.lower().endswith(('.jpg', '.jpeg', '.html')):
            self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        d = self._sortie('caps')
        if d is None:
            return super().do_GET()
        orig = _journal(d)
        out = {}
        for f in sorted(os.listdir(os.path.join(d, 'photos'))):
            if NOM_OK.match(f):
                try:
                    out[f] = dict(lire_cap(os.path.join(d, 'photos', f)), orig=orig.get(f))
                except ValueError as ex:
                    out[f] = {'v': None, 'err': str(ex)}
        self._json(200, out)

    def do_POST(self):
        d = self._sortie('cap')
        if d is None:
            return self._json(404, {'err': 'inconnu'})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            f, cap = body['f'], float(body['cap']) % 360
            if not NOM_OK.match(f) or not os.path.isfile(os.path.join(d, 'photos', f)):
                raise ValueError('photo inconnue')
            journal = _journal(d)
            if f not in journal:  # garde la toute première valeur du téléphone
                journal[f] = lire_cap(os.path.join(d, 'photos', f))
                json.dump(journal, open(os.path.join(d, 'caps_origine.json'), 'w'), ensure_ascii=False, indent=1)
            ecrits = []
            for sous in ('photos', 'originaux'):
                p = os.path.join(d, sous, f)
                if os.path.isfile(p):
                    ecrire_cap(p, cap)
                    ecrits.append(sous)
            self._json(200, dict(lire_cap(os.path.join(d, 'photos', f)), f=f, ecrits=ecrits, orig=journal[f]))
        except (ValueError, KeyError, json.JSONDecodeError) as ex:
            self._json(400, {'err': str(ex)})


def _journal(d):
    p = os.path.join(d, 'caps_origine.json')
    return json.load(open(p)) if os.path.isfile(p) else {}


if __name__ == '__main__':
    print(f'http://localhost:{PORT}/  (dossier {RACINE})')
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
