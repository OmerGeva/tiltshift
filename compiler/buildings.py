"""Reconcile survey buildings with regional footprints. Keep stable identities across zooms."""
import math
import re
import zlib
import shapely as sh
import massing
from store import polygons
from streets import num
from tile import rings, clamp


def seed(x, y):
    return zlib.crc32(f"{x:.1f}/{y:.1f}".encode()) & 255


def skin(height, age, role, material, variant, place):
    # These are illustrative families, not observations of the exterior.
    role, material = role.lower(), material.lower()
    if material in ("glass", "glass_panels") or (
            height >= 68 and (age >= 1955 or (not age and variant % 4 != 0))):
        return 3 + variant % 2
    if role in ("garage", "industrial", "warehouse", "parking") or role.startswith("g"):
        return 5
    if age and age <= 1940 and height >= 42:
        return 1
    if material in ("brick", "red_brick") or (
            place != "sf" and (age < 1950 or not age) and height < 37 and variant % 4 < 2):
        return 2 if variant % 3 else 6
    if height < 14 and variant % 4:
        return 7
    return 0 if variant % 5 else 1


def distinct_outlines(records):
    """Collapse coincident extrusions including rings in reverse order.

    A Boston OBJ can include multiple identical outlines for the same
    tower at different elevations. All our walls start at local grade, so
    only the tallest is visible. Prefer the richer roof on an exact tie.
    """
    selected = {}
    for p, t in records:
        key = p.normalize().wkb
        if key not in selected or (t[1],len(t[-1])) > (selected[key][1][1],len(selected[key][1][-1])):
            selected[key] = (p,t)
    return list(selected.values())


def match(records, city, *, references=None):
    """Optionally record the exact source key of each accepted volume.
    Reference order matches the returned buildings, after all rejections.
    """
    municipal, infill = [], []
    for k, t, p in records:
        if k == "building":
            municipal.append((p, t))
        elif k == "infill":
            infill.append((p, t))
    volumes = massing.Parts(records)
    if city.key == "bos":
        municipal = distinct_outlines(municipal)
    source = [g for g, _ in municipal]
    official = sh.STRtree(source)
    suggestions = {}
    extras = []
    for p, tags in infill:
        name, h, levels, floor, role, mat, roof, colour, year, ref = tags
        if role in ("bridge", "greenhouse", "canopy") or num(floor) > 2 or p.area < 7:
            continue
        if not p.is_valid:
            p = p.buffer(0)
        if p.is_empty or p.geom_type != "Polygon":
            continue
        hit = official.query(p.representative_point(), predicate="intersects")
        if len(hit):
            for index in hit:
                if .45 < p.area / max(1, source[index].area) < 2.2:
                    suggestions[index] = tags
            continue
        # Reject partial duplicates at survey/footprint seams and in dense row houses.
        overlap = official.query(p, predicate="intersects")
        if any(p.intersection(source[i] if source[i].is_valid else source[i].buffer(0)).area
               > .18*p.area for i in overlap):
            continue
        n = int(num(levels))
        year = int(num(year))
        height = num(h, n*3.14+.8 if n else 0)
        assumed = not height
        if not height:
            height = 3.3 if role in ("hut", "garage", "shed", "garages", "kiosk") else (
                8.1 if p.area < 170 else (11.8 if p.area < 350 else 15.2))
        extras.append((p, [str(ref), height, year, n, role, []], mat, False, assumed))

    buildings = []
    for i, (p, r) in enumerate(municipal):
        ref, h, year, levels, role, faces = r
        if p.is_empty:
            continue
        if not p.is_valid:
            p = p.buffer(0)
        if p.is_empty:
            continue
        material = ""
        if i in suggestions:
            t = suggestions[i]
            material = t[5]
            if not levels:
                levels = int(num(t[2]))
            # Some surveys caught new towers during construction. Use a
            # newer tagged roof only if the footprint and floor count agree.
            tagged = num(t[1])
            growing = not faces and levels>12 and h < levels*2.25 and 2.5*levels < tagged < 6.1*levels
            if h < 1.5 or growing or (city.key == "sf" and tagged > max(70,1.6*h)):
                h = tagged
        assumed = not (1.5 <= h < 650) and not 0 < levels < 150
        if not (1.5 <= h < 650):
            h = levels*3.1 if 0 < levels < 150 else (4.2 if p.area < 55 else 9.5)
        for part in polygons(p):
            buildings.append((part, [ref, h, year, levels, role, faces], material, True, assumed))
    result = []
    for p, info, mat, measured, assumed in (buildings + extras):
        ref, height, year, levels, role, faces = info
        if not 0.5 <= height <= 620 or p.area < 5:
            continue
        source = 'survey' if faces else 'assumed' if assumed else 'flat'
        # The 3DEP snapshot is historical. Do not fit the roof of a
        # previous development to a newer building on the same lot.
        if not faces and year > city.config.get('lidar',{}).get('through',9999):
            source = 'newer'
        if not faces:
            faces = volumes.fit(p,height)
            if faces:
                source = 'parts'
        if len(faces)>900:
            source = 'flat'
        if isinstance(ref, str) and ref.startswith("3DEP/"):
            source = 'hudson'
        xy = p.centroid.coords[0]
        variant = seed(*xy)
        style = skin(height, year, role, mat, variant, city.key)
        if levels < 1 or not 2.3 < height / levels < 5.8:
            levels = max(1, round(height / (3.8 if style in (3, 4, 5) else 3.15)))
        result.append((p, xy, height, style, variant, levels, faces, source, measured))
        if references is not None:
            references.append(ref)
    return result


def simplify_faces(faces, detail, height):
    parts = []
    for face in faces:
        if len(face[0]) < 3:
            continue
        z = [q[2] for q in face[0]]
        if max(z) < .4 or max(z) > min(630, height*2.3 + 15):
            continue
        h = sum(z) / len(z)
        if detail == 3 and max(z)-min(z) > .25:
            parts.append((0, face))
        else:
            if len(face[0]) > 7:
                plane = sh.Polygon([q[:2] for q in face[0]],
                                   [[q[:2] for q in hole] for hole in face[1:] if len(hole) >= 3])
                if not plane.is_valid:
                    plane = plane.buffer(0)
                for p in polygons(plane.simplify(.08 if detail == 3 else .42)):
                    if p.area > .5:
                        parts.append((h, list(rings(p))))
            else:
                parts.append((h, face))
    return parts


def sections(d, building):
    poly, ctr, h, style, variant, levels, faces, source, measured = building
    if (d == 0 and h < 43 and poly.area < 4500) or (d == 1 and h < 10 and poly.area < 180):
        return []
    if d < 3 and poly.area < (16 if d == 2 else 40):
        return []
    # The two neighbourhood levels can be neighbours on screen. They
    # must agree on the exposed roofs, setbacks and shadow of each tower.
    # Keep the same tiers, even when a district uses compact wall vertices.
    if d == 1 and faces and h >= 32:
        d = 2
    pieces = []
    if faces and ((d == 3 and len(faces) <= 900) or (d == 2 and h > 36 and len(faces) < 40)):
        pieces = simplify_faces(faces, d, h)
    elif faces and d<3:
        pieces = massing.coarse(poly, faces, h, d)
    if not pieces:
        p = poly.simplify([3.5, 1.7, .62, .14][d])
        pieces = [(h, list(rings(part))) for part in polygons(p)]
    return pieces


def write(tile, building):
    pieces = sections(tile.level,building)
    if not pieces:
        return False
    _, ctr, h, style, variant, levels, *_ = building
    tile.building(ctr, style, variant, levels, h, pieces)
    return True
