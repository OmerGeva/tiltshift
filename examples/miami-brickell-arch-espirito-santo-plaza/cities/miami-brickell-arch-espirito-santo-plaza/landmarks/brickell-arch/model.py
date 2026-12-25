"""Brickell Arch, 1395 Brickell Avenue, Miami.

Local +X runs south along Brickell Avenue and +Y runs east toward the bay.
A raking plane is cut by an upright cylinder. Their crossing is the arch.
"""
from math import sqrt

from art import (ashlar, glass, leaf, metal, pavers, silvered,
                 standing_seam, warm, water, window)


PLACE = dict(name="Brickell Arch", at=[-80.191602404, 25.760672373],
             group="attraction", angle=-103.351, view=[0, 22, 66, 17.68, 60, 58],
             detail=80, replace=[[-29.9, -28, 29.9, 92.9]],
             lot=dict(ground=[-31, -29.2, 31, 94], surface="plaza"))

FRONT = silvered("438e95")
ARCH = silvered("2c727d")
SIDE = silvered("4d929b")
DARK = glass("24454e")
TEAL = glass("5d9999")
FIN = metal("a9bcbc")
RIM = metal("d3dfdd")
SCREEN = metal("8fa5a3")
STONE = ashlar("d2d0c7")
WHITE = "e4e5df"
DECK = pavers("cbc5b8")
MULLION = metal("7fa3a5")
LOUVRE = metal("59656a")
ROOM = warm("579fa9")
BRIGHT = window("5da5ad")
ROOF = "a9afab"
SEAM = standing_seam("d9dddb")
HEDGE = leaf("64874a")

W = 29.9            # half width of the front slab
TOP = 147.3
BACK = -15.2        # rear of the slab, seen above the main roof
SLOT = .6
RADIUS, CENTRE, FOOT, RAKE = 60.6, -20.85, -27.9, .0516
FLOOR = 4.07
COLUMNS = [SLOT, 3, 5.6, 8.2, 10.8, 13.4, 16, 18.6, 21.2, 23.8, 26.4, 28.4]
BODY = [(-29.6, -12.9), (29.6, -12.9), (26.4, 10.9), (-26.4, 10.9)]


def plane(z):
    return FOOT+RAKE*z


def drum(x):
    return CENTRE-RADIUS+sqrt(RADIUS**2-x*x)


def crossing(x):
    """Height at which the drum meets the raking plane."""
    return max(0., (drum(x)-FOOT)/RAKE)


def half_arch(z):
    rise = CENTRE-plane(z)
    return sqrt(RADIUS**2-(RADIUS-rise)**2) if rise > 0 else 0


