"""Centre Point, St Giles Circus. Two bowed precast slabs joined by a recessed glass spine."""
from math import hypot
from zlib import crc32
from art import glass, metal, rectangle, warm

PLACE = dict(name="Centre Point", at=[-0.129756, 51.516188], angle=14.2,
             group="attraction", view=[0, 0, 59, 17.6, 60, 38], detail=48,
             replace=[[(-7.9, -19.05), (7.9, -19.05), (7.9, 19.05), (-7.9, 19.05)]],
             lot=dict(ground=[(-8.9, -20.05), (8.9, -20.05), (8.9, 20.05), (-8.9, 20.05),
                              (-8.9, 15.7), (-11.4, 15.7), (-11.4, -5.9), (-8.9, -5.9)],
                      surface="plaza"))

STONE = "d9d0be"
STONE_TOP = "e7dfcf"
MULLION = "e0d7c5"
SKIRT = "c9c1b1"
MOSAIC = "85898b"
MOSAIC_DARK = "696e72"
PANE = glass("60737b")
BLIND = glass("a9afa5")
DARK = glass("2f3b43")
FRAME = metal("b9beba")
LOUVRE = metal("5a6063")
ATTIC = metal("35383b")
ROOF = "77756f"
PLANT = "a3a6a3"
LAMP = warm("918773")

BAY = 2.43          # fourteen full bays on each broad face
FIRST = 7.0         # underside of the raised first floor
LEVEL = 13.3        # first typical floor above the double-height storey
STOREY = 3.1
FLOORS = 32
EAVES = LEVEL + FLOORS*STOREY
CORNICE = 115.2


def bow(y):
    return 7.32 - .95*(y/17.01)**2


def half(side, detail):
    """Nodes of one C-shaped slab, counterclockwise. M mullion, J unit joint, C corner, R recess."""
    end = [("C", 6.22, 18.15), ("M", 5.05, 18.42), ("J", 3.68, 18.47), ("M", 2.31, 18.42),
           ("C", 1.2, 18.15), ("R", .95, 17.0)]
    if not detail:
        end = [n for n in end if n[0] in "CR"]
    face = []
    for i in range(29):
        y = (i/2-7)*BAY
        if detail or i in (8, 20):
            face.append(("J" if i % 2 else "M", bow(y), y))
    nodes = [(k, x, -y) for k, x, y in end[::-1]] + face + end
    return [(k, x*side, y*side) for k, x, y in nodes]


def normals(nodes):
    """Mitred outward directions along an open run."""
    out = []
    for i, (kind, x, y) in enumerate(nodes):
        a, b = nodes[max(0, i-1)], nodes[min(len(nodes)-1, i+1)]
        dirs = []
        for (_, px, py), (_, qx, qy) in ((a, nodes[i]), (nodes[i], b)):
            d = hypot(qx-px, qy-py)
            if d:
                dirs.append(((qy-py)/d, (px-qx)/d))
        u, v = sum(p[0] for p in dirs), sum(p[1] for p in dirs)
        d = hypot(u, v)
        c = max(.72, (u*dirs[0][0]+v*dirs[0][1])/d)
        out.append((u/d/c, v/d/c))
    return out


def offset(nodes, dirs, reach):
    return [(x+u*reach[k], y+v*reach[k]) for (k, x, y), (u, v) in zip(nodes, dirs)]


def band(m, nodes, dirs, reach, z, h, paint, top):
    outer = offset(nodes, dirs, reach)
    inner = [(x, y) for _, x, y in nodes]
    for i in range(len(nodes)-1):
        a, b, c, d = outer[i], outer[i+1], inner[i+1], inner[i]
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), paint)
        m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), top)


def occupied(side, bay, floor):
    return crc32(f"{side}/{bay}/{floor}".encode()) % 100 < 9


