"""100 Pier 4: a wedge of white punched windows, a dark harbor slab, a glass
bay over the door and a low restaurant wing with a pool on its roof.

Plan corners and heights are Boston survey measurements in metres. Bays,
colors, base floors and terrace fittings are estimates by eye.
"""
from art import (glass, metal, curtain, warm, water, ashlar, washed, edges)

PLACE = dict(name="100 Pier 4", at=[-71.0432096, 42.3513433], angle=0,
             group="tower", order=40, view=[-4, -3, 34, 17.95, 47, 60], detail=70,
             replace=[[(-26.7, -4.9), (-25.5, -9), (-17.6, -20.4), (-3.1, -43),
                       (31.2, 15.1), (-2.4, 36.8), (-11.9, 21.4)]])

# Survey corners, counterclockwise from the west corner of the wedge.
W, T, B, E, N = (-17.18, -19.68), (-3.1, -42), (18.55, -5.3), (30.52, 15), (10.22, 26.18)
WING = [(9.9, 25.66), (7.62, 27.04), (8.18, 28.18), (-2.46, 36.08), (-11.22, 21.08),
        (-10.62, 20.6), (-11.62, 18.96)]
P, Q, J = (-12.82, 19.62), (-15.92, 13.84), (-2.04, 6.52)
R = (-5.3, .88)                     # white cladding stops short of the glass bay
PODIUM = [(-19.32, -17.36), (-17.12, -15.7), (-15.56, -16.9), J, Q,
          (-26.24, -4.84), (-26.04, -6.8), (-25.1, -8.68)]
ROOF, RIM, Z0, FLOORS = 72.2, 72.95, 15.0, 18
H = (ROOF-Z0)/FLOORS

WHITE, TRIM, JOINT = "dbdad4", "e8e7e1", "c2c1bb"
STONE, DARK = ashlar("55534f"), "4c4e51"
FRAME, SILVER = metal("3a3f44"), metal("a9b7c1")
PANE, STRIP, SHOP = glass("38536b"), glass("24394c"), glass("4c6a74")
HARBOR = glass("587a94")
ROOM = warm("4b5b68")
BAY = curtain("456880")
MEMBRANE, GEAR, FAN = "c3c4c1", "9aa0a2", "4d5356"


def lived(*key):
    """The same occupied rooms at both levels of detail."""
    n = 2166136261
    for k in key:
        n = ((n ^ (k+7))*16777619) & 0xffffffff
    n = ((n ^ (n >> 15))*2246822519) & 0xffffffff
    n = ((n ^ (n >> 13))*3266489917) & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 16


def clad(m, a, b, z, top, tint):
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z, tint, 0)
    return w


def rim(w, tint, top=RIM):
    w.box(w.length/2, ROOF-.1, w.length, .36, top-ROOF+.1, tint, -.18)


def punched(m, w, n, key, bands=(), corners=(), first=0, width=1.62, margin=.35, trim=TRIM):
    """Paired sashes, corner ribbons and the occasional long dark strip."""
    step = (w.length-2*margin)/n
    for i in range(first, FLOORS):
        z = Z0+i*H+.72
        taken = set()
        for floor, start, end in bands:
            if floor == i:
                taken.update(range(start, end))
                s = margin+step*(start+end)/2
                w.panel(s, z-.12, step*(end-start)-.3, 2.24, STRIP, .05)
                for j in range(start, end):
                    if lived(key, i, j):
                        w.panel(margin+step*(j+.5), z, step*.62, 2, ROOM, .1)
                if m.detail:
                    for j in range(start+1, end):
                        w.panel(margin+step*j, z-.12, .07, 2.24, FRAME, .13)
        for j in range(n):
            if j in taken:
                continue
            s, size = margin+step*(j+.5), width
            if j in corners:
                size = step+margin-.35
                s += (-1 if j == 0 else 1)*(margin/2-.02)
            w.panel(s, z, size, 2.02, ROOM if lived(key, i, j) else PANE, .05)
            if m.detail:
                for t in ((-.18, .2) if j in corners else (.14,)):
                    w.panel(s+size*t, z, .1, 2.02, trim, .1)


