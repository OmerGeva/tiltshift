"""Golden Mile Tower, 6001 Beach Road, Singapore.

Local frame: Beach Road on the negative Y side, the cinema on +X, the office
slab over the car park on -X. All sign panels are left blank.
"""
from math import cos, pi, sin
from art import glass, metal, warm


PLACE = dict(name="Golden Mile Tower", at=[103.8642404, 1.3019974],
             group="attraction", angle=215.8, view=[4, -6, 32, 17.75, 58, 92],
             detail=54,
             replace=[[(-49.6, -25.3), (1.6, -25.3), (1.6, -47.2), (61.8, -47.2), (61.8, -24.5),
                       (72.8, -24.5), (72.8, 21.2), (-49.6, 21.2)]],
             lot=dict(surface="plaza",
                      ground=[(-50.6, -26.3), (.6, -26.3), (.6, -50), (62.6, -50), (62.6, -25.5),
                              (73.6, -25.5), (73.6, 22), (-50.6, 22)]))

SAND = "b5a28a"      # sunlit textured render of the street volumes
TAUPE = "8d7b6b"     # auditorium
STONE = "a39382"     # podium
SLAB = "a8998a"
YELLOW = "e5b23c"
ROOF = "938d84"
DECK = "827d76"
SHADE = "37332f"
FRAME = "d9d5ca"
PANE = glass("2f3b43")
BLUE = glass("4a5f6c")
ROOM = warm("8f8064")
STEEL = metal("c3c5c2")


def rounded(w, s, e, n, r, k=3):
    """Counterclockwise rectangle with round corners of k segments."""
    out = []
    for cx, cy, a in ((e-r, s+r, -pi/2), (e-r, n-r, 0), (w+r, n-r, pi/2), (w+r, s+r, pi)):
        out += [(cx+r*cos(a+pi/2*i/k), cy+r*sin(a+pi/2*i/k)) for i in range(k+1)]
    return out


def volume(m, w, s, e, n, z, top, tint, r=1.6, soft=.8, cap=ROOF, under=False):
    """Concrete box with the softened edges that give the building its character."""
    k = 3 if m.detail else 1
    ring = rounded(w, s, e, n, r, k)
    inner = rounded(w+soft, s+soft, e-soft, n-soft, max(r-soft*.6, .3), k)
    low = z
    if under:
        low = z+soft
        m.prism(inner, z, low, tint, cap=False, roof=ring, bottom=True)
    if not m.detail and soft <= .8:
        m.prism(ring, low, top, tint, cap=cap)
        return
    m.prism(ring, low, top-soft, tint, cap=False)
    m.prism(ring, top-soft, top, tint, cap=cap, roof=inner)


def tray(m, w, s, e, n, z, floor, top, tint, r=1.2, t=.45, roof=DECK):
    """Outer wall, parapet rim and a lower roof deck."""
    k = 3 if m.detail else 1
    a, b = rounded(w, s, e, n, r, k), rounded(w+t, s+t, e-t, n-t, max(r-t, .2), k)
    m.prism(a, z, top, tint, cap=False)
    for i in range(len(a)):
        j = (i+1) % len(a)
        m.quad((*a[i], top), (*a[j], top), (*b[j], top), (*b[i], top), tint)
        m.quad((*b[j], floor), (*b[i], floor), (*b[i], top), (*b[j], top), tint)
    m.cap(b, floor, roof)


def capsule(face, s, z, w, h, tint, out=.05, n=4):
    """A stadium-shaped opening, the building's recurring window."""
    r = w/2
    pts = [face.pt(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n), out) for i in range(n+1)]
    pts += [face.pt(s-r*cos(pi*i/n), z+r-r*sin(pi*i/n), out) for i in range(n+1)]
    for i in range(1, len(pts)-1):
        face.model.tri(pts[0], pts[i], pts[i+1], tint)


