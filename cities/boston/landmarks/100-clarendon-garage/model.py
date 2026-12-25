"""Eight-level concrete garage over the Turnpike, from Dartmouth to Clarendon.

Plan points and roof heights come from the city's 3D survey, relative to
PLACE. Levels are spaced by the fall of one turn of the surveyed ramps.
"""
from math import cos, sin, hypot, tau, pi
from art import glass, lit, metal, warm

NW, NE = (-89.8, 17.9), (82.2, 18.0)
SE, SW = (100.6, -33.4), (-71.0, -33.5)
SLAB = [SW, SE, NE, NW]                       # counterclockwise: S, E, N, W
MASK = [(-69.8, -32.4), (98.8, -32.4), (81.2, 16.9), (-88.2, 16.9)]

PLACE = dict(name="100 Clarendon Street Garage", at=[-71.0751079, 42.3480315],
             angle=0, group="building", view=[4, -4, 14, 17.75, 58, -38],
             replace=[MASK], detail=60)

DECK, RIM, STOREY = 31.0, 32.9, 3.1
LEVELS = [DECK-STOREY*i for i in range(6, -1, -1)]   # levels 2 to 8
UNDER = LEVELS[0]-.6

CONCRETE = "aaa395"
LIP = "8d877c"
PALE = "bcb6aa"
FLOOR = "a3a4a2"
SHADE = "33373c"
SOFFIT = "5d5b58"
PIER = "8f897e"
BASE = "989184"
PANE = glass("4d6673")
FRAME = metal("4c5256")
LAMP = lit("ffe2b8")

WELL = [(3.0, -21.6), (17.9, -21.8), (8.1, 6.0), (-7.0, 6.2)]
HELICES = ((-33.55, 27.9), (67.6, 28.5))
OUTER, INNER = 10.25, 4.3


def inset(ring, by):
    """Move each edge of a convex ring inwards by its own distance."""
    lines = []
    for (a, b), d in zip(zip(ring, ring[1:]+ring[:1]), by):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        lines.append(((a[0]-dy/n*d, a[1]+dx/n*d), (dx, dy)))
    out = []
    for i in range(len(lines)):
        (p, u), (q, v) = lines[i-1], lines[i]
        t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/(u[0]*v[1]-u[1]*v[0])
        out.append((p[0]+t*u[0], p[1]+t*u[1]))
    return out


def collar(m, outer, inner, z, tint, down=False):
    for i in range(len(outer)):
        j = (i+1) % len(outer)
        a, b, c, d = outer[i], outer[j], inner[j], inner[i]
        pts = [(*p, z) for p in ((d, c, b, a) if down else (a, b, c, d))]
        m.quad(*pts, tint)


def bays(wall):
    n = max(4, round(wall.length/10.7))
    return n, wall.length/n


def decks(m):
    lip, core = inset(SLAB, [.35]*4), inset(SLAB, [1.5]*4)
    # One dark volume stands for the parking floors behind the openings.
    m.sides(core, UNDER, core, DECK-.5, SHADE)
    for k, z in enumerate(LEVELS):
        top = RIM if z == DECK else z+1.32
        m.sides(SLAB, z-.5, SLAB, top, CONCRETE)
        collar(m, SLAB, lip, top, PALE)
        if z == DECK:
            m.sides(lip[::-1], DECK, lip[::-1], RIM, CONCRETE)
        elif m.detail:
            collar(m, lip, core, z+.02, FLOOR)
    collar(m, SLAB, core, UNDER+.1, SOFFIT, True)
    walls = m.walls(SLAB)
    inner = m.walls(core)
    for w, wall in enumerate(walls):
        n, step = bays(wall)
        for i in range(n+1):
            s = min(max(i*step, .8), wall.length-.8)
            # Columns recessed just behind the long bands.
            a, b, c, d = (wall.xy(s-.55, -.3), wall.xy(s+.55, -.3),
                          wall.xy(s+.55, -1.5), wall.xy(s-.55, -1.5))
            for p, q in ((a, b), (b, c), (d, a)):
                m.quad((*p, UNDER+.1), (*q, UNDER+.1), (*q, DECK-.5), (*p, DECK-.5), PIER)
        for k, z in enumerate(LEVELS[:-1]):
            for i in range(n):
                mid = (i+.5)*step
                if m.detail:
                    # The photographed bands drop lower between the columns.
                    wall.panel(mid, z+STOREY-.86, step-2.3, .37, LIP, -.12)
                if (i*7+k*5+w*3+i*k) % 9 == 0:
                    wall.panel(mid, z+1.62, 1.5, .22, LAMP, -.5)


