"""Dodge Hall, from Broadway and College Walk to the upper campus terrace.

X runs along the ridge toward Low Plaza, Y toward Lewisohn. Zero is the
map's ground under the building. The campus terrace is 4.8 m higher.
"""
from math import cos, sin, pi
from art import (ashlar, brick, glass, lit, metal, pavers,
                 standing_seam, window)

PLACE = dict(name="Dodge Hall", at=[-73.96319207, 40.80797588], angle=-28.986,
             group="building", replace=[[0, 0, 60, 15]],
             clear=[[0, 11.3, 62, 5], [0, 16.2, 13, 5.6]],
             view=[7, 4, 12, 19.1, 56, -110], detail=80, anchor=[0, 0, 32])

L, D = 31.35, 8.6        # half the surveyed plan
T, E, R = 4.8, 26.1, 30.6  # terrace, eave, ridge
OVER = .92
SLOPE = (R-E)/(D+OVER)

BRICK = brick("8f6155")
STONE = ashlar("d5cab4")
TRIM = "ddd3bf"
BAND = "c9bda6"
GRANITE = ashlar("c3baaa")
COPPER = standing_seam("b2ccbf")
VERDI = metal("7fae9b")
PANE = glass("46535c")
ROOM = window("62747d")
FRAME = "e5dfd0"
DOOR = "3b342d"

# Bay centres. The middle five sit between columns and pilasters.
PLAIN = (15.4, 19.8, 24.1, 28.4)
BAYS = [-x for x in PLAIN[::-1]]+[-10.1, -5.2, 0, 5.2, 10.1]+list(PLAIN)
ORDER = (-12.7, -7.65, -2.6, 2.6, 7.65, 12.7)


def pane(floor, bay, side):
    # Occupied rooms on one floor are never next to each other.
    return ROOM if (7*bay+3*floor*floor+4*side) % 11 < 3 else PANE


def sash(m, w, s, z, width, h, paint, pair=False, out=.13):
    w.panel(s, z, width, h, paint, out)
    if m.detail:
        w.panel(s, z+h*.5, width, .1, FRAME, out+.05)
        if pair:
            w.panel(s, z, .24, h, TRIM, out+.08)


def arched(m, w, s, k, side, wide, door=False):
    """The tall stone arch joins the ground floor and its mezzanine."""
    r = wide*.5+.5
    if m.detail:
        w.arch(s, T+.15, 2*r, 7.75, TRIM, .07, 8)
        w.arch(s, T+4.05, wide, 3.2, pane(1, k, side), .14, 8)
        w.panel(s, T+4.05, .22, 3.05, FRAME, .22)
        w.panel(s, T+5.55, wide, .1, FRAME, .19)
        w.box(s, T+3.5, wide+.1, .22, .38, BAND, .1)
        w.box(s, T+7.72, .42, .3, .55, TRIM, .1)
    else:
        w.panel(s, T+.15, 2*r, 7, TRIM, .07)
        w.panel(s, T+4.05, wide, 2.85, pane(1, k, side), .14)
    if door:
        w.panel(s, T+.45, wide, 3.05, DOOR, .14)
        w.panel(s, T+2.6, wide-.3, .7, lit("ffd596"), .2)
        if m.detail:
            for i in (-1, 1):
                w.panel(s+i*wide*.23, T+.6, wide*.36, 1.85, ROOM, .2)
    else:
        sash(m, w, s, T+.95, wide, 2.45, pane(0, k, side), True)


def upper(m, w, s, k, side, pair, central):
    wide = 2.35 if pair else 1.45
    for f, z, h in ((2, 8.7, 2.75), (3, 14.35, 2.55), (4, 18, 1.95)):
        z += T
        if m.detail:
            edge = .52 if f == 3 else .3
            w.panel(s, z-.22, wide+edge, h+.44, TRIM, .07)
            w.box(s, z-.3, wide+.6, .3, .2, TRIM, .1)
            if f == 3 and not central:
                w.box(s, z+h+.3, wide+1, .56, .24, BAND, .2)
        sash(m, w, s, z, wide, h, pane(f, k, side), pair)


