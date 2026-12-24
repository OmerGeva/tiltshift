"""Gallery Row: three historic fronts and a stair pavilion on 7th Street.

From north to south: a plain stuccoed house, a corbelled brick front, the
1980s stair pavilion with its octagonal skylight, and the long stone
Germond Crandell Building turning the corner onto D Street.
"""
from math import cos, sin, pi
from art import (ashlar, brick, circle, glass, metal,
                 standing_seam, window)

PLACE = dict(
    name='Gallery Row',
    at=[-77.0216638, 38.895103],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[-3, -1, 7.5, 19.45, 50, 52],
)

STONE = ashlar("cbbda4")
SIDE = "d3c6af"
TRIM = "ddd1bc"
SHADE = "a79f90"
CAST = ashlar("ddd2bd")
CREAM = "e6dac2"
RED = brick("a4523f")
REAR = brick("b07a63")
BUFF = "d8c5a2"
ROSE = "bd8f80"
GREEN = metal("52695c")
ZINC = standing_seam("9aa09f")
ROOF = "d6d3ca"
STEEL = metal("a5adae")
DARK = [glass("34434c"), glass("3c4b52"), glass("2f3d47")]
SHOP = glass("2e3a3f")
LIT = [window("65604f"), window("5c5d55")]

# Party lines, north to south. The survey outline steps at NORTH and SOUTH.
END, NORTH, MIDDLE, SOUTH, CORNER = 23.6, 16.0, 8.4, .7, -22.95
EAST = 9.5


def pane(face, floor, bay):
    """A few occupied rooms, fixed for both detail levels."""
    k = (face*7 + floor*8 + bay*5) % 19
    return LIT[k % 2] if k in (2, 9, 13) else DARK[(face+floor+bay) % 3]


def extrude(w, pts, back, front, paint):
    """Convex profile in wall coordinates, counterclockwise from outside."""
    m = w.model
    face = [w.pt(s, z, front) for s, z in pts]
    for i in range(1, len(face)-1):
        m.tri(face[0], face[i], face[i+1], paint)
    for (a, b), (c, d) in zip(pts, pts[1:]+pts[:1]):
        m.quad(w.pt(a, b, back), w.pt(c, d, back), w.pt(c, d, front), w.pt(a, b, front), paint)


def slab(w, s, z, width, h, back, front, paint, top=None):
    w.box(s, z, width, front-back, h, paint, (front+back)/2, top)


def hood(w, s, z, r, back, front, paint):
    """Round cornice hood over a shallow niche."""
    m, n = w.model, 10 if w.model.detail else 6
    def at(i, q, out):
        return w.pt(s+q*cos(pi*i/n), z+q*sin(pi*i/n), out)
    t = r-.25
    for i in range(n):
        m.quad(at(i, t, front), at(i, r, front), at(i+1, r, front), at(i+1, t, front), paint)
        m.quad(at(i, r, front), at(i, r, back), at(i+1, r, back), at(i+1, r, front), paint)
        m.quad(at(i, t, .07), at(i, t, front), at(i+1, t, front), at(i+1, t, .07), SHADE)
        m.tri(w.pt(s, z, back), at(i+1, r, back), at(i, r, back), paint)
        m.tri(w.pt(s, z, .07), at(i, t, .07), at(i+1, t, .07), STONE)


def arched(w, s, z, width, h, trim, paint, rim=.17):
    n = 8 if w.model.detail else 4
    w.arch(s, z, width+2*rim, h+rim, trim, .06, n)
    w.arch(s, z, width, h, paint, .1, n)
    if w.model.detail:
        w.panel(s, z+h*.47, width, .07, trim, .13)
        w.box(s, z+h-.05, .22, .2, .34, trim, .12)


def square(w, s, z, width, h, trim, paint, rim=.14):
    w.panel(s, z-rim, width+2*rim, h+2*rim, trim, .06)
    w.panel(s, z, width, h, paint, .1)
    if w.model.detail:
        w.panel(s, z+h*.49, width, .07, trim, .13)
        w.box(s, z-.22, width+.42, .24, .14, trim, .12)