def ground_floor(m):
    # The rooms sit behind the overhang. Order of edges: S, E, N, W.
    ring = inset(SLAB, [1.2, 3.6, 4.2, 8.0])
    m.sides(ring, -4, ring, UNDER+.1, BASE)
    collar(m, SLAB, ring, UNDER+.08, SOFFIT, True)
    south, east, north, west = m.walls(ring)
    outside = m.walls(inset(SLAB, [.6]*4))
    for w in (1, 2, 3):
        wall = outside[w]
        n, step = bays(wall)
        for i in range(n+1):
            s = min(max(i*step, 1), wall.length-1)
            # Keep the Clarendon driveway clear.
            if w == 1 and 3 < s < 15:
                continue
            wall.box(s, -4, 1.15, 1.15, UNDER+4, PIER, out=-.5, top=False)
    # Dartmouth Street frontage and the plaza side near Stuart Street.
    for wall, start, stop, z in ((west, 3, west.length-3, 4.2),
                                 (north, north.length*.62, north.length-4, 3.2)):
        n = round((stop-start)/5.3)
        step = (stop-start)/n
        for i in range(n):
            s = start+(i+.5)*step
            wall.panel(s, z, step-.35, 4.5, PANE, .05)
            if i % 4 == 1:
                wall.panel(s-step*.2, z+.4, step*.32, 2.4, warm("d9a766"), .09)
        if m.detail:
            wall.box((start+stop)/2, z+4.5, stop-start, .3, .3, FRAME, out=.15)
            for i in range(n):
                wall.panel(start+(i+.5)*step, z, .12, 4.5, FRAME, .11)
    # Clarendon Street: car entrance to the south, office windows to the north.
    east.panel(8.5, 1.2, 11.5, 5.2, SHADE, .05)
    east.panel(8.5, 6.4, 12.2, .5, PALE, .12)
    for i in range(5):
        s = east.length-20+i*3.3
        east.panel(s, 4.2, 3.05, 3.4, PANE, .05)
        if i in (1, 4):
            east.panel(s, 4.6, 1.2, 1.7, warm("d9a766"), .09)
    if m.detail:
        east.box(east.length-13.4, 7.6, 17, .35, .35, FRAME, out=.18)
        east.box(east.length-13.4, 3.85, 17, .3, .35, PALE, out=.15)
    # Trinity Place entrance beside the west ramp.
    north.panel(north.length*.55, .4, 9, 5, SHADE, .05)


