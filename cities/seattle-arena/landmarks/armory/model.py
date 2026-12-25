"""Seattle Center Armory, 1939, a field artillery armory turned food hall.

Local z = 0 is the first floor, 38.9 m in the 2021 federal survey, about the
grade halfway along the east and west walls. The site climbs from north to
south, so the foundation runs below zero and a paved edge follows the measured
grade up to the hall doors. North is +Y. Plan and roof heights are measured.
Openings are laid out by eye.
"""
from math import cos, pi, sin

from art import brick, clear_glass, glass, metal, warm, washed

W, MID, TOWER = 35.4, 37.4, 38.7       # half widths: hall wings, north, south
NORTH, GABLE = 30.5, 8.2               # north wall, back of the drill hall
SOUTH, WING, BACK = -70.8, -72.3, -61.4
HALL, EAVE, RIDGE = 23.3, 19.6, 24.45
PARAPET, DECK, SHED = 17.8, 17.35, 19.8
BASE = -3.6                            # foundation, below the lowest grade
FLOOR = 4.5                            # drill hall

PLACE = dict(
    name="Seattle Center Armory", at=[-122.35085427, 47.62165949], angle=-.37,
    group="attraction", view=[0, -22, 7, 18.2, 60, -32], anchor=[0, -20, 25],
    detail=54,
    replace=[[[-38.8, -72.4], [44.6, -72.4], [44.6, -59], [38.8, -59], [38.8, -61.3],
              [35.5, -61.3], [35.5, 8.1], [37.5, 8.1], [37.5, 30.6], [8.1, 30.6],
              [8.1, 33.5], [-8.1, 33.5], [-8.1, 30.6], [-37.5, 30.6], [-37.5, 8.1],
              [-35.5, 8.1], [-35.5, -61.3], [-38.8, -61.3]]],
)

WHITE = PLAIN = "e9e6dc"
TONE = "d3d1c8"
JOINT = "c3c1b8"
BRICK = brick("6a3a31")
ROOF = washed("cfd0cb")
SEAM = "b7b9b5"
COPING = metal("a9adab")
IRON = metal("2b2f31")
PANE = glass("3d4b52")
LAMP = warm("46535a")
HALLGLOW = warm("5a564a")
WOOD = "a9753f"
UNIT = metal("aeb3b1")


def rounded(x0, y0, x1, y1, r, corners, n):
    """Rectangle with chosen round corners: 0 SW, 1 SE, 2 NE, 3 NW."""
    out = []
    for k, (x, y) in enumerate(((x0, y0), (x1, y0), (x1, y1), (x0, y1))):
        if k not in corners:
            out.append((x, y))
            continue
        cx, cy = x+(r if k in (0, 3) else -r), y+(r if k < 2 else -r)
        out += [(cx+r*cos(pi+pi/2*(k+i/n)), cy+r*sin(pi+pi/2*(k+i/n))) for i in range(n+1)]
    return out


class Face:
    """One flat elevation. u is the east or north coordinate along it."""

    def __init__(self, m, side, plane, lo, hi):
        ends = dict(S=((lo, plane), (hi, plane)), N=((hi, plane), (lo, plane)),
                    E=((plane, lo), (plane, hi)), W=((plane, hi), (plane, lo)))[side]
        self.m, self.w, self.side = m, m.wall(*ends), side
        self.lo, self.hi = lo, hi

    def s(self, u):
        return u-self.lo if self.side in "SE" else self.hi-u

    def panel(self, u, z, w, h, tint, out=.05):
        self.w.panel(self.s(u), z, w, h, tint, out)

    def box(self, u, z, w, d, h, tint, out=0, top=None):
        self.w.box(self.s(u), z, w, d, h, tint, out, top)

    def window(self, u, z, w, h, cols=3, rows=3, on=False, frame=True, out=.05):
        """Dark steel sash, with one lit room at a time."""
        self.panel(u, z, w, h, LAMP if on else PANE, out)
        if self.m.detail and frame:
            for i in range(1, cols):
                self.panel(u-w/2+w*i/cols, z, .07, h, IRON, out+.03)
            for i in range(1, rows):
                self.panel(u, z+h*i/rows-.035, w, .07, IRON, out+.035)

    def fin(self, u, z, w, h, d=.42):
        """Ribbed concrete relief between the corner windows."""
        self.box(u, z, w, 2*d, h, PLAIN)
        if self.m.detail:
            for i in range(1, 11):
                self.panel(u, z+h*i/11, w, .09, JOINT, d+.02)


