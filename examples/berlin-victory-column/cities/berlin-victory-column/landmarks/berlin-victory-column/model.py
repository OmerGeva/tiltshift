"""Berlin Victory Column (Siegessäule). Granite base, round hall, fluted drums and a gilded Victoria.

The total height, platform level, figure height, base width and the 60 cannon barrels are
published. Other levels, the hall, the figure's pose and the paving are rounded estimates
judged by eye. Metres, with the south entrance on -Y. Victoria looks west, along -X.
"""
from math import cos, pi, sin, tau
from art import circle, edges, metal, pavers, standing_seam, washed

TOP, PLATFORM = 67, 50.66
TERRACE = 1.2
FLOOR = 8.7                      # round hall
DRUMS = [(19.9, 2.56), (26.6, 2.48), (33.3, 2.4), (40, 2.32)]
SHAFT_TOP = 46.9
FLUTES = 20

# One corner of the stepped, cross-shaped base. The other three repeat it.
CORNER = [(12.65, 8), (11.6, 8), (11.6, 11.6), (8, 11.6), (8, 12.65)]
BASE = [p for t in range(4) for p in
        [((x, y), (-y, x), (-x, -y), (y, -x))[t] for x, y in CORNER]]

PLACE = dict(name="Berlin Victory Column", at=[13.350095, 52.51451], angle=6.3,
             group="attraction", view=[0, 0, 30, 17.7, 62, 38], detail=60, anchor=[0, 0, 69],
             # The map draws the paved circle as a building of its own, so clear that too.
             replace=[circle(0, 0, 30.2, 32)],
             lot=dict(ground=circle(0, 0, 55.5, 48), surface="lawn"))

GRANITE = "7d544a"
GRANITE_LIGHT = "8c6256"
GRANITE_DARK = "66443c"
STONE = washed("8a8070")
STONE_DARK = washed("6f675a")
BRONZE = "39403c"
COPPER = "6fa08c"
ROOF = standing_seam("5f5a58")
GOLD = washed("f0b52e")
GOLD_DEEP = washed("cf8f1c")
GOLD_RAIL = metal("d9a632")
IRON = "33383a"
PAVING = pavers("cdbfaa")
STEP = "c8baa5"
HEDGE = "3f6535"
MOSAIC = [washed(c) for c in ("b98d3a", "7a4334", "4c5a66", "c79f48", "6a6046", "8d5040", "a99a78", "48525a")]


def scaled(ring, d):
    """Grow the stepped base outline by a distance on both axes."""
    return [(x+(d if x > 0 else -d), y+(d if y > 0 else -d)) for x, y in ring]


def annulus(m, inner, outer, z, tint, n):
    m.cap(circle(0, 0, outer, n), z, tint, [circle(0, 0, inner, n)[::-1]])


def grounds(m):
    n = 48 if m.detail else 20
    annulus(m, 24, 30, .12, PAVING, n)
    for t in range(4):
        def turn(x, y):
            return ((x, y), (-y, x), (-x, -y), (y, -x))[t]
        ring = [turn(x, y) for x, y in ((29.4, -5), (55, -5), (55, 5), (29.4, 5))]
        m.cap(ring, .1, PAVING)
        # Low hedges frame each lawn, along the paths and the outer edge.
        steps = 8 if m.detail else 3
        arc = [(54*cos(a), 54*sin(a)) for a in (.105+(pi/2-.21)*i/steps for i in range(steps+1))]
        inside = [(x*52.8/54, y*52.8/54) for x, y in arc]
        for i in range(steps):
            m.prism([turn(*p) for p in (arc[i], arc[i+1], inside[i+1], inside[i])], 0, 1, HEDGE)
        for box in (((30.6, 5.6), (53.4, 5.6), (53.4, 6.7), (30.6, 6.7)),
                    ((5.6, 30.6), (6.7, 30.6), (6.7, 53.4), (5.6, 53.4))):
            m.prism([turn(*p) for p in box], 0, 1, HEDGE)
    # Stairs down to the two pedestrian tunnels.
    for s in (-1, 1):
        m.box(s*46.5, 0, .1, 9, 4.6, .05, "3d3a38")
        for y in (-2.3, 2.3):
            m.box(s*46.5, y, 0, 9.6, .4, 1.1, STEP)
        m.box(s*51.2, 0, 0, .4, 5, 1.1, STEP)
    rings = 6 if m.detail else 3
    for i in range(rings):
        r, low = 24.8-2.6*i/(rings-1), TERRACE*i/rings
        m.column(0, 0, low, r, TERRACE/rings, STEP, n, cap=PAVING if i == rings-1 else STEP)