def storefront(w, a, b, count, frame, face, top=3.65, sign=None):
    """Shop windows, a solid base and an unlettered sign band."""
    pitch = (b-a)/count
    for i in range(count):
        s = a+(i+.5)*pitch
        w.panel(s, .5, pitch-.18, top-.5, LIT[0] if (i*3+face) % 7 == 1 else SHOP, .09)
    w.box((a+b)/2, -1.5, b-a, .16, 1.94, frame, .06)
    slab(w, (a+b)/2, top, b-a, .62, 0, .22, sign or frame)
    if w.model.detail:
        for i in range(count+1):
            w.box(a+i*pitch, .44, .14, .2, top-.44, frame, .1)
        w.panel((a+b)/2, top-.72, b-a, .08, frame, .13)


def crandell(m):
    m.prism([(-9.05, CORNER), (EAST, CORNER), (EAST, SOUTH), (-9.05, SOUTH)],
            -1.5, 15.1, STONE, cap=ROOF)
    west = m.wall((-9.05, SOUTH), (-9.05, CORNER))
    south = m.wall((-9.05, CORNER), (EAST, CORNER))
    group = west.length/3
    for g in range(3):
        mid = (g+.5)*group
        storefront(west, g*group+.42, (g+1)*group-.42, 4, "40463f", g)
        for f, (z, h) in enumerate([(5.0, 2.55), (8.1, 2.35), (11.0, 2.0)]):
            for i in range(5):
                arched(west, mid+(i-2)*1.4, z, .86, h, TRIM, pane(g+1, f, i))
            slab(west, mid, z-.3, group-.72, .2, 0, .2, TRIM)
            if m.detail:
                for i in range(6):
                    west.box(mid+(i-2.5)*1.4, z, .17, .16, h-.5, TRIM, .08)
                    west.box(mid+(i-2.5)*1.4, z+h-.5, .27, .24, .16, TRIM, .11)
        # The heavy cornice opens around a round hood in every five-bay group.
        for side in (-1, 1):
            width = group/2-.95
            s = mid+side*(.95+width/2)
            if g == 2 and side == 1:
                slab(west, s+.275, 14.75, width+.55, .75, -.9, .55, TRIM, ZINC)
            else:
                slab(west, s, 14.75, width, .75, -.9, .55, TRIM, ZINC)
            slab(west, s, 13.6, width, 1.15, 0, .14, STONE)
            slab(west, mid+side*.84, 13.2, .24, 2.15, 0, .5, TRIM)
            if m.detail:
                for i in range(4):
                    slab(west, s+(i-1.5)*.66, 14.33, .26, .42, .14, .46, TRIM)
                west.panel(s, 13.88, width-.35, .24, SHADE, .17)
        west.panel(mid, 13.6, 1.44, 1.75, STONE, .07)
        slab(west, mid, 14.75, 1.9, .6, -.9, -.3, TRIM, ZINC)
        hood(west, mid, 15.35, .95, -.3, .55, TRIM)
    for g in range(4):
        s = min(max(g*group, .32), west.length-.32)
        slab(west, s, -1.5, .64, 14.7, 0, .17, STONE)
        slab(west, s, 13.2, .34, 1.55, .0, .5, TRIM)
        if m.detail:
            for i in range(19):
                slab(west, s, 4.5+i*.46, .72, .25, .17, .23, TRIM)

    # D Street: eight bays in painted masonry above a rusticated base.
    places = [1.55, 3.35, 6.05, 8.1, 10.15, 12.2, 14.25, 16.3]
    south.panel(south.length/2, 4.35, south.length, 9.25, SIDE, .02)
    for f, (z, h) in enumerate([(5.0, 2.4), (8.1, 2.2), (11.0, 1.9)]):
        for i, s in enumerate(places):
            square(south, s, z, .96, h, TRIM, pane(5, f, i), .09)
            if m.detail:
                south.box(s, z+h-.02, .26, .2, .36, TRIM, .12)
    storefront(south, .4, 4.55, 2, "40463f", 5)
    for i, s in enumerate(places[2:]):
        square(south, s, .85 if i < 5 else -.3, 1.1, 2.6 if i < 5 else 3.7,
               TRIM, SHOP if i != 2 else LIT[1], .1)
    slab(south, (4.6+south.length)/2, 4.05, south.length-4.6, .28, 0, .18, TRIM)
    if m.detail:
        for z in (.35, 1.3, 2.25, 3.2):
            for a, b in zip([4.6]+[p+.65 for p in places[2:]],
                            [p-.65 for p in places[2:]]+[south.length-.1]):
                south.panel((a+b)/2, z, b-a, .07, SHADE, .035)
    for s in (.3, south.length-.3):
        slab(south, s, 4.35, .6, 8.85, 0, .14, TRIM)
    slab(south, south.length/2, 13.6, south.length, 1.15, 0, .14, STONE)
    slab(south, south.length/2, 14.75, south.length, .75, 0, .55, TRIM, ZINC)
    slab(south, south.length/2+.45, 14.75, south.length-.9, .75, -.9, 0, TRIM, ZINC)
    for i in range(9):
        s = .25+i*(south.length-.5)/8
        slab(south, s, 13.1, .28, 1.65, .14, .5, TRIM)
        if m.detail and i < 8:
            for j in range(3):
                slab(south, s+(j+1)*.56, 14.33, .24, .42, .14, .44, TRIM)

    # The roof: low curbs, kitchen exhaust, an equipment box and duct runs.
    m.box(3.0, -3.7, 15.1, 3.1, 2.1, 1.35, STEEL)
    m.box(-5.4, -1.9, 15.1, 3.6, 1.1, 1.1, "707b7d")
    m.box(5.6, -11.7, 15.1, 1.3, 1.1, 1.3, "7b6a60")
    if m.detail:
        m.box(7.2, -11.5, 15.3, 2.0, .42, .42, "966553")
        m.box(8.2, -7.0, 15.3, .42, 9.4, .42, "966553")
        m.box(-3.2, -5.5, 15.2, .2, 5.6, .2, "a9755f")
        m.box(-1.9, -1.9, 15.3, 2.6, .5, .5, STEEL)
        for x, y, w, d in ((-4.0, -8.0, 7.8, .5), (-4.0, -20.8, 7.8, .5),
                           (-7.6, -14.4, .5, 12.3), (-.4, -14.4, .5, 12.3)):
            m.box(x, y, 15.1, w, d, .07, "b9b8b1", bottom=False)
        for x, y in ((1, -8), (1, -12.5), (1, -18), (-3, -19), (-5, -16)):
            m.column(x, y, 15.1, .16, .3, "55605f", 6)


