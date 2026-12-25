"""115 Sansome Street, 1912. Stone base, buff brick shaft, two-tier colonnade.

Local -Y faces Bush Street and +X faces Sansome Street. Roof levels come from
the laser survey, in metres above the mean sidewalk. See source.json.
"""
from math import cos, pi, sin
from zlib import crc32

from art import ashlar, brick, earcut, edges, glass, lit, metal, np, warm, window

W, E, S, N = -10.4, 10.4, -20.3, 21.3
PLACE = dict(name="115 Sansome Street", at=[-122.4010481, 37.7914375], angle=8.97,
             group="building", view=[4, -9, 31, 19.1, 45, -62], detail=60,
             replace=[[(-11.1, -21.2), (11.1, -21.2), (11.1, 21.2), (-11.1, 21.2)]])

DECK, RAIL, TALL, POLE = 50.25, 51.65, 62.35, 65.2
CORNER, FLOOR, SHAFT = 3.9, 3.75, 10.95
STONE, TRIM_STONE = ashlar("c9b793"), "d3c4a4"
BRICK, SIDE = brick("b5a58c"), brick("a5977f")
CREAM, TRIM, SHADE = "e3dbc8", "ece5d4", "c9bfa9"
COPPER, PATINA, IRON = metal("303d36"), metal("56705f"), "3b413c"
DARK, SHOP = glass("44545a"), glass("4c5a5c")
ROOMS = (window("6f6a59"), window("77705c"), window("666a63"))
ROOF, GREY, HOUSE, PALE = "a99e92", "a8adaf", "cbbfa9", "d9d8d2"
JAMB, IN = "8b7b66", -.28