def tub(m, ring, inner, z, top, deck, tint):
    """Walls, coping and a sunk roof."""
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, PLAIN, holes=(inner[::-1],))
    m.sides(inner[::-1], deck, inner[::-1], top, TONE)
    m.cap(inner, deck, ROOF)


def body(m):
    n, r, t = 5 if m.detail else 3, 1.1, .4
    tub(m, [(-W, BACK), (W, BACK), (W, GABLE), (-W, GABLE)],
        [(-W+t, BACK), (W-t, BACK), (W-t, GABLE), (-W+t, GABLE)], BASE, PARAPET, DECK, WHITE)
    tub(m, rounded(-MID, GABLE, MID, NORTH, r, (0, 1, 2, 3), n),
        rounded(-MID+t, GABLE+t, MID-t, NORTH-t, r-t, (0, 1, 2, 3), n), BASE, PARAPET, DECK+.1, WHITE)
    for s in (-1, 1):
        a, b = sorted((s*18.6, s*TOWER))
        outer = (0, 3) if s < 0 else (1, 2)
        tub(m, rounded(a, WING, b, BACK, r, outer, n),
            rounded(a+t, WING+t, b-t, BACK-t, r-t, outer, n), BASE, 17.35, 16.95, WHITE)
        a, b = sorted((s*HALL, s*36.5))
        m.box((a+b)/2, (-71.1-61.0)/2, 16.9, b-a, 10.1, SHED-16.9, BRICK, top=ROOF, bottom=False)
        for x, y, w, d in (((a+b)/2, -71.1, b-a+.3, .4), ((a+b)/2, -61.0, b-a+.3, .4),
                           (s*36.5, -66.05, .4, 10.1)):
            m.box(x, y, SHED-.2, w, d, .35, COPING)
    # Drill hall, its two roof slopes and white stepped gables.
    for y, face in ((SOUTH, 1), (GABLE, -1)):
        p = [(-HALL, y, BASE), (HALL, y, BASE), (HALL, y, EAVE), (0, y, RIDGE), (-HALL, y, EAVE)]
        for i in range(1, 4):
            m.tri(*((p[0], p[i], p[i+1]) if face > 0 else (p[0], p[i+1], p[i])), WHITE)
        for s in (-1, 1):
            m.beam((s*HALL, y-.05*face, EAVE+.08), (0, y-.05*face, RIDGE+.08), .2, COPING, 4)
    for s in (-1, 1):
        q = [(s*HALL, SOUTH, EAVE), (s*HALL, GABLE, EAVE), (0, GABLE, RIDGE), (0, SOUTH, RIDGE)]
        m.quad(*(q if s > 0 else q[::-1]), ROOF)
        q = [(s*HALL, SOUTH, 16.9), (s*HALL, GABLE, 16.9), (s*HALL, GABLE, EAVE), (s*HALL, SOUTH, EAVE)]
        m.quad(*(q if s > 0 else q[::-1]), TONE)
        m.beam((s*HALL, SOUTH, EAVE), (s*HALL, GABLE, EAVE), .16, COPING, 4)


def skyplane(x):
    return RIDGE-(RIDGE-EAVE)*abs(x)/HALL


