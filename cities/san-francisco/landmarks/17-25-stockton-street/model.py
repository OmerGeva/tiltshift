"""17-25 Stockton Street. Local metres, +X toward Stockton, +Y toward O'Farrell. See source.json.

A 1910 store block behind two later fronts: a painted bay with a fire escape
to the south, and a tall blank metal screen above a canopy to the north.
"""
from art import glass, metal, warm

W, S, E, N = -11.9, -10.95, 12.95, 11.0
SPLIT = -1.9                       # the blank blade sign stands between the two fronts
ROOF, KERB, TOP = 14.4, 15.1, 18.25
BASE = -2.2
MASK = [(-11.7, -10.6), (12.9, -10.6), (12.8, 10.8), (-11.4, 10.8), (-12.1, 5.4), (-12.1, 2.8),
        (-14.2, 2.7), (-14.1, -7.0), (-11.3, -7.0)]

PLACE = dict(name="17-25 Stockton Street", at=[-122.4065525, 37.7860429], angle=8.7,
             group="building", view=[3, 0, 9, 19.55, 47, 296], detail=54, replace=[MASK])

PAINT, TRIM, INFILL = "dcdad2", "e8e6df", "c9c6bd"
SCREEN, SEAM, RIB = "b3bdc5", "95a0a9", "a7b2bb"
BLADE = "d0d4d5"
SOUTH, NORTH, REAR = "bcc6cd", "d9cfca", "cfccc4"
DECK, MEMBRANE, CAP = "dddcd7", "c0c4c9", "eceae5"
PLANT, DARK, STEEL = "b7bcbe", metal("4f575c"), "c5c8c8"
PANE, SHOP = glass("46565f"), glass("2c363c")
ROOM = warm("f0c78c")


def block(m, x0, y0, z0, x1, y1, z1, tint, faces="ewnst", top=None):
    """Axis-aligned solid with only the named faces: e, w, n, s, t(op), b(ottom)."""
    v = {"e": ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)),
         "w": ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)),
         "n": ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)),
         "s": ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)),
         "t": ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
         "b": ((x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0))}
    for f in faces:
        m.quad(*v[f], top if f == "t" and top else tint)


def face(m, x, y0, y1, z0, z1, tint):
    """One vertical panel looking toward Stockton Street."""
    m.quad((x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1), tint)


def shell(m):
    # Party walls, rear wall and west wing. Low neighbours leave much of these in view.
    x = E-.95
    block(m, W, S, BASE, x, S+.4, KERB, SOUTH, "snwt", CAP)
    block(m, W, N-.4, BASE, x, N, KERB, NORTH, "snwt", CAP)
    block(m, W, S+.4, BASE, W+.7, -7.9, KERB, REAR, "ewt", CAP)
    block(m, W, 5.4, BASE, W+.7, N-.4, KERB, REAR, "ewst", CAP)
    block(m, W, -7.5, ROOF-.2, W+.5, 2.6, ROOF+.12, CAP, "ewt")
    # Side returns close the party walls up to the street front.
    m.quad((x, S, BASE), (E, S, BASE), (E, S, ROOF-.3), (x, S, ROOF-.3), PAINT)
    m.quad((E, N, BASE), (x, N, BASE), (x, N, ROOF-.3), (E, N, ROOF-.3), NORTH)
    m.quad((W, S, ROOF), (x, S, ROOF), (x, N, ROOF), (W, N, ROOF), DECK)
    w = -14.75
    m.quad((w, -7.9, ROOF), (W, -7.9, ROOF), (W, 2.8, ROOF), (w, 2.8, ROOF), DECK)
    block(m, w, -7.5, BASE, w+.5, 2.8, 15.4, REAR, "ewnt", CAP)
    block(m, w, -7.9, BASE, W+.7, -7.5, KERB, REAR, "snet", CAP)
    block(m, w, -8.0, ROOF, w+1, -7.2, 16.55, REAR)
    block(m, w+.5, 2.4, BASE, W, 2.8, KERB, REAR, "snt", CAP)


