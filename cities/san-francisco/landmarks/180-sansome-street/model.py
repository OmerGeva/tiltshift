"""180 Sansome Street. Local metres, long axis square to Sansome. See source.json."""
from zlib import crc32
from art import glass, metal, window, edges

PLACE = dict(name="180 Sansome Street", at=[-122.4005983, 37.791933], angle=9,
             group="building", view=[-3, 2, 36, 18.4, 42, 146], detail=54,
             replace=[[(-15.6, -6.9), (-12.7, -6.9), (-12.7, -14.4), (14.9, -14.2),
                       (15, 13.5), (-15.4, 14.1)]])

PANEL, BAND, CORE, STONE = "d9cfbf", "c3b8a7", "bdb4a6", "cdc2b1"
SOFFIT, ROOF, DECK = "a59c8f", "dedbd2", "aaa79f"
DARK, FRAME = glass("35586b"), metal("3a3a38")
LIT = (window("5f6b69"), window("6b7069"), window("57666a"))

BASE, STOREY, FLOORS = 11.1, 3.7, 16      # first office floor, estimated floor pitch
PARAPET, WALK, CROWN, PENT = 72.3, 70.8, 78.0, 76.8
W, E, S, N = -16.1, 5.9, -7.7, 14.6       # overhanging office shaft
CW, CE, CS = -12.9, 3.4, -14.7            # service core
GLASS_H, SILL, CORNER, SLIT = 2.5, .65, 3., 1.15


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(wall, a, b, z, h, tint, out, back=0, ends=True):
    """A projecting panel, without the hidden face against the building."""
    q, m = wall.pt, wall.model
    m.quad(q(a, z, out), q(b, z, out), q(b, z+h, out), q(a, z+h, out), tint)
    m.quad(q(a, z+h, out), q(b, z+h, out), q(b, z+h, back), q(a, z+h, back), tint)
    m.quad(q(a, z, back), q(b, z, back), q(b, z, out), q(a, z, out), tint)
    if ends:
        m.quad(q(a, z, back), q(a, z, out), q(a, z+h, out), q(a, z+h, back), tint)
        m.quad(q(b, z, out), q(b, z, back), q(b, z+h, back), q(b, z+h, out), tint)