def window(face, s, z, w, h, on=False, cross=True):
    m = face.model
    if not m.detail:
        if on:
            face.panel(s, z+.2, w*.86, h-.4, ROOM, .09)
        elif w > .9:
            face.panel(s, z+.15, w*.9, h-.3, PANE, .07)
        return
    capsule(face, s, z, w, h, ROOM if on else PANE, .06)
    if cross:
        face.panel(s, z+.1, .09, h-.2, FRAME, .1)
        face.panel(s, z+h*.62, w-.06, .09, FRAME, .1)


def street(m, w, e, y):
    return m.wall((w, y), (e, y))


def east(m, x, s, n):
    return m.wall((x, s), (x, n))


def back(m, w, e, y):
    return m.wall((e, y), (w, y))


def arcade(m, face, first, step, count, z, h, lattice=()):
    """Tall capsule bays with the car decks behind them."""
    for i in range(count):
        s = first+i*step
        w = step*.76
        if m.detail:
            capsule(face, s, z, w, h, SHADE, .05, 5)
        else:
            face.panel(s, z+.6, w, h-1.2, SHADE, .06)
        if i in lattice:
            face.panel(s, z+h*.28, w-.02, h*.42, "786c5f", .1)
            if m.detail:
                for j in range(5):
                    face.panel(s, z+h*.31+j*h*.078, w*.82, .22, SHADE, .14)
        else:
            for t in (.29, .61) if m.detail else ():
                face.panel(s, z+h*t, w-.02, .85, "85786b", .1)
        if (i*5+count) % 7 in (1, 4):
            face.panel(s+.2, z+h*.47, w*.42, .32, ROOM, .13)


def podium(m):
    tray(m, -49.5, -25, 19.6, 21, 0, 21.4, 23, STONE)
    tray(m, 19.6, 7.2, 68.2, 21, 0, 20.4, 21.7, STONE)
    front = street(m, -49.5, 19.6, -25)
    arcade(m, front, 14.2, 3.9, 9, 8.4, 11.8)
    rear = back(m, -49.5, 68.2, 21)
    arcade(m, rear, 5.8, 4.9, 22, 8.2, 10.4, (1, 3, 4, 8, 11, 12, 17))
    side = m.wall((-49.5, 21), (-49.5, -25))
    arcade(m, side, 7, 5.2, 7, 8.2, 10.4, (0, 3, 4))
    # Shops and service bays at street level.
    for face, n in ((front, 11), (rear, 19), (side, 7)):
        w = face.length/n
        if not m.detail:
            face.panel(face.length/2, .5, face.length-2, 3.4, PANE, .06)
        for i in range(n):
            if i % 6 == 4:
                continue
            on = (i*7+n) % 9 in (2, 5)
            if m.detail:
                face.panel((i+.5)*w, .5, w*.78, 3.4, PANE, .06)
            if on:
                face.panel((i+.4)*w, 1.1, w*.3, 2, ROOM, .1)
            if m.detail:
                face.box((i+.5)*w, 4.15, w*.86, .7, .22, STONE, .3)
    if m.detail:
        for x, y, w, d, h in ((-44, -17, 5, 4, 2.4), (-30, -18, 3, 3, 1.7), (31, 15, 7, 3.4, 2),
                              (47, 14.5, 4, 3.6, 1.6), (-20, 15, 6, 3, 1.8)):
            m.box(x, y, 20.4 if x > 19 else 21.4, w, d, h, "aaa79f")
        for x in range(-42, 14, 7):
            m.box(x, -21.5, 21.4, 1.8, 4.2, 1.25, ("d8d8d2", "66727c", "9b4d43", "b8bcbc")[x % 4])


