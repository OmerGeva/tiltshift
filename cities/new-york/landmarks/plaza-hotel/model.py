"""The Plaza, looking southwest from the corner of Central Park."""
from math import cos, sin, pi
from art import ashlar, glass, warm, washed, rectangle, shingle, metal, lit

PLACE = dict(name="The Plaza Hotel", at=[-73.97447633, 40.7644795],
             angle=-28.14, group="attraction", replace=[[0, 0, 32, 24]],
             view=[5, 3, 36, 17.95, 61, -98], detail=72, anchor=[5, 5, 77])

IVORY = "efe6d5"
STONE = ashlar("dacbb5")
EDGE = washed("ffedcf")
SLATE = shingle("3e7167")
COPPER = metal("538d7b")
DARK = "395354"
PANE = glass("475763")
ROOM = warm("ffce88")


def plan(t):
    # Offset corresponding vertices through the cornices and steep roof.
    a, b = 45.2-t, 32.7-t
    return [(-39.6+t, -b), (42-t, -b), (a, -30+t),
            (a, -11), (a-2, -11), (a-2, 11), (a, 11),
            (a, 29.5-t), (42-t, b), (23, b), (23, b-2),
            (-13, b-2), (-13, b), (-33.2+t, b),
            (-33.2+t, 20.3), (-30.7+t, 20.3), (-30.7+t, -.2-t),
            (-45.2+t, -.2-t), (-45.2+t, -29.6+t), (-39.6+t, -29.6+t)]


def porch(m, w, east):
    s = w.length/2
    for i in (-7, -5.6, -2, 2, 5.6, 7):
        m.column(*w.xy(s+i, 2.65), 0, .42, 6.4, IVORY, 8)
    w.box(s, 6.35, 15.8, 3.8, .65, EDGE, 1.75)
    w.box(s, 4.5, 8, 7, .56, DARK, 3.6)
    w.box(s, 4.45, 8.1, .15, .15, lit("ffc879"), 7.1)
    w.box(s, .12, 5, 7, .09, "963836", 3.6)
    for i in (-3.7, 3.7):
        m.light(*w.xy(s+i, 4), 4, 8, "ffbf73", True)
    if east:
        for i in range(5):
            c = s+(i-2)*4.15
            w.arch(c, 54, 3.1, 5.9, DARK, .14, 6)
            w.panel(c, 54, 2.6, 1, STONE, .18)
            w.box(c-1.95, 54, .56, .8, 5, IVORY, .28)


def gable(m, w):
    s = w.length/2
    def face(r, z, top, out, paint):
        m.tri(w.pt(s-r, z, out), w.pt(s+r, z, out), w.pt(s, top, out), paint)
    face(8.6, 63, 76, .31, DARK)
    face(8.15, 64, 75.5, .4, EDGE)
    face(6.5, 64.6, 73.8, .46, IVORY)
    for i in (-2.25, 0, 2.25):
        w.panel(s+i, 65, 1.7, 2.35, PANE, .56)
    w.box(s, 67.4, 7.8, .75, .38, COPPER, .54)
    w.panel(s, 68.2, 1, 2.7, COPPER, .58)
    for i in (-1, 1):
        m.beam(w.pt(s+i*8.4, 64, .55), w.pt(s, 76, .55), .22, EDGE, 4)
    m.column(*w.xy(s, -6), 75, .14, 10, "d6c39b", 6)
    m.column(*w.xy(s, .5), 75, .32, 2.6, COPPER, 6, .06)


