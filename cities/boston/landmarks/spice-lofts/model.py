"""Spice Lofts, 141 West Second Street, South Boston.

+X runs along B Street toward West Second Street and +Y runs toward the
rail cut. The surveyed roof slab and three headhouses set the massing.
"""
from art import (ashlar, brick, edges, glass, metal, rectangle,
                 warm, window)

W, D = 29.88, 26.80        # surveyed plan
ROOF = 13.67               # surveyed main roof
PLACE = dict(name="Spice Lofts", at=[-71.0527238, 42.3420982], angle=49.07,
             group="building", view=[0, 0, 6, 19.0, 58, -18], detail=30,
             replace=[[0, 0, W-.6, D-.6]])

BRICK = brick("b57d64")
STONE = ashlar("ded5c6")
BASE = ashlar("b7ab9a")
COPING = metal("3d3f42")
MEMBRANE = "777b7e"
SEAM = "868a8c"
FRAME = "23272b"
PANE = glass("3c4c57")
BLIND = glass("76817f")
GLOW = (warm("e6b06c"), window("d8b88a"), warm("d99a5c"))
TIMBER = "9a7f66"
PENT = "c4c8c9"
STEEL = metal("55595c")
UNIT = metal("b9bdbb")
WHITE = "e7e6e0"

SILLS = (2.05, 6.05, 10.12)
RISE = 2.5
FOOT = -3.0                # Carry the walls below the sloping sidewalks.
RECESS = .16

# Each facade lists (centre, sashes) from its left corner, seen from outside.
B_STREET = [(3.0, 3), (7.275, 2), (10.675, 2), (14.94, 3),
            (19.205, 2), (22.605, 2), (26.88, 3)]
BOLTON = [(1.6, 1), (4.75, 3), (8.55, 2), (11.7, 2), (14.85, 2),
          (18.0, 2), (21.2, 2), (24.45, 2)]
SECOND = [(2.35+3.157*i, 2) for i in range(8)]
REAR = [(2.6+3.526*i, 2) for i in range(8)]
WIDTH = {1: 1.05, 2: 2.12, 3: 3.4}


def occupied(face, floor, bay):
    """The same scattered rooms are lit at both detail levels."""
    seed = (face*37+floor*23+bay*17+face*floor*bay*5) % 29
    return GLOW[seed % 3] if seed in (2, 5, 11, 16, 21, 26) else None


def sash_group(m, w, s, z, width, h, count, light, seed, out):
    """Dark steel frame with one glazed panel for every tall sash."""
    w.panel(s, z, width, h, FRAME, out)
    pitch = width/count
    for i in range(count):
        x = s-width/2+pitch*(i+.5)
        pane = light if light and (count < 3 or i != seed % 3) else PANE
        if not light and (seed+i) % 5 == 0:
            pane = BLIND
        w.panel(x, z+.09, pitch-.17, h-.18, pane, out+.02)
        if not m.detail:
            continue
        # Meeting rail, then a restrained grid for the divided lights.
        w.panel(x, z+h*.46, pitch-.17, .085, FRAME, out+.04)
        for k in (-1, 1):
            w.panel(x+k*(pitch-.17)/6, z+.09, .034, h-.18, FRAME, out+.035)
        for k in (.24, .72):
            w.panel(x, z+h*k, pitch-.17, .034, FRAME, out+.035)


