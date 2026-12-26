"""Two Logan Square, Philadelphia. Local +X faces North 18th Street, +Y Cherry Street."""
from math import cos, sin, pi, tau
from art import ashlar, brass, glass, metal, pavers, rectangle, standing_seam, warm, washed

PODIUM = [-10.3, -40.5, 22.7, 41.0]
PLACE = dict(name="Two Logan Square", at=[-75.169818250, 39.955707432],
             group="attraction", angle=-9.49, view=[2, 0, 68, 17.62, 58, -120], detail=62,
             replace=[[-17.7, -40.2, 22.7, 41.0]],
             lot=dict(ground=[-18.6, -41.5, 23.7, 42.0], surface="plaza"))

LIGHT = ashlar("c6b8a4")
BROWN = ashlar("8f8177")
BASE = ashlar("b1a392")
TRIM = ashlar("d0c3af")
SILL = "a4978a"
GLASS = glass("43566a")
STRIP = glass("27323f")
FIELD = glass("33475a")
DARK = glass("222c35")
MULLION = metal("7d7a78")
ROOF = "a8a39a"
DECK = "8b8781"
SEAM = standing_seam("7fa29f")
STEEL = metal("9ea5a6")
LAMPS = [warm("8c8172"), warm("7b7a78"), warm("94836c")]

Z0, FLOOR = 16.35, 3.805           # 29 tower floors above the podium


def level(k):
    return Z0 + k*FLOOR


# Tower outlines, counterclockwise from the southwest corner.
LOWER = [(-17.7, -28), (-4, -28), (-4, -34.2), (16.2, -34.2), (16.2, 34.6), (-4, 34.6),
         (-4, 28.6), (-17.7, 28.6)]
NOTCHED = LOWER[:4] + [(16.2, -13.8), (14.7, -13.8), (14.7, -9.7), (16.2, -9.7), (16.2, 10.7),
                       (14.7, 10.7), (14.7, 14.7), (16.2, 14.7)] + LOWER[4:]
UPPER = [(-17.7, -28), (1.3, -28), (1.3, -31.9), (10.9, -31.9), (10.9, -28.8), (13.8, -28.8),
         (13.8, -19.3), (10.1, -19.3), (10.1, -9.8), (13.1, -9.8), (13.1, 10.2), (10.1, 10.2),
         (10.1, 19.7), (13.8, 19.7), (13.8, 29.3), (10.9, 29.3), (10.9, 32.4), (1.3, 32.4),
         (1.3, 28.6), (-17.7, 28.6)]


def tier(m, ring, k0, k1, seed):
    """Granite body, one glass ribbon a floor, a few occupied rooms and fine mullions."""
    z, top = level(k0), level(k1)
    m.prism(ring, z, top, LIGHT, ROOF)
    for j, face in enumerate(m.walls(ring)):
        n = max(1, round(face.length/1.52))
        pitch = face.length/n
        for k in range(k0, k1):
            sill = level(k)+1.72
            face.panel(face.length/2, sill, face.length+.24, 1.86, GLASS, .12)
            if m.detail and face.length > 3:
                a, b = -.2, face.length+.2
                m.quad(face.pt(a, sill, .26), face.pt(b, sill, .26),
                       face.pt(b, sill, .1), face.pt(a, sill, .1), SILL)
                face.panel(face.length/2, sill-.2, face.length+.4, .2, SILL, .26)
            if n < 3:
                continue
            i = (k*7+j*5+seed) % 11
            while i < n:
                h = (i*37+k*61+j*23+i*k*13+seed*17) % 29
                width = 1+(h % 3 == 0)
                if h < 12 and i+width <= n:
                    face.panel((i+width/2)*pitch, sill+.1, width*pitch-.22, 1.62, LAMPS[h % 3], .16)
                i += 7+h % 9
        if m.detail and n > 2:
            for i in range(1, n):
                face.panel(i*pitch, z, .09, top-z, MULLION, .2)
    for face in m.walls(ring):
        face.box(face.length/2, top, face.length, .42, .62, TRIM, -.21)


def stripe(face, s, width, k0, k1, tint=STRIP, out=.31):
    face.panel(s, level(k0)+.05, width, level(k1)-level(k0)-.1, tint, out)