def base(m):
    plinth, body = scaled(BASE, .25), scaled(BASE, -.1)
    m.prism(plinth, TERRACE, 1.75, GRANITE_DARK)
    m.prism(plinth, 1.75, 2.35, GRANITE, roof=body, cap=False)
    m.prism(body, 2.35, 5.5, GRANITE, cap=False)
    m.prism(scaled(BASE, .3), 5.5, 5.95, GRANITE_LIGHT, bottom=True)
    m.prism(scaled(BASE, 0), 5.95, 6.5, GRANITE, cap=ROOF)
    # Shallow metal roof up to the round steps.
    m.lathe(0, 0, [(11.2, 6.5), (8.6, 7)], ROOF, 40 if m.detail else 16)
    for t in range(4):
        def turn(x, y):
            return ((x, y), (-y, x), (-x, -y), (y, -x))[t]
        wall = m.wall(turn(-7.9, -12.55), turn(7.9, -12.55))
        mid = wall.length/2
        wall.panel(mid, 3, 13, 2.15, BRONZE, .06)
        if m.detail:
            wall.box(mid, 2.82, 13.3, .2, .18, GRANITE_DARK)
            wall.box(mid, 5.15, 13.3, .2, .16, GRANITE_DARK)
            # Crowded figures suggest the four battle reliefs.
            for i in range(22):
                s = mid-6.1+12.2*(i+.5)/22
                h = .95+.5*((i*7) % 5)/5
                lean = .12*((i*3) % 4-1.5)
                p, q = wall.pt(s, 3.12, .1), wall.pt(s+lean, 3.12+h, .13)
                m.beam(p, q, .2, "4a524d", 3)
                x, y, z = wall.pt(s+lean, 3.3+h, .14)
                m.box(x, y, z, .28, .2, .26, "525b55", wall.angle, bottom=False)
        if t == 0:
            wall.panel(mid, TERRACE, 1.5, 1.55, "1d1b1a", .32)
    if m.detail:
        for i in range(14):
            a = tau*(i+.5)/14
            m.box(9.6*cos(a), 9.6*sin(a), 6.72, .8, .8, .25, "777f83", a, bottom=False)