def roof(m):
    # Seven skylights. Positions follow raised returns in the survey.
    for x, y in ((9, -57), (9, -47), (9, -37), (9, -8), (-8.5, -45), (-8.5, -25), (-14, -16)):
        w, d, k = 3.6, 4.0, .4
        c = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
        for (a, b), (e, f) in zip(c, c[1:]+c[:1]):
            m.quad((a, b, skyplane(a)), (e, f, skyplane(e)), (e, f, skyplane(e)+k), (a, b, skyplane(a)+k), COPING)
        m.quad(*[(a, b, skyplane(a)+k) for a, b in c], glass("6f858d"))
        if m.detail:
            for i in (1, 2):
                m.wire((x-w/2+w*i/3, y-d/2, skyplane(x-w/2+w*i/3)+k+.05),
                       (x-w/2+w*i/3, y+d/2, skyplane(x-w/2+w*i/3)+k+.05), .05, "d8dcda")
    if m.detail:
        for i in range(1, 16):
            y = SOUTH+(GABLE-SOUTH)*i/16
            for s in (-1, 1):
                m.wire((s*HALL, y, EAVE+.04), (0, y, RIDGE+.04), .04, SEAM)
    # Plant rooms on the side roofs and stair heads above the north block.
    for x, y, w, d, top in ((26.2, -36.9, 4.2, 7.2, 20.3), (-26.1, -37.2, 4.0, 6.6, 20.0),
                            (2.0, 12.0, 5.0, 7.2, 21.5), (-5.5, 18.5, 5.2, 4.8, 20.1),
                            (-19.6, 14.4, 3.2, 3.2, 20.0)):
        m.box(x, y, DECK, w, d, top-DECK, PLAIN, top=ROOF, bottom=False)
        m.box(x, y, top, w+.3, d+.3, .16, COPING)
    units = [(-31.8, -3.5, 3.6, 3.4, 19.5), (32.4, 5.5, 2.2, 3.4, 19.4), (-26, 13.4, 2.4, 2, 18.8)]
    for x, y, w, d, top in units:
        m.box(x, y, DECK, w, d, top-DECK, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, top, .7, .18, IRON, 10)
    if m.detail:
        for x, y in ((-31, 20), (-14, 24), (15, 22), (22, 16), (30, 21), (31, -20), (-31, -48)):
            m.column(x, y, DECK, .28, 1.0, UNIT, 8)
    # The low gable over the north entrance.
    y0, y1, e, top = 20.9, NORTH+.12, 17.6, 19.75
    for s in (-1, 1):
        q = [(s*8.1, y0, e), (s*8.1, y1, e), (0, y1, top), (0, y0, top)]
        m.quad(*(q if s > 0 else q[::-1]), ROOF)
        m.beam((s*8.1, y1, e), (0, y1, top), .15, COPING, 4)
    m.tri((8.1, y1, e), (-8.1, y1, e), (0, y1, top), WHITE)
    m.tri((-8.1, y0, e), (8.1, y0, e), (0, y0, top), WHITE)


ROWS = ((10.65, 1.5), (14.35, 1.4))     # third and fourth floor ribbons


def wrap(m, x0, y0, x1, y1, k, tail):
    """Carry the brick bands around one rounded corner."""
    n = 5 if m.detail else 3
    ring = rounded(x0-.035, y0-.035, x1+.035, y1+.035, 1.135, (k,), n)
    i = k
    arc = ring[i:i+n+1]
    (ax, ay), (bx, by) = arc[0], arc[-1]
    # Travel is counterclockwise, so each tail runs straight off the arc.
    before = [(0, 1), (-1, 0), (0, -1), (1, 0)][k]
    after = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
    path = [(ax+before[0]*tail, ay+before[1]*tail)]+arc+[(bx+after[0]*tail, by+after[1]*tail)]
    for z, h in ROWS:
        for (a, b), (c, d) in zip(path, path[1:]):
            m.quad((a, b, z-.12), (c, d, z-.12), (c, d, z+h+.12), (a, b, z+h+.12), BRICK)


def corners(m):
    for k in (2, 3):
        wrap(m, -MID, GABLE, MID, NORTH, k, .9)
    wrap(m, -TOWER, WING, -18.6, BACK, 0, 1.6)
    wrap(m, 18.6, WING, TOWER, BACK, 1, 1.6)
    wrap(m, -MID, GABLE, MID, NORTH, 0, .7)
    wrap(m, -MID, GABLE, MID, NORTH, 1, .7)


