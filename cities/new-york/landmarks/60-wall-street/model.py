"""Banded stone corners around glass bays, a colonnaded crown and copper hip."""
from math import cos, pi, sin
from art import (ashlar, circle, curtain, edges, glass, metal, rectangle,
                 standing_seam, warm)

PLACE = dict(name="60 Wall Street", at=[-74.0084606, 40.70625197], angle=-36.174,
             group="tower", order=126, detail=84, view=[2.35, 0, 118, 16.99, 55.0, -20],
             anchor=[2.35, 0, 218.8], replace=[[-4.22, -1.87, 9, 9]])

SITE = [(28.1, 28.1), (-47.5, 29.9), (-44.0, -29.9), (47.4, -29.9), (47.5, -5.1), (30.1, -6.1)]
LOW = [(28.1, 27.4), (-46.5, 28.4), (-43.5, -27.2), (39.5, -27.2), (39.5, -10), (47, -10),
       (47, -5.8), (30, -6.8)]

STONE = ashlar("d9cdbd")
BAND = "d9cdbd"
TRIM = "e4dacb"
ROOMS = curtain("5b707c")
VISION = curtain("557b91")
DARK = glass("344653")
VOID = "343c42"
MULLION = metal("7e8d93")
COPPER = standing_seam("6c807a")
SEAM = metal("879b91")

CX = 2.35          # centre of the surveyed upper roof
W, CUT = 25.8, 4.45  # shaft half width and corner notch
BAY, RECESS = 10., 1.5
FLOOR = 4.07  # matches the procedural room courses
GROUND, LOWER, SHOULDER = (FLOOR*n for n in (6, 11, 42))
HEAD, EAVE, WELL = 202.7, 207., 218.5


def turn(points, k):
    for _ in range(k):
        points = [(-y, x) for x, y in points]
    return [(x+CX, y) for x, y in points]


def cross(w, cut):
    return [p for k in range(4) for p in turn([(cut-w, -w), (w-cut, -w), (w-cut, cut-w)], k)]


def shaft(w, cut, bay, recess):
    """The notched plan with one recessed glass bay on every side."""
    side = [(-bay, -w), (-bay, recess-w), (bay, recess-w), (bay, -w), (w-cut, -w)]
    if cut:
        side += [(w-cut, cut-w), (w, cut-w)]
    return [p for k in range(4) for p in turn(side, k)]


def bands(w, z, floors, height=1.72, out=.12):
    """Continuous granite spandrels in front of the room windows."""
    for j in range(floors):
        w.panel(w.length/2, z+j*FLOOR, w.length+2*out, height, BAND, out)


def tower(m):
    # The notches begin above the lower shoulders in the survey.
    low, high = shaft(W, 0, BAY, RECESS), shaft(W, CUT, BAY, RECESS)
    for ring, z, top in ((low, GROUND, LOWER), (high, LOWER, SHOULDER)):
        m.prism(ring, z, top, ROOMS, STONE)
        for w in m.walls(ring):
            wide = abs(w.length-2*BAY) < .01
            floors = round((top-z)/FLOOR)
            if wide:
                w.panel(w.length/2, z, w.length, top-z, VISION, .05)
                if m.detail:
                    for j in range(1, floors):
                        w.panel(w.length/2, z+j*FLOOR, w.length, .24, MULLION, .13)
                continue
            if w.length < 5 and not (m.detail or ring is high and w.length > 2):
                continue
            bands(w, z, floors)
            if w.length > 5:
                w.box(w.length/2, top-.65, w.length, .5, .9, TRIM, .25)


def crown(m):
    """Eight storeys of paired octagonal bays under a deep, open cornice."""
    core = shaft(W-2.5, 3.8, BAY, -1.0)
    m.prism(core, SHOULDER, 198.9, DARK, VOID)
    for w in m.walls(core):
        if abs(w.length-2*BAY) > .01:
            continue
        w.panel(w.length/2, SHOULDER, w.length, 198.9-SHOULDER, VISION, .05)
        if m.detail:
            for j in range(1, 7):
                w.panel(w.length/2, SHOULDER+j*FLOOR, w.length, .24, MULLION, .13)
    m.prism(cross(W-4.5, 3.8), 198.9, 205.2, VOID, cap=False)
    for k in range(4):
        for u in (-18.55, -12.85, 12.85, 18.55):
            x, y = turn([(u, 2.62-W)], k)[0]
            ring = circle(x, y, 2.83, 8, pi/8)
            m.prism(ring, SHOULDER, HEAD, ROOMS, cap=False)
            for i, w in enumerate(m.walls(ring)):
                # Rear faces sit in the glazed core.
                nx, ny = w.sn, -w.cs
                ox, oy = [(0, -1), (1, 0), (0, 1), (-1, 0)][k]
                facing = nx*ox+ny*oy
                if facing < (-.1 if m.detail else .9):
                    continue
                bands(w, SHOULDER, 8, 1.72, .1)
    # A slim architrave, dark reveal and broad projecting stone cornice.
    m.prism(cross(W+.25, CUT), HEAD, 203.75, TRIM, VOID, bottom=True)
    m.prism(cross(W-.7, CUT), 203.75, 204.85, VOID, cap=False)
    m.prism(cross(W+.9, CUT), 204.85, EAVE, TRIM, TRIM, roof=cross(W+1.5, CUT), bottom=True)