def room(side, floor, bay):
    """The same occupied rooms at both detail levels."""
    k = crc32(f"115/{side}/{floor}/{bay}".encode())
    return ROOMS[k//100 % 3] if k % 100 < 17 else None


def ring(o=0):
    """Outline grown over three free sides. The north side is a party wall."""
    return [(W-o, S-o), (E+o, S-o), (E+o, N), (W-o, N)]


def course(m, z, h, out, tint, back=-.05, under=True):
    """One continuous molding with mitred corners."""
    a, b = ring(out), ring(back)
    m.sides(a, z, a, z+h, tint)
    m.cap(a, z+h, tint, holes=[b])
    if under:
        m.cap(a, z, tint, holes=[b])


def face(m, wall, outer, holes, tint):
    points = outer + [p for h in holes for p in h]
    ends = np.cumsum([len(outer)] + [len(h) for h in holes], dtype=np.uint32)
    for t in earcut.triangulate_float64(np.array(points, dtype=np.float64), ends).reshape(-1, 3):
        a, b, c = (points[n] for n in t)
        if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
            b, c = c, b
        m.tri(*(wall.pt(*p) for p in (a, b, c)), tint)


def path(s, z, w, h, arched=False, n=8):
    """Opening outline, clockwise as seen from the street."""
    if not arched:
        return [(s-w/2, z), (s-w/2, z+h), (s+w/2, z+h), (s+w/2, z)]
    r = w/2
    return ([(s-r, z)] + [(s-r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)] + [(s+r, z)])


def band(m, wall, a, b, z, top, tint, holes, jamb=JAMB):
    """A strip of wall. Close up, its openings are real recesses."""
    face(m, wall, [(a, z), (b, z), (b, top), (a, top)], holes if m.detail else [], tint)
    if m.detail:
        for h in holes:
            for p, q in edges(h):
                m.quad(wall.pt(*p), wall.pt(*q), wall.pt(*q, IN), wall.pt(*p, IN), jamb)


def pane(m, wall, s, z, w, h, tint, arched=False):
    out = IN+.02 if m.detail else .05
    if arched:
        wall.arch(s, z, w, h, tint, out, 8 if m.detail else 4)
    else:
        wall.panel(s, z, w, h, tint, out)
    if m.detail:
        wall.panel(s, z+h*.48, w, .1, IRON, out+.04)


def pair(m, wall, s, z, h, side, floor, bay):
    """Two sashes in a broad opening. Dark neighbors share a pane far away."""
    tints = [room(side, floor, bay+i) for i in range(2)]
    if not m.detail and tints == [None, None]:
        wall.panel(s, z, 3.05, h, DARK, .05)
        return
    for q, tint in zip((-.7625, .7625), tints):
        pane(m, wall, s+q, z, 1.525, h, tint or DARK)
    if m.detail:
        wall.panel(s, z, .2, h, IRON, IN+.08)


def engaged(m, wall, s, z, h):
    """Half column with a square base and a simplified capital."""
    n, r = (6, .27) if m.detail else (3, .27)
    at = [wall.xy(s-r*cos(pi*i/n), .02+r*sin(pi*i/n)) for i in range(n+1)]
    for a, b in zip(at, at[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), TRIM)
    if m.detail:
        wall.box(s, z, .68, .66, .28, TRIM)
        wall.box(s, z+h-.5, .62, .64, .32, SHADE)
        wall.box(s, z+h-.18, .74, .76, .18, TRIM)


def street_floor(m, wall, side, pairs, step):
    L, holes, bays = wall.length, [], []
    door = pairs//2
    for i in range(-1, pairs+1):
        inside = 0 <= i < pairs
        s = CORNER+step*(i+.5) if inside else (2.05 if i < 0 else L-2.05)
        w = 3.25 if inside else 2.0
        arched = i == door
        spec = (s, .1, 3.0, 5.65, True) if arched else (s, .75, w, 4.75, False)
        bays.append((i, spec))
        holes.append(path(*spec, 10))
    band(m, wall, 0, L, -1.3, 6.4, STONE, holes, TRIM_STONE)
    out = IN+.02 if m.detail else .05
    for i, (s, z, w, h, arched) in bays:
        if arched:
            wall.arch(s, z, w, h, SHOP, out, 10 if m.detail else 6)
            wall.panel(s, 3.05, 1.15, .75, warm("85775c"), out+.02)
            wall.box(s, 5.62, .5, .4, .8, TRIM_STONE, .08)
            for q in (-2.02, 2.02):
                wall.box(s+q, 3.0, .24, .24, .5, lit("e8c68c"), .22)
            if m.detail:
                wall.box(s, 2.85, w, .12, .16, IRON, out+.08)
                for q in (-.62, .62):
                    wall.box(s+q, z, .09, .1, 2.8, IRON, out+.08)
                for j in range(9):
                    a = pi*(j+.5)/9
                    if j != 4:
                        k = [(s+q*cos(b), 4.25+q*sin(b)) for q, b in
                             ((1.53, a-.15), (2.0, a-.15), (2.0, a+.15), (1.53, a+.15))]
                        m.quad(*(wall.pt(*p, .06) for p in k), TRIM_STONE)
            continue
        wall.panel(s, z, w, h, SHOP, out)
        # A few cafe tables stay lit near the corner, in separate small panes.
        if (side, i) in {("bush", 2), ("bush", pairs), ("sansome", -1), ("sansome", 1)}:
            q = w/4 if i % 2 else -w/4
            wall.panel(s+q*.98, 1.35, w*.36, 1.75, window("7a6d54"), out+.02)
        if m.detail:
            wall.box(s, 3.75, w, .12, .2, IRON, out+.08)
            for q in (-w/6, w/6) if w > 3 else (0,):
                wall.box(s+q, z, .1, .1, h, IRON, out+.08)
            wall.box(s, .55, w+.3, .3, .2, TRIM_STONE, .04)
            if side == "sansome" and i >= 2:
                wall.panel(s, -.45, 1.5, .55, DARK, .03)


def street_front(m, wall, side, pairs):
    L = wall.length
    step = (L-2*CORNER)/pairs
    middle = [CORNER+step*(i+.5) for i in range(pairs)]
    ends = [(2.05, 0), (L-2.05, 2*pairs+1)]
    street_floor(m, wall, side, pairs, step)

    # Second floor and six brick floors share the paired bay rhythm.
    levels = [(6.4, SHAFT, 7.35, 2.25, STONE)]
    levels += [(SHAFT+FLOOR*f, SHAFT+FLOOR*(f+1), SHAFT+FLOOR*f+.8, 2.2, BRICK) for f in range(6)]
    for f, (z, top, sill, h, tint) in enumerate(levels):
        holes = [path(s, sill, 3.05, h) for s in middle] + [path(s, sill, 1.45, h) for s, _ in ends]
        band(m, wall, 0, L, z, top, tint, holes)
        for i, s in enumerate(middle):
            pair(m, wall, s, sill, h, side, f, 2*i+1)
        for s, bay in ends:
            pane(m, wall, s, sill, 1.45, h, room(side, f, bay) or DARK)
        if f:
            for s, w in [(s, 3.45) for s in middle] + [(s, 1.85) for s, _ in ends]:
                if m.detail:
                    wall.box(s, sill-.2, w, .24, .2, TRIM, .06)
                    wall.box(s, sill+h, w, .14, .3, TRIM, .04)
                else:
                    wall.panel(s, sill+h, w, .3, TRIM, .05)

    # Two tiers, each two floors tall. Brick corners frame the lower tier.
    singles = [(CORNER+step*(i+.5)/2, i+1) for i in range(2*pairs)]
    everything = [ends[0]] + singles + [ends[1]]
    columns = [CORNER+step*i/2 for i in range(2*pairs+1)]
    for tier, z, top, rows in ((0, 33.45, 41.1, ((34.7, 2.3), (38.1, 2.3))),
                               (1, 41.1, 48.2, ((42.25, 2.15), (45.0, 2.3)))):
        def holes(group):
            return [path(s, a, 1.3, h, tier and j) for j, (a, h) in enumerate(rows) for s, _ in group]
        if tier:
            band(m, wall, 0, L, z, top, CREAM, holes(everything), SHADE)
        else:
            c = CORNER-.45
            band(m, wall, 0, c, z, top, BRICK, holes(ends[:1]))
            band(m, wall, c, L-c, z, top, CREAM, holes(singles), SHADE)
            band(m, wall, L-c, L, z, top, BRICK, holes(ends[1:]))
        for j, (a, h) in enumerate(rows):
            for s, bay in everything:
                pane(m, wall, s, a, 1.3, h, room(side, 7+2*tier+j, bay) or DARK, tier and j)
        foot = 34.05 if not tier else 41.85
        head = 41.05 if not tier else 47.55
        for s in columns:
            engaged(m, wall, s, foot, head-foot)
        for s, _ in singles if m.detail else ():
            wall.box(s, rows[1][0]-.72, 1.2, .1, .46, SHADE, .02)
        if tier:
            for s, _ in everything:
                # Low iron balconettes under the double windows.
                if m.detail:
                    wall.box(s, 41.95, 1.42, .42, .1, IRON, .24)
                    for k in range(5):
                        wall.box(s-.62+.31*k, 42.05, .06, .06, .55, IRON, .4)
                    wall.box(s, 42.6, 1.42, .08, .08, IRON, .4)
                else:
                    wall.panel(s, 41.95, 1.42, .7, IRON, .1)
            for s in (.5, L-.5):
                wall.box(s, foot, .8, .2, head-foot, TRIM, .04)
        elif m.detail:
            for s, _ in ends:
                for a, h in rows:
                    wall.box(s, a-.2, 1.7, .24, .2, TRIM, .06)
                    wall.box(s, a+h, 1.7, .14, .28, TRIM, .04)
    if side == "sansome":
        # Stone balcony over the northern bay.
        s = middle[-1]
        wall.box(s, 10.5, 4.3, 1.0, .3, TRIM_STONE, .55)
        wall.box(s, 10.8, 4.3, .18, .8, TRIM_STONE, .95)
        for q in (-2.06, 2.06):
            wall.box(s+q, 10.8, .18, .8, .8, TRIM_STONE, .5)


def crown(m, walls):
    course(m, 47.5, .6, .2, TRIM)
    course(m, 48.45, .5, .98, COPPER)
    a, b = ring(.98), ring(1.08)
    m.sides(a, 48.95, b, 49.3, PATINA)
    m.cap(b, 49.3, PATINA, holes=[ring(-.02)])
    # Parapet base, open balustrade between piers and a continuous rail.
    outer, inner = ring(), [(W+.55, S+.55), (E-.55, S+.55), (E-.55, N-.4), (W+.55, N-.4)]
    top = 50.45 if m.detail else RAIL
    m.sides(outer, 48.2, outer, top, CREAM)
    m.cap(outer, top, TRIM, holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], top, SHADE)
    m.cap(inner, DECK, GREY)
    if not m.detail:
        return
    m.sides(outer, RAIL-.28, outer, RAIL, TRIM)
    m.sides(inner[::-1], RAIL-.28, inner[::-1], RAIL, TRIM)
    m.cap(outer, RAIL, TRIM, holes=[inner])
    m.box(0, N-.2, top, E-W, .4, RAIL-.28-top, CREAM, top=False, bottom=False)
    for wall, bays in ((walls[0], 4), (walls[1], 8), (walls[3], 8)):
        L = wall.length
        # Dark copper brackets carry the broad eave.
        n = round(L/1.2)
        for i in range(n):
            wall.box((i+.5)*L/n, 48.1, .3, .75, .35, COPPER, .55)
        for i in range(bays+1):
            s = .6+(L-1.2)*i/bays
            wall.box(s, top, 1.2, .5, RAIL-.28-top, CREAM, -.28)
            if i == bays:
                break
            span = (L-1.2)/bays-1.2
            k = max(3, round(span/.46))
            for j in range(k):
                x, y = wall.xy(s+.6+span*(j+.5)/k, -.28)
                m.column(x, y, top, .1, RAIL-.28-top, TRIM, 4, cap=False, phase=pi/4)


