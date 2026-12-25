"""Smoothie King Center, New Orleans. Original geometry in metres.

Local +X runs southeast along the long axis, +Y faces the Superdome.
Plan, roof planes, terrace and service wings follow the 2021 USGS survey.
Facade divisions, glazing, boards and small fixtures are estimated by eye.
No names, marks or artwork are drawn on the boards, glass or roof.
"""
from math import hypot
from zlib import crc32
from art import (along, display, edges, glass, glow, lit, metal, pavement,
                 standing_seam, warm, washed)

PLACE = {'name': 'Smoothie King Center',
         'at': [-90.08196385, 29.94905405],
         'angle': -39.5,
         'group': 'arena',
         'view': [4, 9, 13, 17.72, 61, -78],
         'detail': 120,
         'anchor': [0, 0, 47],
         'replace': []}

PANELS = [metal("bfc3c6"), metal("c2c6c9"), metal("bbc0c4")]
SKIN = PANELS[0]
COPING = metal("98a3ae")
SHADE = "4b535c"
LOUVRE = metal("7d8791")
JOINT = "454b51"
CONCRETE = "bdb7ab"
SOFFIT = "8f8b83"
FRAME = metal("d3d9de")
PANE = glass("3d566b")
ROOM = warm("8f7b5c")
ROOF = standing_seam("d9dee1")
SCREEN = display("40566b")

U, V, LEG = 69.2, 55.7, 24.8       # outer half length, half width, corner cut
BAND, EAVE, CROWN = 30.95, 33., 46.  # surveyed parapet, eave and flat crown
SLOT = 21.6, 23.8                  # recessed joint, estimated from photographs
DECK = 8.4                         # surveyed concourse terrace


def octagon(u, v, k):
    """Edges in order: SW side, S corner, SE end, E corner, NE side, N, NW, W."""
    return [(-u+k, -v), (u-k, -v), (u, -v+k), (u, v-k),
            (u-k, v), (-u+k, v), (-u, v-k), (-u, -v+k)]


def pick(*key):
    return crc32(repr(key).encode()) % 100


def glazing(w, s0, s1, z0, z1, cols, rows, key, out=.2, busy=20):
    """One face per run of equal rooms, with the same lit rooms at any scale."""
    dx, dz = (s1-s0)/cols, (z1-z0)/rows
    for r in range(rows):
        state = [pick(key, r, c) < busy for c in range(cols)]
        start = 0
        for c in range(1, cols+1):
            if c == cols or state[c] != state[start]:
                w.panel(s0+dx*(start+c)/2, z0+r*dz, dx*(c-start), dz,
                        ROOM if state[start] else PANE, out)
                start = c
    m = w.model
    if m.detail:
        for c in range(cols+1):
            m.wire(w.pt(s0+c*dx, z0, out+.07), w.pt(s0+c*dx, z1, out+.07), .07, FRAME)
        for r in range(rows+1):
            m.wire(w.pt(s0, z0+r*dz, out+.07), w.pt(s1, z0+r*dz, out+.07), .055, FRAME)


def cladding(w, z0, z1, rows, key):
    """Long staggered metal panels. Each panel owns its piece of the wall."""
    if not w.model.detail:
        w.panel(w.length/2, z0, w.length, z1-z0, SKIN, 0)
        return
    n = max(2, round(w.length/10.5))
    dx, dz = w.length/n, (z1-z0)/rows
    for r in range(rows):
        cuts = [0.]+[(i+(.5 if r % 2 else 0))*dx for i in range(0 if r % 2 else 1, n)]+[w.length]
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            w.panel((a+b)/2, z0+r*dz, b-a, dz, PANELS[pick(key, r, i) % 3], 0)
        if r:
            w.model.wire(w.pt(0, z0+r*dz, .04), w.pt(w.length, z0+r*dz, .04), .03, PANELS[2])


def board(m, w, s, z, width, height):
    """Blank full-corner video board."""
    w.box(s, z, width, 1.1, height, "2d343c", .5)
    w.panel(s, z+.5, width-1, height-1, SCREEN, 1.12)


