"""Entrance block and roof terrace of The Metropolitan, 333-355 First Street.

Local metres. +X runs southeast along First Street and -Y faces the street.
Ground at the anchor is 16.5 m in the city's relief, so Z is survey height
minus 16.5. The two condominium towers beside it are separate buildings.
"""
from art import clear_glass, glass, leaf, lit, metal, warm, window

W, E, FRONT, NECK = -4., 5.6, -23.3, -11.   # banded stone block over the driveway
MW, ME, REAR = -7., 7.6, 15.9                # wide part between the towers
SOFFIT, DECK, PARAPET = 4.4, 13.25, 14.75
GARDEN, COURT = 8.75, 5.1
LOBBY = -15.
BODY = [(W, FRONT), (E, FRONT), (E, NECK), (ME, NECK), (ME, REAR), (MW, REAR), (MW, NECK), (W, NECK)]

PLACE = dict(
    name="The Metropolitan, Entrance and Roof Terrace",
    at=[-122.3936537, 37.7870954], angle=-45, group="building", order=150,
    view=[.8, -12, 8, 19.75, 43, 22], detail=55,
    replace=[[(W, -21.8), (E, -21.8), (E, NECK), (9.8, NECK), (9.8, REAR), (-9.6, REAR), (-9.6, NECK), (W, NECK)]],
)

STONE, BAND, GRANITE = "ddd0bf", "77706f", "464548"
STUCCO, COPING, PAVING = "cbb5a1", "e2d8ca", "bcb6ab"
FRAME, STEEL = metal("a9b1b1"), metal("c1c5c2")
PANE = glass("4c7f83")
DARK = glass("2d4a50")
BED = "6b5b45"


def room(n):
    """The same few occupied rooms at both levels of detail."""
    k = (n*29+n*n*7) % 19
    return warm("f0c384") if k in (0, 8) else window("d9b98b") if k == 7 else DARK if k % 3 == 0 else PANE