def field(face, s, width, k0, k1):
    face.panel(s, level(k0), width, level(k1)-level(k0), BROWN, .06)


def glazing(m, face, s, width, k0, k1):
    """A larger glass field with slim transoms and uprights."""
    stripe(face, s, width, k0, k1, FIELD, .29)
    if m.detail:
        n = max(2, round(width/1.4))
        for i in range(n+1):
            face.panel(s-width/2+width*i/n, level(k0)+.05, .1, level(k1)-level(k0)-.1, MULLION, .35)
        for k in range(k0+1, k1):
            face.panel(s, level(k), width, .12, MULLION, .36)


def west(m):
    face = m.wall((-17.7, 28.6), (-17.7, -28))
    c = face.length/2
    field(face, c, 10.4, 0, 29)
    for side in (-1, 1):
        field(face, c+side*22, 7.7, 0, 29)
        field(face, c+side*7.2, 3.6, 0, 24)
        for s in (21.6, 4.7):
            stripe(face, c+side*s, .95, 19, 29)
        glazing(m, face, c+side*13, 3, 0, 24)
        face.box(c+side*13, level(24), 4.6, .6, .5, TRIM, .22)
    glazing(m, face, c, 4.4, 19, 24)
    glazing(m, face, c, 2.6, 0, 19)


def flanks(m):
    for y, bay, out, sign in ((-28, -34.2, -31.9, 1), (28.6, 34.6, 32.4, -1)):
        def wall(u0, u1, v):
            return m.wall((u0, v), (u1, v)) if sign > 0 else m.wall((u1, v), (u0, v))
        side = wall(-17.7, -4, y)
        s = side.length/2+sign*1.1
        field(side, s, 7.2, 0, 24)
        stripe(side, s, .95, 19, 29)
        front = wall(-4, 16.2, bay)
        c = front.length/2
        for t in (-1, 1):
            field(front, c+t*5.4, 4.8, 0, 24)
            stripe(front, c+t*4.4, .95, 18, 23)
        glazing(m, front, c, 3.4, 0, 18)
        glazing(m, front, c, 5, 18, 23)
        front.box(c, level(23)+.1, 11, .7, .7, TRIM, .25)
        head = wall(1.3, 10.9, out)
        stripe(head, head.length/2, 1.4, 24, 29)


def east(m):
    face = m.wall((16.2, -34.2), (16.2, 34.6))
    for v in (-24, .5, 24.65):
        s = v+34.2
        for t in (-1, 1):
            field(face, s+t*5.3, 5.8, 0, 24)
            stripe(face, s+t*5.6, 1, 0, 18)
            stripe(face, s+t*7.7, .8, 17, 23)
        glazing(m, face, s, 1.7, 0, 18)
        glazing(m, face, s, 12, 18, 23)
        if abs(v) > 1:
            face.box(s, level(23)+.1, 14.4, .7, .6, TRIM, .25)
    for v in (-11.75, 12.7):
        stripe(face, v+34.2, 1, 0, 17)
    middle = m.wall((13.1, -9.8), (13.1, 10.2))
    glazing(m, middle, 10, 8.4, 24, 29)
    for t in (-1, 1):
        stripe(middle, 10+t*6.4, .95, 24, 29)
    for y in (-28.8, 19.7):
        turret = m.wall((13.8, y), (13.8, y+9.6))
        stripe(turret, turret.length/2, 1.4, 24, 29)


def gable(m, u0, u1):
    """Stepped, shallow gable with a metal top, extruded across the crown."""
    z = level(29)
    line = [(-9.9, z), (-9.9, 137.7), (-7.15, 138.65), (-7.05, 139.35), (.3, 142),
            (7.65, 139.35), (7.75, 138.65), (10.4, 137.7), (10.4, z)]
    for a, b in zip(line, line[1:]):
        if a[0] == b[0]:
            tint = LIGHT
        else:
            tint = SEAM
        m.quad((u0, *a), (u1, *a), (u1, *b), (u0, *b), tint)
        m.tri((u1, .3, z), (u1, *b), (u1, *a), LIGHT)
        m.tri((u0, .3, z), (u0, *a), (u0, *b), LIGHT)


