"""SickKids Atrium, 170 Elizabeth Street, Toronto. Zeidler Roberts, 1993.

+X runs toward Elizabeth Street, -Y toward Elm Street and +Y toward Gerrard
Street West. Outer walls and roof division lines follow the city survey. It
gives no height for each roof, so floor levels are estimates.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, leaf, metal, pavers, setts,
                 standing_seam, warm)

PLACE = dict(
    name="SickKids Atrium",
    at=[-79.38678, 43.65738],
    angle=17.08,
    group="attraction",
    view=[2, -4, 14, 17.75, 60, -40],
    replace=[[[-49, -53], [45.6, -53], [48.6, -50], [45.6, -47], [45.6, -34.8], [48.9, -34.8],
              [48.9, -19.6], [30.7, -19.6], [30.7, 23.1], [49, 23.1], [49, 38.3], [43.2, 38.3],
              [43.2, 56.6], [-49, 56.6]]],
    lot=dict(ground=[[-49.1, -54], [47, -54], [49.8, -51.5], [49.8, 39.3], [44.2, 39.3],
                     [44.2, 60.8], [-28, 60.8], [-28, 57.6], [-49.1, 57.6]], surface="plaza"),
)

BRICK = brick("c17f58")
STONE = ashlar("e2d6c4")
PINK = "c99379"
PALE = "e6ddcf"
COPPER = standing_seam("79b0a1")
TRIM = "8fc0b1"
DEEP = metal("28483f")
FRAME = metal("26343a")
GRAVEL = "a89d92"
BROWN = "7d6c62"
LIGHT = "c3b9ac"
PANE = glass("33464f")
SKY = glass("6d8f9b")
VAULT = glass("6fa3b1")
SHADE = glass("3d6472")
OLIVE = glass("96a684")
ROOM = warm("3c4d54")          # the same dark pane by day, an occupied room at night
WHITE = "dfe2e0"
STEEL = metal("8d9699")

BASE, LOW, BAND, SEAM, ROOF = 10.0, 18.8, 31.8, 36.4, 40.8     # estimated levels
PENT, CROWN, DIP = 46.4, 44.4, 31.0
FLOORS = (11.3, 15.7, 20.1, 24.5, 28.9)

EAST, WEST = 26.1, -15.0       # ends of the glazed hall


def occupied(*key):
    n = 17
    for v in key:
        n = (n*31 + int(round(v*10))) % 1009
    return n % 11 < 3


def pane(*key):
    return ROOM if occupied(*key) else PANE


def block(m, x0, y0, x1, y1, z0, z1, tint, cap=False):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, tint, cap=cap)


def rim(m, x0, y0, x1, y1, z, tint=TRIM, wide=.55):
    """The copper edge that outlines each roof from above."""
    if not m.detail:
        return
    for y in (y0+wide/2, y1-wide/2):
        m.box((x0+x1)/2, y, z, x1-x0, wide, .42, tint, bottom=False)
    for x in (x0+wide/2, x1-wide/2):
        m.box(x, (y0+y1)/2, z, wide, y1-y0-2*wide, .42, tint, bottom=False)


def tower(m, x0, y0, x1, y1, porch=0):
    """Stone base, brick shaft and a metal top storey."""
    if porch:
        block(m, x0, y0, x1-porch, y1, 0, BASE, STONE)
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], BASE-.9, BASE, STONE, cap=False, bottom=True)
        n = 5
        for i in range(n):
            y = y0+.9+(y1-y0-1.8)*i/(n-1)
            m.column(x1-.8, y, 0, .5, BASE-.9, PALE, n=10 if m.detail else 5, cap=False)
    else:
        block(m, x0, y0, x1, y1, 0, BASE, STONE)
    block(m, x0, y0, x1, y1, BASE, SEAM, BRICK)
    block(m, x0, y0, x1, y1, SEAM, ROOF, COPPER, GRAVEL)
    rim(m, x0, y0, x1, y1, ROOF)


def terrace(m, x0, y0, x1, y1, diamonds=1, top=LOW):
    """A low pavilion with patterned paving on its roof."""
    block(m, x0, y0, x1, y1, 0, BASE, STONE)
    block(m, x0, y0, x1, y1, BASE, top-1.7, BRICK)
    block(m, x0, y0, x1, y1, top-1.7, top, COPPER, BROWN)
    rim(m, x0, y0, x1, y1, top)
    pitch = (x1-x0)/diamonds
    for i in range(diamonds):
        cx, cy = x0+pitch*(i+.5), (y0+y1)/2
        a, b = pitch/2-.9, (y1-y0)/2-.9
        for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            p, q, r = (cx+sx*a, cy), (cx+sx*a, cy+sy*b), (cx, cy+sy*b)
            if sx*sy < 0:
                p, r = r, p
            m.tri(*[(*v, top+.09) for v in (p, q, r)], LIGHT)


def oriel(m, w, s, low, key):
    """A slim glazed bay that drops down the brick, with another above the band."""
    floors = [z for z in FLOORS if z > low+1]
    foot = floors[0]-.3
    w.box(s, foot, 3.1, .9, BAND-foot, FRAME, out=.3)
    w.box(s, BAND+.9, 3.0, .8, 6.1, FRAME, out=.3)
    for i, z in enumerate(floors+[BAND+1.2]):
        for side in (-1, 1):
            on = occupied(key, s, z, side)
            if m.detail or on:
                w.panel(s+side*.72, z+.1, 1.25, 2.35, ROOM if on else SKY, .79)
        if m.detail and z < BAND:
            w.panel(s, z+2.75, 2.7, .95, PALE if i % 2 else SKY, .79)
    if m.detail:
        for side in (-1, 1):       # brick steps up into the metal beside each bay
            w.panel(s+side*2.4, SEAM, 1.8, .95, BRICK, .05)


def face(m, a, b, low, bays=(), windows=(), key=0):
    w = m.wall(a, b)
    w.box(w.length/2, BAND, w.length, .3, .75, PALE, out=.05)
    if m.detail:
        for z in (BAND+1.9, BAND+3.2):
            w.panel(w.length/2, z, w.length, .32, PALE, .03)
    for s in bays:
        oriel(m, w, s, low, key)
    for s in windows:
        for z in FLOORS:
            if z > low:
                on = occupied(key, s, z)
                if m.detail or on:
                    w.panel(s, z+.3, 1.4, 1.65, ROOM if on else PANE, .05)
                if m.detail:
                    w.panel(s, z+.1, 1.7, .2, PALE, .06)


def low_face(m, a, b, top=LOW, key=0, base=True):
    w = m.wall(a, b)
    n = max(2, int(w.length/2.15))
    if not m.detail:
        w.panel(w.length/2, top-4, w.length-1.4, 2.0, PANE, .04)
    for i in range(n):
        s = w.length*(i+.5)/n
        on = occupied(key, s, top)
        if m.detail or on:
            w.panel(s, top-4, 1.75, 2.0, ROOM if on else PANE, .07)
        if i % 2 == 0 and (m.detail or occupied(key, s, 3)):
            w.panel(s, BASE+1.1, 1.3, 1.5, pane(key, s, 3), .06)
    if base:
        street(m, a, b, key)


def street(m, a, b, key=0):
    """Banded stone and broad openings along the pavement."""
    w = m.wall(a, b)
    if m.detail:
        for z in (1.3, 4.7, 5.9, 9.2):
            w.panel(w.length/2, z, w.length, .42, PINK, .03)
    n = max(1, int(w.length/6.2))
    for i in range(n):
        s = w.length*(i+.5)/n
        w.panel(s, .35, 3.5, 3.4, pane(key, s, 1), .07)
        if m.detail:
            w.panel(s, 6.6, 3.8, 2.1, pane(key, s, 2), .07)
            for dx in (-.95, .95):
                w.panel(s+dx, .35, .12, 3.4, TRIM, .10)
                w.panel(s+dx, 6.6, .12, 2.1, TRIM, .10)


def corner(m, x, y, sx, sy):
    """Dark glazed corner room rising a little above the roof."""
    size, z0, z1 = 3.5, BAND+.75, 42.3
    cx, cy = x-sx*(size/2-.25), y-sy*(size/2-.25)
    m.box(cx, cy, z0, size, size, z1-z0, PANE, top=FRAME)
    if m.detail:
        for z in (z0, z0+3.1, z0+6.2, z1-.25):
            m.box(cx, cy, z, size+.16, size+.16, .2, FRAME, top=FRAME)
        for u, v in ((0, sy), (sx, 0)):
            m.box(cx+u*(size/2+.03), cy+v*(size/2+.03), z0, .16, .16, z1-z0, FRAME, bottom=False)
    if occupied(x, y, z0):
        m.box(cx, cy, z0+3.5, size+.05, size+.05, 2.3, ROOM, top=False, bottom=False)


def wings(m):
    # Gerrard Street range, then the Elm Street range. Each has two projecting towers.
    tower(m, -33.2, 23.1, 30.7, 38.3)
    tower(m, -24, 38.3, -8.8, 56.6)
    tower(m, 15.5, 38.3, 30.7, 56.6)
    tower(m, 30.7, 23.1, 49, 38.3, porch=3.4)
    tower(m, -24.1, -34.8, 30.7, -19.6)
    tower(m, -24.1, -53.1, -8.9, -34.8)
    tower(m, 15.4, -53.1, 30.6, -34.8)
    tower(m, 30.7, -34.8, 48.9, -19.6, porch=3.3)
    tower(m, -46.2, -36.2, -24.1, -21.4)
    block(m, -49.1, -36.2, -46.2, -21.4, 0, 14.4, BRICK, GRAVEL)

    terrace(m, -49, 38.3, -33.2, 56.6)
    terrace(m, -33.2, 38.3, -24, 56.6)
    terrace(m, -8.8, 38.3, 15.5, 56.6, 2)
    terrace(m, 30.7, 38.3, 39.9, 56.6)
    block(m, 39.9, 38.3, 43.2, 56.6, 0, BASE, STONE, COPPER)
    terrace(m, -49.1, -53.1, -33.3, -36.2)
    terrace(m, -33.3, -53.1, -24.1, -34.8)
    terrace(m, -8.9, -53.1, 15.4, -34.8, 2)
    terrace(m, 30.6, -50.1, 39.8, -34.8)

    for i, (a, b, y, out) in enumerate(((-24, -8.8, 56.6, 1), (15.5, 30.7, 56.6, 1),
                                       (-24.1, -8.9, -53.1, -1), (15.4, 30.6, -53.1, -1))):
        wing = 38.3 if out > 0 else -34.8
        p, q = ((b, y), (a, y)) if out > 0 else ((a, y), (b, y))
        face(m, p, q, BASE+4, bays=(7.6,), windows=(2.6, 12.6), key=i)
        street(m, p, q, key=i)
        left = ((a, y), (a, wing)) if out > 0 else ((a, wing), (a, y))
        right = ((b, wing), (b, y)) if out > 0 else ((b, y), (b, wing))
        for j, pair in enumerate((left, right)):
            near = pair[0][1] == y
            face(m, *pair, LOW, bays=(7.4, 13.2) if near else (5.1, 10.9),
                 windows=(2.6,) if near else (15.7,), key=20+2*i+j)
        for x, sx in ((a, -1), (b, 1)):
            corner(m, x, y, sx, out)

    # Recessed walls behind the terraces, with the service shafts between them.
    face(m, (15.5, 38.3), (10.1, 38.3), LOW, windows=(2.7,), key=40)
    face(m, (-3.4, 38.3), (-8.8, 38.3), LOW, windows=(2.7,), key=41)
    face(m, (-24, 38.3), (-33.2, 38.3), LOW, bays=(4.6,), key=42)
    face(m, (-8.9, -34.8), (-3.5, -34.8), LOW, windows=(2.7,), key=43)
    face(m, (10, -34.8), (15.4, -34.8), LOW, windows=(2.7,), key=44)
    face(m, (-46.2, -36.2), (-24.1, -36.2), LOW, bays=(5, 14), windows=(9.5, 18.5), key=45)
    for y0, y1, y, ends in ((29.5, 40.5, 40.5, (10.1, -3.4)), (-37, -26, -37, (-3.5, 10))):
        x0, x1 = min(ends), max(ends)
        block(m, x0, y0, x1, y1, LOW, SEAM, BRICK)
        block(m, x0, y0, x1, y1, SEAM, PENT, COPPER, GRAVEL)
        rim(m, x0, y0, x1, y1, PENT)
        face(m, (ends[0], y), (ends[1], y), LOW, bays=(4, 9.5), key=int(y))
        for s in (-1, 1):          # ladder rails set the highest point at both scales
            m.box((x0+x1)/2+s*1.1, y+(.25 if y > 0 else -.25), ROOF, .1, .4, PENT-ROOF+1.6, WHITE)

    # Elizabeth Street towers and the entrance court.
    for i, (y0, y1, out) in enumerate(((23.1, 38.3, 1), (-34.8, -19.6, -1))):
        x = 49 if out > 0 else 48.9
        face(m, (x, y0), (x, y1), BASE, bays=(7.6,), windows=(2.6, 12.6), key=50+i)
        outer = ((x, 38.3), (30.7, 38.3)) if out > 0 else ((30.7, -34.8), (x, -34.8))
        inner = ((30.7, 23.1), (x, 23.1)) if out > 0 else ((x, -19.6), (30.7, -19.6))
        face(m, *outer, LOW, bays=(5.8, 12) if out > 0 else (6.3, 12.5),
             windows=(2.2, 16) if out > 0 else (2.2, 16), key=53+i)
        face(m, *inner, BASE+4, bays=(9.1,), windows=(3.6, 14.6), key=56+i)
        street(m, (inner[0][0]-(0 if out > 0 else 3.3), inner[0][1]),
               (inner[1][0]-(3.4 if out > 0 else 0), inner[1][1]), key=58+i)
        street(m, (45.6, y0), (45.6, y1), key=60+i)
        for y, sy in ((y0, -1), (y1, 1)):
            corner(m, x, y, 1, sy)

    for i, pair in enumerate((((-24, 56.6), (-33.2, 56.6)), ((-33.2, 56.6), (-49, 56.6)),
                              ((15.5, 56.6), (-8.8, 56.6)), ((39.9, 56.6), (30.7, 56.6)),
                              ((-49.1, -53.1), (-33.3, -53.1)), ((-33.3, -53.1), (-24.1, -53.1)),
                              ((-8.9, -53.1), (15.4, -53.1)))):
        low_face(m, *pair, key=70+i)
    low_face(m, (30.6, -50.1), (39.8, -50.1), key=80, base=False)
    low_face(m, (39.8, -50.1), (39.8, -34.8), key=81, base=False)
    low_face(m, (39.9, 38.3), (39.9, 56.6), key=82, base=False)
    street(m, (43.2, 38.3), (43.2, 56.6), key=83)


def gallery(m):
    """Dark glazed walkways that hang over the pavement."""
    def bay(x0, x1, y, out, key):
        ends = 6 if m.detail else 3
        r = abs(out)
        if out > 0:
            ring = [(x0, y), (x1, y)] + [(x1-r+r*sin(pi/2*(1-i/ends)), y+r*cos(pi/2*(1-i/ends)))
                                         for i in range(ends+1)]
            ring += [(x0+r-r*sin(pi/2*i/ends), y+r*cos(pi/2*i/ends)) for i in range(ends)]
            line = ((x1-r, y+r), (x0+r, y+r))
        else:
            ring = [(x0, y), (x0, y-r), (x1, y-r), (x1, y)]
            line = ((x0, y-r), (x1, y-r))
        m.prism(ring, 9.4, 13.7, DEEP, cap=TRIM, bottom=True)
        w = m.wall(*line)
        n = int(w.length/2.4)
        if not m.detail:
            w.panel(w.length/2, 10.7, w.length-.6, 1.9, PANE, .04)
        for i in range(n):
            s = w.length*(i+.5)/n
            on = occupied(key, s)
            if m.detail or on:
                w.panel(s, 10.7, 2.05, 1.9, ROOM if on else PANE, .07)
    bay(-27, 36.9, 56.6, 3.4, 91)
    bay(-32, 13.5, -53.1, -1.1, 92)


def conservatory(m):
    """Single storey of glass that wraps the Elm and Elizabeth corner."""
    n = 12 if m.detail else 6
    arc = [(45.6+3*sin(pi*i/n), -50.1-3*cos(pi*i/n)) for i in range(n+1)]
    ring = [(30.6, -53.1)] + arc + [(45.6, -34.8), (39.8, -34.8), (39.8, -50.1), (30.6, -50.1)]
    m.prism(ring, 0, 4.3, STONE, cap=False)
    m.prism(ring, 4.3, 7.2, PANE, cap=False)
    top = 9.3
    m.quad((30.6, -53.1, 7.2), (39.8, -53.1, 7.2), (39.8, -50.1, top), (30.6, -50.1, top), SHADE)
    m.tri((39.8, -53.1, 7.2), (45.6, -53.1, 7.2), (39.8, -50.1, top), SHADE)
    m.tri((45.6, -53.1, 7.2), (45.6, -50.1, 7.2), (39.8, -50.1, top), SHADE)
    m.quad((45.6, -50.1, 7.2), (45.6, -34.8, 7.2), (39.8, -34.8, top), (39.8, -50.1, top), SHADE)
    for (a, b), (c, d) in zip(arc, arc[1:]):
        m.tri((a, b, 7.2), (c, d, 7.2), (45.6, -50.1, 8.7), SHADE)
    for a, b in (((30.6, -53.1), (45.6, -53.1)), ((45.6, -47.1), (45.6, -34.8))):
        w = m.wall(a, b)
        k = int(w.length/1.9)
        for i in range(k):
            s = w.length*(i+.5)/k
            on = occupied(a[0], s, 9)
            if on:
                w.panel(s, 4.7, 1.6, 2.2, ROOM, .05)
            if m.detail:
                w.panel(s+w.length/k/2, 4.3, .14, 2.9, TRIM, .07)
                if i % 2:
                    w.panel(s, 1.4, 1.5, 1.7, PANE, .05)
    if m.detail:
        m.edge(ring[:n+3], 7.2, .13, TRIM, 4)
        for i in range(8):
            x = 31.6+i*1.17
            m.beam((x, -53.1, 7.25), (x, -50.1, top+.05), .06, TRIM, 3)
        for i in range(12):
            y = -49.4+i*1.27
            m.beam((45.6, y, 7.25), (39.8, y, top+.05), .06, TRIM, 3)
        for a, b in arc[1:-1:2]:
            m.beam((a, b, 7.25), (45.6, -50.1, 8.75), .06, TRIM, 3)


def atrium(m):
    # Two quarter vaults climb from the central galleries to the brick wings.
    steps, cells = 9, 13
    south = [(-1.3-18.3*(1-cos(pi/2*i/steps)), DIP+(CROWN-DIP)*sin(pi/2*i/steps)) for i in range(steps+1)]
    north = [(4.8+18.3*(1-cos(pi/2*i/steps)), DIP+(CROWN-DIP)*sin(pi/2*i/steps)) for i in range(steps+1)]
    pitch = (EAST-WEST)/cells
    for side, curve in ((-1, south), (1, north)):
        for j, ((y0, z0), (y1, z1)) in enumerate(zip(curve, curve[1:])):
            def sheet(x0, x1, tint, up=0.):
                quad = [(x0, y0, z0+up), (x1, y0, z0+up), (x1, y1, z1+up), (x0, y1, z1+up)]
                m.quad(*(quad if side > 0 else quad[::-1]), tint)
            if j < 2:
                sheet(WEST, EAST, OLIVE)
                continue
            if m.detail:
                for i in range(cells):
                    dark = i in (2, 5, 8, 11) and j in (4, 6, 7)
                    lamp = not dark and occupied(side, i, j) and (i+j) % 3 == 0
                    sheet(WEST+i*pitch, WEST+(i+1)*pitch, SHADE if dark else ROOM if lamp and side < 0 else VAULT)
            else:
                sheet(WEST, EAST, VAULT)
            if m.detail:
                for x in [WEST+i*pitch for i in range(cells+1)]:
                    sheet(x-.09, x+.09, TRIM, .09)
        if m.detail:
            for y, z in curve[1:]:
                m.box((EAST+WEST)/2, y, z+.02, EAST-WEST, .16, .12, TRIM, bottom=False)
        # Upstand above the brick wing.
        y = curve[-1][0]
        for flip in (False, True):
            quad = [(WEST, y, ROOF), (EAST, y, ROOF), (EAST, y, CROWN), (WEST, y, CROWN)]
            m.quad(*(quad[::-1] if flip else quad), COPPER)
        # Maintenance gantry following the curve.
        x = WEST+2.2 if side > 0 else EAST-2.2
        for a, b in zip(curve[1::2], curve[3::2]):
            m.beam((x, a[0], a[1]+.7), (x, b[0], b[1]+.7), .28, WHITE, 4 if m.detail else 3)
    m.quad((WEST, -1.3, DIP), (EAST, -1.3, DIP), (EAST, 4.8, DIP), (WEST, 4.8, DIP), pavers("a98d80"))
    # Glass end walls follow the roof profile.
    section = south[::-1]+north
    for (y0, z0), (y1, z1) in zip(section, section[1:]):
        m.quad((EAST, y0, BASE), (EAST, y1, BASE), (EAST, y1, z1), (EAST, y0, z0), SKY)
        m.quad((WEST, y1, BASE), (WEST, y0, BASE), (WEST, y0, z0), (WEST, y1, z1), SKY)
    for i in range(14):
        y = -19.6+42.7*(i+.5)/14
        crest = min(z for (v, z) in section if abs(v-y) < 4.2)
        for z in (11.3, 15.7, 20.1, 24.5, 28.9, 33.3):
            if z+2.6 < crest and occupied(y, z, 7):
                m.wall((EAST, -19.6), (EAST, 23.1)).panel(y+19.6, z, 2.5, 2.4, ROOM, .06)
    if m.detail:
        w = m.wall((EAST, -19.6), (EAST, 23.1))
        for i in range(15):
            y = -19.6+42.7*i/14
            top = min((z for v, z in section if abs(v-y) < 2.2), default=DIP)
            w.panel(w.length*i/14, BASE, .16, top-BASE, TRIM, .09)
        for z in (14.4, 18.8, 23.2, 27.6, 30.8):
            w.panel(w.length/2, z, w.length, .3, TRIM, .10)
        for a, b in zip(section, section[1:]):
            m.beam((EAST+.1, *a), (EAST+.1, *b), .2, TRIM, 4)
    # Lift tower through the middle and its link to the west.
    m.box(4.3, 2, DIP-1, 13.5, 9.6, 10.6, COPPER, top=GRAVEL)
    m.box(5.6, .6, DIP+9.6, 5, 5.4, 2.2, COPPER, top=GRAVEL)
    rim(m, -2.45, -2.8, 11.05, 6.8, DIP+9.6)
    m.box(-8.7, 1.6, DIP, 12.6, 3, 2.7, COPPER)

    # Curved recess at the main entrance, below the glass.
    n = 5 if m.detail else 2
    turn = [(25.1-3.5*sin(pi/2*i/n), -10.4+3.8*(1-cos(pi/2*i/n))) for i in range(n+1)]
    back = [(x, 3.5-y) for x, y in turn[::-1]]
    path = [(EAST, -19.6), (EAST, -10.4)]+turn+back+[(EAST, 13.9), (EAST, 23.1)]
    for a, b in zip(path, path[1:]):
        m.quad((*a, 0), (*b, 0), (*b, BASE), (*a, BASE), PANE)
    m.quad((21.4, 14, BASE-.2), (EAST, 14, BASE-.2), (EAST, -10.5, BASE-.2), (21.4, -10.5, BASE-.2), PALE)
    m.box(EAST+.1, 1.75, BASE-1, .5, 42.7, 1.1, PALE)
    door = m.wall((21.6, -6.6), (21.6, 10.1))
    for i in range(7):
        door.panel(1.2+i*2.38, .2, 2, 3.2, ROOM if i in (2, 3, 4) else SKY, .06)
        if m.detail:
            door.panel(1.2+i*2.38, 4.2, 2, 4.4, pane(i, 5), .06)
    # Corner blocks flank the glass, carried over the court, with a canopy between.
    for y0, y1, key in ((-19.6, -10.5, 98), (13.9, 23.1, 99)):
        block(m, EAST, y0, 26.9, y1, 0, BASE, STONE)
        m.prism([(EAST, y0), (30.7, y0), (30.7, y1), (EAST, y1)], BASE, SEAM-1.6, BRICK, cap=False, bottom=True)
        block(m, EAST, y0, 30.7, y1, SEAM-1.6, SEAM, COPPER, GRAVEL)
        rim(m, EAST, y0, 30.7, y1, SEAM)
        w = m.wall((30.7, y0), (30.7, y1))
        w.panel(w.length/2, BAND, w.length, .75, PALE, .06)
        for z in FLOORS:
            for s in (2.6, 6.5):
                on = occupied(key, s, z)
                if m.detail or on:
                    w.panel(s, z+.3, 1.4, 1.65, ROOM if on else PANE, .05)
        side = m.wall((EAST, y0), (30.7, y0)) if key == 99 else m.wall((30.7, y1), (EAST, y1))
        if m.detail:
            for z in FLOORS:
                side.panel(2.3, z+.3, 1.4, 1.65, pane(key, z), .05)
        m.column(30.1, y0+.6 if key == 99 else y1-.6, 0, .45, BASE, PALE, n=8, cap=False)
    m.box(28.4, 1.7, 6.5, 4.6, 24.4, .5, TRIM)
    for y in (-4.4, 7.8):
        m.column(30.1, y, 0, .3, 6.5, PALE, n=8, cap=False)


def court(m):
    """The roof garden and light wells between the hall and the older hospital."""
    block(m, -49.1, -21.4, WEST, 23.1, 0, 14.4, BRICK, GRAVEL)
    block(m, -47, -9.4, -26, 9.4, 14.4, 27.6, BRICK, pavers("b9a596"))
    block(m, -26, -19.6, WEST, 23.1, 14.4, 27.6, BRICK, GRAVEL)
    rim(m, -47, -9.4, -26, 9.4, 27.6)
    for a, b, n in (((-26, 9.4), (-47, 9.4), 6), ((-47, -9.4), (-26, -9.4), 6), ((-47, 9.4), (-47, -9.4), 5)):
        w, y = m.wall(a, b), a[1]+n
        for i in range(n):
            for z in (15.7, 20.1, 24.5):
                on = occupied(y, i, z)
                if m.detail or on:
                    w.panel(2+i*3.4, z, 1.4, 1.7, ROOM if on else PANE, .05)
    # Long bowed copper roof beside the garden.
    n = 8 if m.detail else 4
    lo, hi = (-25.6, -18.6), 34.6
    def rib(t, y0, y1):
        x = lo[0]+(lo[1]-lo[0])*t
        return (x, y0, 31+(hi-31)*sin(pi*t)), (x, y1, 31+(hi-31)*sin(pi*t))
    shape = [rib(i/n, -11.2-3.4*i/n, 8.4+3.4*i/n) for i in range(n+1)]
    for (a, b), (c, d) in zip(shape, shape[1:]):
        m.quad(a, c, d, b, COPPER)
        m.quad((a[0], a[1], 27.6), (c[0], c[1], 27.6), c, a, PANE)
        m.quad((d[0], d[1], 27.6), (b[0], b[1], 27.6), b, d, PANE)
    a, b = shape[0]
    m.quad((*b[:2], 27.6), (*a[:2], 27.6), a, b, SKY)
    a, b = shape[-1]
    m.quad((*a[:2], 27.6), (*b[:2], 27.6), b, a, SKY)
    # Shade sails and planting on the terrace.
    for i, (y, tint) in enumerate(((6, "7d6384"), (2, "bfdcbc"), (-2.5, "4f77a8"), (-6.4, "bfdcbc"))):
        p, q, r = (-26, y-2.2, 30.6), (-26.4, y+1.9, 31.4), (-31.5, y+(.8 if i % 2 else -1.2), 30)
        m.tri(p, q, r, tint)
        m.tri(p, r, q, tint)
    for x, y, w, d in ((-42, 6.8, 8, 1.6), (-42, -6.8, 8, 1.6), (-34.5, 0, 1.6, 7)):
        m.box(x, y, 27.6, w, d, .9, leaf("66844f"), bottom=False)

    # Cooling plant at the northwest corner.
    block(m, -49.1, 23.1, -33.2, 38.3, 0, 34, BRICK)
    block(m, -49.1, 23.1, -33.2, 38.3, 34, 37.4, COPPER)
    m.cap([(-49.1, 23.1), (-33.2, 23.1), (-33.2, 38.3), (-49.1, 38.3)], 35.6, GRAVEL)
    rim(m, -49.1, 23.1, -33.2, 38.3, 37.4)
    for x in (-44.7, -37.9):
        m.box(x, 30.7, 35.6, 5, 11.6, 3.2, STEEL)
        if m.detail:
            for i in range(9):
                m.box(x, 25.7+i*1.25, 38.8, 4.7, .3, .18, WHITE, bottom=False)
    face(m, (-33.2, 38.3), (-49.1, 38.3), LOW, bays=(5, 11), key=95)
    face(m, (-33.2, 23.1), (-16, 23.1), LOW, windows=(3, 7, 11, 15), key=96)
    face(m, (-24.1, -21.4), (-46.2, -21.4), LOW, windows=(4, 8, 12, 16, 20), key=97)


def plant(m):
    """Rooftop ducts, plenums and vents, simplified."""
    z = ROOF
    m.box(23.5, 27.3, z, 13.5, 4.2, 2.6, WHITE)
    duct = [(-1, 25.6), (8, 25.8), (13.5, 28.2)]
    bend = [(17, 34.8), (24, 34.6), (32, 33.8), (37, 34.6), (40.4, 33.2), (41.4, 30)]
    for path, r in ((duct, .75), (bend, 1.15)):
        m.rail([(x, y, z+1.5) for x, y in path], r, WHITE, 6 if m.detail else 4)
    m.box(15.5, 34.8, z, 4.6, 3.6, 2.9, COPPER)
    m.box(41.4, 28.7, z, 3.8, 3, 2.2, COPPER)
    for y in (27, 31.4):
        m.box(-13.5, y, z, 16, 2.6, 1.6, SHADE, top=STEEL)
    m.box(-28.4, 33.6, z, 4.4, 3, 2.2, WHITE)
    m.box(14, -31, z, 4.2, 3, 2.3, COPPER)
    m.box(-40, -32.6, z, 2.6, 2.6, 2, WHITE)
    m.box(-35, -31, z, 1.8, 5, 1.7, WHITE)
    if m.detail:
        for x0, y0 in ((21, -24), (-8, -23.5), (-20, 53), (20, 34.6)):
            for i in range(5):
                for j in range(2):
                    m.column(x0+i*1.05, y0+j*1.1, z, .34, 1, WHITE, n=6)
        for x, y in ((-19, -45), (20, -44), (22, 47), (-16, 46)):
            m.box(x, y, z, 1.6, 1.2, .9, STEEL, bottom=False)
        for i in range(8):
            m.box(-20.4+i*2, 29.2, z, .2, 6.6, 1.75, STEEL, bottom=False)


def forecourt(m):
    m.box(37, 1.75, 0, 20.4, 40.4, .06, setts("a99a8c"), bottom=False)
    # Planted beds either side of the bridge landing, which the live map supplies.
    for y in (12.4, -7.6):
        m.prism([(39+4.6*cos(pi*i/6), y+3.6*sin(pi*i/6)) for i in range(12)], .06, .5, PALE, cap=leaf("6f8c58"))
    for x, y, h in ((37.5, 11.5, 7.5), (40.8, 13.6, 7), (37.5, -6.6, 7.5), (40.8, -8.8, 7), (46.2, 18.4, 7), (46.2, -14.6, 7)):
        m.tree(x, y, .3, h, "oak")
    for y in (-14.5, 18):
        m.light(33, y, 4, 6, "ffcf94", True)
    m.light(26, 1.75, 4, 7, "ffcf94")


def build(m):
    wings(m)
    gallery(m)
    conservatory(m)
    atrium(m)
    court(m)
    plant(m)
    forecourt(m)