def ornament(w, s, z, r, n, out=.09):
    """A flat stone disc, or a diamond with four corners."""
    p = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        w.model.tri(p[0], p[i], p[i+1], TRIM)


def corners(m, w):
    """Banded limestone at both ends of a wall."""
    for s in (.78, w.length-.78):
        w.panel(s, T+.1, 1.5, E-T-.7, STONE, .06)
        if m.detail:
            for i in range(20):
                w.panel(s, T+.95+i, 1.5, .1, "aa9e8a", .1)


def belts(m, ring):
    for z, h, out, paint in ((T-.35, .5, .3, TRIM), (T+13.05, .32, .3, BAND),
                             (T+13.37, .4, .62, TRIM)):
        lip = grow(out)
        m.sides(ring, z, lip, z+.06, paint)
        m.sides(lip, z+.06, lip, z+h, paint)
        m.sides(lip, z+h, ring, z+h+.05, paint)


def grow(t):
    return [(-L-t, -D-t), (L+t, -D-t), (L+t, D+t), (-L-t, D+t)]


def column(m, w, s, out, r=.62):
    n = 14 if m.detail else 7
    x, y = w.xy(s, out)
    w.box(s, T, 1.75, 1.7, 1.3, STONE, out)
    if m.detail:
        m.column(x, y, T+1.3, r+.2, .32, TRIM, n)
    m.column(x, y, T+1.6, r, 9.75, TRIM, n, r*.85, cap=False)
    w.box(s, T+11.3, 1.62, 1.35, .42, TRIM, out)
    if m.detail:
        for i in (-1, 1):   # simplified volutes
            a, b = w.pt(s+i*.68, T+11.28, out-.66), w.pt(s+i*.68, T+11.28, out+.72)
            m.beam(a, b, .29, TRIM, 8)
            q = [w.pt(s+i*.68+.29*cos(j*pi/4), T+11.28+.29*sin(j*pi/4), out+.72)
                 for j in range(8)]
            for j in range(1, 7):
                m.tri(q[0], q[j], q[j+1], TRIM)


def entablature(m, w, s, width, out):
    """Reaches from inside the wall to its outer face."""
    w.box(s, T+11.72, width, out, 1.2, TRIM, out/2)
    w.box(s, T+12.92, width+.5, out+.3, .36, BAND, out/2+.15)
    w.box(s, T+13.28, width+1.1, out+.65, .52, TRIM, out/2+.32)
    if m.detail:
        for i in range(int(width/.62)):
            w.panel(s-width/2+.35+i*.62, T+12.98, .27, .22, "91856f", out+.34)


def long_side(m, w, north):
    side = 2 if north else 0
    mid = w.length/2
    for k, x in enumerate(BAYS):
        s = mid+x
        central = 4 <= k <= 8
        pair = k in (4, 6, 8)
        arched(m, w, s, k, side, 2.35, north and k in (5, 6, 7))
        upper(m, w, s, k, side, pair, central)
        if m.detail and central:
            for i in (-1, 1):
                ornament(w, s+i*1.5, T+7.75, .28, 8)
                if not pair:
                    ornament(w, s+i*1.42, T+10.3, .4, 4)
    # Banded strips continue the order through the upper two floors.
    for x in ORDER:
        w.panel(mid+x, T+13.8, 1.15, 6.6, STONE, .08)
    if north:
        for x in (-12.7, 12.7):
            w.box(mid+x, T, 1.35, .5, 11.75, STONE, .2)
        for x in ORDER[1:5]:
            column(m, w, mid+x, 1.55)
        entablature(m, w, mid, 17.2, 2.3)
        for x in (-10.9, 10.9):
            w.box(mid+x, T+11.72, 4.7, .6, 1.3, TRIM, .28)
    else:
        for x in ORDER:
            column(m, w, mid+x, .48, .56)
        entablature(m, w, mid, 26.7, 1.05)
        for k, x in enumerate(BAYS):   # street-level windows
            sash(m, w, mid+x, 1.55, 1.35, 1.75, pane(5, k, side))