def white_block(m):
    faces = [(W, T, 9, (0, 8), 11, [(1, 2, 6), (3, 6, 9), (4, 0, 3), (8, 3, 8), (11, 0, 2),
                                    (14, 5, 9), (16, 1, 5)]),
             (T, B, 15, (0,), 12, [(1, 0, 5), (3, 9, 12), (6, 3, 7), (9, 0, 4), (10, 10, 14),
                                   (13, 5, 9), (15, 0, 3), (16, 10, 13)]),
             (R, W, 8, (7,), 13, [(1, 0, 4), (3, 4, 8), (6, 2, 7), (11, 0, 4), (14, 2, 8)])]
    for a, b, n, corner, key, bands in faces:
        w = clad(m, a, b, Z0, RIM, WHITE)
        rim(w, TRIM)
        punched(m, w, n, key, bands, corner)
        if m.detail:
            for i in range(1, FLOORS):
                w.panel(w.length/2, Z0+i*H+.12, w.length, .09, JOINT, .025)
    # The wide soffit thins toward the harbor.
    s, t = m.wall(W, T), m.wall(T, B)
    ledge = [W, s.xy(-.3, 1.55), s.xy(s.length+.9, 1.55), t.xy(t.length, .35), B]
    m.prism(ledge, 14.38, 15.02, TRIM, bottom=True)


def base(m):
    # Two granite storeys, then a continuous clerestory below the soffit.
    s = clad(m, W, T, -1.2, Z0, STONE)
    t = clad(m, T, B, -1.2, Z0, STONE)
    for w, runs in ((s, [(12.9, .9, 20.6, 4.4), (15.2, 6.9, 17.6, 3)]),
                    (t, [(4.6, .9, 8.6, 4.4), (3.2, 6.9, 5.7, 3), (25, 1, 8, 4.1),
                         (26.8, 6.9, 14, 3), (37.5, 1, 5.5, 4.1)])):
        for x, z, width, h in runs:
            w.panel(x, z, width, h, SHOP, .05)
            n = round(width/1.9)
            for j in range(n):
                p = x+width*((j+.5)/n-.5)
                if j % 4 == 1:
                    w.panel(p, z+.1, width/n*.86, h*.68, ROOM, .1)
                if m.detail and j:
                    w.panel(x+width*(j/n-.5), z, .08, h, FRAME, .15)
        w.panel(w.length/2, 11.55, w.length, 2.8, SHOP, .05)
        if m.detail:
            n = round(w.length/1.75)
            for j in range(1, n):
                w.panel(w.length*j/n, 11.55, .08, 2.8, FRAME, .1)
    clad(m, R, W, 11.4, Z0, SHOP)


def dark_slab(m):
    w = clad(m, B, E, -1.2, RIM, DARK)
    rim(w, DARK)
    # Louvered service level, a punched floor, then ribbons facing the water.
    for j in range(5):
        x = 2.4+j*4.7
        w.panel(x, .3, 4.1, 5, FRAME, .05)
        w.panel(x, 7.1, 2, 2.9, PANE if j != 2 else ROOM, .05)
        if m.detail:
            for k in range(7):
                w.panel(x, .7+k*.66, 4, .13, "777d81", .1)
    n = 10
    for i in range(-1, FLOORS):
        z = Z0+i*H+.55
        w.panel(w.length/2, z, w.length-.2, 2.42, HARBOR, .05)
        for j in range(n):
            if lived(21, i, j):
                w.panel(w.length*(j+.5)/n, z+.06, w.length/n*.86, 2.3, ROOM, .1)
    if m.detail:
        for j in range(1, n):
            w.panel(w.length*j/n, Z0-H+.55, .09, FLOORS*H+1.9, FRAME, .15)
    w = clad(m, E, N, -1.2, RIM, DARK)
    rim(w, DARK)
    punched(m, w, 7, 22, [(4, 0, 2), (10, 0, 2), (15, 0, 2)], (0,), -3, 1.75, trim=FRAME)
    # The shaded return between the glass bay and the white wall.
    w = clad(m, J, R, 11.4, RIM, DARK)
    rim(w, DARK)
    punched(m, w, 2, 23, trim=FRAME)


def wing(m):
    ring = [N]+WING+[P]
    for k, (a, b) in enumerate(zip(ring, ring[1:])):
        tint = WHITE if 2 <= k <= 5 else DARK
        w = clad(m, a, b, -1.2, RIM, tint)
        if w.length > 5:
            rim(w, TRIM)
            street = k == 4
            n = 6 if street else 5
            punched(m, w, n, 30+k, [(2, 3, 6), (6, 0, 6), (11, 3, 6), (16, 0, 2)] if street else
                    [(5, 0, 3), (12, 2, 5)], (0,) if street else (4,), -1)
            for j in range(3):
                x = w.length*(j+.5)/3
                w.panel(x, .6, 4.1, 4.5, SHOP, .05)
                w.panel(x, 6.6, 4.1, 3.2, ROOM if j == 1 else SHOP, .05)
                if m.detail:
                    for t in (-.7, .7):
                        w.panel(x+t, .6, .09, 4.5, TRIM, .1)
                        w.panel(x+t, 6.6, .09, 3.2, TRIM, .1)
            if m.detail:
                for i in range(0, FLOORS):
                    w.panel(w.length/2, Z0+i*H+.12, w.length, .09, JOINT, .025)
    if m.detail:
        # Shallow balconies in the slot beside the bay.
        for i in range(FLOORS):
            m.box(-12.25, 20.1, Z0+i*H-.1, 1.5, 1, .2, FRAME, -.52)
            m.box(-12.6, 20.72, Z0+i*H+.1, 1.5, .06, .95, FRAME, 1.05, bottom=False)


