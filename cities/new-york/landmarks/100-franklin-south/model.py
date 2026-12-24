"""100 Franklin Street, the six-storey south building at Sixth Avenue."""
from math import atan2, cos, hypot, pi, sin
from random import Random

from art import brick, clear_glass, glass, metal, warm, window

SW, SE, NE = (-8.65, -7.6), (.24, -12.99), (7.55, 16.1)
TIP, REAR = (5.9, 17.12), (4.5, 14.8)
PLAN = [SW, SE, NE, TIP, REAR]

PLACE = dict(name="100 Franklin Street", at=[-74.0054594, 40.7185255], angle=0,
             group="building", view=[0, 0, 11, 19.85, 58, -16],
             anchor=[0, 0, 26], detail=60, replace=[PLAN])

BRICK = brick("b56a53")
BASE = brick("9d5746")
SOLDIER = "b98875"
REVEAL = "6d352b"
VOID = "3b211e"
FRAME = metal("2b2a2b")
ROOF = metal("46423f")
DECK = "bdb9b0"

ARCH, SPRING, BAND, FLOOR, STEP = 2.45, 1.3, 3.75, 5.0, 3.45
PARAPET, SOFFIT, TOP = 19.2, 22.15, 22.85

# Openings as (centre, width), second to fifth floors, from the Franklin corner.
SOUTH = [(1.95, 1.4), (5.35, 3.1), (8.85, 1.5)]
EAST = [
    [(2.3, 2.6), (5.9, 1.8), (9.9, .8), (12.6, .75), (14.8, .75), (20.4, 1), (21.8, .55), (24, .75)],
    [(2.3, 2.6), (5.1, .7), (6.8, .5), (10.6, .85), (15, .75), (20.2, 1.35), (21.8, .55), (24, .75)],
    [(2.3, 2.6), (5.9, 2), (9.8, .8), (12, 2.1), (20.2, 1.35), (21.8, .55), (24, .75)],
    [(2.3, 2.6), (5.6, 1.4), (7.5, .6), (9.9, .85), (13.6, .45), (19.8, 1.6), (23.7, .7), (25.2, 1.4)],
]
# Soldier-course groups share a lintel over neighbouring rooms.
LINTELS = [
    [(2.3, 3), (5.9, 2.2), (12.4, 6.2), (21, 2.7), (24, 1.2)],
    [(2.3, 3), (5.9, 2.8), (10.6, 1.4), (15, 1.2), (21, 2.7), (24, 1.2)],
    [(2.3, 3), (5.9, 2.4), (11.3, 4.2), (21, 2.7), (24, 1.2)],
    [(2.3, 3), (6.4, 3), (11.7, 5), (20, 2.2), (24.6, 3)],
]


def pane(side, floor, bay):
    n = (floor*47 + bay*29 + side*61 + floor*bay*13) % 23
    return warm("8d8478") if n < 3 else window("7f8d92") if n < 5 else \
        glass(("4c5c64", "5a6b72", "42525b")[n % 3])


def face(m, w, start, end, low, high, z0, z1, holes, tint, paint, depth=.32):
    """A masonry band with real recesses, leaving no wall behind the glass."""
    def rect(a, b, c, d, color, out=0):
        m.quad(w.pt(a, c, out), w.pt(b, c, out), w.pt(b, d, out), w.pt(a, d, out), color)
    if z0 > low:
        rect(start, end, low, z0, tint)
    if high > z1:
        rect(start, end, z1, high, tint)
    left = start
    for i, (s, width) in enumerate(holes):
        a, b, d = s-width/2, s+width/2, -depth
        rect(left, a, z0, z1, tint)
        left = b
        rect(a, b, z0, z1, paint(i), d)
        m.quad(w.pt(a, z0), w.pt(a, z0, d), w.pt(a, z1, d), w.pt(a, z1), REVEAL)
        m.quad(w.pt(b, z0, d), w.pt(b, z0), w.pt(b, z1), w.pt(b, z1, d), REVEAL)
        m.quad(w.pt(a, z0), w.pt(b, z0), w.pt(b, z0, d), w.pt(a, z0, d), REVEAL)
        m.quad(w.pt(a, z1, d), w.pt(b, z1, d), w.pt(b, z1), w.pt(a, z1), REVEAL)
        if m.detail:
            for t in ((a+.05, b-.05) if width < 1.2 else (a+.05, a+width*.36, b-.05)):
                w.panel(t, z0, .1, z1-z0, FRAME, d+.05)
            w.panel(s, z1-.1, width, .1, FRAME, d+.06)
    rect(left, end, z0, z1, tint)