def helix(m, cx, cy):
    """A one-lane drum. It meets the roof on its south side, then falls anticlockwise."""
    n = 28 if m.detail else 14
    turns = 9
    def at(r, i): return (cx+r*cos(-pi/2+tau*i/n), cy+r*sin(-pi/2+tau*i/n))
    def fall(i): return DECK-STOREY*i/n
    half = tau/n*.72
    for i in range(n*turns):
        a, b = at(OUTER, i), at(OUTER, i+1)
        z, y = fall(i), fall(i+1)
        first = i < n
        # The surveyed rim is level around the top turn.
        gate = first and (i < n*.055 or i+1 > n*.945)
        up, over = (RIM, RIM) if first else (z+1.3, y+1.3)
        if not gate:
            m.quad((*a, z-.5), (*b, y-.5), (*b, over), (*a, up), CONCRETE)
        if first:
            c, d = at(OUTER-.35, i), at(OUTER-.35, i+1)
            e, f = at(INNER, i), at(INNER, i+1)
            g, h = at(INNER+.3, i), at(INNER+.3, i+1)
            m.quad((*e, z), (*c, z), (*d, y), (*f, y), FLOOR)
            if not gate:
                m.quad((*d, y), (*c, z), (*c, RIM), (*d, RIM), CONCRETE)
                m.quad((*c, RIM), (*a, RIM), (*b, RIM), (*d, RIM), PALE)
            # Curb around the open eye.
            m.quad((*g, z), (*h, y), (*h, y+1.1), (*g, z+1.1), CONCRETE)
            m.quad((*e, z+1.1), (*g, z+1.1), (*h, y+1.1), (*f, y+1.1), PALE)
            m.quad((*f, y-9), (*e, z-9), (*e, z+1.1), (*f, y+1.1), LIP)
            # Dark lanes seen through the gap between turns.
            q, r = at(OUTER-.5, i), at(OUTER-.5, i+1)
            m.quad((*q, -4), (*r, -4), (*r, y-.1), (*q, z-.1), SHADE)
        elif m.detail:
            m.quad((*a, up), (*b, over), (*at(OUTER-.5, i+1), over), (*at(OUTER-.5, i), up), LIP)
    m.cap([at(INNER, i) for i in range(n)], DECK-12, "23282d")
    # The top lane ends one storey down, against a wall under the roof bridge.
    end = DECK-STOREY
    m.quad((*at(INNER, 0), end), (*at(OUTER-.35, 0), end), (*at(OUTER-.35, 0), DECK), (*at(INNER, 0), DECK), LIP)
    m.quad((*at(OUTER-.35, 0), end), (*at(INNER, 0), end), (*at(INNER, 0), DECK), (*at(OUTER-.35, 0), DECK), LIP)
    foot = [at(OUTER+.05, i) for i in range(n)]
    m.sides(foot, -4, foot, 4.4, BASE)
    for k in range(2, 8, 2):
        i = (k*5) % n
        p, q = at(OUTER-.42, i), at(OUTER-.42, i+1)
        z = fall(i+n*k)+1.6
        m.quad((*p, z), (*q, z), (*q, z+.2), (*p, z+.2), LAMP)
    # Short bridge from the drum to the roof.
    m.box(cx, 17.6, DECK-.5, 6.0, 1.6, .5, FLOOR)


def ramps(m):
    """Two sloping lanes on either side of a long narrow light well."""
    low, high = 27.4, DECK
    a, b, c, d = WELL
    m.quad((*a, low), (*b, low), (*c, high), (*d, high), FLOOR)
    for p, q, pz, qz in ((a, b, low, low), (b, c, low, high), (d, a, high, low)):
        # Inner face, seen from the ramp, then a low barrier at roof level.
        m.quad((*q, qz), (*p, pz), (*p, DECK+1), (*q, DECK+1), CONCRETE)
        m.quad((*p, DECK), (*q, DECK), (*q, DECK+1), (*p, DECK+1), CONCRETE)
    south, north = ((a[0]+b[0])/2, (a[1]+b[1])/2), ((c[0]+d[0])/2, (c[1]+d[1])/2)
    def spot(t, w):
        x, y = (south[0]+(north[0]-south[0])*t, south[1]+(north[1]-south[1])*t)
        return x+w, y
    shape = [(.04, 0), (.2, 1.25), (.8, 1.25), (.97, 0), (.8, -1.25), (.2, -1.25)]
    ring = [spot(t, w) for t, w in shape]
    eye = [spot(.5+(t-.5)*.86, w*.68) for t, w in shape]
    m.sides(ring, low-.1, ring, DECK+.9, CONCRETE)
    collar(m, ring, eye, DECK+.9, PALE)
    m.sides(eye[::-1], DECK-2, eye[::-1], DECK+.9, LIP)
    m.cap(eye, DECK-2, "23282d")