def roof(m):
    base, rim = cross(W+.3, CUT), cross(12.75, 4.5)
    m.sides(base, EAVE+.04, rim, WELL, COPPER)
    # The cooling towers stand in an open cross-shaped well.
    inner, floor = cross(12.2, 4.4), 214.3
    m.sides(inner[::-1], floor, inner[::-1], WELL, "66716e")
    m.cap(inner, floor, "4b5555")
    for (a, b), (c, d) in zip(edges(rim), edges(inner)):
        m.quad((*a, WELL), (*b, WELL), (*d, WELL), (*c, WELL), SEAM)
    for k in range(4):
        x, y = turn([(0, -7.1)], k)[0]
        w, d = (5.4, 8.2) if k % 2 == 0 else (8.2, 5.4)
        m.box(x, y, floor, w, d, 3.1, "b9b9b0", bottom=False)
        if m.detail:
            for r in (5.1, 9.1):
                a, b = turn([(0, -r)], k)[0]
                m.column(a, b, floor+3.1, 1.75, .42, "d0d0c8", 14, cap="414b4e")
                m.column(a, b, floor+3.52, .45, .12, "b9b9b0", 8)

    def slope(k, u, h, out=.14):
        """A point u along one roof plane and h above its eave."""
        run = (W+.3-12.75)/(WELL-EAVE-.04)
        x, y = turn([(u, h*run-W-.3-out*.65)], k)[0]
        return x, y, EAVE+.04+h+out*.75

    # Later solar arrays cover the two sunnier slopes, clear of the hips.
    for k, low in ((0, 3.6), (1, .8)):
        high = 10.6
        def edge(h): return 20.6+(7.3-20.6)*h/(WELL-EAVE)
        m.quad(slope(k, -edge(low), low), slope(k, edge(low), low),
               slope(k, edge(high), high), slope(k, -edge(high), high), metal("414f60"))
        if m.detail:
            n = 9 if k else 7
            for j in range(1, n):
                h = low+(high-low)*j/n
                e = edge(h+.1)
                m.quad(slope(k, -e, h-.05, .2), slope(k, e, h-.05, .2),
                       slope(k, e, h+.05, .2), slope(k, -e, h+.05, .2), "8996a0")
    # Low arched plant louvres interrupt the Wall and Pine Street slopes.
    run = (W+.3-12.75)/(WELL-EAVE-.04)
    n = 10 if m.detail else 6
    for k in (0, 2):
        arc = [(-8.2*cos(pi*j/n), 2.75*sin(pi*j/n)) for j in range(n+1)]
        front = .55-W-.3
        def at(u, h, y): return (*turn([(u, y)], k)[0], EAVE+.06+h)
        for (u, h), (v, g) in zip(arc, arc[1:]):
            m.quad(at(u, 0, front), at(v, 0, front), at(v, g, front), at(u, h, front), "3c4849")
            m.quad(at(u, h, front-.3), at(v, g, front-.3),
                   at(v, g, g*run-W-.3+.2), at(u, h, h*run-W-.3+.2), COPPER)