def build(m):
    ring = plan(0)
    m.prism(ring, -1.5, 14, STONE, cap=False)
    m.prism(ring, 14, 64, IVORY, cap=False)
    for z, h, depth, paint in [(7, .5, .36, IVORY), (13.6, .8, .56, EDGE),
                               (52.7, 1, .85, EDGE), (60, .46, .36, STONE),
                               (63.3, .82, .72, EDGE)]:
        if not m.detail and z in (7, 60):
            continue
        lip = plan(-depth)
        m.sides(ring, z, lip, z+.08, paint)
        m.sides(lip, z+.08, lip, z+h, paint)
        m.sides(lip, z+h, ring, z+h+.08, paint)
    m.sides(ring, 64, plan(3.8), 75, SLATE)
    court = rectangle(3, 0, 33, 24)
    m.cap(plan(3.8), 75, "85897f", [court])
    m.prism(court[::-1], 17, 75, STONE, cap=False)
    m.cap(court, 17, glass("829fa1"))
    if m.detail:
        for w in m.walls(court[::-1]):
            for i in range(12):
                w.row(round(w.length/4), 22+i*4.1, 2.4, 1.6, PANE)
        for w in m.walls(plan(3.8)):
            w.box(w.length/2, 74.9, w.length, .48, .54, COPPER)
        for x in (-23, 32):
            for y in (-21, 21):
                m.box(x, y, 74.9, 3, 4, 3.3, STONE)
                m.box(x, y, 78.2, 3.45, 4.45, .5, IVORY)
    for x in (-22, 28):
        m.box(x, 0, 75, 9, 19, 2.2, "aba999")
    for k, w in enumerate(m.walls(ring)):
        if w.length < 8 or (not m.detail and k in (15, 16)):
            continue
        gabled = k in (2, 6)
        count = 4 if gabled else round(w.length/3.7)
        for j in range(count):
            s = (j+.5)*w.length/count
            if m.detail:
                w.arch(s, .5, 2.55, 5.9, PANE, .09, 5)
            else:
                w.panel(s, .5, 2.55, 5.9, PANE)
            for i in range(14):
                if k == 4 and i in (12, 13):
                    continue
                z = 7.85+3.25*i if i < 2 else 15.3+4.06*(i-2)
                pane = ROOM if (17*j+11*i+3*i*j+k)%13 < 4 else PANE
                w.panel(s, z, 1.76, 2.58, pane, .09)
                if m.detail:
                    w.panel(s, z-.22, 2.22, .23, "ac9984", .12)
                    w.panel(s, z+1.93, 1.78, .12, "cfbfaa", .14)
                    if i in (1, 9, 12):
                        w.box(s, z-.24, 2.28, .55, .28, STONE, .18)
            if gabled or k in (15, 16, 17):
                continue
            for i in range(3 if m.detail else 1):
                z = 64.45+i*3.45
                out = -.345*(z-64)+.18
                if m.detail:
                    w.box(s, z, 2.12, 1.23, 2.64, IVORY, out-.61)
                w.panel(s, z+.24, 1.39, 1.97, PANE, out+.1)
                if m.detail:
                    m.tri(w.pt(s-1.25, z+2.6, out+.08), w.pt(s+1.25, z+2.6, out+.08),
                          w.pt(s, z+3.35, out+.08), EDGE)
        if gabled:
            gable(m, w)
        if k in (4, 10):
            porch(m, w, k == 4)
    for y in (-29.5, 29.5):
        x = 42
        n = 16 if m.detail else 10
        m.column(x, y, -.6, 3.86, 67, IVORY, n)
        for z in (7, 14, 53, 60, 65.7):
            if m.detail or z in (14, 53, 65.7):
                m.column(x, y, z, 4.18, .68, EDGE, n)
        m.dome(x, y, 66.38, 3.85, 5.8, COPPER, n, 5 if m.detail else 3)
        m.column(x, y, 72, .48, 2.9, DARK, 6, .05)
        for j in range(3):
            a = j*pi/4*(1 if y > 0 else -1)
            def point(d):
                return x+3.94*cos(a)-d*sin(a), y+3.94*sin(a)+d*cos(a)
            w = m.wall(point(-1), point(1))
            for i in range(14):
                w.panel(1, 8+4*i, 1.38, 2.25, PANE)