def office(m):
    """Sixteen banded floors between two taller service cores."""
    w, s, e, n = -31, -12, 7, 8
    base, step, floors = 26, 3.28, 16
    top = base+step*floors
    k = 3 if m.detail else 1
    skin = rounded(w, s, e, n, 2.6, k)
    pane = rounded(w+.55, s+.55, e-.55, n-.55, 2.1, k)
    m.prism(rounded(w+3, s+3, e-3, n-3, 1, 1), 21.4, base, SHADE, cap=False)
    for x in (-28, .5) if not m.detail else (-28, -20.4, -12.8, -5.2, 2.4):
        for y in (s+1.5, n-1.5):
            m.box(x, y, 21.4, 1, 1, base-21.4, SLAB, top=False, bottom=False)
    m.cap(skin[::-1], base, SLAB)
    m.prism(pane, base, top, PANE, cap=False)
    for f in range(floors):
        z = base+f*step
        m.prism(skin, z, z+1.86, SLAB, cap=SLAB)
        if m.detail and f:
            m.cap(skin[::-1], z, SLAB)
        for j, face in enumerate((street(m, w+2.6, e-2.6, s+.55), back(m, w+2.6, e-2.6, n-.55))):
            bays = 12
            q = face.length/bays
            for i in range(bays):
                if (i*7+f*11+j*5+i*f) % 17 < 3:
                    face.panel((i+.5)*q, z+1.92, q*.8, 1.26, ROOM, .06)
                if m.detail:
                    face.panel(i*q, z+1.86, .13, 1.42, FRAME, .1)
                    if (i*5+f*3+j) % 13 == 0:
                        face.box((i+.5)*q, z+1.9, .8, .7, .6, "d3d0c6", .7)
    # Screen wall with its row of open capsules.
    tray(m, w, s, e, n, top, top+.7, top+3.6, SLAB, 2.6, .4, ROOF)
    for face in (street(m, w, e, s), back(m, w, e, n)):
        for i in range(8):
            q = 5.2+i*(face.length-10.4)/7
            if m.detail:
                capsule(face, q, top+1, 1.15, 1.9, glass("8599a4"), .05)
            else:
                face.panel(q, top+1.1, 1.05, 1.7, glass("8599a4"), .07)
    m.box(-12, -2, top+.7, 13, 8, 2.2, "a8a49b")
    if m.detail:
        for x in (-25, -21, 1):
            m.box(x, 0, top+.7, 2.4, 3.2, 1.7, STEEL)
    # Recessed glazed links.
    for a, b in ((e-.4, e+3.2), (w-3.2, w+.4)):
        x = (a+b)/2
        m.box(x, -1.5, 21.4, b-a, 12.4, top-20.6, BLUE, top=ROOF, bottom=False)
        for f in range(floors+1):
            z = base+f*step
            if m.detail:
                m.box(x, -1.5, z-.3, b-a-.02, 12.75, .72, SLAB, bottom=True)
        for j, face in enumerate((street(m, a+.4, b, -7.7), back(m, a, b, 4.7))):
            for f in range(floors):
                if (f*5+j*3+int(b)) % 9 == 0:
                    face.panel(face.length/2, base+f*step+.6, 1.9, 1.9, ROOM, .09)
                if m.detail:
                    face.panel(face.length/2, base+f*step+.42, .12, 2.5, FRAME, .11)
    for a, b in ((e+3.2, e+9.2), (w-9.2, w-3.2)):
        volume(m, a, -8.8, b, 5.4, 21.4, top+8.4, YELLOW, 1, .5, YELLOW)
        for j, face in enumerate((street(m, a, b, -8.8), back(m, a, b, 5.4))):
            for f in range(floors+1):
                z = base+f*step+.8
                on = (f*7+j*3+int(b)) % 11 == 0
                if m.detail:
                    for q in (2.35, 3.65):
                        capsule(face, q, z, .62, 1.4, ROOM if on else PANE, .06, 3)
                else:
                    face.panel(3, z+.1, 1.7, 1.15, ROOM if on else PANE, .08)
            if m.detail:
                for q in (1.1, 2.05, 3, 3.95, 4.9):
                    capsule(face, q, top+4.5, .6, 1.4, PANE, .06, 3)
        m.wire(((a+b)/2, 2, top+8.4), ((a+b)/2, 2, top+12.6), .07, STEEL)
    # Blank name panel on the outer face of the cinema-side core.
    face = east(m, e+9.2, -8.8, 5.4)
    face.panel(7.1, top+1.5, 7.6, 4.4, "d3a032", .06)


