"""Hogg Memorial Auditorium · Austin, Texas."""
from art import ashlar, clay, glass, lit_stone, metal, rectangle, warm
from details import bench, hip, pediment, roundel, shrub

PLACE = {'name': 'Hogg Memorial Auditorium',
 'at': [-97.7406196, 30.2868944],
 'angle': -4.9,
 'group': 'attraction',
 'view': [2, 0, 6, 19.15, 53, -58],
 'detail': 60,
 'replace': [[0, 0, 8, 8]],
 'anchor': [2, 0, 21]}

# Survey heights are kept in metres above 181 m NAVD88 at the southwest corner.
# The map ground at the centre of the site is GROUND above that level.
GROUND = .75
FOOT = -3.2
LEDGE = 5.3

STONE = ashlar("dccbaa")
SMOOTH = "ead9b9"
PALE = lit_stone("f1e2c4")
GROOVE = "bda98a"
TILE = clay("bd6844")
DECK = "a69c8d"
STUCCO = "d98a55"
TIMBER = "654733"
IRON = metal("453d38")
DARK = glass("35434a")
ROOM = warm("5d5647")


def block(x0, x1, y0, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def flat_roof(m, x0, x1, y0, y1, deck, top, rim=.42):
    """Low parapet around a recessed roof, with one face per visible surface."""
    outer, inner = block(x0, x1, y0, y1), block(x0+rim, x1-rim, y0+rim, y1-rim)
    m.cap(inner, deck, DECK)
    m.sides(inner[::-1], deck, inner[::-1], top, SMOOTH)
    m.cap(outer, top, SMOOTH, [inner[::-1]])


def base(m, x0, x1, y0, y1, faces):
    """Rusticated ground storey below a projecting ledge."""
    ring = block(x0, x1, y0, y1)
    m.prism(ring, FOOT, LEDGE-.35, SMOOTH, cap=False)
    m.prism(block(x0-.22, x1+.22, y0-.22, y1+.22), LEDGE-.35, LEDGE, PALE, bottom=True)
    if m.detail:
        for i in faces:
            f = m.walls(ring)[i]
            for j in range(5):
                f.panel(f.length/2, 1.1+j*.72, f.length, .055, GROOVE, .025)


def opening(m, f, s, z, w, h, pane, rows=3, cols=2, out=0, surround=.24):
    """Smooth stone surround, brown steel sash and a projecting sill."""
    if m.detail:
        f.panel(s, z-surround, w+2*surround, h+2*surround, PALE, out+.03)
        f.box(s, z-.2, w+.5, .3, .17, PALE, out+.05)
    f.panel(s, z, w, h, pane, out+.07)
    if m.detail:
        for i in range(cols+1):
            f.panel(s+w*(i/cols-.5), z, .075, h, TIMBER, out+.1)
        for i in range(rows+1):
            f.panel(s, z+h*i/rows-.035, w+.075, .07, TIMBER, out+.105)


def front(m):
    """Raised centre with a three-bay loggia cut into its upper wall."""
    x0, back, face, w = 12.4, 20.85, 22.45, 9.75
    top, half, head = 15.5, 7.15, 11.35
    ring = block(x0, face, -w, w)
    south, east, north, west = m.walls(ring)
    base(m, x0, face+.5, -w-.35, w+.35, (0, 1, 2))
    for f in (south, north, west):
        f.panel(f.length/2, LEDGE, f.length, top-LEDGE, STONE, 0)
    # The front skin leaves the loggia open.
    for y, d, z, h in [(-(w+half)/2, w-half, LEDGE, head-LEDGE),
                       ((w+half)/2, w-half, LEDGE, head-LEDGE),
                       (0, 2*w, head, top-head)]:
        east.panel(y+w, z, d, h, STONE, 0)
    inner = m.wall((back, -half), (back, half))
    inner.panel(half, LEDGE, 2*half, head-LEDGE, STUCCO, 0)
    m.quad((back, -half, LEDGE), (face, -half, LEDGE), (face, half, LEDGE), (back, half, LEDGE), SMOOTH)
    m.quad((back, half, head), (face, half, head), (face, -half, head), (back, -half, head), PALE)
    for y, a, b in ((-half, back, face), (half, face, back)):
        # Return walls face into the opening.
        m.wall((b, y), (a, y)).panel((face-back)/2, LEDGE, face-back, head-LEDGE, SMOOTH, 0)
    flat_roof(m, x0, face, -w, w, 14.7, top)
    # Corner stones and the continuous cornice.
    for s in (.48, 2*w-.48):
        east.panel(s, LEDGE, .96, 9.45, SMOOTH, .035)
    for f in (south, north):
        f.panel((f.length-.48) if f is south else .48, LEDGE, .96, 9.45, SMOOTH, .035)
    m.sides(block(x0-.05, face+.05, -w-.05, w+.05), 14.72,
            block(x0-.24, face+.28, -w-.28, w+.28), 15.02, PALE)
    m.sides(block(x0-.24, face+.28, -w-.28, w+.28), 15.02,
            block(x0-.04, face+.04, -w-.04, w+.04), 15.13, PALE)
    # Four square piers, the lintel and the narrow clay canopy.
    for y in (-6.6, -2.2, 2.2, 6.6):
        m.box(face-.42, y, LEDGE, 1.2, 1.12, head-LEDGE, SMOOTH, top=False, bottom=False)
        m.box(face-.4, y, head-.34, 1.42, 1.32, .3, PALE)
    east.box(w, head, 14.7, .72, .78, SMOOTH, .12)
    east.box(w, head+.78, 15.1, 1.15, .27, PALE, .2)
    a, b = w-7.75, w+7.75
    low, high = head+1.06, head+1.52
    p, q, r, t = east.pt(a, low, .95), east.pt(b, low, .95), east.pt(b, high, .02), east.pt(a, high, .02)
    m.quad(p, q, r, t, TILE)
    m.quad(east.pt(a, low, .02), east.pt(b, low, .02), q, p, TIMBER)
    m.tri(east.pt(a, low, .02), p, t, TILE)
    m.tri(q, east.pt(b, low, .02), r, TILE)
    if m.detail:
        for i in range(39):
            s = a+.2+i*(b-a-.4)/38
            m.beam(east.pt(s, low+.04, .98), east.pt(s, high+.04, .03), .075, TILE, 4)
        # Carved faces are omitted. Plain discs keep their rhythm.
        for i in (-1, 0, 1):
            roundel(east, w+4.3*i, 13.82, .47, "cbb793", PALE, .05, .13, 14)
    # Balcony doors. The middle one has a pediment.
    for i, pane in ((-1, DARK), (0, ROOM), (1, ROOM)):
        s = half+4.4*i
        opening(m, inner, s, LEDGE+.08, 1.3, 2.95, pane, 5, 3, surround=.34)
        if m.detail:
            inner.box(s, LEDGE+3.42, 2.3, .34, .2, PALE, .1)
            if i == 0:
                pediment(inner, s, LEDGE+3.86, 2.6, .85, PALE, SMOOTH, .3)
    # Curved balcony lip and its iron railing.
    east.box(w, LEDGE-.62, 13.9, .95, .3, SMOOTH, .75)
    east.box(w, LEDGE-.32, 14.3, 1.25, .33, PALE, .82)
    rail = 1.3
    ends = (w-7, w+7)
    for z in (LEDGE+.13, LEDGE+1.08):
        east.box(w, z, 14, .06, .06, IRON, rail)
        for s in ends:
            m.beam(east.pt(s, z+.03, .05), east.pt(s, z+.03, rail), .03, IRON, 4)
    if m.detail:
        for i in range(57):
            s = ends[0]+i*14/56
            m.wire(east.pt(s, LEDGE+.05, rail), east.pt(s, LEDGE+1.1, rail), .016, IRON)
        for s in (w-6.9, w-2.2, w+2.2, w+6.9):
            m.wire(east.pt(s, LEDGE, rail), east.pt(s, LEDGE+2.35, rail), .03, IRON)
            m.wire(east.pt(s, LEDGE+2.35, rail), east.pt(s, LEDGE+2.55, rail-.35), .03, IRON)
    # Street doors under flat splayed heads.
    street = m.wall((face+.5, -w), (face+.5, w))
    for i in (-1, 0, 1):
        s = w+4.4*i
        street.panel(s, 1.3, 2.7, 2.35, TIMBER, .05)
        for j in (-1, 1):
            street.panel(s+.65*j, 1.5, 1.08, 2.02, ROOM if i+j else DARK, .08)
        if m.detail:
            for j in range(-2, 3):
                street.box(s+j*.62, 3.68, .4 if j else .55, .1, .78, PALE, .05)
            m.light(*street.pt(s, 3.2, 1.1), 4.4, "ffd09a")
    # Stone urns mark the two front corners.
    for y in (-9.15, 9.15):
        x = face-.6
        m.box(x, y, top, .82, .82, .42, SMOOTH)
        n = 10 if m.detail else 6
        m.lathe(x, y, [(.66, top+.42), (.6, top+.56), (.28, top+.68), (.47, top+1.0),
                       (.42, top+1.3), (.2, top+1.62), (.31, top+1.7), (.1, top+1.92), (0, top+2.05)],
                "c9b89a", n)


def wings(m):
    """Four lower corner blocks, flush with the outside of the hall."""
    for side in (-1, 1):
        for x0, x1, lo, hi in ((12.4, 20.8, 9.6, 13.1), (-20.95, -12.6, 9.4, 13.1)):
            y0, y1 = sorted((side*lo, side*hi))
            ahead = x0 > 0
            base(m, x0, x1+(.3 if ahead else 0), y0-.3*(side < 0), y1+.3*(side > 0),
                 ((0, 1) if side < 0 else (1, 2)) if ahead else ((0, 3) if side < 0 else (2, 3)))
            ring = block(x0, x1, y0, y1)
            m.sides(ring, LEDGE, ring, 13.9, STONE)
            flat_roof(m, x0, x1, y0, y1, 13.28, 13.9, .3)
            m.sides(block(x0-.04, x1+.04, y0-.04, y1+.04), 13.42,
                    block(x0-.16, x1+.16, y0-.16, y1+.16), 13.62, PALE)
            m.sides(block(x0-.16, x1+.16, y0-.16, y1+.16), 13.62,
                    block(x0-.03, x1+.03, y0-.03, y1+.03), 13.7, PALE)
            walls = m.walls(ring)
            if ahead:
                e, f = walls[1], walls[0 if side < 0 else 2]
                opening(m, e, e.length/2, LEDGE+.3, 1.15, 1.95, ROOM if side < 0 else DARK, 4, 2)
                e.panel(.4 if side < 0 else e.length-.4, LEDGE, .8, 8.1, SMOOTH, .025)
                f.panel(f.length-.4 if side < 0 else .4, LEDGE, .8, 8.1, SMOOTH, .025)
                # Side exit at the pavement.
                g = m.wall((x0, y0-.3), (x1, y0-.3)) if side < 0 else m.wall((x1, y1+.3), (x0, y1+.3))
                g.panel(g.length/2, .9 if side < 0 else 1.45, 1.75, 2.55, TIMBER, .05)
                if m.detail:
                    g.box(g.length/2, 3.62, 2.3, .22, .25, PALE, .06)
            else:
                f = walls[0 if side < 0 else 2]
                for j in range(2):
                    for z in (1.75, 6.3, 9.65):
                        opening(m, f, (j+.5)*f.length/2, z, 1.0, 1.75,
                                ROOM if (j, z, side) in ((0, 6.3, -1), (1, 9.65, 1)) else DARK,
                                3, 2, out=.3 if z < LEDGE else 0)


def hall(m):
    """Auditorium with clay side slopes around a broad flat roof."""
    x0, x1, wall, eave, flat = -12.6, 12.4, 12.75, 14.1, 7.05
    base(m, x0, x1, -13.05, 13.05, (0, 2))
    for side in (-1, 1):
        ends = ((x0, side*wall), (x1, side*wall))
        f = m.wall(*(ends if side < 0 else ends[::-1]))
        f.panel(f.length/2, LEDGE, f.length, 11.75-LEDGE, STONE, 0)
        lo, hi = 11.38, 14.3
        a, b = (x0, side*eave), (x1, side*eave)
        c, d = (x1, side*flat), (x0, side*flat)
        if side > 0:
            a, b, c, d = b, a, d, c
        m.quad((*a, lo), (*b, lo), (*c, hi), (*d, hi), TILE)
        # Dark soffit and gutter give the eave a readable shadow.
        e = m.wall(a, b)
        e.panel(e.length/2, lo-.2, e.length, .2, TIMBER, 0)
        m.quad(e.pt(0, lo-.2, -eave+wall), e.pt(e.length, lo-.2, -eave+wall),
               e.pt(e.length, lo-.2), e.pt(0, lo-.2), TIMBER)
        f.box(f.length/2, 10.62, f.length, .16, .3, PALE, .06)
        if m.detail:
            for i in range(25):
                f.box((i+.5)*f.length/25, 10.88, .17, 1.15, .28, TIMBER, .56)
        # Three tall lights sit above three wide ones on each side.
        for i in range(3):
            s = f.length*(i+.5)/3
            opening(m, f, s, 5.95, 1.95, 4.1, ROOM if (side, i) in ((-1, 2), (1, 0)) else DARK, 6, 4)
            opening(m, f, s, 2.75, 2.2, 1.45, ROOM if (side, i) == (-1, 0) else DARK, 3, 5, out=.3)
            if m.detail and i:
                f.box(f.length*i/3, LEDGE, .62, .16, 10.62-LEDGE, SMOOTH, .05)
    m.cap(block(x0, x1, -flat, flat), 14.3, DECK)
    if m.detail:
        for y in (-flat, flat):
            m.box(-.1, y, 14.24, 25, .22, .14, metal("8c7a68"), bottom=False)


def stage(m):
    """Tall stage house, hipped clay roof and long roof ventilator."""
    ring = block(-21.85, -12.65, -9.6, 9.6)
    base(m, -22.1, -12.6, -9.75, 9.75, (3,))
    m.sides(ring, LEDGE, ring, 16.9, STONE)
    x, eaves = -17.25, 16.75
    m.prism(block(-22.7, -11.8, -10.45, 10.45), eaves-.2, eaves, TIMBER, cap=False, bottom=True)
    hip(m, x, 0, eaves, 10.9, 20.9, 2.34, TILE)
    west, south, north = m.walls(ring)[3], m.walls(ring)[0], m.walls(ring)[2]
    for f in (west, south, north):
        f.box(f.length/2, 15.72, f.length, .18, .3, PALE, .06)
        if m.detail:
            n = round(f.length)
            for i in range(n):
                f.box((i+.5)*f.length/n, 16.27, .17, .8, .26, TIMBER, .4)
    for i in range(3):
        opening(m, west, (i+.5)*west.length/3, 7.0, 1.2, 2.4, ROOM if i == 2 else DARK, 4, 2)
    # Service door towards the alley.
    dock = m.wall((-22.1, 9.75), (-22.1, -9.75))
    dock.panel(6.2, .3, 3.1, 3.4, TIMBER, .05)
    if m.detail:
        for i in range(4):
            dock.panel(6.2, .95+i*.68, 3.1, .06, "463428", .075)
    m.light(*dock.pt(6.2, 4.1, .7), 4.2, "ffc98c")
    # A gabled metal lantern covers the ridge.
    x0, x1, w = -19.35, -16.15, 6.1
    mid = (x0+x1)/2
    m.sides(block(x0, x1, -w, w), 18.05, block(x0, x1, -w, w), 20.1, metal("5e6668"))
    a, b, c, d = [(*p, 20.1) for p in block(x0-.12, x1+.12, -w-.12, w+.12)]
    p, q = (mid, -w-.12, 20.78), (mid, w+.12, 20.78)
    roof = metal("7d8787")
    m.quad(b, c, q, p, roof)
    m.quad(d, a, p, q, roof)
    m.tri(a, b, p, roof)
    m.tri(c, d, q, roof)
    if m.detail:
        for x, sign in ((x0, -1), (x1, 1)):
            for i in range(13):
                m.box(x+.04*sign, -w+i*w/6, 18.2, .1, .1, 1.9, metal("8a9392"), bottom=False)


class Lower:
    """Move survey heights onto the local map datum."""
    def __init__(self, m):
        self.m, self.start = m, (len(m.faces), len(m.lights), len(m.wires))

    def apply(self):
        m, (f, l, w) = self.m, self.start
        def drop(p):
            return p[0], p[1], p[2]-GROUND
        m.faces[f:] = [(drop(a), drop(b), drop(c), tint) for a, b, c, tint in m.faces[f:]]
        m.lights[l:] = [(x, y, z-GROUND, *rest) for x, y, z, *rest in m.lights[l:]]
        m.wires[w:] = [(drop(a), drop(b), *rest) for a, b, *rest in m.wires[w:]]


def build(m):
    datum = Lower(m)
    hall(m)
    stage(m)
    wings(m)
    front(m)
    datum.apply()
    if m.detail:
        with m.drape():
            for side in (-1, 1):
                bench(m, 24.1, side*8.2, .1, 2, 1.5708)
                for i in range(3):
                    shrub(m, 22.2, side*(11+i*1.15), .05, .55, "687f48", 7)
