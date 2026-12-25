"""Chateau Marmont, a 1929 castle-like hotel above Sunset Boulevard.

Metres from a surveyed point in the garden court. Zero is the low south and
east grade. The court is a storey higher, and floors repeat every 3.1 m.
"""
from art import brass, glass, leaf, metal, shingle, warm

GROUND = [[-15.95, .2], [-12.9, -4.9], [-9.2, -7.3], [-4, -8.5], [17.2, -8.7],
          [18.05, -7.3], [18.05, 17.6], [19.9, 17.6], [19.9, 30.95], [-15.95, 30.95]]
COURT = [(-15.75, .4), (-12.7, -4.5), (-9.1, -6.4), (1.2, -6.4), (1.2, 15.1), (-15.75, 15.1)]

PLACE = dict(name="Chateau Marmont", at=[-118.36849792, 34.09814970], angle=1,
             group="attraction", view=[2, 9, 18, 19.25, 60, -38], anchor=[5, 18.6, 43], detail=60,
             replace=[[[-15.3, .5], [-12.5, -4.3], [-9, -6.1], [7.5, -6.1], [7.5, -7.7], [16.3, -7.7],
                       [16.3, .5], [17.9, .5], [17.9, 9.3], [16.3, 9.3], [16.3, 17.8], [19.4, 17.8],
                       [19.4, 29.2], [14.8, 30.8], [-13.4, 28.8], [-15.3, 22]]],
             lot=dict(ground=GROUND, surface="lawn"))

STUCCO = "fbf3e3"
TRIM = "d8c8ad"
PIERCED = "b99c78"
SLATE = shingle("8d9285")
FASCIA = "29493f"
PANE = glass("34454f")
FRAME = "59635f"
DECK = "b9b3a8"
PAVING = "c6b69d"
DARK = "3a4141"


def floor(k):
    return 1.1 + 3.1*k


def body(m, x0, y0, x1, y1, z, top, cap=DECK):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, STUCCO,
          top=cap if cap else False, bottom=False)


def windows(m, a, b, floors, spots, seed, width=1.3, tall=1.55):
    """Steel casements. The same few rooms are lit in both levels of detail."""
    face = m.wall(a, b)
    for k in floors:
        for i, spot in enumerate(spots):
            s, w = spot if isinstance(spot, tuple) else (spot, width)
            z = floor(k)+.95
            occupied = (seed*31+k*17+i*23+k*k*5+i*k*7+i*i*3) % 29 < 6
            face.panel(s, z, w, tall, warm("b9a27c") if occupied else PANE, .05)
            if m.detail:
                face.panel(s, z-.17, w+.3, .16, TRIM, .09)
                face.panel(s, z, .07, tall, FRAME, .08)
                face.panel(s, z+tall*.62, w, .06, FRAME, .08)


def parapet(m, points, deck, h=.92):
    """A solid low wall with pierced terracotta set into it."""
    for a, b in zip(points, points[1:]):
        face = m.wall(a, b)
        face.box(face.length/2, deck, face.length, .24, h, STUCCO, -.12, TRIM)
        if m.detail:
            face.panel(face.length/2, deck-.14, face.length, .13, TRIM, .05)
            n = max(1, round(face.length/3.1))
            for i in range(n):
                s = face.length*(i+.5)/n
                face.panel(s, deck+.2, min(1.25, face.length*.6), .5, PIERCED, .035)
                if face.length > 2:
                    for t in (-.3, .3):
                        face.panel(s+t, deck+.27, .28, .36, STUCCO, .06)


def balcony(m, a, b, k, depth=1.25):
    face = m.wall(a, b)
    s, z = face.length/2, floor(k)
    face.box(s, z-.22, face.length, depth, .22, TRIM, depth/2)
    p = [face.xy(0, 0), face.xy(0, depth), face.xy(face.length, depth), face.xy(face.length, 0)]
    if m.detail:
        for u, v in zip(p, p[1:]):
            w = m.wall(u, v)
            w.box(w.length/2, z, w.length, .13, .9, STUCCO, -.07, TRIM)
            w.panel(w.length/2, z+.2, w.length*.8, .5, PIERCED, .03)
        for t in (.18, face.length-.18):
            face.box(t, z-.85, .2, depth*.6, .63, TRIM, depth*.3)
    else:
        face.box(s, z, face.length, .13, .9, STUCCO, depth-.07, TRIM)


