"""O2 Academy Brixton, the 1929 Astoria on the corner of Stockwell Road and Astoria Walk."""
from math import cos, pi, radians, sin
from art import ashlar, brick, glass, lit, metal, rectangle, standing_seam, warm, washed

# +Y follows Astoria Walk (18 degrees east of north). The entrance front is skewed to it.
OUTLINE = [[-24, -35.5], [4.26, -46.9], [8.0, -48.6], [12.0, -50.7], [16.4, -50.2], [19.2, -46.4],
           [20.9, -41.5], [20.9, 51], [7.5, 45.8], [-24, 33.3]]
PLACE = dict(name="Brixton Academy", at=[-0.1149086, 51.4655866], angle=-18,
             group="attraction", view=[4, -31, 6, 18.4, 60, 10], detail=54,
             replace=[OUTLINE],
             lot=dict(ground=[[-24.6, -36.2], [4.0, -48.0], [7.6, -49.9], [11.8, -51.9], [17.1, -51.4],
                              [20.3, -46.8], [21.5, -41.7], [21.5, 51.9], [7.2, 46.5], [-24.6, 33.9]],
                      surface="plaza"))

FAIENCE = ashlar("e6d6b2")
TRIM = ashlar("f1e5c8")
SHADE = ashlar("c9b68f")
GREEN = metal("4d8067")
LATTICE = metal("86a48d")
COPPER = metal("5a5148")
RIB = metal("71806c")
BRICK = brick("a18866")
COPING = "b9a88c"
FLAT = "77766f"
ROOF = standing_seam("a3a297")
WOOD = metal("55271f")
OXIDE = "a34a3c"
GLASS = glass("33414a")
DARK = glass("1d2428")
NAVY = metal("25335f")
IRON = metal("3a3b3a")
NEON = lit("b0ecc6")
SIGN = lit("f3e6c4")
LAMP = lit("ffe2a0")
ROOM = warm("8f7752")

F0, F1 = (4.26, -46.9), (20.9, -41.5)


def arc(m, face, r, z, r2, z2, tint, n, a0=0, a1=pi):
    """Part of a drum or dome standing out from the entrance front."""
    c = face.length/2
    def at(i, q, h):
        a = a0+(a1-a0)*i/n
        return face.pt(c-q*cos(a), h, q*sin(a))
    for i in range(n):
        if r2 < .01:
            m.tri(at(i, r, z), at(i+1, r, z), at(i, 0, z2), tint)
        else:
            m.quad(at(i, r, z), at(i+1, r, z), at(i+1, r2, z2), at(i, r2, z2), tint)