def roof(m):
    # The low hipped membrane roof that fills the middle of the block.
    a, b, c, d, z, r = -5.1, -10.55, 6.2, 9.9, ROOF+.03, 16.5
    s, n, x = -6.0, 3.4, .5
    m.quad((c, b, z), (c, d, z), (x, n, r), (x, s, r), MEMBRANE)
    m.quad((a, d, z), (a, b, z), (x, s, r), (x, n, r), MEMBRANE)
    m.tri((a, b, z), (c, b, z), (x, s, r), MEMBRANE)
    m.tri((c, d, z), (a, d, z), (x, n, r), MEMBRANE)
    # Stair bulkhead with a sloping top.
    p, q, lo, hi, mid = 4.5, 6.4, 3.4, 8.9, 5.0
    h, k = 17.2, 14.75
    for u, flip in ((q, False), (p, True)):
        ring = [(u, lo, ROOF), (u, hi, ROOF), (u, hi, k), (u, mid, h), (u, lo, h)]
        ring = ring[::-1] if flip else ring
        for i in (1, 2, 3):
            m.tri(ring[0], ring[i], ring[i+1], CAP)
    block(m, p, lo, ROOF, q, hi, h, CAP, "s")
    m.quad((p, lo, h), (q, lo, h), (q, mid, h), (p, mid, h), CAP)
    m.quad((p, mid, h), (q, mid, h), (q, hi, k), (p, hi, k), CAP)
    m.quad((p+.3, mid+.2, h-.05), (q-.3, mid+.2, h-.05), (q-.3, hi-.3, k+.18), (p+.3, hi-.3, k+.18), MEMBRANE)
    # Plant along the west side, with ducts running back to the wing.
    block(m, -12.5, 2.6, ROOF-.1, -9.6, 5.3, 16.1, PLANT)
    block(m, -11.4, 5.3, ROOF, -9.5, 6.9, 16.05, PLANT)
    block(m, -11.5, -.1, ROOF, -10.1, 2.6, 16.0, PLANT)
    units = ((-7.6, 5.4, -5.0, 7.2, 15.8), (-7.7, 0, -5.1, 1.9, 15.8), (-8.0, -7.9, -5.5, -5.9, 15.35))
    for x0, y0, x1, y1, t in units:
        block(m, x0, y0, ROOF, x1, y1, t, PLANT)
    block(m, -10.1, .2, ROOF+.4, -7.7, 1.2, 15.45, STEEL, "nst")
    block(m, -9.5, 5.7, ROOF+.4, -7.6, 6.7, 15.5, STEEL, "nst")
    if m.detail:
        for x0, y0, x1, y1, t in units:
            m.column((x0+x1)/2-.55, (y0+y1)/2, t, .5, .14, DARK, 10)
            m.column((x0+x1)/2+.65, (y0+y1)/2, t, .5, .14, DARK, 10)
            face(m, x1+.03, y0+.25, y1-.25, ROOF+.3, t-.25, DARK)
        for i in range(12):                         # pipe supports at the foot of the slope
            block(m, -5.55, -8.6+i*1.45, ROOF, -5.25, -8.3+i*1.45, ROOF+.22, DARK)
        for y in (-4.7, 1.0):
            block(m, -13.6, y-.4, ROOF, -12.7, y+.4, 15.15, PLANT)
        for x, y in ((2.6, 6.1), (9, -4.6), (8.4, 4.5)):
            m.column(x, y, ROOF, .13, .9, STEEL, 6)


def parapet(m):
    """The street wall stands almost four metres above the roof on raking braces."""
    x = E-.9
    block(m, x, S, ROOF-.3, E, SPLIT, TOP, PAINT, "ewst", CAP)
    block(m, x, SPLIT, ROOF-.3, E, N, TOP, NORTH, "nwt", CAP)
    block(m, 9.4, N-.4, KERB, x, N, 18.1, NORTH, "nswt", CAP)
    block(m, 7.9, N-.4, KERB, 9.4, N, 16.9, NORTH, "nswt", CAP)
    for y in (-10.3, -6.8, -3.1, 2.3, 6.2):
        m.beam((9.4, y, ROOF), (x+.05, y, 17.1), .1, STEEL, 5 if m.detail else 3)
    m.beam((9.9, 10.5, 17.4), (x+.05, 8.6, 17.4), .1, STEEL, 5 if m.detail else 3)