def shaded(side, bay, floor):
    return ((bay+2)//3*29 + floor*47 + side*5) % 11 < 2


def facade(m, side):
    fine = half(side, True)
    nodes = half(side, m.detail)
    dirs = normals(nodes)
    for k in range(FLOORS+1):
        t = k/FLOORS
        lip = .62 - .16*t
        # The far mesh has straight chords, so its lip sits at the mean depth.
        reach = dict(M=lip, C=lip, J=lip-.33 if m.detail else lip-.12, R=.1)
        band(m, nodes, dirs, reach, LEVEL+k*STOREY-.38, .76, STONE, STONE_TOP)
    skirt = dict(M=.62, C=.62, J=.3, R=.1)
    band(m, nodes, dirs, skirt, FIRST, 1.15, SKIRT, STONE_TOP)

    # Continuous front faces keep the vertical grid steady at a distance.
    for (kind, x, y), (u, v) in zip(fine, normals(fine)):
        if kind != "M":
            continue
        def rib(s, d, z):
            return (x+u*d-v*s, y+v*d+u*s, z)
        lo, hi, z, top, w = .5, .34, FIRST+1.1, EAVES, .24
        m.quad(rib(-w, lo, z), rib(w, lo, z), rib(w, hi, top), rib(-w, hi, top), MULLION)
        for s in (-1, 1):
            a, b = (0, lo) if s < 0 else (lo, 0)
            c, d = (hi, 0) if s < 0 else (0, hi)
            m.quad(rib(s*w, a, z), rib(s*w, b, z), rib(s*w, c, top), rib(s*w, d, top), STONE)

    # Each entry spans mullion to mullion, or mullion to glass corner.
    posts = [n for n in fine if n[0] in "MC"]
    for bay, (a, b) in enumerate(zip(posts, posts[1:])):
        wall = m.wall(a[1:], b[1:])
        inset = [.3 if n[0] == "M" else .05 for n in (a, b)]
        mid = (inset[0]+wall.length-inset[1])/2
        width = wall.length-sum(inset)
        for floor in range(FLOORS):
            z = LEVEL+floor*STOREY+.38
            if occupied(side, bay, floor):
                wall.panel(mid, z+.05, width-.12, 2.2, LAMP, .1)
            elif m.detail and shaded(side, bay, floor):
                wall.panel(mid, z+.05, width-.12, 2.2, BLIND, .1)
            if m.detail and wall.length > 1.5:
                wall.panel(mid, z+1.68, width, .1, FRAME, .14)
        if m.detail:
            wall.panel(mid, FIRST+1.15, .09, EAVES-FIRST-1.5, FRAME, .16)
            wall.panel(mid, 11.2, width, .1, FRAME, .14)
        if bay in (3, 8, 13) and side > 0 or bay in (4, 12, 15) and side < 0:
            wall.panel(mid, FIRST+1.4, width-.12, 3.1, LAMP, .1)


def shaft(m):
    ring = [(x, y) for side in (1, -1) for _, x, y in half(side, m.detail)]
    m.prism(ring, FIRST, EAVES+.38, PANE, ROOF, bottom=True)
    for side in (1, -1):
        facade(m, side)
        # Dark louvres and floor plates in the slot between the two slabs.
        wall = m.wall((-.95*side, -17.0*side), (.95*side, -17.0*side))
        for k in range(FLOORS+1):
            wall.panel(.95, LEVEL+k*STOREY-.45, 1.9, .9, LOUVRE, .06)
        if m.detail:
            wall.panel(.95, FIRST, .1, EAVES-FIRST, FRAME, .1)


def crown(m):
    """Open top gallery, blank sign band, folded cornice and low roof equipment."""
    ring = [(x*.975, y*.985) for side in (1, -1) for _, x, y in half(side, m.detail)]
    m.prism(ring, EAVES+.38, CORNICE, ATTIC, cap=False)
    folded = []
    for side in (1, -1):
        nodes = half(side, m.detail)
        folded += offset(nodes, normals(nodes), dict(M=.62, C=.62, J=.3, R=.12))
    m.prism(folded, CORNICE, CORNICE+.45, STONE, STONE_TOP)
    # The dark roof sits inside a pale folded rim.
    deck = [(x*.96, y*.97) for side in (1, -1) for _, x, y in half(side, False)]
    m.prism(deck, CORNICE+.45, CORNICE+.55, ROOF)
    z = CORNICE+.55
    if m.detail:
        # Plain rails mark the sign zone, with no lettering.
        for side in (1, -1):
            face = [n for n in half(side, True) if n[0] == "M"][2:-2]
            for a, b in zip(face, face[1:]):
                w = m.wall(a[1:], b[1:])
                for height in (EAVES+.75, CORNICE-.45):
                    w.panel(w.length/2, height, w.length, .1, FRAME, .16)
        for x in (-5.35, 5.35):
            m.box(x, 0, z, .14, 32.6, .12, LOUVRE, bottom=False)
            m.box(x*.86, 0, z, .14, 32.6, .12, LOUVRE, bottom=False)
    m.box(0, 0, z, 5.4, 27.0, .5, LOUVRE, top=ROOF, bottom=False)
    m.box(0, 6.8, z+.5, 3.5, 7.8, .6, PLANT, bottom=False)
    m.box(0, -7.7, z+.5, 3.5, 6.6, .6, PLANT, bottom=False)
    m.box(-.15, -.55, z+.5, 3.0, 4.2, .6, ATTIC, bottom=False)
    for x in (-2.35, 2.35):
        m.box(x, 0, z+.5, .22, 26.0, .75, PLANT, bottom=False)
    if m.detail:
        for y in (4.4, 6.8, 9.2, -5.9, -9.1):
            m.column(0, y, z+1.1, .82, .15, LOUVRE, 6)
        for i in range(7):
            y = -12+i*4
            for x in (-2.35, 2.35):
                m.box(x, y, z+.5, .34, .14, .75, LOUVRE, bottom=False)
        m.box(4.95, -12.2, z+.12, 1.5, 2.4, .9, PLANT, bottom=False)


def base(m):
    # The glazed hall stands inside eight waisted mosaic supports.
    m.box(0, 0, 0, 8.4, 32.4, FIRST, DARK, top=False, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, 8.4, 32.4))):
        n = 12 if side % 2 else 3
        step = wall.length/n
        for i in range(n):
            if (i*5+side*3) % 7 < 3:
                wall.panel((i+.5)*step, .5, step-.35, 3.9, LAMP, .05)
            if m.detail:
                wall.panel(i*step+.1, 0, .14, FIRST, FRAME, .1)
        if m.detail:
            wall.panel(wall.length/2, 4.55, wall.length, .14, FRAME, .08)
    for x in (-5.65, 5.65):
        for y in (-6*BAY, -2*BAY, 2*BAY, 6*BAY):
            foot, waist = rectangle(x, y, 1.9, 3.7), rectangle(x, y, 1.35, 2.15)
            head = rectangle(x, y, 2.3, 4.75)
            m.prism(foot, 0, 3.0, MOSAIC, cap=False, roof=waist)
            m.prism(waist, 3.0, 6.3, MOSAIC_DARK, cap=False, roof=head)
            m.prism(head, 6.3, FIRST, MOSAIC, cap=False)
            m.light(x*1.28, y, 1.1, 4.6, "ffd199")