def fire_stair(m, a, b, floors):
    face = m.wall(a, b)
    for k in floors:
        for t in (-.24, .24):
            m.wire(face.pt(.7+t, floor(k), 1.0), face.pt(face.length-.7+t, floor(k+1), 1.0), .035, metal("9aa09a"))


def gablet(m, a, b, s, eave, w=1.7, rise=1.75):
    """Peaked wall dormer crossing the eave, with its small slate roof."""
    f = m.wall(a, b)
    lo, mid, back = eave-.75, eave+.55, -1.75
    l, r = s-w/2, s+w/2
    m.quad(f.pt(l, lo, .1), f.pt(r, lo, .1), f.pt(r, mid, .1), f.pt(l, mid, .1), STUCCO)
    m.tri(f.pt(l, mid, .1), f.pt(r, mid, .1), f.pt(s, eave+rise, .1), STUCCO)
    m.quad(f.pt(l, lo, back), f.pt(l, lo, .1), f.pt(l, mid, .1), f.pt(l, mid, back), STUCCO)
    m.quad(f.pt(r, lo, .1), f.pt(r, lo, back), f.pt(r, mid, back), f.pt(r, mid, .1), STUCCO)
    m.quad(f.pt(l, mid, .1), f.pt(s, eave+rise, .1), f.pt(s, eave+rise, back), f.pt(l, mid, back), SLATE)
    m.quad(f.pt(s, eave+rise, .1), f.pt(r, mid, .1), f.pt(r, mid, back), f.pt(s, eave+rise, back), SLATE)
    if m.detail:
        for q in (l, r):
            m.beam(f.pt(q, mid, .13), f.pt(s, eave+rise, .13), .07, TRIM, 4)
        f.panel(s, eave+.35, .13, .7, DARK, .14)


def louver(m, a, b, s, eave, slope, up=2.65):
    """Triangular attic vent on a roof plane rising behind this eave."""
    f = m.wall(a, b)
    z, front = eave+up, -(up/slope)+.12
    top, back = z+1, front-1.05/slope
    l, r = s-.95, s+.95
    m.tri(f.pt(l, z, front), f.pt(r, z, front), f.pt(s, top, front), STUCCO)
    m.tri(f.pt(l, z, front), f.pt(s, top, front), f.pt(s, top, back), SLATE)
    m.tri(f.pt(s, top, front), f.pt(r, z, front), f.pt(s, top, back), SLATE)
    m.tri(f.pt(s-.48, z+.1, front+.04), f.pt(s+.48, z+.1, front+.04), f.pt(s, z+.68, front+.04), DARK)


def finial(m, x, y, z, h=.9):
    m.column(x, y, z-.12, .09, h, brass("6f6a50"), 5, .025)
    if m.detail:
        m.column(x, y, z+h*.3, .17, .16, brass("6f6a50"), 6)


def eaves(m, ring, z):
    for a, b in zip(ring, ring[1:]):
        f = m.wall(a, b)
        f.box(f.length/2, z-.24, f.length, .3, .3, FASCIA, -.08)


def roofs(m):
    # North wing: long east-west ridge, hipped at both ends.
    sw, se, ne, nw = (-13.6, 17.2, 28.35), (10.7, 17.2, 28.35), (10.7, 29.1, 28.75), (-13.6, 29.1, 28.75)
    w, e = (-7.9, 23.35, 35.55), (5.3, 23.35, 35.55)
    m.quad(sw, se, e, w, SLATE)
    m.quad(ne, nw, w, e, SLATE)
    m.tri(nw, sw, w, SLATE)
    m.tri(se, ne, e, SLATE)
    eaves(m, [(10.7, 29.1), (-13.6, 29.1), (-13.6, 17.2), (2, 17.2)], 28.45)
    finial(m, *w)
    finial(m, *e, 1.3)
    # South wing: hip toward Sunset, ridge running into the north roof.
    sw, se = (3.35, 1.95, 25.45), (13.5, 1.95, 25.45)
    p, q = (8.5, 7.15, 31.72), (8.5, 24.2, 31.72)
    m.tri(sw, se, p, SLATE)
    m.quad(se, (13.5, 24.2, 25.45), q, p, SLATE)
    m.quad((3.35, 24.2, 25.45), sw, p, q, SLATE)
    eaves(m, [(3.35, 16), (3.35, 1.95), (13.5, 1.95), (13.5, 17.4)], 25.5)
    finial(m, *p)
    # Northeast pavilion.
    a, b, c, d = (8, 21.4, 28.45), (19.1, 21.4, 28.45), (19.1, 29.45, 28.45), (8, 29.45, 28.45)
    p, q = (6.4, 25.42, 33.35), (15.25, 25.42, 33.35)
    m.quad(a, b, q, p, SLATE)
    m.quad(c, d, p, q, SLATE)
    m.tri(b, c, q, SLATE)
    eaves(m, [(13.4, 21.4), (19.1, 21.4), (19.1, 29.45), (10.5, 29.45)], 28.5)
    finial(m, *q)