def base(m):
    """Paired columns carry a latticed attic, split by the central glass."""
    m.prism(SITE, -3.4, 16.2, DARK, STONE)
    m.prism(LOW, 16.2, 28.9, ROOMS, "a9aba6")
    for w in m.walls(LOW):
        if w.length < 3:
            continue
        w.panel(w.length/2, 27.8, w.length+.32, 1.1, TRIM, .16)
        w.panel(w.length/2, 6*FLOOR, w.length+.24, 1.72, BAND, .12)
        if abs(w.sn) < .1 and w.length > 70:
            # The office glass continues down between the attic halves.
            s = (CX-w.a[0])*w.cs
            w.panel(s, 16.2, 2*BAY, 12.7, VISION, .22)
            if m.detail:
                for j in (5, 6):
                    w.panel(s, j*FLOOR, 2*BAY, .24, MULLION, .3)
    for i, w in enumerate(m.walls(SITE)):
        street = i in (0, 2)
        if not street:
            w.panel(w.length/2, -3.4, w.length, 19.6, STONE, .05)
            continue
        # The entrance bay lines up with the recessed tower glass.
        centre = (w.a[0]-CX) if i == 0 else (CX-w.a[0])
        runs = [(0, centre-BAY), (centre+BAY, w.length)]
        w.panel(centre, .3, 2*BAY-1.7, 12.5, DARK, .08)
        # A tall mullioned lobby with a few warm rooms, not a glowing wall.
        pane, storey = (2*BAY-1.7)/9, 12.5/3
        for j, k in ((0, 0), (2, 1), (3, 0), (4, 2), (5, 0), (6, 1), (8, 0)):
            w.panel(centre+(j-4)*pane, .5+k*storey, pane-.35, storey-.45,
                    warm("6a5a48"), .13)
        if m.detail:
            for j in range(10):
                w.panel(centre+(j-4.5)*pane, .3, .18, 12.5, MULLION, .2)
            for k, height in ((1, .8), (2, .2)):
                w.panel(centre, .3+k*storey, 2*BAY-1.7, height, MULLION, .24)
        for a, b in runs:
            w.panel((a+b)/2, .3, b-a-.6, 12.5, DARK, .08)
        w.box(w.length/2, 13.5, w.length, 1.3, 2.7, STONE, .15, top=TRIM)
        w.box(w.length/2, 15.55, w.length+.5, 1.7, .65, TRIM, .3)
        for a, b in runs:
            n = max(1, round((b-a)/8))
            for j in range(n+1):
                s = a+1.5+(b-a-3)*j/n
                for q in ((-.92, .92) if m.detail else (0,)):
                    x, y = w.xy(s+q, .35)
                    if m.detail:
                        w.box(s+q, -1.5, 1.72, 1.72, 2.8, TRIM, .35)
                        m.column(x, y, 1.3, .68, 11.2, STONE, 8, .6, False, pi/8)
                        m.column(x, y, 12.4, .62, 1.12, TRIM, 8, .9, False, pi/8)
                    else:
                        w.box(s, -1.5, 3.1, 1.2, 15, STONE, .3)
                        break
            # Attic wall with deep, blank lattice openings.
            c, length = (a+b)/2, b-a
            w.box(c, 16.2, length, 2.4, 6.7, STONE, -1.3)
            w.box(c, 22.7, length+.5, 3, 1.4, TRIM, -1.0)
            count = max(2, round((length-2)/3.1))
            step = (length-2)/count
            for j in range(count):
                s = a+1+step*(j+.5)
                w.panel(s, 17.2, step*.52, 4.7, "4c5150", .0)
                if m.detail:
                    w.panel(s, 17.2, step*.40, 3.7, "9c9b91", .05)
                    for q in range(1, 4):
                        w.panel(s, 17.2+q*.92, step*.40, .13, "4c5150", .08)
                        w.panel(s+(q-2)*step*.1, 17.2, .1, 3.7, "4c5150", .09)
                    w.box(s+step*.5, 16.9, step*.4, .5, 5.2, STONE, .2)


def block(m, ring, z, top):
    """A lower office shoulder with the same granite and window courses."""
    m.prism(ring, z, top, ROOMS, "b3b2aa")
    for w in m.walls(ring):
        for j in range(7, 11):
            a, b = max(z, j*FLOOR), min(top-.8, j*FLOOR+1.72)
            if b-a > .1:
                w.panel(w.length/2, a, w.length+.2, b-a, BAND, .1)
        w.panel(w.length/2, top-.8, w.length+.3, .8, TRIM, .15)


def build(m):
    base(m)
    # Surveyed shoulders on the west and east sides of the shaft.
    block(m, [(-35.5, -26.9), (-23.3, -26.9), (-23.3, 10.5), (-35.5, 10.5)], 28.9, 37.4)
    block(m, [(28, -27), (39.5, -27), (39.5, -10), (28, -10)], 28.9, 37.2)
    block(m, [(-29.2, -21.9), (-23.3, -21.9), (-23.3, -9.9), (-29.2, -9.9)], 37.4, 44.8)
    block(m, [(28, -22.3), (33.9, -22.3), (33.9, -10), (28, -10)], 37.2, 44.8)
    m.box(-38.0, 11.2-3.8, 28.9, 8, 22, 17.8, STONE, top="aaa9a2", bottom=False)
    tower(m)
    crown(m)
    roof(m)