def hall(m):
    n = 48 if m.detail else 16
    m.lathe(0, 0, [(8.6, 6.5), (8.6, 7.4), (8.2, 7.4), (8.2, 8.05), (7.85, 8.05), (7.85, FLOOR), (3.4, FLOOR)],
            GRANITE, n)
    # Drum behind the columns, with Anton von Werner's glass mosaic suggested in blocks.
    m.lathe(0, 0, [(3.55, FLOOR), (3.55, 10.2)], "6d6660", n)
    m.lathe(0, 0, [(3.55, 10.2), (3.55, 14.7)], MOSAIC[4], n)
    k = 40 if m.detail else 12
    rows = (10.4, 11.3, 12.2, 13.1, 14.3) if m.detail else (10.4, 12.4, 14.3)
    for j, (low, high) in enumerate(zip(rows, rows[1:])):
        for i in range(k):
            # Half a block of offset per row, so figures rather than stripes come to mind.
            a, b = tau*(i+j/2)/k, tau*(i+1+j/2)/k
            pick = (i*i*3+j*11+i*(j+2)) % 13
            tint = MOSAIC[pick % 8 if pick < 8-2*(j == len(rows)-2) else 0]
            r = 3.62
            m.quad((r*cos(a), r*sin(a), low), (r*cos(b), r*sin(b), low),
                   (r*cos(b), r*sin(b), high), (r*cos(a), r*sin(a), high), tint)
    for z in (10.25, 14.3):
        m.lathe(0, 0, [(3.7, z), (3.7, z+.18)], GOLD, n)
    for i in range(16):
        a = tau*(i+.5)/16
        x, y = 7.2*cos(a), 7.2*sin(a)
        if m.detail:
            m.lathe(x, y, [(.66, FLOOR), (.62, 9.05), (.48, 9.3), (.42, 14)], GRANITE_LIGHT, 9)
            m.lathe(x, y, [(.44, 13.95), (.6, 14.4)], BRONZE, 8)
            m.box(x, y, 14.4, 1.2, 1.2, .3, BRONZE, a)
        else:
            m.column(x, y, FLOOR, .48, 6, GRANITE_LIGHT, 6, cap=False)
    # Entablature, closed underneath, with a copper gutter and flat roof.
    m.cap(circle(0, 0, 7.75, n)[::-1], 14.7, GRANITE_DARK)
    m.lathe(0, 0, [(7.75, 14.7), (7.75, 15.95), (8.3, 16.3), (8.3, 16.85), (8.05, 17)], GRANITE, n)
    m.lathe(0, 0, [(8.05, 17), (7.75, 17.12)], COPPER, n)
    m.lathe(0, 0, [(7.75, 17.1), (3.3, 17.3)], ROOF, n)
    if m.detail:
        m.lathe(0, 0, [(7.8, 15.3), (7.8, 15.36)], GRANITE_DARK, n)
        for i in range(16):
            a = tau*i/16
            m.ellipsoid(8.38*cos(a), 8.38*sin(a), 16.6, .2, .2, .22, BRONZE, 6, 4)
        # Gilded railing between the columns.
        for i in range(32):
            a, b = tau*i/32, tau*(i+1)/32
            p, q = (7.7*cos(a), 7.7*sin(a)), (7.7*cos(b), 7.7*sin(b))
            m.beam((*p, FLOOR), (*p, 9.95), .045, GOLD_RAIL, 3)
            for z in (9.2, 9.8):
                m.beam((*p, z), (*q, z), .025, GOLD_RAIL, 3)


def fluted(r, depth=.17):
    """Ring with 20 flutes, flat ridges between them."""
    ring = []
    for i in range(FLUTES):
        for t, d in ((-.09, 0), (.09, 0), (.3, depth*.8), (.5, depth), (.7, depth*.8)):
            a = tau*(i+t)/FLUTES
            ring.append(((r-d)*cos(a), (r-d)*sin(a)))
    return ring


def shaft(m):
    n = 40 if m.detail else 14
    m.lathe(0, 0, [(3.35, 17.2), (3.35, 18.3), (3.45, 18.5), (3.4, 18.85), (3.05, 19), (2.95, 19.3),
                   (2.95, 19.5), (2.6, 19.7), (2.6, 19.9)], STONE, n)
    tops = [z for z, _ in DRUMS[1:]]+[SHAFT_TOP]
    for k, ((z, r), top) in enumerate(zip(DRUMS, tops)):
        upper = r-.06
        if m.detail:
            m.sides(fluted(r), z+.5, fluted(upper), top-.75, STONE)
            m.cap(fluted(r), z+.5, STONE_DARK)
        else:
            m.column(0, 0, z+.5, r-.07, top-z-1.25, STONE_DARK, n, upper-.07, cap=False)
        # Plain bands where the drums meet.
        m.lathe(0, 0, [(r+.03, z), (r+.03, z+.5), (r-.2, z+.5)], STONE, n)
        m.lathe(0, 0, [(upper-.2, top-.75), (upper, top-.75), (upper, top-.4), (upper+.16, top-.25), (upper, top)], STONE, n)
        trophies(m, k, z, r)


