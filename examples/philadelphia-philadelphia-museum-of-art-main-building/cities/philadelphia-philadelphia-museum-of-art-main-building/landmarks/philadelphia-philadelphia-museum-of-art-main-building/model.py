"""Philadelphia Museum of Art, main building.

Local -Y faces the entrance court and the Parkway, +Y the river. Zero is the
court paving. Three roofs of equal height meet in valleys around a taller
central temple. Both sides mirror about X = 0.
"""
from math import cos, pi, sin
from art import (ashlar, brick, glass, lit, metal, pavers, standing_seam,
                 warm, washed, water)

TEMPLE_W, TEMPLE_S, TEMPLE_N = 19.0, -25.3, 45.1
BAR_X, BAR_S, BAR_N = 85.6, -11.5, 17.0
ARM_X, ARM_HALF = 66.2, 14.25
PAV_IN, PAV_OUT, PAV_S, PAV_N = 46.7, 85.5, -89.1, -60.1

PLACE = dict(
    name="Philadelphia Museum of Art", at=[-75.18122178, 39.96578253], angle=46.3,
    group="museum", view=[0, -34, 8, 17.35, 57, -68], anchor=[0, -24, 40], detail=150,
    replace=[[(-85.6, -89.1), (-46.7, -89.1), (-46.7, -60.1), (-52, -60.1), (-52, -11.5),
              (-19, -11.5), (-19, -25.3), (19, -25.3), (19, -11.5), (52, -11.5),
              (52, -60.1), (46.7, -60.1), (46.7, -89.1), (85.6, -89.1), (85.6, 17),
              (19, 17), (19, 45.1), (-19, 45.1), (-19, 17), (-85.6, 17)]],
    lot=dict(ground=[(-86.8, -90.3), (86.8, -90.3), (86.8, 18.2), (20.5, 18.2), (20.5, 46.5),
                     (-20.5, 46.5), (-20.5, 18.2), (-86.8, 18.2)], surface="plaza"))

STONE = ashlar("dfbd88")
BASE = ashlar("cfac7b")
TRIM = "e6c997"
FLUTE = washed("e0bd86")
SHADE = "a98556"
ROOF = standing_seam("4d5a63")
RIDGE = "74818a"
BRICK = brick("91513d")
BLUE = "4b6f8d"
RUST = "b66c43"
BRONZE = metal("5f9a87")
IRON = metal("4c3b34")
PANE = glass("3c4c57")
ROOM = warm("6d6250")
EAVE, CREST = 20.8, 24.85        # bar, arms and pavilions
HIGH_EAVE, HIGH_CREST = 28.7, 34.25   # central temple
PODIUM = 5.1