def face(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def tray(m, ring, inner, base, floor, top, wall, deck, rim=RIM):
    """Walls, coping, the inside of the parapet and a sunken roof."""
    m.sides(ring, base, ring, top, wall)
    m.cap(ring, top, rim, [inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, rim)
    m.cap(inner, floor, deck)


def occupied(floor, bay, side):
    """The same scattered rooms at both levels, in groups of one to three."""
    group = (floor*7919+(bay//3)*104729+side*1299709) ^ (floor*(bay//3+3)*613)
    if group % 101 >= 21 or (floor*5+bay*3+side) % 7 in (0, 3):
        return None
    return BRIGHT if group % 5 == 0 else ROOM


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def flat(m, w, s, e, n, z, tint):
    m.quad((w, s, z), (e, s, z), (e, n, z), (w, n, z), tint)


def front(m):
    for side in (-1, 1):
        def strip(u, v, low, high, y, tint):
            """Quad between two columns. Mirrored without turning inside out."""
            p = [(side*u, y(u, low[0]), low[0]), (side*v, y(v, low[1]), low[1]),
                 (side*v, y(v, high[1]), high[1]), (side*u, y(u, high[0]), high[0])]
            m.quad(*(p if side > 0 else p[::-1]), tint)
        for i, (u, v) in enumerate(zip(COLUMNS, COLUMNS[1:])):
            a, b = crossing(u), crossing(v)
            strip(u, v, (0, 0), (a, b), lambda x, z: drum(x), ARCH)
            strip(u, v, (a, b), (TOP, TOP), lambda x, z: plane(z), FRONT)
            if m.detail:
                w = .055
                strip(v-w, v+w, (.2, .2), (max(.2, b-.3),)*2, lambda x, z: drum(v)-.07, MULLION)
                strip(v-w, v+w, (b+.3, b+.3), (TOP-.1,)*2, lambda x, z: plane(z)-.07, MULLION)
            for f in range(2, 36):
                z, t = f*FLOOR+.55, f*FLOOR+3.55
                tint = occupied(f, i, 1 if side > 0 else 2)
                if tint and t < b:
                    strip(u+.16, v-.16, (z, z), (t, t),
                          lambda x, h: drum(u)+(drum(v)-drum(u))*(x-u)/(v-u)-.06, tint)
                elif tint and z > a:
                    strip(u+.16, v-.16, (z, z), (t, t), lambda x, h: plane(h)-.06, tint)
        strip(COLUMNS[-1], W, (0, 0), (TOP, TOP), lambda x, z: plane(z), FRONT)
        # Bright folded mullion along the arch.
        curve = [(side*x, drum(x)-.05, crossing(x)) for x in COLUMNS]
        m.rail(curve if m.detail else curve[::2]+curve[-1:], .2, RIM, 4 if m.detail else 3)
        # Shadow slot up the centre line.
        z = crossing(SLOT)
        p = [(side*SLOT, drum(SLOT), 0), (side*SLOT, -19.7, 0),
             (side*SLOT, -19.7, TOP), (side*SLOT, plane(TOP), TOP), (side*SLOT, drum(SLOT), z)]
        if side > 0:
            p = p[::-1]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], DARK)
        # Knife-edged flank, then the return into the side recess.
        p = [(side*W, FOOT, 0), (side*W, BACK, 0), (side*W, BACK, TOP), (side*W, plane(TOP), TOP)]
        m.quad(*(p if side > 0 else p[::-1]), SIDE)
        def flank(y0, y1, z, top, tint, out=.05):
            a, b = (side*(W+out), y0), (side*(W+out), y1)
            face(m, *((a, b) if side > 0 else (b, a)), z, top, tint)
        for f in range(1, 36):
            if m.detail:
                flank(plane(f*FLOOR)+.05, BACK, f*FLOOR-.08, f*FLOOR+.08, FIN)
            for i in range(4):
                tint = occupied(f, i, 4 if side > 0 else 5)
                y = BACK-(i+1)*2.4
                if tint and y > plane(f*FLOOR+.5)+.2:
                    flank(y+.16, y+2.24, f*FLOOR+.55, f*FLOOR+3.55, tint)
        if m.detail:
            for i in range(1, 3):
                flank(BACK-i*2.4-.05, BACK-i*2.4+.05, 0, TOP, MULLION, .04)
        a, b = (side*W, BACK), (side*27.6, BACK)
        face(m, *((a, b) if side > 0 else (b, a)), 0, 133, SIDE)
        a, b = (side*27.6, BACK), (side*27.6, -12.9)
        face(m, *((a, b) if side > 0 else (b, a)), 0, 133, DARK)
        for i in range(32):
            if (i*7+(side > 0)*3) % 13 < 2:
                y = -14.95+(i % 2)*1.05
                a, b = (side*27.65, y), (side*27.65, y+.9)
                face(m, *((a, b) if side > 0 else (b, a)), 1.1+i*FLOOR, 3.6+i*FLOOR, ROOM)
    face(m, (-SLOT, -19.7), (SLOT, -19.7), 0, TOP, DARK)
    face(m, (W, BACK), (-W, BACK), 132.5, TOP, SIDE)
    y = plane(TOP)
    outline = [(-W, y), (-SLOT, y), (-SLOT, -19.7), (SLOT, -19.7), (SLOT, y), (W, y), (W, BACK), (-W, BACK)]
    if m.detail:
        well = rect(-W+1.3, -19.1, W-1.3, -16.4)
        m.cap(outline, TOP, RIM, [well[::-1]])
        m.sides(well[::-1], 146.6, well[::-1], TOP, RIM)
        m.cap(well, 146.6, ROOF)
        fins(m)
    else:
        m.cap(outline, TOP, RIM)


def fins(m):
    """Fine sunshades follow both glass surfaces at every storey."""
    for k in range(1, 36):
        z = k*FLOOR
        x = half_arch(z)
        for side in (-1, 1):
            path = [(W-.25, plane(z)), (max(SLOT, x+.45), plane(z))]
            runs = [path]
            if x > 2.5:
                inner = [c for c in COLUMNS[::2] if c < x-1.6]+[x-.45]
                runs.append([(u, drum(u)) for u in inner][::-1])
            for run in runs:
                run = [(side*u, v) for u, v in run]
                if side > 0:
                    run = run[::-1]
                for (a, b), (c, d) in zip(run, run[1:]):
                    m.quad((a, b-.34, z), (c, d-.34, z), (c, d-.34, z+.17), (a, b-.34, z+.17), FIN)
                    m.quad((a, b, z), (c, d, z), (c, d-.34, z), (a, b-.34, z), LOUVRE)


def entrance(m):
    # The shallow canopy sits under the drum. Rooms behind it are lit singly.
    m.prism(rect(-14, -25.1, 14, -20.6), 6.4, 6.75, FIN, RIM, bottom=True)
    for i in range(10):
        x = -12.6+i*2.8
        a, b = (x-1.05, drum(x-1.05)-.12), (x+1.05, drum(x+1.05)-.12)
        if i in (0, 2, 4, 5, 7, 8):
            face(m, a, b, .35, 5.5, BRIGHT if i in (4, 5) else ROOM)
        elif m.detail:
            face(m, a, b, .35, 5.5, DARK)
        if m.detail:
            m.box(x+1.4, drum(x+1.4)-.2, 0, .16, .3, 6.4, RIM, top=False, bottom=False)
    for x in (-13, 13):
        m.column(x, -24.5, 0, .22, 6.4, RIM, 6, cap=False)
    m.light(0, -24, 3.2, 10, "ffd09a")


def body(m):
    inner = [(-28.9, -12.4), (28.9, -12.4), (25.9, 10.4), (-25.9, 10.4)]
    tray(m, BODY, inner, 20, 133.2, 134.45, SIDE, ROOF)
    flat(m, -27.6, BACK, 27.6, -12.9, 133, ROOF)
    walls = m.walls(BODY)
    for side in (walls[1], walls[3]):
        south = side is walls[1]
        # Twelve balcony storeys, ten feet apart, stop short of the bay end.
        mid = 7.7 if south else side.length-7.7
        for k in range(12):
            z = 94.9+3.02*k
            side.panel(mid, z+.25, 15.2, 2.55, DARK, .07)
            for j in range(5):
                if (k*7+j*5+south*4+k*j) % 11 < 2:
                    side.panel(mid-6+j*3, z+.55, 2.4, 1.85, warm("55757a"), .12)
            if m.detail:
                side.box(mid, z, 15.8, 1.25, .26, RIM, .45)
                side.panel(mid, z+.26, 15.6, .95, TEAL, 1.02)
            else:
                side.panel(mid, z, 15.8, .95, TEAL, .3)
                side.panel(mid, z, 15.8, .3, RIM, .36)
        if m.detail:
            for k in range(6, 33):
                z = k*FLOOR
                if z < 94:
                    side.panel(side.length/2, z, side.length-.2, .17, FIN, .06)
                else:
                    side.panel(19.8 if south else side.length-19.8, z, 8, .17, FIN, .06)
        rooms(m, side, 2 if south else 3, lambda s, z: z > 90 and abs(s-mid) < 9.2)
    rooms(m, walls[2], 6, lambda s, z: z > 92 and abs(s-walls[2].length/2) < 13)
    rear(m, walls[2])


def rooms(m, wall, seed, leave):
    n = round(wall.length/2.4)
    pitch = wall.length/n
    for f in range(5, 32):
        for i in range(n):
            s, z = pitch*(i+.5), f*FLOOR
            tint = occupied(f, i, seed)
            if tint and z > (27 if seed == 6 else 21) and not leave(s, z):
                wall.panel(s, z+.55, pitch-.32, 3, tint, .07)
    if m.detail:
        for i in range(1, n):
            s = pitch*i
            top = 92 if leave(s, 100) else 134.3
            wall.panel(s, 20.6, .1, top-20.6, MULLION, .05)


def rear(m, side):
    s = side.length/2
    # An eleven-storey hotel atrium opens toward the bay behind louvres.
    side.box(s, 97.5, 19.8, .3, 36.8, glass("44666c") if m.detail else glass("7d9b9b"), .15)
    for i in range(14):
        if i*5 % 14 in (0, 3, 8):
            side.panel(s-7.8+(i*3 % 7)*2.6, 99.4+i*2.45, 2.1, 1.7, warm("668a8c"), .34)
    n = 26 if m.detail else 9
    for i in range(n):
        z = 97.7+36*i/n
        side.panel(s, z, 19.8, .42, SCREEN, .52)
        if m.detail:
            a, b = side.xy(s-9.9, .52), side.xy(s+9.9, .52)
            c, d = side.xy(s+9.9, .31), side.xy(s-9.9, .31)
            m.quad((*a, z+.42), (*b, z+.42), (*c, z+.42), (*d, z+.42), SCREEN)
    for t in (-10.75, 10.75):
        side.panel(s+t, 97.5, 1.35, 36.8, DARK, .07)
    side.box(s, 26, .55, .42, 71.5, RIM, .2)
    if m.detail:
        for t in (-9.9, -4.95, 0, 4.95, 9.9):
            side.panel(s+t, 97.5, .2, 36.4, RIM, .56)
        for k in range(7, 33):
            z = k*FLOOR
            if z < 97:
                side.panel(s, z, side.length-.2, .17, FIN, .06)
            else:
                for t in (-18.95, 18.95):
                    side.panel(s+t, z, 14.6, .17, FIN, .06)


def roof(m):
    for side in (-1, 1):
        m.box(side*18.9, -13.9, 133, 18.6, .7, 3.95, SIDE, top=RIM, bottom=False)
        m.box(side*14.1, -5.95, 133.2, 7.2, 11.5, 3.5, ROOF, top="b9beb9", bottom=False)
        m.box(side*18, 5, 133.2, 8, 4.5, 1.65, LOUVRE, top="959d9b", bottom=False)
        for x, y in ((25, 9.3), (26.3, .9), (27.3, -7.4)):
            m.beam((side*x, y, 134.2), (side*(x-1.7), y, 136), .12, FIN, 3)
            m.beam((side*(x-1.7), y, 136), (side*(x+1), y+.4, 136.5), .1, FIN, 3)
    m.box(0, 1.8, 133.2, 17.8, 17.4, .72, RIM, bottom=False)
    for i in range(7):
        x = (i-3)*2.3
        flat(m, x-.8, -6.4, x+.8, 10, 133.99, BRIGHT if i in (1, 4) else TEAL)


def podium(m):
    outer = rect(-29.7, -12.75, 29.7, 35.7)
    tray(m, outer, rect(-29.2, -12.2, 29.2, 35.7), 0, 20.5, 21.35, STONE, DECK, WHITE)
    # Four-storey water court, under a slightly bowed glass roof.
    n = 8 if m.detail else 4
    bow = [(-18+36*i/n, 25.7+.72*sqrt(max(0, 1-((2*i/n-1)**2)))) for i in range(n+1)]
    for (a, z), (b, t) in zip(bow, bow[1:]):
        m.quad((a, 10.9, z), (b, 10.9, t), (b, 35.8, t), (a, 35.8, z), TEAL)
    face(m, (18, 10.9), (18, 35.8), 20.5, 25.7, TEAL)
    face(m, (-18, 35.8), (-18, 10.9), 20.5, 25.7, TEAL)
    def height(x):
        for (a, z), (b, t) in zip(bow, bow[1:]):
            if x <= b:
                return z+(t-z)*(x-a)/(b-a)
        return bow[-1][1]
    for i, j in ((1, 2), (3, 0), (4, 4), (6, 1), (6, 3), (2, 5)):
        a, y = -15.75+i*4.5, 11.7+j*4
        m.quad((a+.2, y+.2, height(a+.2)+.07), (a+4.3, y+.2, height(a+4.3)+.07),
               (a+4.3, y+3.4, height(a+4.3)+.07), (a+.2, y+3.4, height(a+.2)+.07), warm("65a0a0"))
    if m.detail:
        for i in range(17):
            x = -18+i*2.25
            flat(m, x-.09, 10.9, x+.09, 35.7, height(x)+.12, RIM)
        for j in range(12):
            y = 12.3+j*2.08
            for (a, z), (b, t) in zip(bow, bow[1:]):
                m.quad((a, y-.08, z+.1), (b, y-.08, t+.1), (b, y+.08, t+.1), (a, y+.08, z+.1), RIM)
    for x in (-22, 22):
        m.box(x, 23.4, 20.5, 3, 12.1, .45, RIM, bottom=False)
        flat(m, x-1.2, 17.7, x+1.2, 29.1, 21.02, glass("3f8582"))
    walls = m.walls(outer)
    for wall in (walls[1], walls[3]):
        for i in range(8):
            s = 3.3+i*6
            lit = i in (2, 5)
            wall.panel(s, .3, 4.6, 5.2, warm("4b6a70") if lit else DARK, .07)
            wall.panel(s, 8.1, 4.6, 10.2, LOUVRE, .07)
            if m.detail:
                for k in range(5):
                    wall.panel(s, 9.5+k*1.8, 4.6, .22, SCREEN, .13)
        wall.box(wall.length/2, 6.1, 46, 1.1, .4, WHITE, .5)


def garage(m):
    outer = rect(-29.45, 35.8, 29.45, 92.9)
    m.sides(outer, 0, outer, 36.1, STONE)
    m.cap(outer, 35, DECK)
    for x in (-29.15, 29.15):
        m.box(x, 76.4, 35, .6, 33, 2.95, WHITE, bottom=False)
    m.box(0, 92.6, 35, 57.7, .6, 3.15, WHITE, bottom=False)
    walls = m.walls(outer)[1:]
    for wall in walls:
        if wall is walls[1] or wall is walls[0] or wall is walls[2]:
            bays = 9
            pitch = (wall.length-2)/bays
            for k in range(10):
                z = 4.6+k*3
                if m.detail:
                    for i in range(bays):
                        wall.panel(1+pitch*(i+.5), z, pitch-.75, 1.5, LOUVRE, .06)
                else:
                    wall.panel(wall.length/2, z, wall.length-2.7, 1.5, LOUVRE, .08)
                for i in range(bays):
                    if (k*5+i*7+k*i) % 19 == 3:
                        wall.panel(1+pitch*(i+.5), z+.2, 2.2, 1, warm("69777a"), .14)
            for i in (1, 4, 7):
                wall.panel(1+pitch*(i+.5), .2, pitch-1, 3.6, DARK, .06)
    pavilion(m)
    # Artificial lawn on the north side, a lap pool on the south.
    flat(m, -28.1, 60.6, 9, 92, 35.08, leaf("6f9c48"))
    m.box(9.4, 76.4, 35, .5, 31.8, 3, WHITE, bottom=False)
    m.box(19.25, 76.4, 35, 19.1, 31.8, 1.8, WHITE, top=DECK, bottom=False)
    m.box(19.5, 74.8, 36.8, 7.8, 22.5, .12, WHITE, bottom=False)
    flat(m, 16.1, 64, 22.9, 85.5, 36.97, water("58c4cf"))
    m.column(20, 89.2, 36.8, 1.45, .35, WHITE, 12 if m.detail else 6, cap=water("58c4cf"))
    m.box(12.8, 74.6, 36.8, 2, 24, 1.1, HEDGE, bottom=False)
    m.box(27.9, 76, 36.8, 1.5, 30, 1.1, HEDGE, bottom=False)
    m.box(-28.4, 76, 35, .8, 31, 2.7, HEDGE, bottom=False)
    for x, y, h in ((25.5, 62.6, 8.4), (13, 62.6, 7.8), (25.6, 71.6, 6.6), (12.9, 71.4, 5.8), (25.6, 89.4, 8.7)):
        m.tree(x, y, 36.8, h, "palm")
    if m.detail:
        for i in range(8):
            m.box(24.8, 66+i*2.45, 36.8, 1.9, .7, .38, "f1eee4", bottom=False)
        m.light(19.5, 70, 37.6, 7, "79d5d8")
        m.light(19.5, 80, 37.6, 7, "79d5d8")


def pavilion(m):
    eaves = rect(-29.6, 39.5, 29.6, 60.2)
    court = rect(15, 46, 24.2, 55.2)
    plant = rect(-27.7, 42.2, -11.3, 57)
    m.sides(eaves, 40, eaves, 40.6, WHITE)
    m.cap(eaves, 40.6, SEAM, [court[::-1], plant[::-1]])
    m.cap(eaves[::-1], 40, WHITE)
    shell = rect(-28.6, 40.5, 28.6, 58.9)
    m.sides(shell, 35, shell, 40, STONE)
    for ring, floor, tint in ((court, 40.05, DECK), (plant, 40.05, LOUVRE)):
        m.sides(ring[::-1], floor, ring[::-1], 40.6, WHITE)
        m.cap(ring, floor, tint)
    for i in range(9):
        x = -25.4+i*6.35
        face(m, (x+2.4, 58.98), (x-2.4, 58.98), 37.1, 39.7, warm("4b6a70") if i in (1, 4, 6) else DARK)
        face(m, (x-2.4, 40.42), (x+2.4, 40.42), 35.4, 39.6, warm("4b6a70") if i in (2, 7) else DARK)
    m.box(0, 53.1, 40.6, 15.2, 6, 2.5, WHITE, top="a5a7a0", bottom=False)
    for y in (44.6, 49.6, 54.6):
        m.column(-19.5, y, 40.05, 2, .3, "b8b6aa", 12 if m.detail else 6, cap="6c5f55")
    n = 15 if m.detail else 7
    for i in range(n):
        x = -27.2+15.4*i/(n-1)
        flat(m, x-.17, 42.2, x+.17, 57, 40.55, WHITE)
    for x in (-17.3, 17.4):
        m.box(x, 37.6, 35, 17.4, 2.3, 1.25, HEDGE, bottom=False)


def build(m):
    front(m)
    entrance(m)
    body(m)
    roof(m)
    podium(m)
    garage(m)