def crown(m):
    z = level(29)
    m.box(-3.4, -17.3, z, 22.4, 15, 132.7-z, LIGHT, top=ROOF, bottom=False)
    m.box(-2.5, .3, z, 17, 20, 134.45-z, BASE, top=ROOF, bottom=False)
    gable(m, -15.5, -11)
    gable(m, 5.9, 10.2)
    # Screen around the open cooling yard to the north.
    m.box(-13.45, 17.8, z, 2.3, 15, 132.6-z, LIGHT, top=ROOF, bottom=False)
    m.box(-5.1, 24.25, z, 14.4, 2.1, 132.6-z, LIGHT, top=ROOF, bottom=False)
    m.box(5.9, 15.6, z, 3.8, 10.5, 132.7-z, LIGHT, top=ROOF, bottom=False)
    m.box(-6, 16.85, z+.7, 8, 12.3, 6.2, STEEL, top=DECK, bottom=False)
    for v in (12.75, 16.85, 20.95):
        n = 16 if m.detail else 8
        m.column(-6, v, 133.6, 1.75, .65, STEEL, n, cap=DARK)
        if m.detail:
            for i in range(6):
                a = i*tau/6
                m.box(-6+.85*cos(a), v+.85*sin(a), 134.27, 1.5, .32, .05, "c7cbca", a, bottom=False)
            m.column(-6, v, 134.27, .32, .14, STEEL, 8)
    if m.detail:
        for u in (-.9, .7):
            m.beam((u, 11, 129.4), (u, 23, 129.4), .22, STEEL, 6)
        for v in (13.5, 17, 20.5):
            m.box(-.1, v, z, 2.6, .3, 2.6, STEEL, bottom=False)
    # Penthouse equipment, vent and dish.
    m.box(-2.3, -5.7, 134.45, 9.8, 3.5, .95, BASE, top=ROOF, bottom=False)
    m.box(-3.4, 5.2, 134.45, .55, 4.4, 1.7, STEEL, bottom=False)
    m.column(4.2, 2, 134.45, .18, 1.5, STEEL, 6)
    m.column(4.2, 2, 135.5, .3, .75, "dfe1dc", 14 if m.detail else 8, upper=1.4)
    # Two square lanterns.
    for v0 in (-28, 20.8):
        v, size = v0+3.95, 7.9
        m.box(6.15, v, z, size, size, 135.55-z, LIGHT, top=False, bottom=False)
        m.box(6.15, v, 135.55, size+.36, size+.36, .4, TRIM)
        m.prism(rectangle(6.15, v, 7.1, 7.1), 135.95, 139.4, SEAM, False, rectangle(6.15, v, .12, .12))
        for face in m.walls(rectangle(6.15, v, size, size)):
            face.panel(size/2, z+1.6, 1.5, 5.6, STRIP, .1)
            if m.detail:
                for s in (-.85, .85):
                    face.box(size/2+s, z+1.4, .2, .24, 6, TRIM, .1)
                face.panel(size/2, z+4.4, 1.5, .12, MULLION, .15)
    # West gable has a pair of slots. The east gable carries the lit dial.
    face = m.wall((-15.5, 10.4), (-15.5, -9.9))
    for t in (-4.7, 4.7):
        face.panel(10.1+t, z+1.2, 1.3, 5.4, STRIP, .1)
    field_width = 6
    face.panel(10.1, z+.6, field_width, 6.6, BROWN, .06)
    face = m.wall((10.2, -9.9), (10.2, 10.4))
    face.arch(10.2, z+.62, 8.8, 12.1, STRIP, .1, 16 if m.detail else 8)
    dial(m, face, 10.2, 133.95, 2.7)
    m.light(*face.xy(10.2, 1.6), 133.95, 9, "ffdc9d")