def block(m, w, e, s, n, top, tint, roof, z=DECK, curb=.3):
    """Rooftop room with a shallow edge curb close up."""
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=roof, bottom=False)
    if m.detail and curb:
        r = [(w, s), (e, s), (e, n), (w, n)]
        i = [(w+.2, s+.2), (e-.2, s+.2), (e-.2, n-.2), (w+.2, n-.2)]
        m.sides(r, top, r, top+curb, tint)
        m.sides(i[::-1], top, i[::-1], top+curb, tint)
        m.cap(r, top+curb, TRIM, holes=[i])


def rooftop(m):
    block(m, -7.7, 8, 11.3, 19, 54.0, HOUSE, ROOF, curb=.2)
    block(m, .9, 5.9, 19, N-.45, 53.4, HOUSE, ROOF, curb=0)
    block(m, -.8, 4.8, 9, 11.3, 54.05, HOUSE, ROOF, curb=0)
    block(m, -.7, 1.6, 9, 11.25, 61.25, HOUSE, GREY, curb=0)
    # Sloping stair roof climbs east to the narrow shaft.
    q = [(-6, 9), (-.7, 9), (-.7, 10.8), (-6, 10.8)]
    for (a, b) in edges(q):
        za, zb = (56.4 if p[0] < -1 else 58.6 for p in (a, b))
        m.quad((*a, DECK), (*b, DECK), (*b, zb), (*a, za), HOUSE)
    m.quad(*[(*p, 56.4 if p[0] < -1 else 58.6) for p in q], GREY)
    # South penthouse, two-story office penthouse, then the tall lift house.
    block(m, -5, 5, -16.8, -12.4, 54.05, HOUSE, ROOF, curb=.15)
    block(m, .9, 3.3, -17.8, -16.4, 55.4, HOUSE, GREY, curb=0)
    block(m, -4.8, 4.9, -12.4, 2.5, 57.4, HOUSE, PALE, curb=.32)
    block(m, -5.2, 4.6, 2.45, 9.05, TALL, HOUSE, GREY, curb=.35)
    # Projecting dark eave around the office penthouse.
    eave, wall = [(-5.3, -12.9), (5.35, -12.9), (5.35, 9), (-5.3, 9)], [(-4.8, -12.4), (4.6, -12.4), (4.6, 9), (-4.8, 9)]
    m.sides(eave, 57.2, eave, 57.62, COPPER)
    for z in (57.2, 57.62):
        m.cap(eave, z, COPPER, holes=[wall])
    east = m.wall((4.9, -12.4), (4.9, 2.5))
    west = m.wall((-4.8, 2.5), (-4.8, -12.4))
    south = m.wall((-4.8, -12.4), (4.9, -12.4))
    for side, wall, n in (("e", east, 7), ("w", west, 7), ("s", south, 5)):
        for f, z in enumerate((51.4, 54.75)):
            if side == "s" and not f:
                continue
            for i in range(n):
                s = wall.length*(i+.5)/n
                wall.panel(s, z, 1.15, 1.75, room("p"+side, f, i) or DARK, .05)
                if m.detail:
                    wall.box(s, z-.12, 1.35, .14, .12, TRIM, .05)
                    wall.panel(s, z+.85, 1.15, .09, IRON, .08)
    lift = m.wall((-5.2, 2.45), (4.6, 2.45))
    for s in (6.1, 8.1):
        lift.panel(s, 59.2, .85, 1.5, DARK, .05)
    # Main equipment groups follow the survey at both scales.
    plant = metal("b7b9b5")
    for x, y, z, w, d, h in ((2.55, 7.2, TALL, 1.0, 1.1, 1.7), (-4.3, 7.4, TALL, 1.0, 1.3, .95),
                             (-2.6, -1.0, 57.4, .8, 5.0, 1.2), (.4, 1.3, 57.4, 1.4, 1.5, 1.8),
                             (-1.9, 15.2, 54.0, 1.9, 1.9, .9), (7.3, 6.3, DECK, 2.2, 1.6, .75),
                             (-6.9, 10.1, DECK, 1.3, 1.6, 1.15), (7.6, 10.1, DECK, 1.3, 1.6, 1.15)):
        m.box(x, y, z, w, d, h, plant, bottom=False)
    # Flagpole at the street corner, without a flag.
    m.column(8.2, -18.8, DECK, .13, POLE-DECK-.25, "d8d8d2", 6 if m.detail else 3, upper=.07, cap=False)
    m.column(8.2, -18.8, POLE-.25, .13, .25, "c5a767", 6 if m.detail else 3)
    if m.detail:
        m.box(8.2, -18.8, DECK, .8, .8, .35, SHADE, bottom=False)
        for x, y in ((-6.3, 13), (3.5, 14.2), (5.8, 17), (1.5, 17.6), (-5.1, 17.2)):
            m.column(x, y, 54, .16, .6, plant, 6)
        for x, y in ((2.8, -9), (-1, -8), (3, -4)):
            m.box(x, y, 57.4, .9, .9, .35, plant, bottom=False)


def build(m):
    walls = m.walls(ring())
    street_front(m, walls[0], "bush", 3)
    street_front(m, walls[1], "sansome", 7)
    # Plain party wall and the lane side, whose windows are estimated.
    for wall in walls[2:]:
        wall.panel(wall.length/2, -1.3, wall.length, 49.5, SIDE, 0)
    lane = walls[3]
    for f in range(10):
        for i in range(9):
            s, z = 2.6+i*4.55, 7.4+f*3.8
            lane.panel(s, z, 1.4, 2.05, room("lane", f, i) or DARK, .05)
            if m.detail:
                lane.box(s, z-.15, 1.65, .16, .15, TRIM, .05)
                lane.panel(s, z+1, 1.4, .1, IRON, .08)
    course(m, 6.35, .45, .22, TRIM_STONE)
    course(m, 10.35, .3, .3, TRIM_STONE)
    course(m, 10.65, .32, .55, TRIM_STONE)
    course(m, 33.4, .3, .18, TRIM)
    course(m, 33.7, .3, .34, TRIM)
    course(m, 41.05, .35, .2, TRIM)
    course(m, 41.4, .4, .45, TRIM)
    crown(m, walls)
    rooftop(m)