def glass_bay(m):
    top = 73.9
    for a, b, n in ((P, Q, 4), (Q, J, 9)):
        clad(m, a, b, -1.2, 11.2, DARK)
        w = clad(m, a, b, 11.2, top, BAY)
        w.box(w.length/2, top-.12, w.length, .3, .3, SILVER, -.05)
        w.box(w.length/2, 11, w.length, .5, .45, SILVER, 0)
        for j in range(0, n+1):
            if m.detail or j in (0, n):
                w.box(w.length*j/n, 11.2, .13, .34, top-11.2, SILVER, .12, top=False)
        if m.detail:
            for i in range(FLOORS+1):
                w.panel(w.length/2, Z0+(i-1)*H+.6, w.length, .3, "71899a", .05)
                w.panel(w.length/2, Z0+(i-1)*H+1.35, w.length, .07, SILVER, .05)
    m.cap([P, Q, J], ROOF, MEMBRANE)
    for a, b in ((Q, P), (J, Q)):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF, w.length, top-ROOF, GEAR, .22)
    # White portal and its measured canopy, over the lobby doors.
    w = m.wall(P, Q)
    w.box(3.1, -1.2, 5.7, 1, 11.4, TRIM, .5)
    w.panel(3.1, .2, 3.9, 4.6, warm("6b7880"), 1.05)
    w.panel(3.1, 6.7, 3.9, 2.7, SHOP, 1.05)
    m.prism([(-16.52, 15.38), (-15.4, 14.8), (-13.36, 18.62), (-14.46, 19.22)], 5.9, 6.4,
            TRIM, bottom=True)
    if m.detail:
        for t in (-1.95, -.75, 0, .75, 1.95):
            w.panel(3.1+t, .2, .1, 4.6, TRIM, 1.1)
        m.light(*w.xy(3.1, 2.6), 4.6, 7, "ffd2a0")