def trophies(m, k, z, r):
    """Gilded cannon barrels stand in the flutes of the lower drums, laurel in the top one."""
    count = FLUTES if m.detail else FLUTES//2
    for i in range(count):
        a = tau*(i+.5)/count
        x, y = (r+.02)*cos(a), (r+.02)*sin(a)
        if k == 3:
            m.beam((x, y, z+.75), (x, y, z+2.5), .15 if m.detail else .2, GOLD, 5 if m.detail else 3, .1)
            if m.detail:
                m.ellipsoid(x, y, z+2.55, .17, .17, .17, GOLD, 5, 3)
            continue
        size = 5 if m.detail else 3
        m.column(x, y, z+.65, .2 if m.detail else .26, 2.15, GOLD, size, .13)
        if m.detail:
            m.column(x, y, z+2.65, .17, .15, GOLD, 6)
            wreath = z+1.25 if k else z+1.5
            m.lathe(x, y, [(.2, wreath-.16), (.36, wreath), (.2, wreath+.18)], GOLD_DEEP, 6)
            if k == 0:
                # A garland links the lowest barrels.
                b = a+tau/FLUTES
                path = [((r+.16)*cos(a+(b-a)*t/3), (r+.16)*sin(a+(b-a)*t/3), z+1.35-.5*sin(pi*t/3))
                        for t in range(4)]
                m.rail(path, .13, GOLD_DEEP, 4)


def octagon(r):
    return circle(0, 0, r, 8, pi/8)


def head(m):
    """Eagle capital, octagonal platform with a gilded parapet and the figure's pedestal."""
    n = 32 if m.detail else 12
    m.lathe(0, 0, [(2.26, 46.9), (2.42, 47.1), (2.3, 47.3), (2.45, 48.4), (2.95, 49.5)], STONE_DARK, n)
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            c, s = cos(a), sin(a)
            m.ellipsoid(2.72*c, 2.72*s, 48.2, .32, .36, .8, STONE_DARK, 6, 4, a)
            m.ellipsoid(2.98*c, 2.98*s, 49.1, .2, .18, .24, STONE_DARK, 5, 4, a)
            for t in (-1, 1):
                u, v = 2.68*c-t*.55*s, 2.68*s+t*.55*c
                m.ellipsoid(u, v, 48.5, .16, .3, .75, STONE, 5, 4, a)
            b = a+tau/16
            m.ellipsoid(2.75*cos(b), 2.75*sin(b), 48.7, .18, .5, .22, STONE, 5, 3, b)
    m.prism(octagon(3.15), 49.5, 49.9, STONE, roof=octagon(3.3), cap=False, bottom=True)
    m.prism(octagon(3.3), 49.9, PLATFORM, STONE)
    rim = octagon(3.15)
    for a, b in edges(rim):
        wall = m.wall(a, b)
        s = wall.length
        if not m.detail:
            wall.box(s/2, PLATFORM, s, .1, 1.2, GOLD)
            continue
        for z in (.08, 1.1):
            m.beam(wall.pt(0, PLATFORM+z), wall.pt(s, PLATFORM+z), .06, GOLD, 4)
        m.beam(wall.pt(0, PLATFORM), wall.pt(0, PLATFORM+1.3), .09, GOLD, 5)
        for i in range(5):
            u, v = s*i/5, s*(i+1)/5
            m.beam(wall.pt(u, PLATFORM+.1), wall.pt(v, PLATFORM+1.1), .035, GOLD, 3)
            m.beam(wall.pt(v, PLATFORM+.1), wall.pt(u, PLATFORM+1.1), .035, GOLD, 3)
        # Dark safety grille leaning in above the parapet.
        for i in range(5):
            u = s*i/5
            m.beam(wall.pt(u, PLATFORM+1.2), wall.pt(u, PLATFORM+2.3, -.1), .025, IRON, 3)
        for z in (1.7, 2.3):
            m.beam(wall.pt(0, PLATFORM+z, -.06), wall.pt(s, PLATFORM+z, -.06), .025, IRON, 3)
    m.lathe(0, 0, [(1.9, PLATFORM), (1.9, 53.2), (2.05, 53.3), (2.05, 53.6), (1.7, 53.75), (1.7, 54.2), (0, 54.2)],
            STONE, n)


