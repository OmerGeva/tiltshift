"""Clifford Pier, Collyer Quay. A stepped street front, a long gabled hall and
open arcades over the water. Street on -Y, Marina Bay on +Y."""
from math import cos, pi, sin
from art import (ashlar, edges, glass, lit, metal, pavers,
                 standing_seam, warm)
import mapbox_earcut as earcut
import numpy as np

PLACE = dict(name="Clifford Pier", at=[103.8535727, 1.2839151], angle=-92.7,
             group="attraction", view=[0, -2, 5, 19.12, 60, 128], detail=60,
             replace=[[(-16.7, -31), (16.7, -31), (16.7, 31), (-16.7, 31)]],
             lot=dict(ground=[-17.7, -37.4, 17.7, 32], surface="plaza"))

# Published plan is 204 by 110 ft. The hall trusses span 60 ft.
WEST, EAST, HALF, HALL = -31.09, 31.09, 16.76, 9.15
BACK, SHOP = -21.6, -14.6          # rear of the headhouse, rear of the side pavilions
GABLE = 27.2                       # the seaward gable. Flat porch beyond.
BAYS = 9
STEP = (EAST - .7 - SHOP) / BAYS
SIDE = 15.25                       # arcade line, under the overhanging roof

GRANO = ashlar("a3a5a0")
GRANO_LIGHT = ashlar("b7b8b1")
GROOVE = "747873"
CREAM = "ece4d2"
TRIM = "f7f0df"
ROOF = standing_seam("7a4a3e")
FLAT = "c9c3b5"
DARK = glass("33434b")
BLUE = glass("4c93a8")
RED = "a62b25"
LAMP = warm("ffcb86")
ROOM = warm("e8b36c")
IRON = metal("4b5150")
WHITE = metal("e8e8e2")


def sheet(m, wall, ring, tint, out=0):
    """An upright polygon in wall coordinates, facing outward."""
    if sum(a*d-c*b for (a, b), (c, d) in edges(ring)) < 0:
        ring = ring[::-1]
    index = earcut.triangulate_float64(np.array(ring, dtype=np.float64),
                                       np.array([len(ring)], dtype=np.uint32))
    for i, j, k in index.reshape(-1, 3):
        m.tri(*(wall.pt(*ring[t], out) for t in (i, j, k)), tint)


