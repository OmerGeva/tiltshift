"""The Wiltern and Pellissier Building, Wilshire Boulevard at Western Avenue.

+X is east along Wilshire, +Y is north. The office tower sits at 45 degrees
to the corner, so its parts use local axes: u runs northeast, v northwest.
"""
from math import cos, pi, sqrt
from art import (brass, ceramic, circle, edges, glass, lit, metal,
                 standing_seam, warm, washed)

MASK = [(-42.5, -11.6), (-21, -11.6), (-21, -13.1), (14, -13.1), (14, -16.9), (32, -16.9),
        (32, -12.9), (36.2, -12.9), (36.2, 20), (49.5, 20), (49.5, 45.9), (45.7, 49.8),
        (-27.7, 49.8), (-42.5, 35.1)]
PLACE = dict(
    name="The Wiltern", at=[-118.3085, 34.0611], angle=0, group="attraction",
    view=[-12, 27, 24, 17.8, 58, 144], detail=70, replace=[MASK],
    lot=dict(surface="plaza",
             ground=[(-43.2, -12.1), (-21.5, -12.1), (-21.5, -13.4), (13.5, -13.4), (13.5, -17.1),
                     (32.4, -17.1), (32.4, -13.3), (36.7, -13.3), (36.7, 19.5), (50.2, 19.5),
                     (50.2, 46.2), (45.9, 50.5), (-27.4, 50.5), (-43.2, 34.7)]),
)

TILE = ceramic("86b3a4")
PALE = ceramic("9fc6b7")
DEEP = ceramic("5f9486")
SHOP = ceramic("2f5a50")
CREAM = ceramic("cfd0bd")
ZIGZAG = "5d7c71"
SPANDREL = "4d5f59"
PANE = glass("33444b")
ROOM = warm("6d7a78")
FRAME = metal("3c4a48")
ROOF = "dcdcd6"
GRAVEL = "bdbbb2"
CONCRETE = "c6bfae"
BOARD = "b3ab9a"
PATINA = standing_seam("8db39b")
SIGN = "3c7672"
NEON = lit("ff5a40")
BOARD_LIGHT = washed("f4e9cc")

WING = [(-42.1, -11.4), (-25.3, -11.4), (-25.3, 15.8), (-20.5, 15.8), (-20.5, 20.5),
        (-14, 25.7), (-4, 25.7), (-4, 30), (35, 30), (35, 20.2), (49.2, 20.2),
        (49.2, 45.7), (45.4, 49.5), (-27.7, 49.5), (-42.1, 35.1)]
STREET = {10, 11, 12, 13, 14}     # edges of WING seen from the three streets
K = sqrt(.5)


def at(u, v):
    return -29.25 + (u - v)*K, 36.1 + (u + v)*K


def plan(points):
    return [at(*p) for p in points]


