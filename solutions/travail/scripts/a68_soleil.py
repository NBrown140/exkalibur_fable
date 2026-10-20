"""A68 - Position du soleil (Meeus, Astronomical Algorithms, ch. 22, 25, 12 ; précision ~0,01 deg),
réfraction (Bennett) et demi-diamètre. Aucune dépendance externe.
"""
import math

D2R = math.pi / 180


def jd_from_date(y, m, d, h=0.0, julian=False):
    """Jour julien d'une date civile (UT). julian=True : calendrier julien."""
    if m <= 2:
        y -= 1; m += 12
    if julian:
        b = 0
    else:
        a = y // 100; b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5 + h / 24.0


def date_from_jd(jd):
    jd += 0.5; z = int(jd); f = jd - z
    a = z if z < 2299161 else z + 1 + int((z - 1867216.25) / 36524.25) - int(int((z - 1867216.25) / 36524.25) / 4)
    b = a + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e) + f
    m = e - 1 if e < 14 else e - 13
    y = c - 4716 if m > 2 else c - 4715
    return y, m, day


def sun_radec(jd):
    """Ascension droite et déclinaison apparentes (deg), distance (UA)."""
    T = (jd - 2451545.0) / 36525.0
    L0 = (280.46646 + 36000.76983 * T + 0.0003032 * T * T) % 360
    M = 357.52911 + 35999.05029 * T - 0.0001537 * T * T
    e = 0.016708634 - 0.000042037 * T
    Mr = M * D2R
    C = ((1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(Mr)
         + (0.019993 - 0.000101 * T) * math.sin(2 * Mr) + 0.000289 * math.sin(3 * Mr))
    lon = L0 + C
    nu = M + C
    R = 1.000001018 * (1 - e * e) / (1 + e * math.cos(nu * D2R))
    om = 125.04 - 1934.136 * T
    lam = lon - 0.00569 - 0.00478 * math.sin(om * D2R)
    eps0 = 23 + (26 + (21.448 - 46.815 * T - 0.00059 * T * T + 0.001813 * T ** 3) / 60) / 60
    eps = eps0 + 0.00256 * math.cos(om * D2R)
    ra = math.atan2(math.cos(eps * D2R) * math.sin(lam * D2R), math.cos(lam * D2R)) / D2R
    dec = math.asin(math.sin(eps * D2R) * math.sin(lam * D2R)) / D2R
    return ra % 360, dec, R


def gmst(jd):
    T = (jd - 2451545.0) / 36525.0
    return (280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000) % 360


def sun_azalt(jd, lat, lon):
    """Azimut (deg, depuis le nord, sens horaire) et hauteur géométrique (deg) du centre du soleil,
    parallaxe incluse ; demi-diamètre (deg)."""
    ra, dec, R = sun_radec(jd)
    H = (gmst(jd) + lon - ra) * D2R
    la, de = lat * D2R, dec * D2R
    alt = math.asin(math.sin(la) * math.sin(de) + math.cos(la) * math.cos(de) * math.cos(H))
    az = math.atan2(math.sin(H), math.cos(H) * math.sin(la) - math.tan(de) * math.cos(la))
    alt_d = alt / D2R - 8.794 / 3600 / R * math.cos(alt)
    sd = 0.266563 / R
    return (az / D2R + 180) % 360, alt_d, sd


def refraction(h_app, P=970.0, Tc=10.0):
    """Réfraction (deg) pour une hauteur apparente h_app (Bennett / Saemundsson), corrigée P (hPa), T (°C)."""
    h = max(h_app, -1.0)
    r = 1.0 / math.tan((h + 7.31 / (h + 4.4)) * D2R) / 60.0
    return r * (P / 1010.0) * (283.0 / (273.0 + Tc))


def apparent_alt(h_true, P=970.0, Tc=10.0):
    """Hauteur apparente à partir de la hauteur vraie (itération)."""
    ha = h_true
    for _ in range(6):
        ha = h_true + refraction(ha, P, Tc)
    return ha