def auditorium(m):
    w, s, e, n = 20, -39, 57, -4.6
    def height(y, d=0):
        return 37.4-(y-s)*.225-d
    k = 4 if m.detail else 1
    r = 2.8
    ring = rounded(w, s, e, n+4, r, k)
    ring = [(x, min(y, n)) for x, y in ring]
    inset = [(x+(1 if x < 38 else -1)*.75*min(1, abs(x-38.5)/18.5), max(y, s+.8) if y < s+2 else y)
             for x, y in rounded(w, s+.35, e, n+4, r, k)]
    inset = [(x, min(y, n)) for x, y in inset]
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        a, b, c, d = ring[i], ring[j], inset[j], inset[i]
        if a == b:
            continue
        m.quad((*a, 0), (*b, 0), (*b, height(b[1], 1)), (*a, height(a[1], 1)), TAUPE)
        m.quad((*a, height(a[1], 1)), (*b, height(b[1], 1)), (*c, height(c[1])), (*d, height(d[1])), TAUPE)
        mid = (38.5, -20)
        m.tri((*d, height(d[1])), (*c, height(c[1])), (*mid, height(mid[1])), ROOF)
    volume(m, 19.8, -5, 57.2, 7.8, 0, 34.8, TAUPE, 1.2, .8)
    face = east(m, 57.2, -5, 7.8)
    face.panel(3.4, 23.6, 1.5, 2.3, "6d5f53", .06)
    face.panel(3.4, 27, 1.5, 2.3, "6d5f53", .06)
    if m.detail:
        # Fine construction joints.
        side = east(m, 57, s+3, n)
        for q in range(4, 31, 4):
            side.panel(q, .2, .07, height(s+3+q, 1.4)-.2, "7a6a5c", .035)
        side.panel(15.5, 18.6, 31, .07, "7a6a5c", .035)
    for x, y in ((29, 1), (38, 2.2), (48, 1)):
        m.box(x, y, 34.8, 3.4, 2.6, 1.5, "aaa69e", bottom=False)


def studio(m):
    """Stacked volumes above the car park entry."""
    volume(m, 2, -41, 22, -24.5, 15, 27.2, SAND, 2.3, 1.1, under=True)
    m.box(12, -31.2, 12.3, 15.2, 13.8, 2.9, PANE, top=False, bottom=False)
    volume(m, 4.5, -39.4, 20.4, -24.6, 6.3, 12.5, SAND, 1.8, .8, under=True)
    a, b = street(m, 2, 22, -41), street(m, 4.5, 20.4, -39.4)
    for i in range(7):
        window(a, 3.2+i*2.27, 17.1, 1.12, 3.1, i in (1, 4))
    for i in range(5):
        window(b, 2.35+i*2.8, 8, 1.4, 3.1, i == 3)
    c, d = m.wall((2, -24.5), (2, -41)), m.wall((4.5, -24.6), (4.5, -39.4))
    for i in range(4):
        window(c, 5.4+i*2.3, 17.1, 1.12, 3.1, i == 2)
        window(d, 4.2+i*2.7, 8, 1.3, 3.1, i == 0)
    a.panel(12.1, 22.4, 10.2, 2.7, "a08d76", .06)
    for x in (6.3, 18.6):
        m.column(x, -37, 0, .75, 6.6, SAND, 10 if m.detail else 5, cap=False)
        m.column(x, -38.3, 12.2, .7, 3.2, SAND, 8 if m.detail else 4, cap=False)
    ribbon = street(m, 4.4, 19.6, -38.1)
    for i in range(6):
        q = (i+.5)*ribbon.length/6
        if i in (1, 4):
            ribbon.panel(q, 12.9, 2, 1.7, ROOM, .05)
        if m.detail:
            ribbon.panel(i*ribbon.length/6, 12.5, .13, 2.5, FRAME, .08)
    # Glazed joint and riser beside the stair drum.
    m.box(22.6, -31.4, 4.2, 4.2, 12.8, 20.4, BLUE, top=ROOF)
    if m.detail:
        link = street(m, 20.5, 24.7, -37.8)
        for z in (5, 9, 13, 17, 21):
            link.box(2.1, z, 4.1, .5, .8, SAND, .1)
        m.box(23.2, -38.5, 2.5, .7, .7, 23.5, "cbc4b7")
        for x, y in ((5, -29), (9, -27.5), (19, -29)):
            m.box(x, y, 27.2, .5, .4, 2.3, FRAME)
            m.wire((x+1, y, 27.2), (x+1, y, 31), .06, STEEL)
        m.box(13, -31, 27.2, 4, 3, 1.5, "b9b4aa")
    entry = street(m, 2, 20, -25)
    entry.panel(9, .4, 13, 4.7, SHADE, .1)
    for q in (4, 9.6, 14):
        entry.panel(q, .7, 1.8, 2.8, ROOM, .16)