def turret(m):
    x, y = 5, 18.6

    def ring(r, t):
        return [(x+u, y+v) for u, v in ((r, -t), (r, t), (t, r), (-t, r), (-r, t), (-r, -t), (-t, -r), (t, -r))]

    shaft = ring(2.78, 1.68)
    m.prism(shaft, 4, 36.05, STUCCO, cap=False)
    m.prism(ring(3.12, 1.86), 35.5, 36.08, FASCIA, cap=False, bottom=True)
    m.prism(ring(3.24, 1.93), 36.08, 41.1, SLATE, cap=False, roof=ring(.02, .01))
    finial(m, x, y, 41.1, .95)
    for i, f in enumerate(m.walls(shaft)):
        s = f.length/2
        wide = i % 2 == 0
        # Alternate faces are broad. The attic room glows on two of them.
        for t in ((-.62, 0, .62) if wide else (0,)):
            f.panel(s+t, 33.35, .4, 1.75, warm("b9a27c") if i in (0, 6) else PANE, .05)
        if m.detail:
            f.panel(s, 32.55, f.length, .17, TRIM, .06)
        if i in (4, 5, 6):
            for k in range(5, 10):
                f.panel(s, floor(k)+.9, .5, 1.3, PANE, .05)


def chimneys(m):
    body(m, 11.95, 3.4, 13.95, 5.75, 22.8, 27.55, None)
    m.prism([(11.95, 3.4), (13.95, 3.4), (13.95, 5.75), (11.95, 5.75)], 27.55, 28.35, STUCCO,
            roof=[(12.45, 3.85), (13.55, 3.85), (13.55, 5.3), (12.45, 5.3)])
    n = 8 if m.detail else 6
    for y in (4.15, 5.0):
        m.column(13, y, 28.3, .46, 3.85, STUCCO, n)
        m.column(13, y, 31.65, .56, .62, TRIM, n, cap=DARK)
        if m.detail:
            m.column(13, y, 30.55, .5, .7, PIERCED, n)
    m.box(7.9, 24.75, 31, 1.55, 2.1, 5.2, STUCCO, bottom=False)
    m.box(7.9, 24.75, 36.2, 1.85, 2.4, .42, TRIM, top=DARK)