def loft(m, rings, tint, n, pleats=0):
    """Stack ellipses given as centre x, y, radii x, y and height."""
    def ring(cx, cy, rx, ry, depth):
        out = []
        for i in range(n):
            a = tau*i/n
            k = 1-(depth if i % 2 else 0)
            out.append((cx+rx*k*cos(a), cy+ry*k*sin(a)))
        return out
    count = len(rings)-1
    for i in range(count):
        a, b = rings[i], rings[i+1]
        da, db = (pleats*(1-j/count) for j in (i, i+1))
        m.sides(ring(*a[:4], da), a[4], ring(*b[:4], db), b[4], tint)


def wing(m, s):
    """Feathers fan back and up from a curved shoulder. Both faces are drawn."""
    bone = [(.45, .35, 60.5), (.7, .95, 61.7), (1.1, 1.75, 62.5), (1.5, 2.5, 62.8)]
    tips = [(1.05, .6, 59.2), (1.4, 1.1, 59.4), (1.75, 1.65, 59.8), (2, 2.2, 60.3), (2.2, 2.75, 60.9),
            (2.3, 3.2, 61.6), (2.3, 3.55, 62.3), (2.2, 3.75, 63.1)]
    n = len(tips)

    def on_bone(t):
        t *= len(bone)-1
        i = min(int(t), len(bone)-2)
        return tuple(p+(q-p)*(t-i) for p, q in zip(bone[i], bone[i+1]))

    def face(a, b, c, d, tint):
        a, b, c, d = ((p[0], s*p[1], p[2]) for p in (a, b, c, d))
        m.quad(a, b, c, d, tint)
        m.quad(d, c, b, a, tint)

    def mix(a, b, t):
        return tuple(p+(q-p)*t for p, q in zip(a, b))
    for i, tip in enumerate(tips):
        a, b = on_bone(i/n), on_bone((i+1)/n)
        after = tips[min(i+1, n-1)]
        # A solid wing near the shoulder, split into separate feathers further out.
        c, d = mix(a, tip, .55), mix(b, after, .55)
        face(a, b, d, c, GOLD)
        face(c, mix(c, d, .82), mix(tip, after, .3), tip, GOLD if i % 2 else GOLD_DEEP)
    if m.detail:
        m.rail([(x, s*y, z) for x, y, z in bone], .16, GOLD, 6)