def pavilion(m):
    """Stair hall: the two neighbours' floor levels meet in slanted spandrels."""
    m.prism([(-8.6, SOUTH), (EAST, SOUTH), (EAST, MIDDLE), (-8.6, MIDDLE)],
            -1.5, 16.6, CAST, cap=ROOF)
    w = m.wall((-8.6, MIDDLE), (-8.6, SOUTH))
    a, b, c, d = .5, 2.6, 5.1, 7.2
    front = .42
    lights = {(0, 1), (2, 0), (1, 2)}
    lower, upper = [4.0, 7.15, 10.3], [5.4, 8.55, 11.7]
    for bay, (l, r) in enumerate(((a, b), (b, c), (c, d))):
        left = upper if bay < 2 else lower
        right = upper if bay == 0 else lower
        for f in range(4):
            p, q = (left[f-1]+1.0, right[f-1]+1.0) if f else (.2, .2)
            u, v = (left[f], right[f]) if f < 3 else (14.6, 14.6)
            tint = LIT[1] if (bay, f) in lights else DARK[(bay+f) % 3]
            m.quad(w.pt(l, p, .05), w.pt(r, q, .05), w.pt(r, v, .05), w.pt(l, u, .05), tint)
        for f in range(3):
            p, q = left[f], right[f]
            extrude(w, [(l, p), (r, q), (r, q+1.0), (l, p+1.0)], 0, front-.06, CAST)
            if m.detail:
                for z, h in ((-.03, .13), (.9, .16)):
                    extrude(w, [(l, p+z), (r, q+z), (r, q+z+h), (l, p+z+h)],
                            front-.06, front+.06, CREAM)
    for s in (.25, w.length-.25):
        slab(w, s, -1.5, .5, 18.4, 0, front, CAST)
        if m.detail:
            for i in range(26):
                w.panel(s, .5+i*.62, .5, .05, SHADE, front+.02)
    n = 8 if m.detail else 5
    for s in (a+.16, b, c, d-.16):
        m.column(*w.xy(s, .22), -1.5, .15, 16.1, CREAM, n, cap=False)
    slab(w, w.length/2, -1.5, d-a, 1.7, 0, .3, CAST)

    # Entablature with a tall arched light under the open gable.
    mid, r, spring, top = (b+c)/2, (c-b)/2-.12, 14.6, 16.9
    for s, width in (((a+mid-r)/2, mid-r-a), ((d+mid+r)/2, d-mid-r)):
        slab(w, s, spring, width, top-spring, 0, front, CAST)
        slab(w, s, spring, width, .22, front, front+.08, CREAM)
        if m.detail:
            w.panel(s, 15.35, width-.65, .85, CREAM, front+.03)
            w.panel(s, 15.45, width-.85, .65, CAST, front+.05)
    k = 10 if m.detail else 6
    pts = [(mid+r*cos(pi*i/k), spring+r*sin(pi*i/k)) for i in range(k+1)]
    for (s, z), (u, v) in zip(pts, pts[1:]):
        m.tri(w.pt(mid, spring, .05), w.pt(s, z, .05), w.pt(u, v, .05), DARK[1])
        m.quad(w.pt(s, z, front), w.pt(s, top, front), w.pt(u, top, front), w.pt(u, v, front), CAST)
        m.quad(w.pt(s, z, .05), w.pt(s, z, front), w.pt(u, v, front), w.pt(u, v, .05), CREAM)
        if m.detail:
            def rim(x, y, e):
                return mid+(x-mid)*e, spring+(y-spring)*e
            p, q = rim(s, z, 1.16), rim(u, v, 1.16)
            m.quad(w.pt(s, z, front+.05), w.pt(*p, front+.05), w.pt(*q, front+.05),
                   w.pt(u, v, front+.05), CREAM)
    # Parapet and raking cornice.
    slab(w, w.length/2, 16.6, w.length, .3, -.9, 0, CAST)
    for s, width in ((.95, 1.9), (w.length-.95, 1.9)):
        slab(w, s, 16.9, width, .65, -.9, .6, CREAM, ZINC)
    extrude(w, [(1.9, 16.9), (w.length-1.9, 16.9), (w.length-1.9, 17.4),
                (mid, 18.55), (1.9, 17.4)], -.5, front, CAST)
    back = [w.pt(s, z, -.5) for s, z in ((1.9, 16.9), (1.9, 17.4), (mid, 18.55),
                                       (w.length-1.9, 17.4), (w.length-1.9, 16.9))]
    for i in range(1, 4):
        m.tri(back[0], back[i], back[i+1], CAST)
    for s in (1.7, w.length-1.7):
        rise = [(s, 17.3), (mid, 18.55), (mid, 19.05), (s, 17.8)]
        if s > mid:
            rise = [rise[1], rise[0], rise[3], rise[2]]
        extrude(w, rise, -.5, .66, CREAM)
    for s in (.27, 2.35, w.length-2.35, w.length-.27):
        slab(w, s, 15.95, .28, .95, front, .62, CREAM)

    # Octagonal skylight above the stair, plus the mechanical well behind it.
    x, y, z = -4.6, 4.45, 16.6
    m.column(x, y, z, 2.65, .5, STEEL, 8, phase=pi/8)
    base, crown = circle(x, y, 2.45, 8, pi/8), circle(x, y, .72, 8, pi/8)
    m.sides(base, z+.5, crown, z+1.55, glass("7d979f"))
    m.cap(crown, z+1.55, glass("93abb0"))
    if m.detail:
        for p, q in zip(base, crown):
            m.beam((*p, z+.53), (*q, z+1.58), .065, "56666b", 4)
        m.edge(crown, z+1.58, .07, "56666b", 4)
    m.box(3.2, 1.75, z, 4.6, 1.5, 1.05, "77848a")
    m.box(8.1, 4.3, z, 1.9, 6.4, .12, "87908f", bottom=False)
    if m.detail:
        for dx in (-1.1, .8):
            m.column(3.2+dx, 1.75, z+1.05, .56, .12, "414c51", 10)
        m.box(7.6, 6.7, z+.12, .8, .9, .55, STEEL)