def short_side(m, w, west):
    side = 3 if west else 1
    mid = w.length/2
    for k, x in enumerate((-4.9, 0, 4.9)):
        arched(m, w, mid+x, k, side, 2.35 if k == 1 else 1.65)
        upper(m, w, mid+x, k, side, k == 1, False)
    if west:   # theatre door on Broadway
        if m.detail:
            w.arch(mid, -.4, 2.9, 4.05, TRIM, .07, 8)
            w.arch(mid, -.3, 2.05, 3.5, DOOR, .14, 8)
        w.panel(mid, .1, 1.5, 1.9, ROOM, .2)
        for i in (-1, 1):
            sash(m, w, mid+i*4.9, 1.1, 1.3, 1.9, PANE)
            x, y = w.xy(mid+i*1.95, .55)
            if m.detail:
                m.beam(w.pt(mid+i*1.95, 1.8, 0), (x, y, 1.95), .06, DOOR, 4)
                m.column(x, y, 1.95, .13, .5, lit("ffd48f"), 6, .22, "2f2b27")
            m.light(x, y, 2.2, 4, "ffc37d")


def dormer(m, at, turn, half):
    """Hooded copper dormer whose body meets the roof along its real slope."""
    front = half-2.35
    c, s = cos(turn), sin(turn)
    def pt(u, v, z):
        # u across the face, v outward from the ridge
        return (at[0]+u*c+v*s, at[1]+u*s-v*c, z)
    foot = E+(half-front)*SLOPE-.15
    n = 6 if m.detail else 2
    prof = [(1.18, foot), (1.18, 28.35)]
    prof += [(1.18*cos(pi*i/n), 28.35+.78*sin(pi*i/n)) for i in range(1, n)]
    prof += [(-1.18, 28.35), (-1.18, foot)]
    back = [half-(z-E)/SLOPE for _, z in prof]
    for i in range(len(prof)-1):
        (a, za), (b, zb) = prof[i], prof[i+1]
        m.quad(pt(a, front, za), pt(a, back[i], za), pt(b, back[i+1], zb),
               pt(b, front, zb), COPPER)
    for i in range(1, len(prof)-1):
        m.tri(pt(*[prof[0][0], front], prof[0][1]), pt(prof[i][0], front, prof[i][1]),
              pt(prof[i+1][0], front, prof[i+1][1]), VERDI)
    for u in (-.46, .46):
        f = front+.06
        m.quad(pt(u-.37, f, 27.4), pt(u+.37, f, 27.4), pt(u+.37, f, 28.45),
               pt(u-.37, f, 28.45), PANE)


def roof(m, ring):
    # Limestone cornice, copper gutter, then an even hip on all four sides.
    a, b, c = grow(.35), grow(OVER), grow(OVER+.12)
    m.sides(ring, E-1.15, a, E-1.1, BAND)
    m.sides(a, E-1.1, a, E-.65, BAND)
    m.sides(a, E-.65, b, E-.5, TRIM)
    m.sides(b, E-.5, b, E-.12, TRIM)
    m.sides(b, E-.12, c, E-.08, VERDI)
    m.sides(c, E-.08, c, E+.2, VERDI)
    m.sides(c, E+.2, b, E+.2, VERDI)
    m.sides(b, E+.2, grow(OVER-.4), E+.4*SLOPE, VERDI)
    e = L-D
    p, q = (-e, 0, R), (e, 0, R)
    v = [(*k, E) for k in b]
    m.quad(v[0], v[1], q, p, COPPER)
    m.tri(v[1], v[2], q, COPPER)
    m.quad(v[2], v[3], p, q, COPPER)
    m.tri(v[3], v[0], p, COPPER)
    if m.detail:
        m.beam(p, q, .12, VERDI, 5)
        for k, end in ((0, p), (1, q), (2, q), (3, p)):
            m.beam(v[k], end, .1, VERDI, 4)
        for w in m.walls(a):   # modillions below the eave
            for i in range(int(w.length/.95)):
                w.panel(.45+i*.95, E-1.02, .42, .3, "988c76", .05)
        for w in m.walls(c):   # small cresting tabs along the gutter
            for i in range(int(w.length/3.1)+1):
                w.box(min(.2+i*3.1, w.length-.2), E+.18, .34, .12, .3, VERDI, -.08)
    for x in (-18.6, -9.3, 0, 9.3, 18.6):
        dormer(m, (x, 0), 0, D+OVER)
        dormer(m, (x, 0), pi, D+OVER)
    for turn in (pi/2, -pi/2):
        dormer(m, (0, 0), turn, L+OVER)
    for x in (-4.75, 4.75):
        m.box(x, 5.3, 27, 2.3, 1.7, 4.4, brick("85594b"), bottom=False)
        m.box(x, 5.3, 31.4, 2.6, 2, .4, BAND)
        if m.detail:
            for i in (-.6, .6):
                m.box(x+i, 5.3, 31.8, .6, .8, .1, "39352f", bottom=False)
    m.box(1, 1.6, 29.4, 1, 1, 1.05, "5d5148", bottom=False)


