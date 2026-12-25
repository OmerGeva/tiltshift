"""Continental Building, the former Braly Block, at Fourth and Spring in Los Angeles.

Spring Street is on the negative Y side and Fourth Street on the negative X side.
"""
from math import cos, pi, sin
from art import brick, ashlar, glass, metal, rectangle, warm


PLACE = dict(name="Continental Building", at=[-118.24822157, 34.04853943],
             group="attraction", angle=-127.2, view=[0, 0, 25, 18.35, 52, 151],
             detail=54, replace=[[-11.6, -12.25, 12.85, 13.4]],
             lot=dict(ground=[-12.9, -13.5, 13.35, 13.9], surface="plaza"))

BUFF = brick("ccb48f")
PARTY = brick("b8a283")
BASE = ashlar("b39468")
GROOVE = "8f7450"
TRIM = ashlar("dfd0ae")
SHADE = ashlar("c3b08a")
PLINTH = "3c3833"
FRAME = "604a3b"
PANE = glass("46535c")
SHOP = glass("36424a")
DARK = metal("33342f")
BRACKET = metal("77715f")
SIMA = metal("b4b1a1")
IRON = metal("2e302f")
ROOF = "aaa69c"
GUTTER = "8f8c84"
LEDGE = "cfcbbd"
WHITE = metal("c9cac5")

# Surveyed wall planes, in metres from the centre of the cornice.
W, E, S, N = -11.85, 13.1, -12.5, 13.65
COURT = 1.0, 5.9, 1.2          # west and east sides, and the closed end
INSET = .34
BAYS = 5
EDGE = .8
SILL, STOREY, HEAD = 15.05, 3.66, 2.15
CORNICE = 53.05


def pitch(w):
    return (w.length-2*EDGE)/BAYS


def bay(w, i):
    return EDGE+pitch(w)*(i+.5)


def ell(front, fourth, south=0., rear=0.):
    """The main L-shaped mass, grown outward by a distance on each side."""
    a, _, c = COURT
    return [(W-fourth, S-front), (E+south, S-front), (E+south, c), (a, c), (a, N+rear), (W-fourth, N+rear)]


def occupied(face, floor, i, half=0):
    return (face*7+floor*5+i*11+half*3+floor*i*2) % 17 < 3


def room(face, floor, i, half=0):
    return warm(("6a6153", "746956", "5f5a50")[(floor+i+half) % 3])


def punch(w, z, top, sill, head, openings, paint):
    """A masonry skin with real reveals around a row of openings."""
    m, end = w.model, w.length
    if not m.detail:
        w.panel(end/2, z, end, top-z, paint, 0)
        return
    w.panel(end/2, z, end, sill-z, paint, 0)
    w.panel(end/2, head, end, top-head, paint, 0)
    left = 0
    for s, width in openings+[(end, 0)]:
        a, b = s-width/2, s+width/2
        w.panel((left+a)/2, sill, a-left, head-sill, paint, 0)
        left = b
        if width:
            d = -INSET
            m.quad(w.pt(a, sill), w.pt(b, sill), w.pt(b, sill, d), w.pt(a, sill, d), TRIM)
            m.quad(w.pt(a, head, d), w.pt(b, head, d), w.pt(b, head), w.pt(a, head), SHADE)
            m.quad(w.pt(a, sill), w.pt(a, sill, d), w.pt(a, head, d), w.pt(a, head), SHADE)
            m.quad(w.pt(b, sill, d), w.pt(b, sill), w.pt(b, head), w.pt(b, head, d), SHADE)


def depth(m, near, far):
    """Glass sits inside the reveal nearby and on the wall at a distance."""
    return near-INSET if m.detail else far


def gable(w, s, z, width, rise, out, face=TRIM, cap=TRIM):
    m = w.model
    a, b, c = (s-width/2, z), (s+width/2, z), (s, z+rise)
    m.tri(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), face)
    m.quad(w.pt(*b, out), w.pt(*b, 0), w.pt(*c, 0), w.pt(*c, out), cap)
    m.quad(w.pt(*c, out), w.pt(*c, 0), w.pt(*a, 0), w.pt(*a, out), cap)
    m.quad(w.pt(*a, 0), w.pt(*b, 0), w.pt(*b, out), w.pt(*a, out), SHADE)


