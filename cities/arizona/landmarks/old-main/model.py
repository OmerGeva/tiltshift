"""Old Main, University of Arizona, Tucson. Original geometry from USGS lidar.

A cross-shaped brick block on a half-sunken stone storey, wrapped by a two-level
porch. x is east, y is north, z=0 is survey ground at the anchor (742.9 m).
Outline and roof levels are measured. Openings, posts and trim are interpreted.
"""
from math import cos, pi, sin

import mapbox_earcut as earcut
import numpy as np
from art import (ashlar, brick, glass, metal, rectangle, shingle,
                 standing_seam, warm)

PLACE = dict(name="Old Main", at=[-110.9534333, 32.2318728], angle=0, group="attraction",
             view=[-2, -1, 4, 18.95, 57, 58], detail=38, replace=[], anchor=[0, 0, 17])

BRICK = brick("a2614a")
PIER = brick("9c5a46")
STONE = ashlar("9c8c7c")
TRIM = "eee9df"
SEAM = standing_seam("b06a59")
MANSARD = shingle("aa6656")
SCALES = shingle("b67262")
CREST = metal("8a5147")
MEMBRANE = "ece9e2"
PANE = glass("3b454b")
LAMP = warm("80705c")
SHADE = "3a2c28"
CONCRETE = "cfc7ba"

# Half extents: main block x and y, wing x and y.
EAVE = (19.8, 18.1, 9.75, 33.6)
HIP = (16.3, 14.5, 6.4, 29.6)
WALL = (15.85, 14.05, 5.95, 29.1)
DECK = 2.92
PORCH = 6.55
CORNICE = 8.8
ROOF = 11.2


def cross(size, d=0, bay=0):
    """Counterclockwise plan. `bay` pushes the middle of each short end outward."""
    a, b, c, e = (v-d for v in size)
    if not bay:
        return [(c, -e), (c, -b), (a, -b), (a, b), (c, b), (c, e),
                (-c, e), (-c, b), (-a, b), (-a, -b), (-c, -b), (-c, -e)]
    k = 6-d
    return [(c, -e), (c, -b), (a, -b), (a, b), (c, b), (c, e),
            (k, e), (k, e+bay), (-k, e+bay), (-k, e),
            (-c, e), (-c, b), (-a, b), (-a, -b), (-c, -b), (-c, -e),
            (-k, -e), (-k, -e-bay), (k, -e-bay), (k, -e)]


def occupied(k):
    return k*29 % 47 in (3, 11, 19, 28, 36)


