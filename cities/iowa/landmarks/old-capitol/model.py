"""Old Capitol, Iowa City. Limestone Greek Revival hall with a gilded cupola.

+X is east, +Y is north. Roof, tower and stair levels come from the 2019 USGS
lidar survey. Zero is 212.8 m, the surveyed ground beside the building.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brass, circle, glass, rectangle, standing_seam,
                 warm, washed)
from details import flag, sash

PLACE = dict(name="Old Capitol", group="civic", order=1,
             at=[-91.53614152, 41.66130117], angle=0,
             view=[0, 0, 15, 19.05, 60, -52], detail=52, replace=[])

STONE = ashlar("d8c8aa")
PILASTER = ashlar("e0d2b8")
BASE = ashlar("c9b999")
TRIM = "e6d9c4"
SHADE = "d3c4ac"
CUPOLA = washed("e2d5c1")
CUPOLA_TRIM = washed("ecdfcb")
ROOF = standing_seam("959da4")
SEAM = "7f888f"
GRANITE = "bdb8ae"
GOLD = brass("f2b843")
GILT = brass("e6ab3b")
PANE = glass("566c7a")
ROOM = warm("5b6670")
SHUTTER = "b3a398"
DOOR = "b39c7c"
IRON = "3f4344"

HX, HY = 9.15, 18.3          # wall planes
EX, EY = 10.0, 19.0          # surveyed roof edge
RIDGE, PITCH = 18.25, .515   # main roof
PX, PY = 13.5, 6.85          # surveyed portico roof edge
P_RIDGE, P_PITCH = 15.65, .33
BAYS = (-15.35, -11.3, -7.25, -2.95, 0, 2.95, 7.25, 11.3, 15.35)
# wall index, floor, bay. South, east, north, west.
OCCUPIED = {(1, 0, 1), (1, 1, 7), (1, 1, 4), (3, 0, 6), (3, 1, 2), (0, 0, 2), (2, 1, 0)}


def main_z(x):
    return RIDGE - PITCH*abs(x)


def porch_z(y):
    return P_RIDGE - P_PITCH*abs(y)


def gable(m, at, z, thick, edge, half, sign, axis):
    """Raking cornice at one roof end. `at(u, out)` gives plan coordinates."""
    for s in (-1, 1):
        a, b = at(0, edge), at(s*half, edge)
        p, q = z(0), z(half)
        face = [(*a, p-thick), (*b, q-thick), (*b, q), (*a, p)]
        if s*sign*axis < 0:
            face.reverse()
        m.quad(*face, TRIM)


def roofs(m):
    low = main_z(EX)
    for s in (-1, 1):
        ring = [(s*EX, -s*EY, low), (s*EX, s*EY, low), (0, s*EY, RIDGE), (0, -s*EY, RIDGE)]
        m.quad(*ring, ROOF)
        # Slab soffit past the wall, seen from the lawn.
        for e in (-1, 1):
            y0, y1 = sorted((e*(HY-.02), e*EY))
            m.quad((0, y0, RIDGE-.42), (0, y1, RIDGE-.42),
                   (s*EX, y1, low-.42), (s*EX, y0, low-.42), SHADE)
    for e in (-1, 1):
        gable(m, lambda u, out: (u, e*out), main_z, .42, EY, EX, e, 1)
        a, b, c = (-EX, e*(HY+.06), low-.4), (EX, e*(HY+.06), low-.4), (0, e*(HY+.06), RIDGE-.4)
        m.tri(*((a, b, c) if e < 0 else (b, a, c)), TRIM)
    # Cross gables die into the main slope along straight valleys.
    ridge_x = (RIDGE-P_RIDGE)/PITCH
    eave_x = (RIDGE-porch_z(PY))/PITCH
    for s in (-1, 1):
        for e in (-1, 1):
            quad = [(s*PX, e*PY, porch_z(PY)), (s*PX, 0, P_RIDGE),
                    (s*ridge_x, 0, P_RIDGE), (s*eave_x, e*PY, porch_z(PY))]
            if s*e < 0:
                quad.reverse()
            m.quad(*quad, ROOF)
            y = e*PY
            z = porch_z(PY)
            m.quad((s*12.86, 0, P_RIDGE-.36), (s*PX, 0, P_RIDGE-.36),
                   (s*PX, y, z-.36), (s*12.86, y, z-.36), SHADE)
        gable(m, lambda u, out: (s*out, u), porch_z, .36, PX, PY, s, -1)
        z = porch_z(PY)-.34
        a, b, c = (s*12.87, -PY, z), (s*12.87, PY, z), (s*12.87, 0, P_RIDGE-.34)
        m.tri(*((a, b, c) if s > 0 else (b, a, c)), TRIM)
    if m.detail:
        m.beam((0, -EY, RIDGE+.02), (0, EY, RIDGE+.02), .09, SEAM, 5)
        for s in (-1, 1):
            m.beam((s*ridge_x, 0, P_RIDGE+.02), (s*PX, 0, P_RIDGE+.02), .07, SEAM, 5)
    for x in (-6.15, 6.15):
        for y in (-17.8, 17.8):
            m.box(x, y, 14.4, 1.75, 1.2, 3.55, BASE, bottom=False)
            m.box(x, y, 17.95, 2.02, 1.46, .3, TRIM)


def hall(m):
    m.box(0, 0, -1.7, 2*HX, 2*HY, 14.4, STONE, top=False, bottom=False)
    m.box(0, 0, -1.7, 2*HX+.3, 2*HY+.3, 3.72, BASE, bottom=False)
    m.box(0, 0, 2.02, 2*HX+.44, 2*HY+.44, .24, PILASTER)
    m.box(0, 0, 11.22, 2*HX+.36, 2*HY+.36, 1.28, STONE)
    m.box(0, 0, 11.86, 2*HX+.56, 2*HY+.56, .16, TRIM)
    m.box(0, 0, 12.5, 2*EX-.24, 2*EY-.24, .58, TRIM)
    for i, w in enumerate(m.walls(rectangle(0, 0, 2*HX, 2*HY))):
        mid = w.length/2
        front = i % 2 == 1
        bays = BAYS if front else (-5.35, 0, 5.35)
        # Pilasters mark the two fronts. The gable ends only have corners.
        posts = [(-17.62, 1.36), (17.62, 1.36)] if front else [(-8.47, 1.36), (8.47, 1.36)]
        if front:
            posts += [(s*p, 1.02) for s in (-1, 1) for p in (13.33, 9.27, 5.25)]
        for s, width in posts:
            w.box(mid+s, 2.26, width, .4, 8.6, PILASTER, .02, top=False)
            w.box(mid+s, 10.82, width+.26, .62, .4, TRIM, .02)
        for floor, (z, h) in enumerate(((3.05, 2.75), (7.72, 2.6))):
            for j, b in enumerate(bays):
                if front and floor == 0 and j == 4:
                    w.panel(mid, 2.3, 2.0, 3.72, TRIM, .06)
                    w.panel(mid, 2.32, 1.56, 3.2, DOOR, .1)
                    if m.detail:
                        w.panel(mid, 2.32, .05, 3.2, IRON, .12)
                        w.box(mid, 6.02, 2.4, .4, .22, TRIM)
                    continue
                fill = ROOM if (i, floor, j) in OCCUPIED else PANE
                sash(w, mid+b, z, 1.24, h, fill, TRIM, arched=False)
                if m.detail:
                    for k in (-1, 1):
                        w.panel(mid+b+k*.31, z+.18, .035, h-.3, TRIM, .148)
        for j, b in enumerate(bays):
            if front and abs(b) < 5:
                continue
            if not front and j == 1:
                w.panel(mid, -.6, 1.9, 2.42, TRIM, .19)
                w.panel(mid, -.6, 1.5, 2.2, DOOR, .22)
                continue
            w.panel(mid+b, .5, 1.36, 1.16, TRIM, .18)
            w.panel(mid+b, .6, 1.16, .96, PANE, .21)
            if m.detail:
                w.panel(mid+b, .6, .05, .96, TRIM, .235)
        if front and m.detail:
            for s in (-1, 1):
                p = w.xy(mid+s*16.75, .36)
                m.beam((*p, .1), (*p, 12.5), .075, IRON, 5)


def fluted(m, x, y, z, top):
    """Greek Doric shaft, with no base, below an echinus and square abacus."""
    h = top-z
    if m.detail:
        n = 32
        def ring(r):
            return [(x+r*(1 if i % 2 else .925)*cos(tau*i/n), y+r*(1 if i % 2 else .925)*sin(tau*i/n))
                    for i in range(n)]
        m.sides(ring(.66), z, ring(.52), top-.62, TRIM)
        m.column(x, y, top-.62, .5, .3, TRIM, 16, .76, cap=False)
    else:
        m.column(x, y, z, .65, h-.32, TRIM, 8, .53, cap=False)
    m.box(x, y, top-.32, 1.6, 1.6, .32, TRIM, top=False)


def portico(m, s):
    floor, ground, end = (2.38, .12, 16.35) if s > 0 else (2.26, -.84, 17.55)
    first = 12.45 if s > 0 else 12.15
    m.box(s*(HX+first)/2, 0, -1.7, first-HX, 12.6, floor+1.7, GRANITE, bottom=False)
    for e in (-1, 1):
        m.box(s*(first+16.2)/2, e*5.38, -1.7, 16.2-first, 1.84, floor+1.7, BASE, bottom=False)
        m.box(s*(first+16.2)/2+s*.02, e*5.38, floor, 16.2-first, 1.96, .06, GRANITE)
    # Shared step edges. The far model keeps a third of the treads.
    # The map drops vertices within 10 cm of zero to the terrain, so tread
    # levels skip that band.
    n = (14 if s > 0 else 13) if m.detail else 5
    run, rise = (end-first)/n, (floor-ground)/n
    for i in range(n):
        x0, x1 = first+i*run, first+(i+1)*run
        z0, z1 = floor-i*rise, floor-(i+1)*rise
        half = 4.46
        riser = [(s*x0, -half, z1), (s*x0, half, z1), (s*x0, half, z0), (s*x0, -half, z0)]
        tread = [(s*x0, -half, z1), (s*x1, -half, z1), (s*x1, half, z1), (s*x0, half, z1)]
        if s < 0:
            riser.reverse()
            tread.reverse()
        m.quad(*riser, "a9a398")
        if z1 < -.5:
            break  # Lower treads would lie level with the map's lawn.
        m.quad(*tread, "cbc6bc")
        if x1 > 16.2:
            # The lowest treads run past the cheek walls and show their ends.
            for e in (-1, 1):
                side = [(s*x0, e*half, -1.7), (s*x1, e*half, -1.7), (s*x1, e*half, z1), (s*x0, e*half, z1)]
                if s*e > 0:
                    side.reverse()
                m.quad(*side, "a9a398")
    for y in (-5.62, -1.9, 1.9, 5.62):
        fluted(m, s*11.95, y, floor, 11.22)
    m.box(s*(HX+12.72)/2, 0, 11.22, 12.72-HX, 12.86, 1.46, TRIM)
    m.box(s*(HX+12.8)/2, 0, 11.8, 12.8-HX, 13.02, .14, SHADE)
    m.box(s*(HX+13.38)/2, 0, 12.68, 13.38-HX, 13.46, .4, TRIM)
    m.light(s*10.6, 0, 9.4, 8, "ffc47d")
    if m.detail:
        for y in (-1.45, 1.45):
            path = [(s*(first+.1), y, floor+.92), (s*(end-.2), y, ground+1.02)]
            m.rail(path, .035, IRON, 4)
            for t in (0, .5, 1):
                x = first+.1+(end-first-.3)*t
                z = floor+.92+(ground+1.02-floor-.92)*t
                m.beam((s*x, y, z-.95), (s*x, y, z), .035, IRON, 4)


def cupola(m):
    # Lower square base and balustraded deck.
    m.box(0, 0, 13.7, 8.9, 8.9, 5.3, CUPOLA, top=False, bottom=False)
    m.box(0, 0, 19.0, 9.7, 9.7, .35, CUPOLA_TRIM)
    m.box(0, 0, 19.35, 8.76, 8.76, .51, CUPOLA_TRIM, bottom=False)
    n = 15 if m.detail else 5
    size = .17 if m.detail else .3
    for w in m.walls(rectangle(0, 0, 8.3, 8.3)):
        w.box(4.15, 20.72, 8.0, .34, .22, CUPOLA_TRIM)
        w.box(0, 19.86, .46, .46, 1.14, CUPOLA_TRIM)
        for i in range(n):
            s = .5+7.3*(i+.5)/n
            m.box(*w.xy(s), 19.86, size, size, .86, CUPOLA_TRIM, top=False, bottom=False)
    # Louvred belfry stage.
    m.box(0, 0, 19.86, 6.7, 6.7, 4.0, CUPOLA, top=False, bottom=False)
    m.box(0, 0, 23.72, 6.94, 6.94, .5, CUPOLA_TRIM)
    m.box(0, 0, 24.22, 7.56, 7.56, .4, CUPOLA_TRIM)
    for w in m.walls(rectangle(0, 0, 6.7, 6.7)):
        for s in (.42, 6.28):
            w.box(s, 19.86, .7, .2, 3.86, CUPOLA_TRIM, .02, top=False)
        w.panel(3.35, 21.0, 1.96, 2.46, CUPOLA_TRIM, .05)
        for s in (-.45, .45):
            w.panel(3.35+s, 21.1, .82, 2.26, SHUTTER, .08)
            if m.detail:
                for k in range(8):
                    w.panel(3.35+s, 21.22+k*.27, .7, .08, "94867d", .1)
    # Octagonal lantern: a pair of attached columns on each face.
    def octagon(r):
        return circle(0, 0, r/cos(pi/8), 8, pi/8)
    m.prism(octagon(3.02), 24.62, 25.12, CUPOLA_TRIM)
    m.prism(octagon(2.36), 25.12, 28.6, CUPOLA, cap=False)
    m.prism(octagon(2.98), 28.5, 29.22, CUPOLA_TRIM, bottom=True)
    m.prism(octagon(3.36), 29.22, 29.65, CUPOLA_TRIM, bottom=True)
    for w in m.walls(octagon(2.36)):
        mid = w.length/2
        w.panel(mid, 25.5, .98, 2.72, CUPOLA_TRIM, .05)
        w.panel(mid, 25.62, .78, 2.5, PANE, .08)
        if m.detail:
            w.panel(mid, 25.62, .05, 2.5, CUPOLA_TRIM, .1)
            for k in range(1, 4):
                w.panel(mid, 25.62+k*.625, .78, .05, CUPOLA_TRIM, .105)
        for s in (-1, 1):
            x, y = w.xy(mid+s*.8, .33)
            if m.detail:
                m.column(x, y, 25.12, .27, .16, CUPOLA_TRIM, 8)
                m.column(x, y, 25.28, .19, 2.78, CUPOLA_TRIM, 8, .165, cap=False)
                m.column(x, y, 28.06, .17, .44, CUPOLA_TRIM, 8, .3, cap=False)
            else:
                m.column(x, y, 25.12, .21, 3.4, CUPOLA_TRIM, 4, cap=False, phase=pi/4)
    # Gilded dome, measured rise 2.9 m, then the flagstaff.
    m.column(0, 0, 29.65, 2.72, .24, CUPOLA_TRIM, 32 if m.detail else 16)
    n, steps = (32, 9) if m.detail else (16, 5)
    m.dome(0, 0, 29.88, 2.6, 2.9, GOLD, n, steps)
    if m.detail:
        for i in range(16):
            a = tau*i/16
            m.rail([(2.62*cos(t)*cos(a), 2.62*cos(t)*sin(a), 29.88+2.92*sin(t))
                    for t in (pi*k/14 for k in range(7))], .042, GILT, 3)
    m.column(0, 0, 32.68, .3, .24, GILT, 10, .16)
    flag(m, 0, 0, 32.8, 7.4, .86)
    # Floodlights on the tower deck warm the drum and belfry.
    for x, y in ((3.9, 0), (-3.9, 0), (0, 3.9), (0, -3.9)):
        m.light(x, y, 21.4, 4.2, "e6c79a")


def build(m):
    hall(m)
    roofs(m)
    for s in (-1, 1):
        portico(m, s)
    # Two small lights in the west side of the tower base, just over the roof.
    for y in (-2.9, 2.9):
        m.quad((-4.49, y+.5, 16.75), (-4.49, y-.5, 16.75), (-4.49, y-.5, 17.55), (-4.49, y+.5, 17.55), PANE)
    cupola(m)
