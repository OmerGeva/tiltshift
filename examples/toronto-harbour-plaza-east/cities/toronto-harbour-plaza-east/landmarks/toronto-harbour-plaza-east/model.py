"""The eastern tower of Harbour Plaza, 88 Harbour Street, Toronto.

A pentagonal shaft wrapped in pale balcony ribbons. Each ribbon folds back to
the glass around a wandering break, so no two neighboring floors quite match.
Local -Y faces Harbour Street.
"""
from math import hypot
from art import (edges, glass, metal, rectangle,
                 warm, window)

# City massing record 2605, in metres about the tower's centre.
OUTER = [(-14.41, -16.13), (13.22, -16.13), (13.22, 18.84), (-9.92, 15.03), (-14.41, 5.91)]
SCREEN = [(-13.05, -14.9), (11.9, -14.9), (11.9, 17.23), (-9.4, 13.8), (-13.05, 6.4)]
MECH = [(-11.5, -13.21), (10.31, -13.21), (10.31, 12.78), (-8.69, 12.78), (-11.5, 6.13)]
TOP = 233.3

# Storey heights are estimates between the podium roof and the crown.
FIRST, STOREY, FLOORS = 26.5, 3.1, 63
SHAFT = FIRST+STOREY*FLOORS
DEPTH = 1.8

PLACE = dict(name="Harbour Plaza East", at=[-79.37905404, 43.64184794],
             group="attraction", angle=25.915, view=[0, 0, 118, 17.05, 58, 4],
             detail=65, replace=[[list(p) for p in OUTER]],
             lot=dict(ground=[[-15.4, -17.1], [14.2, -17.1], [14.2, 20.1],
                              [-10.6, 16.0], [-15.4, 6.2]], surface="plaza"))

WHITE = "f7f4ee"
FLOOR = "b4b7b7"
SOFFIT = "c3c5c4"
GLASS = glass("45545d")
BASE = glass("4c6b72")
FRAME = metal("3a4146")
DARK = metal("30363b")
ROOF = "dedbd4"
STEEL = metal("a5abad")
ROOMS = [warm("8d8577"), window("7d8588"), warm("979080")]


def inset(ring, d):
    """Offset a convex counterclockwise ring inward."""
    lines = []
    for (ax, ay), (bx, by) in edges(ring):
        n = hypot(bx-ax, by-ay)
        ux, uy = (bx-ax)/n, (by-ay)/n
        lines.append((ax-uy*d, ay+ux*d, ux, uy))
    out = []
    for (px, py, ux, uy), (qx, qy, vx, vy) in zip(lines[-1:]+lines[:-1], lines):
        t = ((qx-px)*vy-(qy-py)*vx)/(ux*vy-uy*vx)
        out.append((px+ux*t, py+uy*t))
    return out


CORE = inset(OUTER, DEPTH)

# Breaks per face: centre as a fraction of the face, then the drift in metres.
BREAKS = [(.3, .7), (.24, .55, .82), (.5,), (), (.34, .72)]
DRIFT = [0, 1.1, 2.1, 1.4, .2, -1.1, -2.2, -1.5, -.4]
WIDTH = [.8, 1.6, 2.9, 1.5, 0, 1.2, 2.4, 0, 0]


def gaps(face, floor, length):
    """Clear spans where the balcony has folded back to the glass."""
    out = []
    for k, at in enumerate(BREAKS[face]):
        i = (floor+face*2+k*4) % 9
        if WIDTH[i]:
            c = at*length+DRIFT[i]*(-1 if k % 2 else 1)
            out.append((c-WIDTH[i]/2, c+WIDTH[i]/2))
    return out


def ribbon(m, floor):
    z = FIRST+floor*STOREY
    low, high = z-.26, z+1.16
    for face, wall in enumerate(m.walls(OUTER)):
        n = wall.length
        inner = m.wall(CORE[face], CORE[(face+1) % 5])
        off = (wall.cs*(inner.a[0]-wall.a[0])+wall.sn*(inner.a[1]-wall.a[1]))
        # Position along the ribbon and depth behind the outer edge.
        runs, start = [], [(0, 0)]
        for a, b in gaps(face, floor, n):
            fold = 2.1 if m.detail else 0
            runs.append(start+([(a-fold, 0), (a, DEPTH-.15)] if fold else [(a-1, 0)]))
            start = [(b, DEPTH-.15), (b+fold, 0)] if fold else [(b+1, 0)]
        runs.append(start+[(n, 0)])
        for run in runs:
            for (s, d), (t, e) in zip(run, run[1:]):
                p, q = wall.pt(s, low, -d), wall.pt(t, low, -e)
                m.quad(p, q, (*q[:2], high), (*p[:2], high), WHITE)
                # The core starts later than the balcony at each corner.
                u, v = min(max(s-off, 0), inner.length), min(max(t-off, 0), inner.length)
                a, b = inner.xy(u, .02), inner.xy(v, .02)
                m.quad((*p[:2], high), (*q[:2], high), (*b, high), (*a, high), FLOOR)
                if m.detail:
                    m.quad((*a, low), (*b, low), q, p, SOFFIT)