def street_floors(w, k):
    """Rusticated shop and mezzanine floors, painted a deeper tan."""
    m, p = w.model, pitch(w)
    end = w.length
    shops = [(bay(w, i), 2.5 if k == 0 and i == 3 else 3.42) for i in range(BAYS)]
    punch(w, 0, 6.0, .62, 5.1, shops, BASE)
    for i, (s, width) in enumerate(shops):
        entry = k == 0 and i == 3
        on = not entry and (i+k*2) % 5 in (0, 2)
        w.panel(s, .62, width, 4.48, DARK if entry else warm("6d6252") if on else SHOP, depth(m, .03, .05))
        if entry:
            for t in (-1.36, 1.36):
                w.box(s+t, .1, .3, .34, 5.2, SHADE, .1)
            w.box(s, 5.1, 3.02, .4, .42, SHADE, .12)
            w.panel(s, .1, 2.42, .55, DARK, .03)
            m.light(*w.xy(s, 1.1), 3.6, 5.5, "ffd29a")
        elif m.detail:
            w.panel(s, 3.96, width, .13, IRON, .06-INSET)
            for t in (-.57, .57):
                w.panel(s+t, .62, .08, 4.48, IRON, .055-INSET)
        if on:
            m.light(*w.xy(s, 1.4), 2.4, 6, "ffd09a")
        if m.detail:
            # Splayed joints in the flat arches over each opening.
            for z, h, wide in ((5.16, .78, width), (9.44, .72, 3.2)):
                for t in (-.86, -.48, -.16, .16, .48, .86):
                    a, b = s+t*wide*.5, s+t*wide*.6
                    m.quad(w.pt(a-.03, z, .02), w.pt(a+.03, z, .02), w.pt(b+.03, z+h, .02), w.pt(b-.03, z+h, .02), GROOVE)
    for i in range(BAYS+1):
        s = EDGE+p*i
        a, b = max(0, s-.6), min(end, s+.6)
        if i in (0, BAYS):
            a, b = (0, EDGE+(p-3.42)/2) if i == 0 else (end-EDGE-(p-3.42)/2, end)
        w.panel((a+b)/2, 0, b-a, .78, PLINTH, .05)
        if m.detail:
            for j in range(16):
                z = 1.22+.52*j
                if not 5.95 < z < 6.85:
                    w.panel((a+b)/2, z, b-a, .065, GROOVE, .022)
    second = [(bay(w, i), 3.2) for i in range(BAYS)]
    punch(w, 6.0, 10.3, 6.86, 9.38, second, BASE)
    for i, (s, width) in enumerate(second):
        w.panel(s, 6.86, width, 2.52, room(k, 1, i) if occupied(k, 1, i) else PANE, depth(m, .03, .05))
        if m.detail:
            for t in (-.82, .82):
                w.panel(s+t, 6.86, .13, 2.52, FRAME, .06-INSET)
            w.box(s, 6.56, width+.4, .32, .26, BASE, .13)
    # The modelled belt carries the visual weight of the terracotta storey above.
    w.box(end/2, 10.3, end+.5, .5, .32, BASE, .2)
    w.box(end/2, 10.62, end+.9, .7, .43, TRIM, .3)


def pedimented_floor(w, k):
    m = w.model
    holes = [(bay(w, i), 2.46) for i in range(BAYS)]
    punch(w, 10.6, 14.6, 11.22, 13.42, holes, BUFF)
    w.box(w.length/2, 14.24, w.length+.3, .26, .3, TRIM, .1)
    for i, (s, width) in enumerate(holes):
        w.panel(s, 11.22, width, 2.2, room(k, 2, i) if occupied(k, 2, i) else PANE, depth(m, .03, .05))
        gable(w, s, 14.02, 3.5, .94, .52)
        if m.detail:
            w.box(s, 13.46, 2.96, .3, .56, SHADE, .12)
            for t in (-.8, .8):
                w.panel(s+t, 11.22, .12, 2.2, FRAME, .06-INSET)
            for t in (-1.5, 1.5):
                w.box(s+t, 13.24, .27, .42, .78, TRIM, .18)
                for j in range(4):
                    w.panel(s+t, 11.16+.52*j, .54 if j % 2 else .4, .3, TRIM, .05)
            m.ellipsoid(*w.pt(s, 14.38, .52), .32, .32, .24, SHADE, 6, 4)


