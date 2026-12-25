"""Clarke Quay Central on the Singapore River. A slab, a paired block, one mall podium."""
from math import hypot
from zlib import crc32
from art import glass, metal, pavers, turf, warm

# Podium edge, counterclockwise from the south corner. Estimated around the towers.
SOUTH = [(-12, -78), (80, 27)]
NOSE = [(80, 27), (84, 38), (82, 49), (74.5, 57.5), (62, 63), (47, 64.5), (34, 62.5)]
RIVER = [(12, 58.5), (-11.7, 51.2), (-66.5, 26.7), (-78, 20), (-84, 11), (-84, 2),
         (-58.1, -26.8), (-54.4, -23.5), (-32.8, -47.5), (-36.5, -50.8)]  # taxi stand recess
ATRIUM = [(36, 51), (13, 47)]              # open river entrance, below the canopy


def smooth(p, n=3):
    out = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        for k in range(n):
            t = k/n
            out.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t
                                 + (3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    return out+[p[-1]]


def outset(ring, d):
    """Mitred offset. Positive is outward for a counterclockwise ring."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        l, k = hypot(p[0]-a[0], p[1]-a[1]), hypot(b[0]-p[0], b[1]-p[1])
        n = ((p[1]-a[1])/l, (a[0]-p[0])/l)
        o = ((b[1]-p[1])/k, (p[0]-b[0])/k)
        q = d/max(.35, 1+n[0]*o[0]+n[1]*o[1])
        out.append((p[0]+(n[0]+o[0])*q, p[1]+(n[1]+o[1])*q))
    return out


CURVE = smooth(NOSE)
FULL = [SOUTH[0]]+CURVE+RIVER
BODY = [SOUTH[0]]+CURVE+ATRIUM+RIVER

PLACE = dict(name="Clarke Quay Central", at=[103.84668, 1.28911], angle=0,
             group="attraction", view=[0, 5, 44, 17.8, 57, 152], detail=70,
             replace=[outset(FULL, .4)],
             lot=dict(ground=outset(FULL, 1.2), surface="plaza"))

BLUE = glass("3f6f91")
DEEP = glass("345b78")
PALE = glass("8ba0a8")
SHOP = glass("6f8f99")
DARK = glass("2b3f4d")
WHITE = metal("e3e8e8")
STEEL = metal("a9b6bb")
LINE = metal("5b7f98")
ROOF = pavers("b9bdb9")
PLANT = metal("8f999c")
ROOM = (warm("8d8b7c"), warm("8b9a9f"), warm("948a74"))


def chance(*key):
    """Stable scatter from 0 to 100, shared by both detail levels."""
    return crc32(repr(key).encode()) % 101


def slab(u, v):
    """Metres along the tall slab from its west end, and out toward the river."""
    return (-64.2+.9135*u-.407*v, 21.2+.407*u+.9135*v)


def block(u0, u1, v0, v1):
    return [slab(u0, v0), slab(u1, v0), slab(u1, v1), slab(u0, v1)]


def tower(m, ring, z, top, tint, seed, floors, bay=3.05, crown=4.2, skip=()):
    """Glass skin, a louvred open crown and a scatter of white fins and rooms."""
    m.prism(ring, z, top, tint, cap=False)
    inner = outset(ring, -.55)
    m.prism(inner[::-1], top-crown*.72, top, STEEL, cap=False)
    m.cap(inner, top-crown*.72, ROOF)
    m.cap(ring, top, WHITE, holes=(inner[::-1],))
    step = (top-crown-z)/floors
    for j, face in enumerate(m.walls(ring)):
        if j in skip or face.length < 2:
            continue
        L, mid = face.length, face.length/2
        face.panel(mid, top-crown, L, crown, STEEL, .1)
        face.panel(mid, top-crown*.62, L, crown*.3, DARK, .16)
        n = max(1, round(L/bay))
        w = L/n
        for f in range(1, floors):
            if m.detail:
                face.panel(mid, z+f*step-.13, L, .26, LINE, .09)
        for f in range(floors):
            for i in range(n):
                k = chance(seed, j, f, i)
                s, y = (i+.5)*w, z+f*step
                if k < 11:
                    face.panel(s, y+.45, w*.78, step-1.05, ROOM[k % 3], .12)
                elif k < 24 and m.detail:
                    face.panel(s, y+.2, w*.94, step-.4, DEEP if k % 2 else PALE, .06)
                if k in (31, 47, 63, 88) and n > 2:
                    face.panel(i*w+.2, y, .3, step*1.8 if f < floors-1 else step, WHITE, .2)
        if m.detail:
            for i in range(1, n):
                face.panel(i*w, top-crown, .16, crown, WHITE, .22)
                if i % 2 == 0:
                    face.panel(i*w, z, .1, top-crown-z, LINE, .08)


def podium(m):
    floors = (0, 5.8, 11.2, 16.6, 22, 27.4)
    m.prism(BODY, 0, 27.4, SHOP, cap=False)
    for f, z in enumerate(floors[1:]):
        last = f == 4
        ring = outset(FULL if last else BODY, .7 if last else .38)
        low = z-.75
        m.prism(ring, low, z+(1.15 if last else .75), WHITE, cap=False)
        if not last:
            m.cap(ring, z+.75, WHITE, holes=(BODY[::-1],))
    # Underside of the big canopy over the river entrance.
    hood = [CURVE[-1], ATRIUM[0], ATRIUM[1], RIVER[0]]
    for a, b, c in ((0, 1, 2), (0, 2, 3)):
        m.tri(*[(*hood[i], 26.6) for i in (c, b, a)], WHITE)
        m.tri(*[(*hood[i], 26.6) for i in (a, b, c)], WHITE)
    m.cap(outset(FULL, .7), 28.55, ROOF)
    for x, y in ((29.5, 58.5), (18, 55.8)):
        m.column(x, y, 0, .65, 26.6, WHITE, 8, cap=False)

    curved = len(CURVE)-1
    for j, face in enumerate(m.walls(BODY)):
        L = face.length
        nose = 0 < j <= curved
        n = max(1, round(L/4.4))
        w = L/n
        for f in range(5):
            y = floors[f]+(.2 if f == 0 else .8)
            h = floors[f+1]-.8-y
            for i in range(n):
                k = chance("mall", j, f, i)
                s = (i+.5)*w
                if nose and f in (2, 3) and j > 3:
                    # Blank pale screen panels round the east nose.
                    face.panel(s, y, w*.96, h, STEEL if k % 5 else PALE, .1)
                elif k < (34 if f == 0 else 13):
                    face.panel(s, y+.25, w*.8, h-.5, ROOM[k % 3], .12)
                elif k > 74 and m.detail:
                    face.panel(s, y, w*.92, h, PALE if k % 2 else DARK, .07)
                if m.detail:
                    face.panel(i*w+.15, y, .13, h, WHITE, .2)
                    if 48 < k < 57 and f:
                        tint = ("d2b64f", "a65f78", "819e5b")[k % 3]
                        face.panel(s+w*.35, y, .4, h, metal(tint), .24)

    # Tall street portal beneath the roof edge on Eu Tong Sen Street.
    street = m.wall(*SOUTH)
    s = street.length*.43
    street.panel(s, .1, 31, 20.8, DARK, .47)
    street.box(s, 20.9, 32.5, 2.2, 1.2, WHITE, 1)
    for i in range(4):
        x, y = street.xy(s-13+i*8.7, 1)
        m.column(x, y, 0, .55, 20.9, WHITE, 8, cap=False)
    street.panel(s-6, 1, 5.2, 3.2, ROOM[0], .55)
    street.panel(s+7, 1, 5.2, 3.2, ROOM[1], .55)
    m.light(*street.xy(s, 2), 5, 13, "ffd39a")
    m.light(24, 57, 5, 13, "ffd39a")

    # Roof garden and low service rooms on the broad south deck.
    m.prism([(-52, -12), (-15, -49), (3, -29), (-24, -1)], 28.55, 29.1, WHITE,
            cap=turf("7c9666"))
    m.box(4, -17, 28.55, 17, 9, 3.4, PLANT, .855, ROOF, False)
    m.box(-62, -4, 28.55, 11, 7, 2.8, PLANT, -.84, ROOF, False)
    if m.detail:
        for x, y, h in ((-41, -14, 5), (-31, -23, 6), (-21, -33, 5), (-14, -39, 4.5),
                        (-27, -9, 5.5), (-13, -21, 5), (-5, -31, 5)):
            m.tree(x, y, 29.1, h)
    # Slender open trellis at the terrace edge. No lettering on it.
    edge = m.wall(slab(58, 5.6), slab(27, 5.6))
    edge.box(edge.length/2, 31.5, edge.length, 1.5, .22, STEEL)
    for i in range(8 if m.detail else 4):
        t = edge.length*(i+.5)/(8 if m.detail else 4)
        edge.box(t, 28.55, .22, .22, 2.95, STEEL)


def rooftop(m, x, y, z, w, d, h, angle):
    m.box(x, y, z, w, d, h, PLANT, angle, ROOF, False)
    if m.detail:
        m.box(x, y, z+h, w*.5, d*.55, .7, STEEL, angle, bottom=False)


def build(m):
    podium(m)
    # Tall office slab in two slipped sheets with a recessed slot.
    tower(m, block(0, 43.2, -15.2, 0), 28.55, 117.8, BLUE, 1, 21)
    tower(m, block(44.6, 60.2, -14.4, .9), 28.55, 120.1, BLUE, 5, 21)
    m.prism(block(43.2, 44.6, -13.4, -1.6), 28.55, 116.8, DARK, cap=ROOF)
    rooftop(m, *slab(24, -7.5), 114.7, 19, 6.5, 2.7, .419)
    rooftop(m, *slab(52, -6.8), 117, 8, 6, 2.6, .419)
    # The glazed shoulder rises above the mall at the west end.
    tower(m, block(-2.4, 23, -8, 4.3), 28.55, 37.2, PALE, 3, 2, 3.2, 1.3)

    # Paired blocks. The darker one turns a shallow curve to the river.
    head = [(39.5, 6.3), (54.8, 1.7), (68.3, 46.4), (62.4, 50.7), (54.4, 54.1), (47.4, 55.9),
            (40.8, 56.3), (39.2, 50.9), (43.7, 39.6), (46.9, 39.9), (49.5, 39.1)]
    tower(m, head, 28.55, 77, DEEP, 7, 11)
    arm = [(19.1, 12.5), (31.5, 8.7), (43.1, 39.4), (38.8, 51), (31.5, 53.2)]
    tower(m, arm, 28.55, 75.4, PALE, 11, 11, skip=(2,))
    rooftop(m, 53, 28, 73.98, 7, 17, 2.4, -.293)
    rooftop(m, 29.5, 29, 72.38, 6, 15, 2.4, -.293)