def build(m):
    fine = m.detail

    def block(x0, y0, x1, y1, z, top, paint, cap=None, bottom=False):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=bottom)

    def inset(ring, d):
        """Inset a counterclockwise ring made of right angles."""
        out = []
        for i, (x, y) in enumerate(ring):
            (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
            sign = lambda v: (v > .01)-(v < -.01)
            ux, uy, vx, vy = sign(x-a), sign(y-b), sign(c-x), sign(e-y)
            out.append((x-d*(uy+vy), y+d*(ux+vx)))
        return out

    def rim(ring, z, top, paint, floor, width=.3):
        """Coping, inner parapet face and the deck behind it."""
        inner = inset(ring, width)
        m.cap(ring, top, COPING, [inner])
        m.sides(inner[::-1], z, inner[::-1], top, paint)
        m.cap(inner, z, floor)

    def bands(w, a, b, z, top, out=.04, step=1.12):
        """Dark stone courses between the pale ones."""
        k = z+.55
        while k+.3 < top:
            w.panel((a+b)/2, k, b-a, .3, BAND, out)
            if fine:
                for joint in (.58, .86):
                    if k+joint < top:
                        w.panel((a+b)/2, k+joint, b-a, .025, "b8aa9a", out)
            k += step

    def pane(w, s, z, wide, high, n, bars=1, out=.05, rail=.68):
        if fine:
            w.panel(s, z-.12, wide+.24, high+.24, FRAME, out)
            w.panel(s, z, wide, high, room(n), out+.03)
            for i in range(bars):
                w.panel(s-wide/2+wide*(i+1)/(bars+1), z, .07, high, FRAME, out+.06)
            if rail:
                w.panel(s, z+high*rail, wide, .07, FRAME, out+.06)
        else:
            w.panel(s, z, wide, high, room(n), out)

    # --- Entrance block. The driveway passes below it from side to side.
    front = m.wall((W, FRONT), (E, FRONT))
    right = m.wall((E, FRONT), (E, NECK))
    left = m.wall((W, NECK), (W, FRONT))
    for w in (front, right, left):
        w.panel(w.length/2, SOFFIT, w.length, PARAPET-SOFFIT, STONE, 0)
    m.quad((W, LOBBY, SOFFIT), (E, LOBBY, SOFFIT), (E, FRONT, SOFFIT), (W, FRONT, SOFFIT), "cdbfae")
    block(W, FRONT+.1, E, LOBBY, -1.5, 1.0, GRANITE, "aaa49b")
    for x0, x1 in ((W, W+1.8), (E-1.8, E)):
        for y0 in (FRONT, LOBBY-1.6):
            block(x0, y0, x1, y0+1.6, 1.0, SOFFIT, STONE, False)
            block(x0-.06, y0-.06, x1+.06, y0+1.66, -1.5, 1.85, GRANITE)
            if y0 == FRONT:
                block(x0-.04, y0-.04, x1+.04, y0+1.64, 2.75, 3.1, BAND)
    lobby = m.wall((W, LOBBY), (E, LOBBY))
    lobby.panel(lobby.length/2, 1.0, lobby.length, SOFFIT-1, GRANITE, 0)
    for i, s in enumerate((2.65, 4.8, 6.95)):
        lobby.panel(s, 1.05, 1.9, 2.75, warm("edc995") if i != 1 else window("e0bd8d"), .05)
        if fine:
            for d in (-.95, 0, .95):
                lobby.panel(s+d, 1.05, .08, 2.75, FRAME, .09)
    if fine:
        for x in (-1.6, .8, 3.2):
            for y in (-21, -18):
                m.box(x, y, SOFFIT-.05, .28, .28, .04, lit("ffd9a0"), top=False)
    m.light(.8, -20, 3.9, 7.5, "ffc98d")

    # Side driveways end in dark garage portals under the planted decks.
    for x0, x1 in ((-7.5, W), (E, 9.7)):
        g = m.wall((x0, -12.4), (x1, -12.4))
        g.panel(g.length/2, -1.5, g.length, SOFFIT+1.6, "38383a", 0)
        m.quad((x0, -12.4, SOFFIT), (x1, -12.4, SOFFIT), (x1, -16, SOFFIT), (x0, -16, SOFFIT), "8b847c")
        g = m.wall((x0, -16), (x1, -16))
        g.panel(g.length/2, SOFFIT, g.length, 9.4-SOFFIT, STONE, 0)
        bands(g, 0, g.length, SOFFIT, 9.4)
        for i in range(2):
            s = g.length*(i+.5)/2
            if fine:
                g.panel(s, 5.55, 1.72, 2.05, BAND, .055)
            pane(g, s, 5.75, 1.3, 1.65, 31+i+int(x1), 1, .07)
        if fine:
            g.panel(g.length/2, 3.75, g.length, .12, lit("e9c48f"), -3.55)

    # Front: a glazed bay between two banded stone piers.
    s0, s1, out = 3.15, 6.65, .5
    bands(front, 0, s0, SOFFIT, PARAPET)
    bands(front, s1, front.length, SOFFIT, PARAPET)
    front.box((s0+s1)/2, 5.0, s1-s0, .9, 9.1, FRAME, .05, metal("c7cbc8"))
    for tier, z in enumerate((5.35, 9.75)):
        for i, (c, wide) in enumerate(((.5, .7), (1.75, 1.5), (3.0, .7))):
            front.panel(s0+c, z, wide, 3.55, room(tier*5+i+3), out+.03)
        if fine:
            for dz in (.7, 2.8):
                front.panel((s0+s1)/2, z+dz, s1-s0-.2, .08, FRAME, out+.06)
            for c in (.5, 3.0):
                front.panel(s0+c, z, .06, 3.55, FRAME, out+.06)

    # Both sides are glass curtain walls behind the front pier.
    for side, w in enumerate((right, left)):
        def at(d):
            return d if side == 0 else w.length-d
        bands(w, *sorted((at(0), at(2.7))), SOFFIT, PARAPET)
        bands(w, *sorted((at(10.9), at(12.3))), SOFFIT, PARAPET)
        g0, g1 = 2.9, 10.7
        w.panel(at((g0+g1)/2), 4.9, g1-g0, 8.5, FRAME, .04)
        for tier, z in enumerate((5.2, 9.55)):
            for i in range(5):
                c = g0+(i+.5)*(g1-g0)/5
                w.panel(at(c), z, 1.36, 3.6, room(side*17+tier*7+i+4), .08)
            if fine:
                for dz in (.75, 2.75):
                    w.panel(at((g0+g1)/2), z+dz, g1-g0, .07, FRAME, .11)
        w.panel(at((g0+g1)/2), 13.1, g1-g0, .3, BAND, .09)

    # Hung canopy. The fascia is left blank.
    x0, x1, y0, y1 = -3.4, 5.0, FRONT-1.75, FRONT
    lo, hi = [(x0, y1, 4.35), (x1, y1, 4.35)], [(x0, y0, 4.8), (x1, y0, 4.8)]
    m.quad(hi[0], hi[1], (x1, y1, 4.8), (x0, y1, 4.8), STEEL)
    m.quad(lo[0], lo[1], (x1, y0, 4.62), (x0, y0, 4.62), "a7a69a")
    m.quad((x0, y0, 4.62), (x1, y0, 4.62), (x1, y0, 5.05), (x0, y0, 5.05), STEEL)
    m.quad((x1, y0, 5.05), (x1, y0, 4.8), (x0, y0, 4.8), (x0, y0, 5.05), STEEL)
    for x, a, b in ((x0, y1, y0), (x1, y0, y1)):
        za, zb = (4.35, 4.62) if a == y1 else (4.62, 4.35)
        m.quad((x, a, za), (x, b, zb), (x, b, 4.85), (x, a, 4.85), STEEL)
    if fine:
        for i in range(6):
            x = x0+.7+i*1.4
            m.quad((x-.52, y0+.25, 4.83), (x+.52, y0+.25, 4.83), (x+.52, y0+1.05, 4.83), (x-.52, y0+1.05, 4.83),
                   glass("a9c0bd"))
            m.box(x, y0+1.3, 4.38, .16, .16, .1, lit("ffe0ad"), top=False)
    for x in (x0+.35, x1-.35):
        m.beam((x, y0+.15, 4.95), (x, FRONT-.03, 8.6), .05, STEEL, 4)
    # Pale bowls of clipped planting on the granite steps.
    for x in (-1.35, .1, 2.0, 3.4):
        m.column(x, FRONT+.6, 1.0, .3, .62, "e6e2da", 10 if fine else 6, .64, BED)
        m.column(x, FRONT+.6, 1.6, .42, .6, leaf("66803f"), 7 if fine else 5, .6)

    # --- Wide block between the towers.
    for a, b, z in (((ME, NECK), (ME, REAR), GARDEN), ((ME, REAR), (MW, REAR), COURT),
                    ((MW, REAR), (MW, NECK), GARDEN), ((MW, NECK), (W, NECK), GARDEN),
                    ((E, NECK), (ME, NECK), GARDEN)):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, PARAPET-z, STUCCO, 0)
        if fine:
            w.panel(w.length/2, 13.05, w.length, .07, "a8937f", .03)
    back = m.wall((ME, REAR), (MW, REAR))
    bands(back, 0, back.length, COURT, 12.6)
    for tier, z in enumerate((5.6, 9.6)):
        for i in range(4):
            pane(back, back.length*(i+.5)/4, z, 2.3, 2.3, tier*9+i+40, 2, .06)
    rim(BODY, DECK, PARAPET, STUCCO, PAVING)

    # Glazed lean-to roofs along the sides.
    for sx, inner, outer, y0 in ((-1, MW, -9.8, 2.8), (1, ME, 10.4, 3.8)):
        def q(*p):
            m.quad(*(p if sx > 0 else p[::-1]), paint)
        paint = STONE
        q((outer, y0, COURT), (outer, REAR, COURT), (outer, REAR, 9.9), (outer, y0, 9.9))
        q((outer, REAR, COURT), (inner, REAR, COURT), (inner, REAR, 10.9), (outer, REAR, 9.9))
        q((inner, y0, COURT), (outer, y0, COURT), (outer, y0, 9.9), (inner, y0, 10.9))
        paint = metal("8c9896")
        q((outer, y0, 9.9), (outer, REAR, 9.9), (inner, REAR, 10.9), (inner, y0, 10.9))
        w = m.wall((outer, y0), (outer, REAR)) if sx > 0 else m.wall((outer, REAR), (outer, y0))
        bands(w, 0, w.length, COURT, 9.9)
        n = 5
        for i in range(n):
            pane(w, w.length*(i+.5)/n, 6.0, 1.7, 2.6, i+55+7*sx, 1, .06)
            a = y0+.3+(REAR-y0-.6)*i/n
            b = a+(REAR-y0-.6)/n-.22
            paint = PANE if i % 2 else DARK
            q((outer-.3*sx, a, 10.06), (outer-.3*sx, b, 10.06), (inner+.3*sx, b, 10.84), (inner+.3*sx, a, 10.84))

    # Planted decks beside the entrance block, one floor lower.
    decks = ([(-10.9, -16), (W, -16), (W, NECK), (MW, NECK), (MW, 2.8), (-10.9, 2.8)],
             [(E, -16), (10.8, -16), (10.8, 3.8), (ME, 3.8), (ME, NECK), (E, NECK)])
    for ring in decks:
        for w in m.walls(ring):
            if w.length > 2 and not any(p[0] in (W, E) and p[1] == -16 and q[0] == p[0]
                                        for p, q in ((w.a, w.b), (w.b, w.a))):
                w.panel(w.length/2, SOFFIT, w.length, 9.35-SOFFIT, STONE, -.02)
        rim(ring, GARDEN, 9.4, STUCCO, PAVING, .25)
    for xs in ((-9.6, -7.4, -5.3), (6.8, 9.2)):
        if fine:
            block(xs[0]-.8, -15.4, xs[-1]+.8, -11.7, GARDEN, 9.3, STUCCO, BED)
        for i, x in enumerate(xs):
            for j, y in enumerate((-14.5, -12.6)):
                m.tree(x, y, GARDEN+.4, 1.9+.3*((i+j) % 2), "Populus")

    # Stair and lift houses at the edges of the terrace.
    def house(x0, y0, x1, y1, z, roof, top):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.sides(ring, z, ring, top, STUCCO)
        rim(ring, roof, top, STUCCO, "b5aea3")
        if fine:
            for w in m.walls(ring):
                w.panel(w.length/2, top-.75, w.length, .06, "a8937f", .03)

    house(-8.9, -11.5, -5.2, -2.6, GARDEN, 16.0, 16.7)
    house(6.7, -4.7, 10.3, 3.7, GARDEN, 16.0, 16.7)
    house(-1., -10.7, 2.95, -2.7, DECK, 17.75, 18.2)
    door = m.wall((-5.2, -11.5), (-5.2, -2.6))
    door.panel(6.6, DECK, 1.0, 2.1, metal("7d8583"), .04)
    door = m.wall((6.7, 3.7), (6.7, -4.7))
    door.panel(2.0, DECK, 1.0, 2.1, metal("7d8583"), .04)

    # Two small north-facing skylights set into the paving.
    for y in (2.1, 8.4):
        x0, x1, z, top = -1.2, 3.1, DECK, 15.1
        m.quad((x0, y, z), (x1, y, z), (x1, y+.75, top), (x0, y+.75, top), STUCCO)
        m.quad((x1, y+2.1, z), (x0, y+2.1, z), (x0, y+.75, top), (x1, y+.75, top), DARK)
        m.tri((x1, y, z), (x1, y+2.1, z), (x1, y+.75, top), STUCCO)
        m.tri((x0, y+2.1, z), (x0, y, z), (x0, y+.75, top), STUCCO)
        if fine:
            for i in range(1, 5):
                x = x0+(x1-x0)*i/5
                m.beam((x, y+2.1, z+.03), (x, y+.75, top+.03), .04, FRAME, 4)

    # Raised beds. Bamboo and small trees reach the surveyed crown heights.
    beds = ((-6.7, -2.2, -5.4, 11.8), (-6.7, 13., 7.3, 15.6), (4.3, 4.6, 7.3, 12.8), (5.2, -10.6, 7.3, -5.),
            (-.8, -2.5, 2.8, -.9))
    for x0, y0, x1, y1 in beds:
        block(x0, y0, x1, y1, DECK, 14.1, "bca58f", BED)
    for x, y, high in ((-2.1, 14.2, 5.3), (.9, 14.3, 5.6), (4.7, 14.1, 6.1), (5.5, 8.4, 5.6),
                       (-6., -1.2, 3.8), (-6., 1.2, 3.4), (.1, -1.7, 4.3), (1.9, -1.7, 4.1),
                       (6.2, -6.1, 2.4), (6.2, -8., 2.3), (6.2, -9.8, 2.2)):
        m.tree(x, y, 14.05, high, "Populus" if high < 4.4 else "Acer")
    if fine:
        # Tables, benches and small path lamps.
        block(-2.4, 5.6, 4., 5.95, DECK, 13.9, GRANITE, "8c6a4e")
        block(-1.0, 6.6, 2.4, 7.6, 13.8, 13.95, "59483d")
        for x in (-.6, 2.0):
            block(x-.07, 7., x+.07, 7.2, DECK, 13.8, "4a3d35")
        for x, y in ((-3.6, 4.), (-3.6, 9.), (3.8, 1.), (-2.9, -8), (4.2, -8)):
            m.column(x, y, DECK, .06, .75, "4c4c4a", 5)
            m.column(x, y, DECK+.75, .12, .2, lit("ffd394"), 6)
    m.light(-3., 5., 14.4, 4.5, "ffc98d")
    m.light(4.1, -8., 14.4, 3.5, "ffc98d")

    # Arched trellis over the street end of the terrace.
    a, b, y0, y1 = -4.4, 6., -24., -17.1
    steps = 8 if fine else 4
    def arch(x):
        t = (2*x-a-b)/(b-a)
        return 17.2-1.05*t*t
    xs = [a+(b-a)*i/steps for i in range(steps+1)]
    def sheet(ya, yb, thick, paint):
        for u, v in zip(xs, xs[1:]):
            zu, zv = arch(u), arch(v)
            m.quad((u, ya, zu), (v, ya, zv), (v, yb, zv), (u, yb, zu), paint)
            m.quad((u, yb, zu-thick), (v, yb, zv-thick), (v, ya, zv-thick), (u, ya, zu-thick), paint)
            m.quad((u, ya, zu-thick), (v, ya, zv-thick), (v, ya, zv), (u, ya, zu), paint)
            m.quad((v, yb, zv-thick), (u, yb, zu-thick), (u, yb, zu), (v, yb, zv), paint)
        for x, p, q in ((a, yb, ya), (b, ya, yb)):
            z = arch(x)
            m.quad((x, p, z-thick), (x, q, z-thick), (x, q, z), (x, p, z), paint)
    # The street edge is close-meshed. Behind it the ribs stand apart.
    sheet(y0, -21.3, .12, metal("9fa5a3"))
    if fine:
        for i in range(9):
            y = y0+.22+i*.29
            for u, v in zip(xs, xs[1:]):
                m.quad((u, y, arch(u)+.03), (v, y, arch(v)+.03), (v, y+.11, arch(v)+.03), (u, y+.11, arch(u)+.03), "6e7675")
    ribs = [-20.8+i*.72 for i in range(6)] if fine else [-20.6, -19.0, -17.4]
    for y in ribs:
        sheet(y, y+(.24 if fine else .5), .16, STEEL)
    for x in (-3.3, .8, 4.9):
        m.box(x, (y0+y1)/2+.2, arch(x)-.36, .16, y1-y0-.6, .22, STEEL)
        for y in (-22.7, -17.6):
            m.box(x, y, DECK, .18, .18, arch(x)-.2-DECK, STEEL, top=False, bottom=False)
    if fine:
        # Glass guards beside the piers.
        for x in (W+.15, E-.15):
            block(x-.03, -20.4, x+.03, -12.5, PARAPET, PARAPET+.35, clear_glass("b7d3d2"))

    # Rear edge of the shared garden court, retained above the lane.
    x0, x1, y0, y1 = -13.2, 12.6, 3.9, 19.3
    m.quad((x0, y0, COURT), (x1, y0, COURT), (x1, y1, COURT), (x0, y1, COURT), PAVING)
    for p, q in (((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0)), ((x0, y0), (-10.9, y0))):
        w = m.wall(p, q)
        w.box(w.length/2, -4, w.length, .3, 12.0, STUCCO, -.15, COPING)
        if fine and w.length > 6:
            for z in (.9, 3., 5.1):
                w.panel(w.length/2, z, w.length, .06, "a8937f", .04)
    for i in range(9):
        m.tree(-11.2+i*2.75, 18.2, COURT, 2.9+.25*(i % 3), "Acer")
