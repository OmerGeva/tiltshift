"""One Court Square, Queens. The corner stairs climb inward every two floors."""
from art import edges, glass, metal, window

PLACE = dict(name="One Court Square", at=[-73.94386225, 40.74701133],
             angle=-14.2, group="tower", view=[0, 0, 103, 17.13, 55, 46],
             anchor=[0, 0, 204.3], detail=64, replace=[[0, 0, 8, 8]])

JADE = glass("599b99")
PANE = glass("245660")
SHADES = (PANE, glass("32666c"), glass("41757a"), glass("2b5c69"))
FRAME = metal("86b6b2")
SILL = metal("c2d6d0")
SLATE = metal("455e67")


def outline(stops):
    # Walk one stair from the south face to the east, then rotate.
    corner = []
    for i, x in enumerate(stops):
        corner.append((x, -stops[-1-i]))
        if i+1 < len(stops):
            corner.append((x, -stops[-2-i]))
    ring = []
    for _ in range(4):
        ring.extend(corner)
        corner = [(-y, x) for x, y in corner]
    return ring


def office(m, wall, face, bottom, top, rows):
    n = round(wall.length / 4.7)
    pitch = wall.length / n
    step = (top-bottom)/rows
    for j in range(rows):
        z = bottom + j*step
        if m.detail:
            wall.panel(wall.length/2, z+.17, wall.length, .13, FRAME, .07)
        elif n > 1:
            wall.panel(wall.length/2, z+.8, wall.length-.8, 2.18, glass("396973"), .08)
        for i in range(n):
            seed = (face*131 + i*29 + j*47 + int(bottom)*7 + 11*i*j + 17*face*j)
            occupied = ((seed*seed + 37*seed) % 503) < 91
            if m.detail or n == 1 or occupied:
                tone = window("43747a") if occupied else SHADES[(seed*seed//13)%4] if m.detail else PANE
                wall.panel((i+.5)*pitch, z+.8, pitch-1.15, 2.18, tone, .17)
    if m.detail:
        for i in range(n):
            wall.panel((i+.5)*pitch, bottom, .105, top-bottom, FRAME, .24)
        for i in range(1, n):
            wall.panel(i*pitch, bottom, .19, top-bottom, FRAME, .12)


def build(m):
    a, b, c, d = 12.2, 16.55, 21.15, 25.75
    plan = outline([b, c, d])
    m.prism(plan, 0, 14, glass("244e58"), cap=False)
    for p, q in edges(plan):
        w = m.wall(p, q)
        mid = w.length/2
        w.panel(mid, 12.8, w.length, 1.2, FRAME, .08)
        if w.length > 30:
            for sign in (-1, 1):
                w.box(mid+sign*6, 0, 1.1, .8, 13, FRAME)
            w.box(mid, 5, 11, 2.4, .55, SILL, 1)
            w.panel(mid, 5.6, 10.8, 7, JADE, .14)
            for i in range(-2, 3):
                w.panel(mid+i*1.9, .2, 1.65, 4.6, window("547378"), .15)
        if m.detail:
            w.row(round(w.length/2.3), 0, 12.8, .18, FRAME, out=.22)
            for z in (5, 9):
                w.panel(mid, z, w.length, .31, SLATE, .1)
    m.box(-28.55, 0, 0, 5.6, 6.9, 16.4, JADE, top=SILL)
    m.box(-31.43, 0, 0, .2, 5.9, 5, PANE)

    bottom = 14
    for stops, top, rows in [([b,c,d], 173.3, 40), ([a,b,c,d], 181, 2),
                             ([a,b,c], 188.8, 2), ([a,b], 196.9, 2), ([a], 204.3, 2)]:
        ring = outline(stops)
        m.prism(ring, bottom, top, JADE, cap=SILL)
        for face, (p, q) in enumerate(edges(ring)):
            w = m.wall(p, q)
            office(m, w, face, bottom, top, rows)
            w.panel(w.length/2, top-.33, w.length, .33, SILL, .14)
        bottom = top
    m.box(0, 0, 204.3, 22.9, 22.9, .12, SLATE, bottom=False)
    if m.detail:
        for x in (-6, 0, 6):
            m.box(x, 1, 204.42, 5, 15, .35, metal("829799"), bottom=False)
            for y in (-4, 1, 6):
                m.column(x, y, 204.77, 1.85, .18, SLATE, 10)