def lintel(m, w, s, width, z, height):
    a, b, flare = s-width/2, s+width/2, .2
    m.quad(w.pt(a, z, .04), w.pt(b, z, .04), w.pt(b+flare, z+height, .04),
           w.pt(a-flare, z+height, .04), SOLDIER)
    if m.detail:
        n = max(3, round(width/.42))
        for i in range(1, n):
            t = i/n
            x, y = a+width*t, a-flare+(width+2*flare)*t
            m.quad(w.pt(x-.025, z, .06), w.pt(x+.025, z, .06),
                   w.pt(y+.025, z+height, .06), w.pt(y-.025, z+height, .06), "98634f")


def corner_arch(m, south, east):
    """One vault through the acute corner. Both street faces show half of it."""
    a, b = atan2(SW[1]-SE[1], SW[0]-SE[0]), atan2(NE[1]-SE[1], NE[0]-SE[0])
    middle, half = (a+b)/2, (a-b)/2
    along = (cos(middle), sin(middle))
    across = (sin(middle), -cos(middle))
    n = 9 if m.detail else 5
    cuts = [(0, ARCH)] + [(SPRING+(BAND-SPRING)*sin(pi*i/(2*n)), ARCH*cos(pi*i/(2*n)))
                          for i in range(n+1)]
    back = ARCH*cos(half)

    def inner(z, cut, side):
        r = side*cut*sin(half)
        return (SE[0]+along[0]*back+across[0]*r, SE[1]+along[1]*back+across[1]*r, z)

    length = south.length
    for (z, c), (t, d) in zip(cuts, cuts[1:]):
        s, u = south.pt(length-c, z), south.pt(length-d, t)
        e, v = east.pt(c, z), east.pt(d, t)
        l, p, r, q = inner(z, c, -1), inner(t, d, -1), inner(z, c, 1), inner(t, d, 1)
        m.quad(south.pt(length-ARCH, z), s, u, south.pt(length-ARCH, t), BASE)
        m.quad(e, east.pt(ARCH, z), east.pt(ARCH, t), v, BASE)
        m.quad(s, l, p, u, REVEAL)
        m.quad(r, e, v, q, REVEAL)
        m.quad(l, r, q, p, glass("536762"))
    if m.detail:
        door = m.wall(inner(0, ARCH, -1)[:2], inner(0, ARCH, 1)[:2])
        for s in (-.09, .09):
            door.panel(door.length/2+s, .9, .035, 1.2, metal("aeb0ab"), .07)
        door.panel(door.length/2, .04, .03, 2.7, FRAME, .05)