def victoria(m):
    n = 24 if m.detail else 10
    # Skirt, stepping forward to the west and blown back to the south-east.
    loft(m, [(.35, -.15, 1.55, 1.4, 54.2), (.25, -.1, 1.35, 1.25, 55), (.1, -.05, 1.12, 1.1, 56.2),
             (0, 0, .95, 1, 57.5), (0, 0, .72, .8, 58.8)], GOLD, n, .16)
    loft(m, [(1.75, -.95, .95, .6, 54.35), (1.45, -.7, .85, .6, 55), (.7, -.35, .7, .65, 56.4),
             (.2, 0, .4, .5, 57.6)], GOLD_DEEP, 12 if m.detail else 6, .2)
    m.beam((-.95, .3, 54.3), (-.35, .3, 57.2), .42, GOLD, 8 if m.detail else 5, .5)
    # Overskirt, bodice and shoulders.
    loft(m, [(.05, 0, 1.12, 1.22, 57.6), (0, 0, .8, .9, 58.7), (0, 0, .6, .68, 59.3)], GOLD, n, .14)
    loft(m, [(0, 0, .6, .68, 59.3), (-.08, 0, .7, .82, 60.2), (0, 0, .6, .95, 60.9), (0, 0, .3, .5, 61.3),
             (0, 0, .2, .22, 61.45), (0, 0, .2, .22, 61.7)], GOLD, n)
    m.ellipsoid(-.05, 0, 62.1, .42, .36, .52, GOLD, 10 if m.detail else 6, 6 if m.detail else 4)
    # Eagle helmet.
    m.ellipsoid(.05, 0, 62.4, .46, .42, .34, GOLD_DEEP, 8 if m.detail else 5, 4)
    if m.detail:
        for s in (-1, 1):
            m.beam((0, s*.1, 62.65), (.15, s*.62, 63.05), .12, GOLD, 4, .04)
        m.ellipsoid(-.2, 0, 62.85, .22, .12, .2, GOLD, 6, 4)
        m.beam((-.62, 0, 59.3), (.62, 0, 59.3), .1, GOLD_DEEP, 5)
    k = 7 if m.detail else 4
    # Right arm raises the laurel wreath.
    m.beam((0, .85, 60.85), (-.3, 1.55, 61.5), .32, GOLD, k, .24)
    m.beam((-.3, 1.55, 61.5), (-.55, 1.95, 63.55), .22, GOLD, k, .14)
    ring = [(-.6, 2+.52*cos(t), 64.25+.52*sin(t)) for t in (tau*i/k/2 for i in range(2*k))]
    m.rail(ring, .14, GOLD_DEEP, 5 if m.detail else 3, True)
    # Left hand holds the staff with the iron cross in a wreath and an eagle.
    m.beam((0, -.85, 60.85), (-.15, -1.5, 59.9), .32, GOLD, k, .24)
    m.beam((-.15, -1.5, 59.9), (-.85, -1.2, 61), .22, GOLD, k, .15)
    m.beam((-1, -1.1, 58.6), (-.85, -1.25, 65.6), .1, GOLD, k)
    ring = [(-.85, -1.25+.4*cos(t), 65.95+.4*sin(t)) for t in (tau*i/k/2 for i in range(2*k))]
    m.rail(ring, .11, GOLD_DEEP, 4 if m.detail else 3, True)
    m.box(-.85, -1.25, 65.6, .1, .16, .7, GOLD)
    m.box(-.85, -1.25, 65.87, .1, .7, .16, GOLD)
    m.ellipsoid(-.85, -1.25, 66.65, .14, .2, .35, GOLD, 6, 4)
    if m.detail:
        for s in (-1, 1):
            m.beam((-.85, -1.25, 66.6), (-.8, -1.25+s*.45, 66.85), .08, GOLD, 4, .03)
        # Ribbon below the staff head.
        ribbon = [(-.8, -1.3, 65.4), (-.4, -1.75, 65), (-.15, -1.95, 64.2), (-.3, -1.8, 63.4)]
        m.rail(ribbon, .08, GOLD_DEEP, 4)
    for s in (-1, 1):
        wing(m, s)


def lights(m):
    for i in range(8):
        a = tau*(i+.5)/8
        m.light(9.3*cos(a), 9.3*sin(a), 17.5, 7, "ffe2ae")
        m.light(5.4*cos(a), 5.4*sin(a), 9.6, 4.5, "ffcf8a")
    for i in range(4):
        a = tau*(i+.5)/4
        m.light(3.6*cos(a), 3.6*sin(a), 53, 5, "ffe0a0")
        m.light(27*cos(a), 27*sin(a), .6, 11, "ffd9a0")
    for x, y in ((0, -13.6), (0, 13.6), (13.6, 0), (-13.6, 0)):
        m.light(x, y, 1.6, 7, "ffd9a0")


def build(m):
    grounds(m)
    base(m)
    hall(m)
    shaft(m)
    head(m)
    victoria(m)
    lights(m)