def build(m):
    fine = m.detail

    def box(x, y, z, w, d, h, paint, top=None):
        m.box(x, y, z, w, d, h, paint, top=top, bottom=False)

    def span(x0, x1, y0, y1, z0, z1, paint, top=None):
        box((x0+x1)/2, (y0+y1)/2, z0, abs(x1-x0), abs(y1-y0), z1-z0, paint, top)

    def face(points, paint, toward):
        """One flat polygon, wound so that it looks along `toward`."""
        a, b, c = points[:3]
        u, v = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        if sum(p*q for p, q in zip(n, toward)) < 0:
            points = points[::-1]
        for i in range(1, len(points)-1):
            m.tri(points[0], points[i], points[i+1], paint)

    def finial(x, y, z, h):
        r = h*.24
        m.column(x, y, z, r*.8, h*.2, BRONZE, 6, r*.5, False)
        m.column(x, y, z+h*.2, r*.45, h*.28, BRONZE, 6, r, False)
        m.column(x, y, z+h*.48, r, h*.52, BRONZE, 6, 0)

    def pediment(center, half, z, top, axis, at, out):
        """Triangular gable with a recessed brick field. No figure sculpture."""
        def p(t, h, d=0):
            return (center+t, at+out*d, h) if axis == "y" else (at+out*d, center+t, h)
        way = (0, out, 0) if axis == "y" else (out, 0, 0)
        face([p(-half, z), p(half, z), p(0, top)], TRIM, way)
        rise = top-z
        face([p(-half*.76, z+.45, .06), p(half*.76, z+.45, .06), p(0, z+.45+rise*.74, .06)], BRICK, way)
        if fine:
            for s in (-1, 1):
                m.beam(p(s*half, z+.05, .1), p(0, top+.05, .1), .3, TRIM, 4)
                m.beam(p(s*half*.8, z+.36, .16), p(0, top-rise*.21, .16), .12, BLUE, 4)
            m.beam(p(-half, z+.1, .12), p(half, z+.1, .12), .25, TRIM, 4)

    def column(x, y, z, top, r, capital):
        n = 12 if fine else 6
        m.column(x, y, z+.5, r, top-z-.5-capital, FLUTE, n, r*.86, False)
        box(x, y, z, r*2.5, r*2.5, .5, TRIM)
        m.column(x, y, top-capital, r*.88, capital, TRIM, 8 if fine else 4, r*1.35, False, pi/4)
        if fine:
            m.column(x, y, z+.5, r*1.2, .35, TRIM, 12, r*1.05)
            m.column(x, y, top-capital-.2, r*1.0, .22, BLUE, 12)
            box(x, y, top-.22, r*2.7, r*2.7, .22, TRIM)

    def bays(a, b, n, seed):
        """Three rows of openings, with a varied few occupied after dark."""
        w = m.wall(a, b)
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            for row, (z, wide, high) in enumerate(((1.3, 1.6, 1.5), (5.9, 2.0, 4.0), (12.5, 1.9, 3.0))):
                room = (i*i*5+i*3+row*7+seed*4) % 13 in (0, 5)
                if fine:
                    w.panel(s, z-.2, wide+.5, high+.4, SHADE if row == 0 else TRIM, .06)
                w.panel(s, z, wide, high, ROOM if room else PANE, .12)
                if fine and row:
                    w.panel(s, z, .12, high, IRON, .17)
                    w.panel(s, z+high*.55, wide, .12, IRON, .17)
        if fine:
            for i in range(n+1):
                s = min(max(i*step, .5), w.length-.5)
                w.panel(s, 11.6, .85, 5.2, TRIM, .1)
                w.panel(s, 16.35, 1.0, .5, BLUE, .15)

    def eave(a, b, z, body):
        """Cornice bands and the upright terracotta tile ends."""
        w = m.wall(a, b)
        w.panel(w.length/2, z-1.0, w.length, .36, BLUE, .08)
        if fine:
            w.panel(w.length/2, z-2.7, w.length, .22, RUST, .08)
            n = max(2, round(w.length/2.7))
            for i in range(n):
                s = (i+.5)*w.length/n
                w.panel(s, z+.02, .75, .85, RUST if i % 2 else TRIM, body)

    # Central temple: cella, entablature, front porch and river front.
    body = 17.7
    span(-body, body, -18.3, 40.4, 0, 24, STONE, False)
    span(-body, body, -24.3, 44.0, 24, 27.7, STONE)
    face([(-body, -24.3, 24), (body, -24.3, 24), (body, -18.3, 24), (-body, -18.3, 24)], SHADE, (0, 0, -1))
    face([(-body, 40.4, 24), (body, 40.4, 24), (body, 44, 24), (-body, 44, 24)], SHADE, (0, 0, -1))
    span(-18.9, 18.9, TEMPLE_S, TEMPLE_N, 27.7, HIGH_EAVE, TRIM, False)
    if fine:
        face([(-18.9, TEMPLE_S, 27.7), (18.9, TEMPLE_S, 27.7), (18.9, -24.3, 27.7), (-18.9, -24.3, 27.7)], SHADE, (0, 0, -1))
    span(-body, body, -24.8, -18.3, 0, 3.5, BASE)
    span(-body, body, 40.4, 44, 0, 5.4, BASE)
    for i in range(8):
        column((i-3.5)*4.72, -23.1, 3.5, 24, 1.12, 2.3)
    for s in (-1, 1):
        span(s*14.6, s*body, 40.4, 44, 5.4, 24, STONE, False)
    for i in range(6):
        column((i-2.5)*4.35, 42.6, 5.4, 24, 1.02, 2.2)
    front = m.wall((-body, -18.3), (body, -18.3))
    back = m.wall((body, 40.4), (-body, 40.4))
    for i in range(3):
        front.panel(body+(i-1)*4.72, 3.6, 3.3, 17.2, ROOM if i == 1 else PANE, .1)
        if fine:
            for z in (8.2, 11.4, 14.6, 17.8):
                front.panel(body+(i-1)*4.72, z, 3.3, .16, IRON, .16)
            for t in (-.55, .55):
                front.panel(body+(i-1)*4.72+t, 3.6, .14, 17.2, IRON, .16)
    for i in range(5):
        s = body+(i-2)*4.35
        back.panel(s, 11.2, 2.5, 10.2, ROOM if i in (1, 4) else PANE, .1)
        back.panel(s, 6.3, 2.3, 3.4, PANE, .1)
        if fine:
            for z in (13.7, 16.2, 18.8):
                back.panel(s, z, 2.5, .15, IRON, .16)
            back.panel(s, 11.2, .14, 10.2, IRON, .16)
    river = m.wall((body, 44), (-body, 44))
    for i in range(5):
        river.panel(body+(i-2)*5.4, 0, 2.6, 3.6, ROOM if i == 2 else PANE, .1)
    # Stairs from the court to the front porch, between stepped cheek walls.
    count = 14 if fine else 5
    for i in range(count):
        y0, y1 = -38+i*13.2/count, -38+(i+1)*13.2/count
        z0, z1 = i*3.5/count, (i+1)*3.5/count
        m.quad((-15.5, y0, z0), (15.5, y0, z0), (15.5, y0, z1), (-15.5, y0, z1), SHADE)
        m.quad((-15.5, y0, z1), (15.5, y0, z1), (15.5, y1, z1), (-15.5, y1, z1), TRIM)
    for s in (-1, 1):
        for i in range(4):
            span(s*15.5, s*18.3, -37.6+i*3.2, -34.4+i*3.2, 0, 1.3+i*.85, BASE)
        m.column(s*17, -33, 2.1, .12, 3.4, IRON, 5)
        m.column(s*17, -33, 5.5, .42, .8, lit("ffd9a0"), 6, .25)
        m.light(s*17, -33, 5.8, 10, "ffcf90", True)

    # Temple roof. Each slope has a long recess for the clerestory well.
    def high(x):
        return HIGH_CREST-(HIGH_CREST-HIGH_EAVE)*abs(x)/TEMPLE_W
    for s in (-1, 1):
        def slope(a, b, y0, y1):
            face([(s*a, y0, high(a)), (s*b, y0, high(b)), (s*b, y1, high(b)), (s*a, y1, high(a))], ROOF, (0, 0, 1))
        slope(0, 12.7, TEMPLE_S, TEMPLE_N)
        slope(15.2, TEMPLE_W, TEMPLE_S, TEMPLE_N)
        slope(12.7, 15.2, TEMPLE_S, -14)
        slope(12.7, 15.2, 18, TEMPLE_N)
        well = 25.8
        a, b = s*12.7, s*15.2
        face([(a, -14, well), (b, -14, well), (b, 18, well), (a, 18, well)], "58564f", (0, 0, 1))
        face([(a, -14, well), (a, 18, well), (a, 18, high(a)), (a, -14, high(a))], glass("4f626b"), (s, 0, 0))
        face([(b, -14, well), (b, 18, well), (b, 18, high(b)), (b, -14, high(b))], SHADE, (-s, 0, 0))
        for y, d in ((-14, 1), (18, -1)):
            face([(a, y, well), (b, y, well), (b, y, high(b)), (a, y, high(a))], SHADE, (0, d, 0))
    box(0, 9.9, HIGH_CREST-.12, .55, 69.4, .3, RIDGE)
    for y, d in ((TEMPLE_S, -1), (TEMPLE_N, 1)):
        pediment(0, 19, HIGH_EAVE, HIGH_CREST, "y", y, d)
        finial(0, y-d*.9, HIGH_CREST, 4.35)
        for x in (-17.6, 17.6):
            finial(x, y-d*.9, high(x), 1.7)
    eave((TEMPLE_W, TEMPLE_S), (TEMPLE_W, TEMPLE_N), HIGH_EAVE, -.1)
    eave((-TEMPLE_W, TEMPLE_N), (-TEMPLE_W, TEMPLE_S), HIGH_EAVE, -.1)
    eave((-body, -24.3), (body, -24.3), 27.6, .1)
    eave((body, 44), (-body, 44), 27.6, .1)

    mid = (BAR_S+BAR_N)/2
    for s in (-1, 1):
        def x(v):
            return s*v

        def wall(a, b):
            # Mirroring reverses the walk so every wall still faces out.
            p, q = (x(a[0]), a[1]), (x(b[0]), b[1])
            return (p, q) if s > 0 else (q, p)

        # River bar with a four-column screen at the outer end.
        span(x(17), x(81.6), BAR_S+.9, BAR_N-.9, 0, 17.2, STONE, False)
        span(x(81.6), x(84.7), BAR_S+.9, BAR_N-.9, 0, PODIUM, BASE)
        for y in (BAR_S+2.6, BAR_N-2.6):
            box(x(83.15), y, PODIUM, 3.1, 3.4, 17.2-PODIUM, STONE, False)
        for i in range(4):
            column(x(83.7), mid+(i-1.5)*4.3, PODIUM, 17.2, .8, 1.2)
        end = m.wall(*wall((81.6, BAR_S+.9), (81.6, BAR_N-.9)))
        for i in range(3):
            end.panel(end.length/2+(i-1)*4.3, 6.2, 2.1, 9, ROOM if i == 1+s else PANE, .1)
        span(x(17), x(84.7), BAR_S+.9, BAR_N-.9, 17.2, 20, STONE, False)
        face([(x(81.6), BAR_S+.9, 17.2), (x(84.7), BAR_S+.9, 17.2), (x(84.7), BAR_N-.9, 17.2),
              (x(81.6), BAR_N-.9, 17.2)], SHADE, (0, 0, -1))
        span(x(17), x(BAR_X), BAR_S, BAR_N, 20, EAVE, TRIM, False)
        for y in (BAR_S, BAR_N):
            face([(x(17.8), y, EAVE), (x(BAR_X), y, EAVE), (x(BAR_X), mid, CREST), (x(17.8), mid, CREST)], ROOF, (0, 0, 1))
        pediment(mid, ARM_HALF, EAVE, CREST, "x", x(BAR_X), s)
        finial(x(84.7), mid, CREST, 2.8)
        span(x(17.8), x(BAR_X), mid-.22, mid+.22, CREST-.1, CREST+.14, RIDGE)

        # Arm along the court, its roof meeting both ridges in valleys.
        a0, a1 = ARM_X-ARM_HALF, ARM_X+ARM_HALF
        span(x(a0+.9), x(a1-.9), PAV_N, BAR_S+.9, 0, 20, STONE, False)
        span(x(a0), x(a1), PAV_N, BAR_S, 20, EAVE, TRIM, False)
        pm = (PAV_S+PAV_N)/2
        for a in (a0, a1):
            face([(x(a), PAV_N, EAVE), (x(a), BAR_S, EAVE), (x(ARM_X), mid, CREST), (x(ARM_X), pm, CREST)], ROOF, (0, 0, 1))
        span(x(ARM_X)-.22, x(ARM_X)+.22, pm, mid, CREST-.1, CREST+.14, RIDGE)

        # End pavilion: Ionic screens toward the court and the city.
        span(x(PAV_IN+.9), x(PAV_OUT-.9), PAV_S+.9, PAV_N-.9, 0, PODIUM, BASE)
        span(x(51.8), x(80.4), PAV_S+1.1, PAV_N-1.1, PODIUM, 17.2, STONE, False)
        span(x(PAV_IN+.9), x(PAV_OUT-.9), PAV_S+.9, PAV_N-.9, 17.2, 20, STONE, False)
        span(x(PAV_IN), x(PAV_OUT), PAV_S, PAV_N, 20, EAVE, TRIM, False)
        for y in (PAV_S, PAV_N):
            face([(x(PAV_IN), y, EAVE), (x(PAV_OUT), y, EAVE), (x(PAV_OUT), pm, CREST), (x(PAV_IN), pm, CREST)], ROOF, (0, 0, 1))
        span(x(PAV_IN), x(PAV_OUT), pm-.22, pm+.22, CREST-.1, CREST+.14, RIDGE)
        for edge, inner, out in ((PAV_IN, 51.8, -s), (PAV_OUT, 80.4, s)):
            into = 1 if edge == PAV_IN else -1
            for i in range(6):
                column(x(edge+into*1.95), pm+(i-2.5)*4.98, PODIUM, 17.2, .84, 1.1)
            face([(x(edge+into*.9), PAV_S+.9, 17.2), (x(inner), PAV_S+.9, 17.2),
                  (x(inner), PAV_N-.9, 17.2), (x(edge+into*.9), PAV_N-.9, 17.2)], SHADE, (0, 0, -1))
            for i in range(3):
                y = pm+(i-1)*4.98
                q = x(inner)+out*.1
                pane = ROOM if (i+(edge == PAV_IN)+(s > 0)) % 4 == 1 else PANE
                face([(q, y-1.25, 5.6), (q, y+1.25, 5.6), (q, y+1.25, 15.8), (q, y-1.25, 15.8)], pane, (out, 0, 0))
                if fine:
                    for z in (8, 10.5, 13):
                        box(q+out*.04, y, z, .1, 2.5, .15, IRON)
                    box(q+out*.04, y, 5.6, .1, .13, 10.2, IRON)
            q = x(edge+into*.9)+out*.08
            for i in range(5):
                y = pm+(i-2)*4.98
                face([(q, y-.75, 1.4), (q, y+.75, 1.4), (q, y+.75, 3.1), (q, y-.75, 3.1)],
                     ROOM if (i+edge > 50 and i == 3) else PANE, (out, 0, 0))
            pediment(pm, 14.5, EAVE, CREST, "x", x(edge), out)
            finial(x(edge+into*.9), pm, CREST, 2.8)
            for y in (PAV_S+1.1, PAV_N-1.1):
                finial(x(edge+into*.9), y, EAVE+.3, 1.25)
        south = m.wall(*wall((PAV_IN+.9, PAV_S+.9), (PAV_OUT-.9, PAV_S+.9)))
        for i in range(7):
            south.panel(south.length/2+(i-3)*4.9, 1.4, 1.5, 1.7, PANE, .1)
        if fine:
            south.panel(south.length/2, PODIUM-.35, south.length, .4, TRIM, .1)

        # Window ranges.
        ranges = [((17.8, BAR_S+.9), (a0+.9, BAR_S+.9), 7, 1),
                  ((81.6, BAR_N-.9), (17.8, BAR_N-.9), 13, 2),
                  ((a0+.9, BAR_S+.9), (a0+.9, PAV_N), 10, 4),
                  ((a1-.9, PAV_N), (a1-.9, BAR_S+.9), 10, 6)]
        for a, b, n, seed in ranges:
            bays(*wall(a, b), n, seed+(s > 0)*5)
            w = m.wall(*wall(a, b))
            w.panel(w.length/2, 4.55, w.length, .4, TRIM, .1)
        for a, b in (((17.8, BAR_S), (a0, BAR_S)), ((BAR_X, BAR_N), (17.8, BAR_N)),
                     ((a0, BAR_S), (a0, PAV_N)), ((a1, PAV_N), (a1, BAR_S)),
                     ((PAV_IN, PAV_S), (PAV_OUT, PAV_S))):
            eave(*wall(a, b), EAVE, .02)

        # Planted court corners.
        lawn = [(x(23), -13), (x(50.5), -13), (x(50.5), -58), (x(45), -58), (x(23), -34)]
        m.prism(lawn if s < 0 else lawn[::-1], 0, .12, "71854f")
        for tx, ty, h in ((27, -19, 11), (40.5, -48, 10), (43, -28, 8.5), (33, -30, 8)):
            m.tree(x(tx), ty, .1, h, "southern magnolia" if tx == 27 and s > 0 else "")

        # Court flagpoles with plain colour fields.
        px, py = x(19), -108.6
        box(px, py, 0, 2.2, 2.2, 1.3, BASE)
        m.column(px, py, 1.3, .24, 25.6, IRON, 6, .1)
        m.column(px, py, 26.9, .22, .3, metal("c8a75a"), 5, 0)
        if s < 0:
            strips = [(21.4+i*.55, .55, "b43b42" if i % 2 == 0 else "eee9df", 0, 5.6) for i in range(7)]
            strips += [(23.05, 2.2, "33466f", 0, 2.4)]
        else:
            strips = [(21.4, 3.85, "4b91c4", 0, 5.6), (21.4, 3.85, "e6bd45", 1.87, 3.73)]
        for k, (z, h, tint, u0, u1) in enumerate(strips):
            for side in (-1, 1):
                q = py+side*(.03 if (k < 7 and s < 0) or (k == 0 and s > 0) else .07)
                face([(px+.2+u0, q, z), (px+.2+u1, q, z), (px+.2+u1, q, z+h), (px+.2+u0, q, z+h)], tint, (0, side, 0))

    # Entrance court: pale paving, gravel wedges and the round basin.
    cy = -73.5
    def ring(r, phase=pi/8, n=8):
        return [(r*cos(phase+2*pi*i/n), cy+r*sin(phase+2*pi*i/n)) for i in range(n)]
    m.prism(ring(17.8), 0, .06, pavers("ddcfb6"))
    outer, inner = ring(16.9), ring(11.6)
    for i in range(8):
        a, b, c, d = outer[i], outer[(i+1) % 8], inner[(i+1) % 8], inner[i]
        def inset(p, q):
            return (p[0]+(q[0]-p[0])*.13, p[1]+(q[1]-p[1])*.13, .11)
        m.quad(inset(a, b), inset(b, a), inset(c, d), inset(d, c), "9d8c77")
    n = 32 if fine else 14
    m.column(0, cy, 0, 9.9, .5, "dcb894", n)
    m.column(0, cy, .5, 9.2, .06, water("6ea4b8"), n)
    m.light(0, -29, 7, 20, "ffd296")
    for x0 in (-49, 49):
        m.light(x0, -75, 7, 15, "ffd296")
