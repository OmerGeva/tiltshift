"""Mills Building, 220 Montgomery Street. Original geometry in metres. See source.json.

Local +X runs east along Bush Street and +Y north along Montgomery Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(
    name="Mills Building", at=[-122.4018819, 37.7913418], angle=9.194,
    group="building", view=[-8, -4, 22, 18.6, 33, 47], detail=54,
    replace=[[(-41.7, -22.4), (41.8, -22.4), (41.1, 19.8), (-24.3, 20.1), (-24.3, 26.6), (-41.4, 26.6)]])

# Plane of the recessed window bays. Street skins stand FRONT metres ahead of it.
W, E, S, N, NW, NOTCH = -40.95, 41.4, -22.0, 20.2, 27.0, -24.2
FRONT = .45
ROOF_Z, RIM = 43.4, 44.3
RING = [(W, S), (E, S), (E, N), (NOTCH, N), (NOTCH, NW), (W, NW)]
COURTS = [((-23.9, -9.3, -6.7, 6.7), 10.8), ((7.3, -9.3, 32.7, 6.4), 10.3)]

MARBLE, MARBLE_TRIM = ashlar("c6cacb"), "d4d6d4"
BRICK, BAND = brick("ba9c78"), "a68763"
TERRA, SHAFT, TRIM = "c7a577", "b98d6b", "d0b385"
CORNICE, COPPER = "a48d70", "6f9187"
PLAIN = brick("c4b498")
ROOF, ROOF_PALE, CURB = "858c8e", "a3a9a8", "b9b3a6"
DARK, SHOP = glass("303b42"), glass("35434a")
ROOM, STORE = window("646a66"), window("7a7768")
SASH = "2b3234"

# Bay centres measured from the recesses, in local X on Bush and local Y on Montgomery.
BUSH = [[-34.1+3.39*i for i in range(9)], [-2.7+3.39*i for i in range(6)],
        [23.25+3.57*i for i in range(4)]]
BUSH_PLAIN = [-38.2, 18.65, 37.9]
MONT = [[-15.3+3.4*i for i in range(11)]]
MONT_PLAIN = [-19.85, 23.25]
DOOR = 1.7
SHAFTS = [14.5, 18.3, 22.1, 25.9]      # sills of floors four to seven
R, SPRING, ARCH_TOP = 1.2, 32.2, 33.65


def occupied(face, bay, floor):
    return (face*47+bay*29+floor*61+bay*floor*13+floor*floor*7) % 23 < 4


def slab(w, a, b, z, top, out, tint, back=0., ends=True, under=True, lid=True):
    """A projecting band with only its exposed faces."""
    p, q = w.pt, w.model.quad
    q(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), tint)
    if lid:
        q(p(a, top, out), p(b, top, out), p(b, top, back), p(a, top, back), tint)
    if under:
        q(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), tint)
    if ends:
        q(p(b, z, out), p(b, z, back), p(b, top, back), p(b, top, out), tint)
        q(p(a, z, back), p(a, z, out), p(a, top, out), p(a, top, back), tint)


def arc(s, z, r, n):
    return [(s-r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]


def spandrel(w, s, z, r, top, out, tint, n, soffit=True):
    """Fill between a half-round opening and the straight course above it."""
    p, q = w.pt, w.model.quad
    line = arc(s, z, r, n)
    for (a, h), (b, k) in zip(line, line[1:]):
        q(p(a, h, out), p(b, k, out), p(b, top, out), p(a, top, out), tint)
        if soffit:
            q(p(a, h, 0), p(b, k, 0), p(b, k, out), p(a, h, out), tint)


def ring(w, s, z, r1, o1, r2, o2, tint, n):
    """A moulded arch band from radius r1 to the larger r2."""
    p = w.pt
    a, b = arc(s, z, r1, n), arc(s, z, r2, n)
    for i in range(n):
        w.model.quad(p(*a[i], o1), p(*a[i+1], o1), p(*b[i+1], o2), p(*b[i], o2), tint)


def sash(m, w, s, z, wide, high, face, bay, floor, out, trim=None):
    w.panel(s, z, wide, high, ROOM if occupied(face, bay, floor) else DARK, out+.05)
    if m.detail:
        w.panel(s, z+high*.5, wide, .09, SASH, out+.08)
        if trim:
            w.panel(s, z-.16, wide+.44, high+.38, trim, out+.025)
            slab(w, s-wide/2-.28, s+wide/2+.28, z-.24, z, out+.16, trim, out, ends=False)


def street(m, w, face, groups, plain, corner, ground, door=None):
    """One street front. Bay positions are distances along the wall."""
    lo, hi = (-FRONT, w.length) if corner else (0, w.length)
    arches = [s for g in groups for s in g]
    bays = sorted(arches+plain)
    key = {s: i for i, s in enumerate(bays)}

    def course(z, top, out, tint, skip=None):
        a, b = (-out, hi) if corner else (lo, hi)
        spans = [(a, b)] if skip is None else [(a, door-skip), (door+skip, b)]
        for c, d in spans:
            slab(w, c, d, z, top, out, tint)

    # Marble ground floor: square piers with dark shop bays between them.
    cuts = [s for s in bays if door is None or abs(s-door) > 4.5]
    opening = {s: 1.55 if s in plain else 2.35 for s in cuts}
    edges = [lo]+[x for s in cuts for x in (s-opening[s]/2, s+opening[s]/2)]+[hi]
    for a, b in zip(edges[::2], edges[1::2]):
        parts = [(a, b)]
        if door is not None and a < door < b:
            parts = [(a, door-5.2), (door+5.2, b)]
        for c, d in parts:
            slab(w, c, d, -2.6, 4.0, FRONT, MARBLE, under=False, lid=False)
            if m.detail and d-c > .5:
                slab(w, c-.05, d+.05, 3.35, 3.85, FRONT+.1, MARBLE_TRIM, FRONT)
                z = ground((c+d)/2)
                slab(w, c-.04, d+.04, z-.4, z+.45, FRONT+.08, MARBLE_TRIM, FRONT)
    for s in cuts:
        k, z = key[s], ground(s)
        w.panel(s, z+.45, opening[s], 4.0-z-.45, STORE if (k*7+face*3) % 5 == 1 else SHOP, .06)
        w.panel(s, -2.6, opening[s], z+3.05, "4a4c4a", .1)
        if m.detail:
            w.panel(s, 2.95, opening[s], .12, SASH, .1)

    # Tall second floor windows in plain marble, under a projecting string course.
    skip = None if door is None else 5.2
    for a, b in ([(lo, hi)] if door is None else [(lo, door-5.2), (door+5.2, hi)]):
        slab(w, a, b, 4.0, 9.8, FRONT, MARBLE, lid=False)
    course(3.95, 4.3, FRONT+.14, MARBLE_TRIM, skip)
    for s in cuts:
        sash(m, w, s, 5.4, 1.6, 3.55, face, key[s], 1, FRONT, MARBLE_TRIM)
    course(9.8, 10.25, .85, MARBLE_TRIM)

    # Banded brick third floor.
    slab(w, lo, hi, 10.25, 13.75, FRONT, BRICK, lid=False, under=False)
    if m.detail:
        for z in (10.75, 11.45, 12.15, 12.85):
            w.panel((lo+hi)/2, z, hi-lo, .16, BAND, FRONT+.02)
    for s in bays:
        sash(m, w, s, 10.5, 1.6, 2.7, face, key[s], 2, FRONT, TRIM)
    course(13.75, 14.2, .72, TRIM)

    # Plain end walls and clustered piers frame the five-storey arcade.
    edges = [lo]+[x for s in arches for x in (s-R, s+R)]+[hi]
    for a, b in zip(edges[::2], edges[1::2]):
        broad = b-a > 3
        slab(w, a, b, 14.2, ARCH_TOP, FRONT, BRICK if broad else SHAFT, lid=False, under=False)
        if broad:
            continue
        slab(w, a-.06, b+.06, SPRING-.55, SPRING, FRONT+.2, TRIM, FRONT)
        if m.detail:
            slab(w, a-.04, b+.04, 14.2, 14.65, FRONT+.2, TRIM, FRONT)
            for t in (.2, .5, .8):
                s, r = a+(b-a)*t, .15 if t != .5 else .2
                p = w.pt
                for u, v, x, y in ((-r, 0, 0, r), (0, r, r, 0)):
                    m.quad(p(s+u, 14.65, FRONT+v), p(s+x, 14.65, FRONT+y),
                           p(s+x, SPRING-.55, FRONT+y), p(s+u, SPRING-.55, FRONT+v), SHAFT)
    n = 8 if m.detail else 4
    for s in arches:
        k = key[s]
        for f, z in enumerate(SHAFTS):
            sash(m, w, s, z, 1.75, 2.45, face, k, 3+f, 0)
            if m.detail and f:
                slab(w, s-R, s+R, z-.3, z-.05, .2, TRIM, ends=False)
        tint = ROOM if occupied(face, k, 7) else DARK
        if m.detail:
            slab(w, s-R, s+R, 29.35, 29.6, .2, TRIM, ends=False)
            w.arch(s, 29.65, 1.75, 3.45, tint, .05, 6)
            w.panel(s, 31.1, 1.75, .09, SASH, .08)
        else:
            w.panel(s, 29.65, 1.75, 3.1, tint, .05)
        spandrel(w, s, SPRING, R, ARCH_TOP, FRONT, TERRA, n)
        if m.detail:
            ring(w, s, SPRING, R, FRONT+.1, R+.36, FRONT+.1, TRIM, n)
    for i, s in enumerate(plain):
        for f, z in enumerate(SHAFTS+[29.65]):
            sash(m, w, s, z, 1.55, 2.4, face, key[s], 3+f, FRONT, TRIM)

    # Ninth floor, corbel table, small attic windows and deep cornice.
    slab(w, lo, hi, ARCH_TOP, 42.3, FRONT, BRICK, lid=False, under=False)
    if m.detail:
        w.panel((lo+hi)/2, 33.68, hi-lo, .28, TRIM, FRONT+.12)
    for s in bays:
        sash(m, w, s, 34.3, 1.5, 2.35, face, key[s], 8, FRONT, TRIM)
    course(38.35, 39.0, FRONT+.5, TRIM)
    if m.detail:
        count = round((hi-lo)/1.13)
        for i in range(count):
            s = lo+(hi-lo)*(i+.5)/count
            w.panel(s, 37.75, .62, .6, BAND, FRONT+.03)
    attic = [s+d for s in plain for d in (-.95, .95)]
    for g in groups:
        count = round((g[-1]-g[0])/2.267)
        attic += [g[0]+(g[-1]-g[0])*i/count for i in range(count+1)]
    for i, s in enumerate(sorted(attic)):
        sash(m, w, s, 39.35, 1.25, 2.2, face, i, 9, FRONT)
    course(42.3, 42.95, .8, TRIM)
    course(42.95, 43.75, 1.2, CORNICE)
    course(43.75, RIM, 1.5, CORNICE)
    if m.detail:
        a, b = (-1.5, hi) if corner else (lo, hi)
        w.panel((a+b)/2, RIM-.16, b-a, .16, COPPER, 1.53)

    if door is not None:
        entrance(m, w, door, ground(door))


def entrance(m, w, s, z):
    """Nested marble arches over a glazed lobby door. No name panel."""
    spring, n = 4.3, 14 if m.detail else 8
    spandrel(w, s, spring, 5.2, 9.8, FRONT, MARBLE, n, False)
    ring(w, s, spring, 4.0, FRONT+.1, 5.2, FRONT+.1, MARBLE_TRIM, n)
    ring(w, s, spring, 3.1, .32, 4.0, FRONT+.1, "bfc0bb", n)
    ring(w, s, spring, 2.35, .06, 3.1, .32, MARBLE_TRIM, n)
    for side in (-1, 1):
        a, b = sorted((s+side*3.75, s+side*5.2))
        slab(w, a, b, -2.6, spring, FRONT+.1, MARBLE, under=False)
        a, b = sorted((s+side*2.35, s+side*3.75))
        slab(w, a, b, -2.6, spring, .2, MARBLE, under=False)
        a, b = sorted((s+side*2.3, s+side*5.25))
        slab(w, a, b, 3.75, spring, FRONT+.24, MARBLE_TRIM)
        if m.detail:
            for d in (2.65, 3.0, 3.35, 3.65):
                x, y = w.xy(s+side*d, .34)
                m.column(x, y, z, .13, 3.75-z, "b39d92", 6, cap=False)
    w.panel(s, z, 4.7, spring-z, warm("8a6a42"), .05)
    line = arc(s, spring, 2.35, n)
    for (a, h), (b, k) in zip(line, line[1:]):
        m.tri(w.pt(s, spring, .05), w.pt(b, k, .05), w.pt(a, h, .05), warm("8a6a42"))
    slab(w, s-2.35, s+2.35, 4.15, 4.4, .16, SASH)
    for d in (-1.2, 0, 1.2):
        w.panel(s+d, z, .14, 4.2-z, SASH, .1)


def rear(m, w, face, bottom, step=3.4):
    """Light courts and the lane wall, with plain punched windows."""
    n = max(2, round(w.length/step))
    for f in range(8):
        z = 12.0+3.78*f
        if z < bottom+.5:
            continue
        if not m.detail:
            w.panel(w.length/2, z, w.length-1.6, 2.0, glass("59645f"), .04)
        for i in range(n):
            on = occupied(face, i, f)
            if m.detail or on:
                w.panel(w.length*(i+.5)/n, z, 1.6, 2.0, ROOM if on else DARK, .07)


def build(m):
    holes = [[(a, b), (c, b), (c, d), (a, d)] for (a, b, c, d), _ in COURTS]
    m.sides(RING, -2.6, RING, ROOF_Z, BRICK)
    m.cap(RING, ROOF_Z, ROOF, holes)

    south, west = m.wall((W, S), (E, S)), m.wall((W, NW), (W, S))
    street(m, south, 0, [[x-W for x in g] for g in BUSH], [x-W for x in BUSH_PLAIN], True,
           lambda s: .8-1.7*s/(E-W))
    street(m, west, 1, [[NW-y for y in g[::-1]] for g in MONT], [NW-y for y in MONT_PLAIN], False,
           lambda s: .8, NW-DOOR)

    # North and east copings. The street cornices already close the other sides.
    for x, y, w, d in (((NOTCH+E)/2, N-.2, E-NOTCH, .4), (E-.2, (S+N)/2, .4, N-S-.8),
                       ((W+NOTCH)/2, NW-.2, NOTCH-W, .4), (NOTCH-.2, (N+NW)/2, .4, NW-N-.8)):
        m.box(x, y, ROOF_Z, w, d, RIM-ROOF_Z, CURB, bottom=False)
    lane = m.wall((E, N), (NOTCH, N))
    lane.panel(lane.length/2, -2.6, lane.length, ROOF_Z+2.6, PLAIN, .03)
    rear(m, lane, 2, 10)

    # Two deep light courts, each with a low glazed roof at the bottom.
    for k, ((a, b, c, d), floor) in enumerate(COURTS):
        inside = holes[k][::-1]
        m.sides(inside, floor, inside, ROOF_Z, PLAIN)
        m.cap(holes[k], floor, ROOF_PALE)
        for i, w in enumerate(m.walls(inside)):
            rear(m, w, 3+4*k+i, floor)
        for x, y, u, v in (((a+c)/2, b-.15, c-a+.6, .3), ((a+c)/2, d+.15, c-a+.6, .3),
                           (a-.15, (b+d)/2, .3, d-b), (c+.15, (b+d)/2, .3, d-b)):
            m.box(x, y, ROOF_Z, u, v, .45, CURB, bottom=False)
    for x0, x1, y0, y1, z, top in ((-19.6, -11.5, -4.0, 2.2, 10.8, 14.0), (10.5, 28.3, -3.2, 1.6, 10.3, 12.2)):
        y, pane = (y0+y1)/2, glass("7d959a")
        m.quad((x0, y0, z), (x1, y0, z), (x1, y, top), (x0, y, top), pane)
        m.quad((x1, y1, z), (x0, y1, z), (x0, y, top), (x1, y, top), pane)
        m.tri((x0, y1, z), (x0, y0, z), (x0, y, top), pane)
        m.tri((x1, y0, z), (x1, y1, z), (x1, y, top), pane)

    def block(x0, x1, y0, y1, top, tint, cap=None, z=ROOF_Z):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap or tint, bottom=False)

    # Raised Montgomery wing, lift penthouse and smaller plant, all at surveyed levels.
    plant, unit = "b5ac9c", metal("aeb4b3")
    block(-37.0, -24.3, -14.0, 21.4, 46.4, plant, ROOF_PALE)
    block(-33.7, -24.3, -3.8, 6.7, 51.4, "bfb5a3", ROOF_PALE, 46.4)
    block(-35.3, -33.7, -.6, 3.8, 48.7, plant, ROOF_PALE, 46.4)
    block(-30.5, -24.3, 6.7, 8.4, 48.7, plant, ROOF_PALE, 46.4)
    block(-29.1, -26.0, 8.4, 10.6, 52.1, unit, z=46.4)
    block(-33.1, -31.4, 0, 2, 52.7, plant, z=51.4)
    block(-30.0, -24.3, -3.8, -3.2, 52.9, plant, z=51.4)
    block(-24.9, -24.3, -3.2, 6.7, 52.9, plant, z=51.4)
    block(-23.8, -10.4, -15.8, -10.0, 47.7, plant, ROOF_PALE)
    block(-12.8, -9.0, 11.3, 14.7, 46.9, unit)
    block(2.4, 4.3, 11.4, 15.6, 46.5, unit)
    block(-5.2, 0, 7.2, 8.2, 45.4, unit)
    block(8.5, 11.4, 12.8, 14.3, 45.3, unit)
    block(-.15, .15, -21.6, 19.8, 44.15, CURB)       # old party line across the roof
    if m.detail:
        for x, y in ((14.5, -14.8), (17, -14.8), (28, 10.8), (22.5, 10.5), (-18, 15), (37, 11.8)):
            block(x-.8, x+.8, y-.5, y+.5, 44.3, unit)
        penthouse = m.wall((-33.7, 6.7), (-33.7, -3.8))
        for i in range(3):
            penthouse.panel(1.8+3.4*i, 49.0, 1.3, 1.5, DARK, .04)

    # Flagpole centred over the Montgomery entrance.
    m.column(-40.7, DOOR, ROOF_Z, .15, 57.4-ROOF_Z, metal("d3d5d2"), 6, .08)