def office_floors(w, k):
    """Seven rows of paired sash windows, with a key-pattern string course above each."""
    m, end = w.model, w.length
    half, wide = .9, 1.28
    holes = [(bay(w, i)+t, wide) for i in range(BAYS) for t in (-half, half)]
    for j in range(7):
        z = SILL+STOREY*j
        punch(w, 14.6 if not j else z-STOREY+HEAD+.7, z+HEAD+.7, z, z+HEAD, holes, BUFF)
        if m.detail and j < 6:
            w.panel(end/2, z+HEAD+.4, end, .22, SHADE, .035)
            w.panel(end/2, z+HEAD+.48, end, .06, TRIM, .055)
        for i in range(BAYS):
            s = bay(w, i)
            on = [occupied(k, j+3, i, h) for h in (0, 1)]
            if m.detail:
                w.box(s, z-.17, 3.36, .2, .17, TRIM, .08)
            elif not any(on):
                w.panel(s, z, 2*half+wide, HEAD, PANE, .05)
                continue
            for h, t in enumerate((-half, half)):
                paint = room(k, j+3, i, h) if on[h] else PANE
                if m.detail:
                    w.panel(s+t, z, wide, HEAD, FRAME, .02-INSET)
                    for r in (0, 1):
                        w.panel(s+t, z+.08+r*1.05, wide-.16, .95, paint, .05-INSET)
                else:
                    w.panel(s+t, z, wide, HEAD, paint, .05)


def shaft(m, x, y, z, height):
    """An engaged column, banded with square-cut terracotta drums."""
    m.column(x, y, z, .43, height, TRIM, 8 if m.detail else 5, .39, cap=False)
    if m.detail:
        for j in range(6):
            m.column(x, y, z+.32+j*height/6.5, .52, .52, TRIM, 8)
    m.box(x, y, z+height-.42, 1.02, 1.02, .42, TRIM, angle=0, bottom=False)


def arcade(w, k):
    """Balcony band and the two-storey colonnade of arches below the cornice."""
    m, end, p = w.model, w.length, pitch(w)
    lower = [(bay(w, i), 2.2) for i in range(BAYS)]
    punch(w, SILL+6*STOREY+HEAD+.7, 46.3, 42.28, 44.72, lower, TRIM)
    w.panel(end/2, 46.3, end, 5, TRIM, 0)
    w.box(end/2, 40.28, end+1.0, .75, 1.08, TRIM, .3)
    w.box(end/2, 41.36, end+1.5, .98, .36, TRIM, .42)
    for i, (s, width) in enumerate(lower):
        first, upper = occupied(k, 10, i), occupied(k, 13, i)
        w.panel(s, 42.28, width, 2.44, room(k, 10, i) if first else PANE, depth(m, .03, .05))
        n = 10 if m.detail else 5
        w.arch(s, 46.5, 2.5, 2.75, room(k, 11, i) if upper else PANE, .05, n)
        gable(w, s, 45.24, 3.1, .95, .6)
        if m.detail:
            w.panel(s, 42.28, .15, 2.44, FRAME, .06-INSET)
            w.panel(s, 43.75, width, .1, FRAME, .07-INSET)
            w.panel(s, 46.5, .13, 2.7, FRAME, .08)
            w.box(s, 44.78, 2.9, .4, .46, TRIM, .2)
            for t in (-1.31, 1.31):
                w.box(s+t, 41.98, .32, .36, 2.8, SHADE, .16)
            m.ellipsoid(*w.pt(s, 45.62, .62), .4, .4, .32, SHADE, 6, 4)
            # A raised archivolt and keystone give the arch its shadow line.
            for j in range(n):
                q = [w.pt(s+r*cos(a), 48.0+r*sin(a), .16) for r, a in
                     ((1.27, pi*j/n), (1.62, pi*j/n), (1.62, pi*(j+1)/n), (1.27, pi*(j+1)/n))]
                m.quad(*q, SHADE)
            w.box(s, 49.24, .46, .4, .72, TRIM, .2)
    for i in range(BAYS+1):
        s = EDGE+p*i if 0 < i < BAYS else (.72 if i == 0 else end-.72)
        x, y = w.xy(s, .3)
        shaft(m, x, y, 41.72, 8.35)
        w.box(s, 38.75, .62, .55, 1.55, TRIM, .27)
        if m.detail:
            w.box(s, 37.75, .4, .3, 1.0, SHADE, .14)
            m.ellipsoid(*w.pt(s, 41.12, .85), .52, .52, .46, SHADE, 6, 4)
    w.box(end/2, 50.07, end+1.3, .72, .28, TRIM, .3)
    w.box(end/2, 50.35, end+.9, .5, .95, SHADE, .2)