def facade(m, w, face, bays, base):
    openings = []
    for floor, sill in enumerate(SILLS):
        row = []
        for bay, (s, count) in enumerate(bays):
            z, h = sill, RISE
            if face == 0 and floor == 0 and bay == 3:
                z, h = 2.86, 1.95       # glazing over the lobby canopy
            row.append((s, count, WIDTH[count], z, h, bay))
        openings.append((sill, row))

    if m.detail:
        # Brick bands and piers leave real shallow reveals around the glass.
        z = FOOT
        for sill, row in openings:
            w.panel(w.length/2, z, w.length, sill-z, BRICK, 0)
            left = 0
            for s, _, width, low, h, _ in row:
                a, b = s-width/2, s+width/2
                w.panel((left+a)/2, sill, a-left, RISE, BRICK, 0)
                if low > sill:
                    w.panel(s, sill, width, low-sill, BRICK, 0)
                top = low+h
                if top < sill+RISE:
                    w.panel(s, top, width, sill+RISE-top, BRICK, 0)
                p = lambda x, y, d: w.pt(x, y, d)
                r = -RECESS
                m.quad(p(a, low, 0), p(a, low, r), p(a, top, r), p(a, top, 0), BRICK)
                m.quad(p(b, low, r), p(b, low, 0), p(b, top, 0), p(b, top, r), BRICK)
                m.quad(p(a, low, 0), p(b, low, 0), p(b, low, r), p(a, low, r), STONE)
                m.quad(p(a, top, r), p(b, top, r), p(b, top, 0), p(a, top, 0), BRICK)
                left = b
            w.panel((left+w.length)/2, sill, w.length-left, RISE, BRICK, 0)
            z = sill+RISE
        w.panel(w.length/2, z, w.length, ROOF-z, BRICK, 0)
    else:
        w.panel(w.length/2, FOOT, w.length, ROOF-FOOT, BRICK, 0)

    for floor, (_, row) in enumerate(openings):
        for s, count, width, low, h, bay in row:
            light = occupied(face, floor, bay)
            sash_group(m, w, s, low, width, h, count, light,
                       face*11+floor*7+bay*3, -RECESS if m.detail else .035)

    # One pale string course sits immediately below the top windows.
    w.box(w.length/2, 9.63, w.length+.10, .16, .34, STONE)
    if base:
        w.box(w.length/2, FOOT, w.length+.05, .14, 1.62-FOOT, BASE)
    if m.detail:
        # Small pale exhaust hoods sit in the piers above some windows.
        for i, (a, b) in enumerate(zip(bays, bays[1:])):
            s = (a[0]+WIDTH[a[1]]/2+b[0]-WIDTH[b[1]]/2)/2
            for floor, z in enumerate((4.78, 8.82, 12.72)):
                if (i+floor+face) % 2 == 0:
                    w.box(s, z, .24, .28, .22, WHITE, .1)


def entrance(m, w):
    """Glazed lobby doors and a flat steel canopy, without its lettering."""
    s = w.length/2
    w.box(s, -.3, 2.75, .12, 2.78, FRAME, .03)
    w.panel(s, .1, 1.18, 2.18, warm("d9a868"), .11)
    for k in (-1, 1):
        w.panel(s+k*.97, .1, .52, 2.18, PANE, .11)
    w.box(s, 2.56, 4.3, 1.15, .2, STEEL, .56)
    if m.detail:
        w.panel(s, .1, .055, 2.18, FRAME, .13)
        for k in (-1.2, 1.2):
            w.box(s+k, .02, .62, .62, .82, BASE, .72)
            m.box(*w.xy(s+k, .72), .84, .5, .5, .34, "6f8052", w.angle)
        for k in (-2.05, 2.05):
            m.beam(w.pt(s+k, 3.5, .02), w.pt(s+k, 2.77, 1.05), .028, STEEL, 4)


def headhouse(m, x0, x1, y0, y1, top, door):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, ROOF-.02, w, d, top-ROOF-.12, PENT, top=False, bottom=False)
    m.box(x, y, top-.14, w+.12, d+.12, .14, COPING, top=MEMBRANE)
    if m.detail:
        ring = rectangle(x, y, w, d)
        wall = m.walls(ring)[door]
        wall.panel(wall.length/2, ROOF+.32, .95, 1.72, FRAME, .03)


def deck(m, x, y, w, d, rails):
    z = ROOF+.24
    m.box(x, y, ROOF, w, d, .24, TIMBER, bottom=False)
    if not m.detail:
        return
    ring = rectangle(x, y, w-.1, d-.1)
    for i, (a, b) in enumerate(edges(ring)):
        if i not in rails:
            continue
        for h in (.52, 1.0):
            m.beam((*a, z+h), (*b, z+h), .026, STEEL, 4)
        n = max(2, round(max(abs(b[0]-a[0]), abs(b[1]-a[1]))/1.5))
        for j in range(n+1):
            px, py = a[0]+(b[0]-a[0])*j/n, a[1]+(b[1]-a[1])*j/n
            m.box(px, py, z, .055, .055, 1.0, STEEL, bottom=False)