def slab(u0, u1, v0, v1):
    return plan([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def pick(*n):
    """Stable, scattered occupancy. The two detail levels share it."""
    h = 17
    for i in n:
        h = (h*31 + i*37 + 11) % 1009
    h = h*h*7 % 1009
    return h


def rib(m, face, s, z0, z1, w, depth, tint, back=.05):
    x, y = face.xy(s, (depth-back)/2)
    m.box(x, y, z0, w, depth+back, z1-z0, tint, face.angle, bottom=False)


# ---- the tower ----

def bays(m, face, n, centers, width, z0, top, hood=True):
    """Dark recessed window strips between the ribs, one sash per floor."""
    for i, s in enumerate(centers):
        face.panel(s, z0, width, top-z0, SPANDREL, .04)
        z, floor = z0+.35, 0
        while z + 2.05 < top:
            on = pick(n, i, floor) % 100 < 17
            face.panel(s, z, width-.12, 2.02, ROOM if on else PANE, .08)
            if m.detail:
                face.panel(s, z+1.02, width-.12, .08, FRAME, .11)
                face.panel(s, z-.16, width, .13, DEEP, .11)
            z, floor = z+3.4, floor+1
        if hood:
            # Pointed terracotta apron at the head of each strip.
            face.panel(s, top-1.15, width, .95, TILE, .13)
            if m.detail:
                a, b, c = (face.pt(s-width/2, top-1.15, .13), face.pt(s, top-1.65, .13),
                           face.pt(s+width/2, top-1.15, .13))
                m.tri(a, b, c, TILE)


def long_face(m, face, n):
    c = face.length/2
    bays(m, face, n, [c+t for t in (-8.05, -6.15, -3.09, -1.03, 1.03, 3.09, 6.15, 8.05)],
         1.18, 12.7, 48.2)
    for t in (-4.62, 4.62):
        rib(m, face, c+t, 6.1, 49.5, 1.6, .28, TILE)
        for d in (-.42, .42):
            rib(m, face, c+t+d, 12.6, 50.3, .4, .55, PALE)
    for t in (-7.1, -2.06, 0, 2.06, 7.1):
        rib(m, face, c+t, 12.3, 49.6, .72, .34, TILE)
        if m.detail:
            rib(m, face, c+t, 12.3, 50.1, .28, .5, PALE)
    for t in (-9.45, 9.45):
        rib(m, face, c+t, 12.3, 44.6, 1.2, .24, TILE)
        rib(m, face, c+t, 12.3, 20.4, 1.45, .42, TILE)
        if m.detail:
            for d in (-.3, .3):
                rib(m, face, c+t+d, 20.4, 49.8, .16, .36, PALE)


def chamfer(m, face, n):
    c = face.length/2
    bays(m, face, n, [c-.86, c+.86], 1.12, 12.9, 39.7)
    rib(m, face, c, 12.3, 40.6, .52, .28, PALE)
    for t in (-1.72, 1.72):
        rib(m, face, c+t, 12.3, 40.6, .46, .22, TILE)
        rib(m, face, c+t, 12.3, 18.6, .5, .36, TILE)


def end_face(m, face, n, top):
    c = face.length/2
    bays(m, face, n, [c-.98, c+.98], 1.14, 12.9, min(top, 44.2)-1.2)
    rib(m, face, c, 12.3, top+.5, .62, .28, PALE)
    for t in (-2.05, 2.05):
        rib(m, face, c+t, 12.3, top+.35, .75, .4, TILE)
    for t in (-4.4, 4.4):
        rib(m, face, c+t, 12.3, top-1, .9, .22, TILE)
    for j, z in enumerate((21.5, 38.5)):
        for t in (-3.25, 3.25):
            face.panel(c+t, z, .5, 2.3, PANE, .05)
    if m.detail:
        for t in (-3.7, -2.85, 2.85, 3.7):
            rib(m, face, c+t, 12.3, top-.3, .14, .16, PALE)


def tower(m):
    ring = plan([(-13, -5.1), (-10.2, -7.9), (10.2, -7.9), (13, -5.1),
                 (13, 5.1), (10.2, 7.9), (-10.2, 7.9), (-13, 5.1)])
    m.prism(ring, 12, 40.3, TILE, GRAVEL)
    m.prism(slab(-10.2, 10.2, -7.9, 7.9), 40.3, 49.1, TILE, GRAVEL)
    m.prism(slab(-13, -10.2, -5.1, 5.1), 40.3, 43.9, TILE, GRAVEL)
    m.prism(slab(6.3, 13, -5.1, 5.1), 40.3, 57.5, TILE, GRAVEL)
    for i, face in enumerate(m.walls(ring)):
        if i in (1, 5):
            long_face(m, face, i)
        elif i in (3, 7):
            end_face(m, face, i, 57.5 if i == 3 else 43.9)
        else:
            chamfer(m, face, i)

    # The open crown: a tall screen around the roof machinery, with cross walls.
    for u0, u1, v0, v1 in ((-8.2, 6.3, -6.2, -5.3), (-8.2, 6.3, 5.3, 6.2), (-8.2, -7.3, -5.3, 5.3)):
        m.prism(slab(u0, u1, v0, v1), 49.1, 53.4, TILE, CREAM)
    for u0, u1, v0, v1, z in ((-4.4, -3.7, -5.3, 5.3, 52.2), (2.3, 4.2, -5.3, 5.3, 52.2),
                              (-7.3, -4.4, .2, 1, 52), (-3.7, 2.3, -2.6, -1.9, 52),
                              (-3.7, 2.3, .9, 1.6, 52)):
        m.prism(slab(u0, u1, v0, v1), 49.1, z, CREAM, ROOF)
    m.prism(slab(-2.6, .6, -.9, .3), 49.1, 51.2, "8b9490")
    if m.detail:
        m.prism(slab(-6.9, -5, -3.9, -1.9), 49.1, 50.7, "a9aca6")
        m.prism(slab(-2.4, .8, 2.5, 4.3), 49.1, 50.6, "a9aca6")
    crown = slab(-8.2, 6.3, -6.2, 6.2)
    for i, face in enumerate(m.walls(crown)):
        if i == 1:
            continue
        n = 7 if i != 3 else 5
        for j in range(n):
            rib(m, face, face.length*(j+.5)/n, 49.1, 54.1 if j % 2 else 53.8, .62, .26, PALE)

    # Penthouse shaft at the Wilshire end, crested with stepped fins.
    top = slab(6.3, 13, -5.1, 5.1)
    for i, face in enumerate(m.walls(top)):
        c = face.length/2
        n = 5 if i in (0, 2) else 7
        for j in range(n):
            t = abs(j-(n-1)/2)/(n/2)
            z = 59.2-1.1*t
            rib(m, face, face.length*(j+.5)/n, 54.9 if i in (1, 3) else 50, z, .58, .24, PALE)
        if i != 3:
            for j, t in enumerate((-.98, .98)):
                face.panel(c+t, 47.6 if i == 1 else 51, .95, 6.6 if i == 1 else 3.6, PANE, .09)
                if i == 1:
                    face.panel(c+t, 43.7, .95, 2, ROOM if j else PANE, .09)
    m.prism(slab(8.3, 11.2, -2.2, 2.2), 57.5, 58.6, CREAM, ROOF)


# ---- the two-storey street blocks ----

def band(m, a, b, out=0):
    """Dark tile shopfront, cream frieze and glazed upper wall share edges."""
    face = m.wall(a, b)
    s, w = face.length/2, face.length
    for z0, z1, tint in ((0, 3.9, SHOP), (3.9, 6.1, CREAM), (6.1, 12.75, TILE)):
        face.panel(s, z0, w, z1-z0, tint, out)
    return face


def frieze(m, face, s0, s1):
    s, w = (s0+s1)/2, s1-s0
    rib(m, face, s, 6.02, 6.26, w, .24, PALE)
    if m.detail:
        n = round(w/.92)
        for z, h in ((4.05, .46), (5.52, .46)):
            for i in range(n):
                a = s0+w*i/n
                m.tri(face.pt(a, z, .05), face.pt(a+w/n, z, .05), face.pt(a+w/n/2, z+h, .05), ZIGZAG)
        rib(m, face, s, 3.8, 3.98, w, .1, DEEP)
    else:
        for z in (4.1, 5.55):
            face.panel(s, z, w, .24, ZIGZAG, .04)


def shop(m, face, n, i, s, w, door=False):
    on = pick(n, i, 5) % 100 < 45
    face.panel(s, .1 if door else .55, w, 2.95 if door else 2.5, FRAME if m.detail else PANE, .04)
    parts = 3
    for j in range(parts):
        t = (j-1)*w/parts
        lit_pane = on and pick(n, i, j, 3) % 100 < 70
        if m.detail or lit_pane:
            face.panel(s+t, .3 if door else .7, w/parts-.16, 2.6 if door else 2.2,
                       ROOM if lit_pane else PANE, .08)


def upper(m, face, n, i, s, w):
    """Broad metal window with narrow side lights below a cast panel."""
    face.panel(s, 6.6, w, 3.75, FRAME if m.detail else PANE, .04)
    lights = ((-.36, .24), (0, .42), (.36, .24)) if w > 2 else ((0, .86),)
    for j, (t, k) in enumerate(lights):
        on = pick(n, i, j, 9) % 100 < 24
        if m.detail or on:
            face.panel(s+t*w, 6.75, k*w, 2.35, ROOM if on else PANE, .08)
        if m.detail:
            face.panel(s+t*w, 9.24, k*w, .98, PANE, .08)
    face.panel(s, 10.6, w, .95, DEEP, .05)
    if m.detail:
        k = 4 if w > 2 else 2
        for j in range(k):
            t = (j+.5)/k*w-w/2
            r = min(.36, w/k*.42)
            m.quad(face.pt(s+t-r, 11.07, .09), face.pt(s+t, 11.07-r, .09),
                   face.pt(s+t+r, 11.07, .09), face.pt(s+t, 11.07+r, .09), PALE)


def row(m, face, n, s0, s1, count, width):
    pitch = (s1-s0)/count
    for i in range(count):
        s = s0+pitch*(i+.5)
        upper(m, face, n, i, s, width)
        shop(m, face, n, i, s, width-.35, door=i % 3 == 1)
    for i in range(count+1):
        s = s0+pitch*i
        rib(m, face, s, 6.26, 12.9, pitch-width-.5, .16, TILE)
        if m.detail:
            for d in (-.24, .24):
                rib(m, face, s+d, 6.26, 12.9, .12, .24, PALE)


def pair(m, face, n, centers):
    for i, s in enumerate(centers):
        upper(m, face, n, 20+i, s, 1.45)
        shop(m, face, n, 20+i, s, 1.5)


def blocks(m):
    m.cap(WING, 12.3, ROOF)
    for i, (a, b) in enumerate(edges(WING)):
        if i in STREET:
            continue
        m.wall(a, b).panel(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/2, 0,
                           ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5, 12.3, CONCRETE, 0)
    # Parapets behind the glazed street walls.
    m.box(9.65, 49.3, 12.3, 73, .36, .45, TILE, bottom=False)
    m.box(49.02, 29, 12.3, .36, 17.6, .45, TILE, bottom=False)
    m.box(-41.92, 9.4, 12.3, .36, 41.6, .45, TILE, bottom=False)

    east = band(m, (49.2, 20.2), (49.2, 45.7))
    row(m, east, 1, .6, 17.1, 3, 3.9)
    frieze(m, east, 0, 17.6)
    band(m, (49.2, 45.7), (45.4, 49.5))
    north = band(m, (45.4, 49.5), (-27.7, 49.5))
    row(m, north, 2, 9.1, 62.6, 10, 3.75)
    pair(m, north, 2, (64.2, 66.55))
    frieze(m, north, 8.3, 68)
    west = band(m, (-42.1, 35.1), (-42.1, -11.4))
    pair(m, west, 3, (6.6, 8.95))
    row(m, west, 3, 10.5, 46.1, 7, 3.6)
    frieze(m, west, 5.2, 46.5)

    # Entrance pavilions under the two chamfered tower corners.
    for (a, b), n in ((((-23.1, 49.85), (-27.85, 49.85)), 1), (((-42.45, 35.2), (-42.45, 30.3)), 2)):
        face = m.wall(a, b)
        s, w = face.length/2, face.length
        rib(m, face, s, 0, 13, w, .12, TILE, .9)
        face.panel(s, .1, 1.75, 4.5, "24302f", .16)
        if m.detail:
            face.panel(s, .1, 1.35, 2.7, ROOM, .2)
            for d, z in ((1.05, 5.6), (1.35, 5.1)):
                for t in (-d, d):
                    rib(m, face, s+t, 0, z, .24, .3, PALE)
        for t in (-.8, .8):
            face.panel(s+t, 7.4, .85, 2.7, PANE, .16)
        for t in (-1.95, 0, 1.95):
            rib(m, face, s+t, 6.1, 13.7, .5, .34, PALE)
        m.light(*face.xy(s, 1), 3.4, 4.5, "ffcf8c")


def turret(m):
    x, y = 43.05, 43.4
    ring = circle(x, y, 6.6, 8, pi/8)
    for i, (a, b) in enumerate(edges(ring)):
        face = m.wall(a, b)
        s, w = face.length/2, face.length
        if i in (7, 0, 1):
            for z0, z1, tint in ((0, 3.9, SHOP), (3.9, 6.1, CREAM), (6.1, 15.5, TILE)):
                face.panel(s, z0, w, z1-z0, tint, 0)
            frieze(m, face, 0, w)
            upper(m, face, 6, i, s, 2.9)
            shop(m, face, 6, i, s, 2.6, i == 0)
        else:
            face.panel(s, 12.3, w, 3.2, TILE, 0)
        z0 = 6.26 if i in (7, 0, 1) else 12.3
        for t, z in ((.32, 15.9), (.82, 16.35), (w-.82, 16.35), (w-.32, 15.9)):
            rib(m, face, t, z0, z, .36, .2, PALE)
        rib(m, face, s, 11.65, 16.1, 1.2, .14, TILE)
    m.cap(ring, 15.5, PATINA)
    for r, z0, z1 in ((5.75, 15.5, 16.35), (4.4, 16.35, 17.15), (3, 17.15, 17.8), (1.5, 17.8, 18.25)):
        m.prism(circle(x, y, r, 8, pi/8), z0, z1, PATINA, roof=circle(x, y, r-.35, 8, pi/8))


# ---- marquee, signs and entrance ----

def marquee(m):
    front = [(10, 13.3), (8, 15), (6, 16.1), (4, 16.75), (2, 17.1),
             (-2, 17.1), (-4, 16.75), (-6, 16.1), (-8, 15), (-10, 13.3)]
    ring = plan([(-10, 8.3), (10, 8.3)] + front)
    m.prism(ring, 4, 5.2, SIGN, "9fb3b3")
    m.cap(plan([(-9.6, 8.5), (-9.6, 13.1), (-7.8, 14.6), (-3.9, 16.4), (3.9, 16.4),
                (7.8, 14.6), (9.6, 13.1), (9.6, 8.5)]), 3.95, lit("ffd190"))
    line = plan([(10, 8.3)] + front + [(-10, 8.3)])
    for i, (a, b) in enumerate(zip(line, line[1:])):
        face = m.wall(a, b)
        s, w = face.length/2, face.length
        crest = i == 5
        rib(m, face, s, 3.95, 6.95 if crest else 6.35, w+.12, .16, SIGN, .16)
        face.panel(s, 4.4, w-.12, 1.75 if crest else 1.3, BOARD_LIGHT, .2)
        face.panel(s, 4.06, w, .13, NEON, .22)
        if not crest and m.detail:
            face.panel(s, 5.87, w-.25, .3, PALE, .2)
    crest = m.wall(at(2.2, 17.1), at(-2.2, 17.1))
    c = crest.length/2
    for i in range(6):
        a, b = c+2.2*cos(pi*i/6), c+2.2*cos(pi*(i+1)/6)
        za, zb = (6.95+.5*(1-((q-c)/2.2)**2) for q in (a, b))
        m.quad(crest.pt(a, 6.9, .16), crest.pt(a, za, .16), crest.pt(b, zb, .16), crest.pt(b, 6.9, .16), SIGN)
        m.quad(crest.pt(b, 6.9, 0), crest.pt(b, zb, 0), crest.pt(a, za, 0), crest.pt(a, 6.9, 0), SIGN)

    # Recessed theatre entrance, then the bowed lobby window above it.
    face = m.wall((-27.7, 49.5), (-42.1, 35.1))
    c, w = face.length/2, face.length
    face.panel(c, 0, w, 12.4, TILE, 0)
    face.panel(c, .05, 16.4, 3.9, "343330", .06)
    for i in range(6):
        face.panel(c+(i-2.5)*1.75, .1, 1.45, 2.6, warm("8a7a62") if i % 5 else PANE, .11)
    for t in (-7.2, 7.2):
        face.panel(c+t, .7, 1.6, 2.5, brass("9c8a60"), .11)
    mid = c+.39      # the tower's centre line on this face
    for t in (-8.05, -6.15, 6.15, 8.05):
        face.panel(mid+t, 7.4, .95, 2.7, PANE, .06)
    for t in (-9.45, -7.1, -4.75, 4.75, 7.1):
        rib(m, face, mid+t, 6.3, 12.9, .72, .2, PALE)
    bow = [(c-4.1, .1), (c-2.1, .75), (c+2.1, .75), (c+4.1, .1)]
    pts = [face.xy(*p) for p in bow]
    for j, (a, b) in enumerate(zip(pts, pts[1:])):
        f = m.wall(a, b)
        s, w = f.length/2, f.length
        f.panel(s, 6.3, w, 4.3, FRAME, 0)
        f.panel(s, 10.6, w, 2, SPANDREL, 0)
        n = 4 if j == 1 else 2
        for i in range(n):
            q = w*(i+.5)/n
            f.panel(q, 6.5, w/n-.16, 2.9, ROOM if (i+j) % 3 == 1 else PANE, .04)
            if m.detail:
                f.panel(q, 9.55, w/n-.16, .9, PANE, .04)
    m.cap([face.xy(c-4.1, 0), *pts, face.xy(c+4.1, 0)], 12.6, DEEP)
    for u in (-5.5, 0, 5.5):
        m.light(*at(u, 13), 3.7, 7.5, "ffc884")


def blade(m, x, y, along):
    """Blank vertical sign: teal box, neon outline and stepped cap, no lettering."""
    def box(d, z, length, thick, h, tint):
        cx, cy = (x, y+d) if along == "y" else (x-d, y)
        w, dep = (thick, length) if along == "y" else (length, thick)
        m.box(cx, cy, z, w, dep, h, tint)
    box(.75, 7, 1.5, .5, 13, SIGN)
    box(.75, 20, 1.1, .5, .7, SIGN)
    box(.75, 20.7, .66, .42, .6, PALE)
    box(.75, 21.3, .26, .26, .7, lit("fff2d6"))
    for d in (.06, 1.44):
        box(d, 14, .1, .58, 6, NEON)
        box(d, 7.2, .07, .56, 6.6, lit("8fe8d6"))
    box(.75, 19.9, 1.3, .58, .1, NEON)
    if m.detail:
        for z in (8.6, 17.6):
            a = (x, y-.6, z) if along == "y" else (x+.6, y, z)
            b = (x, y+.2, z) if along == "y" else (x-.2, y, z)
            m.beam(a, b, .07, FRAME, 4)


# ---- theatre volumes and roofs ----

def theatre(m):
    house = [(-20.5, -11.4), (-12, -11.4), (-12, -12.9), (20.2, -12.9), (20.2, 20.5), (-20.5, 20.5)]
    m.prism(house, 0, 20.9, CONCRETE, ROOF)
    m.prism([(-19, -8), (20.2, -8), (20.2, 17.5), (-19, 17.5)], 20.9, 22.4, ROOF,
            roof=[(-11.5, -4), (20.2, -4), (20.2, 13.5), (-11.5, 13.5)])
    m.prism([(-18.3, 20.5), (-4, 20.5), (-4, 25.7), (-14, 25.7)], 12.3, 20.3, CONCRETE, ROOF)
    for x0, y0, x1, y1, h in ((20.2, -8.8, 31.8, 20.5, 23.6), (31.8, -12.7, 36, 15, 24.2),
                              (19.6, -16.8, 31.8, -8.8, 17.3), (-4, -17.6, 3.5, -12.9, 7),
                              (14, -16.4, 19.6, -12.9, 10.8)):
        m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, h, CONCRETE, top=ROOF, bottom=False)
    m.box(26, 20.3, 23.6, 11.6, .4, .8, CONCRETE, bottom=False)
    m.box(26, -8.6, 23.6, 11.6, .4, .8, CONCRETE, bottom=False)
    m.box(20.4, 6, 23.6, .4, 29, .5, CONCRETE, bottom=False)
    for y in (0, 11):
        m.box(26, y, 23.6, 1.3, 4.4, .7, GRAVEL, bottom=False)
    # Yard wing behind Wilshire, lower than the shop roofs.
    m.box(4, 27.8, 0, 16, 4.4, 7, CONCRETE, top=GRAVEL, bottom=False)
    m.box(23.5, 27.8, 0, 23, 4.4, 10.8, CONCRETE, top=GRAVEL, bottom=False)
    if m.detail:
        for z in range(14, 21, 2):
            m.box(3.9, 20.51, z, 32.6, .06, .1, BOARD, bottom=False)
            m.box(-20.51, 4.5, z, .06, 31.6, .1, BOARD, bottom=False)
            m.box(36.01, 1.1, z, .06, 27.5, .1, BOARD, bottom=False)
            m.box(4, -12.91, z, 31.5, .06, .1, BOARD, bottom=False)


def roofs(m):
    m.box(3.1, 34.2, 12.3, 10.7, 8.1, 4.1, CREAM, top=ROOF, bottom=False)
    m.box(-26.7, -7.6, 12.3, 2.7, 6.9, 2.8, CREAM, top=ROOF, bottom=False)
    m.box(-27.4, 4.7, 12.3, 3.4, 3, 2.2, CREAM, top=ROOF, bottom=False)
    m.box(37.6, 28.6, 12.3, 4.6, 4.2, 1.7, CREAM, top=GRAVEL, bottom=False)
    for x in (-12, -5, 13.5, 20.5, 27.5):
        m.box(x, 41.6, 12.3, 1.5, 1.5, .4, FRAME, top=glass("48565a"), bottom=False)
    for x, y, w, d, h in ((12.4, 33.4, 1.8, 2.2, 1.3), (17.6, 32.6, 3, 1.5, 1.1),
                          (-30.5, 18.5, 3.6, 1.8, 1.5), (-34.6, 9, 1.8, 1.8, 1.1),
                          (-35.5, -3, 1.6, 2.6, 1.2), (43.5, 26, 2.2, 1.4, .9)):
        m.box(x, y, 12.3, w, d, h, "a7b0ad", bottom=False)


def build(m):
    blocks(m)
    turret(m)
    tower(m)
    marquee(m)
    blade(m, -27.45, 49.9, "y")
    blade(m, -42.5, 34.05, "x")
    theatre(m)
    roofs(m)