def dial(m, face, s, z, r):
    n = 24 if m.detail else 12
    def at(a, q, out=.22):
        return face.pt(s+q*sin(a), z+q*cos(a), out)
    for i in range(n):
        m.tri(at(0, 0), at((i+1)*tau/n, r), at(i*tau/n, r), washed("fbe6b6"))
        if m.detail:
            m.quad(at(i*tau/n, r, .27), at((i+1)*tau/n, r, .27), at((i+1)*tau/n, r+.24, .27),
                   at(i*tau/n, r+.24, .27), brass("7f6a4c"))
    def hand(a, q0, q1, w):
        dx, dz = cos(a)*w/2, -sin(a)*w/2
        p = [(s+q*sin(a)+e*dx, z+q*cos(a)+e*dz) for q, e in ((q0, -1), (q0, 1), (q1, 1), (q1, -1))]
        m.quad(*[face.pt(u, h, .3) for u, h in p], "39424a")
    for i in range(12):
        if m.detail or i % 3 == 0:
            hand(i*tau/12, r*.8, r*.94, .16)
    hand(tau*(10+1/6)/12, -.2, r*.52, .26)
    hand(tau/6, -.3, r*.76, .18)


def podium(m):
    w, s, e, n = PODIUM
    # Two shallow openings interrupt the terrace parapet along 18th Street.
    ring = [(w, s), (e, s)]
    for a, b in ((-25.7, -22.2), (23, 26.5)):
        ring += [(e, a), (20.7, a), (20.7, b), (e, b)]
    ring += [(e, n), (w, n)]
    lower = [(w, s), (e, s), (e, n), (w, n)]
    m.prism(lower, -.6, 12.9, BASE, DECK)
    m.prism(ring, 12.9, Z0, BASE, ROOF)
    m.box(-14, .3, -.6, 7.4, 56.6, Z0+.6, BASE, top=False, bottom=False)
    m.box(-14, -34.1, -.6, 7.4, 12.2, 5.5, BASE, top=ROOF, bottom=False)
    m.box(-16.35, 34.3, -.6, 2.7, 11.4, 5.5, BASE, top=ROOF, bottom=False)
    m.box(-12.65, 31.65, -.6, 4.7, 6.1, 16.4, BASE, top=ROOF, bottom=False)
    m.box(-12.65, 37.35, -.6, 4.7, 5.3, 5.5, BASE, top=ROOF, bottom=False)
    # One-floor plinths where the tower bays land on the terrace.
    for u, v, wide, deep in ((18.45, 24.85, 4.5, 14.1), (18.45, -24.1, 4.5, 14.2),
                             (6, 36.95, 14.2, 4.7), (6, -36.4, 14.2, 4.4)):
        m.box(u, v, Z0, wide, deep, 3.6, BASE, top=ROOF, bottom=False)
        for face in m.walls(rectangle(u, v, wide, deep)):
            if face.length > 5:
                for t in range(-2, 3):
                    face.panel(face.length/2+t*2.5, Z0+1.1, 1.4, 1.55, DARK, .08)
    faces = m.walls(lower)
    for j, face in enumerate(faces[:3]):
        c = face.length/2
        for z, h, out in ((14.55, .3, .2), (15.8, .55, .34), (4.55, .35, .2)):
            if j == 1 and z > 12:
                for a, b in ((0, 14.8), (18.3, 63.5), (67, 81.5)):
                    face.box((a+b)/2, z, b-a, .5, h, TRIM, out-.25)
            elif j == 1:
                for a, b in ((0, c-9.6), (c+9.6, face.length)):
                    face.box((a+b)/2, z, b-a, .5, h, TRIM, out-.25)
            else:
                face.box(c, z, face.length+.3, .5, h, TRIM, out-.25)
        count = round((face.length-2)/3.04)
        for i in range(count):
            t = c+(i-(count-1)/2)*3.04
            for row, z in enumerate((1.25, 5.35, 8.95, 12.4)):
                if j == 1 and abs(t-c) < (4.5 if row == 3 else 5.2 if row == 2 else 9.2):
                    continue
                if j == 1 and row == 3 and (14 < t < 19 or 62.7 < t < 67.8):
                    continue
                h = (i*31+row*17+j*13+i*row*5) % 23
                face.panel(t, z, 1.42, 1.75, LAMPS[h % 3] if h < 3 else DARK, .08)
                if m.detail:
                    face.panel(t, z, .08, 1.75, MULLION, .13)
                    face.panel(t, z+.85, 1.42, .08, MULLION, .13)
                    face.panel(t, z-.17, 1.7, .17, TRIM, .12)
        if m.detail:
            for z in (.75, 1.65, 2.55, 3.45):
                face.panel(c, z, face.length, .06, SILL, .04)
    entrance(m, faces[1])
    # Plain service side beside the garage alley, with an estimated row of openings.
    face = m.wall((-17.7, 28.6), (-17.7, -28))
    for i in range(12):
        face.panel(5+i*4.23, 11.9, 1.42, 1.75, DARK, .08)
    face.box(face.length/2, 15.75, face.length, .5, .6, TRIM, .09)
    # Terrace planting below the middle bay.
    m.box(19.3, 0, Z0, 4.7, 27, .16, "858462", bottom=False)
    if m.detail:
        path = [(19.5+.8*sin(i*.75), -12.8+i*1.6) for i in range(17)]
        for (a, b), (c0, d) in zip(path, path[1:]):
            m.quad((a-.35, b, Z0+.24), (a+.35, b, Z0+.24), (c0+.35, d, Z0+.24), (c0-.35, d, Z0+.24),
                   "d8d0bf")