def north_wing(m):
    body(m, -13.4, 17.4, 10.5, 28.9, 0, 28.4, None)
    body(m, -13.4, 16.15, 2.3, 17.4, 4, 22.8)
    body(m, -13.4, 15, 2.3, 16.15, 4, 19.7)
    body(m, -15.25, 15, -13.4, 22, 0, 22.8)
    parapet(m, [(-15.25, 22), (-15.25, 15), (-13.4, 15), (-13.4, 16.15), (2.3, 16.15)], 22.8)
    parapet(m, [(-13.4, 15), (2, 15)], 19.7)
    south = [2.1, 5, 7.9, 10.8, 13.7]
    windows(m, (-13.4, 15), (2, 15), (4, 5), south, 2)
    windows(m, (-13.4, 16.15), (2, 16.15), (6,), south, 5, tall=1.75)
    a, b = (-13.4, 17.4), (2, 17.4)
    windows(m, a, b, (7, 8), south, 3)
    for s in south[1:]:
        gablet(m, a, b, s, 28.35)
    for s in (5.6, 9.2, 12.8):
        louver(m, (-13.6, 17.2), (2, 17.2), s, 28.35, 1.17)
    # West end toward Marmont Lane.
    windows(m, (-15.25, 22), (-15.25, 15), range(1, 7), (1.9, 5.1), 4)
    a, b = (-13.4, 28.9), (-13.4, 17.4)
    windows(m, a, b, (7, 8), (2.2, 5.3, 8.4), 6)
    windows(m, a, b, range(1, 7), (1.8, 5.2), 6)
    for s in (3.7, 7.7):
        gablet(m, a, b, s, 28.35)
    for k in range(3, 9):
        p, q = ((-13.4, 27), (-13.4, 18.6)) if k == 8 else ((-13.4, 26.4), (-13.4, 22.05))
        balcony(m, p, q, k, 1.4)
    fire_stair(m, (-13.4, 26.4), (-13.4, 22.05), range(3, 8))
    # Steep lane behind the hotel. The lowest storeys sit under the real grade.
    a, b = (10.5, 28.9), (-13.4, 28.9)
    windows(m, a, b, range(2, 9), (2.4, 5.1, 7, 9.7, 12.6, 15.2, 18.4, 21.5), 1)
    for s in (5.1, 12.6, 18.4):
        gablet(m, a, b, s, 28.7)
    for s in (9, 15.6):
        louver(m, (10.7, 29.1), (-13.6, 29.1), s, 28.75, 1.18)
    for k in range(3, 9):
        for x in (2.5, -6.6):
            balcony(m, (x, 28.9), (x-3, 28.9), k)


def south_wing(m):
    body(m, 3.5, 2.1, 13.3, 21.7, 4, 25.5, None)
    body(m, 2, .9, 3.5, 15, 0, 19.7)
    body(m, 13.3, 2.1, 16.2, 15, 0, 22.8)
    body(m, 13.3, 15, 15.2, 17.8, 0, 22.8)
    body(m, 16.2, .5, 17.85, 9.3, 0, 19.7)
    body(m, 2.4, -5.7, 16.2, 2.1, 0, 22.8)
    body(m, 1.2, -5.7, 2.4, .9, 0, 19.7)
    body(m, 7.7, -7.65, 16.2, -5.7, 0, 19.7)
    parapet(m, [(2.4, .9), (2.4, -5.7), (16.2, -5.7), (16.2, 15), (15.2, 15), (15.2, 17.8)], 22.8)
    parapet(m, [(2, 15), (2, .9), (1.2, .9), (1.2, -5.7), (2.4, -5.7)], 19.7)
    parapet(m, [(7.7, -5.7), (7.7, -7.65), (16.2, -7.65), (16.2, -5.7)], 19.7)
    parapet(m, [(16.2, .5), (17.85, .5), (17.85, 9.3), (16.2, 9.3)], 19.7)
    # Lower garden rooms, the tall south front and the staggered east elevation.
    windows(m, (7.7, -7.65), (16.2, -7.65), range(6), (1.5, 4.25, 7), 3)
    windows(m, (1.2, -5.7), (7.7, -5.7), range(6), (2, 4.8), 5)
    windows(m, (2.4, -5.7), (16.2, -5.7), (6,), (2.2, 7.2, 11.7), 8)
    a, b = (16.2, -7.65), (16.2, .5)
    windows(m, a, b, range(6), (.95,), 1, .75)
    windows(m, a, b, range(7), (3.3, 6.4), 7)
    windows(m, (17.85, .5), (17.85, 9.3), range(6), (1.9, (6, 2)), 2)
    windows(m, (17.85, 9.3), (16.2, 9.3), range(6), (.8,), 2, .7)
    a, b = (16.2, 9.3), (16.2, 15)
    windows(m, a, b, range(7), ((1.1, 1), 3.15, 4.7), 4, 1.15)
    windows(m, (16.2, .5), (16.2, 9.3), (6,), (2, 6), 4)
    for k in range(3, 8):
        balcony(m, (16.2, 9.35), (16.2, 11.5), k, 1.35)
    fire_stair(m, (16.2, 9.35), (16.2, 11.5), range(3, 7))
    windows(m, (15.2, 15), (15.2, 17.8), range(7), ((1.4, 1.75),), 5)
    a, b = (13.3, 2.1), (13.3, 17.4)
    east = [5.4, 7.9, 10.4, 12.9]
    windows(m, a, b, (7,), east, 6, 1.1)
    for s in east:
        gablet(m, a, b, s, 25.45)
    for s in (6.5, 10.6):
        louver(m, (13.5, 1.95), (13.5, 17.4), s, 25.45, 1.254)
    # Court side.
    a, b = (3.5, 16), (3.5, 2.1)
    west = [2.4, 4.9, 7.4, 9.9, 12.4]
    windows(m, a, b, (6, 7), west, 1, 1.1)
    for s in west[:4]:
        gablet(m, a, b, s, 25.45)
    for s in (4.6, 8.2):
        louver(m, (3.35, 16), (3.35, 1.95), s, 25.45, 1.218)
    windows(m, (2, 15), (2, .9), range(2, 6), (2, 4.7, 7.4, 10.1, 12.6), 9, 1.15)
    windows(m, (1.2, .9), (1.2, -5.7), range(1, 6), (1.8, 4.7), 4)
    # Glazed rooftop room, with striped awnings over the terraces.
    m.box(8.7, -.55, 22.8, 7, 4.9, 2.05, PANE, top=False, bottom=False)
    for x, y in ((5.2, -3), (8.7, -3), (12.2, -3), (12.2, 0), (5.2, 0)):
        m.box(x, y, 22.8, .22, .22, 2.05, STUCCO, top=False, bottom=False)
    m.box(8.7, -.55, 24.85, 7.5, 5.4, .3, DECK)
    if m.detail:
        for i in range(13):
            m.box(5.2+i*.583, -3.31, 24.72, .29, .1, .45, DARK)
    x0, x1, n = 8.1, 15.8, 14 if m.detail else 1
    for i in range(n):
        l, r = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        color = "77736a" if n == 1 else (STUCCO, DARK)[i % 2]
        m.quad((l, -7.95, 21.55), (r, -7.95, 21.55), (r, -5.85, 22.5), (l, -5.85, 22.5), color)
        m.quad((l, -7.95, 21.25), (r, -7.95, 21.25), (r, -7.95, 21.55), (l, -7.95, 21.55), color)
    for x in (8.2, 15.7):
        m.wire((x, -7.6, 20.5), (x, -7.6, 21.65), .04, metal("6f746e"))