def cullinan(m):
    """Red brick front with pale round hoods and a deep corbelled frieze."""
    m.prism([(-8.75, MIDDLE), (EAST, MIDDLE), (EAST, NORTH), (-8.75, NORTH)],
            -1.5, 17.0, RED, cap=ROOF)
    w = m.wall((-8.75, NORTH), (-8.75, MIDDLE))
    mid = w.length/2
    storefront(w, .8, w.length-.8, 3, "4b3932", 4)
    for s in (.43, w.length-.43):
        slab(w, s, -1.5, .86, 18.5, 0, .2, RED)
        for z in (4.35, 7.85, 11.3):
            slab(w, s, z, .92, .3, .2, .28, BUFF)
        if m.detail:
            for dx in (-.24, 0, .24):
                w.panel(s+dx, 11.95, .09, 2.8, "74382f", .23)
    for f, (z, h) in enumerate([(5.0, 2.45), (8.45, 2.35)]):
        for i in range(3):
            arched(w, mid+(i-1)*1.95, z, 1.18, h, BUFF, pane(8, f, i), .31)
    for i in range(3):
        square(w, mid+(i-1)*1.95, 12.0, 1.18, 2.0, BUFF, pane(8, 2, i), .1)
    slab(w, mid, 14.2, w.length-1.72, .38, 0, .2, BUFF)
    for z in (4.45, 7.95, 11.5):
        slab(w, mid, z, w.length-1.72, .22, 0, .2, BUFF)
    if m.detail:
        for z, h in ((5.0, 1.65), (8.45, 1.55), (12.0, 1.85)):
            for i in (-.5, .5):
                m.column(*w.xy(mid+i*1.95, .2), z, .13, h, BUFF, 7)
                w.box(mid+i*1.95, z+h, .42, .4, .24, BUFF, .2)
        for i in range(9):
            slab(w, mid+(i-4)*.66, 15.0, .32, 1.25, 0, .2, RED)
        for i in range(13):
            slab(w, mid+(i-6)*.46, 16.45, .22, .4, .12, .32, RED)
    slab(w, mid, 16.3, w.length-1.72, .7, 0, .13, RED)
    slab(w, mid, 17.0, w.length, .5, -.75, .45, BUFF, ZINC)
    # Low roof cresting, kept as a simple rail at a distance.
    for s in (.22, w.length-.22):
        slab(w, s, 17.5, .36, .85, .0, .36, BUFF)
        m.dome(*w.xy(s, .18), 18.35, .2, .3, BUFF, 6, 2)
    for z in (17.65, 18.2):
        slab(w, mid, z, w.length-.8, .09, .14, .23, BUFF)
    if m.detail:
        for i in range(12):
            s, step = .4+i*(w.length-.8)/12, (w.length-.8)/12
            for p, q in ((17.7, 18.2), (18.2, 17.7)):
                m.beam(w.pt(s, p, .185), w.pt(s+step, q, .185), .03, BUFF, 3)