def shell(m):
    outer = octagon(U, V, LEG)
    lower = octagon(U-.5, V-.5, LEG-.2)
    joint = octagon(U-2.3, V-2.3, LEG-.9)
    base = octagon(U-1.6, V-1.6, LEG-.6)
    m.prism(base, -.6, 3.6, "777a7c", cap=False)
    m.cap(lower[::-1], 3.6, SHADE)
    for i, w in enumerate(m.walls(lower)):
        cladding(w, 3.6, SLOT[0], 6, i)
    m.cap(lower, SLOT[0], COPING, [joint[::-1]])
    m.prism(joint, *SLOT, JOINT, cap=False)
    m.cap(outer[::-1], SLOT[1], SHADE)
    for i, w in enumerate(m.walls(outer)):
        cladding(w, SLOT[1], BAND, 3, 20+i)
    # The renovation's exterior lighting washes the recessed joint.
    for w in m.walls(joint):
        w.panel(w.length/2, SLOT[0]+.12, w.length, .26, glow("8fd6c0"), .08)


def roof(m):
    outer = octagon(U, V, LEG)
    eave = octagon(66.5, 52.5, 23.5)
    m.cap(outer, BAND, COPING, [eave[::-1]])
    m.prism(eave, BAND, EAVE, LOUVRE, cap=False)
    a, b = 27.3, 14.3
    crown = [(-a, -b), (a, -b), (a, b), (-a, b)]
    lo = [(*p, EAVE) for p in eave]
    hi = [(*p, CROWN) for p in crown]
    m.quad(*hi, ROOF)
    for k in range(4):
        p, q, r = lo[2*k], lo[2*k+1], lo[(2*k+2) % 8]
        m.quad(p, q, hi[(k+1) % 4], hi[k], ROOF)
        m.tri(q, r, hi[(k+1) % 4], ROOF)
    # Two folded hips meet at each corner of the crown.
    cap = metal("aeb7be")
    for k in range(4):
        for p in (lo[2*k], lo[2*k-1]):
            m.beam(p, hi[k], .17, cap, 4)
    m.edge(eave, EAVE, .16, cap, 4)
    # A low service rail stands just outside the crown in the survey.
    rail = [(-30.6, -16.6), (30.6, -16.6), (30.6, 16.6), (-30.6, 16.6)]
    for p, q in edges(rail):
        m.beam((*p, 46.7), (*q, 46.7), .1, cap, 4)
        n = round(hypot(q[0]-p[0], q[1]-p[1])/(4.1 if m.detail else 12.3))
        for i in range(n):
            x, y = along(p, q, i/n)
            z = min(CROWN-(abs(x)-a)*.333, CROWN-(abs(y)-b)*.34)
            m.beam((x, y, z-.1), (x, y, 46.72), .1, cap, 4)
    # Small floodlights along the eave, aimed back at the roof.
    head = metal("59626b")
    spots = [(s*65.3, -24+6*i, 33.35) for s in (-1, 1) for i in range(9)]
    spots += [(-36+8*i, 51.3, 33.35) for i in range(10)]
    for x, y, z in spots:
        end = abs(x) > 60
        w, d = (.4, 1.05) if end else (1.05, .4)
        m.box(x, y, z-.1, .16, .16, .8, head)
        m.box(x, y, z+.7, w, d, .5, head)
    if m.detail:
        # Louvre posts divide the clerestory below the eave.
        for w in m.walls(eave):
            n = round(w.length/3.4)
            for i in range(1, n):
                s = w.length*i/n
                m.wire(w.pt(s, BAND, .05), w.pt(s, EAVE-.15, .05), .07, COPING)


