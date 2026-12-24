"""EverBank Stadium · Jacksonville, Florida.

The surveyed 2018 stadium, before the 2025-28 rebuild. +Y follows the field
toward the north video board. Heights below are above the plaza (1.7 m NAVD88)
and lift() moves them to the map's ground at the field.
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin
from art import (
    along, clear_glass, display, glass, lit, metal, rectangle, seats, standing_seam,
    turf, water, window,
)

PLACE = dict(name='EverBank Stadium', at=[-81.637344, 30.323909], angle=-15.46,
             group='attraction', view=[0, 0, 14, 17.2, 50, 28], detail=190,
             anchor=[0, 0, 44], replace=[])

PLAZA = .4          # plaza above the ground at the placement point
FIELD = -.25
CONCRETE, PALE, SHADE = "c3beb3", "dcd8cd", "6b6f70"
STEEL = metal("e4e8e8")
NAVY, TEAL = "1d2b35", "14808f"
BLUE, CLUB = seats("2b90a3"), seats("aaa59b")

# Radii in metres by angle, measured from the lidar in each quarter.
FRONT = [(0, 40), (10, 41), (20, 42), (30, 45), (40, 50), (50, 55.5), (60, 62), (70, 63), (80, 61), (90, 60.5)]
FRONT_S = FRONT[:6]+[(60, 62), (70, 65), (80, 66.5), (90, 66.5)]
TOP = [(0, 91.5), (10, 93), (20, 95.5), (30, 99.5), (40, 105.5), (48, 112), (55, 106.5), (62, 106), (70, 105.5), (80, 103), (90, 103)]
TOP_S = TOP[:6]+[(55, 104.5), (62, 102), (70, 100), (80, 97.5), (90, 97)]
AISLE = [(0, 67.5), (10, 69), (20, 70.5), (30, 75), (40, 80), (50, 85.5), (60, 91), (70, 91), (80, 88.5), (90, 88.5)]
AISLE_S = AISLE[:6]+[(60, 88.5), (70, 89), (80, 88), (90, 88)]
RIM = [(0, 122), (10, 122.6), (20, 125.3), (30, 129), (40, 134.6), (48, 138.5)]
NORTH = [(48, 136), (55, 132.5), (62, 130.3), (70, 131.4), (80, 125.4), (90, 123.5)]


def radius(table, a):
    a = abs((a+180) % 360-180)
    a = min(a, 180-a)
    for (p, r), (q, s) in zip(table, table[1:]):
        if a <= q+1e-6:
            return r+(s-r)*(a-p)/(q-p)
    return table[-1][1]


def at(r, a, z=None):
    x, y = r*cos(radians(a)), r*sin(radians(a))
    return (x, y) if z is None else (x, y, z)


def strip(m, inner, outer, tint, up=True):
    """Faces between two rows of points that run counterclockwise."""
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad(*((b, a, c, d) if up else (a, b, d, c)), tint)


def lift(m, h):
    def up(p):
        return (*p[:2], p[2]+h)
    m.faces[:] = [(up(a), up(b), up(c), paint) for a, b, c, paint in m.faces]
    m.wires[:] = [(up(a), up(b), r, paint) for a, b, r, paint in m.wires]
    m.lights[:] = [(x, y, z+h, *rest) for x, y, z, *rest in m.lights]


def fan(m, half):
    """Bay angles. Close up, each bay is split in two."""
    base = [-a for a in half[:0:-1]]+half
    if not m.detail:
        return base
    return [v for a, b in zip(base, base[1:]) for v in (a, (a+b)/2)]+base[-1:]


def lattice(m, a, b, width, across, bays, r=.2):
    """A flat braced leg. Its two chords stay in the overview."""
    dx, dy = across
    def rail(s, t):
        x, y, z = along(a, b, t)
        w = s*width/2
        return x+dx*w, y+dy*w, z
    for s in (-1, 1):
        m.beam(rail(s, 0), rail(s, 1), r, STEEL, 3)
    bays = bays if m.detail else 2
    for i in range(bays):
        s = 1 if i % 2 else -1
        m.wire(rail(s, i/bays), rail(-s, (i+1)/bays), .13, STEEL)


def lamps(m, x, y, z, w, axis, inward, radius=30):
    """A white rack of floodlights with its bright side toward the field."""
    m.box(x, y, z, w, .9, 2.6, STEEL, axis)
    ix, iy = sin(axis), -cos(axis)
    if ix*inward[0]+iy*inward[1] < 0:
        ix, iy = -ix, -iy
    cx, cy = x+ix*.52, y+iy*.52
    # Along the face, seen from the field, left to right.
    lx, ly = iy, -ix
    rows, cols = (2, 8) if m.detail else (1, 1)
    for j in range(rows):
        for i in range(cols):
            def p(u, v):
                s = -(w/2-.25)+(w-.5)*(i+.5+u*(.36 if cols > 1 else .5))/cols
                h = z+.2+2.2*(j+.5+v*(.36 if rows > 1 else .5))/rows
                return cx-lx*s, cy-ly*s, h
            m.quad(p(-1, -1), p(1, -1), p(1, 1), p(-1, 1), lit("fff6df"))
    m.light(x+ix*3, y+iy*3, z+1.3, radius, "fff3d6")


def field(m):
    ring = [at(radius(FRONT if a <= 180 else FRONT_S, a)+.4, a) for a in range(0, 360, 10)]
    m.cap(ring, FIELD, turf("4c8a41"))
    white = "f5f3e6"
    for j in range(0, 10, 2):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), FIELD+.05, turf("5a9a4b"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), FIELD+.05, turf("26373a"))
        m.cap(rectangle(s*25.3, 0, 1.8, 113.3), FIELD+.1, white)
        m.cap(rectangle(0, s*55.75, 48.8, 1.8), FIELD+.1, white)
        gold = "f0c944"
        m.wire((0, s*56.6, FIELD), (0, s*54.86, 2.8), .16, gold)
        m.wire((-2.82, s*54.86, 2.8), (2.82, s*54.86, 2.8), .14, gold)
        for k in (-1, 1):
            m.wire((k*2.82, s*54.86, 2.8), (k*2.82, s*54.86, 13.4), .13, gold)
    for j in range(-10, 11):
        if m.detail or j % 5 == 0:
            m.cap(rectangle(0, j*4.572, 48.77, .3), FIELD+.1, white)


def bowl(m, angles, front, aisle, top, height, club=False):
    """The continuous lower bowl. Club blocks step around two flat patios."""
    def row(f, z):
        return [at(f(a), a, z(a) if callable(z) else z) for a in angles]
    near = lambda a: radius(front, a)
    far = lambda a: radius(top, a)
    low = row(near, .8)
    strip(m, row(near, FIELD), low, PALE, False)
    if club:
        def part(t):
            return lambda a: near(a)+(far(a)-near(a))*t
        steps = [(0, .8), (.33, 4.7), (.335, 4.1), (.42, 4.1), (.425, 6.6),
                 (.765, 13), (.77, 12.2), (.86, 12.2), (.865, 14.6), (1, 17.5)]
        rows = [row(part(t), z) for t, z in steps]
        for i, (a, b) in enumerate(zip(rows, rows[1:])):
            strip(m, a, b, CLUB if i in (0, 4, 8) else PALE)
        if m.detail:
            # Teal counters and white shade frames along the patios.
            for t, z in ((.35, 4.1), (.785, 12.2)):
                strip(m, row(part(t), z+.9), row(part(t+.018), z+.9), TEAL)
                strip(m, row(part(t+.045), z+2.1), row(part(t+.062), z+2.1), "f0eee6")
    else:
        mid = lambda a: radius(aisle, a)
        strip(m, low, row(mid, 9), BLUE)
        strip(m, row(mid, 9), row(lambda a: mid(a)+2.6, 9.05), CONCRETE)
        strip(m, row(lambda a: mid(a)+2.6, 9.05), row(lambda a: mid(a)+2.7, 10.1), PALE)
        strip(m, row(lambda a: mid(a)+2.7, 10.1), row(far, height), BLUE)
    if m.detail:
        for a in angles[1:-1]:
            wide = .42
            def edge(r, z, s):
                x, y = at(r, a)
                return x-s*wide*sin(radians(a)), y+s*wide*cos(radians(a)), z+.09
            runs = [(near(a), .8, near(a)+(far(a)-near(a))*.33, 4.7),
                    (near(a)+(far(a)-near(a))*.425, 6.6, near(a)+(far(a)-near(a))*.765, 13)] if club else \
                   [(near(a), .8, radius(aisle, a), 9), (radius(aisle, a)+2.7, 10.1, far(a), height(a))]
            for r, z, s, h in runs:
                m.quad(edge(r, z, -1), edge(s, h, -1), edge(s, h, 1), edge(r, z, 1), "c9c5b8")
        # Close the ends where club and regular rows step apart.
        for a, flip in ((angles[0], False), (angles[-1], True)):
            line = [(near(a)+(far(a)-near(a))*t, z) for t, z in steps] if club else \
                   [(near(a), .8), (radius(aisle, a), 9), (radius(aisle, a)+2.7, 10.1), (far(a), height(a))]
            for (p, z), (q, h) in zip(line, line[1:]):
                if q-p > .5:
                    face = [at(p, a, 0), at(q, a, 0), at(q, a, h), at(p, a, z)]
                    m.quad(*(face[::-1] if flip else face), CONCRETE)


def upper(m, base, side):
    """One sideline: suites, upper deck, its structure, ramps and banner."""
    angles = [base+a for a in fan(m, [0, 8.6, 17.1, 25, 33, 41, 48])]
    extra = 1.3 if side < 0 else 0
    crest = 39.7+extra
    rim = lambda a: radius(RIM, a)
    head = lambda a: radius(TOP, a)
    def row(f, z, off=0):
        return [at(f(a)+off, a, z) for a in angles]
    # Suite glass in the gap between the bowls, with scattered occupied rooms.
    strip(m, row(head, 17.5, .1), row(head, 24.2, .1), glass("3a4a54"), False)
    for i, (a, b) in enumerate(zip(fan(m, [0, 8.6, 17.1, 25, 33, 41, 48]), angles)):
        if a in (-41, -17.1, 0, 25, 33):
            w = 1.35
            p, q = at(head(b), b-w), at(head(b), b+w)
            m.quad((*q, 18.6), (*p, 18.6), (*p, 20.9), (*q, 20.9), window("d9b98a"))
    strip(m, row(head, 21.4, -.15), row(head, 22, -.15), PALE, False)
    strip(m, row(head, 24.2), row(head, 25.5), PALE, False)
    strip(m, row(head, 25.5), row(head, 25.5, 2.4), CONCRETE)
    # Upper seats, one plane fitted to the returns.
    foot, crown = 25.5+extra, 38.3+extra
    strip(m, row(head, foot, 2.5), row(rim, crown, -.6), BLUE)
    if extra:
        strip(m, row(head, 25.5, 2.4), row(head, foot, 2.5), PALE, False)
    if m.detail:
        def patch(a, s, t, wide, tint, over):
            """A thin mark on the seating plane between two fractions of its depth."""
            lo, hi = head(a)+2.5, rim(a)-.6
            def p(k, side_):
                x, y = at(lo+(hi-lo)*k, a)
                return x-side_*wide*sin(radians(a)), y+side_*wide*cos(radians(a)), foot+(crown-foot)*k+over
            m.quad(p(s, -1), p(t, -1), p(t, 1), p(s, 1), tint)
        for i, a in enumerate(angles[1:-1]):
            patch(a, 0, 1, .42, "c9c5b8", .09)
            if i % 2:
                patch(a, .26, .36, 1.3, "39444a", .16)
    strip(m, row(head, 23.6, .1), row(rim, crown-1.9, -.7), "aaa69c", False)
    # Dark banner around the rim, left blank, with a teal top rail.
    strip(m, row(rim, crown, -.6), row(rim, crest, -.6), "41525b", False)
    ring = row(rim, crest)
    strip(m, row(rim, crest, -.6), ring, TEAL)
    for z, h, tint in ((crest-3.4, crest-.45, NAVY), (crest-.45, crest, TEAL)):
        lo, hi = row(rim, z), row(rim, h)
        for a, b, c, d in zip(lo, lo[1:], hi, hi[1:]):
            m.quad(a, b, d, c, tint)
    strip(m, row(rim, crest-3.4, -.7), row(rim, crest-3.4), PALE, False)
    # Deck ends facing the corners.
    for i, flip in ((0, False), (-1, True)):
        a = angles[i]
        p = [at(head(a)+.1, a, 23.6), at(rim(a), a, crown-1.9), at(rim(a), a, crest), at(head(a)+2.4, a, foot)]
        m.quad(*(p[::-1] if flip else p), CONCRETE)
        q = [at(head(a), a, 0), at(rim(a)-9, a, 0), at(rim(a)-9, a, 28), at(head(a), a, 24)]
        m.quad(*(q[::-1] if flip else q), CONCRETE)
    # Recessed concourses, floor edges and the frame that carries the deck.
    def skin(off, z, h, tint):
        lo, hi = row(rim, z, off), row(rim, h, off)
        for a, b, c, d in zip(lo, lo[1:], hi, hi[1:]):
            m.quad(a, b, d, c, tint)
    skin(-9, 0, 31, SHADE)
    for z in (9, 18, 25.4):
        skin(-3, z-.9, z+.5, CONCRETE)
    for i, a in enumerate(angles):
        if not m.detail and i % 2:
            continue
        x, y = at(rim(a)-2.4, a)
        m.box(x, y, 0, 1.5, .95, crown-2.8, PALE, radians(a), top=False, bottom=False)
    # Three pairs of long pedestrian ramps fall toward the atrium.
    steps = 5 if m.detail else 4
    for way in (-1, 1):
        for low, high in ((4.5, 9), (12.4, 17), (20, 24.9)):
            path = [(base+way*(10.5+(41-10.5)*i/steps),
                     low+(high-low)*max(0, i/steps*1.12-.12)) for i in range(steps+1)]
            if way < 0:
                path.reverse()
            inside = [at(rim(a)-3, a, z) for a, z in path]
            floor = [at(rim(a)+2, a, z) for a, z in path]
            wall = [(x, y, z+1.1) for x, y, z in floor]
            under = [(x, y, z-.6) for x, y, z in floor]
            strip(m, inside, floor, CONCRETE)
            strip(m, floor, wall, PALE, False)
            for a, b, c, d in zip(under, under[1:], wall, wall[1:]):
                m.quad(a, b, d, c, "e6e3da")
    # Glazed club atrium with a blank header and glass doors.
    x = side*125.3
    m.box(x, 0, 0, 11.4, 44.6, 23, glass("40697f"), top=False, bottom=False)
    m.box(x, 0, 23, 12, 45.2, 4.7, "3a454c", top="c9c7c0")
    front = m.wall((side*131, -22.3*side), (side*131, 22.3*side))
    for i in range(9):
        front.panel(front.length*(i+.5)/9, 0, .55 if i % 2 else .9, 23, PALE, .12) if m.detail else None
    lit_bays = {(1, 1), (6, 1), (3, 2), (7, 3), (2, 3), (5, 0), (0, 2)}
    for i, j in sorted(lit_bays):
        front.panel(front.length*(i+1)/9, 1+j*5.6, 3.5, 3.6, window("c7a878"), .09)
    if m.detail:
        for j in range(1, 5):
            front.panel(front.length/2, j*5.6-.8, front.length, .32, "b9d0d6", .16)
        front.box(front.length/2, 3.6, 24, 3.6, .4, TEAL, 1.6)
        for i in range(6):
            front.panel(12+i*4.1, 0, 3.3, 3.2, glass("1f2c33"), .2)
    # Leaning floodlight frames, two on each sideline.
    for way in (-1, 1):
        for y in (29, 39.6):
            lattice(m, (side*122, way*y, crest-.6), (side*107.4, way*(y+.6), 56.3+extra*1.45), 1.9, (0, 1), 6, .19)
        for z, t in ((crest+1.6, .1), (50, .58)):
            m.wire((side*(122-14.6*t), way*29, z), (side*(122-14.6*t), way*40, z), .2, STEEL)
        lamps(m, side*107.2, way*34.7, 55.55+extra*1.45, 16, pi/2+side*way*.3, (-side, 0))
    # A small booth on the west rim.
    if side < 0:
        m.box(-120, 0, crest-.2, 4.4, 10.4, 1.3, PALE)


def corner(m, sx, sy):
    """A tall lattice mast in the gap where the upper deck stops."""
    r = hypot(82.5, 95)
    ix, iy = -sx*82.5/r, -sy*95/r
    px, py = -iy, ix
    top = 56.5 if sx < 0 else 54.7
    foot, knee, head = (sx*90.5, sy*99.5, 0), (sx*90.5, sy*99.5, 39), (sx*83.5, sy*96, top-2.4)
    for s in (-1, 1):
        def shift(p):
            return p[0]+px*s*2, p[1]+py*s*2, p[2]
        lattice(m, shift(foot), shift(knee), 1.6, (px, py), 6, .2)
        lattice(m, shift(knee), shift(head), 1.6, (px, py), 4, .18)
    for z in (13, 26, 39):
        m.wire((sx*90.5-px*2.6, sy*99.5-py*2.6, z), (sx*90.5+px*2.6, sy*99.5+py*2.6, z), .18, STEEL)
    lamps(m, sx*82.5, sy*95, top-2.6, 12, atan2(py, px), (ix, iy))
    # Stair core below the mast.
    m.box(sx*82, sy*95.5, 0, 9, 10, 25.4, CONCRETE, atan2(py, px), top=PALE, bottom=False)


def escalators(m, sx):
    """Open escalator tower with a teal roof at the northern gates."""
    cx, cy, a = sx*103.1, 112.4, sx*radians(39)
    def p(u, v, z):
        return cx+u*cos(a)-v*sin(a), cy+u*sin(a)+v*cos(a), z
    m.box(cx, cy, 27.9, 22.4, 13.7, .7, standing_seam(TEAL), a)
    for u in (-8.6, 8.6):
        for v in (-5, 5):
            m.beam(p(u, v, 0), p(u, v, 27.9), .24, STEEL, 3)
        for z in (7, 14, 21):
            m.wire(p(u, -5, z), p(u, 5, z), .15, STEEL)
            if m.detail:
                m.wire(p(u, -5, z-7), p(u, 5, z), .1, STEEL)
    m.box(*p(sx*8.8, 0, 0)[:2], 6, .3, 6.5, 19, "3c98a4", a)
    m.box(cx, cy, 14.4, 19, 10.5, .4, standing_seam(TEAL), a)
    for k in range(4):
        z, s = k*6.2, 1 if k % 2 else -1
        v = -2 if k % 2 else 2
        m.beam(p(-s*6.6, v, z+.8), p(s*6.6, v, z+6.9), .85, "cfd5d5", 4)
    # Bridge from the top landing to the upper concourse.
    bx, by = sx*93, 101
    m.box((bx+cx)/2, (by+cy)/2, 23.6, 14, 4.6, .8, PALE, atan2(cy-by, cx-bx))
    if m.detail:
        m.box(*p(0, 8.4, 3.9)[:2], 3.9, 19, 3, .3, TEAL, a)
        for u in (-8, -3, 3, 8):
            m.beam(p(u, 9.4, 0), p(u, 9.4, 3.9), .2, "8d4e3c", 4)


def board(m, s, posts):
    """A blank 111 m wide screen on a deep white frame."""
    m.box(.3, s*127, 31, 111, 5, 18.3, metal("d5dadb"), top=TEAL)
    face = m.wall((55.2, 124.4), (-54.6, 124.4)) if s > 0 else m.wall((-54.6, -124.4), (55.2, -124.4))
    # The screen looks inward, so its wall runs the other way.
    face = m.wall(face.b, face.a)
    face.panel(face.length/2, 31.7, 108.6, 16.9, display("243843"), .12)
    for x in posts:
        for k in (-1, 1):
            m.beam((x+k*2.3, s*130.2, 0), (x+k*2.3, s*130.2, 48.6), .3, STEEL, 3)
        rear = s*137
        m.beam((x, rear, 0), (x, rear, 42.5), .3, STEEL, 3)
        m.beam((x, rear, 42.5), (x, s*129.8, 48.8), .24, STEEL, 3)
        n = 6 if m.detail else 3
        for i in range(n):
            z, h = 42.5*i/n, 42.5*(i+1)/n
            for k in (-1, 1):
                m.wire((x+k*2.3, s*130.2, z), (x, rear, h), .14, STEEL)
            if m.detail:
                q = 1 if i % 2 else -1
                m.wire((x+q*2.3, s*130.2, z), (x-q*2.3, s*130.2, h), .12, STEEL)
    for x in (-28, 28):
        for k in (-1.3, 1.3):
            m.beam((x+k, s*125, 49.3), (x+k, s*122.6, 52.9), .2, STEEL, 3)
        lamps(m, x, s*122.3, 52.9, 5, 0, (0, -s), 24)


def north(m):
    """Party terrace, pools, shaded cabanas and the open gate below."""
    angles = [90+a for a in fan(m, [0, 10, 20, 28, 35, 42])]
    head, edge = (lambda a: radius(TOP, a)), (lambda a: radius(NORTH, a))
    def row(f, z, off=0):
        return [at(f(a)+off, a, z) for a in angles]
    base = [at(head(a), a, tier_top(a)) for a in angles]
    strip(m, base, row(head, 21), PALE, False)
    strip(m, row(head, 20), row(edge, 20), "d3cec1")
    strip(m, row(head, 18.8), row(edge, 18.8), "99968e", False)
    for off, z, h, tint in ((0, 18.8, 21.1, "e6e3da"), (-9, 0, 18.8, SHADE), (-3, 8.4, 9.7, CONCRETE)):
        lo, hi = row(edge, z, off), row(edge, h, off)
        for a, b, c, d in zip(lo, lo[1:], hi, hi[1:]):
            m.quad(a, b, d, c, tint)
    for i, a in enumerate(angles):
        if m.detail or i % 2:
            m.box(*at(edge(a)-1.6, a), 0, 1.3, 1, 18.8, PALE, radians(a), top=False, bottom=False)
    canvas = "ece9df"
    for s in (-1, 1):
        # Outer shade roof, then a lower row of cabanas nearer the pools.
        for r0, r1, z, first, last, n in ((122, 129, 26.6, 54, 71, 6), (112.5, 118.5, 22.6, 57, 73, 5)):
            for i in range(n):
                lo, hi = (first+(last-first)*(i+k)/n for k in (0, 1))
                if s < 0:
                    lo, hi = 180-hi, 180-lo
                q = [at(r0, lo+.15, z), at(r1, lo+.15, z), at(r1, hi-.15, z), at(r0, hi-.15, z)]
                peak = at((r0+r1)/2, (lo+hi)/2, z+1.2)
                for a, b in zip(q, q[1:]+q[:1]):
                    m.tri(a, b, peak, canvas)
                m.quad(*q[::-1], "bdbbb2")
                if m.detail and i % 2 == 0:
                    for r in (r0+.3, r1-.3):
                        x, y = at(r, lo+.4)
                        m.wire((x, y, 20), (x, y, z), .11, STEEL)
        x, y, a = s*52.3, 98.6, -s*radians(33)
        m.box(x, y, 20, 9.6, 5.6, .75, "f0eee7", a, bottom=False)
        m.cap(rectangle(x, y, 8.2, 4.2, a), 20.83, water("43c5cf"))
        if m.detail:
            for k in range(4):
                m.box(s*(9+k*8), 109, 20, 3.4, 1.8, 1, "a7b4b4", bottom=False)
    m.box(.3, 131.9, 4, 13.6, 3.6, 31, "aab4b7", top=PALE)
    for x in ((-20, 21) if not m.detail else (-26, -13, 14, 27)):
        m.light(x, 109, 23.6, 8, "ffd39a", m.detail)


def south(m):
    """Low bowl end, lounge building, field tunnel and corner bridges."""
    angles = [270+a for a in fan(m, [0, 10, 20, 28, 35, 42])]
    wall = [at(radius(TOP_S, a), a, 0) for a in angles]
    top = [at(radius(TOP_S, a), a, tier_top(a)+.9) for a in angles]
    inner = [at(radius(TOP_S, a), a, tier_top(a)) for a in angles]
    strip(m, inner, top, PALE, False)
    for a, b, c, d in zip(wall, wall[1:], top, top[1:]):
        m.quad(a, b, d, c, CONCRETE)
    # The team tunnel.
    m.box(0, -67.2, FIELD, 10.6, 2.4, 3.6, PALE, bottom=False)
    m.wall((5.3, -66), (-5.3, -66)).panel(5.3, FIELD, 7.4, 2.9, "20282c", .06)
    # Lounge floor, glass front and low pitched roof.
    m.box(0, -100, 0, 104, 9, 12.9, CONCRETE, bottom=False, top="d3cec1")
    m.box(0, -113.8, 0, 117, 19.6, 19, CONCRETE, bottom=False, top="cfcabd")
    face = m.wall((58, -104), (-58, -104))
    face.panel(58, 13.4, 104, 4.3, glass("36505c"), .1)
    for s in (12, 27, 34, 58, 73, 97):
        face.panel(s, 14.1, 5.2, 2.6, window("d6b484"), .2)
    roof, w = standing_seam("c5c8c4"), 41
    m.box(0, -111, 19, 2*w-3, 14, 3.2, glass("44606c"), top=False, bottom=False)
    m.quad((-w, -119.3, 22.1), (w, -119.3, 22.1), (w, -111, 24.2), (-w, -111, 24.2), roof)
    m.quad((-w, -111, 24.2), (w, -111, 24.2), (w, -102.8, 22.1), (-w, -102.8, 22.1), roof)
    m.quad((-w, -102.8, 22.1), (w, -102.8, 22.1), (w, -119.3, 22.1), (-w, -119.3, 22.1), "a5a49c")
    m.tri((w, -119.3, 22.1), (w, -102.8, 22.1), (w, -111, 24.2), PALE)
    m.tri((-w, -102.8, 22.1), (-w, -119.3, 22.1), (-w, -111, 24.2), PALE)
    for s in (-1, 1):
        m.box(s*62, -115, 0, 10, 16.5, 24, CONCRETE, bottom=False, top=PALE)
        # High walkway around each open corner.
        path = [(s*62, -122.6), (s*78, -119), (s*97, -99)]
        for a, b in zip(path, path[1:]):
            x, y = along(a, b, .5)
            m.box(x, y, 22.7, hypot(b[0]-a[0], b[1]-a[1])+2.5, 6.6, 1.3, PALE, atan2(b[1]-a[1], b[0]-a[0]))
        for x, y in path[1:]+[(s*88, -108.5)]:
            m.box(x, y, 0, 1.5, 1.5, 22.7, PALE, bottom=False, top=False)
    if m.detail:
        back = m.wall((-58.5, -123.6), (58.5, -123.6))
        for i in range(13):
            back.panel(4.5+i*9, 1, 6.6, 5.4, glass("43545c"), .08)
            back.panel(4.5+i*9, 10, 6.6, 5.2, window("cfae7e") if i in (2, 7, 11) else glass("50656e"), .08)


def tier_top(a):
    """Top row of the lower bowl: high on the sidelines, lower at the ends."""
    south_end = a % 360 > 180
    x = min(a % 180, 180-a % 180)
    if x <= 48:
        return 17.5
    return 17.5-(3.5 if south_end else 2.5)*min(1, (x-48)/10)


def build(m):
    field(m)
    side = fan(m, [0, 8.6, 17.1, 25, 33, 41, 48])
    end = fan(m, [0, 10, 20, 28, 35, 42])
    for base in (0, 180):
        bowl(m, [base+a for a in side if abs(a) <= 17.1], FRONT, AISLE, TOP, tier_top, True)
        for s in (-1, 1):
            bowl(m, [base+a for a in side if s*a >= 17.1], FRONT, AISLE, TOP, tier_top)
    bowl(m, [90+a for a in end], FRONT, AISLE, TOP, tier_top)
    bowl(m, [270+a for a in end], FRONT_S, AISLE_S, TOP_S, tier_top)
    upper(m, 0, 1)
    upper(m, 180, -1)
    north(m)
    south(m)
    board(m, 1, (-48, -32, -18, 19.5, 33, 48))
    board(m, -1, (-49.5, -32, -19, -7, 6, 18.6, 31.5, 48))
    for sx in (-1, 1):
        escalators(m, sx)
        for sy in (-1, 1):
            corner(m, sx, sy)
    lift(m, PLAZA)