def ribbon(f, a, b, n, seed, ends=2.6, width=3.5, brickwork=False):
    """Two window bands. Dark brick closes each band toward the corners."""
    for j, (z, h) in enumerate(ROWS):
        if brickwork:
            f.panel((a+b)/2, z-.12, b-a, h+.24, BRICK, .03)
        else:
            for u in (a+ends/2, b-ends/2):
                f.panel(u, z-.12, ends, h+.24, BRICK, .03)
        for i in range(n):
            u = a+ends+(b-a-2*ends)*(i+.5)/n
            f.window(u, z, width, h, 6, 3, (i*5+j*7+seed) % 9 in (0, 4))


def striping(m, side, plane, lo, hi, z0=5.0, gap=.62):
    if m.detail:
        f = Face(m, side, plane, lo, hi)
        for i in range(int((z0-BASE)/gap)):
            f.panel((lo+hi)/2, BASE+.3+i*gap, hi-lo, .07, JOINT, .025)


def corner(m, f, centre, seed, two=True):
    """Tall windows stacked beside ribbed concrete reliefs."""
    us = (-3.1, 0, 3.1) if two else (-1.6, 1.6)
    for i, u in enumerate(us):
        for j, z in enumerate((6.6, 10.2, 13.9)):
            f.window(centre+u, z, 1.55, 2.35, 3, 4, (i+2*j+seed) % 5 == 1)
    for u in (-1.55, 1.55) if two else (0,):
        f.fin(centre+u, 6.2, .95, 10.7 if two else 11.1)
    f.box(centre, 5.95, 8.2 if two else 5, .5, .25, PLAIN)


def north(m):
    f = Face(m, "N", NORTH, -MID, MID)
    striping(m, "N", NORTH, -MID+1.1, -8, 5.4)
    striping(m, "N", NORTH, 8, MID-1.1, 5.4)
    f.panel(-22, 5.5, 28, .16, TONE, .06)
    f.panel(22, 5.5, 28, .16, TONE, .06)
    for s in (-1, 1):
        c = s*30.6
        corner(m, f, c, s+2)
        a, b = sorted((s*8.1, s*26))
        ribbon(f, a, b, 4, 2+s, 1.6, 2.9, True)
        f.panel((a+b)/2, 6.75, b-a, 2.1, BRICK, .03)
        for i in range(5):
            u = s*(10.2+3.45*i)
            f.window(u, 6.85, 1.9, 1.9, 4, 3, (i+s) % 5 == 2)
        for i in range(7):
            u = s*(10.6+3.75*i)
            f.window(u, 2.1, 1.35, 1.9, 3, 3, (i*3+s) % 7 == 1)
            if s < 0 or i < 5:
                f.window(u, -1.7 if s > 0 else -.9, 1.1, .9, 2, 2, False)
    # Projecting brick bays, with the entrance and tall window between them.
    n = 4 if m.detail else 2
    for s in (-1, 1):
        a, b = sorted((s*2.75, s*8.0))
        ring = rounded(a, NORTH-.2, b, 33.35, .9, (2, 3), n)
        m.prism(ring, BASE, 7.6, WHITE, cap=False)
        m.prism(ring, 7.6, 16.05, BRICK, cap=False)
        m.prism(ring, 16.05, 16.45, PLAIN)
        p = Face(m, "N", 33.35, a, b)
        if m.detail:
            for i in range(17):
                p.panel((a+b)/2, BASE+.3+.62*i, 3.4, .07, JOINT, .025)
            p.panel((a+b)/2, 11.9, 3.45, .09, "54281f", .02)
        # Plain block in place of the 1939 eagle reliefs, which stay out.
        m.box(s*4.1, 33.5, 4.55, 1.5, 1.2, 1.2, PLAIN)
    m.box(0, 31.5, BASE, 5.6, 2, 7.2-BASE, WHITE, bottom=False)
    c = Face(m, "N", 32.5, -2.8, 2.8)
    c.panel(0, 4.0, 5.5, 3.0, BRICK, .04)
    doors(c, 0, -.45, 5.0, 3.0, 4, WOOD)
    m.box(0, 33.4, 3.25, 5.5, 1.9, .45, PLAIN)
    k = Face(m, "N", NORTH, -2.75, 2.75)
    for u in (-1.55, 1.55):
        for z in (7.7, 10.7, 13.7):
            k.window(u, z, 1.5, 2.5, 3, 4, z == 10.7 and u < 0)
    k.fin(0, 7.2, 1.1, 10.1, .55)
    m.light(0, 34, 2.9, 7, "ffd29a")