def screen(m):
    """Freestanding precast fins across nine bays of the west front."""
    x, south, north = -10.15, -2*BAY, 6*BAY
    mid, length = (south+north)/2, north-south
    m.box(-8.75, mid, FIRST, 2.8, length, .35, SKIRT, top=STONE_TOP)
    n, step = 24, length/24
    for z, h in ((FIRST+.05, .8), (13.35, .65)):
        if m.detail:
            for i in range(n):
                y = south+(i+.5)*step
                r, g = step/2-.03, step/2-.2
                ring = [(x+.4, y+r), (x-.14, y+r), (x-.4, y+g), (x-.4, y-g), (x-.14, y-r), (x+.4, y-r)]
                m.prism(ring, z, z+h, STONE, STONE_TOP)
        else:
            m.box(x, mid, z, .8, length, h, STONE, top=STONE_TOP)
        for y in (south+.2, north-.2):
            m.box(-8.75, y, z, 2.0, .4, h, STONE, top=STONE_TOP)
    for i in range(n if m.detail else n//2):
        y = south+(i+.5)*(step if m.detail else 2*step)
        m.box(x, y, FIRST+.85, .62, .24 if m.detail else .4, 5.55, MULLION, top=False, bottom=False)
    if m.detail:
        for y in (south+.2, north-.2):
            for u in (-9.3, -8.5):
                m.box(u, y, FIRST+.85, .24, .36, 5.55, MULLION, top=False, bottom=False)
    for i in range(5):
        m.light(-8.9, south+(i+.5)*length/5, FIRST+.9, 3.8, "ffc67d")


def build(m):
    base(m)
    shaft(m)
    screen(m)
    crown(m)