def screen(m):
    """Blank metal cladding, canopy and shopfront of 19-25 Stockton."""
    x, foot = E+.1, 3.7
    block(m, E-.6, SPLIT, foot, x, N, TOP, SCREEN, "enb")
    m.quad((E, SPLIT, TOP+.02), (x, SPLIT, TOP+.02), (x, N, TOP+.02), (E, N, TOP+.02), CAP)
    rows = 7
    for i in range(1, rows):
        z = 4.02+(TOP-4.02)*i/rows
        face(m, x+.03, SPLIT+.2, N, z-.04, z+.04, SEAM)
    if m.detail:
        n = 34
        for i in range(n):                          # shallow vertical corrugation
            y = SPLIT+.35+(N-SPLIT-.5)*i/(n-1)
            face(m, x+.018, y-.05, y+.05, 4.05, TOP-.03, SEAM if i % 11 == 5 else RIB)
    block(m, E-.3, -2.3, 3.72, 14.42, N, 4.02, STEEL, "enstb", CAP)
    if m.detail:
        face(m, 14.45, -2.25, N-.05, 3.84, 3.9, SEAM)
    # Four openings between square posts, one of them a deep entry.
    back = E-.65
    for y0, y1 in ((SPLIT-.3, -1.5), (1.1, 1.5), (4.6, 5.0), (7.5, 7.9), (10.3, N)):
        block(m, back, y0, BASE, E-.05, y1, foot, TRIM, "es" if y1 == N else "ens")
    for y0, y1 in ((-1.5, 1.1), (5.0, 7.5)):
        block(m, back, y0, BASE, back+.2, y1, .75, INFILL, "et")
        face(m, back, y0, y1, .75, foot, SHOP)
    face(m, back+.05, -1.3, .1, .95, 3.0, ROOM)
    deep = E-2.7
    face(m, deep, 1.5, 4.6, BASE, foot, SHOP)
    face(m, deep+.05, 3.2, 4.3, .35, 2.7, ROOM)
    block(m, deep, 1.4, BASE, back, 1.5, foot, INFILL, "n")
    block(m, deep, 4.6, BASE, back, 4.7, foot, INFILL, "s")
    m.quad((deep, 1.5, .3), (E, 1.5, .12), (E, 4.6, .24), (deep, 4.6, .3), "a9a7a1")
    face(m, back+.15, 7.9, 10.3, BASE, foot, metal("a2a6a6"))
    if m.detail:
        for i in range(12):
            z = .5+i*.27
            face(m, back+.17, 7.9, 10.3, z, z+.05, metal("7f8586"))
        for y in (-.2, 6.25):
            face(m, back+.08, y-.05, y+.05, .75, foot, STEEL)
        for y0, y1 in ((-1.5, 1.1), (5.0, 7.5)):
            face(m, back+.08, y0, y1, 2.95, 3.03, STEEL)
        for y in (2.3, 3.05, 4.4):
            face(m, deep+.1, y-.05, y+.05, .3, foot, STEEL)
    # Blank blade sign.
    block(m, E, -2.1, 4.02, 14.42, -1.7, 18.1, BLADE, "enst")


def window(m, z0, z1, room):
    y0, y1, x = -5.95, -3.0, E-.32
    face(m, x, y0, y1, z0, z1, PANE)
    if room is not None:
        w = (y1-y0)/3
        face(m, x+.03, y0+w*room+.08, y0+w*(room+1)-.08, z0+.12, z1-.12, ROOM)
    if m.detail:
        for i in range(4):
            y = y0+(y1-y0)*i/3
            face(m, x+.07, y-.05, y+.05, z0, z1, TRIM)
        for z in (z0+.04, z1-.55, z1-.05):
            face(m, x+.07, y0, y1, z-.04, z+.04, TRIM)