def base(m, south, east):
    corner_arch(m, south, east)
    shops = [(6.7, 1.8), (12.1, 5.2), (18.8, 3), (23.1, 2.4)]
    face(m, south, 0, south.length-ARCH, 0, BAND, .12, 3.6, [(5.35, 3.4)], BASE,
         lambda _: warm("7f8b80"), .4)
    face(m, east, ARCH, east.length, 0, BAND, .12, 3.6, shops, BASE,
         lambda i: warm("7f8b80") if i == 1 else glass("50645f"), .4)
    south.arch(1.85, 0, 1.7, 3.55, VOID, .04, 8 if m.detail else 5)
    south.panel(1.85, .05, 1.5, 2.1, glass("59666a"), .07)
    east.arch(28.4, 0, 1.9, 3.55, VOID, .04, 8 if m.detail else 5)
    # Brick corbels out above the shops, furthest at the Franklin corner.
    n = 4 if m.detail else 1
    def ring(t):
        t = t**.75
        k = .92*t
        x, y = SE
        return [south.xy(0, .12*t), (x+.1*k, y-k), east.xy(east.length, .3*t)]
    for i in range(n):
        lower, upper = ring(i/n), ring((i+1)/n)
        z, top = BAND+(4.92-BAND)*i/n, BAND+(4.92-BAND)*(i+1)/n
        for j in (0, 1):
            m.quad((*lower[j], z), (*lower[j+1], z), (*upper[j+1], top), (*upper[j], top), BASE)
    lip = ring(1)
    for a, b, c, d in ((lip[0], lip[1], SE, SW), (lip[1], lip[2], NE, SE)):
        m.quad((*a, 4.92), (*b, 4.92), (*c, FLOOR), (*d, FLOOR), "7b4034")
    # Close the exposed north end of the corbel.
    m.tri((*NE, BAND), (*NE, FLOOR), (*lip[2], 4.92), BASE)
    m.tri((*SW, BAND), (*lip[0], 4.92), (*SW, FLOOR), BASE)


def penthouse(m, south, east):
    end = 27.6
    ring = [south.xy(0, -.15), (.24+.02, -12.99+.42), east.xy(end, -.35), (4.05, 13.95)]
    walls = m.walls(ring)
    for side, w in enumerate(walls):
        if side == 3:
            w.panel(w.length/2, PARAPET-.4, w.length, SOFFIT-PARAPET+.4, "746b64", 0)
            continue
        if side == 2:
            w.panel(w.length/2, PARAPET-.4, w.length, SOFFIT-PARAPET+.4, glass("617982"), 0)
            continue
        piers = [(.35, .7), (3.05, 1), (7.4, .9)] if side == 0 else \
            [(3.4, 1), (7.4, 1), (15.8, .95), (21.6, .95)]
        stops = [0] + [s for s, _ in piers] + [w.length]
        for i, (a, b) in enumerate(zip(stops, stops[1:])):
            if b-a < .5:
                continue
            tint = warm("93877a") if (i+side) % 4 == 2 else glass("617982")
            m.quad(w.pt(a, PARAPET-.4), w.pt(b, PARAPET-.4),
                   w.pt(b, SOFFIT), w.pt(a, SOFFIT), tint)
            if m.detail:
                for t in ((.38, .62) if b-a > 3 else (.5,)):
                    w.panel(a+(b-a)*t, PARAPET, .12, SOFFIT-PARAPET, FRAME, .05)
        for s, width in piers:
            w.box(s, PARAPET-.4, width, .5, SOFFIT-PARAPET+.4, BRICK, .06)
            if m.detail:
                for sign in (-1, 1):
                    x = s+sign*width/2
                    p, q = (x, x+.22) if sign > 0 else (x-.22, x)
                    foot = (p if sign > 0 else q)
                    m.tri(w.pt(p, PARAPET, .3), w.pt(q, PARAPET, .3),
                          w.pt(foot, PARAPET+.75, .3), BRICK)

    # A tapered soffit leaves a thin dark edge around the terrace.
    outer = [south.xy(-.05, .45), (SE[0]+.55, SE[1]-.8), east.xy(28.5, .55), (4.05, 14.45)]
    m.prism(ring, SOFFIT, 22.5, ROOF, cap=False, roof=outer)
    m.prism(outer, 22.5, TOP, ROOF, cap=False)
    m.cap(outer, TOP, DECK)
    guard = [south.xy(.35, -.1), (.35, -12.65), east.xy(28, -.1), (3.95, 13.75)]
    for i, w in enumerate(m.walls(guard)):
        if i == 3:
            continue
        w.panel(w.length/2, TOP, w.length, 1.05, clear_glass("9fd0d3"), 0)
        if m.detail:
            m.wire(w.pt(0, TOP+1.05), w.pt(w.length, TOP+1.05), .025, "78989b")

    # Overhead imagery shows a long plant enclosure beside the party wall.
    party = m.wall(SW, REAR)
    def on(s, inward):
        return party.xy(s, inward)
    turn = party.angle
    for i in range(5):
        x, y = on(5+i*2, 1.35)
        m.box(x, y, TOP, 1.35, .95, 1.2+.2*(i % 2), metal("c3c5c1"), turn, bottom=False)
        if m.detail:
            m.column(x, y, TOP+1.2+.2*(i % 2), .33, .06, "55595a", 8)
    if m.detail:
        cage = [on(3.8, .5), on(3.8, 2.25), on(14.2, 2.25), on(14.2, .5)]
        for (a, b) in zip(cage, cage[1:]):
            count = 6 if hypot(a[0]-b[0], a[1]-b[1]) > 3 else 1
            for i in range(count+1):
                p = tuple(u+(v-u)*i/count for u, v in zip(a, b))
                m.wire((*p, TOP), (*p, TOP+1.95), .035, "5e605f")
            for h in (.65, 1.3, 1.95):
                m.wire((*a, TOP+h), (*b, TOP+h), .025, "777a78")
        for x, y in ((-1.4, -8.4), (-.2, -9.5), (.5, -7.3)):
            m.box(x, y, TOP, .85, .85, .45, "4e4945", .6, bottom=False)
    x, y = on(21.3, 1.2)
    m.box(x, y, TOP, 2.6, 1.1, 1.1, clear_glass("9fc4c6"), turn, top=metal("7f8c8d"), bottom=False)


