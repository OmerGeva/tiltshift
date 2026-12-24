"""Bascom Hall, University of Wisconsin-Madison.

Local +X is the portico side (about 8.5 degrees south of east), +Y is north.
Z 0 is the survey pack's ground at the origin, 291.19 m. Plan extents, eaves
and ridges follow USGS lidar. Storey lines, openings and mouldings are by eye.
"""
from math import cos, pi, sin
from art import (ashlar, edges, glass, lit, lit_stone, metal, rectangle,
                 standing_seam, window)
from details import hip

PLACE = dict(name="Bascom Hall", at=[-89.40410894, 43.07535832], angle=-8.5,
             group="attraction", view=[-4, 0, 7, 18.15, 56, -62],
             anchor=[-1, 0, 24], detail=70, replace=[])

STONE = ashlar("c9a878")
RUSTIC = ashlar("bf9a68")
PLINTH = ashlar("a98a62")
BELT = "d8bd91"
WHITE = lit_stone("f1ede2")
TRIM = "f4f1e8"
SLATE = standing_seam("8b9096")
FLAT = "77737a"
DARK = "33383c"
PANES = [glass("4a5c68"), glass("566974"), glass("414f5a")]
ROOM = [window("8f8468"), window("857d6b")]
BASE = -6.2          # below the lowest measured grade on the west side
CORNICE = 14.8       # cornice top of the three main storeys
ROOF = 15.25         # flat roofs of the links and wings


def block(f, s, z, w, depth, h, tint, out=0., top=True):
    """A box on a wall without the hidden face on its far side or underside."""
    a, b = s-w/2, s+w/2
    p, q = out-depth/2, out+depth/2
    m = f.model
    m.quad(f.pt(a, z, q), f.pt(b, z, q), f.pt(b, z+h, q), f.pt(a, z+h, q), tint)
    m.quad(f.pt(b, z, q), f.pt(b, z, p), f.pt(b, z+h, p), f.pt(b, z+h, q), tint)
    m.quad(f.pt(a, z, p), f.pt(a, z, q), f.pt(a, z+h, q), f.pt(a, z+h, p), tint)
    if top:
        m.quad(f.pt(a, z+h, q), f.pt(b, z+h, q), f.pt(b, z+h, p), f.pt(a, z+h, p), tint)