def drum(m):
    """Round public stair on the forecourt."""
    x, y, r, n = 27.8, -42, 4.8, 24 if m.detail else 9
    m.column(x, y, 0, r, 33.6, SAND, n, cap=False)
    m.column(x, y, 33.6, r, .8, SAND, n, upper=r-.8, cap=ROOF)
    face = street(m, x-1.1, x+1.1, y-r+.03)
    for i in range(7):
        window(face, 1.1, 4.8+i*4.05, 1.45, 2.25, i in (1, 4, 5))


def foyer(m):
    """Raised cinema front with a dark balcony and a curved glass bay."""
    w, e, s = 33.4, 56.4, -47
    volume(m, w, s, e, -38, 8.8, 26.2, SAND, 2.1, 1, under=True)
    f = street(m, w, e, s)
    f.panel(13.1, 11, 16.8, 10.8, SHADE, .06)
    f.panel(12.6, 22.7, 17.6, 2.2, "a08d76", .06)
    # The bay curves out at its head in three flat steps.
    q0, q1 = 4.75, 21.45
    profile = ((11, .9), (16.2, .9), (17.6, .65), (18.4, .1))
    for (z0, o0), (z1, o1) in zip(profile, profile[1:]):
        m.quad(f.pt(q0, z0, o0), f.pt(q1, z0, o0), f.pt(q1, z1, o1), f.pt(q0, z1, o1), BLUE)
    m.quad(f.pt(q0, 11, .06), f.pt(q1, 11, .06), f.pt(q1, 11, .9), f.pt(q0, 11, .9), SAND)
    for q, flip in ((q0, 1), (q1, 0)):
        ring = [f.pt(q, z, o) for z, o in profile]+[f.pt(q, 18.4, .05), f.pt(q, 11, .05)]
        ring = ring if flip == 0 else ring[::-1]
        for i in range(1, 5):
            m.tri(ring[0], ring[i], ring[i+1], BLUE)
    for i in range(8):
        q = q0+(i+.5)*(q1-q0)/8
        if i in (1, 2, 5):
            f.panel(q, 13.7, 1.75, 2.1, ROOM, .95)
        if i in (3, 6):
            f.panel(q, 19, 1.7, 1.9, ROOM, .1)
    if m.detail:
        for i in range(9):
            q = q0+i*(q1-q0)/8
            f.panel(q, 11, .1, 5.2, FRAME, .97)
        for z in (12.2, 13.6, 15.9):
            f.panel((q0+q1)/2, z, q1-q0, .09, FRAME, .98)
        f.panel(13.1, 18.55, 16.7, .1, STEEL, .5)
        for x in (36, 41, 46, 51.5):
            m.box(x, -44.6, 26.2, .45, .35, 2.2, FRAME)
    for x in (36, 41, 46, 51.5):
        m.wire((x+1.4, -44.6, 26.2), (x+1.4, -44.6, 30.2), .06, STEEL)
    m.box(47, -41.5, 26.2, 9, 4, 1.8, "a9a198")
    for x in (36.4, 42.6, 48.8, 54.4):
        m.column(x, -45, 0, .72, 9.2, SAND, 10 if m.detail else 5, cap=False)
    # Entry under the raised front.
    d = street(m, 33, 56, -39)
    d.panel(11, 1.5, 20, 6, PANE, .08)
    for i in (0, 2, 3, 6):
        d.panel(2.4+i*2.85, 1.8, 2.1, 2.9, ROOM, .13)
    for i in range(6 if m.detail else 1):
        rise = .25 if m.detail else 1.5
        m.box(42.5, -42.8+i*.2, i*.25, 18, 7.4-i*.4, rise, "ab9c87", bottom=False)
    # Low display wall, left blank.
    volume(m, 52.4, -49.2, 60.4, -44, 0, 6.6, SAND, .7, .4)
    street(m, 52.4, 60.4, -49.2).panel(4, 1.7, 5.7, 3.3, SHADE, .06)