def perforations(m, w, s, width, z, height, seed):
    # Missing bricks sit on a course grid, thinning unevenly across the field.
    pick = Random(seed)
    for row in range(int(height/.19)):
        for col in range(int(width/.32)):
            if pick.random() < .3:
                x = s-width/2+.16+col*.32+(row % 2)*.1
                w.panel(x, z+row*.19, .17, .075, VOID, .025)


def build(m):
    south, east, tip, rear, party = m.walls(PLAN)
    base(m, south, east)
    for floor in range(4):
        z = FLOOR+floor*STEP
        high = PARAPET if floor == 3 else z+STEP
        for side, w, holes, tops in ((0, south, SOUTH, [(s, d) for s, d in SOUTH]),
                                     (1, east, EAST[floor], LINTELS[floor])):
            face(m, w, 0, w.length, z, high, z+.05, z+2.12, holes, BRICK,
                 lambda i: pane(side, floor, i))
            for s, d in tops:
                lintel(m, w, s, d, z+2.13, 1.25)
        if m.detail:
            perforations(m, east, 28, 2.3, z+.1, 3.1, floor)
            for s in ((22.8,), (7.4,), (21.2,), (14.2, 21.1))[floor]:
                perforations(m, east, s, .55, z+.2, 1.8, floor+9)
    for w in (tip, rear, party):
        w.panel(w.length/2, 0, w.length, PARAPET, BRICK if w is tip else "91847a", 0)
    m.cap(PLAN, PARAPET-.4, DECK)
    for w in (south, east, tip):
        w.box(w.length/2, PARAPET-.02, w.length+.12, .3, .16, BASE, -.03)
        m.quad(w.pt(w.length, PARAPET-.4, -.18), w.pt(0, PARAPET-.4, -.18),
               w.pt(0, PARAPET, -.18), w.pt(w.length, PARAPET, -.18), BRICK)
    penthouse(m, south, east)
    # Slim brick bands span the light court to the separate north building.
    link = m.wall(NE, (8.02, 20.12))
    for z, high in [(BAND, 1.25)]+[(FLOOR+i*STEP+2.13, 1.25) for i in range(4)]:
        link.box(link.length/2, z, link.length, .45, high, BRICK if z > BAND else BASE, -.23)