def doors(f, u, z, w, h, n, frame=IRON, glow=True):
    """Storefront with a transom. Leave the panel over it blank."""
    f.panel(u, z, w, h, HALLGLOW if glow else PANE, .07)
    f.panel(u, z+h*.74, w, .14, frame, .12)
    f.panel(u, z+h-.12, w, .16, frame, .12)
    for i in range(n+1):
        f.panel(u-w/2+w*i/n, z, .16, h, frame, .13)


def south(m):
    f = Face(m, "S", SOUTH, -HALL, HALL)
    f.panel(0, 9.7, 37, 9.75, BRICK, .04)
    # Three tall windows rise with the gable.
    for k, (u, w, z, left, right) in enumerate(((0, 4.4, 11.5, 22.1, 22.1), (-7.7, 4.3, 11.5, 20.1, 21.3),
                                                (7.7, 4.3, 11.5, 21.3, 20.1))):
        def at(x, h, out):
            return f.w.pt(f.s(x), h, out)
        a, b = u-w/2, u+w/2
        for g, tint, out in ((.28, PLAIN, .09), (0, HALLGLOW if k == 0 else PANE, .14)):
            m.quad(at(a-g, z, out), at(b+g, z, out), at(b+g, right+g, out), at(a-g, left+g, out), tint)
        if k == 0:
            m.tri(at(a, left, .14), at(b, right, .14), at(0, 22.6, .14), PANE)
            m.tri(at(a-.28, left+.28, .09), at(b+.28, right+.28, .09), at(0, 22.95, .09), PLAIN)
        for i in range(1, 6 if m.detail else 3):
            q = i/(6 if m.detail else 3)
            f.panel(a+w*q, z, .1, min(left, right)-z+(right-left)*(q if right > left else q-1)*(1 if k else 0), IRON, .18)
        for i in range(1, 14 if m.detail else 5):
            f.panel(u, z+(min(left, right)-z)*i/(14 if m.detail else 5), w, .07 if i % 3 else .16, IRON, .19)
    # Projecting concrete courses cut the brick at each side.
    for s in (-1, 1):
        for z in (11.4, 13.4, 15.4, 17.4):
            f.box(s*14.3, z, 8.2, .5, .22, PLAIN)
        f.box(s*3.9, 11.2, 1.1, .7, 11.1, PLAIN)
    f.box(0, 9.55, 37, .5, .22, PLAIN)
    # Hall doors under a blank sign beam.
    f.panel(0, FLOOR, 37, .1, TONE, .05)
    doors(f, 0, FLOOR, 4.6, 3.3, 4)
    for s in (-1, 1):
        doors(f, s*7.4, FLOOR, 4.6, 3.2, 3)
        doors(f, s*13.6, FLOOR, 5.2, 3.2, 3, glow=s > 0)
        f.box(s*2.9, FLOOR, .85, 1.0, 4.6, PLAIN)
    m.box(0, SOUTH-.75, 8.05, 7.2, 1.5, .5, PLAIN)
    for x in (-13, 0, 13):
        m.light(x, SOUTH-1.3, 7.3, 8, "ffd29a")
    # Front of each corner block: a coursed pier, then two short ribbons.
    for s in (-1, 1):
        a, b = sorted((s*18.6, s*TOWER))
        g = Face(m, "S", WING, a, b)
        if m.detail:
            for i in range(12):
                g.panel(s*21.0, 5.2+i*1.02, 4.7, .1, JOINT, .03)
        for j, z in enumerate((6.6, 10.2, 13.6)):
            g.window(s*24.5, z, 1.5, 2.3, 3, 4, j == 1 and s > 0)
        g.fin(s*25.9, 6.3, .8, 11.0)
        for j, (z, h) in enumerate(ROWS):
            g.panel(s*34.55, z-.12, 4.9, h+.24, BRICK, .03)
            g.window(s*30.2, z, 3.8, h, 6, 3, (j+s) % 3 == 0)
        for i in range(4):
            g.window(s*(28.8+1.75*i), 7.2, 1.2, .8, 2, 1, i == 2 and s > 0)