def stairs(m):
    heads = (([(-62.6, -17.1), (-60.2, -17.0), (-63.4, -10.5), (-65.8, -10.6)], 33.8),
             ([(-15.6, -21.8), (-12.6, -21.9), (-16.6, -10.8), (-19.5, -11.0)], 39.7),
             ([(-12.6, -21.9), (-9.6, -21.7), (-13.3, -10.6), (-16.6, -10.8)], 34.7),
             ([(76.8, -21.4), (79.8, -21.5), (75.9, -10.3), (72.8, -10.5)], 40.5),
             ([(79.8, -21.5), (82.8, -21.4), (79.0, -10.3), (75.9, -10.3)], 34.6),
             # Seen beside the central ramp in 2025. Its height is estimated.
             ([(19.4, -17.6), (21.7, -17.6), (19.6, -11.2), (17.3, -11.2)], 33.6))
    for ring, top in heads:
        m.prism(ring, DECK, top, CONCRETE, PALE)
        if m.detail and top > 34:
            small = inset(ring, [.3]*4)
            m.prism(small, top, top+.18, LIP)
    if m.detail:
        for x, y in ((-20.3, -14.6), (72.0, -14.2)):
            m.box(x, y, DECK, 1.5, 3.6, 2.5, "d9b64c", .33)
        for x, y in ((-61.2, -13.7), (-10.4, -16.2), (81.6, -15.9)):
            m.box(x, y, DECK, .5, 1.5, 2.2, FRAME, .33)


CARS = ("e8e9e8", "30353b", "7d848a", "4a5865", "c9ccce", "9f3b35", "20252b", "3f6c8e", "a9adb0")


def car(m, x, y, a, tint):
    m.box(x, y, DECK+.25, 1.8, 4.4, .72, tint, a, bottom=False)
    dx, dy = -sin(a)*-.25, cos(a)*-.25
    m.box(x+dx, y+dy, DECK+.97, 1.55, 2.3, .52, glass("39444d"), a, top=tint, bottom=False)


def roof(m):
    m.cap(inset(SLAB, [.35]*4), DECK, FLOOR, holes=[WELL[::-1]])
    ramps(m)
    stairs(m)
    for x, y in ((-62, 3), (-28, 3), (30, 3), (64, 3), (-50, -25), (-2, -25), (36, -25), (74, -25)):
        if m.detail:
            m.column(x, y, DECK, .13, 6.6, FRAME, 5)
            m.box(x, y, DECK+6.6, 1.3, .4, .16, FRAME)
        m.light(x, y, DECK+6.4, 8, "ffd9a0", True)
    if not m.detail:
        return
    # Parked cars follow the angled rows. Their number and colors are invented.
    rows = ((14.2, -76, 78, -.12), (3.2, -66, 78, -.3), (-3.0, -64, 80, -.3),
            (-13.6, -54, 70, -.3), (-19.4, -52, 70, -.3), (-30.0, -62, 92, -.1))
    for r, (y, start, stop, a) in enumerate(rows):
        for i in range(int((stop-start)/2.85)):
            x = start+i*2.85
            if (i*i*3+i*7+r*11) % 10 > 3:
                continue
            slope = 9.9*(6-y)/27.8
            if -11+slope < x < 25+slope and -25 < y < 9:
                continue
            if any(abs(x-u) < 6 and -23.5 < y < -8.5 for u in (-15, -62, 78)):
                continue
            if y > 10 and any(abs(x-u) < 5 for u, _ in HELICES):
                continue
            car(m, x, y, a, CARS[(i*5+r*3) % len(CARS)])


def build(m):
    decks(m)
    ground_floor(m)
    for x, y in HELICES:
        helix(m, x, y)
    roof(m)