def terrace(m):
    """Raised concourse and two walkways ending at the Superdome deck edge."""
    ring = [(-44, 54.6), (44, 54.6), (68, 30.7), (70.6, 34.5), (69.8, 42), (56, 58),
            (43, 71), (54, 109), (35, 115), (30, 89), (25, 79), (10, 74),
            (-12, 69.5), (-22, 70), (-30, 102.5), (-46, 97), (-38, 64), (-45, 57)]
    m.prism(ring, DECK-1.35, DECK, CONCRETE, cap=pavement("c9c4b8"), bottom=True)
    for first, last in ((2, 7), (8, 14), (15, 17)):
        for i in range(first, last):
            w = m.wall(ring[i], ring[i+1])
            w.box(w.length/2, DECK, w.length, .32, .55, CONCRETE, -.18)
            m.beam(w.pt(0, DECK+1.2, -.18), w.pt(w.length, DECK+1.2, -.18), .09, FRAME, 4)
            if m.detail:
                n = max(1, round(w.length/2.6))
                for j in range(n+1):
                    s = w.length*j/n
                    m.wire(w.pt(s, DECK+.5, -.18), w.pt(s, DECK+1.2, -.18), .05, FRAME)
    # Round piers. Pairs carry the walkways clear of the road between them.
    piers = [(67.5, 39), (60, 50.5), (51.5, 60), (40, 68.5), (28, 74), (12, 71),
             (-4, 68.5), (-19, 67.5), (-34, 66), (-31, 96.5), (-42.5, 93.5),
             (38.5, 107), (50, 103.5), (34, 91), (46.5, 86.5)]
    for x, y in piers:
        m.column(x, y, -.6, .85, DECK-.7, CONCRETE, 14 if m.detail else 7, cap=False)
    lamps = [(65, 45), (47, 65), (26, 76.5), (5, 71.5), (-20, 72), (-37, 72),
             (46, 88), (34, 97), (-29, 91), (-42, 86)]
    for x, y in lamps:
        m.beam((x, y, DECK), (x, y, DECK+3.7), .09, FRAME, 5)
        m.column(x, y, DECK+3.7, .16, .38, FRAME, 10, upper=.62, cap=lit("ffd79a"))
        m.light(x, y, DECK+3.2, 7.5, "ffc98a")


def entries(m):
    walls = m.walls(octagon(U-.5, V-.5, LEG-.2))
    south, end, corner, front, west = walls[1], walls[2], walls[3], walls[4], walls[7]
    # Main lobby beneath the terrace, wrapping the east corner and north side.
    glazing(corner, 1, corner.length-1, .2, 6.9, 15, 3, "lobby", busy=45)
    glazing(front, 1, 74, .2, 6.9, 30, 3, "side", busy=24)
    if m.detail:
        for i in range(8):
            s = 15.5+i*1.85
            corner.panel(s, .2, 1.45, 2.5, lit("e8c08b") if i % 3 == 1 else ROOM, .34)
            m.wire(corner.pt(s, .2, .4), corner.pt(s, 2.7, .4), .05, FRAME)
    # Blank continuous board suspended below the edge of the deck.
    corner.box(corner.length/2, 4.15, 33, .55, 1.9, "2d343c", 3.3)
    corner.panel(corner.length/2, 4.35, 32.5, 1.5, SCREEN, 3.61)
    for s in (3, 13, 22, 32):
        corner.box(s, 6, .14, .14, 1.1, COPING, 3.3)
    # The projecting concourse window on the east corner reaches 18.3 m.
    bay = [corner.xy(7, -.1), corner.xy(7, 4.1), corner.xy(30, 4.8), corner.xy(30, -.1)]
    m.prism(bay, DECK, 8.75, FRAME, cap=False)
    m.prism(bay, 17.85, 18.3, FRAME)
    for j, (n, w) in enumerate(zip((3, 14, 3), m.walls(bay))):
        glazing(w, 0, w.length, 8.75, 17.85, n, 6, ("bay", j), out=0, busy=18)
    # A second, shallower window runs along the Superdome side.
    row = [front.xy(6, -.1), front.xy(6, 1.1), front.xy(70, 2.), front.xy(70, -.1)]
    m.prism(row, DECK, 8.75, FRAME, cap=False)
    m.prism(row, 17.1, 17.5, FRAME)
    for j, (n, w) in enumerate(zip((1, 32, 1), m.walls(row))):
        glazing(w, 0, w.length, 8.75, 17.1, n, 5, ("row", j), out=0, busy=14)
    # Southeast entry: tall window, balcony lobby and sloping glass canopy.
    glazing(end, 21, 49, 14.4, 20.3, 12, 3, "end-high", busy=14)
    glazing(end, 21, 49, .2, 6.5, 12, 3, "end-low", busy=38)
    porch = [end.xy(26, -.1), end.xy(27, 5.6), end.xy(43, 5.6), end.xy(44, -.1)]
    m.prism(porch, 6.5, 7.6, CONCRETE, bottom=True)
    for j, (n, w) in enumerate(zip((3, 8, 3), m.walls(porch))):
        glazing(w, 0, w.length, 7.6, 11.9, n, 3, ("porch", j), out=0, busy=30)
    lip = [end.pt(25.3, 12, 6.4), end.pt(44.7, 12, 6.4)]
    top = [end.pt(22, 14.3, .1), end.pt(48, 14.3, .1)]
    m.quad(lip[0], lip[1], top[1], top[0], glass("8aa3b1"))
    under = [(x, y, z-.3) for x, y, z in (lip[1], lip[0], top[0], top[1])]
    m.quad(*under, SOFFIT)
    m.beam(*lip, .2, FRAME, 5)
    for a, b in zip(lip, top):
        m.beam(a, b, .17, FRAME, 5)
    if m.detail:
        for i in range(1, 11):
            m.wire(along(*lip, i/11), along(*top, i/11), .07, FRAME)
        for i in range(1, 4):
            m.wire(along(lip[0], top[0], i/4), along(lip[1], top[1], i/4), .06, FRAME)
    for s in (28, 35, 42):
        m.column(*end.xy(s, 4.9), -.6, .5, 7.1, CONCRETE, 12 if m.detail else 6, cap=False)
    m.light(*end.xy(35, 7), 4.5, 11, "ffd3a0")
    for s in (7, 18, 29):
        m.light(*corner.xy(s, 5), 4, 10, "ffd3a0")
    # Two blank corner boards face the expressway approaches.
    for w in (south, west):
        board(m, w, w.length/2, 12.6, 29, 15.8)