def side_volumes(m):
    """Escape stairs and plant rooms on the exposed cinema flank."""
    volume(m, 56.2, -43.4, 61.4, -35.4, 0, 25.4, SAND, 1.2, .8)
    f = east(m, 61.4, -43.4, -35.4)
    for i in range(5):
        window(f, 2.2, 4.2+i*4.2, .85, 1.8, i == 2, False)
    # Raised box on slim columns.
    volume(m, 56.5, -24, 67, -9.4, 8.6, 25.4, SAND, 1.5, 1, under=True)
    for x, y in ((65.2, -22), (65.2, -11.4)):
        m.column(x, y, 0, .55, 9.2, SAND, 8 if m.detail else 4, cap=False)
    f = east(m, 67, -24, -9.4)
    for i in range(4):
        window(f, 1.7, 11+i*3.6, .85, 1.8, i == 1, False)
        window(f, 8, 11+i*3.6, .85, 1.8, i == 3, False)
    m.box(58.6, -6.6, 8.8, 3.2, 6, 5, STONE)
    if m.detail:
        f = east(m, 60.2, -9.4, -3.6)
        for i in range(5):
            capsule(f, .7+i*1.08, 11, .62, 1.3, PANE, .05, 3)
    # Small balcony block with two arches.
    volume(m, 56.6, -4, 66.4, 6.6, 8.8, 19.4, SAND, 1.6, .8, under=True)
    f = east(m, 66.4, -4, 6.6)
    for q in (3.3, 6.7):
        if m.detail:
            f.arch(q, 13.3, 2.4, 3.6, SHADE, .06, 8)
            f.panel(q, 13.3, 2.4, .95, "9b4f3c", .1)
            for i in range(4):
                f.panel(q, 11.2+i*.45, 2.1, .2, "7d6e5f", .06)
        else:
            f.panel(q, 13.3, 2.2, 3.3, SHADE, .06)
    # The largest stair stands forward beside the podium.
    volume(m, 56.8, 6, 72.6, 15.4, 0, 24.8, SAND, 1.6, .9)
    f = east(m, 72.6, 6, 15.4)
    for i in range(5):
        window(f, 2.3, 4.2+i*4, .85, 1.8, i == 4, False)
        window(f, 7.1, 4.2+i*4, .85, 1.8, i == 1, False)
    f = street(m, 66.4, 72.6, 6)
    f.panel(3, .3, 2, 2.5, SHADE, .06)
    base = east(m, 57, -34, -25)
    base.panel(4.5, .2, 2.2, 2.6, "5d5148", .07)


def build(m):
    podium(m)
    office(m)
    auditorium(m)
    studio(m)
    drum(m)
    foyer(m)
    side_volumes(m)
    m.light(43, -45, 6.5, 12, "ffc98d")
    m.light(12, -34, 5, 9, "ffd4a0")
    m.light(63, -16, 7, 7, "ffd09a")