def arch_outline(s, z, w, h, n):
    r = w/2
    return [(s-r, z), (s+r, z)]+[(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]


def portal(m, face, s, z, w, h, z0, z1, deep):
    """A brick face with a real arched opening, its reveal, and a set-back door."""
    hole = arch_outline(s, z, w, h, 10)
    ring = [(0, z0), (face.length, z0), (face.length, z1), (0, z1)]
    pts = np.array(ring+hole[::-1], dtype=np.float64)
    for tri in earcut.triangulate_float64(pts, np.array([4, len(pts)], dtype=np.uint32)).reshape(-1, 3):
        m.tri(*[face.pt(*pts[i]) for i in tri], BRICK)
    for (a, p), (b, q) in zip(hole, hole[1:]+hole[:1]):
        m.quad(face.pt(b, q), face.pt(a, p), face.pt(a, p, -deep), face.pt(b, q, -deep),
               CONCRETE if p == q == z else "8d4a37")
    face.arch(s, z, w, h, SHADE, -deep+.02, 10)
    for side in (-1, 1):
        face.panel(s+side*.43, z+.1, .76, 2.35, glass("4a5a60"), -deep+.08)
    face.panel(s, z+2.55, 1.75, .13, TRIM, -deep+.09)
    # A shallow brick hood follows the curve.
    r = w/2
    for i in range(10):
        a, b = pi*i/10, pi*(i+1)/10
        c = z+h-r
        m.quad(*[face.pt(s+q*cos(t), c+q*sin(t), .06)
                 for q, t in ((r, a), (r+.32, a), (r+.32, b), (r, b))], "8d4a37")


def dormer(m, x, y, dx, dy, z, w, h, deep):
    """Round-headed louvered vent. (dx, dy) faces out and the hood runs back into the roof."""
    face = m.wall((x+dy*w/2, y-dx*w/2), (x-dy*w/2, y+dx*w/2))
    # wall() faces right of its direction of travel
    if face.sn*dx-face.cs*dy < 0:
        face = m.wall(face.b, face.a)
    n = 6 if m.detail else 3
    ring = arch_outline(w/2, z, w, h, n)
    path = [ring[1]]+ring[2:]+[ring[0]]
    for (a, p), (b, q) in zip(path, path[1:]):
        if (a, p) != (b, q):
            m.quad(face.pt(a, p), face.pt(a, p, -deep), face.pt(b, q, -deep), face.pt(b, q), CREST)
    face.arch(w/2, z, w, h, TRIM, 0, n)
    if m.detail:
        for side in (-1, 1):
            face.arch(w/2+side*w*.2, z+.14, w*.31, h-.36, "bfb8ac", .03, 4)


def windows(m):
    """Tall sash openings. Occupied rooms are identical in both levels."""
    count = 0

    def opening(face, s, z, w, h):
        nonlocal count
        count += 1
        if m.detail:
            face.panel(s, z-.09, w+.22, h+.2, TRIM, .04)
            face.panel(s, z+h+.11, w+.5, .24, "b9a48f", .05)
        face.panel(s, z, w, h, LAMP if occupied(count) else PANE, .075)
        if m.detail:
            face.panel(s, z+h*.5-.035, w, .07, TRIM, .1)

    a, b, c, e = WALL
    def both(face, places, pair):
        for s in places:
            for off in ((-.72, .72) if pair else (0,)):
                opening(face, s+off, DECK+.5, .98, 2.35)
                opening(face, s+off, .72, .98, 1.5)
    for k in (1, -1):
        for v in (1, -1):
            # Long fronts beside each main tower.
            y0, y1 = (3.05, b) if v > 0 else (-b, -3.05)
            face = m.wall((a, y0), (a, y1)) if k > 0 else m.wall((-a, y1), (-a, y0))
            both(face, [face.length*(i+.5)/3 for i in range(3)], True)
            # Return walls: an opening on either side of the chimney breast.
            x0, x1 = (c, a) if k > 0 else (-a, -c)
            face = m.wall((x1, b), (x0, b)) if v > 0 else m.wall((x0, -b), (x1, -b))
            both(face, [2.0, face.length-2.0], False)
            # Wing flanks.
            y0, y1 = (b, e) if v > 0 else (-e, -b)
            face = m.wall((c, y0), (c, y1)) if k > 0 else m.wall((-c, y1), (-c, y0))
            both(face, [face.length*(i+.55)/3.1 for i in range(3)], True)
            # Short ends beside the smaller towers.
            x0, x1 = (2.3, c) if k > 0 else (-c, -2.3)
            face = m.wall((x1, e), (x0, e)) if v > 0 else m.wall((x0, -e), (x1, -e))
            both(face, [face.length/2], False)


def spans():
    """Porch edge as straight runs, broken where the two entry towers stand."""
    ring = cross(EAVE, .3, 1.0)
    for p, q in zip(ring, ring[1:]+ring[:1]):
        if p[0] == q[0] and abs(p[0]) > 19:
            s = 1 if q[1] > p[1] else -1
            yield p, (p[0], -s*3.15)
            yield (p[0], s*3.15), q
        else:
            yield p, q


def porch(m):
    outer, inner = cross(EAVE), cross(WALL)
    for (a, b), (c, d) in zip(zip(outer, outer[1:]+outer[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, PORCH), (*b, PORCH), (*d, 7.8), (*c, 7.8), SEAM)
    m.prism(outer, PORCH-.3, PORCH, TRIM, cap=False)
    # The middle of each end steps out about a metre under its own roof plane.
    x, y, wall = 6, EAVE[3], WALL[3]
    for s in (1, -1):
        p = [(s*x, s*(y+1)), (-s*x, s*(y+1)), (-s*x, s*wall), (s*x, s*wall)]
        m.quad((*p[0], PORCH), (*p[1], PORCH), (*p[2], 7.86), (*p[3], 7.86), SEAM)
        for i, j in ((3, 0), (1, 2)):
            zi, zj = (7.86, PORCH) if i == 3 else (PORCH, 7.86)
            m.quad((*p[i], zi-.3), (*p[j], zj-.3), (*p[j], zj), (*p[i], zi), TRIM)
        m.quad((*p[0], PORCH-.3), (*p[1], PORCH-.3), (*p[1], PORCH), (*p[0], PORCH), TRIM)
    # Deck and the stone kerb that holds back the garden from the sunken walk.
    deck = cross(EAVE, .1, 1.0)
    m.sides(deck, DECK-.32, deck, DECK, TRIM)
    m.cap(deck, DECK, "b39b85", [inner[::-1]])
    kerb = cross(EAVE, -.05, 1.0)
    m.sides(kerb, -1.1, kerb, .28, STONE)
    back = cross(EAVE, .3, 1.0)
    m.cap(kerb, .28, "b3a593", [back[::-1]])
    m.cap(back, .24, "766b62", [inner[::-1]])

    seen = set()
    for a, b in spans():
        face = m.wall(a, b)
        n = max(1, round(face.length/3.65))
        for i in range(n+1):
            x, y = face.xy(face.length*i/n)
            key = round(x, 1), round(y, 1)
            if key in seen:
                continue
            seen.add(key)
            m.box(x, y, .24, .58, .58, DECK-.56, PIER, top=False, bottom=False)
            m.box(x, y, DECK, .19, .19, PORCH-.3-DECK, TRIM, top=False, bottom=False)
            if m.detail:
                m.box(x, y, PORCH-.62, .36, .36, .17, TRIM, bottom=False)
        if face.length < 1.2:
            n = 1
        for h in ((1.0, .5) if m.detail else (1.0,)):
            face.box(face.length/2, DECK+h, face.length, .09, .1, TRIM)
        if m.detail:
            for i in range(n):
                face.box(face.length*(i+.5)/n, DECK, .1, .08, 1.0, TRIM)


def mansard(m):
    profile = [(0, 8.8), (.65, 9.03), (1.3, 9.4), (1.62, 9.66), (1.55, 9.84),
               (2.1, 10.32), (2.6, 10.82), (3.02, ROOF)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 4, 7)]
    for (d, z), (f, h) in zip(profile, profile[1:]):
        m.sides(cross(HIP, d), z, cross(HIP, f), h, CREST if f < d else MANSARD)
    m.sides(cross(HIP), CORNICE-.26, cross(HIP), CORNICE, TRIM)
    top = cross(HIP, 3.02)
    # The membrane over the middle falls gently from a low central peak.
    base = rectangle(0, 0, 25.6, 21)
    m.cap(top, ROOF, MEMBRANE, [base[::-1]])
    for p, q in zip(base, base[1:]+base[:1]):
        m.tri((*p, ROOF), (*q, ROOF), (0, 0, 12.05), MEMBRANE)
    if m.detail:
        for a, b in zip(top, top[1:]+top[:1]):
            m.wall(a, b).box(m.wall(a, b).length/2, ROOF-.05, m.wall(a, b).length, .2, .16, CREST)
        # Paired brackets below the cornice.
        for face in m.walls(cross(WALL)):
            n = max(2, round(face.length/1.9))
            for i in range(n):
                face.box(face.length*(i+.5)/n, CORNICE-.62, .15, .34, .38, TRIM, .17)
    # Skylights and hoods on the membrane.
    for y in (6.75, -6.6):
        m.box(.2, y, 11.4, 1.3, 2, .86, "d5d3cd", bottom=False, top=glass("70858f"))
    if m.detail:
        for x, y, w, h in ((-5.1, 2, 1.1, 1.0), (-5, -5.9, .55, .6), (-7, -6.2, .5, .5),
                           (7.2, -6.2, .5, .5), (-7, 6.2, .5, .4), (10.3, -1.1, .6, .5),
                           (0, 16.9, .6, .45), (-.3, 19.9, .6, .4), (.7, -15.9, .55, .6),
                           (.4, -21.9, .7, 1.5)):
            m.box(x, y, 11.2, w, w, h+(.55 if abs(y) < 9 else .1), metal("c9c8c3"), bottom=False)

    for s in (1, -1):
        for y in (7.52, -7.52):
            dormer(m, s*15.35, y, s, 0, 9.3, .95, 1.55, 1.9)
        for y in (21.2, -21):
            dormer(m, s*5.45, y, s, 0, 9.3, .95, 1.55, 1.9)


def chimneys(m):
    for x, y in ((-5.15, 25.5), (5.6, 19.55), (-8.8, 13.6), (9.15, 13.7),
                 (-8.7, -13.75), (9.2, -13.65), (5.75, -19.6), (-5.15, -25.5)):
        m.box(x, y, 8.6, .74, .74, 2.8, PIER, top=False, bottom=False)
        m.box(x, y, 11.4, .96, .96, .62, BRICK, bottom=False)
        m.box(x, y, 12.02, .74, .74, .23, PIER, top=SHADE, bottom=False)
        if m.detail:
            m.box(x, y, 9.75, .88, .88, .16, BRICK, bottom=False)
            for f in m.walls(rectangle(x, y, .74, .74)):
                for o in (-.16, .16):
                    f.panel(.37+o, 10.55, .17, .5, SHADE, .02)


def tower(m, x, y, w, d, eave, peak, ridge, entry=None):
    """Brick tower, white cornice, fish-scale roof. The entry wall gets the portal."""
    ring = rectangle(x, y, w, d)
    foot = 2.6 if entry is None else -1.1
    top = eave-.05
    for i, face in enumerate(m.walls(ring)):
        opened = entry == i
        if opened and m.detail:
            portal(m, face, face.length/2, DECK, 2.35, 4.15, 2.2, top, 1.5)
        else:
            m.quad(face.pt(0, 2.2), face.pt(face.length, 2.2), face.pt(face.length, top), face.pt(0, top), BRICK)
            if opened:
                face.arch(face.length/2, DECK, 2.35, 4.15, SHADE, .05, 6)
        if foot < 0:
            m.quad(face.pt(0, foot), face.pt(face.length, foot), face.pt(face.length, 2.2), face.pt(0, 2.2), STONE)
        if opened:
            for off in (-.68, .68):
                if m.detail:
                    face.arch(face.length/2+off, 8.15, 1.12, 1.86, "8d4a37", .04, 6)
                face.arch(face.length/2+off, 8.25, .86, 1.62, "d8d1c4", .07, 6 if m.detail else 3)
                if m.detail:
                    for k in range(5):
                        face.panel(face.length/2+off, 8.4+k*.22, .66, .07, "8f897f", .1)
        if m.detail:
            n = max(3, round(face.length/1.2))
            for k in range(n):
                face.box(face.length*(k+.5)/n, top-.58, .16, .36, .36, TRIM, .16)
    lip = rectangle(x, y, w+.95, d+.95)
    m.sides(lip, eave-.24, lip, eave, TRIM)
    # Hipped roof. A very short ridge follows the longer side.
    r = [(x-ridge, y), (x+ridge, y)]
    a, b, c, e = lip
    m.quad((*a, eave), (*b, eave), (*r[1], peak), (*r[0], peak), SCALES)
    m.quad((*c, eave), (*e, eave), (*r[0], peak), (*r[1], peak), SCALES)
    m.tri((*b, eave), (*c, eave), (*r[1], peak), SCALES)
    m.tri((*e, eave), (*a, eave), (*r[0], peak), SCALES)
    if m.detail:
        for p, q in ((a, r[0]), (e, r[0]), (b, r[1]), (c, r[1])):
            m.beam((*p, eave+.02), (*q, peak+.02), .055, CREST, 4)
        m.column(x, y, peak-.05, .09, .75, CREST, 6, .015)


def steps(m, s, x0, x1, half, z0, tint):
    """A straight flight from x0 at the landing down to x1. `s` is the outward side."""
    n = 16 if m.detail else 5
    rise, run = (DECK-z0)/n, (x1-x0)/n
    flank = [(19.9, -1.1), (x1, -1.1), (x1, z0), (x0, DECK), (19.9, DECK)]
    for y in (-half, half):
        p = [(s*u, y, z) for u, z in (flank if (y < 0) == (s > 0) else flank[::-1])]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], tint)
    def tread(u, v, z):
        r = [(s*u, -half), (s*v, -half), (s*v, half), (s*u, half)]
        m.quad(*[(*p, z) for p in (r if s > 0 else r[::-1])], CONCRETE)
    tread(19.9, x0, DECK)
    for i in range(n):
        u, z = x0+run*i, DECK-rise*(i+1)
        r = [(s*u, -s*half, z), (s*u, s*half, z), (s*u, s*half, z+rise), (s*u, -s*half, z+rise)]
        m.quad(*r, "aaa297")
        if i < n-1:
            tread(u, u+run, z)


