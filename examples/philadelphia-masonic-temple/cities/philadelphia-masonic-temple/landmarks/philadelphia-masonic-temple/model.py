"""The Masonic Temple at 1 North Broad Street, Philadelphia.

Local +X runs east along Filbert Street and -X faces Broad Street.
"""
from math import cos, pi, sin

import mapbox_earcut as earcut
import numpy as np

from art import ashlar, brick, glass, metal, rectangle, standing_seam, warm

PLACE = dict(name="Masonic Temple", at=[-75.1626583, 39.95360692],
             group="attraction", angle=-9.3, view=[-6, -2, 25, 18.62, 58, 42],
             detail=60,
             replace=[[(-37.4, -23.6), (36.6, -23.2), (36.6, 23), (-37.2, 23.2),
                       (-37.2, 5.2), (-41.2, 5.2), (-41.2, -4.6), (-37.4, -4.6)]],
             lot=dict(ground=[-42.4, -25, 37.2, 23.25], surface="plaza"))

STONE = ashlar("cbc4b4")
ROUGH = ashlar("c0baac")
TRIM = "dcd6c8"
SHADE = "a69f91"
PORCH = "b0a99b"
CARVED = "938c80"
PANE = glass("3c4850")
DOOR = "47372c"
ROOF = standing_seam("b3bdb9")
IRON = metal("3b3e3f")

EAVE, RIDGE = 27.2, 37.4
PITCH = (RIDGE-EAVE)/22.3
SOUTH = [-23.7, -18.1, -12.5, -6.9, -1.2, 3, 11, 16.8, 23.1, 29.4, 35.4]
NORTH = [35.4, 29.3, 23.3, 15.1, 9.6, 4.2, -1.3, -9.4, -14.2, -19, -23.8, -28.6]


def occupied(face, bay, floor):
    return (face*7+bay*5+floor*11+bay*floor*3) % 13 < 3


def sheet(m, ring, height, tint):
    """A roof plane from a plan outline and a height function."""
    xy = np.array(ring, dtype=np.float64)
    for i, j, k in earcut.triangulate_float64(xy, np.array([len(ring)], np.uint32)).reshape(-1, 3):
        m.tri(*[(*ring[n], height(*ring[n])) for n in (i, j, k)], tint)


def arch(w, s, z, width, h, tint, out, n):
    w.arch(s, z, width, h, tint, out, n)