def flank(m, s):
    side = "E" if s > 0 else "W"
    f = Face(m, side, s*W, BACK, GABLE)
    striping(m, side, s*W, BACK, GABLE, 4.6)
    f.panel((BACK+GABLE)/2, 5.0, GABLE-BACK, .16, TONE, .06)
    ribbon(f, BACK+.4, GABLE-.4, 14, s+3)
    # Buttress panels and hall windows on the main floor.
    entries = (-16.5, -26.5, -36.5, -46.5) if s < 0 else ()
    for i in range(17):
        u = GABLE-3-3.95*i
        if any(abs(u-e) < 3.6 for e in entries) or (s < 0 and u < -50):
            continue
        if i % 3 == 2:
            f.panel(u, 6.1, 1.7, 2.4, TONE, .07)
        else:
            f.window(u, 6.2, 1.55, 2.2, 3, 4, i % 7 == 3)
    for e in entries:
        doors(f, e, FLOOR, 4.7, 3.3, 3, glow=e != -36.5)
        m.light(s*(W+1.2), e, 7.6, 5, "ffd29a")
    if s < 0:
        canopy(m, f, s, -56, FLOOR, 8.6)
        canopy(m, f, s, -5.4, .1, 7.2)
        for u in (3.5,):
            f.window(u, 2.2, 1.35, 1.9, 3, 3)
    else:
        doors(f, -17.5, -.1, 5.4, 3.3, 4)
        f.box(-17.5, 3.3, 6.2, 1.0, .35, PLAIN)
        m.light(s*(W+1.4), -17.5, 2.9, 6, "ffd29a")
        for u in (-9.5, -4, 1.5, 5.8, -27, -32.5):
            f.window(u, 2.2, 1.35, 1.9, 3, 3, u == -4)
    # North block.
    f = Face(m, side, s*MID, GABLE, NORTH)
    striping(m, side, s*MID, GABLE+1.1, NORTH-1.1, 5.4)
    f.panel((GABLE+NORTH)/2, 5.5, 20, .16, TONE, .06)
    corner(m, f, 18.0, 4-s)
    for j, (z, h) in enumerate(ROWS):
        f.panel(11.4, z-.12, 3.2, h+.24, BRICK, .03)
        f.panel(27.0, z-.12, 4.6, h+.24, BRICK, .03)
        for u in (11.7, 24.2, 26.9):
            f.window(u, z, 1.9, h, 3, 3, (j+int(u)) % 4 == 1)
    for i, u in enumerate((11.2, 15.8, 20.4, 25.6)):
        f.window(u, 2.1, 1.35, 1.9, 3, 3, i == 2)
    for u in (11.2, 26):
        f.window(u, 6.7, 1.6, 2.1, 3, 4, u == 26 and s > 0)
    # South block.
    f = Face(m, side, s*TOWER, WING, BACK)
    corner(m, f, (WING+BACK)/2, 3+s, False)
    for z, h in ROWS:
        f.panel(BACK-2.3, z-.12, 2.3, h+.24, BRICK, .03)


