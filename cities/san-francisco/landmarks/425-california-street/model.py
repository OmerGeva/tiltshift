"""425 California Street, San Francisco. Original massing in local metres.

The local axes follow the street grid: +x toward Sansome, +y toward California.
Planes, bay spacing and roof heights come from public laser returns. The floor
grid, glazing, base and colours are drawn by eye. See source.json.
"""
from art import ashlar, edges, glass, metal, warm

PLACE = dict(name="425 California Street", at=[-122.4013602, 37.7928182], angle=9.155,
             group="building", order=99, view=[0, 0, 58, 18.1, 56, 318], detail=54,
             # The survey footprint alone. Its neighbours touch it on two sides.
             replace=[[(-12.99, -12.09), (-13.28, 11.86), (-11.46, 11.87), (-11.38, 12.37),
                       (13.14, 12.37), (13.07, -12.54), (-11.52, -12.42), (-11.46, -12.03)]])

W, E, S, N = -13.6, 12.85, -13.35, 11.45      # main wall planes
BASE, STEP, FLOORS = 9.75, 3.86, 24           # two-storey base, then 24 office floors
BAYTOP, ROOF, TOP = 102.4, 109.0, 110.0
BAY, OUT = 2.4, .65

SKIN = glass("3d5668")        # flush glass between the bays
FRONT = glass("5b7a90")       # bay fronts catch more sky
CHEEK = glass("171d22")       # bay sides read almost black
SPANDREL = glass("4a677b")
FRAME = metal("6c7980")
GRANITE = "2c3033"
BRONZE = metal("a5854a")
CONCRETE = ashlar("cfc8b8")
ROOM = ("ffd394", "f3dcb0", "ffc983")


def occupied(face, bay, floor):
    """A repeatable scatter of rooms still in use, about one in five."""
    n = (face * 71 + bay * 37 + floor * 101 + bay * floor * 13 + 19) * 2654435761 % 2**32
    return (n >> 11) % 5 == 0


def bayed(m, face, a, b, centres, first=0):
    """One glazed front. Bays hang from the main plane and stop below the crown."""
    w = m.wall(a, b)
    low = BASE + first * STEP
    for i, s in enumerate(centres):
        l, r = s - BAY / 2, s + BAY / 2
        for p, q, t in ((w.xy(l), w.xy(l, OUT), CHEEK), (w.xy(l, OUT), w.xy(r, OUT), FRONT),
                        (w.xy(r, OUT), w.xy(r), CHEEK)):
            m.quad((*p, low), (*q, low), (*q, BAYTOP), (*p, BAYTOP), t)
        lid = [w.xy(l), w.xy(l, OUT), w.xy(r, OUT), w.xy(r)]
        m.cap(lid, BAYTOP, FRAME)
        m.quad(*[(*p, low) for p in lid[::-1]], GRANITE)
        # Bronze louvres fill the crown directly above every bay.
        w.panel(s, BAYTOP + .15, BAY - .3, 4.1, BRONZE, .06)
        for f in range(first, FLOORS):
            z = BASE + f * STEP
            if occupied(face, i, f):
                # One of the two lights, the same room near and far.
                side = -1 if (f + i) % 2 else 1
                w.panel(s + side * .56, z + 1.55, .98, 2.02,
                        warm(ROOM[(f + i) % 3]), OUT + .05)
        if not m.detail:
            continue
        for f in range(first, FLOORS):
            z = BASE + f * STEP
            w.panel(s, z + .08, BAY - .16, 1.32, SPANDREL, OUT + .04)
            w.panel(s, z + 1.42, BAY, .1, FRAME, OUT + .07)
            w.panel(s, z - .05, BAY, .1, FRAME, OUT + .07)
            w.panel(s, z + 1.52, .07, STEP - 1.57, FRAME, OUT + .07)
        for e in (l + .05, r - .05):
            w.panel(e, low, .1, BAYTOP - low, FRAME, OUT + .09)
        for k in range(1, 6):
            w.panel(s, BAYTOP + .15 + k * .68, BAY - .3, .09, metal("7c6437"), .1)
    if m.detail:
        # Floor lines and end trims of the flush glass, one strip per gap.
        stops = [0] + [v for s in centres for v in (s - BAY / 2, s + BAY / 2)] + [w.length]
        for l, r in zip(stops[::2], stops[1::2]):
            if r - l < .3:
                continue
            for f in range(first, FLOORS + 2):
                w.panel((l + r) / 2, BASE + f * STEP + 1.42, r - l, .08, FRAME, .05)
                if f < FLOORS:
                    w.panel((l + r) / 2, BASE + f * STEP, r - l, .08, FRAME, .05)
        for s in centres:
            for e in (s - BAY / 2 + .06, s + BAY / 2 - .06):
                w.panel(e, BAYTOP, .1, TOP - BAYTOP, FRAME, .12)