def entrance(m, face):
    c, n = face.length/2, 30 if m.detail else 14
    for r, z in ((6.5, .17), (6.15, .34)):
        arc(m, face, r, 0, r, z, SHADE, n)
        arc(m, face, r, z, .001, z, TRIM, n)
    # Doors stand well back between the piers.
    arc(m, face, 4.1, .34, 4.1, 4.75, WOOD, 10)
    for i in range(5):
        a = pi*(i+.5)/5
        lo, hi = a-.23, a+.23
        arc(m, face, 4.16, .6, 4.16, 2.75, ROOM if i in (1, 2, 3) else DARK, 1, lo, hi)
        arc(m, face, 4.16, 3.1, 4.16, 4.2, ROOM if i == 2 else DARK, 1, lo, hi)
        if m.detail:
            arc(m, face, 4.21, .55, 4.21, 2.9, WOOD, 1, a-.018, a+.018)
    for deg in (30, 60, 90, 120, 150):
        a = radians(deg)
        x, y = face.xy(c-5.65*cos(a), 5.65*sin(a))
        t = face.angle+a+pi/2
        m.box(x, y, .34, .85, .85, 4.41, FAIENCE, t, top=False, bottom=False)
        if m.detail:
            m.box(x, y, .34, 1.02, 1.02, .4, TRIM, t, bottom=False)
            m.box(x, y, 4.35, 1.06, 1.06, .38, TRIM, t, bottom=False)
            q = face.xy(c-6.13*cos(a), 6.13*sin(a))
            m.box(*q, 1.45, .62, .07, 1.35, NAVY, t)
    for lo, hi in ((0, .3), (pi-.3, pi)):
        arc(m, face, 5.95, .34, 5.95, 4.75, FAIENCE, 2, lo, hi)
        arc(m, face, 6.0, 1.2, 6.0, 3.7, DARK, 1, lo+.06, hi-.06)
    # Canopy with a blank programme band.
    arc(m, face, 4.0, 4.75, 6.4, 4.7501, SHADE, n)
    arc(m, face, 6.4, 4.75, 6.4, 6.1, FAIENCE, n)
    arc(m, face, 6.45, 5.12, 6.45, 5.72, SIGN, n, .16, pi-.16)
    arc(m, face, 6.4, 6.1, 6.7, 6.2, TRIM, n)
    arc(m, face, 6.7, 6.2, 6.7, 6.5, TRIM, n)
    arc(m, face, 6.7, 6.5, 5.95, 6.56, SHADE, n)
    # Copper drum and half dome.
    arc(m, face, 5.95, 6.56, 5.72, 7.35, COPPER, n)
    steps = 9 if m.detail else 5
    def shell(j):
        t = pi/2*j/steps
        return 5.6*cos(t), 7.35+5.05*sin(t)
    for j in range(steps):
        r, z = shell(j)
        r2, z2 = shell(j+1)
        arc(m, face, r, z, max(0, r2), z2, COPPER, n)
        for deg in (4, 30, 60, 90, 120, 150, 176):
            a = radians(deg)
            if j < steps-1:
                w = .055+.004*j
                arc(m, face, r+.07, z+.03, r2+.07, z2+.03, RIB, 1, a-w, a+w)
            for side in (-1, 1) if m.detail else (0,):
                if j == steps-1:
                    continue
                def edge(q, h):
                    b = a+side*.17/max(q/2.6, .6)*.5
                    return face.pt(c-(q+.13)*cos(b), h+.05, (q+.13)*sin(b))
                m.beam(edge(r, z), edge(r2, z2), .035 if m.detail else .07, NEON, 3)
    arc(m, face, 1.0, 12.3, .8, 12.62, RIB, 12 if m.detail else 6)
    arc(m, face, .8, 12.62, .001, 12.75, RIB, 12 if m.detail else 6)
    if m.detail:
        for i in range(30):
            a = pi*(i+.5)/30
            p = face.xy(c-5.86*cos(a), 5.86*sin(a))
            m.box(*p, 6.83, .27, .1, .27, RIB, face.angle+a+pi/2, bottom=False)
    for deg in (6, 30, 60, 90, 120, 150, 174):
        a = radians(deg)
        x, y, z = face.pt(c-6.32*cos(a), 7.22, 6.32*sin(a))
        m.column(x, y, 6.5, .07, .5, IRON, 4, cap=False)
        m.ellipsoid(x, y, z, .27, .27, .27, LAMP, 8 if m.detail else 5, 4 if m.detail else 3)
    m.light(*face.pt(c, 3.4, 5), 9, "ffc983")
    m.light(*face.pt(c, 9.5, 6.4), 7, "7fe7a8")