def rooms(m):
    """The same occupied rooms at both scales."""
    for face, wall in enumerate(m.walls(CORE)):
        n = max(2, round(wall.length/3.3))
        for floor in range(FLOORS):
            for bay in range(n):
                k = (floor*37+bay*61+face*23+floor*bay*7+(floor//4)*bay*11) % 101
                if k < 15:
                    wall.panel((bay+.5)*wall.length/n, FIRST+floor*STOREY+1.18,
                               2.1, 1.56, ROOMS[k % 3], .13)


def base(m):
    foot = inset(OUTER, 1.15)
    m.prism(foot, 0, 21.6, BASE, cap=False)
    # A folded white edge joins the podium roof to the first balconies.
    m.prism(foot, 21.6, 23.1, SOFFIT, cap=False, roof=OUTER)
    m.prism(OUTER, 23.1, 24.5, WHITE, cap=FLOOR)
    m.prism(CORE, 24.5, SHAFT, GLASS, cap=False)
    for face, wall in enumerate(m.walls(foot)):
        n = max(2, round(wall.length/3.1))
        for z in (6.3, 11.4, 16.5) if m.detail else (6.3,):
            wall.panel(wall.length/2, z, wall.length, .42, FRAME, .09)
        if m.detail:
            wall.panel(wall.length/2, 0, wall.length, .5, FRAME, .09)
            for i in range(n+1):
                wall.panel(min(max(i*wall.length/n, .12), wall.length-.12), .5, .2, 21.1, FRAME, .12)
        for i in range(n):
            s = (i+.5)*wall.length/n
            if face == 0 and i in (3, 4, 5):
                wall.panel(s, .5, 2.5, 5.4, warm("a89a82"), .06)
            elif (i*5+face*3) % 7 == 1:
                wall.panel(s, 6.95, 2.5, 4.2, warm("807c70"), .06)
        if face == 0:
            wall.box(wall.length/2, 5.45, 10.4, 1.5, .4, WHITE, .1)
            m.light(*wall.xy(wall.length/2, .9), 3.6, 9, "ffd3a0")


def crown(m):
    # Terrace, glass wind screen, then the dark plant enclosure.
    m.prism(OUTER, SHAFT-.26, SHAFT+.62, WHITE, cap=FLOOR)
    m.prism(SCREEN, SHAFT+.62, SHAFT+5.1, glass("7f959c"), cap=DARK)
    m.prism(MECH, SHAFT+5.1, TOP, DARK, cap=False)
    # Parapet lip around a pale roof with an open cooling well on the north.
    deck = inset(MECH, .55)
    m.cap(MECH, TOP, FRAME, [deck[::-1]])
    m.sides(deck[::-1], TOP-1.1, deck[::-1], TOP, DARK)
    well = rectangle(1.1, 9.0, 15.6, 5.5)
    m.cap(deck, TOP-1.1, ROOF, [well[::-1]])
    m.sides(well[::-1], TOP-4, well[::-1], TOP-1.1, DARK)
    m.cap(well, TOP-4, "4d5357")
    for x in (-3.4, 5.7):
        m.box(x, 9, TOP-4, 4.6, 4.2, 2.5, STEEL, bottom=False)
        m.column(x, 9, TOP-1.5, 1.65, 1.0, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(x, 9, TOP-.48, 2.9, .3, .05, STEEL, a, bottom=False)
    # Window washing crane, parked along the roof.
    m.box(1.2, 8.7, TOP-4, 1.5, 1.5, 4.3, STEEL, bottom=False)
    m.box(1.2, 9.2, TOP+.3, 2.1, 2.3, 1.1, metal("c4c8c8"))
    m.beam((1.2, 8.6, TOP+.9), (1.5, -7.6, TOP+.55), .36, STEEL, 4)
    m.box(1.5, -8.1, TOP-1.1, 3.4, 1.0, 1.6, STEEL, bottom=False)
    if m.detail:
        m.beam((1.8, 1.5, TOP-.5), (2.9, -5.8, TOP-.7), .16, STEEL, 4)
        for i in range(5):
            m.box(5.7, 4.2-i*1.7, TOP-1.1, .3, .3, .5, DARK, bottom=False)
            m.box(7.9, 4.2-i*1.7, TOP-1.1, .3, .3, .5, DARK, bottom=False)
        for wall in m.walls(SCREEN):
            n = max(2, round(wall.length/1.75))
            for i in range(1, n):
                wall.panel(i*wall.length/n, SHAFT+.62, .11, 4.48, STEEL, .07)
            wall.panel(wall.length/2, SHAFT+4.9, wall.length, .2, WHITE, .09)


def build(m):
    base(m)
    for floor in range(FLOORS):
        ribbon(m, floor)
    rooms(m)
    if m.detail:
        # Window frames run the height of the shaft behind the ribbons.
        for wall in m.walls(CORE):
            n = max(2, round(wall.length/3.3))
            for i in range(1, n):
                wall.panel(i*wall.length/n, 24.5, .16, SHAFT-24.5, FRAME, .06)
    crown(m)
