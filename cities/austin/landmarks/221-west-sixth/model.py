"""221 West Sixth, its parking deck and 504 Lavaca, joined over Lavaca Street.

The city survey records the whole group as one building. X follows Sixth
Street eastward and heights are metres above grade beside Lavaca Street.
"""
from math import cos, pi, sin
from art import edges, glass, metal, mirror, pavers, rectangle, turf, window

PLACE = {'name': '221 West Sixth',
 'at': [-97.7452382, 30.2681552],
 'angle': -17.4,
 'group': 'building',
 'view': [0, 0, 40, 17.75, 56, -66],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [18, 31, 99]}

NAVY = glass("2b4366")
SKY = mirror("8fb2cb")
WHITE = "e9e8e2"
BRONZE = metal("4a3530")
SCREEN = "dcdcd7"
GRANITE = "66504a"
STUCCO = "e4e3de"
TAN = "c3ae9b"
DARK = "2c2b2d"
ROOMS = ("2f456a", "3a4557", "2c4467")   # dark by day, lit after dusk

BASE, ROOF = 12.3, 89.6          # top of the granite storeys, main roof
FLOORS = 19
RISE = (ROOF-BASE)/FLOORS


def chamfer(x0, y0, x1, y1, c):
    return [(x0+c, y0), (x1-c, y0), (x1, y0+c), (x1, y1-c),
            (x1-c, y1), (x0+c, y1), (x0, y1-c), (x0, y0+c)]


def hashed(*key):
    """Stable pseudo-random value from 0 to 1 for one room."""
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
        n ^= n >> 13
        n = (n*0x5bd1e995) & 0xffffffff
        n ^= n >> 15
    return (n & 0xffff)/65536


def screen(m, outer, inner, z, top, tint):
    """A thin parapet or plant screen with both faces and a flat rim."""
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(outer, top, tint, [inner[::-1]])