def cornice(m, walls):
    """The deep metal cornice, with its soffit, brackets and pale upper moulding."""
    m.prism(ell(.75, .7, .1, .1), 51.2, 51.62, BRACKET, cap=False)
    m.prism(ell(1.72, 1.55, .4, .4), 52.05, 52.42, DARK, cap=False, bottom=True)
    m.prism(ell(.85, .8, .2, .2), 51.62, 52.05, DARK, cap=False)
    low, high = ell(1.75, 1.58, .45, .45), ell(2.1, 1.9, .82, .75)
    m.cap(low[::-1], 52.42, SIMA)
    m.prism(low, 52.42, CORNICE, SIMA, LEDGE, roof=high)
    if not m.detail:
        return
    for k, w in walls:
        count = 21 if k == 0 else 22
        for i in range(count):
            s = .25+(w.length-.5)*i/(count-1)
            w.box(s, 51.66, .42, .82, .4, BRACKET, 1.16)
        for i in range(11):
            s = -1+(w.length+2)*i/10
            w.box(s, 52.62, .3, .3, .42, SHADE, 2.0 if k == 0 else 1.8)


def fire_escape(m, w):
    """Iron balconies and stairs on the last Fourth Street bay."""
    s, out = 2.7, 1.05
    levels = [11.1]+[SILL+STOREY*j-.25 for j in range(7)]+[42.0]
    for j, z in enumerate(levels):
        w.box(s, z, 3.5, out, .1, IRON, out/2)
        if not m.detail:
            continue
        for h in (.5, 1.0):
            m.rail([w.pt(s-1.75, z+h, 0), w.pt(s-1.75, z+h, out), w.pt(s+1.75, z+h, out), w.pt(s+1.75, z+h, 0)],
                   .035, IRON, 3)
        for t in (-1.75, -.6, .6, 1.75):
            m.beam(w.pt(s+t, z, out), w.pt(s+t, z+1, out), .03, IRON, 3)
        if j+1 < len(levels):
            up = levels[j+1]
            a, b = (-1.3, 1.1) if j % 2 else (1.3, -1.1)
            for d in (.4, .85):
                m.beam(w.pt(s+a, z+.1, d), w.pt(s+b, up, d), .05, IRON, 3)


def back_walls(m):
    """Plain party walls and court windows. Their pattern is an estimate."""
    a, b, c = COURT
    walls = [(m.wall((a, N), (W, N)), 3, 30.2), (m.wall((a, c), (a, N)), 3, SILL),
             (m.wall((b, N), (b, c)), 3, SILL), (m.wall((b, c), (a, c)), 1, SILL)]
    for k, (w, count, start) in enumerate(walls):
        for j in range(10):
            z = SILL+STOREY*j
            if z < start-.8:
                continue
            for i in range(count):
                s = w.length*(i+.5)/count
                on = occupied(k+2, j, i)
                if not m.detail and not on and j % 2:
                    continue
                w.panel(s, z, 1.25, 1.95, room(k, j, i) if on else PANE, .05)
                if m.detail:
                    w.panel(s, z+.93, 1.25, .08, FRAME, .07)
                    w.panel(s, z-.16, 1.5, .16, SHADE, .06)


def hip(m, x, y, z, width, length, rise, side, top, inset):
    m.prism(rectangle(x, y, width, length), z, z+rise, side, top,
            roof=rectangle(x, y, width-2*inset, length-2*inset))