def storefront(m, a, b, piers):
    """Dark stone frame with tall two-storey glass set between its piers."""
    w = m.wall(a, b)
    for l, r in zip(piers, piers[1:]):
        s, wide = (l + r) / 2, r - l - 1.35
        w.panel(s, .55, wide, 7.75, glass("4c6068"), .05)
        # A plain fascia divides the two floors. It carries no lettering.
        w.panel(s, 5.0, wide, .75, metal("41494f"), .12)
        w.panel(s - wide * .3, 5.95, wide * .28, 2.1, warm("f2d7a6"), .1)
        w.panel(s + wide * .18, .75, wide * .3, 3.0, warm("eec88f"), .1)
        if m.detail:
            for t in (-1 / 6, 1 / 6):
                w.panel(s + wide * t, .55, .13, 7.75, FRAME, .16)
            for z in (.45, 8.25):
                w.panel(s, z, wide + .2, .13, FRAME, .16)
    if m.detail:
        for s in piers:
            s = min(max(s, .62), w.length - .62)
            w.box(s, -.6, 1.15, .3, BASE + .4, GRANITE, .1)


def roof(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W + .35, S + .35), (E - .35, S + .35), (E - .35, N - .35), (W + .35, N - .35)]
    m.cap(ring, TOP, metal("bfc0bb"), [inner[::-1]])
    for p, q in edges(inner[::-1]):
        m.quad((*p, ROOF), (*q, ROOF), (*q, TOP), (*p, TOP), "b7b6ae")
    # Pale walkway around a gravel field.
    field = [(W + 2.3, S + 2.3), (E - 2.2, S + 2.3), (E - 2.2, N - 2.2), (W + 2.3, N - 2.2)]
    m.cap(inner, ROOF, "c3c2b9", [field[::-1]])
    m.cap(field, ROOF, "a3a199")
    # Low plant. The laser survey finds no penthouse here.
    pale, dark = metal("d0d2ce"), metal("777e80")
    m.box(-12.3, 2.2, ROOF, 1.7, 5.0, 3.3, pale)
    m.box(-9.6, .8, ROOF, 2.0, 2.4, 1.1, "d8d5c9")
    m.box(-3.4, -7.4, ROOF, 1.5, 8.0, 2.7, pale, .06)
    m.box(8.0, 3.4, ROOF, .9, 5.4, 2.1, dark, .12)
    m.box(5.9, -8.4, ROOF, 1.2, 4.4, 1.9, dark)
    m.column(-12.6, -11.5, ROOF, .16, 14.0, metal("b9bcba"), 6, .07)
    if m.detail:
        m.box(-12.6, -11.5, ROOF, 1.1, 1.1, 1.5, dark)
        for y in (-9.2, -6.0):
            m.box(-3.4, y, ROOF + 1.2, 3.4, .5, .9, pale)
        # Two bent window-washing arms.
        for path in ([(1.2, -6.0, ROOF), (1.3, -5.6, 113.2), (2.6, -4.4, 113.8), (4.4, -4.0, 113.6)],
                     [(5.9, 7.4, ROOF), (6.2, 7.2, 113.0), (7.6, 6.0, 113.6), (8.4, 4.2, 113.1)]):
            m.rail(path, .22, dark, 5)
        # The guide track crosses the gravel between the two arms.
        for a, b in (((-7.6, 3.6), (6.2, 6.4)), ((-6.2, 2.4), (2.6, -4.2))):
            m.beam((*a, ROOF + .12), (*b, ROOF + .12), .12, "cbc8bb", 4)
        for x, y in ((-9.5, -9.6), (-8.0, 6.0), (9.0, -3.6), (2.6, 8.0)):
            m.column(x, y, ROOF, .35, .8, dark, 8)


def build(m):
    # Tower shell. The west side is a pale party wall that turns both corners.
    turn = 1.75
    skin = [(W + turn, S), (E, S), (E, N), (W + turn, N)]
    for (p, q), tint in zip(list(edges(skin))[:3], (SKIN,) * 3):
        m.quad((*p, BASE), (*q, BASE), (*q, TOP), (*p, TOP), tint)
        m.quad((*p, -3), (*q, -3), (*q, BASE), (*p, BASE), GRANITE)
    for p, q in (((W + turn, N), (W, N)), ((W, N), (W, S)), ((W, S), (W + turn, S))):
        m.quad((*p, -3), (*q, -3), (*q, TOP), (*p, TOP), CONCRETE)

    # Survey bay positions, measured along each wall in its walking direction.
    bayed(m, 0, (E, S), (E, N), [y - S for y in (-10.80, -6.87, -2.92, 1.05, 4.98, 8.90)])
    bayed(m, 1, (E, N), (W + turn, N), [E - x for x in (10.27, 6.35, 2.42, -1.45, -5.35, -9.30)])
    # 241 Sansome covers the lower south wall.
    bayed(m, 2, (W + turn, S), (E, S), [x - W - turn for x in (-9.30, -5.35, -1.45, 2.42, 6.35, 10.27)], 12)

    storefront(m, (E, S), (E, N), [.1, 8.3, 16.5, 24.7])
    storefront(m, (E, N), (W + turn, N), [.1, 8.2, 16.4, 24.6])

    # A stack of dark openings wraps the northwest corner above 433 California.
    west, north = m.wall((W, N), (W, S)), m.wall((W + turn, N), (W, N))
    for f in range(FLOORS):
        z = BASE + f * STEP
        if z > 48:
            west.panel(.85, z + 1.1, 1.2, 2.3, glass("20272b"), .05)
        north.panel(turn * .55, z + 1.1, 1.2, 2.3, glass("20272b"), .05)
    if m.detail:
        for z in range(56, 108, 8):
            west.panel(west.length / 2 + 1, z, west.length - 2.4, .07, "a8a294", .03)
    roof(m)