def occupied(face, floor, bay):
    """The same few rooms are lit in both levels of detail."""
    k = crc32(f"sansome/{face}/{floor}/{bay}".encode())
    return LIT[k // 100 % 3] if k % 100 < 19 else None


def bays(length):
    """Broad corner glass, then five slits between six precast piers."""
    pier = (length-2*CORNER-5*SLIT)/6
    slits = [(CORNER+pier+i*(pier+SLIT), CORNER+pier+i*(pier+SLIT)+SLIT) for i in range(5)]
    return [(0, CORNER)] + slits + [(length-CORNER, length)]


def facade(m, name, wall, openings):
    piers = [(a[1], b[0]) for a, b in zip(openings, openings[1:])]
    top = BASE+STOREY*FLOORS
    for i, (a, b) in enumerate(openings):
        if not m.detail:
            wall.panel((a+b)/2, BASE, b-a, top-BASE, DARK, .03)
        for f in range(FLOORS):
            tint = occupied(name, f, i)
            if m.detail or tint:
                wall.panel((a+b)/2, BASE+f*STOREY+SILL, b-a, GLASS_H, tint or DARK, .06)
    for f in range(FLOORS+1):
        z = BASE+f*STOREY-(STOREY-SILL-GLASS_H)
        h = STOREY-GLASS_H
        if f == 0:
            z, h = BASE, SILL
        elif f == FLOORS:
            h = top-z
        if m.detail:
            slab(wall, 0, wall.length, z, h, BAND, .2, ends=False)
        else:
            wall.panel(wall.length/2, z, wall.length, h, BAND, .2)
    for a, b in piers:
        if m.detail:
            for f in range(FLOORS):
                slab(wall, a, b, BASE+f*STOREY+.16, STOREY-.32, PANEL, .36)
        else:
            wall.panel((a+b)/2, BASE, b-a, top-BASE, PANEL, .32)


def podium(m):
    main = [(-15.6, -7.1), (15.2, -7.1), (15.2, 13.8), (5.4, 14.1), (-15.6, 14.1)]
    m.prism(main, -1.5, 8.4, STONE, cap=DECK)
    m.prism(rect(CE, CS, 15.2, -7.1), -1.5, 12.5, CORE, cap=DECK)
    m.prism(rect(CW, CS, CE, -7.1), -1.5, CROWN-1, CORE, cap=ROOF)
    west = m.wall((-15.6, 14.1), (-15.6, -7.1))
    pine = m.wall((5.4, 14.1), (-15.6, 14.1))
    annex = m.wall((15.2, 13.8), (5.4, 14.1))
    core = m.wall((CW, -7.1), (CW, CS))
    south = m.wall((-15.6, -7.1), (CW, -7.1))
    for w in (west, pine, annex, core, south):
        slab(w, 0, w.length, 8.45, .75, PANEL, .45, -.3)
    # Terrace edge towards the neighbouring tower.
    m.box(15., 3.35, 8.4, .4, 20.9, .8, STONE)
    # Two glazed entrances and their canopies. No lettering.
    for wall, s in ((west, 12.6), (pine, 10.8)):
        wall.panel(s, .1, 8.8, 5.9, DARK, .07)
        wall.panel(s-.2, .4, 4.6, 2.6, window("7d7060"), .11)
        slab(wall, s-3.1, s+3.1, 5.15, .28, FRAME, 1.)
        if m.detail:
            for d in (-4.4, -2.3, 0, 2.3, 4.4):
                slab(wall, s+d-.07, s+d+.07, .1, 5.9, FRAME, .2)
            for z in (3.05, 5.95):
                slab(wall, s-4.4, s+4.4, z, .13, FRAME, .18)
        m.light(*wall.pt(s, 4.7, 1.4), 5, "ffc98d")
    # Garage and slot windows on the Pine Street extension.
    annex.panel(2.4, 0, 3.7, 3.7, metal("a8987f"), .06)
    for s in (5.5, 7.1, 8.7):
        annex.panel(s, 1.1, .75, 2.5, DARK, .06)
    # Service door below the core, with its thin projecting canopy.
    core.panel(3.6, 0, 1.9, 3.7, DARK, .06)
    slab(core, .7, 6.5, 5, .3, FRAME, 2.6)
    if m.detail:
        core.panel(3.1, 6.1, 1.2, 1.5, DARK, .06)
        for w in (west, pine, annex, core):
            n = round(w.length/2.9)
            for i in range(n):
                s = w.length*(i+.5)/n
                slab(w, s-.22, s+.22, 8.05, .4, BAND, .42)
        for w, gaps in ((west, (12.6, 4.6)), (pine, (10.8, 4.6)), (annex, (9, 0)), (core, (9, 0))):
            n = round(w.length/1.9)
            for i in range(1, n):
                s = w.length*i/n
                z = 6.15 if abs(s-gaps[0]) < gaps[1] or w in (annex, core) else 0
                w.panel(s, z, .05, 8-z, SOFFIT, .025)
            if w in (west, pine):
                w.panel(w.length/2, 6.1, w.length, .05, SOFFIT, .022)


def shaft(m):
    # Shadowed ribbon window and the sloping underside of the overhang.
    m.sides(rect(-14.2, -6, 4, 12.7), 8.4, rect(-14.2, -6, 4, 12.7), 10.2, DARK)
    ring = rect(W, S, E, N)
    m.sides(rect(-14.4, -6.2, 4.2, 12.9), 10.1, ring, BASE, SOFFIT)
    m.cap(rect(-14.4, -6.2, 4.2, 12.9)[::-1], 10.1, SOFFIT)
    top = BASE+STOREY*FLOORS
    m.sides(ring, BASE, ring, top, BAND)
    crown = rect(W-.36, S-.36, E+.36, N+.36)
    inner = rect(W+.35, S+.35, E-.35, N-.35)
    m.sides(crown, top, crown, PARAPET, PANEL)
    m.cap(crown[::-1], top, PANEL, [ring])
    m.cap(crown, PARAPET, PANEL, [inner[::-1]])
    m.sides(inner[::-1], WALK, inner[::-1], PARAPET, BAND)
    m.cap(inner, WALK, DECK)
    for name, a, b in (("sansome", (W, N), (W, S)), ("pine", (E, N), (W, N)),
                       ("east", (E, S), (E, N))):
        wall = m.wall(a, b)
        facade(m, name, wall, bays(wall.length))
    # The corner glass turns the south edge and meets the blank core.
    for name, a, b in (("southwest", (W, S), (CW, S)), ("southeast", (CE, S), (E, S))):
        wall = m.wall(a, b)
        facade(m, name, wall, [(0, wall.length)])
    if m.detail:
        for x in (W, E):
            for y in (S, N):
                for f in range(FLOORS):
                    m.box(x, y, BASE+f*STOREY+SILL, .2, .2, GLASS_H, FRAME, top=False, bottom=False)


def roof(m):
    # One mechanical storey joins the rooftop enclosure to the service core.
    pent = rect(CW, -7.1, CE, 11.9)
    m.sides(pent, WALK, pent, CROWN-1, CORE)
    whole = rect(CW, CS, CE, 11.9)
    inner = rect(CW+.45, CS+.45, CE-.45, 11.45)
    m.sides(whole, CROWN-1, whole, CROWN, CORE)
    m.cap(whole, CROWN, PANEL, [inner[::-1]])
    m.sides(inner[::-1], PENT, inner[::-1], CROWN, BAND)
    m.cap(rect(CW+.45, -5.2, CE-.45, 11.45), PENT, ROOF)
    m.prism(rect(CW+.45, CS+.45, CE-.45, -5.2), PENT, CROWN-.12, PANEL, cap=ROOF)
    m.box(-7.4, -4.6, PENT, 2.8, 1.2, 2.1, metal("86705a"))
    m.column(-4.8, 3.5, PENT, .5, .5, BAND, 8)
    m.column(-4.8, 3.5, PENT+.5, .17, 90.9-PENT-.5, metal("e3e4e0"), 6, upper=.08)
    # Open landings step up the Sansome side of the core.
    wall = m.wall((CW, -8.06), (CW, CS))
    for f in range(FLOORS+1):
        z = BASE+f*STOREY+.3
        if z+2.4 > CROWN-1:
            continue
        wall.panel(2.3, z, 1.9, 2.35, glass("454540"), .05)
        if m.detail:
            slab(wall, 1.35, 3.25, z+.85, .09, FRAME, .12)
            slab(wall, 1.25, 3.35, z-.14, .14, BAND, .16)
    if m.detail:
        back = m.wall((CW, CS), (CE, CS))
        for f in range(6, FLOORS+2, 2):
            back.panel(back.length/2, BASE+f*STOREY, back.length, .06, SOFFIT, .025)


def build(m):
    podium(m)
    shaft(m)
    roof(m)