def tower(m):
    plan = chamfer(-4.7, 14.6, 40.6, 48.5, 1.55)
    m.prism(plan, BASE, ROOF+.35, NAVY, cap="bdbcb6")
    # Pane counts across one storey. The long sides have two white blocks.
    long = ((4, "b"), (2, ""), (5, "w"), (6, "b"), (5, "w"), (2, ""), (4, "b"))
    short = ((4, "b"), (2, ""), (8, "w"), (2, ""), (4, "b"))
    for side, wall in enumerate(m.walls(plan)):
        if side % 2:
            m.quad(wall.pt(0, BASE, .03), wall.pt(wall.length, BASE, .03),
                   wall.pt(wall.length, ROOF-3.1, .03), wall.pt(0, ROOF-3.1, .03), SKY)
            for i in range(FLOORS):
                wall.panel(wall.length/2, BASE+i*RISE, wall.length, 1.35, BRONZE, .08)
            wall.panel(wall.length/2, ROOF-3.1, wall.length, 3.45, BRONZE, .08)
            continue
        pattern = long if side in (0, 4) else short
        panes = sum(n for n, _ in pattern)
        w = wall.length/panes
        at = 0
        for n, tone in pattern:
            if tone:
                for i in range(FLOORS):
                    wall.panel((at+n/2)*w, BASE+i*RISE, n*w, 1.35,
                               WHITE if tone == "w" else BRONZE, .08)
            at += n
        # Louvred plant floor below the screens.
        wall.panel(wall.length/2, ROOF-3.1, wall.length, 3.45, BRONZE, .08)
        for i in range(FLOORS-1):
            for j in range(panes//2):
                if hashed(side, i, j) < .13:
                    wall.panel((2*j+1)*w, BASE+i*RISE+1.45, 2*w-.2, RISE-1.6,
                               window(ROOMS[(i+j) % 3]), .06)
        if m.detail:
            for j in range(panes+1):
                wall.panel(min(max(j*w, .06), wall.length-.06), BASE, .11,
                           ROOF-BASE-3.1, metal("241f22"), .12)
            for j in range(panes*2):
                wall.panel((j+.5)*w/2, ROOF-2.7, .16, 2.1, "241d1c", .13)

    # The canted boxes rise over each white block.
    for side, centres in ((0, (.306, .694)), (2, (.5,)), (4, (.306, .694)), (6, (.5,))):
        wall = m.walls(plan)[side]
        half = (5 if side in (0, 4) else 8)*wall.length/(56 if side in (0, 4) else 40)
        for c in centres:
            a, b = c*wall.length-half, c*wall.length+half
            z, top = ROOF+.35, 93.5
            m.quad(wall.pt(a, z, .1), wall.pt(b, z, .1), wall.pt(b, top, .95),
                   wall.pt(a, top, .95), "c9c9c4")
            m.quad(wall.pt(a, top, .95), wall.pt(b, top, .95), wall.pt(b, top, -.3),
                   wall.pt(a, top, -.3), SCREEN)
            m.quad(wall.pt(a, z, -.3), wall.pt(a, z, .1), wall.pt(a, top, .95),
                   wall.pt(a, top, -.3), SCREEN)
            m.quad(wall.pt(b, z, .1), wall.pt(b, z, -.3), wall.pt(b, top, -.3),
                   wall.pt(b, top, .95), SCREEN)

    # Four nested octagonal screens, higher toward the middle.
    tiers = ((-4.4, 14.9, 40.3, 48.2, 3.2, 92.7), (-2.7, 16.6, 38.6, 46.5, 5.2, 95.0),
             (-.8, 18.4, 37.2, 44.7, 6.6, 97.0), (1.1, 20.4, 36.1, 42.5, 7.2, 98.4))
    rims = []
    for x0, y0, x1, y1, c, top in tiers:
        ring = chamfer(x0, y0, x1, y1, c)
        screen(m, ring, chamfer(x0+.3, y0+.3, x1-.3, y1-.3, c-.12), ROOF+.35, top, SCREEN)
        rims.append((ring, top))
    if m.detail:
        for (a, za), (b, zb) in zip(rims, rims[1:]):
            for (p, q), (r, s) in zip(edges(a), edges(b)):
                for t in (.25, .75):
                    u = [p[k]+(q[k]-p[k])*t for k in (0, 1)]
                    v = [r[k]+(s[k]-r[k])*t for k in (0, 1)]
                    m.beam((*u, za-.3), (*v, zb-.5), .07, "bfc0bd", 4)

    # Plant house, cooling cells and the working deck around them.
    m.box(8, 30.4, ROOF+.35, 11, 11.8, 96.35-ROOF-.35, "eeede8", bottom=False)
    m.box(17.6, 30.4, ROOF+.35, 8.1, 11.8, 97.6-ROOF-.35, "f4f3ee", bottom=False)
    m.box(28.5, 30.4, ROOF+.35, 13.4, 11.8, 94.3-ROOF-.35, "8b8d8c", bottom=False)
    for x in (25.2, 31.3):
        m.box(x, 30.4, 94.3, 4.6, 10.2, 3.9, "a5a9a8", top="7a7e7e", bottom=False)
        for y in (27.8, 33):
            m.column(x, y, 98.2, 1.75, 1, "b9bcba", 14 if m.detail else 8, cap="4b4f50")


def granite(m, ring, z, top, skip=(), bay=7.4):
    """Polished brown piers with a deep fascia over shaded glass."""
    m.prism(ring, z, top, glass("28323c"), cap="e3e2dd")
    for k, wall in enumerate(m.walls(ring)):
        if k in skip or wall.length < 1:
            continue
        wall.box(wall.length/2, top-4.1, wall.length, .5, 4.35, GRANITE, .24)
        n = max(1, round(wall.length/bay))
        step = wall.length/n
        for i in range(n+1):
            s = min(max(i*step, .7), wall.length-.7)
            wall.box(s, z, 1.4, .5, top-4.1-z, GRANITE, .24)
        for i in range(n):
            s = (i+.5)*step
            if hashed(k, i, 91) < .4:
                wall.panel(s-step*.18, 2.6, step*.3, 3.1, window("4c4842"), .05)
            if m.detail:
                for j in (-1, 0, 1):
                    wall.panel(s+j*step*.2, z, .1, top-4.1-z, metal("3a2f2c"), .07)
                wall.panel(s, 6, step-1.4, .22, metal("3a2f2c"), .08)


def podium(m):
    granite(m, [(-4.2, 15.1), (40.6, 15.1), (40.6, 48), (-4.2, 48)], -3, BASE, skip=(1,))
    granite(m, [(40.6, 14.6), (50.3, 14.6), (50.3, 36.8), (40.6, 36.8)], -3, BASE-.03,
            skip=(1, 3))
    granite(m, [(50.3, .9), (78.8, .9), (78.8, 19), (76.6, 19), (76.6, 25.6), (79.4, 25.6),
                (79.4, 47), (77.9, 48.5), (51.8, 48.5), (50.3, 47)], -3, BASE, skip=(0,))
    # Low plant on the white roof, then the planted court by the garage.
    m.box(72, 27.3, BASE, 7.6, 4.6, 1.05, "b7bab8", bottom=False)
    m.box(54, 24.8, BASE, 3.6, 1.7, 1.2, "c2c4c1", bottom=False)
    m.box(71.6, 21.3, BASE, 2.6, 1.9, 1.5, "a9adab", bottom=False)
    m.box(35.4, 7.7, -2, 29.4, 13.4, 4.85, "a99b8c", top=pavers("b7a795"), bottom=False)
    m.box(32.6, 7, 2.85, 13, 8.4, .3, "a99b8c", top=turf("6f9150"), bottom=False)
    m.box(18.4, 9.4, -2, 4.4, 11.4, 8.4, "cfc8bd", top="e9e8e3", bottom=False)
    for x, y, h in ((42.8, 4.6, 6.1), (46.6, 9.8, 5.4), (24, 4.4, 4.9)):
        m.tree(x, y, 2.85, h, "oak")
    for x in (28, 44):
        m.light(x, 12.4, 5.4, 7, "ffcf96")


def deck(m):
    """Seven-level garage. Parking on the roof, open trays below."""
    x0, x1, y0, y1 = -5, 78.8, -33.4, .6
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    core = rectangle(cx, cy, w-2.4, d-2.4)
    m.prism(core, -3, 16.2, DARK, cap=False)
    levels = (4.3, 7.4, 10.5, 13.6)
    for z in levels:
        m.box(cx, cy, z-.55, w, d, 1.45, TAN)
    outer, inner = rectangle(cx, cy, w, d), rectangle(cx, cy, w-.5, d-.5)
    screen(m, outer, inner, 16.1, 17.45, TAN)
    m.cap(rectangle(cx, cy, w, d)[::-1], 16.1, "85786c")
    m.cap(inner, 16.7, "cfc5b4")
    for wall in m.walls(outer):
        n = round(wall.length/9.2)
        for i in range(n+1):
            s = min(max(wall.length*i/n, .5), wall.length-.5)
            wall.box(s, -3, .95, .8, 19.1, "b5a08e", -.5, top=False)
        if m.detail:
            wall.panel(wall.length/2, 17.45, wall.length, .07, metal("8c9092"), -.1)
            wall.panel(wall.length/2, 17.85, wall.length, .07, metal("8c9092"), -.1)
        for i in range(1, n, 2):
            m.light(*wall.xy(wall.length*(i+.5)/n, .4), 3.3, 5, "ffd7a2")
    # Lift core at the north edge, where the skybridge arrives.
    m.box(15.3, 2.3, -3, 14.4, 3.5, 27.5, "d8d2c6", top="efeee9", bottom=False)
    paint = ("e9e9e6", "2e3033", "8d9397", "7d2a2a", "31496b", "c4c2bb")
    for row, y in enumerate((-30.2, -19.6, -14, -3)):
        for i in range(27):
            x = 1.2+i*2.75
            if m.detail:
                m.box(x-1.37, y, 16.71, .12, 5, .02, "f3f0e6", bottom=False)
            if hashed(row, i, 5) < .27:
                tint = paint[int(hashed(i, row, 8)*6)]
                m.box(x, y, 16.95, 1.8, 4.5, .75, tint, bottom=False)
                if m.detail:
                    m.box(x, y-.15, 17.7, 1.6, 2.3, .55, glass("26313a"), top=tint, bottom=False)


def lavaca(m):
    """504 Lavaca. Four ribbon-window floors above five screened garage levels."""
    ring = chamfer(-113.3, -32.6, -30, 2.7, 1.5)
    m.prism(ring, 4.6, 38.3, STUCCO, cap="f2f2ee")
    screen(m, ring, chamfer(-112.9, -32.2, -30.4, 2.3, 1.4), 38.3, 38.95, STUCCO)
    m.cap(ring[::-1], 4.6, "b9b7b1")
    m.prism(rectangle(-74, -14, 68, 23), -4, 4.6, "4d4b4b", cap=False)
    for wall in m.walls(rectangle(-71.65, -14.95, 80.5, 32.5)):
        n = round(wall.length/9)
        for i in range(n):
            x, y = wall.xy(wall.length*i/n)
            m.box(x, y, -4, .95, .95, 8.6, "cac8c2", top=False, bottom=False)
    # Corner shop and the glazed office lobby beneath the overhang.
    m.box(-37.5, -28.5, -3.5, 12, 6.6, 8.1, "3b3a3c", top=False, bottom=False)
    m.box(-34.3, -2.4, -3.5, 7.6, 7.6, 8.1, glass("5f8a92"), top=False, bottom=False)
    m.box(-30.4, -2.4, .3, .1, 3, 2.7, window("5a6f70"), top=False, bottom=False)
    for side, wall in enumerate(m.walls(ring)):
        L = wall.length
        for k in range(4):
            z = 22.25+4*k
            wall.panel(L/2, z, L, 2.05, glass("29323b"), .05)
            n = max(1, round(L/3.2))
            for j in range(n):
                if L > 5 and hashed(side, k, j, 33) < .17:
                    wall.panel((j+.5)*L/n, z+.1, L/n-.25, 1.85, window(("2f3841", "36393d")[(j+k) % 2]), .08)
            if m.detail and L > 5:
                for j in range(1, 2*n):
                    wall.panel(j*L/n/2, z, .09, 2.05, "15191d", .1)
        for k in range(5):
            z = 5.75+2.85*k
            wall.panel(L/2, z, L, 1.25, "9c9181", .05)
            if m.detail and L > 5:
                n = round(L/3.2)
                for j in range(1, n):
                    wall.panel(j*L/n, z, .1, 1.25, "c9c4b8", .08)
    # Blank stair tower beside the bridge, and the entry ramp on the alley.
    m.prism([(-45.9, -3), (-30.1, -3), (-30.1, 6.6), (-45.9, 6.6)], 38.3, 42.1, STUCCO,
            cap="efefeb")
    m.prism([(-45.9, 2.6), (-30.1, 2.6), (-30.1, 6.6), (-45.9, 6.6)], -4, 38.3, "ebeae5",
            cap=False)
    m.box(-85.5, 4.5, -4, 55.6, 3.7, 10.3, "d3d1ca", top="a5a39d", bottom=False)
    # Barrel skylight and plant.
    for i in range(6):
        a, b = pi*i/6, pi*(i+1)/6
        p, q = (-16.7-4.1*cos(a), 38.3+2.6*sin(a)), (-16.7-4.1*cos(b), 38.3+2.6*sin(b))
        m.quad((-78.5, *p), (-49.5, *p), (-49.5, *q), (-78.5, *q), glass("b9c6c6"))
        for x, flip in ((-78.5, True), (-49.5, False)):
            tri = ((x, -16.7, 38.3), (x, *p), (x, *q))
            m.tri(*(tri[::-1] if flip else tri), "d9dad6")
    for x, y, w, d, h in ((-96.5, -12.5, 7.5, 8.5, 3.9), (-44, -15.5, 6.8, 6.8, 4.2),
                          (-88, -13, 3.2, 5, 2.2), (-37, -13, 4.2, 5.2, 1.9)):
        m.box(x, y, 38.3, w, d, h, "d4d6d4", bottom=False)
    if m.detail:
        for x in (-89, -87, -38.4, -36):
            m.column(x, -13, 40.2 if x > -50 else 40.5, .8, .35, "8b9092", 8, cap="4c5052")


def bridge(m):
    """Covered footbridge from 504 Lavaca to the garage lift core."""
    x0, x1, y0, y1 = -30.1, 8.1, 3.1, 6.5
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, 10.5, w, d, 1.6, "e2dfd6", top=False)
    m.box(cx, cy, 12.1, w, d-.3, 1.15, glass("333c42"), top=False, bottom=False)
    m.box(cx, cy, 13.25, w, d, .45, "e2dfd6", top=False)
    m.quad((x0, y0, 13.7), (x1, y0, 13.7), (x1, cy, 14.35), (x0, cy, 14.35), "efeee8")
    m.quad((x0, cy, 14.35), (x1, cy, 14.35), (x1, y1, 13.7), (x0, y1, 13.7), "efeee8")
    m.tri((x1, y0, 13.7), (x1, y1, 13.7), (x1, cy, 14.35), "e2dfd6")
    if m.detail:
        for wall in m.walls(rectangle(cx, cy, w, d-.3))[::2]:
            for i in range(1, 16):
                wall.panel(wall.length*i/16, 12.1, .12, 1.15, "d5d2c9", .06)
    for x in (-24, -11):
        m.light(x, cy, 10, 8, "ffe0b4")


def build(m):
    tower(m)
    podium(m)
    deck(m)
    lavaca(m)
    bridge(m)