def northeast(m):
    body(m, 10.5, 21.6, 18.9, 29.25, 0, 28.5, None)
    body(m, 10, 17.4, 13.4, 22, 22, 29.1)
    parapet(m, [(10, 22), (10, 17.4), (13.4, 17.4), (13.4, 22)], 29.1, .85)
    body(m, 13.4, 17.8, 19.4, 21.6, 0, 22.8)
    parapet(m, [(15.2, 17.8), (19.4, 17.8), (19.4, 21.6)], 22.8)
    windows(m, (13.4, 17.4), (13.4, 21.6), (7,), ((2.3, 1.5),), 1, tall=2.4)
    windows(m, (15.2, 17.8), (19.4, 17.8), range(7), (1.1, 3), 3, 1.1)
    windows(m, (19.4, 17.8), (19.4, 21.6), range(7), (1.9,), 5)
    # Open corner loggias below the pavilion eave.
    f = m.wall((13.4, 21.6), (18.9, 21.6))
    for k in (7, 8):
        f.panel(1.6, floor(k)+.8, 1.5, 1.7, DARK, .05)
        f.arch(4.3, floor(k)+.8, 1.5, 1.75, DARK, .05, 8 if m.detail else 4)
        if m.detail:
            for s in (1.6, 4.3):
                f.panel(s, floor(k)+.62, 1.8, .16, TRIM, .09)
    a, b = (18.9, 21.6), (18.9, 29.25)
    windows(m, a, b, range(9), (1.5, 4, 6.3), 2)
    for k in (3, 4, 5, 6, 7):
        balcony(m, (18.9, 24.2), (18.9, 27), k)
    # The gabled bay rises above the northern eave.
    body(m, 10.7, 29.25, 14.8, 30.8, 0, 28.6, None)
    y0, y1, x0, x1, x, z, top = 27.2, 30.8, 10.7, 14.8, 12.75, 28.6, 31.05
    m.tri((x1, y1, z), (x0, y1, z), (x, y1, top), STUCCO)
    m.quad((x0-.1, y1+.1, z), (x0-.1, y0, z), (x, y0, top), (x, y1+.1, top), SLATE)
    m.quad((x1+.1, y0, z), (x1+.1, y1+.1, z), (x, y1+.1, top), (x, y0, top), SLATE)
    windows(m, (14.8, 30.8), (10.7, 30.8), range(2, 9), (1.1, 3), 4, 1.1)
    windows(m, (18.9, 29.25), (14.8, 29.25), range(2, 9), (2,), 3)