def front(m):
    face = m.wall(F0, F1)
    c, w = face.length/2, face.length
    # One faience slab with a stepped parapet. The side returns meet the brick flanks.
    face.box(c, 0, w, 3, 17.05, FAIENCE, -1.5, TRIM)
    face.box(c, 17.05, 12.8, 2.2, .8, FAIENCE, -1.15, TRIM)
    face.box(c, 17.05, 6.4, 2.0, 1.35, TRIM, -.9)
    face.panel(c, 17.3, 5.6, .82, GREEN, .15)
    # Blank name board, in its original frame position.
    face.box(c, 15.15, 5.0, .22, 1.3, NAVY, .2)
    for s in (1.2, w-1.2):
        face.box(s, 0, 2.4, .5, 17.4, FAIENCE, .2, TRIM)
        face.panel(s, 14.65, .95, 1.95, GREEN, .5)
        face.panel(s, 15.05, 1.35, 1.15, GREEN, .52)
        face.box(s, 6.3, 1.5, .12, 6.8, NAVY, .72)
        face.panel(s, 4.6, 1.0, 1.55, GREEN, .5)
        face.box(s, .95, 1.75, .18, 3.35, IRON, .5)
        face.panel(s, 1.2, 1.35, 2.6, NAVY, .62)
        base = face.pt(s, 13.65, .95)
        m.column(*base, .075, 9.0, "e8e5da", 5, .045)
        m.light(*face.pt(s, 11, 1.4), 4.5, "ffd89a")
        if m.detail:
            face.box(s, 13.2, 1.75, .5, .22, GREEN, .62)
            face.box(s, 15.5, .3, .5, .3, TRIM, .72)
            face.box(s, 0, 2.6, .64, .75, SHADE, .2)
            face.box(s, 6.12, 1.7, .34, .13, IRON, .65)
    # Grille behind the dome, cut into the slab by a raised surround.
    face.panel(c, 6.8, 11.5, 6.35, DARK, .06)
    if m.detail:
        for i in range(24):
            s = c-5.75+11.5*(i+.5)/24
            face.panel(s, 6.8, .1, 6.35, LATTICE, .12)
        for i in range(13):
            face.panel(c, 6.9+i*.5, 11.5, .09, LATTICE, .15)
    else:
        for s in (c-4.7, c+4.7):
            face.panel(s, 6.9, 1.9, 6.1, metal("5f7568"), .12)
    for s in (c-6.0, c+6.0):
        face.box(s, 0, .55, .34, 13.6, TRIM, .12)
    face.box(c, 13.15, 12.6, .34, .5, TRIM, .12)
    face.box(c, 13.75, 12.9, .85, .42, TRIM, .3)
    if m.detail:
        for i in range(42):
            face.box(c-6.1+12.2*i/41, 13.52, .14, .3, .24, SHADE, .42)
        face.box(c, 16.5, 11.6, .12, .14, TRIM, .04)
        face.box(c, 14.45, 11.6, .12, .12, TRIM, .04)
        for s in (c-5.75, c+5.75):
            face.box(s, 14.57, .14, .12, 1.93, TRIM, .04)
    entrance(m, face)


def shops(m):
    ring = [(-24, -35.5), (4.4, -45.8), (9, -33.7), (-24, -21.6)]
    m.prism(ring, 0, 12.35, BRICK, FLAT)
    face = m.wall(ring[0], ring[1])
    length = face.length
    face.panel(length/2, 0, length, 12.35, FAIENCE, .05)
    bay = (length-2.4)/5
    face.box(length/2, 4.35, length, .7, .34, TRIM, .2)
    face.box(length/2, 11.3, length, .75, .35, TRIM, .2)
    face.box(length/2, 12.35, length, .5, .3, TRIM, -.2)
    face.box(length/2+1, 12.35, length-7.6, .55, 1.55, FAIENCE, -.35, TRIM)
    fascia = ["4a5450", "78433a", "38434d", "5b5a50", "35473f"]
    for i in range(5):
        s = 1.2+bay*(i+.5)
        face.panel(s, .35, bay-.9, 2.95, ROOM if i in (1, 3) else DARK, .12)
        face.panel(s, 3.42, bay-.8, .82, fascia[i], .16)
        face.panel(s, 5.0, bay-1.3, 6.1, OXIDE, .1)
        for f, z in enumerate((5.1, 8.55)):
            for k in range(3):
                on = (i*7+f*5+k*3) % 11 == 3
                if m.detail or on:
                    face.panel(s+(k-1)*(bay-1.4)/3, z, (bay-1.4)/3-.14, 2.45, ROOM if on else GLASS, .15)
            if not m.detail:
                face.panel(s, z, bay-1.45, 2.45, GLASS, .13)
            if m.detail:
                for k in range(6):
                    face.panel(s+(k-2.5)*(bay-1.4)/6, z, .055, 2.45, OXIDE, .19)
                face.panel(s, z+1.65, bay-1.4, .07, OXIDE, .2)
    for i in range(6):
        s = 1.2+bay*i
        face.box(s, 0, .95, .5, 11.3, FAIENCE, .12, False)
        if m.detail:
            face.box(s, 10.85, 1.15, .66, .4, TRIM, .14)
            face.box(s, 4.69, 1.12, .62, .3, TRIM, .14)
            face.box(s, 0, 1.1, .64, .55, SHADE, .14)
    for i in (1, 3):
        m.light(*face.pt(1.2+bay*(i+.5), 2.5, 1.2), 5, "ffd09a")
    end = m.wall(ring[3], ring[0])
    for f, z in enumerate((5.3, 8.6)):
        for i in range(3):
            if m.detail or (i+f) == 2:
                end.panel(3+i*3.9, z, 1.5, 1.9, ROOM if i+f == 2 else GLASS, .07)