def service(m):
    """Low northwest wings, with separate heights from the survey."""
    tone, lid = "aaa9a3", "bfc1bf"
    wings = [([(-122, 30), (-116, 0), (-69, 5), (-69, 33), (-86, 38)], 5.6),
             ([(-86, 38), (-69, 33), (-67, 33.6), (-60, 41), (-62, 44)], 4.1),
             ([(-92, -5), (-86, -31), (-68, -31), (-68, 5)], 3.8),
             ([(-101, -35), (-96, -66), (-59, -59), (-68, -29.5)], 6.),
             ([(-68, -31), (-58.7, -59), (-49.5, -55), (-47, -51)], 3.7)]
    for i, (ring, h) in enumerate(wings):
        m.prism(ring, -.6, h, tone, lid)
        if m.detail and i in (0, 3):
            for a, b in edges(ring):
                w = m.wall(a, b)
                w.box(w.length/2, h, w.length, .3, .3, tone, -.15)
    if m.detail:
        for i in range(5):
            w = m.wall((-122, 30), (-116, 0))
            w.panel(4+i*5.4, 0, 3.7, 3.9, metal("858d92"), .06)
        for x, y, w, d in ((-104, 20, 5, 3), (-94, 11, 3, 3), (-81, 24, 4, 3)):
            m.box(x, y, 5.6, w, d, 1.1, LOUVRE, .07)
        side = m.walls(octagon(U-1.6, V-1.6, LEG-.6))[0]
        for s in (22, 41, 63, 68):
            side.panel(s, 0, 4.2, 3.2, metal("515a62"), .06)
    # Dish visible beside the west service wing.
    m.beam((-90, -61, 6), (-90, -61, 8), .16, FRAME, 5)
    m.beam((-90, -61, 8), (-90.5, -62.2, 8.8), .2, FRAME, 14 if m.detail else 7, r2=1.9)


def planting(m):
    # Walks at the two public entries. Their outlines are illustrative.
    with m.drape():
        m.cap([(66, -14), (80, -9), (82, 24), (76, 44), (62, 62), (47, 72),
               (30, 73), (28, 52), (44, 52), (66, 30)], .07, pavement("c6c2b8"))
    # Canopy points measured beside the southeast end.
    for x, y, h in ((76, -14, 5.7), (80, -21, 5.4), (78, -28, 5.5), (76, -33, 7.7),
                    (70, -39, 8), (84, -34, 5.5), (81, -39, 5.8)):
        m.tree(x, y, 0, h, "oak")
    if m.detail:
        w = m.walls(octagon(U, V, LEG))[3]
        for i in range(6):
            x, y = w.xy(4+i*5.4, 15)
            m.column(x, y, 0, .62, 1., "6d6657", 8, upper=.85)
            m.tree(x, y, 1., 2.5, "magnolia")


def build(m):
    shell(m)
    roof(m)
    terrace(m)
    entries(m)
    service(m)
    planting(m)