def arcade(m, a, b, deck, n):
    """Pointed openings of the garden loggia."""
    f = m.wall(a, b)
    step = f.length/n
    f.box(f.length/2, deck-.5, f.length, .34, .5, STUCCO, -.17, TRIM)
    for i in range(n+1):
        f.box(min(max(i*step, .18), f.length-.18), 4.2, .36, .36, deck-4.7, STUCCO, -.18)
    if m.detail:
        for i in range(n):
            l, r, c, z = i*step+.18, (i+1)*step-.18, (i+.5)*step, deck-.5
            m.tri(f.pt(l, z-1.15, -.05), f.pt(c, z, -.05), f.pt(l, z, -.05), STUCCO)
            m.tri(f.pt(r, z-1.15, -.05), f.pt(r, z, -.05), f.pt(c, z, -.05), STUCCO)


def court(m):
    m.prism(COURT, 0, 4.2, STUCCO, cap=PAVING)
    if m.detail:
        for a, b in list(zip(COURT, COURT[1:]))[:3]:
            f = m.wall(a, b)
            f.box(f.length/2, 4.2, f.length, .25, .75, STUCCO, -.13, TRIM)
    # Roofed walks on three sides, and an awning over the southern tables.
    m.box(-14.2, 5.9, 8.45, 2.7, 12.9, .28, DECK)
    arcade(m, (-12.85, -.5), (-12.85, 12.3), 8.45, 5)
    m.box(.1, 7.6, 8.05, 3.8, 9.2, .28, DECK)
    arcade(m, (-1.8, 12.2), (-1.8, 3), 8.05, 4)
    body(m, -15.4, 12.35, -7.2, 15, 4.2, 11.9)
    body(m, -7.2, 12.35, 2, 15, 4.2, 9)
    f = m.wall((-12.8, 12.35), (-1.8, 12.35))
    for i in range(4):
        s = 1.4+i*2.72
        lit = i in (1, 2)
        f.arch(s, 4.3, 1.9, 3.1, warm("bda47d") if lit else PANE, .06, 8 if m.detail else 4)
    m.quad((-10.4, -5, 8.95), (1, -5, 8.95), (1, 2.7, 7.65), (-10.4, 2.7, 7.65), "c9c7bd")
    m.quad((1, -5, 8.93), (-10.4, -5, 8.93), (-10.4, 2.7, 7.63), (1, 2.7, 7.63), "c9c7bd")
    for x, y, z in ((-10.2, -4.8, 8.9), (.8, -4.8, 8.9), (-10.2, 2.5, 7.65), (.8, 2.5, 7.65)):
        m.box(x, y, 4.2, .14, .14, z-4.2, metal("7a7b70"), top=False, bottom=False)
    m.box(-7.3, 7.4, 4.2, 5.4, 5.4, .1, leaf("6f8052"), bottom=False)
    for x, y, h in ((-9.1, 9.2, 3.3), (-5.5, 9, 3), (-9, 5.6, 2.9), (-5.4, 5.5, 3.4)):
        m.tree(x, y, 4.25, h)
    for x, y in ((-7.3, 4), (-3, 1), (-7.6, -1.4)):
        m.light(x, y, 6.2, 5.5, "ffc27d", x == -7.3)


def garden(m):
    m.tree(-3.2, -7.4, 0, 13.3)
    for x, y, h in ((17.3, 11.9, 3.6), (17, 16, 4.2), (19.5, 30.2, 4.4), (-10.9, -5.8, 3.6)):
        m.tree(x, y, 0, h)
    for x, y in ((5.6, -7.9), (17.35, -5.2), (17.3, 13.8)):
        m.tree(x, y, 0, 5.2, "palm")
    m.light(4.5, -7.2, 3, 7, "ffc27d")
    m.light(17.6, 13, 3, 6, "ffc27d")


def build(m):
    court(m)
    north_wing(m)
    south_wing(m)
    northeast(m)
    roofs(m)
    turret(m)
    chimneys(m)
    garden(m)
