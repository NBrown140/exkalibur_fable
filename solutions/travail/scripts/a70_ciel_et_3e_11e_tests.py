#!/usr/bin/env python3
"""Reproducible, deliberately parameter-locked tests for A70.

Reads the existing A64 junction inventory; writes no files. Run with the
project's requested interpreter from the repository root.
"""
from __future__ import annotations

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
JUNCTIONS = ROOT / "solutions/travail/scripts/a64_jonctions.json"
R_TARGET = 1850.0
R_LO, R_HI = 1850.0 * 0.99, 1850.0 * 1.01
TOWER = (45.42910, 6.03080)
RUE = (45.42977, 6.03118)
BAYARD = (45.42341, 6.01857)
K1 = (45.42337, 6.04166)
MM_RILL = (45.42380, 6.04230)
EARTH_R = 6371008.8


def inv(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float]:
    """Spherical distance (m) and initial true bearing (degrees clockwise N)."""
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dl = lon2 - lon1
    dp = lat2 - lat1
    h = math.sin(dp / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dl / 2) ** 2
    d = 2 * EARTH_R * math.asin(min(1.0, math.sqrt(h)))
    y = math.sin(dl) * math.cos(lat2)
    x = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dl)
    return d, math.degrees(math.atan2(y, x)) % 360


def dest(start: tuple[float, float], bearing: float, distance: float) -> tuple[float, float]:
    lat1, lon1 = map(math.radians, start)
    t = distance / EARTH_R
    br = math.radians(bearing)
    lat2 = math.asin(math.sin(lat1) * math.cos(t) + math.cos(lat1) * math.sin(t) * math.cos(br))
    lon2 = lon1 + math.atan2(math.sin(br) * math.sin(t) * math.cos(lat1), math.cos(t) - math.sin(lat1) * math.sin(lat2))
    return math.degrees(lat2), (math.degrees(lon2) + 540) % 360 - 180