def parapet(m, ring, z, tint=COPING, h=.4):
    for a, b in zip(ring, ring[1:]+ring[:1]):
        side = m.wall(a, b)
        side.box(side.length/2, z, side.length, .42, h, tint, -.21)


def foyer(m):
    """Brick foyer block behind the entrance, with a lower roof in the middle."""
    ring = [(5.2, -43.8), (20.7, -38.8), (20.7, -13.8), (-23.8, -13.8), (-23.8, -18.3), (-3.9, -25.7), (9, -33.9)]
    well = rectangle(8, -23, 10, 12)
    m.prism(ring, 0, 11.6, BRICK, cap=False)
    m.cap(ring, 11.6, FLAT, [well])
    for a, b in zip(well, well[1:]+well[:1]):
        m.quad((*b, 7.6), (*a, 7.6), (*a, 11.6), (*b, 11.6), BRICK)
    m.cap(well, 7.6, "6a6b66")
    m.box(6, -23, 7.6, 3.6, 6.4, .7, metal("8d918d"), top=GLASS, bottom=False)
    for y in (-20.5, -25.0):
        m.box(10.8, y, 7.6, 2.1, 2.6, 1.5, metal("a9aca6"), bottom=False)
    # The higher range beside Astoria Walk and its stair tower.
    m.box(17.05, -29.6, 11.6, 7.3, 18.4, 1.5, BRICK, top=FLAT, bottom=False)
    m.box(17.2, -17.2, 0, 7.8, 6.8, 15.3, BRICK, top=FLAT, bottom=False)
    if m.detail:
        parapet(m, rectangle(17.2, -17.2, 7.8, 6.8), 15.3)
        parapet(m, rectangle(17.05, -29.6, 7.3, 18.4), 13.1, h=.25)
    m.box(17.4, -30.5, 13.1, 2.4, 3.6, 1.3, metal("a5a89f"), bottom=False)
    side = m.wall((20.7, -38.8), (20.7, -20.7))
    for f, z in enumerate((1.7, 4.8, 7.8, 10.5)):
        for i in range(6):
            on = (i*5+f*7) % 13 == 4
            if m.detail or on:
                side.panel(1.9+i*2.9, z, 1.05, 1.5, ROOM if on else GLASS, .07)
            if m.detail:
                side.box(1.9+i*2.9, z-.16, 1.25, .16, .14, COPING, .08)
    tower = m.wall((21.1, -20.6), (21.1, -13.8))
    for z in (3.2, 6.4, 9.6, 12.4):
        if m.detail:
            tower.panel(4.6, z, .95, 1.4, GLASS, .06)
    if m.detail:
        for s in (3.35, 9.2, 15.0):
            m.beam(side.pt(s, .2, .16), side.pt(s, 12.7, .16), .08, IRON, 4)
        m.beam(side.pt(3.35, 7.1, .16), side.pt(15, 7.1, .16), .07, IRON, 4)
        for z in (3.9, 7.1, 10.2):
            side.box(16.5, z, 3.0, 1.1, .1, IRON, .6)
            m.beam(side.pt(15.1, z+1, 1.1), side.pt(17.9, z+1, 1.1), .035, IRON, 3)