def rail(m, s, x0, x1, half, z0, tint):
    for y in (-half, half):
        line = [(20.1, DECK), (x0, DECK), (x1, z0)]
        for h in ((1.0, .22) if m.detail else (1.0,)):
            m.rail([(s*u, y, z+h) for u, z in line], .055, tint, 4)
        if m.detail:
            for k in range(15):
                u = x0+(x1-x0)*k/14
                z = DECK+(z0-DECK)*k/14
                m.beam((s*u, y, z), (s*u, y, z+1), .06 if k % 7 == 0 else .025, tint, 4 if k % 7 == 0 else 3)


def build(m):
    walls = cross(WALL)
    m.sides(walls, -1.1, walls, DECK-.2, STONE)
    m.sides(walls, DECK-.2, walls, CORNICE, BRICK)
    windows(m)
    porch(m)
    mansard(m)
    chimneys(m)

    tower(m, -16.2, 0, 7.6, 5.2, 11.3, 15.05, .75, entry=3)
    tower(m, 16.2, 0, 7.6, 5.2, 11.3, 15.05, .75, entry=1)
    tower(m, .1, 28.45, 4.45, 4.35, 11.25, 14.35, .1)
    tower(m, .1, -28.5, 4.45, 4.35, 11.25, 14.35, .1)
    for s in (1, -1):
        dormer(m, s*19.45, 0, s, 0, 11.7, .95, 1.5, 1.9)
        for v in (1, -1):
            dormer(m, s*16.2, v*2.4, 0, v, 11.75, .95, 1.45, 1.7)
        y = 28.45 if s > 0 else -28.5
        dormer(m, .1, y+s*1.95, 0, s, 11.75, .9, 1.45, 1.6)
        for u in (1, -1):
            dormer(m, .1+u*2.0, y, u, 0, 11.75, .9, 1.45, 1.6)

    # Doors from the porch into every tower.
    for s in (1, -1):
        for v in (1, -1):
            face = m.wall((s*16.4+v*3.5, v*2.6), (s*16.4-v*3.5, v*2.6))
            face.arch(3.5-1.9*s*v, DECK, 1.5, 2.95, SHADE, .06, 8 if m.detail else 4)
        y = 30.63 if s > 0 else -30.68
        face = m.wall((.1+s*2, y), (.1-s*2, y))
        face.arch(2, DECK, 1.7, 3.0, SHADE, .06, 8 if m.detail else 4)

    # West flight: open metal rails. East flight: solid pale flanks and coping.
    steps(m, -1, 21.6, 27.1, 1.65, -.3, "a59d92")
    rail(m, -1, 21.6, 27.1, 1.62, -.3, "46423f")
    steps(m, 1, 22.7, 27.2, 2.05, .15, "d9d0c2")
    for v in (1, -1):
        y0, y1 = sorted((v*2.05, v*2.35))
        path = [(20, DECK), (22.7, DECK), (27.2, .15)]
        for (u, z), (w, q) in zip(path, path[1:]):
            m.quad((u, y0, z+.8), (w, y0, q+.8), (w, y1, q+.8), (u, y1, z+.8), TRIM)
            m.quad((u, y0, -1), (w, y0, -1), (w, y0, q+.8), (u, y0, z+.8), "ddd4c6")
            m.quad((w, y1, -1), (u, y1, -1), (u, y1, z+.8), (w, y1, q+.8), "ddd4c6")
        m.box(27.4, v*2.2, -.8, .5, .5, 2.0, "ddd4c6", top=TRIM, bottom=False)
    # Service stair down from the north porch.
    if m.detail:
        for i in range(10):
            m.box(6.55+i*.3, 34.15, DECK-.29*(i+1)-.09, .32, .95, .09, TRIM)
        for y in (33.68, 34.62):
            m.beam((6.3, y, DECK+.95), (9.5, y, .95), .04, TRIM, 4)
            m.beam((6.3, y, DECK-.1), (9.5, y, .05), .07, TRIM, 4)

    # Entry lanterns, and low porch pools that stay clear of the roof above.
    for s in (1, -1):
        m.light(s*21.4, 0, 5.0, 5, "ffbd7c", True)
        for x, y in ((17.8, 9.5), (17.8, -9.5), (7.8, 23), (7.8, -23)):
            m.light(s*x, y, 3.5, 2.9, "ffbd7c")
