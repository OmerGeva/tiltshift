"""Tropicana Field · a tilted fabric dome with 24 pleats, four spiral ramps and a round entrance.

Plan positions are metres from the centre of the measured roof ring. Heights
inside at(...) are NAVD88 elevations from the 2018 USGS lidar.
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin
from art import circle, edges, glass, leaf, lit, metal, rectangle, warm, washed, window

PLACE = dict(
    name='Tropicana Field',
    at=[-82.65327146, 27.76812065],
    angle=0,
    group='stadium',
    order=1,
    detail=72,
    replace=[],
    view=[4, 2, 22, 16.95, 57, -38],
    anchor=[1.8, 1.8, 67],
)

GROUND = 11.716          # terrain under the centre of the roof
BAYS = 24
STEP = 360/BAYS
CORNER = 106.9           # outer corners of the ring beam
FABRIC = 101             # outer edge of the membrane
WALL = 104.4
HALF = 19                # half of a bow opening, in degrees

CONCRETE = "c9c3b4"
PANEL = "d8d2c3"
BEAM = "a9a59a"
SHAFT = "b5b1a6"
WHITE = "eceae3"
DECK = "dfe0dc"
NAVY = "2c4672"
BLUE = "3e74ad"
SKY = "74afd8"
DARK = "3c434a"
MEMBRANE = washed("dfe1dd")
SHADE = washed("d1d6d6")

# Radius, then height above the tilted ring at the ridge and valley of a pleat.
PROFILE = [(3.6, 24.0, 24.0), (12, 23.79, 23.5), (24, 22.56, 22.16), (40, 20.19, 19.32),
           (50, 17.9, 16.98), (60, 15.59, 14.34), (70, 12.62, 11.25), (80, 9.22, 7.86),
           (92, 4.74, 3.65), (FABRIC, 1.2, .55)]
FAR = (0, 2, 4, 6, 9)


def at(z):
    return z-GROUND


def polar(r, a):
    a = radians(a)
    return r*cos(a), r*sin(a)


def rim(x, y):
    """The ring leans 6.3 degrees, high on the southwest side."""
    return at(49.661)-.0775*x-.0777*y


def tilted(r, a, lift):
    # The dome is square to its leaning ring, so higher courses shift northeast.
    x, y = polar(r, a)
    x, y = x+.0775*lift, y+.0777*lift
    return x, y, at(49.661)-.0775*x-.0777*y+lift


def hoop(m, r1, l1, r2, l2, tint, n=BAYS):
    for i in range(n):
        a, b = 360*i/n, 360*(i+1)/n
        m.quad(tilted(r1, a, l1), tilted(r1, b, l1), tilted(r2, b, l2), tilted(r2, a, l2), tint)


def dome(m):
    rows = PROFILE if m.detail else [PROFILE[i] for i in FAR]
    for i in range(BAYS*2):
        a, b = i*STEP/2, (i+1)*STEP/2
        j, k = (1, 2) if i % 2 == 0 else (2, 1)
        for low, high in zip(rows[1:], rows):
            sheet = [tilted(low[0], a, low[j]), tilted(low[0], b, low[k]),
                     tilted(high[0], b, high[k]), tilted(high[0], a, high[j])]
            # Both halves of a pleat fold toward the ridge.
            m.quad(*(sheet[1:]+sheet[:1] if i % 2 else sheet), MEMBRANE if i % 2 else SHADE)
        # Turned-down hem of the membrane.
        m.quad(tilted(FABRIC, a, -.17), tilted(FABRIC, b, -.17),
               tilted(FABRIC, b, rows[-1][k]), tilted(FABRIC, a, rows[-1][j]), WHITE)
    # Ventilated drum and little domed cap at the crown.
    n = 16 if m.detail else 10
    cx, cy, cz = tilted(0, 0, 24)
    top = at(77.43)
    m.column(cx, cy, cz-.7, 3.9, .8, "c8cac7", n)
    m.column(cx, cy, cz+.1, 2.55, 2.5, metal("9ea5a8"), n, cap=False)
    m.lathe(cx, cy, [(2.5, cz+2.5), (3.05, cz+2.5), (3.0, cz+2.9), (2.0, top-.32), (0, top)], WHITE, n)
    if m.detail:
        for i in range(12):
            x, y = polar(2.62, i*30)
            m.box(cx+x, cy+y, cz+.1, .16, .16, 2.4, WHITE, radians(i*30), top=False, bottom=False)


def ring(m):
    # A broad roof gutter on top of a deep concrete compression ring.
    hoop(m, CORNER, -.05, FABRIC, -.17, "d3d4cf")
    hoop(m, CORNER, -3.1, CORNER, -.05, BEAM)
    hoop(m, WALL-.5, -3.1, CORNER, -3.1, "858178")
    if m.detail:
        hoop(m, CORNER+.07, -.75, CORNER+.07, -.05, "bbb7ab")
    for i in range(BAYS*2 if m.detail else BAYS):
        a = i*STEP/2 if m.detail else i*STEP
        major = not m.detail or i % 2 == 0
        s = degrees((.62 if major else .38)/104)
        far = CORNER-.25 if major else CORNER-1.2
        spots = ((FABRIC+.05, a-s), (far, a-s), (far, a+s), (FABRIC+.05, a+s))
        low, high = ([tilted(r, t, z) for r, t in spots] for z in (-.2, .75))
        m.quad(*high, "bdbbb2")
        for j in range(3):
            m.quad(low[j], low[j+1], high[j+1], high[j], "a5a39a")
        if major:
            # White floodlight dish over every column.
            x, y, z = tilted(CORNER-.95, a, .72)
            m.column(x, y, z-.05, 1.05, .46, WHITE, 8 if m.detail else 5, .85, lit("ffe7bd"))
            if m.detail:
                m.light(x, y, z+.4, 7, "ffe2b4")


def shell(m):
    base = at(4.2)
    for i in range(BAYS):
        a, b = i*STEP, (i+1)*STEP
        p, q = polar(WALL, a), polar(WALL, b)
        m.quad((*p, base), (*q, base), (*q, rim(*q)-3.05), (*p, rim(*p)-3.05), PANEL)
        # Round columns stand outside the wall and meet the ring at each corner.
        x, y = polar(WALL+.72, a)
        m.column(x, y, base, .92, rim(x, y)-3.05-base, SHAFT, 8 if m.detail else 5, cap=False)
        if m.detail:
            wall = m.wall(p, q)
            for t in (1/3, 2/3):
                s = wall.length*t
                wall.panel(s, at(15), .1, rim(*wall.xy(s))-3.1-at(15), "c3bdae", .05)
    # Shallow bow-shaped openings above the west and south concourses.
    for middle, floor in ((171, 24.1), (279.5, 23.6)):
        def spot(s, z, out=.09):
            a = middle+s*HALF
            k = a//STEP*STEP+STEP/2
            r = WALL*cos(radians(STEP/2))/cos(radians(a-k))+out
            return (*polar(r, a), at(z))
        cuts = {-1, 1} | {(k*STEP-middle)/HALF for k in range(BAYS) if abs(k*STEP-middle) < HALF}
        cuts = sorted(cuts | set((-.8+.2*i for i in range(9)) if m.detail else (-.6, .6)))
        for s, t in zip(cuts, cuts[1:]):
            m.quad(spot(s, floor), spot(t, floor), spot(t, floor+5.6*(1-t*t)),
                   spot(s, floor+5.6*(1-s*s)), DARK)
            m.quad(spot(s, floor-1.5, .3), spot(t, floor-1.5, .3),
                   spot(t, floor, .3), spot(s, floor, .3), WHITE)
            if abs(s+t) < 1.6:
                m.quad(spot(s, 18.9), spot(t, 18.9), spot(t, floor-1.5), spot(s, floor-1.5), DARK)
        if m.detail:
            for i in range(-7, 8):
                s = i/8
                if abs((middle+s*HALF+7.5) % 15-7.5) > 1:
                    m.beam(spot(s, floor, .16), spot(s, floor+5.6*(1-s*s), .16), .13, "8d8779", 4)


def block(m, a, b, r1, r2, top, side, step=6, base=4.2):
    """One curved concourse block, returning its outside wall segments."""
    n = max(1, round((b-a)/(step if m.detail else 7.5)))
    outer = [polar(r2, a+(b-a)*i/n) for i in range(n+1)]
    inner = [polar(r1, b-(b-a)*i/n) for i in range(n+1)]
    m.prism(outer+inner, at(base), at(top), side, DECK)
    walls = [m.wall(p, q) for p, q in zip(outer, outer[1:])]
    if m.detail:
        for w in walls:
            p, q = (w.pt(s, at(top)) for s in (0, w.length))
            u, v = (w.pt(s, at(top)+.55) for s in (0, w.length))
            m.quad(p, q, v, u, WHITE)
            m.quad(q, p, u, v, "cfcdc6")
    return walls


def band(walls, z, top, tint, out):
    for w in walls:
        w.panel(w.length/2, at(z), w.length+.02, top-z, tint, out)


def glazing(m, walls, z, top, bays, seed, out=.12, busy=3):
    """A ribbon of dark glass with a few steady occupied rooms."""
    total = sum(w.length for w in walls)
    unit = 9.7/bays
    n = round(total/unit)
    def spot(s):
        for w in walls:
            if s <= w.length+1e-6:
                return w, s
            s -= w.length
        return walls[-1], walls[-1].length
    for w in walls:
        w.panel(w.length/2, at(z), w.length-.5, top-z, glass("4f7f95"), out)
    for j in range(n):
        w, s = spot(total*(j+.5)/n)
        s = min(max(s, unit/2+.3), w.length-unit/2-.3)
        if (j*7+seed) % 11 < busy:
            w.panel(s, at(z)+.12, unit-.35, top-z-.24, window("6b8e98"), out+.05)
        if m.detail and j % 2:
            w.panel(s-unit/2, at(z), .13, top-z, "c9d6da", out+.09)


def concourses(m):
    # North club block: white head, navy bays, pale blue pilasters.
    north = block(m, 75, 129, WALL-1, 119, 31.8, WHITE, 5.4)
    block(m, 129, 147, WALL-1, 112, 31.8, WHITE)
    band(north, 9, 25, NAVY, .05)
    band(north, 14.2, 15.6, SKY, .1)
    glazing(m, north, 19.6, 22, 3, 2)
    for w in north:
        w.box(0, at(9), .75, .5, 16, SKY, .2)
    m.box(30.2, 111, at(31.8), 9.4, 19, 3.7, WHITE, radians(78), DECK)
    # Northeast concourse steps down to the plaza.
    block(m, 9, 75, WALL-1, 116.6, 23.25, WHITE)
    middle = block(m, 33, 57, 116.6, 134, 18.9, WHITE)
    block(m, 24, 33, 116.6, 124, 18.6, WHITE)
    low = block(m, 57, 75, 116.6, 128, 15.1, WHITE)
    band(low, 7, 10, BLUE, .06)
    glazing(m, low, 10.7, 13.4, 3, 6)
    outer = block(m, 33, 57, 134, 141.3, 15.2, WHITE)
    block(m, 24, 33, 124, 141.3, 15.2, WHITE)
    band(outer, 7, 9.6, NAVY, .06)
    glazing(m, outer, 10.3, 13.7, 3, 3)
    glazing(m, middle, 16, 17.9, 3, 7)
    m.box(110.9, 22.8, at(4.2), 10, 8.8, 22.7, WHITE, radians(15), DECK)
    # East and southeast service levels.
    east = block(m, -9, 9, WALL-1, 118, 15, SKY)
    block(m, -28, -9, WALL-1, 108.4, 15, SKY)
    band(east, 5, 9.5, BLUE, .06)
    glazing(m, east, 11, 13.4, 4, 8)
    southeast = block(m, -48, -28, WALL-1, 115.2, 23.2, WHITE)
    tall = southeast[1:3]
    glazing(m, tall, 13.4, 20.6, 4, 4, busy=2)
    if m.detail:
        for z in (15.8, 18.2):
            band(tall, z, z+.16, "c9d6da", .23)
    # Low west and south concourses with rows of skylights beside the wall.
    for a, b, r, seed in ((156, 186, 116.6, 5), (261, 298, 117.8, 1)):
        walls = block(m, a, b, WALL-1, r, 18.95, WHITE)
        band(walls, 9, 14.9, SKY, .06)
        glazing(m, walls, 15.2, 17.5, 4, seed)
        n = 12 if m.detail else 4
        for i in range(n):
            s = a+2+(b-a-4)*i/n
            t = s+(b-a-4)/n*(.82 if m.detail else .96)
            m.quad((*polar(111, s), at(19.2)), (*polar(111, t), at(19.2)),
                   (*polar(107, t), at(19.75)), (*polar(107, s), at(19.75)), glass("4c8fae"))
    # Southwest gate block.
    gate = block(m, 214, 237, WALL-1, 113, 23.2, WHITE)
    band(gate, 9, 14.2, BLUE, .06)
    glazing(m, gate, 14.7, 17.7, 4, 9)


def canopies(m):
    # Flat blue and pale shelters where the ramps meet the gates.
    for x, y, w, d, a, z, tint in ((-56.4, -104.8, 15.6, 15, 63, 17.7, DECK),
                                   (-105.2, -57.9, 15.3, 15.8, 27, 17.7, BLUE),
                                   (-113, 57, 15.6, 15, 63, 17.3, DECK),
                                   (-84, 90.9, 15.8, 12.3, 45, 14.5, DECK)):
        a = radians(a)
        m.box(x, y, at(z)-.55, w, d, .55, tint, a)
        for u, v in rectangle(x, y, w-1.4, d-1.4, a):
            m.column(u, v, at(10), .3, z-10.5, WHITE, 8 if m.detail else 4, cap=False)
        m.light(x, y, at(z)-1, 10, "ffd9a4")
    # White barrel canopy over the southwest walk.
    c = cos(pi/4)
    n = 6 if m.detail else 3
    def arch(s, t):
        u, v = s*11.4, 2.95*cos(pi*t)
        return -87.7+(u-v)*c, -88.4+(u+v)*c, at(18.3)+1.8*sin(pi*t)
    for i in range(n):
        p, q, u, v = arch(1, i/n), arch(1, (i+1)/n), arch(-1, (i+1)/n), arch(-1, i/n)
        m.quad(p, q, u, v, WHITE)
        m.quad(v, u, q, p, "d6d5ce")
    for s in (-.9, -.3, .3, .9):
        for t in (0, 1):
            x, y, z = arch(s, t)
            m.column(x, y, at(12.5), .2, z-at(12.5), WHITE, 6 if m.detail else 4, cap=False)


def spiral(m, x, y, floor):
    """An open helical ramp. Its top landing faces the seating bowl."""
    start = degrees(atan2(-y, -x))
    r1, r2, turn, top = 7., 14., 4.34, at(27.1)
    n = 20 if m.detail else 10
    def p(r, i, dz=0):
        u, v = polar(r, start-360*i/n)
        return x+u, y+v, top-turn*i/n+dz
    pale, inside = "d2cdbf", "bbb6a9"
    for i in range(int((27.1-floor)/turn*n)):
        j = i+1
        m.quad(p(r1, j), p(r2, j), p(r2, i), p(r1, i), CONCRETE)
        m.quad(p(r2, j, -.5), p(r2, i, -.5), p(r2, i, .95), p(r2, j, .95), pale)
        m.quad(p(r1, i, -.5), p(r1, j, -.5), p(r1, j, .95), p(r1, i, .95), inside)
        if m.detail:
            m.quad(p(r2, j, -.5), p(r1, j, -.5), p(r1, i, -.5), p(r2, i, -.5), "a39e92")
            m.quad(p(r2-.05, i), p(r2-.05, j), p(r2-.05, j, .95), p(r2-.05, i, .95), inside)
            if i < n and i % 4 == 1:
                u, v, w = p(r2-.75, i+.5, .85)
                m.ellipsoid(u, v, w, 1.3, .6, .75, leaf("6b9654"), 5, 3,
                            radians(start-360*(i+.5)/n)+pi/2)
    k = 10 if m.detail else 5
    for i in range(k):
        u, v, z = p(r2-.6, i*n/k, -.4)
        m.column(u, v, at(floor)-3, .42, z-at(floor)+3, SHAFT, 6 if m.detail else 4, cap=False)
    # Short bridge back to the upper concourse.
    d = hypot(x, y)
    w = m.wall((x, y), (0, 0))
    mid, span = (r2+d-WALL)/2, d-WALL-r2+2
    w.box(mid, top-.5, span+.2, 5.4, .5, CONCRETE)
    if m.detail:
        for side in (-2.6, 2.6):
            w.box(mid, top, span, .25, .95, pale, side)
        m.light(x, y, at(floor)+3, 13, "ffd9a4")


def rotunda(m):
    """Round main entrance under a steep green glass roof."""
    x, y, r = 119.07, 45., 10.76
    n = 32 if m.detail else 16
    plan, inner = circle(x, y, r, n), circle(x, y, r-.55, n)
    def slope(u, v, dz=0):
        return u, v, at(29.18)-.33437*(u-x)+.35877*(v-y)+dz
    low = at(5.5)
    for (a, b), (c, d) in zip(edges(plan), edges(inner)):
        m.quad((*a, low), (*b, low), slope(*b), slope(*a), CONCRETE)
        m.quad(slope(*a), slope(*b), slope(*d), slope(*c), WHITE)
        m.tri(slope(*c), slope(*d), slope(x, y), glass("5e9a94"))
    if m.detail:
        for i in range(-5, 6):
            s = i*1.7
            h = ((r-.6)**2-s*s)**.5
            for p, q in (((x+s, y-h), (x+s, y+h)), ((x-h, y+s), (x+h, y+s))):
                m.beam(slope(*p, .03), slope(*q, .03), .08, "d4e2dd", 4)
    # Blank blue banner band, lobby doors and high slot windows on the plaza side.
    for i in range(n):
        a = (360*(i+.5)/n+180) % 360-180
        if abs(a) > 85:
            continue
        w = m.wall(plan[i], plan[(i+1) % n])
        mid, full = w.length/2, w.length+.02
        w.panel(mid, at(13.4), full, 6.2, BLUE, .06)
        w.panel(mid, at(7.7), full, 3.4, glass("49707d"), .06)
        if i % (4 if m.detail else 2) == 1:
            w.panel(mid, at(7.8), 1.7, 2.8, warm("ab9a77"), .12)
        if m.detail and i % 4:
            w.panel(mid, at(21), full, 1.05, glass("4d6c78"), .06)
    # White tensile sails above the doors.
    for a in (-66, -40, -14, 12, 38, 64):
        def off(s, d):
            u, v = polar(s, a+d)
            return x+u, y+v
        tip, u, v = (*off(r+5.8, 0), at(11.1)), (*off(r+.1, -11), at(12.9)), (*off(r+.1, 11), at(12.9))
        m.tri(u, tip, v, WHITE)
        m.tri(v, tip, u, "d6d5ce")
        if m.detail:
            m.beam((*tip[:2], at(6.9)), tip, .11, WHITE, 5)
    m.light(x+12, y-3, at(8), 17, "ffd9a4")
    m.light(x+4, y+14, at(8), 13, "ffd9a4")


def build(m):
    dome(m)
    ring(m)
    shell(m)
    concourses(m)
    canopies(m)
    for x, y, floor in ((-101.15, 76.9, 11.2), (-114.25, -37.75, 13.7),
                        (-36.9, -114.4, 13.9), (77.4, -100.1, 10.8)):
        spiral(m, x, y, floor)
    rotunda(m)