def auditorium(m):
    w, e, s, n, ridge = -24, 20.9, -13.8, 24, -1.55
    m.box(ridge, (s+n)/2, 0, e-w, n-s, 10.6, BRICK, top=False, bottom=False)
    lo, hi = 10.6, 19.4
    a, b, c, d = (w-.35, lo), (ridge, hi), (e+.35, lo), None
    m.quad((a[0], n, lo), (a[0], s, lo), (ridge, s, hi), (ridge, n, hi), ROOF)
    m.quad((c[0], s, lo), (c[0], n, lo), (ridge, n, hi), (ridge, s, hi), ROOF)
    m.tri((a[0], s, lo), (c[0], s, lo), (ridge, s, hi), BRICK)
    m.tri((c[0], n, lo), (a[0], n, lo), (ridge, n, hi), BRICK)
    m.box(ridge, (s+n)/2, hi-.12, .8, n-s, .3, metal("85877f"), bottom=False)
    for y in (-8, 5, 18):
        m.column(ridge, y, hi+.15, .5, .75, metal("b5b8b1"), 10 if m.detail else 6)
        if m.detail:
            m.column(ridge, y, hi+.9, .8, .28, metal("8c9089"), 10, .3)
    for x, p, q in ((e, (e, s), (e, n)), (w, (w, n), (w, s))):
        wall = m.wall(p, q)
        for i in range(8):
            t = 2.4+i*4.7
            wall.box(t-1.9, 0, .7, .3, 9.9, BRICK, .15)
            if m.detail:
                wall.panel(t+.45, 7.9, 1.2, 1.0, GLASS, .06)
                if i % 3 == 1:
                    wall.panel(t+.45, .1, 2.0, 2.4, WOOD, .07)
                    wall.box(t+.45, 2.6, 2.4, .5, .16, COPING, .25)
        wall.box(wall.length/2, 10.25, wall.length, .5, .3, metal("747770"), .22)
        m.light(*wall.pt(9, 3.2, .8), 4, "ffd09a")


def stage(m):
    """Low dressing rooms fill the slanted north end around the flat stage house."""
    low = [(-23.8, 24), (20.7, 24), (20.7, 50.8), (7.5, 45.6), (-23.8, 33.2)]
    m.prism(low, 0, 8.4, BRICK, FLAT)
    parapet(m, low[1:] + low[:1], 8.4)
    m.box(-1.5, 30.2, 8.4, 31, 12.4, 9.4, BRICK, top=FLAT, bottom=False)
    parapet(m, rectangle(-1.5, 30.2, 31, 12.4), 17.8, h=.55)
    # The painted north wall is left as plain render.
    back = m.wall((14, 36.4), (-17, 36.4))
    back.panel(15.5, 10.3, 27.5, 6.8, "c9bba0", .06)
    m.box(-1.5, 29.5, 17.8, 12, 4.6, 1.3, metal("9b9e96"), top=metal("85897f"), bottom=False)
    for x in (9, -12):
        m.box(x, 31, 17.8, 2.2, 2.2, .95, metal("b0b3ab"), bottom=False)
    for y in (39.5, 43.5):
        m.box(15, y, 8.4, 3, 2, 1.4, metal("a5a9a2"), bottom=False)
    for k, (a, b) in enumerate(((low[2], low[3]), (low[3], low[4]), (low[1], low[2]))):
        wall = m.wall(a, b)
        count = int(wall.length/4)
        for f, z in enumerate((1.6, 5.1)):
            for i in range(count):
                on = (i*3+f*5+k*4) % 10 == 2
                if m.detail or on:
                    wall.panel(wall.length*(i+.5)/count, z, 1.35, 1.6, ROOM if on else GLASS, .07)


def build(m):
    shops(m)
    foyer(m)
    auditorium(m)
    stage(m)
    front(m)