def roofscape(m):
    a, b, c = COURT
    # A shallow slope behind the broad cornice gutter, cut back for a corner deck.
    outer = [(-10.7, -11.8), (8.75, -11.8), (8.75, -9.9), (12.85, -9.9), (12.85, 1.15), (.95, 1.15), (.95, 13.0), (-10.7, 13.0)]
    inner = [(-7.0, -7.3), (7.3, -7.3), (7.3, -7.0), (8.6, -7.0), (8.6, -2.9), (-3.1, -2.9), (-3.1, 9.3), (-7.0, 9.3)]
    m.sides(outer, CORNICE, outer, 54.85, "a7a296")
    m.prism(outer, 54.85, 55.72, ROOF, roof=inner)
    # Raised glazed lantern over the main stair.
    lantern = rectangle(-1.75, -3.45, 4.1, 2.3)
    m.prism(lantern, 55.2, 57.0, WHITE, cap=False)
    m.prism(lantern, 57.0, 57.5, glass("70828a"), WHITE,
            roof=rectangle(-1.75, -3.45, 3.4, .3))
    # The lower south wing, its parapet, lift housing and plant.
    m.cap(rectangle((b+E)/2, (c+N)/2, E-b, N-c), 52.2, GUTTER)
    m.box(E+.2, (c+N)/2, 52.0, 1.15, N-c, 1.1, SIMA)
    m.box((b+E)/2, N+.2, 52.0, E-b, 1.1, 1.1, SIMA)
    m.box(8.5, 8.95, 52.2, 3.6, 3.3, 5.2, PARTY, top=ROOF, bottom=False)
    m.box(11.15, 3.0, 52.2, 2.7, 3.1, 2.15, WHITE, bottom=False)
    # Five low pyramidal skylights.
    for x, y in ((-5.4, -5.8), (-1.1, -6.2), (-5.6, -.6), (-5.2, 4.8), (-5.0, 10.6)):
        hip(m, x, y, 55.1, 1.9, 1.9, 1.5, WHITE, WHITE, .82)
    m.box(2.0, .55, 54.8, .9, .9, 2.0, WHITE, bottom=False)
    m.box(11.6, 12.4, 52.2, 1.9, 1.3, 3.7, WHITE, bottom=False)
    if m.detail:
        for x, y, h in ((7.0, 3.0, 1.2), (8.2, 4.8, 1.5), (11.6, 7.0, .9), (7.0, 12.0, .9)):
            m.box(x, y, 52.2, 1.2, 1.5, h, WHITE, bottom=False)
        for x, y in ((3.2, -1.2), (5.1, -4.0), (7.0, -2.8), (-3.8, 7.8), (-7.2, -8.4)):
            m.column(x, y, 55.2, .19, 1.0, WHITE, 6)
        m.rail([(9.8, 4.6, 53), (9.8, 6.8, 53), (8.5, 7.3, 53)], .24, WHITE, 5)


def build(m):
    a, b, c = COURT
    d = -INSET if m.detail else -.02
    # Glass and dark floors stand just inside the masonry on both streets.
    m.prism(ell(d, d), -.3, 51.4, PARTY, cap=False)
    m.sides([(b, c), (E, c), (E, N), (b, N)], -.3, [(b, c), (E, c), (E, N), (b, N)], 52.2, PARTY)
    m.prism([(a, c), (b, c), (b, N), (a, N)], -.3, 11.1, PARTY, ROOF)
    fronts = [(0, m.wall((W, S), (E, S))), (1, m.wall((W, N), (W, S)))]
    if m.detail:
        for w, s in ((fronts[0][1], fronts[0][1].length), (fronts[1][1], 0)):
            q = [w.pt(s, 0), w.pt(s, 0, d), w.pt(s, 51.4, d), w.pt(s, 51.4)]
            m.quad(*(q if s else q[::-1]), PARTY)
    for k, w in fronts:
        street_floors(w, k)
        pedimented_floor(w, k)
        office_floors(w, k)
        arcade(w, k)
    cornice(m, fronts)
    fire_escape(m, fronts[1][1])
    back_walls(m)
    roofscape(m)
