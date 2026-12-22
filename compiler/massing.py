"""Recover stepped rooflines at all map scales.

Prefer surveyed roof faces. Where the city only has one height for a parcel,
match the separately mapped building:part polygons inside the same footprint.
All results keep the parcel's ID and centroid, including at low zoom.
"""
from collections import defaultdict

import shapely as sh

from store import polygons
from streets import num
from tile import rings


def column(p, h):
    return [[(x, y, h) for x, y in path] for path in rings(p)]


def cleaned(g):
    return g if g.is_valid else g.buffer(0)


def footprints(p, tiers, default):
    # A higher roof owns its shadow on the ground. Subtract that part
    # from lower roofs to avoid overlapping faces and double lighting.
    remaining = sh.set_precision(p, .08)
    result = []
    for height, outlines in sorted(tiers.items(), reverse=True):
        if remaining.is_empty:
            break
        mask = sh.union_all([sh.set_precision(g, .08) for g in outlines]).buffer(0)
        occupied = sh.intersection(remaining, mask, grid_size=.08)
        for v in polygons(occupied):
            if v.area >= 1.5:
                result.append(column(v, height))
        remaining = sh.difference(remaining, mask, grid_size=.08).buffer(0)
    if remaining.area > .32*p.area:
        return []
    for v in polygons(remaining):
        # Ignore tiny gaps between different surveys of the same outer wall.
        if v.area > max(7, .006*p.area) and v.area/v.length > .30:
            result.append(column(v, default))
    return result


class Parts:
    def __init__(self, records):
        layers = [r for r in records if r[0] in ("infill","part") and (r[1][1] or r[1][2])]
        self.records = layers
        self.tree = sh.STRtree([r[2] for r in layers])

    def fit(self, p, height):
        if not self.records or height < 14 or p.area < 78:
            return []
        parts = defaultdict(list)
        shells = []
        for idx in self.tree.query(p):
            kind, props, outline = self.records[idx]
            h = num(props[1]) or 3.33*num(props[2])
            if not 1.8 < h < min(627,1.45*height+6) or not 4 < outline.area < 1.44*p.area:
                continue
            outline = cleaned(outline)
            if outline.is_empty or not outline.intersects(p):
                continue
            if outline.intersection(p).area < .63*outline.area:
                continue
            if kind == "part":
                # Thin antennas and spans raised high above a roof are not towers.
                if num(props[3]) > .75*h and outline.area < .045*p.area:
                    continue
                parts[round(h,1)].append(outline)
            elif .075 < outline.area/p.area < .91:
                shells.append((round(h,1),outline))
        if not parts:
            return []
        # A surveyed complex can enclose two individually named buildings.
        # A tower's unsegmented parent must not fill its own setbacks.
        for h, g in shells:
            if h < height*.76:
                parts[h].append(g)
        if len(parts) < 2 or len(parts) > 150:
            return []
        peak = max(parts)
        if not height*.73 < peak < height*1.38 or min(parts) > peak*.94:
            return []
        # Municipal roof height is a better datum than the tip of a mast.
        scale = height/peak
        tiers = {round(h*scale, 2): geoms for h, geoms in parts.items()}
        result = footprints(p, tiers, max(height*.14,min(tiers)))
        if len(result)<2 or len(result)>360:
            return []
        return result


def coarse(p, faces, height, level):
    """Merge a detailed roof into a few broad terraces for the skyline.

    Preserve the relative areas of the tower, wings and main podium. A
    spire-sized piece of rooftop equipment doesn't make the whole parcel tall.
    """
    if height < (72,50,32)[level] or p.area < 210 or len(faces)<2:
        return []
    groups = defaultdict(list)
    step = max(4.,height/(3,5,8)[level])
    for paths in faces:
        if len(paths[0])<3:
            continue
        z=sum(v[2] for v in paths[0])/len(paths[0])
        if not .9<z<min(636,height*1.8+10):
            continue
        geom = cleaned(sh.Polygon([v[:2] for v in paths[0]],
                                  [[v[:2] for v in path] for path in paths[1:] if len(path)>=3]))
        if geom.area>2:
            groups[int(z/step)].append((z,geom))
    if not groups:
        return []
    pieces = []
    tolerance = (3.3,1.48,.73)[level]
    for group, items in groups.items():
        total=sum(g.area for _,g in items)
        if total<max(18,.01*p.area):
            continue
        z=sum(g.area*z for z,g in items)/total
        combined = sh.union_all([g for _,g in items],grid_size=.21)
        # Collapse light wells, hairline seams, and rooftop fixtures.
        combined = combined.buffer(tolerance*.83,quad_segs=1,join_style='mitre').buffer(
            -tolerance*.83,quad_segs=1,join_style='mitre').simplify(tolerance)
        for area in polygons(combined):
            if area.area < max(9,.007*p.area):
                continue
            if len(area.interiors):
                area = sh.Polygon(area.exterior,[h for h in area.interiors if sh.Polygon(h).area>60])
            pieces.append((z,list(rings(area))))
    if len(pieces) > (18,36,90)[level]:
        pieces.sort(key=lambda item: -sh.Polygon(item[1][0]).area)
        pieces = pieces[:(18,36,90)[level]]
    if sum(sh.Polygon(s[0]).area for _,s in pieces) < p.area*.56:
        return []
    return pieces