def condensers(m, x, y, count, along_x):
    """Short rows of outdoor units, kept as separate boxes in the overview."""
    for i in range(count):
        t = (i-(count-1)/2)*1.05
        px, py = (x+t, y) if along_x else (x, y+t)
        m.box(px, py, ROOF+.12, .78, .78, .86, UNIT, bottom=False)
        if m.detail:
            m.column(px, py, ROOF+.99, .29, .02, FRAME, 10)
    if m.detail:
        length = count*1.05+.1
        w, d = (length, .9) if along_x else (.9, length)
        m.box(x, y, ROOF, w, d, .12, "4a4d50", bottom=False)


def roof(m):
    ring = rectangle(0, 0, W, D)
    m.cap(ring, ROOF, MEMBRANE)
    # The coping shares the surveyed roof height; there is no tall parapet.
    for w in m.walls(ring):
        w.box(w.length/2, ROOF-.24, w.length+.12, .16, .27, COPING)

    # Surveyed headhouses: rear, middle and B Street, as x0, x1, y0, y1, top.
    rear = (-2.24, 3.31, 10.07, 13.36, 15.87)
    middle = (-1.84, .83, .32, 3.36, 15.87)
    front = (.19, 3.09, -6.76, -1.82, 16.07)
    headhouse(m, *rear, 0)
    headhouse(m, *middle, 2)
    headhouse(m, *front, 1)

    # Terraces are composed from the headhouse edges in simple modules. Their
    # presence and relation to each headhouse come from photographs by eye.
    row = (middle[2]+middle[3])/2
    gap = (middle[3]+rear[2])/2
    deck(m, front[0]+4.2, front[2]-1.6, 8.4, 2.8, (0, 1, 3))
    deck(m, front[1]+5.4, row, 4.2, 4.8, (0, 1, 2))
    deck(m, (middle[1]+front[1]+3.3)/2, row, front[1]+3.3-middle[1], 1.5, ())
    deck(m, (rear[0]+rear[1])/2, gap, rear[1]-rear[0], 4.8, (1, 3))
    deck(m, rear[0]-4.8, gap+1.2, 4.8, 3.6, (0, 2, 3))
    deck(m, middle[0]-5.4, row, 4.2, 4.2, (0, 2, 3))
    deck(m, middle[0]-1.65, row, 3.3, 1.5, ())
    deck(m, front[0]-.85, (front[2]+middle[2])/2, 1.5, middle[2]-front[2], ())

    # Condensers sit on an even grid in the clear roof beyond the terraces.
    condensers(m, 9.0, 9.0, 3, True)
    condensers(m, 12.0, -6.0, 3, True)
    condensers(m, -3.0, -9.0, 3, False)
    condensers(m, -9.0, -5.0, 3, False)
    condensers(m, -9.0, -9.0, 3, False)
    condensers(m, 6.0, gap, 2, False)

    if m.detail:
        for x in (-11.2, -5.6, 5.6, 11.2):
            m.box(x, 0, ROOF+.005, .07, D-.5, .02, SEAM, bottom=False)
        for x, y in ((-6, -6), (-6, -11), (3, -11), (6, 11),
                     (12, 5), (-12, 5), (-12, -3), (12, -2)):
            m.column(x, y, ROOF, .085, .72, WHITE, 6)
        # Low planters and pale outdoor seats on the private terraces.
        z = ROOF+.24
        for x, y, w, d in ((front[0]+7.4, front[2]-1.6, .9, 1.4),
                           (front[0]+2.0, front[2]-1.6, 1.9, .75),
                           (rear[0]-4.3, gap+1.7, 2.0, .8),
                           (rear[0]-6.4, gap+.7, .8, 1.4),
                           (middle[0]-5.6, row+.9, 2.0, .8),
                           (rear[1]-1.4, gap+.8, 1.6, .8)):
            m.box(x, y, z, w, d, .44, WHITE, bottom=False)


def build(m):
    front, second, rear, bolton = m.walls(rectangle(0, 0, W, D))
    facade(m, front, 0, B_STREET, False)
    facade(m, second, 1, SECOND, False)
    facade(m, rear, 2, REAR, True)
    facade(m, bolton, 3, BOLTON, True)
    entrance(m, front)
    roof(m)