def painted(m):
    """The narrow bay of 17 Stockton: blocked opening, windows and fire escape."""
    a, b, c, d = -10.1, -6.75, -6.1, -2.85         # bay edges
    lo, hi = 6.25, 12.45
    back = E-.35
    for y0, y1, faces in ((S, a, "en"), (b, c, "ens"), (d, SPLIT, "es")):
        block(m, back, y0, BASE, E, y1, hi, PAINT, faces)
    face(m, E, S, SPLIT, hi, ROOF, PAINT)
    block(m, back, a, hi, E, d, hi+.1, PAINT, "b")
    block(m, back, a, 4.95, E, d, lo, PAINT, "ebt")
    face(m, back+.1, a, b, lo, hi, INFILL)
    face(m, back, c, d, lo, hi, INFILL)
    window(m, 6.6, 9.05, 1)
    window(m, 9.95, 12.35, None)
    block(m, E, S+.1, 5.85, E+.22, SPLIT-.25, 6.05, TRIM, "enstb")
    # Two shop windows under a wide lintel.
    shop = E-.33
    for y0, y1, lit in ((a, b, False), (c, d, True)):
        block(m, shop, y0, BASE, shop+.18, y1, .5, INFILL, "et")
        face(m, shop, y0, y1, .5, 4.95, SHOP)
        if lit:
            face(m, shop+.04, y0+.2, (y0+y1)/2-.1, .7, 3.1, ROOM)
        if m.detail:
            face(m, shop+.09, y0, y1, 3.22, 3.32, STEEL)
            face(m, shop+.09, (y0+y1)/2-.05, (y0+y1)/2+.05, .5, 4.95, STEEL)
    # Balconies stay in the overview; rails and ladders are fine work.
    y0, y1, out = -6.25, -2.95, 14.0
    for z in (6.45, 9.88):
        block(m, E, y0, z-.1, out, y1, z, STEEL, "enstb")
    if m.detail:
        face(m, E+.02, S, SPLIT, 14.32, 14.38, INFILL)
        face(m, back+.12, a+.25, b-.6, 9.0, 9.04, SEAM)
        for y in (y0+2.1, a+.3, b-.2):              # downpipe and conduit brackets
            block(m, E, y-.04, 5.0, E+.08, y+.04, 5.8, SEAM, "ens")
        for z in (6.45, 9.88):
            path = [(E, y0), (out, y0), (out, y1), (E, y1)]
            for h in (.42, .84):
                for p, q in zip(path, path[1:]):
                    m.wire((*p, z+h), (*q, z+h), .025, STEEL)
            for i in range(12):
                y = y0+(y1-y0)*i/11
                m.wire((out, y, z), (out, y, z+.84), .014, STEEL)
            for x in (E+.35, E+.7):
                for y in (y0, y1):
                    m.wire((x, y, z), (x, y, z+.84), .014, STEEL)
        p, q = (13.55, -5.0, 9.88), (13.55, -3.55, 6.45)
        for e in (-.24, .24):
            m.wire((p[0]+e, p[1], p[2]), (q[0]+e, q[1], q[2]), .035, STEEL)
        for i in range(1, 11):
            t = i/11
            y, z = p[1]+(q[1]-p[1])*t, p[2]+(q[2]-p[2])*t
            m.wire((p[0]-.24, y, z), (p[0]+.24, y, z), .025, STEEL)
        for i in range(21):
            z = 10.6+i*.38
            m.wire((E+.3, -3.4, z), (E+.3, -2.95, z), .018, STEEL)
    for y in (-3.4, -2.95):                         # gooseneck ladder over the parapet
        m.wire((E+.3, y, 9.9), (E+.3, y, 18.85), .03, STEEL)
        m.wire((E+.3, y, 18.85), (E-.55, y, 18.85), .03, STEEL)
        m.wire((E-.55, y, 18.85), (E-.55, y, TOP), .03, STEEL)


def build(m):
    shell(m)
    roof(m)
    parapet(m)
    screen(m)
    painted(m)
