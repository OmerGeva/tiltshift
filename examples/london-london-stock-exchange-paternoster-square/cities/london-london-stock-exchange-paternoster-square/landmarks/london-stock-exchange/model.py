"""London Stock Exchange, 10 Paternoster Square. Stone wings around a glazed block."""
from math import hypot, pi, sin

from art import Wall, ashlar, edges, glass, metal, standing_seam, warm, window

# Generalized OS OpenMap Local outline, metres east and north of the origin.
OUTLINE = [(-35.97, -19.35), (12.87, -35.6), (33.86, -33.47), (28.05, 21.65),
           (27.36, 24), (25.27, 27.34), (23.02, 29.18), (17.64, 32.14),
           (-11.91, 41.82), (-10.87, 44.91), (-18.19, 48.16), (-22.84, 49.24),
           (-27.82, 48.78), (-32.18, 46.84), (-35.74, 43.64), (-38.45, 38.47),
           (-39.82, 29.13), (-35.12, -10.39), (-33.76, -12.73)]

PLACE = dict(name="London Stock Exchange", at=[-0.0990, 51.5150], angle=0,
             group="attraction", view=[-4, 0, 13, 18.2, 57, -24], detail=95,
             replace=[OUTLINE],
             lot=dict(ground=[(-37.4, -20.1), (12.8, -36.8), (35.2, -34.6), (29.2, 22.2),
                              (24.2, 30.2), (18.1, 33.3), (-10.3, 42.6), (-9.3, 45.6),
                              (-18, 49.4), (-23, 50.5), (-28.3, 50), (-33, 47.9),
                              (-36.8, 44.5), (-39.6, 39), (-41, 29.2), (-36.4, -10.6),
                              (-35.2, -12.7)], surface="plaza"))

STONE = ashlar("ddd5c4")
CAP = ashlar("cbc3b3")
SOFFIT = "b5633d"
FRAME = metal("858b8a")
BAND = "c9cdc8"
FIN = metal("a7b9ba")
PANE = glass("33454e")
CLEAR = glass("4b6671")
LEAD = standing_seam("7f878b")
LEAD_EDGE = metal("6c7478")
GRAVEL = "a69c8a"
PAVING = "bdb6a8"
PLANT = metal("90979a")
ROOM = window("d9b987")
DESK = window("bcc6c4")
SHOP = warm("e0ae70")

GROUND, STOREY = 5.2, 3.75
LEVEL = [0] + [GROUND+STOREY*i for i in range(8)]
LOGGIA = 8.95
WING, SLAB, EAVES = LEVEL[5], LEVEL[6], LEVEL[8]


def at(s, t):
    """s follows the square from its west corner, t runs back to Newgate Street."""
    return (-34+.9488*s-.117*t, -19.9-.3158*s+.9931*t)


def quad(*st):
    return [at(*p) for p in st]