def restaurant(m):
    m.cap(PODIUM, 11.5, "c9c2b6")
    for k, (a, b) in enumerate(edges(PODIUM)):
        if k in (2, 3):             # shared with the tower
            continue
        w = clad(m, a, b, -1.2, 12, TRIM)
        m.wall(b, a).panel(w.length/2, 11.5, w.length, .5, TRIM, .25)
        w.box(w.length/2, 11.95, w.length, .3, .1, TRIM, -.13)
        if w.length < 2.6 and k in (0, 1):
            continue
        n = max(1, round(w.length/2.35))
        side = .28 if w.length > 4 else .04
        width = (w.length-2*side)/n
        w.panel(w.length/2, .35, w.length-2*side, 4.4, SHOP, .05)
        w.panel(w.length/2, 7, w.length-2*side, 3.1, SHOP, .05)
        for j in range(n):
            x = side+width*(j+.5)
            if j % 3 != 1:
                w.panel(x, .5, width*.84, 3.7, ROOM, .1)
            elif k == 4:
                w.panel(x, 7.15, width*.84, 2.6, ROOM, .1)
            if m.detail and j:
                w.panel(side+width*j, .35, .1, 4.4, FRAME, .15)
                w.panel(side+width*j, 7, .1, 3.1, FRAME, .15)
        if m.detail:
            w.box(w.length/2, 12.9, w.length, .06, .07, SILVER, -.1)
            w.panel(w.length/2, 12, w.length, .9, glass("a9c6c9"), -.1)
    m.prism([(-28.94, -6.32), (-25.32, -8.22), (-25.48, -3.32), (-27, -2.5)], 4.85, 5.2,
            washed("eeece4"), bottom=True)
    # Pool deck: positions run along the tower wall, then out toward the street.
    w = m.wall(J, W)
    def at(s, out):
        return w.xy(w.length-s, out)
    pool = [at(5.8, 4), at(8.8, 10.8), at(14.4, 10.3), at(16.2, 4)]
    if sum(a*d-b*c for (a, b), (c, d) in edges(pool)) < 0:
        pool.reverse()
    m.prism(pool, 11.5, 11.75, TRIM)
    x, y = [sum(c)/4 for c in zip(*pool)]
    m.cap([(x+(a-x)*.93, y+(b-y)*.93) for a, b in pool], 11.82, water("58b9c6"))
    for s, out, a, d in ((19.4, 7, .9, 8), (24.6, 1.4, 6.5, 1.2), (28, 8, .9, 9)):
        m.box(*at(s, out), 11.5, a, d, .75, "746b60", w.angle, top="66794f")
    if m.detail:
        for j in range(7):
            m.box(*at(6.6+j*1.5, 2), 11.5, .7, 1.9, .38, "8a7c6b", w.angle)
        for j in range(4):
            p = at(21.6+(j % 2)*3.4, 5.4+(j//2)*4)
            m.box(*p, 11.5, 1.5, 1.5, .7, "88796a", w.angle)
        for s, out in ((19.4, 4.5), (19.4, 9.5), (28, 6)):
            m.tree(*at(s, out), 12.1, 3.1, "acer")
        m.light(*at(23, 7), 12.6, 7, "ffc68c")
        # Cafe awnings on the sidewalk side of the dining room.
        q = m.wall(Q, PODIUM[5])
        for j in range(4):
            q.box(6.6+j*3.1, 3, 2.5, 1.9, .14, "f1eee6", 1.25)


def roof(m):
    whole = [W, T, E, N]+WING+[P, J]
    m.cap(whole, ROOF, MEMBRANE)
    # Roof screen. The west corner is the high point in the survey.
    screen = [(-16, -18.8, 77.3), (-2.8, -39.2, 76.5), (17.1, -3.6, 75), (5.8, 1.6, 74.6),
              (-2, 5.9, 74.6)]
    # The slab beyond supplies the two missing sides.
    for (a, b, h), (c, d, k) in (screen[:2], screen[1:3], (screen[4], screen[0])):
        w = m.wall((a, b), (c, d))
        n, far = w.length, -.3
        m.quad(w.pt(0, ROOF), w.pt(n, ROOF), w.pt(n, k), w.pt(0, h), DARK)
        m.quad(w.pt(n, ROOF, far), w.pt(0, ROOF, far), w.pt(0, h, far), w.pt(n, k, far), GEAR)
        m.quad(w.pt(0, h), w.pt(n, k), w.pt(n, k, far), w.pt(0, h, far), DARK)
    # The north slab roof rises gently from its middle to the harbor side.
    low = [(-2, 5.9), (5.8, 1.6), (18.02, 21.88), (10.22, 26.18)]
    m.cap(low, 74.6, MEMBRANE)
    a, b, c, d = (5.8, 1.6, 74.6), (17.1, -3.6, 76.2), (28.8, 15.9, 76.2), (18.02, 21.88, 74.6)
    m.quad(a, b, c, d, MEMBRANE)
    for p, q in ((a, b), (b, c), (c, d), (d, (10.22, 26.18, 74.6)),
                 ((10.22, 26.18, 74.6), (-2, 5.9, 74.6))):
        m.quad((*p[:2], ROOF), (*q[:2], ROOF), q, p, DARK)
    # Measured plant: a raised tray, four cooling towers and three air units.
    m.prism([(-13.9, -17.32), (-5.66, -29.96), (-.26, -26.44), (-8.5, -13.78)], ROOF, 74.7, GEAR)
    for x, y in ((-3.01, -26.05), (-4.99, -23.1), (-7.03, -19.93), (-9.09, -17.06)):
        m.box(x, y, 74.7, 2.35, 2.85, 1.2, GEAR, .57, top=FAN, bottom=False)
        if m.detail:
            m.column(x, y, 75.9, .82, .28, SILVER, 10, cap=FAN)
    m.prism([(-9.04, -10.88), (-.68, -15.54), (1.02, -12.48), (-7.32, -7.82)], ROOF, 74.7, GEAR)
    m.prism([(-.68, -1.64), (9.16, -7), (10.84, -3.88), (1.02, 1.48)], ROOF, 76, GEAR)
    m.prism([(-.9, 22.38), (4.34, 19.22), (5.58, 21.3), (.36, 24.46)], ROOF, 74.9, GEAR)


def build(m):
    base(m)
    white_block(m)
    dark_slab(m)
    wing(m)
    glass_bay(m)
    restaurant(m)
    roof(m)