def bow(s, half, spring, rise, n):
    """Points of an arch from its right foot to its left."""
    return [(s+half*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]


def pierced(m, wall, top, s, half, spring, rise, depth, tint, n, reveal=None):
    """A wall with one arched opening down to the floor, and its soffit."""
    curve = bow(s, half, spring, rise, n)
    sheet(m, wall, [(0, 0), (s-half, 0), *curve[::-1], (s+half, 0),
                    (wall.length, 0), (wall.length, top), (0, top)], tint)
    path = [(s+half, 0), *curve, (s-half, 0)]
    if not spring:
        path = curve
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad(wall.pt(a, b), wall.pt(c, d), wall.pt(c, d, -depth), wall.pt(a, b, -depth), reveal or tint)


def headhouse(m):
    W, top = 10.7, 8.9
    front = m.wall((-W, WEST), (W, WEST))
    n = 18 if m.detail else 12
    pierced(m, front, top, W, 7.5, .5, 6.75, 1.9, GRANO, n, GRANO_LIGHT)
    # Recessed glazing. Blue fanlight above the canopy, doors below.
    sheet(m, front, [(W-7.5, 0), *bow(W, 7.5, .5, 6.75, n)[::-1], (W+7.5, 0)], DARK, -1.5)
    high = [(s, z) for s, z in bow(W, 7.5, .5, 6.75, 36) if z > 5.05]
    sheet(m, front, high, BLUE, -.55)
    for s in (-3.75, 1.25, 3.75):
        front.panel(W+s, .15, 2.1, 2.7, ROOM, -1.42)
    for i in range(17 if m.detail else 7):
        a = pi*(.27+.46*i/(16 if m.detail else 6))
        z0 = 5.05
        r = .55+.45*(i % 2) if m.detail else 1
        x1, z1 = 7.42*cos(a), .5+6.68*sin(a)
        x0 = x1*(.62 if r == 1 else .72)
        if z1 > z0:
            m.wire(front.pt(W+x0, z0, -.4), front.pt(W+x1, z1, -.4), .045, WHITE)
    if m.detail:
        for s in (-5, -2.5, 0, 2.5, 5):
            front.box(W+s, 0, .12, .12, 4.5, IRON, -1.4)
        front.box(W, 2.95, 14, .12, .14, IRON, -1.4)

    # Side porches with their own drive-through arches, seen on both flanks.
    for a, b in (((W, WEST), (W, BACK)), ((-W, BACK), (-W, WEST))):
        side = m.wall(a, b)
        s = 3.05 if a[0] > 0 else side.length-3.05
        pierced(m, side, top, s, 1.75, 2.3, 1.75, .8, GRANO, 8, GRANO_LIGHT)
        side.arch(s, 0, 3.5, 4.05, DARK, -.7, 8)
    m.wall((W, BACK), (-W, BACK)).panel(W, 0, 2*W, top, GRANO, 0)
    m.quad((-W, WEST, top), (W, WEST, top), (W, BACK, top), (-W, BACK, top), FLAT)

    # Three receding parapets give the ziggurat ends. All stay in the overview.
    for half, y, z, h in ((10.15, WEST+.55, 8.9, .75), (9.6, WEST+1.05, 9.65, .7)):
        m.box(0, (y+BACK)/2, z, 2*half, BACK-y, h, GRANO_LIGHT, bottom=False)
    y = WEST+1.55
    crown = [(-9.05, 10.35), (9.05, 10.35), (9.05, 11.35), (4.5, 11.72), (2.5, 11.8),
             (2.5, 12.0), (1.8, 12.0), (1.8, 12.25), (1.15, 12.25), (1.15, 12.55), (.6, 12.55), (.6, 12.9)]
    crown += [(-a, b) for a, b in crown[:1:-1]]
    ring = [(s+20, z) for s, z in crown]
    depth = 2.6
    sheet(m, m.wall((-20, y), (20, y)), ring, GRANO)
    sheet(m, m.wall((20, y+depth), (-20, y+depth)), [(40-s, z) for s, z in ring], GRANO)
    for (a, b), (c, d) in list(edges(crown))[1:]:
        m.quad((a, y, b), (a, y+depth, b), (c, y+depth, d), (c, y, d), GRANO_LIGHT)
    m.box(0, (y+depth+BACK)/2, 10.35, 18.1, BACK-y-depth, .55, GRANO, top=FLAT, bottom=False)

    # The fan of voussoirs climbs in steps to a blank central pylon.
    outer = [(6.75, 8.35), (5.65, 9.0), (4.5, 9.6), (3.35, 10.15), (2.2, 10.65), (1.05, 11.15)]
    steps = [(-9.3, 7.7)]+[(-a, b) for a, b in outer]+outer[::-1][1:]+[(9.3, 7.7)]
    base = lambda x: .5+6.75*max(0, 1-(x/7.5)**2)**.5
    for i, (hx, z) in enumerate(outer):
        inner = outer[i+1][0] if i < 5 else 0
        for sign in (-1, 1) if inner else (0,):
            u, v = (inner, hx) if inner else (-hx, hx)
            # Joints lean out from the opening like a sunburst.
            lo, hi = u*.86, v*.86
            if sign == -1:
                u, v, lo, hi = -v, -u, -hi, -lo
            out = .5 if not inner else .16+.05*i
            w = m.wall((-W, WEST-out), (W, WEST-out))
            foot = [(W+lo, base(lo)+.02), (W+hi, base(hi)+.02)]
            if not inner:
                foot.insert(1, (W, 7.27))
            sheet(m, w, foot+[(W+v, z), (W+u, z)], GRANO_LIGHT if i % 2 else GRANO)
            m.quad((u, WEST-out, z), (v, WEST-out, z), (v, WEST+1, z), (u, WEST+1, z), GRANO_LIGHT)
            for (p, q), flip in (((u, lo), 0), ((v, hi), 1)):
                pts = [(p, WEST+1, z), (q, WEST, base(q)), (q, WEST-out, base(q)), (p, WEST-out, z)]
                m.quad(*(pts[::-1] if flip else pts), GROOVE if m.detail else GRANO)
    if m.detail:
        # Blank plaque where the arms hang. No emblem or lettering.
        m.box(0, WEST-.58, 8.5, .95, .14, 1.55, TRIM)

    # Long rustication joints on street front and flanks.
    if m.detail:
        for z in (1.35, 2.55, 3.75):
            for s in (1.55, 2*W-1.55):
                front.panel(s, z, 2.5, .1, GROOVE, .03)
        for z in (6.35, 7.75):
            for s in (1.65, 2*W-1.65):
                front.panel(s, z, 3.1, .12, GROOVE, .03)
        for x in (-W-.03, W+.03):
            for z in (5.0, 6.35, 7.75):
                m.box(x, (WEST+BACK)/2, z, .06, BACK-WEST-.1, .1, GROOVE)

    # Suspended entrance canopy, fluted fascia, four tie rods.
    cy, cz, cw, cd = WEST-2.65, 4.45, 21.2, 5.3
    m.box(0, cy, cz, cw, cd, .5, metal("8b9693"), top="a4aba5")
    m.box(0, cy, cz+.5, cw+.24, cd+.24, .1, GRANO_LIGHT)
    for x in (-9.2, -7.4, 7.4, 9.2):
        m.beam((x, WEST-.1, 6.95), (x, WEST-4.4, cz+.6), .065, WHITE, 4)
        m.box(x, WEST-.12, 6.35, .42, .26, 1.0, TRIM)
    if m.detail:
        face = m.wall((-cw/2, cy-cd/2), (cw/2, cy-cd/2))
        face.row(42, cz+.08, .32, .1, "69736f", .2, .03)
        for x in (-8, -4, 0, 4, 8):
            m.box(x, cy, cz-.04, .9, .9, .05, LAMP)
    m.light(0, cy, .4, 9, "ffd096")

    # Central staff with its small finial, two finer staffs at the shoulders.
    m.column(0, y+.9, 12.9, .3, .45, WHITE, 8)
    m.column(0, y+.9, 13.35, .14, 6.2, WHITE, 6, .09)
    m.column(0, y+.9, 19.55, .2, .24, WHITE, 6)
    for x in (-8.75, 8.75):
        m.column(x, y+.6, 11.35, .07, 5.1, WHITE, 5, .05)
        m.box(x, y+.6, 16.45, .2, .2, .16, IRON)


def pavilions(m):
    """Lower blank wings behind the porch, with high slots."""
    y0 = BACK-3.4
    for sign in (-1, 1):
        a, b = (10.7, HALF) if sign > 0 else (-HALF, -10.7)
        x, w, y, d = (a+b)/2, b-a, (y0+SHOP)/2, SHOP-y0
        m.box(x, y, 0, w, d, 7.55, GRANO, top=FLAT)
        m.box(x-sign*.3, y, 7.55, w-.6, d-.7, .55, GRANO_LIGHT, bottom=False)
        wall = m.wall((HALF, y0), (HALF, SHOP)) if sign > 0 else m.wall((-HALF, SHOP), (-HALF, y0))
        wall.row(5, 6.15, .5, .5, DARK, 1.1)
        if m.detail:
            west = m.wall((a, y0), (b, y0))
            for z in (1.35, 2.55, 3.75, 4.95, 7.05):
                for f in (wall, west):
                    f.panel(f.length/2, z, f.length-.05, .1, GROOVE, .03)
            wall.panel(wall.length*.72, 0, 1.3, 2.4, IRON, .05)


def hall(m):
    eave, ridge, over = 7.7, 12.15, .85
    y0, y1 = BACK, GABLE
    X = HALL+over
    # Glazed walls behind the arcade, dim except for a few tables.
    for sign in (-1, 1):
        w = m.wall((HALL, y0), (HALL, y1)) if sign > 0 else m.wall((-HALL, y1), (-HALL, y0))
        first = SHOP-y0 if sign > 0 else y1-SHOP
        along = 1 if sign > 0 else -1
        w.panel(w.length/2, 0, w.length, 6.3, DARK, 0)
        w.panel(w.length/2, 6.2, w.length, eave-6.2, CREAM, .03)
        for i in range(BAYS):
            s = first+along*STEP*(i+.5)
            if not 0 < s < w.length:
                continue
            if (i*5+(sign > 0)*2) % 9 in (0, 1, 4, 6, 7):
                for k in ((-.95, .95) if (i+sign) % 3 else (.95,)):
                    w.panel(s+k, .55, 1.5, 2.35, ROOM, .05)
            w.panel(s, 6.95, 3.3, .5, DARK, .06)
            if m.detail:
                for k in (-1.9, 0, 1.9):
                    w.box(s+k, 0, .1, .1, 4.9, TRIM, .04)
                w.box(s, 3.15, STEP, .1, .14, TRIM, .04)
                for k in (-.82, 0, .82):
                    w.panel(s+k, 6.95, .1, .5, TRIM, .09)
    # Roof planes with real eaves and a dark ridge cap.
    drop = over*(ridge-eave)/HALL
    lo = eave+.12-drop
    top = ridge+.12
    a, b = y0, y1+.25
    m.quad((X, a, lo), (X, b, lo), (0, b, top), (0, a, top), ROOF)
    m.quad((-X, b, lo), (-X, a, lo), (0, a, top), (0, b, top), ROOF)
    for x in (-X, X):
        m.box(x, (a+b)/2, lo-.2, .16, b-a, .24, TRIM)
    m.quad((-X, a, lo-.2), (-HALL, a, lo-.2), (-HALL, b, lo-.2), (-X, b, lo-.2), CREAM)
    m.quad((HALL, a, lo-.2), (X, a, lo-.2), (X, b, lo-.2), (HALL, b, lo-.2), CREAM)
    m.box(0, (a+b)/2, top-.06, .5, b-a, .18, "65392f", bottom=False)

    # The street gable shows above the lower roof of the headhouse.
    sheet(m, m.wall((-HALL, y0), (HALL, y0)), [(0, eave), (2*HALL, eave), (HALL, ridge)], CREAM)

    # Seaward gable, copings, half-round fanlight and three glazed arches.
    w = m.wall((HALL, y1), (-HALL, y1))
    sheet(m, w, [(0, 0), (2*HALL, 0), (2*HALL, eave), (HALL, ridge), (0, eave)], CREAM, .06)
    for sign in (-1, 1):
        m.beam((sign*X, b, lo+.1), (0, b, top+.1), .2, TRIM, 4)
    n = 12 if m.detail else 8
    fan = bow(HALL, 4.6, 7.35, 1.85, n)
    sheet(m, w, fan, BLUE, .12)
    if m.detail:
        for (p, q), (r, s) in zip(fan, fan[1:]):
            m.beam(w.pt(p, q, .16), w.pt(r, s, .16), .09, TRIM, 4)
        for x in (-2.7, -.9, .9, 2.7):
            m.wire(w.pt(HALL+x, 7.35, .17), w.pt(HALL+x, 7.35+1.85*(1-(x/4.6)**2)**.5, .17), .06, TRIM)
    for i in range(3):
        w.arch(HALL+(i-1)*5.4, 0, 4.2, 5.2, DARK, .1, 6)
        if i != 1:
            w.panel(HALL+(i-1)*5.4+.5, .5, 1.5, 2.3, ROOM, .13)


def arcade(m):
    # One flat roof wraps three sides of the hall. The outer edge flares up.
    z, h = 6.3, .42
    for x in (-(HALL+HALF)/2, (HALL+HALF)/2):
        m.box(x, (SHOP+GABLE)/2, z, HALF-HALL, GABLE-SHOP, h, CREAM, top=FLAT)
    m.box(0, (GABLE+EAST)/2, z, 2*HALF, EAST-GABLE, h, CREAM, top=FLAT)
    for x in (-HALF+.07, HALF-.07):
        m.box(x, (SHOP+EAST)/2, z-.12, .14, EAST-SHOP, .7, TRIM)
    m.box(0, EAST-.07, z-.12, 2*HALF, .14, .7, TRIM)

    sea = EAST-.7
    south = m.wall((SIDE, SHOP), (SIDE, sea))
    north = m.wall((-SIDE, sea), (-SIDE, SHOP))
    east = m.wall((SIDE, sea), (-SIDE, sea))
    for wall, count in ((south, BAYS), (north, BAYS), (east, 6)):
        step = wall.length/count
        n = 10 if m.detail else 6
        for i in range(count):
            a, b = wall.xy(step*i), wall.xy(step*(i+1))
            bay = m.wall(a, b)
            half = step/2-.42
            pierced(m, bay, 6.3, step/2, half, 2.35, 3.05, .45, CREAM, n)
            # The same bay from inside, so the arcade has thickness.
            back = m.wall(bay.xy(step, -.45), bay.xy(0, -.45))
            curve = bow(step/2, half, 2.35, 3.05, n)
            if m.detail:
                sheet(m, back, [(0, 0), (step/2-half, 0), *curve[::-1], (step/2+half, 0),
                                (step, 0), (step, 6.3), (0, 6.3)], CREAM)
                for sign in (-1, 1):
                    for t, zz, hh in ((.2, 4.35, 1.45), (.52, 5.0, .8)):
                        bay.panel(step/2+sign*(half-t+.12), zz, .16, hh, "6f716b", .02)
        for i in range(count+1):
            s = step*i
            if m.detail:
                wall.box(s, 0, .95, .62, .85, GRANO, -.12)
                # Scrolled bracket reduced to one curved arm.
                m.beam(wall.pt(s, 4.75, .02), wall.pt(s, 5.75, .55), .12, TRIM, 4)
                m.beam(wall.pt(s, 5.75, .55), wall.pt(s, 6.2, 1.25 if wall is not east else .6), .12, TRIM, 4)
            # Crests above each pier.
            wall.box(s, 6.75, .3, .5, .55, TRIM, 1.05 if wall is not east else .3)
            # The red lanterns that gave the pier its nickname.
            if 0 < i < count or wall is east:
                wall.box(s, 3.0, .56, .4, 1.15, RED, .24)
                wall.panel(s, 3.16, .38, .82, LAMP, .47)
        if m.detail:
            for i in range(count):
                if wall is east and i in (2, 3):
                    continue
                for zz in (.55, 1.0):
                    m.wire(wall.pt(step*i+.45, zz, -.2), wall.pt(step*(i+1)-.45, zz, -.2), .035, IRON)
    for i in range(1, BAYS):
        for x in (-SIDE+2.4, SIDE-2.4):
            m.light(x, SHOP+STEP*i, .3, 6.5, "ffc37c")
    m.light(0, EAST-2, .3, 6, "ffc37c")


def build(m):
    m.box(0, 0, 0, 2*HALF, EAST-WEST, .1, pavers("a9a59b"), bottom=False)
    hall(m)
    arcade(m)
    pavilions(m)
    headhouse(m)