def opening(m, w, s, z, width, h, lit=False, trim=TRIM, tracery=False, n=8, frame=.32):
    """Round-headed window. The raised surround reads as a deep stone reveal."""
    pane = warm("7f7a69") if lit else PANE
    if not m.detail:
        if lit or width > 1.2:
            arch(w, s, z, width, h, pane, .08, 3)
        return
    arch(w, s, z, width, h, pane, .06, n)
    r, spring = width/2, z+h-width/2
    path = [(s+r, z)]+[(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]+[(s-r, z)]
    q = r+frame
    outer = [(s+q, z)]+[(s+q*cos(pi*i/n), spring+q*sin(pi*i/n)) for i in range(n+1)]+[(s-q, z)]
    for (a, b), (c, d) in zip(zip(path, path[1:]), zip(outer, outer[1:])):
        m.quad(w.pt(*a, .24), w.pt(*c, .24), w.pt(*d, .24), w.pt(*b, .24), trim)
        if width > 1.2:
            m.quad(w.pt(*a, .06), w.pt(*a, .24), w.pt(*b, .24), w.pt(*b, .06), SHADE)
    if width > 1.2:
        w.box(s, z-.28, width+2*frame+.3, .5, .28, trim, .1)
        w.panel(s, z+(spring-z)*.52, width, .11, SHADE, .1)
        w.panel(s, spring-.08, width, .16, trim, .1)
    if tracery:
        for i in range(3):
            a = pi*i/3
            m.wire(w.pt(s-r*.8*cos(a), spring+.35*r+r*.55*sin(a), .13),
                   w.pt(s+r*.8*cos(a), spring+.35*r-r*.55*sin(a), .13), .05, trim)


def wheel(m, w, s, z, r):
    n = 14 if m.detail else 8
    def at(i, q, out):
        return w.pt(s+q*cos(2*pi*i/n), z+q*sin(2*pi*i/n), out)
    for i in range(n):
        m.quad(at(i, r, .2), at(i, r*1.35, .2), at(i+1, r*1.35, .2), at(i+1, r, .2), TRIM)
        m.tri(w.pt(s, z, .1), at(i, r, .1), at(i+1, r, .1), PANE)
    if m.detail:
        for i in range(0, n, 2):
            m.wire(at(i, 0, .16), at(i, r, .16), .07, TRIM)


def band(m, ring_box, z, h, grow, tint=TRIM):
    x, y, w, d = ring_box
    m.box(x, y, z, w+2*grow, d+2*grow, h, tint)


def corbels(m, w, a, b, z=24):
    """Hanging arcade, string course and pierced frieze under the cornice."""
    if not m.detail:
        w.panel((a+b)/2, z+1.55, b-a, .5, SHADE, .06)
        return
    n = max(3, round((b-a)/1.1))
    w.box((a+b)/2, z+.75, b-a, .5, .3, TRIM, .12)
    for i in range(n):
        s = a+(b-a)*(i+.5)/n
        w.panel(s, z, .34, .75, TRIM, .3)
        w.panel(s, z+1.45, .36, .72, SHADE, .06)


def pier(m, w, s, broad=1.5, top=23.9):
    w.box(s, 0, broad+.2, 1.7, 10.1, STONE, .05, TRIM)
    if m.detail:
        w.box(s, 10.1, broad+.4, 1.9, .7, TRIM, .05)
    w.box(s, 10.8, broad-.3, 1.1, top-10.8, STONE, 0)
    if m.detail:
        x, y = w.xy(s, .62)
        base = rectangle(x, y, .85, .6, w.angle)
        m.prism(base, 10.8, 12.4, TRIM, cap=False, roof=rectangle(x, y, .06, .06, w.angle))


def pinnacle(m, x, y, z, r, shaft, spire, tint=STONE, n=8, slots=True):
    """Octagonal shaft, moulded collar and banded stone spire."""
    n = n if m.detail else 5
    m.column(x, y, z, r, shaft, tint, n, cap=False, phase=pi/8)
    m.column(x, y, z+shaft, r*1.24, r*.3, TRIM, n, cap=None if m.detail else False, phase=pi/8)
    if m.detail:
        m.column(x, y, z+shaft-r*.16, r, r*.18, TRIM, n, r*1.24, cap=False, phase=pi/8)
    base = z+shaft+r*.3
    m.column(x, y, base, r*1.05, spire*.88, TRIM, n, r*.13, cap=False, phase=pi/8)
    m.column(x, y, base+spire*.88, r*.2, spire*.12, TRIM, 5, .03, cap=False)
    if m.detail:
        for t in (.25, .5):
            m.column(x, y, base+spire*.88*t, r*(1.13-.92*t), spire*.035, SHADE, n, r*(1.08-.92*t), cap=False, phase=pi/8)
        if slots:
            for i in range(8):
                a = pi*i/4
                c, s = cos(a), sin(a)
                q, h = r*.945, r*.15
                lo, hi = z+shaft*.6, z+shaft*.93
                m.quad((x+q*c+h*s, y+q*s-h*c, lo), (x+q*c-h*s, y+q*s+h*c, lo),
                       (x+q*c-h*s, y+q*s+h*c, hi), (x+q*c+h*s, y+q*s-h*c, hi), CARVED)


def gable(m, w, s, z, width, h, depth, back=None, tint=STONE):
    """Stone gable with raised copings. back is the length of a metal roof."""
    f, r = .35, -depth
    a, b, c = (s-width/2, z), (s+width/2, z), (s, z+h)
    m.tri(w.pt(*a, f), w.pt(*b, f), w.pt(*c, f), tint)
    m.tri(w.pt(*b, r), w.pt(*a, r), w.pt(*c, r), tint)
    for p, q in ((b, c), (c, a)):
        m.quad(w.pt(*p, f), w.pt(*p, r), w.pt(*q, r), w.pt(*q, f), TRIM)
    if m.detail:
        m.beam(w.pt(*a, f), w.pt(*c, f+.05), .2, TRIM, 4)
        m.beam(w.pt(*b, f), w.pt(*c, f+.05), .2, TRIM, 4)
    if back:
        m.tri(w.pt(*b, r), w.pt(s, z-.4, -back), w.pt(s, z+h-.5, r), ROOF)


def balustrade(m, w, a, b, z, out=0, h=1.15):
    if not m.detail:
        w.box((a+b)/2, z, b-a, .3, h, TRIM, out)
        return
    w.box((a+b)/2, z, b-a, .4, .25, TRIM, out)
    w.box((a+b)/2, z+h-.25, b-a, .45, .25, TRIM, out)
    n = max(2, round((b-a)/.75))
    for i in range(n+1):
        w.box(a+(b-a)*i/n, z+.25, .2, .22, h-.5, TRIM, out, False)


def balcony(m, w, s, width):
    w.box(s, 10.35, width, 1.35, .45, TRIM, .65)
    if m.detail:
        for t in (-.38, -.13, .13, .38):
            w.box(s+t*width, 9.35, .32, .95, 1, SHADE, .45)
    balustrade(m, w, s-width/2, s+width/2, 10.8, 1.2, 1.2)


def base(m):
    m.box(.4, 0, 0, 71.7, 45.2, 1.9, SHADE, top=TRIM, bottom=False)
    m.box(.4, 0, 1.9, 71, 44.6, 24.7, STONE, top=False, bottom=False)
    band(m, (.4, 0, 71, 44.6), 9.8, .55, .25)
    if m.detail:
        band(m, (.4, 0, 71, 44.6), 11, .3, .14)
    band(m, (.4, 0, 71, 44.6), 26.5, .62, .62)


def roof(m):
    """Seamed hip. The Broad Street pavilion carries the long slopes forward."""
    def long(x, y):
        return RIDGE-abs(y)*PITCH
    west, east = -34.6, 35.4
    k, brk = 7.3, -34.6+(22.3-7.3)*.914
    for f in (-1, 1):
        ring = [(west, 22.3*f), (east, 22.3*f), (15.5, 0), (-27, 0), (-33.6, k*f), (brk, k*f)]
        sheet(m, ring if f < 0 else ring[::-1], long, ROOF)
        ring = [(west, 22.3*f), (brk, k*f), (west, k*f)]
        sheet(m, ring if f < 0 else ring[::-1], lambda x, y: EAVE+(x-west)*PITCH/.914, ROOF)
        z = long(0, k)
        side = [(west, k*f, EAVE), (brk, k*f, z), (west, k*f, z)]
        m.tri(*(side if f < 0 else side[::-1]), STONE)
    z = long(0, k)
    m.tri((-33.6, k, z), (-33.6, -k, z), (-27, 0, RIDGE), ROOF)
    m.tri((east, -22.3, EAVE), (east, 22.3, EAVE), (15.5, 0, RIDGE), ROOF)
    if m.detail:
        m.wire((-27, 0, RIDGE+.04), (15.5, 0, RIDGE+.04), .09, TRIM)
    # Central shaft house, two chimneys and paired ventilators.
    m.box(18.3, .2, 34.8, 3.9, 4.2, 3.9, metal("c1c7c1"), top=False, bottom=False)
    m.prism(rectangle(18.3, .2, 4.3, 4.6), 38.7, 39.9, ROOF, roof=rectangle(18.3, .2, .1, .1))
    m.box(-17.6, 5, 34.2, 5, 1.6, 4.6, STONE, top=TRIM, bottom=False)
    m.box(-19, 5, 38.8, 1.7, 1.7, .8, metal("a7afab"), bottom=False)
    m.box(-17.6, -4.6, 34.4, 2.9, 1.7, 4.4, brick("9d7464"), top=SHADE, bottom=False)
    for y in (4.4, -3.7):
        m.box(-4.3, y, 34.8, 3.3, 1.8, 1.9, metal("aab2ae"), top=metal("8b9591"), bottom=False)
    if m.detail:
        for x in (-19.2, -17.6, -16):
            m.box(x, -4.6 if x == -17.6 else 5, 38.8, .7, .7, .35, brick("8b6254"), bottom=False)


def roof_wing(m, x, y, dx, dy, width, wall_z, top, reach):
    """Triangular metal roof behind a parapet gable."""
    px, py = -dy, dx
    a = (x+px*width/2, y+py*width/2, wall_z)
    b = (x-px*width/2, y-py*width/2, wall_z)
    c = (x, y, top)
    d = (x+dx*reach, y+dy*reach, top-.4)
    m.tri(a, c, d, ROOF)
    m.tri(b, d, c, ROOF)


def south(m):
    w = m.wall((-35.1, -22.3), (35.9, -22.3))
    # Slightly raised pavilion wall and three gables.
    m.box(7.8, -21.6, 0, 18, 2.4, 26.5, STONE, top=False, bottom=False)
    m.box(7.8, -21.6, 9.76, 18.4, 2.9, .63, TRIM)
    m.box(7.8, -21.6, 26.46, 18.7, 3.6, .8, TRIM)
    front = m.wall((-35.1, -22.8), (35.9, -22.8))
    off = 35.1
    left = [v for v in SOUTH if v < -1]
    right = [v for v in SOUTH if v > 16]
    for bays, wall, special, tag in ((left, w, (), 1), ([-1.2, 3, 11, 16.8], front, (1,), 2), (right, w, (), 3)):
        for i, (a, b) in enumerate(zip(bays, bays[1:])):
            c, wide = (a+b)/2+off, i in special
            door = tag == 1 and i == 0
            for j, t in enumerate((-1.25, 1.25) if wide else (0,)):
                if not door:
                    opening(m, wall, c+t, 2.9, 1.65, 4.7, occupied(tag, i+j, 0))
                opening(m, wall, c+t, 12.5, 1.75, 6.2, occupied(tag, i+j, 1), tracery=True)
            n = 5 if wide else 2
            for j in range(n):
                opening(m, wall, c+(j-(n-1)/2)*1.15, 20.9, .72, 2.25, occupied(tag, i, 2) and j < 2, n=5, frame=.2)
            if m.detail:
                wall.box(c, 20.6, n*1.15+.5, .4, .25, TRIM, .1)
                if not door:
                    wall.panel(c, .75, 1.15, .7, IRON, .45)
            corbels(m, wall, a+off+.75, b+off-.75)
        for v in bays:
            if tag == 2 or v not in (-1.2, 16.8, SOUTH[0]):
                pier(m, wall, v+off, 1.4)
    # Filbert Street door.
    s = -20.9+off
    w.box(s, 0, 4.4, 2, 6.2, STONE, .5, False)
    gable(m, m.wall((-35.1, -23.45), (35.9, -23.45)), s, 6.2, 4.9, 3.2, 1.4)
    door = m.wall((-35.1, -23.8), (35.9, -23.8))
    door.arch(s, .1, 2.9, 5.6, CARVED, .06, 8 if m.detail else 4)
    door.arch(s, .1, 1.9, 4.6, DOOR, .14, 8 if m.detail else 4)
    m.light(*door.xy(s, .8), 3, 5, "ffcd8c")

    gable(m, front, 7+off, 27.2, 7, 9.8, 1.7)
    roof_wing(m, 7, -21.2, 0, 1, 7, 27.2, 36.3, 17.5)
    fw = m.wall((-35.1, -23.15), (35.9, -23.15))
    if m.detail:
        opening(m, fw, 7+off, 32.5, .8, 1.6, n=5, frame=.18)
    wheel(m, fw, 7+off, 29.7, 1.35)
    for x in (.9, 13.9):
        gable(m, front, x+off, 27.2, 4, 5, 1.7, None)
        opening(m, fw, x+off, 28, .85, 1.9, n=5, frame=.18)
    for x in (3, 11):
        m.column(x, -23.1, 21.6, .2, 1.6, STONE, 8, .95, cap=False, phase=pi/8)
        pinnacle(m, x, -23.1, 23.2, .95, 8.6, 3.5)
    for x in (-1.5, 16.9):
        pinnacle(m, x, -23, 25.5, .52, 3.5, 2.2, slots=False)
    # Corbelled tourelle at Filbert and Juniper.
    m.column(35.2, -21.5, 22.7, .25, 2.5, STONE, 8, 1.35, cap=False, phase=pi/8)
    pinnacle(m, 35.2, -21.5, 25.2, 1.35, 4, 2.7)


def east(m):
    w = m.wall((35.9, -22.3), (35.9, 22.3))
    m.box(35.5, .6, 0, 2.2, 11.4, 31.2, ROUGH, top=False, bottom=False)
    m.box(35.5, .6, 9.74, 2.7, 11.8, .67, TRIM)
    m.box(35.5, .6, 26.44, 3, 11.8, .5, TRIM)
    front = m.wall((36.6, -22.3), (36.6, 22.3))
    mid = 22.9
    for side, c in ((0, 8.5), (1, 37)):
        for j, t in enumerate((-2.2, 2.2)):
            opening(m, w, c+t, 2.9, 1.8, 4.7, occupied(5+side, j, 0))
            opening(m, w, c+t, 12.5, 1.9, 6, occupied(5+side, j, 1))
        for j in range(6):
            opening(m, w, c+(j-2.5)*1.45, 20.7, .85, 2.5, occupied(5+side, 0, 2) and j in (1, 2), n=5, frame=.2)
        corbels(m, w, c-5.7, c+5.7)
    for s in (1.1, 43.5):
        pier(m, w, s, 1.6)
    opening(m, front, mid, 12.5, 2.1, 6.4, tracery=True)
    for j in range(4):
        opening(m, front, mid+(j-1.5)*1.3, 20.7, .8, 2.4, n=5, frame=.2)
    corbels(m, front, mid-4.4, mid+4.4)
    gable(m, front, mid, 31.2, 10.2, 6.1, 1.8, None, ROUGH)
    roof_wing(m, 34.9, .6, -1, 0, 9.4, 31, 36.7, 16)
    for y in (-4.1, 5.3):
        m.quad(*([(24.5, y, 30.6), (34.6, y, 26.9), (34.6, y, 31), (24.5, y, 31)][::1 if y < 0 else -1]), STONE)
    wheel(m, front, mid, 29.2, 1.7)
    # Juniper Street door, with a blank roundel.
    s = mid
    front.box(s, 0, 5, 1.2, 6.6, ROUGH, -.1, False)
    d = m.wall((37.1, -22.3), (37.1, 22.3))
    gable(m, m.wall((36.75, -22.3), (36.75, 22.3)), s, 6.6, 5.6, 4, 1.2, None, ROUGH)
    d.arch(s, .1, 3.3, 6.1, TRIM, .1, 8 if m.detail else 4)
    d.arch(s, .1, 2.1, 4.8, DOOR, .2, 8 if m.detail else 4)
    m.light(*d.xy(s, .5), 3, 4.6, "ffcd8c")
    for y in (-5.6, 6.9):
        m.box(35.4, y, 0, 3.1, 2.7, 10.4, ROUGH, top=TRIM, bottom=False)
        m.box(35.3, y, 10.4, 2.7, 2.4, 17.4, ROUGH, top=False, bottom=False)
        m.box(35, y, 27.6, 4, 3.9, .7, TRIM)
        pinnacle(m, 34.5, y, 28.3, 1.85, 7.6, 5.5)


def north(m):
    w = m.wall((35.9, 22.3), (-35.1, 22.3))
    for i, (a, b) in enumerate(zip(NORTH, NORTH[1:])):
        c = 35.9-(a+b)/2
        wide = i in (2, 6)
        for j, t in enumerate((-1.35, 1.35) if wide else (0,)):
            opening(m, w, c+t, 2.9, 1.65, 4.6, occupied(8, i+j, 0))
            opening(m, w, c+t, 12.5, 1.7, 6, occupied(8, i+j, 1), tracery=i % 2 == 0)
        n = 4 if wide else 2
        for j in range(n):
            opening(m, w, c+(j-(n-1)/2)*1.15, 20.9, .72, 2.2, occupied(8, i, 2) and j < 2, n=5, frame=.2)
        corbels(m, w, 35.9-a+.7, 35.9-b-.7)
        pier(m, w, 35.9-a+(.3 if not i else 0), 1.3)
    c = 35.9+5.4
    m.box(-5.4, 22.1, 25.6, 8, 1.6, 1.8, STONE, top=TRIM)
    gable(m, m.wall((35.9, 22.55), (-35.1, 22.55)), c, 27.3, 7.4, 7.9, 1.6)
    n = m.wall((35.9, 22.9), (-35.1, 22.9))
    opening(m, n, c, 28.3, 1.9, 3.1, frame=.25)
    m.tri((-1.7, 21, 27.3), (-5.4, 20.9, 34.8), (-5.4, 15.4, 30.6), TRIM)
    m.tri((-9.1, 21, 27.3), (-5.4, 15.4, 30.6), (-5.4, 20.9, 34.8), TRIM)
    for x, h in ((-9.3, 35), (-1.4, 34.2)):
        m.column(x, 22.5, 22.3, .2, 1.5, STONE, 8, .85, cap=False, phase=pi/8)
        pinnacle(m, x, 22.5, 23.8, .85, h-27.1, 3)


def west(m):
    k = 7.4
    m.box(-34.9, 0, 0, 3.5, 2*k, 34.1, STONE, top=ROOF, bottom=False)
    f = m.wall((-36.65, k), (-36.65, -k))
    c = k
    m.box(-34.9, 0, 26.42, 4.7, 2*k+.8, .74, TRIM)
    m.box(-34.95, 0, 33.6, 4.5, 2*k+.7, .62, TRIM)
    for s in (.75, 2*k-.75):
        f.box(s, 0, 1.9, 1.5, 10.2, STONE, .1, TRIM)
        f.box(s, 10.2, 2.1, 1.6, .6, TRIM, .1)
        f.box(s, 10.8, 1.45, .9, 15.6, STONE, .1, False)
        f.box(s, 27.16, 1.6, .9, 6.45, STONE, .1)
    # Great stair window and its nested carved arches.
    n = 14 if m.detail else 6
    f.arch(c, 11.2, 7, 11.3, TRIM, .1, n)
    f.arch(c, 11.2, 5.9, 10.4, CARVED, .17, n)
    f.arch(c, 11.2, 4.9, 9.7, TRIM, .24, n)
    f.arch(c, 11.6, 3.1, 7.6, warm("77735f"), .31, 10 if m.detail else 5)
    if m.detail:
        for t in (-2.7, -2.1, 2.1, 2.7):
            x, y = f.xy(c+t, .42)
            m.column(x, y, 11.2, .19, 6.3, TRIM, 6)
            m.box(x, y, 17.5, .55, .55, .35, SHADE)
        f.panel(c, 11.6, .14, 6.1, TRIM, .38)
        for z in (13.6, 17.4):
            f.panel(c, z, 3.1, .16, TRIM, .38)
        for s in (2.3, 12.5):
            for i in range(10):
                p, q = 2*pi*i/10, 2*pi*(i+1)/10
                m.tri(f.pt(s, 21.6, .14), f.pt(s+.55*cos(p), 21.6+.55*sin(p), .14),
                      f.pt(s+.55*cos(q), 21.6+.55*sin(q), .14), TRIM)
    corbels(m, f, 1.6, 2*k-1.6)
    for i in range(5):
        opening(m, f, c+(i-2)*2.3, 28.6, 1.05, 2.8, i == 3, n=6, frame=.42)
    if m.detail:
        f.box(c, 28.2, 12.2, .45, .3, TRIM, .1)
    # Parapet with a stepped central aedicule and two small corner ones.
    crown = m.wall((-36.2, k), (-36.2, -k))
    balustrade(m, crown, 1.7, 4.6, 34.2)
    balustrade(m, crown, 10.2, 13.1, 34.2)
    for t in (-2, 2):
        crown.box(c+t, 34.2, 1.6, 1.3, 4, STONE, -.3, TRIM)
        crown.arch(c+t, 34.9, .8, 2.3, CARVED, .42, 6 if m.detail else 3)
    crown.box(c, 34.2, 2.5, 1.4, 4.5, STONE, -.3, False)
    crown.arch(c, 34.9, 1.35, 3.9, CARVED, .5, 8 if m.detail else 4)
    gable(m, m.wall((-36.25, k), (-36.25, -k)), c, 38.7, 2.9, 2.7, 1.1)
    for s in (.8, 2*k-.8):
        crown.box(s, 34.2, 1.25, 1.4, 1.7, STONE, -.2)
        if m.detail:
            crown.panel(s, 34.5, .6, 1.3, CARVED, .54)
        gable(m, crown, s, 35.9, 1.7, 1.5, 1)

    # Quieter bays between the pavilion and towers.
    side = m.wall((-35.1, 22.3), (-35.1, -22.3))
    for y, wide in ((10.4, 3.3), (-9.1, 2)):
        s = 22.3-y
        opening(m, side, s, 2.9, 1.35, 4.6, y < 0, frame=.25)
        opening(m, side, s, 12.5, 1.35, 6.1, y > 0, tracery=True, frame=.25)
        for t in (-.5, .5):
            opening(m, side, s+t, 20.9, .65, 2.2, n=5, frame=.16)
        corbels(m, side, s-wide/2, s+wide/2)
        balcony(m, side, s, wide)
    g = m.wall((-35.35, 22.3), (-35.35, -22.3))
    gable(m, g, 22.3-10.4, 27.1, 5, 7, 1.4)
    wheel(m, m.wall((-35.7, 22.3), (-35.7, -22.3)), 22.3-10.4, 29.7, .75)

    # Dark carved porch.
    m.box(-39, .3, 0, 4.4, 9.4, 9.9, PORCH, top=PORCH, bottom=False)
    m.box(-39.05, .3, 9.9, 5, 10.1, .8, TRIM)
    p = m.wall((-41.2, 5), (-41.2, -4.4))
    pc = 4.7
    if m.detail:
        # Diaper work, reduced to a plain lattice.
        for d in (-1, 1):
            for a, za, b, zb in ((4.4, 9.6, 3.2, 8.2), (3.3, 9.6, 2.5, 8.7), (4.4, 8.3, 3.8, 7.5),
                                 (2.2, 9.6, 4.4, 7.1), (3.3, 9.6, 4.4, 8.3), (1.5, 9.6, 1.9, 9.1)):
                m.wire(p.pt(pc+d*a, za, .06), p.pt(pc+d*b, zb, .06), .05, TRIM)
    n = 14 if m.detail else 6
    for i, (width, h, tint) in enumerate(((8, 8.6, TRIM), (7, 7.9, CARVED), (6.1, 7.3, TRIM), (5.2, 6.7, CARVED),
                                         (4.3, 6.1, TRIM), (3.4, 5.5, "524a42"))):
        if m.detail or i in (0, 1, 2, 5):
            p.arch(pc, .1, width, h, tint, .1+i*.05, n)
    p.arch(pc, .1, 2, 4.4, DOOR, .42, 8 if m.detail else 4)
    if m.detail:
        for t in (-3.75, -3.2, -2.65, -2.1, 2.1, 2.65, 3.2, 3.75):
            x, y = p.xy(pc+t, .5)
            m.column(x, y, .7, .2, 3.4, PORCH, 6, cap=False)
            m.box(x, y, 4.1, .5, .5, .45, TRIM)
            m.box(x, y, .1, .52, .52, .6, SHADE)
        for a, b in (((-41.2, -4.4), (-36.8, -4.4)), ((-36.8, 5), (-41.2, 5))):
            q = m.wall(a, b)
            q.arch(2.2, .8, 2.8, 5.6, TRIM, .06, 8)
            q.arch(2.2, .8, 1.8, 4.6, CARVED, .13, 8)
    balustrade(m, p, .2, 9.2, 10.7, 0, 1.3)
    for a, b in (((-41.2, -4.4), (-37, -4.4)), ((-37, 5), (-41.2, 5))):
        balustrade(m, m.wall(a, b), .2, 4, 10.7, 0, 1.3)
    m.light(-41.8, .3, 3.4, 7, "ffc987")
    for y in (-3.9, 4.5):
        m.light(-41.9, y, 3.9, 2.4, "ffcf92", m.detail)
    # Angled flagpole over the porch.
    a, b = (-37, -4.9, 17), (-41.1, -4.9, 21.6)
    m.beam(a, b, .07, IRON, 4)
    for i in range(5):
        z0, z1 = 21.2-i*.42, 21.2-(i+1)*.42
        m.quad((-40.7, -4.9, z0), (-40.7, -4.9, z1), (-39.1, -4.8, z1-1.4), (-39.1, -4.8, z0-1.4), "a63c40" if i % 2 == 0 else "ece8de")
        m.quad((-40.7, -4.93, z1), (-40.7, -4.93, z0), (-39.1, -4.83, z0-1.4), (-39.1, -4.83, z1-1.4), "a63c40" if i % 2 == 0 else "ece8de")

    for y, e in ((-4.97, 1), (-4.79, -1)):
        ring = [(-40.7, y, 21.2), (-40.7, y, 20.15), (-40, y+.04, 19.54), (-40, y+.04, 20.59)]
        m.quad(*ring[::e], "354a6e")


def chamfer(x, y, r, c):
    return [(x-r+c, y-r), (x+r-c, y-r), (x+r, y-r+c), (x+r, y+r-c), (x+r-c, y+r), (x-r+c, y+r), (x-r, y+r-c), (x-r, y-r+c)]


def northwest_tower(m):
    x, y = -32.7, 18.9
    m.prism(chamfer(x, y, 4.3, 1.5), 0, 10, STONE, cap=TRIM)
    m.prism(chamfer(x, y, 4.05, 1.5), 10, 26.4, STONE, cap=False)
    m.prism(chamfer(x, y, 4.35, 1.6), 9.7, 10.4, TRIM, bottom=True)
    m.prism(chamfer(x, y, 4.55, 1.7), 26.38, 27.24, TRIM, bottom=True)
    m.prism(chamfer(x, y, 3.8, 1.6), 27.24, 30.6, STONE, cap=False, roof=chamfer(x, y+.2, 3.05, 1.35))
    m.prism(chamfer(x, y+.2, 3.05, 1.35), 30.6, 41.4, STONE, cap=False)
    for z, g, h in ((30.5, .25, .4), (34.7, .28, .5), (41.2, .42, .8)):
        m.prism(chamfer(x, y+.2, 3.05+g, 1.4), z, z+h, TRIM, bottom=True)
    low = m.walls(chamfer(x, y, 4.05, 1.5))
    for i in (4, 6):
        w = low[i]
        s = w.length/2
        opening(m, w, s, 12.5, 1.6, 6.2, i == 6, tracery=True)
        for t in (-.6, .6):
            opening(m, w, s+t, 20.9, .72, 2.2, n=5, frame=.2)
        corbels(m, w, .3, w.length-.3)
        g = m.walls(chamfer(x, y, 4.3, 1.5))[i]
        opening(m, g, g.length/2, 2.9, 1.6, 4.7)
        balcony(m, w, s, 3.6)
    for i, w in enumerate(m.walls(chamfer(x, y+.2, 3.05, 1.35))):
        s = w.length/2
        if i % 2 == 0:
            opening(m, w, s, 36, 1.7, 4.5, i == 6, tracery=True)
            if m.detail:
                for j in range(4):
                    opening(m, w, s+(j-1.5)*.8, 31.5, .42, 2.4, n=4, frame=.13)
        elif m.detail:
            opening(m, w, s, 38, .7, 2.1, n=5, frame=.18)
    ring = chamfer(x, y+.2, 3.1, 1.35)
    m.box(x, y+.2, 42, 1.2, 1.2, .6, metal("a3aaa3"), bottom=False)
    for i, w in enumerate(m.walls(ring)):
        s = w.length/2
        if i % 2 == 0:
            balustrade(m, w, 0, w.length, 42, 0, 1)
        else:
            w.box(s, 42, 1.2, .8, 1.5, STONE, -.1)
            gable(m, w, s, 43.5, 1.55, 1.45, .6)
    m.column(-28.6, 22.4, 25.2, .2, 1.4, STONE, 8, .7, cap=False)
    pinnacle(m, -28.6, 22.4, 26.6, .7, 3.4, 2.6, slots=False)


def main_tower(m):
    x, y = -30.4, -16.6
    m.prism(chamfer(x, y, 6.95, 1.9), 0, 2, STONE, cap=False, roof=chamfer(x, y, 6.42, 1.7))
    m.prism(chamfer(x, y, 6.42, 1.7), 2, 10, STONE, cap=False)
    m.prism(chamfer(x, y, 6.6, 1.8), 9.8, 10.6, TRIM, bottom=True)
    m.prism(chamfer(x, y, 6, 1.7), 10.6, 26.5, STONE, cap=False)
    m.prism(chamfer(x, y, 6.5, 1.8), 26.4, 27.3, TRIM, bottom=True)
    ux, uy, r = -31.1, -17, 4.15
    top = rectangle(ux, uy, 2*r, 2*r)
    m.prism(rectangle(x, y, 11, 11), 27.3, 30, STONE, cap=False, roof=rectangle(ux, uy, 2*r+.5, 2*r+.5))
    m.prism(top, 30, 58.9, STONE, cap="a9a498")
    for z, h, g in ((29.8, .45, .4), (35.4, .4, .22), (45, .8, .5), (57.4, .8, .55)):
        m.box(ux, uy, z, 2*(r+g), 2*(r+g), h, TRIM)
    # Lower faces on Broad and Filbert.
    lower, mid = m.walls(chamfer(x, y, 6.42, 1.7)), m.walls(chamfer(x, y, 6, 1.7))
    for i in (0, 6):
        a, w = lower[i], mid[i]
        s = w.length/2
        opening(m, a, a.length/2, 2.9, 2, 5, i == 0)
        opening(m, w, s, 12.5, 2, 6.4, i == 6, tracery=True)
        wheel(m, w, s, 21.9, 1.05)
        corbels(m, w, 1, w.length-1)
        balcony(m, w, s, 4.4)
    for i, w in enumerate(m.walls(top)):
        s = w.length/2
        for t in (-1.25, 0, 1.25):
            opening(m, w, s+t, 31.6, .82, 2.9, i == 3 and t == 0, n=6, frame=.22)
        # Seven-bay blind arcade.
        if m.detail:
            for j in range(7):
                opening(m, w, s+(j-3)*.96, 37, .62, 7, trim=TRIM, n=5, frame=.15) if j % 2 else w.arch(s+(j-3)*.96, 37, .9, 7.1, SHADE, .1, 5)
        else:
            for j in range(4):
                w.panel(s+(j-1.5)*1.6, 37.2, .7, 6.4, SHADE, .07)
        opening(m, w, s, 46.7, 2.3, 7.7, i in (0, 3), tracery=True, frame=.65, n=10)
        if m.detail:
            w.panel(s, 46.7, .2, 5.8, TRIM, .16)
            for j in range(6):
                w.panel(s+(j-2.5)*.62, 55.5, .3, .8, SHADE, .07)
            w.box(s, 56.3, 4.2, .4, .25, TRIM, .1)
    for w in m.walls(rectangle(ux, uy, 2*r+.1, 2*r+.1)):
        w.box(w.length/2, 58.2, w.length, .35, .75, STONE, -.1)
        balustrade(m, w, .9, w.length-.9, 58.95, -.1, 1.15)
    m.box(-29.5, -18.7, 58.9, 2, 2, 1.1, STONE, top=metal("aab0aa"), bottom=False)
    # The northwest stair turret runs unbroken to the summit.
    tx, ty = -34.7, -12.9
    n = 8 if m.detail else 6
    m.column(tx, ty, 0, 1.95, 27.3, STONE, n, 1.7, cap=False, phase=pi/8)
    m.column(tx, ty, 27.3, 1.55, 36, STONE, n, 1.35, cap=False, phase=pi/8)
    for z in (29.6, 38, 45, 53.6, 59.6):
        m.column(tx, ty, z, 1.85 if z < 58 else 1.65, .65, TRIM, n, phase=pi/8)
    pinnacle(m, tx, ty, 60.2, 1.12, 5.1, 5.35)
    if m.detail:
        for z in (41.8, 55.2):
            for i in range(8):
                a = pi*i/4
                q = 1.44
                cs, sn = cos(a), sin(a)
                m.quad((tx+q*cs+.17*sn, ty+q*sn-.17*cs, z), (tx+q*cs-.17*sn, ty+q*sn+.17*cs, z),
                       (tx+q*cs-.17*sn, ty+q*sn+.17*cs, z+2.5), (tx+q*cs+.17*sn, ty+q*sn-.17*cs, z+2.5), CARVED)
    # Corbelled square piers carry the other three pinnacles.
    for px, py in ((-27.8, -13.9), (-27.8, -20.2), (-34.1, -20)):
        m.prism(rectangle(px, py, 1.4, 1.4), 50.6, 52.4, STONE, cap=False, roof=rectangle(px, py, 2.2, 2.2))
        m.box(px, py, 52.4, 2.4, 2.4, .5, TRIM)
        m.box(px, py, 52.9, 2, 2, 7.6, STONE, top=False, bottom=False)
        m.box(px, py, 57.36, 2.7, 2.7, .88, TRIM)
        m.box(px, py, 60.5, 2.3, 2.3, .4, TRIM)
        pinnacle(m, px, py, 60.9, .85, 1.2, 3.25, slots=False)
    # Lower octagonal buttresses stop at staggered heights.
    for px, py, top_z in ((-35.8, -21.9, 41.4), (-25.4, -21.6, 42.4), (-25.6, -12, 47.4)):
        m.column(px, py, 0, 1.75, 27.3, STONE, n, 1.45, cap=False, phase=pi/8)
        m.column(px, py, 26.35, 1.85, .97, TRIM, n, phase=pi/8)
        m.column(px, py, 32.5, 1.4, .5, TRIM, n, phase=pi/8)
        pinnacle(m, px, py, 27.3, 1.12, top_z-32, 4.35)


def forecourt(m):
    """Low iron railings at the building line, open at the three doors."""
    if not m.detail:
        return
    runs = [((-18.2, -24.5), (37, -24.5)), ((37, -24.3), (37, -7.2)),
            ((37, 8.5), (37, 23)), ((-41.6, 5.4), (-41.6, 23)), ((-41.6, -23), (-41.6, -4.8))]
    for a, b in runs:
        length = abs(a[0]-b[0])+abs(a[1]-b[1])
        for z in (.35, 1.1):
            m.wire((*a, z), (*b, z), .035, IRON)
        n = round(length/2.4)
        for i in range(n+1):
            p = [u+(v-u)*i/n for u, v in zip(a, b)]
            m.wire((*p, .02), (*p, 1.3), .05, IRON)


def build(m):
    base(m)
    roof(m)
    south(m)
    east(m)
    north(m)
    west(m)
    northwest_tower(m)
    main_tower(m)
    forecourt(m)