def canopy(m, f, s, u, floor, w):
    """Steel and frosted glass canopy hung from rods. Sign wall left blank."""
    doors(f, u, floor, w-1.2, 3.3, 4)
    z, x0, x1 = floor+3.75, s*W, s*(W+2.35)
    q = [(x0, u-w/2, z), (x1, u-w/2, z), (x1, u+w/2, z), (x0, u+w/2, z)]
    m.quad(*(q if s > 0 else q[::-1]), clear_glass("b9d9d8"))
    m.beam((x1, u-w/2, z), (x1, u+w/2, z), .13, IRON, 4)
    for i in range(5):
        y = u-w/2+w*i/4
        m.beam((x0, y, z-.05), (x1, y, z-.05), .07, IRON, 4)
        if i % 2 == 0:
            m.beam((x1-s*.3, y, z), (x0, y, z+3.3), .045, IRON, 4)
    m.light(s*(W+1.2), u, z-.4, 6.5, "ffe0b0")


def edge(m):
    """Paved edge. Heights are the surveyed ground just outside the walls."""
    west = [(-75, 5.8), (-61.4, 5.1), (-59, 4.42), (-13.4, 4.42), (-13.2, 1.7), (4, .75), (16, .15), (20, .02)]
    east = [(-75, 2.4), (-59, 1.75), (-40, 1.2), (-28, .55), (-17.5, .03)]
    front = [(-41.2, 5.8), (-34, 5.8), (-26, 5.1), (-17, 4.45), (14, 4.4), (22, 3.4), (30, 2.9), (45, 2.4)]
    # Ordinary concrete stays solid where flat paving would fade into the map.
    stone = "b6afa4"
    def strip(path, a, b, along):
        for t, u in zip(path, path[1:]):
            q = [(*along(t[0], a), t[1]), (*along(u[0], a), u[1]), (*along(u[0], b), u[1]), (*along(t[0], b), t[1])]
            m.quad(*q, stone)
            p = [(*along(t[0], a), BASE), (*along(u[0], a), BASE), (*along(u[0], a), u[1]), (*along(t[0], a), t[1])]
            m.quad(*p, TONE)
    strip([(x, z) for x, z in front], -74.8, WING+1.6, lambda t, v: (t, v))
    strip([(y, z) for y, z in reversed(west)], -38.6, -W, lambda t, v: (v, t))
    strip([(y, z) for y, z in east if y > -61], 38.6, W, lambda t, v: (v, t))
    x, y0, y1 = -41.2, WING+1.6, BACK
    m.quad((x, y0, BASE), (x, -74.8, BASE), (x, -74.8, 5.8), (x, y0, 5.8), TONE)
    m.quad((x, y1, BASE), (x, y0, BASE), (x, y0, 5.8), (x, y1, 5.1), TONE)
    m.quad((x, y0, 5.8), (-TOWER, y0, 5.8), (-TOWER, y1, 5.1), (x, y1, 5.1), stone)
    m.quad((-TOWER, y1, BASE), (x, y1, BASE), (x, y1, 5.1), (-TOWER, y1, 5.1), TONE)
    m.quad((45, -74.8, BASE), (45, -70.7, BASE), (45, -70.7, 2.4), (45, -74.8, 2.4), TONE)
    if m.detail:
        # Open rail along the west terrace, clear of the hall doors.
        ys = [-58.5+i*3.2 for i in range(15)]
        for y in ys:
            m.beam((-38.4, y, 4.4), (-38.4, y, 5.45), .035, IRON, 4)
        for h in (4.85, 5.45):
            m.beam((-38.4, ys[0], h), (-38.4, ys[-1], h), .035, IRON, 4)


def annex(m):
    """Low service bay on the southeast corner, with two louvered fronts."""
    m.box(41.55, -64.9, BASE, 5.9, 11.6, 7.55-BASE, WHITE, top=ROOF, bottom=False)
    m.box(41.55, -64.9, 7.55, 6.0, 11.8, .2, COPING)
    f = Face(m, "E", 44.5, -70.7, -59.1)
    for u in (-67.8, -62.0):
        f.panel(u, 2.4, 4.7, 4.0, IRON, .05)
        for i in range(8 if m.detail else 0):
            f.panel(u, 2.6+i*.48, 4.5, .1, UNIT, .08)


def build(m):
    body(m)
    roof(m)
    corners(m)
    north(m)
    south(m)
    flank(m, -1)
    flank(m, 1)
    edge(m)
    annex(m)
