"""International Building, flanked by the two garden wings on Fifth Avenue."""
from art import ashlar, brass, glass, lit_stone, metal, pavers, rectangle, warm, window

PLACE = dict(name="International Building", at=[-73.97759578, 40.75911922],
             angle=-29, group="building", replace=[[-2, 0, 13, 13]], clear=[[38, 0, 12, 17]],
             anchor=[-15, 0, 157], detail=72, view=[-6, 0, 75, 17.44, 49, -40])

LIME = ashlar("dfd6c4")
EDGE = lit_stone("efe2cc")
GRAY = ashlar("978e83")
ROOF = "898985"
SASH = metal("454b50")
GLAZING = glass("506577")
LIGHT = window("64798a")


def ribs(m, a, b, bottom, top, bays, seed):
    """Paired vertical reveals separated by alternating narrow and broad piers."""
    w = m.wall(a, b)
    pitch = w.length/bays
    start = max(0, round((bottom-5.8)/3.74))
    for j in range(bays):
        s = (j+.5)*pitch + (.09 if j%2 == 0 else -.09)*pitch
        width = pitch*.52
        w.panel(s, bottom, width+.15, top-bottom-.6, SASH, .08)
        for k in range(start, 41, 1 if m.detail else 4):
            z = 6.25+3.74*k
            if z < bottom or z+2.45 > top-.5:
                continue
            pane = LIGHT if (seed*7+11*k+j*5+k*j//3+k*k//4)%23 < 7 else GLAZING
            w.panel(s, z, width, min(2.45 if m.detail else 11, top-z-.6), pane, .17)
            if m.detail:
                w.panel(s, z+1.08, width, .105, SASH, .245)
        if m.detail and j%2 == 0:
            w.box(s-.51*pitch, bottom, .22*pitch, .35, top-bottom+.23,
                  LIME, out=.12)
        if top > 140:
            w.panel(s, top-4.8, width, 3.9, metal("353c43"), .29)
            if m.detail:
                if j == 0:
                    w.panel(w.length/2, top-.53, w.length, .26, EDGE, .14)
                for k in range(1, 5):
                    w.panel(s, top-4.8+.74*k, width, .12, GRAY, .37)


def base(m, w, n, top, seed):
    pitch = w.length/n
    w.panel(w.length/2, 0, w.length, .9, GRAY, .08)
    w.panel(w.length/2, 5.6, w.length, .32, EDGE, .15)
    for i in range(n):
        s = pitch*(i+.5)
        w.panel(s, .28, .77*pitch, 4.4, warm("596d73"), .15)
        if m.detail:
            w.panel(s, .28, .12, 4.4, SASH, .24)
            w.panel(s, 3.75, .77*pitch, .16, SASH, .24)
        for k in range(round((top-5.8)/4.3)):
            z = 6.6+k*4.3
            color = LIGHT if (i*3+k*2+seed)%7 < 3 else GLAZING
            w.panel(s, z, pitch*.49, 2.68, color, .11)
            if m.detail:
                w.panel(s, z+1.4, pitch*.49, .12, SASH, .2)
                for d in (-.084, .084):
                    w.panel(s+d*pitch, z, .08, 2.68, SASH, .2)


def tower(m):
    # Main blade and the stair of returns down each long face.
    m.prism(rectangle(-15.6, 0, 67.2, 21.4), -.75, 156.4, LIME, ROOF)
    ribs(m, (18, -10.7), (18, 10.7), 18.8, 156.4, 8, 0)
    ribs(m, (-49.2, 10.7), (-49.2, -10.7), 5.8, 156.4, 8, 1)
    base(m, m.wall((-49.2, 10.7), (-49.2, -10.7)), 5, 5.8, 3)
    for side in (-1, 1):
        def face(a, b, bottom, top, n):
            p, q = (a[0], a[1]*side), (b[0], b[1]*side)
            if side > 0:
                p, q = q, p
            ribs(m, p, q, bottom, top, n, side)
        steps = [(-49.2, -7.2, 145.4, 16), (-7.2, 1.2, 115.7, 3),
                 (1.2, 8.6, 61.4 if side > 0 else 65.9, 3)]
        for i, (left, right, h, bays) in enumerate(steps):
            m.prism(rectangle((left+right)/2, side*13.65, right-left, 5.9),
                    -.75, h, LIME, ROOF)
            face((left, 16.6), (right, 16.6), 32.8, h, bays)
            face((left, 10.7), (right, 10.7), h, 156.4, bays)
            next_h = steps[i+1][2] if i < 2 else 32.8
            face((right, 16.6), (right, 10.7), next_h, h, 2)
        face((8.6, 10.7), (18, 10.7), 28.6, 156.4, 4)
        face((-49.2, 10.7), (-49.2, 16.6), 5.8, 145.4, 2)

        # Lower western shoulders and the short seventh story behind the gardens.
        for left, right, h, n in [(-49.2, -24, 36 if side > 0 else 38.8, 6),
                                  (-24, 12.3, 32.8, 9)]:
            ring = rectangle((left+right)/2, side*18.6, right-left, 4)
            m.prism(ring, -.75, h, LIME, ROOF)
            walls = m.walls(ring)
            base(m, walls[2 if side > 0 else 0], n, h, side)
            if left < -40:
                base(m, walls[3], 1, h, 5)
        m.prism(rectangle(10.45, side*13.65, 3.7, 5.9), -.75, 32.8, LIME, ROOF)

    # Low retail frontage with its clipped northwest corner.
    block = [(-49.2, 20.6), (-16.3, 20.6), (-16.3, 30), (-44.4, 30), (-49.2, 26)]
    m.prism(block, -.75, 13.2, LIME, ROOF)
    for w in m.walls(block)[2:]:
        base(m, w, round(w.length/4.8), 13.2, 1)

    # Recessed service screen, lift housing and rooftop vents.
    for w in m.walls(rectangle(-15.6, 0, 66.6, 20.8)):
        w.box(w.length/2, 156.4, w.length, .48, .79, LIME)
    m.box(-18, 0, 156.4, 30, 8, 1.9, GRAY, top="aaa79f")
    if m.detail:
        for x in (-42, -37, 2, 7, 12):
            for y in (-4, 4):
                m.box(x, y, 156.4, 3.6, 4.8, 1.2, "c6bfb4")
                m.column(x, y, 157.6, 1.3, .17, SASH, 10)
        for y in (-2, 2):
            for x in (-29, -23, -17, -11, -5):
                m.box(x, y, 158.3, 4.5, 2.1, .3, metal("606665"))


def garden(m, side, z):
    y = side*20
    m.box(28, y, z, 30, 12, .14, pavers("d0b99b"))
    for offset in (-3.1, 3.1):
        for x in (20.7, 35.3):
            m.box(x, y+offset, z+.14, 12.8, 3.9, .4, "70874e")
            if m.detail:
                for sign in (-1, 1):
                    m.box(x, y+offset+sign*1.67, z+.54, 12.8, .57, .55, "426638")
                    m.box(x+sign*6.12, y+offset, z+.54, .56, 2.77, .55, "426638")
                m.column(x, y+offset, z+.54, 1, .68, "ac7055", 8, 1.2)
                m.column(x, y+offset, z+1.22, 1.05, 1.34, "557b40", 8, .47)
    m.box(-3, side*24.1, z, 29, 4.1, .46, "5a7946")


def wings(m):
    for side in (-1, 1):
        low = 23.5 if side > 0 else 22.9
        high = 28.3 if side > 0 else 28.6
        lower = [(-26, 20.6), (12.3, 20.6), (12.3, 10.7), (18, 10.7),
                 (18, 9.2), (44, 9.2), (44, 30), (-16.3, 30), (-16.3, 25.7), (-26, 25.7)]
        upper = [(-26, 20.6), (12.3, 20.6), (12.3, 10.7), (18, 10.7),
                 (18, 11.7), (44, 11.7), (44, 27.2), (-13, 27.2), (-13, 25.7), (-26, 25.7)]
        def reflect(ring):
            return ring if side > 0 else [(x, -y) for x, y in ring[::-1]]
        m.prism(reflect(lower), -.75, low, LIME, ROOF)
        m.prism(reflect(upper), low, high, LIME, ROOF)
        for i, n in [(4, 6), (5, 5), (6, 15), (8, 2)]:
            a, b = reflect(lower[i:i+2])
            base(m, m.wall(a, b), n, low, side)
            c, d = reflect(upper[i:i+2])
            w = m.wall(c, d)
            count = round(w.length/4)
            w.row(count, low+.8, 2.6, 1.93, GLAZING, out=.13)
            w.panel(w.length/2, high-.52, w.length, .45, EDGE, .1)
        garden(m, side, high)

    # Four limestone piers framing three tall glazed lobby openings.
    m.box(24.5, 0, -.75, 13, 18.4, 19.55, LIME, top=ROOF)
    m.box(37.5, 0, -.18, 13, 18.4, .3, pavers("bcaa98"))
    for i in range(4):
        y = (i-1.5)*5.6
        m.box(31.55, y, 0, 1.5, 1.17, 18.8, LIME)
        if i < 3:
            s = y+2.8
            m.box(31.12, s, .15, .31, 4.43, 16.2, warm("506477"))
            m.box(31.32, s, .15, .23, 3.58, 4.36, brass("8d7148"))
            if m.detail:
                for d in (-.8, .8):
                    m.box(31.49, s+d, .15, .12, 1.37, 3.58, warm("6b5844"))
                for z in (4.4, 8.3, 12.2):
                    m.box(31.35, s, z, .17, 4.43, .2, SASH)
                m.light(32.5, s, 4, 7, "ffce88", False)
    m.box(31.65, 0, 16.6, 1.6, 18.1, 2.2, EDGE)


def build(m):
    tower(m)
    wings(m)