def ringed(m, face, s, z, r0, r1, a0, a1, n, tint, out):
    for i in range(n):
        a, b = a0+(a1-a0)*i/n, a0+(a1-a0)*(i+1)/n
        p = [face.pt(s+r*cos(t), z+r*sin(t), out) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]
        m.quad(*p, tint)


def entrance(m, face):
    """Arched centre portal, framed by two low doors with round openings above."""
    c = face.length/2
    n = 14 if m.detail else 7
    face.arch(c, 0, 4.4, 10.2, DARK, .1, n)
    for t in (-1, 1):
        face.box(c+t*3.08, 0, 1.76, .8, 11.2, LIGHT, .1)
        face.panel(c+t*6.2, 0, 4.3, 3.45, DARK, .1)
        face.box(c+t*8.95, 0, 1.2, .6, 5.1, LIGHT, .1)
        face.box(c+t*6.55, 3.45, 5.6, .6, 1.65, LIGHT, .1)
        face.panel(c+t*6.2, .1, 1.6, 2.2, warm("a98a5f"), .18)
        for i in range(n):
            m.tri(face.pt(c+t*6.2, 6.4, .12), face.pt(c+t*6.2+cos(i*tau/n), 6.4+sin(i*tau/n), .12),
                  face.pt(c+t*6.2+cos((i+1)*tau/n), 6.4+sin((i+1)*tau/n), .12), DARK)
        if m.detail:
            ringed(m, face, c+t*6.2, 6.4, 1, 1.45, 0, tau, 18, TRIM, .2)
            face.box(c+t*6.2, 3.35, 1.3, .75, 1.85, TRIM, .12)
            face.box(c+t*3.08, 7.9, 1.95, .95, .25, TRIM, .1)
            face.box(c+t*3.08, 3.9, 1.95, .95, .25, TRIM, .1)
    face.box(c, 11.2, 8, .85, 1.1, LIGHT, .1)
    ringed(m, face, c, 8, 2.2, 2.75, 0, pi, n, TRIM, .3)
    face.box(c, 10.05, 1.15, .95, 2.35, TRIM, .15)
    face.panel(c, 12.6, 4.5, 1.7, DARK, .08)
    face.panel(c, .1, 1.7, 2.3, warm("b08f63"), .18)
    # Hanging lantern in the arch.
    x, y = face.xy(c, .35)
    m.column(x, y, 3.2, .22, 1.7, warm("ffd08a"), 8, upper=.62, cap=metal("4b4338"))
    if m.detail:
        m.wire((x, y, 4.9), (x, y, 9.7), .04, metal("4b4338"))
        for t in (-1.45, -.72, .72, 1.45):
            face.panel(c+t, 2.6, .07, 5.6, MULLION, .14)
        for z in (2.6, 4.4, 6.2, 8):
            face.panel(c, z, 4.4, .09, MULLION, .15)
    m.light(*face.xy(c, 1.4), 4, 8, "ffca86")


def build(m):
    m.box(2.55, .25, .02, 42, 83.2, .06, pavers("b5aa9e"), bottom=False)
    podium(m)
    tier(m, LOWER, 0, 17, 3)
    tier(m, NOTCHED, 17, 24, 3)
    tier(m, UPPER, 24, 29, 8)
    west(m)
    flanks(m)
    east(m)
    crown(m)