def angle_delta(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def main() -> None:
    raw = json.loads(JUNCTIONS.read_text())
    pts = [(float(j["lat"]), float(j["lon"]), j) for j in raw]
    anchors = {"tour": TOWER, "rue": RUE, "Bayard": BAYARD}
    print(f"DATA {len(pts)} junctions; strict distance band {R_LO:.1f}–{R_HI:.1f} m")

    # The Bayard-centre claim is checked against the FAQ's strict 1% band.
    by_dist = []
    by_east = []
    for lat, lon, j in pts:
        d, az = inv(BAYARD, (lat, lon))
        if R_LO <= d <= R_HI:
            by_dist.append((d, az, lat, lon, j))
        if R_LO <= d <= R_HI and angle_delta(az, 90) <= 1:
            by_east.append((d, az, lat, lon, j))
    print(f"BAYARD_CENTER_RING {len(by_dist)}; ring_and_90±1deg {len(by_east)}")
    for row in sorted(by_east, key=lambda x: abs(x[1] - 90))[:8]:
        print("  BAYARD_E", *(f"{v:.3f}" for v in row[:2]), f"{row[2]:.5f},{row[3]:.5f}")
    for row in sorted(by_dist, key=lambda x: angle_delta(x[1], 90))[:3]:
        print("  BAYARD_RING_NEAREST_E", f"d={row[0]:.2f}", f"az={row[1]:.2f}", f"{row[2]:.5f},{row[3]:.5f}")
    for name, p in (("K1", K1), ("K1_rill", MM_RILL)):
        d, az = inv(BAYARD, p)
        print(f"BAYARD_{name} {d:.2f}m {100*(d/R_TARGET-1):+.3f}% az={az:.2f}")

    # Rock centres (not printed numeral centres) measured in A29 on the
    # 2560x1920 image. Image y points south; these are the equal diagonals.
    marks = {"3": (952.0, 300.0), "11": (2250.0, 830.0), "5": (830.0, 1020.0), "1": (2190.0, 1360.0), "cross": (1472.0, 717.0)}
    def image_bearing(a: str, b: str) -> tuple[float, float]:
        ax, ay = marks[a]
        bx, by = marks[b]
        dx, north = bx - ax, ay - by
        return math.hypot(dx, north), math.degrees(math.atan2(dx, north)) % 360

    d311, az311 = image_bearing("3", "11")
    d51, az51 = image_bearing("5", "1")
    scale = R_TARGET / ((d311 + d51) / 2)
    print(f"IMAGE_DIAGONALS {d311:.2f}px/{d51:.2f}px delta={100*(d51/d311-1):+.3f}% scale={scale:.6f}m/px")
    print(f"IMAGE_BEARINGS 3->11={az311:.3f}deg; 5->1={az51:.3f}deg")
    for name in ("3", "11", "5", "1"):
        d, az = image_bearing("cross", name)
        print(f"CROSS_TO_{name} {d*scale:.1f}m bearing={az:.2f}deg")

    # Direct, no-rotation mapping: image top = north, one labelled image point
    # is the named anchor, and the equal diagonal is scaled to exactly 10 stades.
    mappings = [("3", "11", az311), ("11", "3", (az311 + 180) % 360),
                ("5", "1", az51), ("1", "5", (az51 + 180) % 360)]
    for anchor_name, anchor in anchors.items():
        for src, dst_name, az in mappings:
            target = dest(anchor, az, R_TARGET)
            nearest = min((inv(target, (lat, lon))[0], lat, lon) for lat, lon, _ in pts)
            print(f"FIXED_IMAGE {anchor_name} maps {src} to anchor; {dst_name}={target[0]:.5f},{target[1]:.5f}; nearest_junction={nearest[0]:.1f}m")
        for mark in ("3", "11", "5", "1"):
            px, py = marks[mark]
            cx, cy = marks["cross"]
            radius_px, bearing = math.hypot(px - cx, cy - py), image_bearing("cross", mark)[1]
            target = dest(anchor, bearing, radius_px * scale)
            nearest = min(inv(target, (lat, lon))[0] for lat, lon, _ in pts)
            print(f"FIXED_IMAGE {anchor_name} maps cross to anchor; mark_{mark}={target[0]:.5f},{target[1]:.5f}; nearest_junction={nearest:.1f}m")

    # A65 gives approximate Machrie Moor offsets relative to MM1: MM3=(-67,+52)
    # and MM11=(+141,+31) metres (east,north). Preserve north-up and set the
    # scale only by the stated 10-stade separation.
    mm_e, mm_n = 141 - (-67), 31 - 52
    mm_bearing = math.degrees(math.atan2(mm_e, mm_n)) % 360
    mm_length = math.hypot(mm_e, mm_n)
    print(f"MACHRIE_3_TO_11 raw={mm_length:.1f}m bearing={mm_bearing:.2f}deg; scale_for_1850={R_TARGET/mm_length:.3f}")
    for anchor_name, anchor in anchors.items():
        target = dest(anchor, mm_bearing, R_TARGET)
        nearest = min(inv(target, (lat, lon))[0] for lat, lon, _ in pts)
        print(f"MACHRIE_FIXED {anchor_name} maps MM3 to anchor; MM11={target[0]:.5f},{target[1]:.5f}; nearest_junction={nearest:.1f}m")

    # Zodiac/trigone hypothesis: 3rd and 11th separated by 120 degrees, chord
    # exactly 1850m, so both lie 1068.1m from the departure point. No free
    # rotation: test the cardinal north-up placement (0/120) and the visual
    # 3->cross ray from A29 as the first ray. A 1% radial tolerance is generous.
    radius120 = R_TARGET / math.sqrt(3)
    visual_ray = image_bearing("3", "cross")[1]
    for name, anchor in anchors.items():
        for first_ray, label in ((0.0, "north_up"), (visual_ray, "image_3_to_cross")):
            q1 = dest(anchor, first_ray, radius120)
            q2 = dest(anchor, first_ray + 120, radius120)
            n1 = min(inv(q1, (lat, lon))[0] for lat, lon, _ in pts)
            n2 = min(inv(q2, (lat, lon))[0] for lat, lon, _ in pts)
            hits1 = sum(inv(q1, (lat, lon))[0] <= 25 for lat, lon, _ in pts)
            hits2 = sum(inv(q2, (lat, lon))[0] <= 25 for lat, lon, _ in pts)
            print(f"TRIGONE_FIXED {name} {label} r={radius120:.2f}m; nearest={n1:.1f}/{n2:.1f}m; hits25m={hits1}/{hits2}")

    # Other chord constructions explicitly motivated by the image/previous
    # reports. The free-rotation count is only a sensitivity check; the
    # parameter-free count fixes both absolute bearings in advance.
    angles = [(65.0, "E11_65"), (90.0, "right_angle"), (120.0, "zodiac_trigone"),
              (128.73, "image_3_cross_11_axis"), (130.9, "22_tarot"), (180.0, "opposite")]
    # Convert geographic coordinates to local east/north vectors around anchor.
    def local(anchor: tuple[float, float], p: tuple[float, float]) -> tuple[float, float]:
        d, az = inv(anchor, p)
        ar = math.radians(az)
        return d * math.sin(ar), d * math.cos(ar)

    for name, anchor in anchors.items():
        vectors = [(*local(anchor, (lat, lon)), lat, lon, j) for lat, lon, j in pts]
        for target_angle, label in angles:
            free_rotation_pairs = 0
            min_err = float("inf")
            best = None
            # This checks whether both endpoints are points on the fixed-radius
            # circle predicted by a central angle. It does not rotate/fit the pair.
            radius = R_TARGET / (2 * math.sin(math.radians(target_angle / 2))) if target_angle else math.inf
            for i, (x1, y1, lat1, lon1, j1) in enumerate(vectors):
                d1 = math.hypot(x1, y1)
                if abs(d1 - radius) > radius * .01:
                    continue
                a1 = math.degrees(math.atan2(x1, y1)) % 360
                for x2, y2, lat2, lon2, j2 in vectors[i + 1:]:
                    d2 = math.hypot(x2, y2)
                    if abs(d2 - radius) > radius * .01:
                        continue
                    d = inv((lat1, lon1), (lat2, lon2))[0]
                    if R_LO <= d <= R_HI:
                        free_rotation_pairs += 1
                        a2 = math.degrees(math.atan2(x2, y2)) % 360
                        err = abs(angle_delta(a1, a2) - target_angle)
                        if err < min_err:
                            min_err, best = err, (lat1, lon1, lat2, lon2)
            first_ray = visual_ray if label == "image_3_cross_11_axis" else 0.0
            rays = []
            for ray in (first_ray, first_ray + target_angle):
                rays.append([
                    (lat, lon) for x, y, lat, lon, _j in vectors
                    if abs(math.hypot(x, y) - radius) <= radius * .01
                    and angle_delta(math.degrees(math.atan2(x, y)) % 360, ray) <= 1.0
                ])
            fixed_pairs = sum(
                R_LO <= inv(p, q)[0] <= R_HI
                for p in rays[0] for q in rays[1]
            )
            print(f"CHORD_FIXED {name} {label} radius={radius:.1f}m free_rotation_pairs={free_rotation_pairs} fixed_ray_hits={len(rays[0])}/{len(rays[1])} fixed_bearing_pairs={fixed_pairs}")

    # Counts in the actual 10-stade annulus and a uniform-area baseline for
    # arbitrary anchors: emphasizes that a lone distance match is not rare.
    for name, anchor in anchors.items():
        n = sum(R_LO <= inv(anchor, (lat, lon))[0] <= R_HI for lat, lon, _ in pts)
        print(f"ANNULUS {name} {n}/{len(pts)}={100*n/len(pts):.2f}%")

    # Base rate: all junction pairs in the strict 1% band, and intersections
    # with the A64 soft/strict filters reconstructed from the stored fields.
    lat0 = math.radians(TOWER[0])
    metres_per_degree = 111194.9
    metres_lon = metres_per_degree * math.cos(lat0)
    def xy(p: tuple[float, float]) -> tuple[float, float]:
        return (p[1] - TOWER[1]) * metres_lon, (p[0] - TOWER[0]) * metres_per_degree
    xy_pts = [xy((lat, lon)) for lat, lon, _ in pts]
    def soft(j: dict) -> bool:
        return (float(j.get("vis_tour", -99)) > 0 or float(j.get("vis_rue", -99)) > 0) and float(j.get("d_hydro", 1e9)) <= 100 and float(j.get("d_bat", 0)) >= 100
    soft_pairs = strict_pairs = all_pairs = 0
    for i, (lat1, lon1, j1) in enumerate(pts):
        x1, y1 = xy_pts[i]
        for k in range(i + 1, len(pts)):
            lat2, lon2, j2 = pts[k]
            x2, y2 = xy_pts[k]
            dx, dy = x1 - x2, y1 - y2
            if abs(dx) > 1850 + 18.5 or abs(dy) > 1850 + 18.5:
                continue
            d = math.hypot(dx, dy)
            if abs(d - 1850) <= 18.5:
                all_pairs += 1
                if soft(j1) and soft(j2):
                    soft_pairs += 1
                    if j1.get("public") and j2.get("public"):
                        strict_pairs += 1
    print(f"JUNCTION_PAIRS_10_STADES all={all_pairs}; both_A64_soft={soft_pairs}; both_soft_and_public={strict_pairs}")


if __name__ == "__main__":
    main()
