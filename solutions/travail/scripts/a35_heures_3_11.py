"""A35 — Les 3e et 11e heures du soleil vues du rempart (parabole des ouvriers, Mt 20) et la corde de 10 stades."""
import math, json
from pyproj import Geod
g = Geod(ellps="WGS84")
TOUR = (6.0308, 45.4291)      # lon, lat
K = {"K1": (6.04166, 45.42337), "K2": (6.04783, 45.42204), "K3": (6.04490, 45.43359),
     "K4": (6.05150, 45.41707), "K5": (6.03404, 45.42898), "K6": (6.03015, 45.41428), "N1": (6.05584, 45.41630),
     "chateau Bayard": (6.0186, 45.4234)}
lat = math.radians(TOUR[1])
def sun_az(dec_deg, ha_deg):
    d = math.radians(dec_deg); h = math.radians(ha_deg)
    alt = math.asin(math.sin(lat)*math.sin(d) + math.cos(lat)*math.cos(d)*math.cos(h))
    az = math.atan2(math.sin(h), math.cos(h)*math.sin(lat) - math.tan(d)*math.cos(lat))  # from south, west positive
    return (math.degrees(az) + 180) % 360, math.degrees(alt)
def temporal_hour_ha(dec_deg, hour, frac):
    """hour angle at fraction `frac` of temporal hour `hour` (1..12) between sunrise and sunset"""
    d = math.radians(dec_deg)
    H0 = math.degrees(math.acos(-math.tan(lat)*math.tan(d)))  # half day arc
    return -H0 + (hour - 1 + frac) * (2*H0/12)
STADE = 185.0
for label, dec in [("equinoxe (dec 0)", 0.0), ("30 avril (dec +14.9)", 14.9), ("25 mars julien 1524 (dec +5.6)", 5.6)]:
    print("=== jour :", label)
    for conv, frac in [("debut d'heure", 0.0), ("milieu", 0.5), ("fin d'heure (tierce=9h)", 1.0)]:
        az3, alt3 = sun_az(dec, temporal_hour_ha(dec, 3, frac))
        az11, alt11 = sun_az(dec, temporal_hour_ha(dec, 11, frac))
        theta = (az11 - az3) % 360
        R = 10*STADE / (2*math.sin(math.radians(theta/2)))
        lon3, lat3, _ = g.fwd(*TOUR, az3, R); lon11, lat11, _ = g.fwd(*TOUR, az11, R)
        d3 = {k: g.inv(lon3, lat3, *v)[2] for k, v in K.items()}
        d11 = {k: g.inv(lon11, lat11, *v)[2] for k, v in K.items()}
        n3 = min(d3, key=d3.get); n11 = min(d11, key=d11.get)
        print(f" {conv:24s} az3={az3:6.1f} (alt {alt3:4.1f}) az11={az11:6.1f} (alt {alt11:4.1f}) angle={theta:6.1f} R={R:6.0f} m"
              f" | 3e: {lat3:.5f},{lon3:.5f} -> {n3} a {d3[n3]:.0f} m | 11e: {lat11:.5f},{lon11:.5f} -> {n11} a {d11[n11]:.0f} m")
# trine (120 deg) with the sun ray at hour 3 as one of the two
print("=== trigone 120 deg, R = 1068 m : points a 1068 m dans l'azimut de la 3e heure")
for label, dec in [("equinoxe", 0.0), ("30 avril", 14.9)]:
    for conv, frac in [("debut", 0.0), ("fin", 1.0)]:
        az3, _ = sun_az(dec, temporal_hour_ha(dec, 3, frac))
        lon3, lat3, _ = g.fwd(*TOUR, az3, 1068)
        d3 = {k: g.inv(lon3, lat3, *v)[2] for k, v in K.items()}; n3 = min(d3, key=d3.get)
        print(f" {label:9s} {conv:6s} az3={az3:6.1f}: {lat3:.5f},{lon3:.5f} -> {n3} a {d3[n3]:.0f} m")
# distances/azimuts of candidates from the tower
print("=== candidats depuis la tour")
for k, v in K.items():
    az, _, d = g.inv(*TOUR, *v); print(f" {k:14s} cap {az%360:6.1f} dist {d:6.0f} m")