def offset(ring, d):
    """Mitred offset of a counterclockwise outline with square corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        ax, ay = ring[i-1]
        bx, by = ring[(i+1) % len(ring)]
        nx = ny = 0
        for dx, dy in ((x-ax, y-ay), (bx-x, by-y)):
            if abs(dx) > abs(dy):
                ny = -d if dx > 0 else d
            else:
                nx = d if dy > 0 else -d
        out.append((x+nx, y+ny))
    return out


def band(m, ring, z, top, out, tint, inner=0., under=True):
    """Projecting course with a mitred lip and an open centre."""
    lip = offset(ring, out)
    hole = offset(ring, inner)
    m.sides(lip, z, lip, top, tint)
    m.cap(lip, top, tint, [hole])
    if under and m.detail:
        for (a, b), (c, d) in zip(edges(ring), edges(lip)):
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def occupied(f, s, z):
    """Stable selection of lit rooms, the same at both detail levels."""
    x, y = f.xy(s)
    k = (int((x+90)*7.3)*37 + int((y+90)*5.9)*61 + int((z+9)*3.1)*23) % 101
    return k < 17, k


def opening(m, f, s, z, w, h, arched=False, frame=TRIM, head=False, sill=True):
    on, k = occupied(f, s, z)
    pane = ROOM[k % 2] if on else PANES[k % 3]
    if arched:
        n = 6 if m.detail else 3
        if m.detail:
            f.arch(s, z-.1, w+.26, h+.23, frame, .05, n)
        f.arch(s, z, w, h, pane, .1, n)
    else:
        if m.detail:
            f.panel(s, z-.1, w+.24, h+.2, frame, .05)
        f.panel(s, z, w, h, pane, .1)
    if not m.detail:
        return
    f.panel(s, z+h*.49, w, .09, frame, .14)
    f.panel(s, z, .07, h*.94, frame, .14)
    if sill:
        block(f, s, z-.3, w+.5, .3, .18, BELT, .12)
    if head:
        a, b, c = (f.pt(s-w*.8, z+h+.22, .3), f.pt(s+w*.8, z+h+.22, .3),
                   f.pt(s, z+h+.72, .3))
        m.tri(a, b, c, BELT)
        d = f.pt(s, z+h+.72, 0)
        m.quad(b, f.pt(s+w*.8, z+h+.22, 0), d, c, BELT)
        m.quad(f.pt(s-w*.8, z+h+.22, 0), a, c, d, BELT)


def storeys(m, f, places, *, basement=None, ground=True, head=False, skip=()):
    """Arched ground floor and two tiers of sash above."""
    for i, s in enumerate(places):
        if ground and i not in skip:
            opening(m, f, s, 2.45, 1.2, 2.5, True, sill=m.detail)
        opening(m, f, s, 7.45, 1.2, 2.2, head=head)
        opening(m, f, s, 10.75, 1.2, 1.95)
        if basement is not None and m.detail:
            opening(m, f, s, basement, 1.3, 1.1, sill=False)


def spaced(length, n, margin=0.):
    return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def balustrade(m, ring, sides):
    """White parapet: plinth, blocks, turned balusters and a rail."""
    line = offset(ring, -.2)
    for i in sides:
        f = m.wall(line[i], line[(i+1) % len(line)])
        L = f.length
        f.box(L/2, 16.18, L+.3, .42, .22, WHITE)
        n = max(1, round(L/4.3))
        for j in range(n+1):
            s = min(max(j*L/n, .1), L-.1)
            if m.detail or j in (0, n):
                m.box(*f.xy(s), ROOF-.02, .85, .5, 1.2, WHITE, f.angle, bottom=False)
        if m.detail:
            for j in range(n):
                k = max(2, round((L/n-1)/.56))
                for t in range(k):
                    s = j*L/n+.45+(L/n-.9)*(t+.5)/k
                    m.box(*f.xy(s), ROOF, .23, .23, .94, WHITE, f.angle, top=False, bottom=False)


def modillions(m, ring, sides, out=.28, spacing=1.25, z=14.02):
    if not m.detail:
        return
    for i in sides:
        f = m.wall(ring[i], ring[(i+1) % len(ring)])
        n = max(1, round(f.length/spacing))
        for s in spaced(f.length, n):
            block(f, s, z, .3, .46, .25, WHITE, out, False)


def column(m, x, y, z, h, r=.5):
    """Smooth shaft with an Ionic capital reduced to volutes and a block."""
    n = 14 if m.detail else 6
    m.box(x, y, z, 2.35*r, 2.35*r, .24, WHITE)
    m.column(x, y, z+.24, r, h-.72, WHITE, n, r*.84, cap=False)
    m.box(x, y, z+h-.2, 2.3*r, 2.5*r, .2, WHITE)
    if m.detail:
        for side in (-1, 1):
            m.beam((x-r, y+side*r*1.02, z+h-.36), (x+r, y+side*r*1.02, z+h-.36), .23, WHITE, 8)
            for end in (-1, 1):
                m.box(x+end*r, y+side*r*1.02, z+h-.48, .05, .24, .24, WHITE)


def arcade(m, a, b, z, top, holes, thick, stone):
    """A wall with real round-headed openings. holes is [(s, radius, spring)]."""
    f = m.wall(a, b)
    n = 10 if m.detail else 6
    left = 0.
    for s, r, spring in holes + [(f.length, 0, 0)]:
        right = s-r
        if right-left > .02:
            f.box((left+right)/2, z, right-left, thick, top-z, stone, -thick/2)
        left = s+r
        if not r:
            break
        for i in range(n):
            u, v = (s-r*cos(pi*j/n) for j in (i, i+1))
            zu, zv = (spring+r*sin(pi*j/n) for j in (i, i+1))
            m.quad(f.pt(u, zu), f.pt(v, zv), f.pt(v, top), f.pt(u, top), stone)
            m.quad(f.pt(u, zu, -thick), f.pt(v, zv, -thick), f.pt(v, zv), f.pt(u, zu), BELT)
            m.quad(f.pt(v, zv, -thick), f.pt(u, zu, -thick), f.pt(u, top, -thick), f.pt(v, top, -thick), stone)
        if m.detail:
            for i in range(9):
                t0, t1 = pi*(i+.06)/9, pi*(i+.94)/9
                p = [f.pt(s-q*cos(t), spring+q*sin(t), .06)
                     for q, t in ((r, t0), (r, t1), (r+.72, t1), (r+.72, t0))]
                m.quad(p[0], p[1], p[2], p[3], BELT)
    return f


def gable(m, x0, x1, half, z, ridge, paint, face, lip=.42, back=None):
    """Roof with its ridge along X and a recessed east tympanum."""
    back = x1-.75 if back is None else back
    m.quad((x0, half, z), (x0, 0, ridge), (x1, 0, ridge), (x1, half, z), paint)
    m.quad((x0, 0, ridge), (x0, -half, z), (x1, -half, z), (x1, 0, ridge), paint)
    drop = lip*(ridge-z)/half
    # A sloped fascia follows both rakes, and the soffit returns to the wall.
    for s in (1, -1):
        p = [(x1, s*half, z), (x1, 0, ridge), (x1, 0, ridge-lip), (x1, s*(half-.6), z-drop+.02)]
        q = [(back, 0, ridge-lip), (back, s*(half-.6), z-drop+.02)]
        if s > 0:
            m.quad(p[3], p[0], p[1], p[2], face)
            m.quad(p[2], q[0], q[1], p[3], face)
        else:
            m.quad(p[2], p[1], p[0], p[3], face)
            m.quad(p[3], q[1], q[0], p[2], face)
    m.tri((back, -half+.6, z-drop), (back, half-.6, z-drop), (back, 0, ridge-lip), face)


def vent(m, x, y, z, r=.85):
    m.column(x, y, z, r*.62, 1.05, metal("a8aba7"), 10, cap=False)
    m.column(x, y, z+.72, r, .62, metal("b9bdb7"), 10, r*.93)


def wing(m, sign):
    """One link and its long outer wing. The two sides are mirror images."""
    def flip(points):
        return points if sign > 0 else [(x, -y) for x, y in points[::-1]]
    ring = flip([(7, 12.6), (7, 30.1), (12.1, 30.1), (12.1, 42.8), (-.8, 42.8), (-.8, 44.1),
                 (-13.6, 44.1), (-13.6, 42.8), (-27.6, 42.8), (-27.6, 24.9), (-9.1, 24.9), (-9.1, 12.6)])
    # Edge number in the northern order, independent of the mirror.
    index = {k: (k if sign > 0 else (10-k) % 12) for k in range(12)}
    wall = {k: m.wall(ring[index[k]], ring[(index[k]+1) % 12]) for k in range(11)}
    visible = [index[k] for k in range(11)]
    m.prism(ring, 1.7, 13.2, STONE, cap=False)
    m.sides(ring, BASE, ring, 1.7, PLINTH)
    m.sides(ring, 13.2, offset(ring, .1), 14.25, WHITE)
    band(m, ring, 14.25, CORNICE, .62, WHITE)
    m.sides(ring, CORNICE, ring, ROOF, WHITE)
    m.cap(ring, ROOF, FLAT)
    band(m, ring, 6.35, 6.72, .2, BELT, under=m.detail)
    if m.detail:
        band(m, ring, 1.55, 1.8, .14, BELT)
        band(m, ring, 10.1, 10.24, .08, BELT)
    balustrade(m, ring, visible)
    modillions(m, ring, visible)

    # Main front. Seven bays, the middle one a small columned doorway.
    f = wall[0]
    start = .6 if sign > 0 else 0
    front = [start+(f.length-.6)*(i+.5)/7 for i in range(7)]
    storeys(m, f, front, skip=(3,))
    s = front[3]
    f.panel(s, 1.45, 1.7, 2.9, "6c4a34", .1)
    f.panel(s, 3.3, 1.35, .95, window("a08a60"), .15)
    f.box(s, BASE, 3.6, 2.3, 1.42-BASE, "b9ad98", 1.15)
    f.box(s, 4.35, 3.5, 2.1, .55, WHITE, 1.05)
    for j in (-1, 1):
        m.column(*f.xy(s+j*1.35, 1.8), 1.42, .2, 2.95, WHITE, 8 if m.detail else 5, .17)
        if m.detail:
            f.box(s+j*1.35, 1.42, .34, .14, 2.95, WHITE, .1)
    a, b, c = f.pt(s-1.85, 4.9, 2.2), f.pt(s+1.85, 4.9, 2.2), f.pt(s, 5.75, 2.2)
    a0, b0, c0 = f.pt(s-1.85, 4.9, 0), f.pt(s+1.85, 4.9, 0), f.pt(s, 5.75, 0)
    m.tri(a, b, c, WHITE)
    m.quad(b, b0, c0, c, SLATE)
    m.quad(a0, a, c, c0, SLATE)
    m.quad(a0, b0, b, a, WHITE)
    m.light(*f.pt(s, 4, 2.6), 4.5, "ffc987")
    if m.detail:
        for k in range(2):
            f.box(s, BASE, 3.6, .4, 1.42-.2*(k+1)-BASE, "c5bba6", 2.5+.4*k)

    # Wing end facing the hill: giant pilasters and pedimented windows.
    f = wall[2]
    storeys(m, f, spaced(12.7, 3, 1.2), basement=.25, head=True)
    for s in (.75, 4.62, 8.08, 11.95):
        block(f, s, 6.72, .95, .3, 6.48, BELT, .12, False)
        if m.detail:
            f.box(s, 12.72, 1.25, .5, .34, BELT, .16)

    # Long outer side, broken by a projecting centre bay.
    for k, n in ((3, 4), (5, 3), (7, 4)):
        f = wall[k]
        places = spaced(f.length, n, .9)
        storeys(m, f, places, basement=-.85, head=k == 5)
        if k == 5:
            for j in range(4):
                s = .7+j*(f.length-1.4)/3
                block(f, s, 6.72, .9, .3, 6.48, BELT, .12, False)
    # West end and courtyard walls.
    f = wall[8]
    if sign > 0:
        storeys(m, f, spaced(f.length, 5, .7), basement=-.8)
    else:            # the low law wing covers its lower storeys
        storeys(m, f, spaced(f.length, 5, .7), ground=False)
    storeys(m, wall[9], spaced(wall[9].length, 6, .5), basement=-.8)
    f = wall[10]
    storeys(m, f, spaced(f.length, 4, .4), basement=-.8)

    # Small rooflights read in both the lidar and the overhead photograph.
    if m.detail:
        lights = ([(-13.1, 32.6), (-5.4, 33.5), (-.7, 37), (-16, 37.4), (-3.8, 18.1), (.6, 20)] if sign > 0
                  else [(-2, -30.6), (5.1, -37.6), (-14, -34), (-20, -38)])
        for x, y in lights:
            m.box(x, y, ROOF, 1.7, 1.5, .5, "b8bab6", top=glass("8ea3ab"))
            m.box(x, y, ROOF+.5, 1.2, 1, .35, metal("a9b4b8"))


def centre(m):
    ring = [(-12, -12.6), (9.8, -12.6), (9.8, 12.6), (-12, 12.6)]
    m.prism(ring, 1.7, 13.2, STONE, cap=False)
    m.sides(ring, BASE, ring, 1.7, PLINTH)
    m.sides(ring, 13.2, offset(ring, .1), 14.25, WHITE)
    band(m, ring, 14.25, CORNICE, .6, WHITE, -.35)
    band(m, ring, 6.35, 6.72, .2, BELT, under=m.detail)
    attic = offset(ring, -.3)
    m.prism(attic, CORNICE, 17.75, STONE, cap=False)
    band(m, attic, 17.75, 18.2, .75, WHITE, -.2)
    hip(m, -1.1, 0, 18.2, 22.9, 26.3, 4.5, SLATE)
    if m.detail:
        # Seams break up the four broad roof planes.
        r = 1.7
        for i in range(-10, 11):
            y = i*1.22
            t = 1 if abs(y) <= r else (13.15-abs(y))/(13.15-r)
            for s in (-1, 1):
                m.wire((-1.1+s*11.45, y, 18.24), (-1.1+s*11.45*(1-t), y, 18.24+4.5*t), .035, "6f757b")
        for i in range(-8, 9):
            x = i*1.27
            t = 1-abs(x)/11.45
            for s in (-1, 1):
                m.wire((-1.1+x, s*13.15, 18.24), (-1.1+x, s*(13.15-11.45*t), 18.24+4.5*t), .035, "6f757b")
    front = m.wall(ring[1], ring[2])
    for j in (-1, 1):
        storeys(m, front, [12.6+j*8.35, 12.6+j*11.05])
        for d in (8.35, 11.05):
            f = m.wall(attic[1], attic[2])
            opening(m, f, 12.3+j*d, 15.7, 1.1, 1.45)
    modillions(m, ring, (0, 1, 2), .27)
    for i in (0, 2, 3):
        f = m.wall(attic[i], attic[(i+1) % 4])
        for s in spaced(f.length, 5, 1):
            opening(m, f, s, 15.7, 1.1, 1.45)
    if m.detail:
        # Rusticated corners.
        for y in (0, 25.2):
            for k in range(14):
                block(front, abs(y-.45), 1.9+k*.8, .95 if k % 2 else .65, .16, .62, RUSTIC, .03, False)
    # Two large ventilators on the front slope, and the rear stair dormer.
    for x, y in ((6.6, -3.75), (6.2, 3.55)):
        vent(m, x, y, 18.2+4.5*(1-(x+1.1)/11.45)-.1, 1.05)
    m.prism([(-12.4, .9), (-6.4, .9), (-6.4, 3.5), (-12.4, 3.5)], 18.2, 21.3, "a9a69d", FLAT)
    # Flagpole at the apex, without a flag.
    m.column(-1, 0, 22.6, .12, 11, "f2f0e8", 6, .06)
    if m.detail:
        m.column(-1, 0, 33.6, .2, .3, metal("d9b65a"), 7)


def portico(m):
    y = 6.35
    floor = 1.45
    # Solid rear part, with two windows on each flank.
    back = [(9.8, -y), (13.9, -y), (13.9, y), (9.8, y)]
    m.prism(back, floor, 13.2, STONE, cap=False)
    m.sides(back, BASE, back, floor, PLINTH)
    for f in (m.wall(back[0], back[1]), m.wall(back[2], back[3])):
        s = 2.05
        opening(m, f, s, 2.45, 1.2, 2.5, True)
        opening(m, f, s, 7.7, 1.2, 2.1)
        opening(m, f, s, 10.75, 1.2, 1.9)
        f.box(s, 6.4, 4.1, .3, .4, BELT, .1)
    # Recessed doors behind the loggia arches, windows behind the columns.
    f = m.wall(back[1], back[2])
    for s in (y-4, y, y+4):
        f.arch(s, floor, 2.1, 3.7, WHITE, .06, 8)
        f.panel(s, floor, 1.7, 2.35, "5b3a28", .11)
        f.panel(s, floor+2.45, 1.5, .55, window("a98f62"), .11)
        opening(m, f, s, 7.7, 1.45, 2.1)
        opening(m, f, s, 10.75, 1.45, 1.8)
    # Arched, rusticated ground storey.
    a, b = 13.9, 18.05
    m.box((a+b)/2, 0, BASE, b-a, 2*y, floor-BASE, "b9ad98")
    front = arcade(m, (b, -y), (b, y), floor, 6.35,
                   [(y-4, 1.33, 3.75), (y, 1.33, 3.75), (y+4, 1.33, 3.75)], .95, RUSTIC)
    arcade(m, (a, -y), (b-.95, -y), floor, 6.35, [(1.6, 1.2, 3.75)], .95, RUSTIC)
    arcade(m, (b-.95, y), (a, y), floor, 6.35, [(1.6, 1.2, 3.75)], .95, RUSTIC)
    if m.detail:
        for z in (2.1, 2.75, 3.4, 5.95):
            for s, w in ((.65, 1.1), (4.35, 1.0), (8.35, 1.0), (12.05, 1.1)):
                front.panel(s, z, w, .06, "9b7d54", .02)
    m.box((a+b)/2+.1, 0, 6.35, b-a+.35, 2*y+.35, .4, BELT)
    # Open upper porch.
    deck = 6.75
    h = 13.15-deck
    ys = (-5.75, -4.35, -1.55, 1.55, 4.35, 5.75)
    for v in ys:
        column(m, 17.4, v, deck, h)
    for s in (-1, 1):
        m.box(14.15, s*5.8, deck, .85, 1.1, h, WHITE)
    spans = [((17.4, u+.55), (17.4, v-.55)) for u, v in zip(ys, ys[1:])]
    spans += [((14.6, -5.75), (16.85, -5.75)), ((16.85, 5.75), (14.6, 5.75))]
    for p, q in spans:
        f = m.wall(p, q)
        L = f.length
        f.box(L/2, deck, L, .3, .16, WHITE)
        f.box(L/2, deck+.82, L, .34, .17, WHITE)
        if m.detail:
            n = max(1, round(L/.34))
            for s in spaced(L, n):
                m.column(*f.xy(s), deck+.16, .1, .66, WHITE, 5, .07, cap=False)
    # Blank entablature. The real one carries the building name.
    ent = [(9.8, -y), (18.05, -y), (18.05, y), (9.8, y)]
    m.prism(ent, 13.15, 14.25, WHITE, cap=False, bottom=True)
    lip = [(9.8, -y-.72), (18.64, -y-.72), (18.64, y+.72), (9.8, y+.72)]
    m.prism(lip, 14.25, CORNICE, WHITE, bottom=True)
    if m.detail:
        for i in (0, 1, 2):
            f = m.wall(ent[i], ent[(i+1) % 4])
            for s in spaced(f.length, round(f.length/.85)):
                block(f, s, 14.0, .28, .5, .25, WHITE, .3, False)
    gable(m, 9.4, 18.64, y+.72, CORNICE+.02, 17.75, SLATE, WHITE)
    if m.detail:
        for s in (-1, 1):
            for i in range(1, 8):
                t = i/8
                m.box(18.2, s*7.07*(1-t), CORNICE+2.95*t-.72, .6, .25, .25, WHITE)
        for r, paint, x in ((1., TRIM, 17.95), (.78, PANES[0], 18.0)):
            c = (x, 0, 15.95)
            p = [(x, 1.25*r*cos(pi*i/8), 15.95+.6*r*sin(pi*i/8)) for i in range(16)]
            for i in range(16):
                m.tri(c, p[i], p[(i+1) % 16], paint)
    # Steps from the loggia to the measured plaza grade.
    for k in range(5 if m.detail else 2):
        n = 5 if m.detail else 2
        top = floor-(k+1)*(floor-.3)/(n+1)
        w = 1.9/n
        m.box(b+w*(k+.5), 0, BASE+3, w, 10.4, top-BASE-3, "cdc4b2")
    # Pair of dark standards with opal globes beside the steps.
    for s in (-1, 1):
        m.box(19.1, s*5.9, -2, 1.5, 1.2, 3.35, "b9ad98")
        m.column(19.2, s*5.9, 1.35, .3, 2.5, "2c3133", 8, .2)
        m.column(19.2, s*5.9, 3.85, .4, .16, "2c3133", 8)
        m.ellipsoid(19.2, s*5.9, 4.4, .42, .42, .42, lit("fff0cc"), 8, 5)
        m.light(19.2, s*5.9, 4.4, 8, "ffcf90")
    m.light(16, 0, 4.6, 8, "ffc47c")


def terrace(m):
    """Low planted terrace between the walls and the plaza, at lidar grade."""
    for s in (-1, 1):
        def r(x0, x1, y0, y1):
            return rectangle((x0+x1)/2, s*(y0+y1)/2, x1-x0, y1-y0)
        m.prism(r(7, 19, 7.4, 29.4), -2, 1.02, "beb39e", "c8c0b0")
        for y0, y1 in ((7.8, 18.6), (24.4, 28.9)):
            m.prism(r(10.4, 18.6, y0, y1), .9, 1.12, "76884f", "7e9356")
        if m.detail:
            for k in range(3):
                m.box(19.2+.35*k, s*21.5, -2, .35, 4.4, 2.85-.19*k, "cdc4b2")
            for x, y in ((17.3, 9.5), (17.2, 12.4), (17.4, 15.3), (17.2, 18), (17.3, 25.4), (17.2, 27.8),
                         (11.5, 14.5), (11.4, 17.2), (11.5, 26)):
                m.ellipsoid(x, s*y, 1.5, 1.05, 1.2, .8, "58743f", 7, 4)


def west(m):
    """Theatre range, stage house with fly tower, and the low south-west wing."""
    # Flat connector behind the original building.
    ring = [(-20.5, -12.9), (-12, -12.9), (-12, 12.9), (-20.5, 12.9)]
    m.prism(ring, BASE, 11.1, STONE, FLAT)
    band(m, ring, 11.1, 12.7, .06, STONE, -.4, under=False)
    band(m, offset(ring, -.0), 12.7, 12.9, .22, WHITE, -.5)
    for sides in (0, 2):
        f = m.wall(ring[sides], ring[sides+1])
        for s in (2.2, 5.6):
            for z in (-.8, 3.1, 7.45):
                opening(m, f, s, z, 1.2, 1.9)
    m.prism(rectangle(-16.2, 1.7, 8.4, 7), 11.1, 14.5, "a9a69d", SLATE, bottom=False)
    # Gabled auditorium.
    hall = [(-39.4, -9.5), (-20.5, -9.5), (-20.5, 9.5), (-39.4, 9.5)]
    m.prism(hall, BASE, 12.75, STONE, cap=False)
    m.quad((-39.4, 9.85, 12.75), (-39.4, 0, 14.8), (-20.2, 0, 14.8), (-20.2, 9.85, 12.75), SLATE)
    m.quad((-39.4, 0, 14.8), (-39.4, -9.85, 12.75), (-20.2, -9.85, 12.75), (-20.2, 0, 14.8), SLATE)
    m.tri((-20.2, -9.85, 12.75), (-20.2, 9.85, 12.75), (-20.2, 0, 14.8), STONE)
    for i in (0, 2):
        f = m.wall(hall[i], hall[i+1])
        f.box(f.length/2, 12.2, f.length, .5, .55, WHITE, .12)
        f.box(f.length/2, 6.35, f.length, .3, .35, BELT, .08)
        for s in spaced(f.length, 6, .4):
            opening(m, f, s, 7.6, 1.35, 3.5)
            for z in (-.6, 3.05):
                opening(m, f, s, z, 1.35, 1.9)
    # Stage house.
    stage = [(-57.5, -10.8), (-39.4, -10.8), (-39.4, 11), (-57.5, 11)]
    m.prism(stage, BASE, 14.05, STONE, FLAT)
    band(m, stage, 14.05, 14.4, .14, WHITE, -.45)
    band(m, stage, 6.35, 6.7, .16, BELT)
    for i, n in ((2, 5), (3, 6)):
        f = m.wall(stage[i], stage[(i+1) % 4])
        for s in spaced(f.length, n, .6):
            for z in (-2.2, 2.6, 7.6, 10.75):
                opening(m, f, s, z, 1.25, 1.95)
    m.box(-44.9, .1, 14.05, 10.9, 13.3, 4.45, "c3beb2", top="d2d1cc")
    band(m, rectangle(-44.9, .1, 10.9, 13.3), 18.2, 18.7, .12, "dddad1", -.3)
    m.box(-44.9, .3, 18.5, 3.2, 4.2, .75, "e6e5df")
    # Low L-shaped wing along the south-west court.
    low = [(-56.3, -42.1), (-27.6, -42.1), (-27.6, -25.8), (-39.9, -25.8), (-39.9, -10.8), (-56.3, -10.8)]
    m.prism(low, BASE, 6.8, STONE, FLAT)
    band(m, low, 6.8, 7.1, .12, "ddd3bd", -.35)
    for i, n in ((0, 8), (2, 3), (3, 4), (5, 9)):
        f = m.wall(low[i], low[(i+1) % 6])
        for s in spaced(f.length, n, .6):
            for z in ((-1.5, 3.1) if i != 5 else (-3.6, -.45, 3.1)):
                opening(m, f, s, z, 1.7, 2.)
    if m.detail:
        for x, y, w, d, h in ((-48.6, -23.8, 1.6, 1.6, .6), (-46, -38.8, 2.4, 1.6, .7), (-34, -34, 1.6, 1.6, .5)):
            m.box(x, y, 6.8, w, d, h, metal("a7aaa7"))


def build(m):
    centre(m)
    portico(m)
    for sign in (1, -1):
        wing(m, sign)
    terrace(m)
    west(m)