def balustrade(m, a, b):
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, T, w.length, .34, .2, TRIM)
    w.box(s, T+.84, w.length, .4, .16, TRIM)
    posts = max(1, round(w.length/4.4))
    for i in range(posts+1):
        w.box(min(max(i*w.length/posts, .25), w.length-.25), T, .5, .5, 1.12, TRIM)
    if m.detail:
        n = round(w.length/.62)
        for i in range(n):
            m.column(*w.xy((i+.5)*w.length/n, 0), T+.2, .11, .64, TRIM, 4, cap=False)


def terrace(m):
    """A narrow strip of the upper campus, with steps down to the map ground."""
    y0, y1 = D, 13.7
    m.prism([(-31, y0), (31, y0), (31, y1), (-31, y1)], -1.5, T, GRANITE,
            cap=pavers("a06a59"))
    for i in range(2):
        m.box(0, D+1.5-.2*i, T+.16*i, 17.8-.4*i, 3-.4*i, .16, BAND, bottom=False)
    n = 14 if m.detail else 5
    for i in range(n):
        top = T*(1-(i+1)/(n+1))
        run = 5/n
        m.box(0, y1+(i+.5)*run, -1.2, 10.4, run, top+1.2, BAND, bottom=False)
    for x in (-5.5, 5.5):
        m.prism([(x-.3, y1), (x+.3, y1), (x+.3, y1+5.1), (x-.3, y1+5.1)],
                -1.2, .9, GRANITE)
        for s in (x-.3, x+.3):
            q = [(s, y1, .9), (s, y1+5.1, .9), (s, y1, T+.3)]
            m.tri(*(q if s > x else q[::-1]), GRANITE)
        m.quad((x-.3, y1, T+.3), (x-.3, y1+5.1, .9), (x+.3, y1+5.1, .9),
               (x+.3, y1, T+.3), TRIM)
    balustrade(m, (31, y1-.25), (5.8, y1-.25))
    balustrade(m, (-5.8, y1-.25), (-31, y1-.25))
    balustrade(m, (-30.75, y1-.5), (-30.75, D+.3))
    balustrade(m, (30.75, D+.3), (30.75, y1-.5))
    for x in (-7.65, -2.6, 2.6, 7.65):   # globe lamps beside the doors
        if m.detail:
            m.column(x, D+.42, T+3.45, .2, .4, lit("ffe0ad"), 8)
    for x in (-5.2, 0, 5.2):
        m.light(x, D+2.2, T+2.6, 5, "ffc988")


def link(m):
    """Low skylit block between the east end and Low Plaza."""
    m.box(L+2.3, -3.1, -1.5, 4.6, 9.6, T+1.5, GRANITE, bottom=False)
    for y in (-5.5, -.7):
        m.box(L+2.4, y, T, 3.2, 3.6, .35, "8f938d", bottom=False,
              top=glass("6f858c"))


def build(m):
    ring = grow(0)
    m.prism(grow(.12), -1.5, T-.35, GRANITE, cap=False)
    m.prism(ring, T-.35, E, BRICK, cap=False)
    belts(m, ring)
    south, east, north, west = m.walls(ring)
    for w in (south, east, north, west):
        corners(m, w)
    long_side(m, south, False)
    long_side(m, north, True)
    short_side(m, east, False)
    short_side(m, west, True)
    roof(m, ring)
    terrace(m)
    link(m)