def inset(ring, d):
    """Mitred parallel offset of a counterclockwise ring."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = hypot(b[0]-a[0], b[1]-a[1]), hypot(c[0]-b[0], c[1]-b[1])
        p = (-(b[1]-a[1])/u, (b[0]-a[0])/u)
        q = (-(c[1]-b[1])/v, (c[0]-b[0])/v)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((b[0]+(p[0]+q[0])*k, b[1]+(p[1]+q[1])*k))
    return out


def belt(m, ring, z, h, tint, depth, out=0, under=True, skip=()):
    """A projecting course. Its hidden back face is left open."""
    a, b = inset(ring, -out), inset(ring, depth)
    n = len(ring)
    for i in range(n):
        if i in skip:
            continue
        j = (i+1) % n
        m.quad((*a[i], z), (*a[j], z), (*a[j], z+h), (*a[i], z+h), tint)
        m.quad((*a[i], z+h), (*a[j], z+h), (*b[j], z+h), (*b[i], z+h), tint)
        if under and m.detail:
            m.quad((*b[i], z), (*b[j], z), (*a[j], z), (*a[i], z), tint)


def occupied(face, floor, bay):
    return (face*37+floor*floor*11+bay*23+floor*bay*7) % 19 in (1, 6, 11)


def lamp(face, floor, bay):
    return ROOM if (face+floor*3+bay) % 3 else DESK


def pier(m, w, s, z, top, width, depth=.62, back=.05):
    """Front and two returns. The glass core hides the back."""
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top), STONE)
    m.quad(w.pt(a, z, -depth-back), w.pt(a, z), w.pt(a, top), w.pt(a, top, -depth-back), STONE)
    m.quad(w.pt(b, z), w.pt(b, z, -depth-back), w.pt(b, top, -depth-back), w.pt(b, top), STONE)


def stone(m, face, a, b, floors, bays, top, start=0., width=.85, double=True):
    """Deep Portland stone frame, one lit pane per occupied bay."""
    w = Wall(m, a, b)
    pitch = (w.length-start)/bays
    base = LEVEL[floors[0]] if floors[0] != 2 else LOGGIA
    if start:
        pier(m, w, start/2, base, top, start)
    for i in range(bays+1):
        if i == 0 and start:
            continue
        s = start+pitch*i
        wide = width/2 if i in (0, bays) else width
        s += width/4 if i == 0 else -width/4 if i == bays else 0
        pier(m, w, s, base, top, wide)
    for f in floors:
        z, h = LEVEL[f], LEVEL[f+1]-LEVEL[f]
        if f == 2 and floors[0] == 2:
            z, h = LOGGIA+.2, LEVEL[3]-LOGGIA-.2
        for i in range(bays):
            s = start+pitch*(i+.5)
            inner = pitch-width
            if occupied(face, f, i):
                side = (i+f) % 2
                m_w = inner*.46 if double else inner*.9
                shift = (side-.5)*inner*.5 if double else 0
                w.panel(s+shift, z+.62, m_w, h-.8, SHOP if f == 0 else lamp(face, f, i), -.56)
            if m.detail and double and f:
                w.panel(s, z+.5, .16, h-.5, FRAME, -.5)


def ribbon(m, face, a, b, floors, pitch=2.35, phase=0):
    """Clear bays between pale vertical sunshades."""
    w = Wall(m, a, b)
    n = max(1, round(w.length/pitch))
    step = w.length/n
    for f in floors:
        z, h = LEVEL[f]+.42, LEVEL[f+1]-LEVEL[f]-.42
        for i in range(n):
            w.panel(step*(i+.28), z, step*.42, h, FIN, .16)
            if occupied(face, f, i+phase):
                w.panel(step*(i+.75), z+.1, step*.44, h-.25, lamp(face, f, i), .06)
            elif m.detail:
                w.panel(step*(i+.51), z, .09, h, FRAME, .06)


def east_wing(m):
    curve = OUTLINE[3:8]
    ring = [at(29, 11), at(49.4, 11), OUTLINE[1], *OUTLINE[2:4], *curve[1:],
            at(42, 72.5), at(34, 24)]
    m.prism(inset(ring, .6), 0, WING, PANE, cap=GRAVEL)
    hidden = (len(ring)-2, len(ring)-1)
    for f in (1, 2, 3, 4):
        belt(m, ring, LEVEL[f]-.3, .72 if f == 1 else .48, STONE, .62, -.14, skip=hidden)
    belt(m, ring, WING-.55, 1.35, STONE, .75, skip=hidden)
    stone(m, 1, ring[0], ring[1], (2, 3, 4), 6, WING-.5)
    # The projecting wing ends in a broad plain pier beside the loggia.
    stone(m, 2, ring[1], ring[2], (0, 1, 2, 3, 4), 3, WING-.5)
    stone(m, 3, ring[2], ring[3], (0, 1, 2, 3, 4), 4, WING-.5, start=4.6)
    stone(m, 4, ring[3], ring[4], (0, 1, 2, 3, 4), 15, WING-.5)
    for i in range(4, 8):
        stone(m, i+1, ring[i], ring[i+1], (0, 1, 2, 3, 4), 1, WING-.5, width=.6)
    stone(m, 9, ring[8], ring[9], (0, 1, 2, 3, 4), 6, WING-.5)

    # Glazed floor set back behind the stone parapet, following the round corner.
    top = [at(33, 17), at(54, 17), at(57, 9), (30.2, -29.1), (24.4, 20.7),
           (22.7, 24.1), (20.4, 26.2), (16.5, 28.2), at(41.5, 69), at(34, 24)]
    m.prism(top, WING, LEVEL[6]-.35, CLEAR, cap=GRAVEL)
    belt(m, top, LEVEL[6]-.35, .5, BAND, .2, .3, skip=(8, 9))
    belt(m, top, WING, .42, BAND, .2, .12, under=False, skip=(8, 9))
    for i in range(8):
        ribbon(m, i+11, top[i], top[i+1], (5,), phase=i)

    # Rooftop glazing and the long metal plant enclosure.
    z = LEVEL[6]
    a, b = quad((42, 22), (54, 22), (54, 34), (42, 34)), quad((43, 23), (53, 23), (53, 34), (43, 34))
    m.prism(a, z, z+1.5, PLANT, cap=False)
    m.sides(a, z+1.5, b, z+2.3, glass("8fa3a8"))
    m.cap(b, z+2.3, glass("8fa3a8"))
    a, b = quad((44, 34), (58, 34), (56, 60), (46, 60)), quad((46, 35), (56, 35), (54.5, 59), (47.5, 59))
    m.prism(a, z, z+2, PLANT, cap=False)
    m.sides(a, z+2, b, z+3.1, LEAD)
    m.cap(b, z+3.1, LEAD)
    for s, t, w, d, h in ((38.5, 20, 2.2, 3.4, 1.6), (38.8, 27, 1.8, 2.4, 1.3), (61, 14, 3.2, 2, .9)):
        m.box(*at(s, t), z, w, d, h, PLANT, -.32, bottom=False)
    if m.detail:
        for t in (39, 44, 49, 54):
            m.box(*at(51, t), z+3.1, 6, .5, .28, LEAD_EDGE, -.32, bottom=False)


def west_slab(m):
    curve = [*OUTLINE[9:17]]
    ring = [at(0, 8), at(7.6, 8), at(7.6, 58), at(24, 70), OUTLINE[8], *curve]
    top = SLAB+.7
    m.prism(inset(ring, .6), 0, SLAB, PANE, cap=GRAVEL)
    hidden = (1, 2, 3)
    for f in (1, 2, 3, 4, 5):
        belt(m, ring, LEVEL[f]-.3, .72 if f == 1 else .48, STONE, .62, -.14, skip=hidden)
    belt(m, ring, SLAB-.9, 1.6, STONE, .75, skip=hidden)
    floors = (0, 1, 2, 3, 4, 5)
    # Blank end toward the square. The modern engraved sundial is left out.
    for i in (0, 4):
        w = Wall(m, ring[i], ring[i+1])
        pier(m, w, w.length/2, 0, SLAB-.85, w.length)
    w = Wall(m, ring[1], ring[2])
    m.quad(w.pt(0, LOGGIA), w.pt(7, LOGGIA), w.pt(7, top), w.pt(0, top), STONE)
    for i in range(5, 12):
        w = Wall(m, ring[i], ring[i+1])
        stone(m, i+15, ring[i], ring[i+1], floors, 2 if w.length > 6 else 1, SLAB-.85, width=.75)
    end = ring[12]
    w = Wall(m, end, ring[0])
    split = w.length-7
    stone(m, 28, end, w.xy(split), floors, 9, SLAB-.85)
    pier(m, w, w.length-3.5, 0, SLAB-.85, 7)
    # Flat lead roof behind the blank gable.
    m.prism(quad((.9, 9), (7.2, 9), (7.2, 14.2), (.9, 14.2)), SLAB, SLAB+.55, LEAD)


def south_block(m):
    ring = quad((7.7, 3.2), (30, 3.2), (30, 15), (7.7, 15))
    m.prism(inset(ring, .6), LOGGIA-.1, LEVEL[5]+.1, PANE, cap=PAVING)
    for f in (2, 3, 4, 5):
        if f > 2:
            belt(m, ring, LEVEL[f]-.3, .5, STONE, .62, -.12, skip=(2,))
    belt(m, ring, LOGGIA-.1, .5, STONE, .62, skip=(2,))
    # Top storey is an open stone frame with glazing well behind it.
    belt(m, ring, SLAB-.6, 1.15, STONE, 1.5, skip=(2,))
    m.prism(inset(ring, 1.9), LEVEL[5]+.1, SLAB-.1, CLEAR, cap=False)
    m.cap(inset(ring, 1.4), SLAB+.12, PAVING)
    for i, bays in ((0, 7), (1, 4), (3, 4)):
        a, b = ring[i], ring[(i+1) % 4]
        stone(m, 31+i, a, b, (2, 3, 4), bays, SLAB-.55)
        if i < 2:
            w = Wall(m, inset(ring, 1.9)[i], inset(ring, 1.9)[i+1])
            for j in range(bays):
                s = w.length*(j+.5)/bays
                if occupied(40+i, 5, j):
                    w.panel(s, LEVEL[5]+.5, w.length/bays*.55, 2.5, ROOM, .05)
            if m.detail:
                g = Wall(m, a, b)
                g.panel(g.length/2, LEVEL[5]+.2, g.length-.8, .95, CLEAR, -.3)
    # Terrace balustrade and clipped planting.
    terrace = quad((11, 5.6), (28.4, 5.6), (28.4, 13.6), (11, 13.6))
    for a, b in edges(terrace) if m.detail else []:
        w = Wall(m, a, b)
        w.panel(w.length/2, SLAB+.1, w.length, 1.05, glass("91aaa9"), 0)
        w.panel(w.length/2, SLAB+.1, -w.length, 1.05, glass("91aaa9"), 0)
    for s, t in ((13, 11.7), (17.5, 10.4), (22, 11.6), (24.5, 8)):
        m.box(*at(s, t), SLAB+.12, 2.3, .8, .5, "77736a", -.32, bottom=False)
        if m.detail:
            for d in (-.7, 0, .7):
                x, y = at(s+d, t)
                m.ellipsoid(x, y, SLAB+1, .42, .42, .45, "47603a", 6, 4)
        else:
            m.box(*at(s, t), SLAB+.6, 2, .7, .7, "47603a", -.32, bottom=False)


def glazed_block(m):
    # The northwest end follows the stone curve about four metres inside it.
    ring = [at(3.6, 14.2), at(34, 14.2), at(42, 72.2), at(24, 72.2),
            (-26.7, 44.7), (-32.4, 41), (-35, 36.4), at(3.6, 50)]
    m.prism(ring, 0, EAVES, CLEAR, cap=False)
    for f, h in ((6, .55), (7, .4)):
        belt(m, ring, LEVEL[f]-.1, h, BAND, .2, .24)
    belt(m, ring, EAVES-.1, .5, BAND, .5, .55)
    for i in range(8):
        ribbon(m, 50+i, ring[i], ring[(i+1) % 8], (6, 7), phase=i*3)
    ribbon(m, 58, ring[0], ring[1], (5,))
    # The glass reaches the pavement between the two Newgate Street stone faces.
    w = Wall(m, ring[2], at(32.4, 72.2))
    for f in range(1, 6):
        w.box(w.length/2, LEVEL[f]-.1, w.length-.5, .3, .45, BAND, .1)
    ribbon(m, 59, ring[2], at(32.4, 72.2), (1, 2, 3, 4, 5))
    w.panel(w.length/2, .3, 3.2, 3.6, SHOP, .1)

    # Hipped lead roof, flat walkway and a sunken glazed well.
    z = EAVES+.4
    foot, ridge = inset(ring, -.45), inset(ring, 6.2)
    m.sides(foot, z, ridge, z+2.4, LEAD)
    # Matching corners keep the ring and well closed with no overlap.
    cx, cy = at(20.8, 43)
    well = [(cx+(x-cx)*.62, cy+(y-cy)*.70) for x, y in ridge]
    for (a, b), (c, d) in zip(edges(ridge), edges(well)):
        m.quad((*a, z+2.4), (*b, z+2.4), (*d, z+2.4), (*c, z+2.4), metal("8c908f"))
        m.quad((*d, z+.6), (*c, z+.6), (*c, z+2.4), (*d, z+2.4), CAP)
    m.cap(well, z+.6, glass("6f8b96"))
    if m.detail:
        for t in range(27, 62, 4):
            a, b = at(15.8+(t-27)*.03, t), at(25.2+(t-27)*.12, t)
            m.beam((*a, z+.72), (*b, z+.72), .11, FRAME, 4)


def loggia(m):
    # Shop glazing behind the colonnade, below the upper stone blocks.
    back = quad((1, 7), (30, 7), (30, 11.6), (49, 11.6), (49, 14), (1, 14))
    m.prism(back, 0, LOGGIA-.3, PANE, cap=False)
    for k, (a, b, n) in enumerate(((back[0], back[1], 9), (back[2], back[3], 6))):
        w = Wall(m, a, b)
        for i in range(n+1):
            w.box(w.length*i/n, 0, .8, .5, LOGGIA-.4, STONE, .1)
        for i in range(n):
            if (i*5+k) % 4 == 1:
                w.panel(w.length*(i+.5)/n, .5, w.length/n-1.3, 3, SHOP, .06)
    roof = quad((.6, .9), (49.35, .9), (49.35, 11.5), (30, 11.5), (30, 7.9), (.6, 7.9))
    m.prism(roof, LOGGIA-.35, LOGGIA-.05, LEAD, bottom=m.detail)
    belt(m, quad((0, .15), (49.3, .15), (49.3, 2.2), (0, 2.2)), LOGGIA-1.45, 1.5, STONE, 1, skip=(2,))
    front = Wall(m, at(0, 1.05), at(49.3, 1.05))
    rear = Wall(m, at(0, 5), at(49.3, 5))
    m.box(*at(1.35, 1.35), 0, 2.4, 1.6, LOGGIA-1.45, STONE, front.angle, bottom=False)
    pitch = front.length/8
    for i in range(9):
        s = min(max(pitch*i, .7), front.length-.75)
        if i:
            x, y = front.xy(s)
            m.column(x, y, 0, .62, LOGGIA-1.45, STONE, 12 if m.detail else 6, .53, cap=False)
            if m.detail:
                m.column(x, y, 0, .76, .3, STONE, 12)
                m.column(x, y, LOGGIA-1.85, .72, .4, STONE, 12, cap=False)
                x, y = rear.xy(s)
                m.column(x, y, 0, .5, LOGGIA-1.6, STONE, 8, cap=False)
    # Shallow brick-coloured arches spring between the columns.
    steps = 6 if m.detail else 2
    for i in range(8):
        a = pitch*i+.55
        b = pitch*(i+1)-.55
        for j in range(steps):
            p, q = j/steps, (j+1)/steps
            u, v = a+(b-a)*p, a+(b-a)*q
            h, k = 5.75+1.55*sin(pi*p), 5.75+1.55*sin(pi*q)
            m.quad(front.pt(u, h, -1.5), front.pt(v, k, -1.5),
                   front.pt(v, LOGGIA-1.3, -1.5), front.pt(u, LOGGIA-1.3, -1.5), SOFFIT)
            if m.detail:
                m.quad(front.pt(u, h, -4), front.pt(v, k, -4), front.pt(v, k, -1.5), front.pt(u, h, -1.5), SOFFIT)
    # Three low lead domes fill the recess beside the stone block.
    for s in (33.4, 39.7, 46):
        x, y = at(s, 5.7)
        n = 20 if m.detail else 10
        m.lathe(x, y, [(2.85, LOGGIA-.05), (2.75, LOGGIA+.25), (1.7, LOGGIA+.95), (.62, LOGGIA+1.2)], LEAD, n)
        m.column(x, y, LOGGIA+1.2, .62, .16, FRAME, 10 if m.detail else 6, .5, cap=CLEAR)
    if m.detail:
        for i in (1, 3, 5, 7):
            x, y = front.xy(pitch*(i+.5), -2.4)
            m.light(x, y, 4.8, 5.5, "ffc27a")


def build(m):
    east_wing(m)
    west_slab(m)
    south_block(m)
    glazed_block(m)
    loggia(m)