def house(m):
    """The older, plainer front beside the tall building to the north."""
    m.prism([(-9.25, NORTH), (EAST, NORTH), (EAST, END), (-9.25, END)],
            -1.5, 14.0, ROSE, cap=ROOF)
    w = m.wall((-9.25, END), (-9.25, NORTH))
    storefront(w, .35, w.length-.35, 3, GREEN, 2)
    for f, (z, h) in enumerate([(5.1, 2.15), (8.2, 1.95), (11.0, 1.5)]):
        for i in range(3):
            square(w, w.length/2+(i-1)*2.4, z, 1.02, h, BUFF, pane(11, f, i), .17)
    slab(w, w.length/2, 13.15, w.length, .5, 0, .13, GREEN)
    slab(w, w.length/2, 13.95, w.length, .5, -.5, .45, GREEN)
    for i in range(4):
        slab(w, .3+i*(w.length-.6)/3, 13.05, .24, .9, .13, .42, GREEN)


def rear(m):
    """Courtyard side. The openings are estimated and kept plain."""
    w = m.wall((EAST, CORNER), (EAST, END))
    for a, b, top in ((CORNER, SOUTH, 15.1), (SOUTH, MIDDLE, 16.6),
                      (MIDDLE, NORTH, 17.0), (NORTH, END, 14.0)):
        w.panel((a+b)/2-CORNER, -1.5, b-a, top+1.5, REAR, .025)
        slab(w, (a+b)/2-CORNER, top, b-a, .3, -.3, .025, "c5c0b4")
    for j, y in enumerate((3.0, 6.1, 10.6, 13.8, 18.2, 21.4)):
        for f, z in enumerate((5.1, 8.3, 11.3)):
            w.panel(y-CORNER, z, 1.05, 1.8, pane(14, f, j), .06)
            if m.detail:
                w.box(y-CORNER, z-.16, 1.3, .16, .14, "c5c0b4", .1)


def build(m):
    crandell(m)
    pavilion(m)
    cullinan(m)
    house(m)
    rear(m)
