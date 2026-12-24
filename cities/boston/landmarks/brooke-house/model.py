"""Brooke House, a five-level brick corner block at Chandler and Cazenove Streets.

Local +X follows Chandler Street toward Cazenove Street and +Y runs back along
Cazenove. Outline and roof levels come from the city survey. Openings, trim and
planting are drawn by eye. The neighboring house at 85 Chandler stays in the map.
"""
from math import pi, cos, sin
from art import brick, ashlar, glass, warm, metal, standing_seam, rectangle
from details import archway, shrub

PLACE = dict(
    name="Brooke House", at=[-71.0726629, 42.3466974], angle=19.9,
    group="building", order=70, detail=60, view=[1.2, 0, 9.4, 19.05, 60, -58],
    buildingCut=[[2.88, .65, 17.44, 25.5], [-7.105, -5.84, 2.53, 12.52]],
)

WEST, PARTY, EAST, SOUTH, NORTH, JOG = -5.8, -8.37, 10.5, -10.8, 12.98, .4
DECK, PENT, PEAK, RAIL = 19.1, 22.7, 24.1, 20.1
PLINTH, BELT, EAVE = 1.85, 6.62, 17.05

BRICK = brick("bd7f6d")
BASE = ashlar("c08f7e")
STONE = "946c5b"
SILL = "a57a69"
FRAME = "3d3231"
DARK = glass("46535d")
ROOM = warm("6a6860")
COPPER = "a0cab4"
COVE = "527f72"
SHADE = "3d6359"
NAVY = "27324a"
WHITE = "e6e1d5"
SEAM = standing_seam("6d5148")
MEMBRANE = "e6e6e0"
PAVER = "b3aca0"
WOOD = "a87d61"
GREEN = "5d8a4c"
STEEL = metal("a9b1b3")

# Position along the wall, arch radius, springline and depth of each entrance.
FRONT = (9.4, 1.36, 4.42, 1.75)
SIDE = (12.0, 1.02, 4.62, 1.35)


def lower(d=0):
    """Street floors with two real recesses. d thickens the two street fronts."""
    s, r, _, depth = FRONT
    t, q, _, back = SIDE
    a, b = PARTY+s, SOUTH+t
    y, x = SOUTH-d, EAST+d
    return [(PARTY, y), (a-r, y), (a-r, SOUTH+depth), (a+r, SOUTH+depth), (a+r, y),
            (x, y), (x, b-q), (EAST-back, b-q), (EAST-back, b+q), (x, b+q),
            (x, NORTH), (WEST, NORTH), (WEST, JOG), (PARTY, JOG)]


def opening(w, s, r, spring, depth):
    """Fill the brick over an arched recess and line it with brownstone."""
    top = spring+r+.05
    n = 12 if w.model.detail else 6
    curve = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, h) in zip(curve, curve[1:]):
        w.model.quad(w.pt(a, z), w.pt(b, h), w.pt(b, top), w.pt(a, top), BRICK)
    archway(w, s, spring, r, .38, depth, SILL, BASE, .06, n)
    if w.model.detail:
        for k in (-1, 1):
            w.box(s+k*(r+.24), spring-.24, .62, .2, .26, SILL, .09)


def occupied(face, i, k):
    return (i*7+k*11+face*5+i*k) % 13 in (1, 5, 8)


def sash(w, s, z, face, i, k, width=1.08, h=2.04, lintel=True):
    """Dark double-hung sash below a splayed brownstone lintel with a key."""
    fill = ROOM if occupied(face, i, k) else DARK
    if not w.model.detail:
        w.panel(s, z, width, h, fill, .06)
        return
    if lintel:
        a, b, top = width*.5+.06, width*.5+.2, z+h+.33
        w.model.quad(w.pt(s-a, z+h, .05), w.pt(s+a, z+h, .05),
                     w.pt(s+b, top, .05), w.pt(s-b, top, .05), STONE)
        if k < 3:
            w.panel(s, z+h, .22, .44, SILL, .09)
    w.panel(s, z, width, h, FRAME, .04)
    for y in (z+.08, z+h*.5+.03):
        w.panel(s, y, width-.2, h*.5-.11, fill, .075)
    w.panel(s, z+h*.5, .05, h*.5-.06, FRAME, .1)
    w.box(s, z-.13, width+.26, .22, .13, SILL, .05)


def arched(w, s, face, i):
    """Round-headed parlor window, flower box and the barred basement light."""
    fill = ROOM if occupied(face, i, 0) else DARK
    n = 10 if w.model.detail else 6
    w.arch(s, 2.72, 1.74, 3.18, SILL, .035, n)
    w.arch(s, 2.78, 1.36, 2.93, fill, .085, n)
    w.panel(s, .38, 1.4, 1.08, "353638", .12)
    if not w.model.detail:
        return
    w.arch(s, 2.74, 1.56, 3.03, FRAME, .06, n)
    w.panel(s, 4.16, 1.36, .09, FRAME, .11)
    w.panel(s, 4.2, .055, 1.48, FRAME, .11)
    w.box(s, 2.6, 1.82, .24, .12, SILL, .06)
    w.box(s, 2.74, 1.42, .34, .3, "33363a", .2)
    w.box(s, 3.04, 1.34, .3, .17, GREEN, .2)
    for j in range(4):
        w.box(s-.48+j*.32, 3.16, .15, .16, .15, "f1d6cc" if j % 2 else "cf6c55", .27)
        w.panel(s-.48+j*.32, .4, .045, 1.04, "777b7a", .15)


def entrance(m, w):
    """The classical doorway stands at the back of the Chandler Street arch."""
    s, r, spring, depth = FRONT
    back = -depth
    m.box(*w.xy(s, back+.36), -1, 2*r, .72, 1.9, "a5a19a", w.angle)
    n = 4 if m.detail else 2
    for j in range(n):
        w.box(s, -1, 2*r, .28*4/n, 1+.9*(1-(j+1)/(n+1)), "b0aca4", back+.72+.28*4/n*(j+.5))
    w.arch(s, .9, 2*r-.04, spring+r-.95, NAVY, back+.03)
    w.panel(s, .95, 1.12, 2.55, "5c3f30", back+.07)
    w.arch(s, 4.3, 1.9, 1.0, warm("d9b27c"), back+.07, 8)
    m.light(*w.xy(s, back+.9), 4.35, 5.2, "ffc583", True)
    if m.detail:
        w.panel(s, 3.64, 1.8, .4, warm("c9ab7b"), back+.07)
        for k in (-1, 1):
            w.panel(s+k*.76, 1.65, .24, 1.85, warm("bda681"), back+.07)
            w.box(s+k*1.13, .9, .3, .24, 3.2, "34415c", back+.15)
        w.box(s, 4.08, 2.6, .34, .2, "34415c", back+.17)
        for j in range(1, 6):
            a = pi*j/6
            m.beam(w.pt(s, 4.35, back+.1), w.pt(s+.9*cos(a), 4.35+.9*sin(a), back+.1), .022, NAVY, 3)
        for k in (-1, 1):
            x, y = w.xy(s+k*2.0, .62)
            m.column(x, y, 0, .28, .55, "76503f", 9, .42)
            m.column(x, y, .55, .44, 1.45, GREEN, 9, .05)


def carriage(m, w):
    """Narrow Cazenove Street doorway between plain pilasters."""
    s, r, spring, depth = SIDE
    m.box(*w.xy(s, -depth*.5), -1, 2*r, depth, 1.15, "a5a19a", w.angle)
    w.arch(s, .15, 2*r-.03, spring+r-.2, "302b2d", -depth+.03)
    if m.detail:
        w.panel(s, .15, 1.3, 2.7, "4b3a35", -depth+.07)
        for k in (-1, 1):
            w.box(s+k*(r+.36), PLINTH, .22, .2, spring-PLINTH-.24, SILL, .09)
    m.light(*w.xy(s, -.5), 4.1, 3.6, "ffc07c")


def oriel(m, w, s):
    """A three-sided copper bay replaces one pair of first-floor windows."""
    def ring(a, b, d):
        return [w.xy(s-a), w.xy(s-b, d), w.xy(s+b, d), w.xy(s+a)]
    body = ring(1.08, .62, .82)
    m.prism(ring(.16, .08, .1), 6.98, 7.86, SHADE, roof=body, cap=False)
    m.prism(body, 7.86, 10.42, "71998c", cap=False)
    m.prism(ring(1.16, .68, .92), 10.42, 10.6, COPPER, bottom=True)
    m.prism(ring(1.16, .68, .92), 10.6, 10.98, COPPER, roof=ring(.7, .4, .3))
    for j, f in enumerate(m.walls(body)[:3]):
        f.panel(f.length*.5, 8.2, f.length*.7, 1.98, ROOM if j == 1 else DARK, .05)
        if m.detail:
            f.panel(f.length*.5, 9.15, f.length*.7, .08, SHADE, .08)


def cornice(m):
    """Mitred verdigris profile around both street fronts, closed at each end."""
    def path(d):
        return [(PARTY, SOUTH-d), (EAST+d, SOUTH-d), (EAST+d, NORTH)]
    levels = [(.0, 17.02, COPPER), (.09, 17.02, COPPER), (.09, 17.3, COVE), (.5, 18.12, SHADE),
              (.5, 18.36, COPPER), (.68, 18.72, COPPER), (.74, 19.16, COPPER), (0, 19.2, None)]
    for (d, z, paint), (e, h, _) in zip(levels, levels[1:]):
        lo, hi = path(d), path(e)
        for i in (0, 1):
            m.quad((*lo[i], z), (*lo[i+1], z), (*hi[i+1], h), (*hi[i], h), paint)
    ends = [(d, z) for d, z, _ in levels]
    for i in range(1, len(ends)-1):
        a, b, c = ends[0], ends[i], ends[i+1]
        m.tri(*[(PARTY, SOUTH-d, z) for d, z in (a, c, b)], COPPER)
        m.tri(*[(EAST+d, NORTH, z) for d, z in (a, b, c)], COPPER)
    if not m.detail:
        return
    for i, w in enumerate((m.wall((PARTY, SOUTH), (EAST, SOUTH)), m.wall((EAST, SOUTH), (EAST, NORTH)))):
        n = round(w.length/.58)
        for j in range(n):
            s = w.length*(j+.5)/n
            m.quad(w.pt(s-.07, 17.32, .14), w.pt(s+.07, 17.32, .14),
                   w.pt(s+.07, 18.1, .54), w.pt(s-.07, 18.1, .54), "76a593")
        n = round(w.length/.4)
        w.row(n, 18.17, .15, .2, COPPER, out=.54)


def balustrade(m, a, b, piers):
    """White rails and turned balusters between square roof-terrace piers."""
    w = m.wall(a, b)
    if not m.detail:
        w.box(w.length/2, DECK, w.length, .22, RAIL-DECK, WHITE)
        return
    w.box(w.length/2, DECK, w.length, .24, .2, WHITE)
    w.box(w.length/2, RAIL-.16, w.length, .28, .16, WHITE)
    for i in range(piers+1):
        w.box(w.length*i/piers, DECK, .42, .36, RAIL-DECK+.04, WHITE)
    n = round(w.length/.42)
    for i in range(n):
        m.column(*w.xy(w.length*(i+.5)/n), DECK+.2, .1, .64, WHITE, 4, .07, cap=False)


def terrace(m):
    m.cap([(PARTY, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH), (WEST, JOG), (PARTY, JOG)],
          DECK, PAVER)
    balustrade(m, (PARTY+.16, SOUTH+.2), (EAST-.2, SOUTH+.2), 6)
    balustrade(m, (EAST-.2, SOUTH+.2), (EAST-.2, NORTH-.18), 7)
    balustrade(m, (EAST-.2, NORTH-.18), (2.6, NORTH-.18), 3)
    balustrade(m, (PARTY+.16, JOG-.2), (PARTY+.16, SOUTH+.2), 4)
    balustrade(m, (WEST, JOG-.2), (PARTY+.16, JOG-.2), 1)
    # Common wooden deck at the back corner.
    m.cap([(6.75, 2.6), (10.1, 2.6), (10.1, 12.6), (2.55, 12.6), (2.55, 8.4), (6.75, 8.4)],
          DECK+.09, WOOD)
    m.box(2.6, SOUTH+.86, DECK, 12.6, .6, .5, "6b5a4c")
    m.box(2.6, SOUTH+.86, DECK+.5, 12.4, .54, .42, GREEN)
    if not m.detail:
        return
    for x, y, r in ((9.45, -9.7, .72), (-7.2, -9.4, .5), (9.5, -4.2, .5), (-7.4, -1, .5), (9.4, 1.4, .46)):
        m.column(x, y, DECK, .36, .5, "6b5a4c", 8, .45)
        shrub(m, x, y, DECK+.48, r, "6e9a55", 7)
    m.box(-6.75, -7.1, DECK, 1.5, .8, .72, "8d7d6d")
    m.box(7.8, 10.4, DECK+.09, 2.2, 1.05, .74, "b7a792")
    for dx in (-.7, 0, .7):
        for dy in (-.95, .95):
            m.box(7.8+dx, 10.4+dy, DECK+.09, .46, .46, .48, "8f806f")
    m.box(9.55, 6.2, DECK+.09, .55, 3.1, .46, "8f806f")


def penthouse(m):
    plan = [(WEST+.04, -6.74), (-3.75, -8.3), (7.88, -8.3), (7.88, 2.45), (6.67, 2.45),
            (6.67, 8.29), (2.41, 8.29), (2.41, 12.28), (WEST+.04, 12.28)]
    m.prism(plan, DECK, PENT-.08, SEAM, cap=False)
    m.cap(plan, PENT-.08, MEMBRANE)
    m.edge(plan, PENT-.05, .06, WHITE, 4)
    walls = m.walls(plan)
    for i, bays in ((1, 5), (2, 4), (5, 1), (6, 1)):
        w = walls[i]
        for j in range(bays):
            s = w.length*(j+.5)/bays
            fill = ROOM if (i*3+j*5) % 7 in (1, 4) else DARK
            w.panel(s, DECK+.12, min(1.65, w.length/bays*.72), 2.36, fill, .06)
            if m.detail:
                w.panel(s, DECK+.12, .07, 2.36, "4a3a34", .1)
    # Elevator and stair heads, including the surveyed high point.
    m.box(-.72, .8, PENT-.08, 3.5, 3.52, PEAK-PENT+.08, "d8d8d2", top=MEMBRANE)
    m.box(3.1, 1.75, PENT-.08, 3.3, 1.4, 1.02, "c9cac6", top=MEMBRANE)
    # Three slightly skewed rows of dark solar modules.
    skew = -.13
    for j in range(3):
        x, y = 1.45+j*.27, -2.24-j*1.98
        count = 10 if m.detail else 1
        for k in range(count):
            u = 9.7*((k+.5)/count-.5)
            width = 9.7/count-(.09 if m.detail else 0)
            ring = rectangle(x+u*cos(skew), y+u*sin(skew), width, 1.45, skew)
            hi = [(*p, PENT+(.14 if n < 2 else .4)) for n, p in enumerate(ring)]
            m.quad(*hi, glass("33435a"))
            if k == 0 or not m.detail:
                a, b = rectangle(x, y, 9.7, 1.45, skew)[2:]
                m.quad((*a, PENT-.06), (*b, PENT-.06), (*b, PENT+.39), (*a, PENT+.39), "8c9396")
    # Skylights and the condensers toward the northwest corner.
    for x, y in ((-3.9, 9.9), (-3.95, 6.7), (-3.9, 3.4), (2.8, 5.2), (4.9, 5.2)):
        m.box(x, y, PENT-.08, 1.25, 1.25, .38, WHITE, top=glass("7d929c"), bottom=False)
    for i in range(2):
        for j in range(3):
            x, y = .2+i*1.15, 8.3+j*1.2
            m.box(x, y, PENT-.02, .86, .86, .92, STEEL, top="6d7577", bottom=False)
            if m.detail:
                m.column(x, y, PENT+.9, .33, .05, "3f4749", 9)


def build(m):
    top = FRONT[1]+FRONT[2]+.05
    ring = lower()
    # Recess sides are brownstone, the remaining outside walls are brick.
    for i, w in enumerate(m.walls(ring)):
        paint = BASE if i in (1, 2, 3, 6, 7, 8) else BRICK
        w.panel(w.length/2, -2.6, w.length, top+2.6, paint, 0)
    m.prism(lower(.08), -2.6, PLINTH, BASE, cap=SILL)
    upper = [(PARTY, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH), (WEST, JOG), (PARTY, JOG)]
    m.prism(upper, top, DECK, BRICK, cap=False)
    south, east, north, west, step, party = m.walls(upper)
    # The shorter side arch needs a plain panel up to the shared floor line.
    s, r, spring, _ = SIDE
    east.panel(s, spring+r+.05, 2*r, top-spring-r-.05, BRICK, 0)
    opening(south, *FRONT)
    opening(east, *SIDE)
    entrance(m, south)
    carriage(m, east)

    belt = [(PARTY, SOUTH-.13), (EAST+.13, SOUTH-.13), (EAST+.13, NORTH)]
    for a, b in zip(belt, belt[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, BELT, w.length, .54, STONE, 0)
        q = -.13
        m.quad(w.pt(0, BELT+.54), w.pt(w.length, BELT+.54), w.pt(w.length, BELT+.54, q), w.pt(0, BELT+.54, q), SILL)

    # Chandler Street. The two upper floors gather their openings in pairs.
    for i, d in enumerate((1.9, 4.05, 6.2, 12.65, 14.8, 16.95)):
        arched(south, south.length-d, 0, i)
    for k, bays in enumerate(((1.9, 5.05, 6.85, 8.55, 10.3, 12.05, 13.85, 15.75, 17.5),
                              (1.9, 5.2, 6.6, 8.7, 10.1, 12.2, 13.6, 15.75, 17.5),
                              (1.9, 5.2, 6.6, 8.7, 10.1, 12.2, 13.6, 15.75, 17.5))):
        for i, d in enumerate(bays):
            sash(south, south.length-d, 7.86+3.18*k, 0, i, k+1)

    # Cazenove Street. The first floor has the oriel and a run of five sashes.
    for i, s in enumerate((2.55, 6.9)):
        arched(east, s, 1, i)
    oriel(m, east, 6.9)
    pairs = (2.55, 6.2, 7.6, 9.85, 11.25, 13.5, 14.85, 17.1, 18.5, 21.2)
    for k, bays in enumerate(((2.55, 9.35, 10.75, 12.1, 13.45, 14.85, 17.4, 18.75, 21.35), pairs, pairs)):
        for i, s in enumerate(bays):
            sash(east, s, 7.86+3.18*k, 1, i, k+1)
    for i, s in enumerate((16.4, 18.7, 21.45)):
        sash(east, s, 4.95, 1, i, 4, .82, 1.6, False)
    for i, s in enumerate((17.4, 21.45)):
        sash(east, s, 2.3, 1, i, 5, .84, 1.72)
    for s in (15.4, 17.6):
        east.panel(s, .6, .85, .62, "353638", .12)

    # Plain rear walls. Their spacing is illustrative.
    for k in range(4):
        for i, s in enumerate((2.0, 5.3, 8.6, 11.0, 14.3)):
            sash(north, s, 4.1+3.22*k, 2, i, k)
        for i, s in enumerate((2.2, 5.5, 8.4, 10.9)):
            sash(west, s, 4.1+3.22*k, 3, i, k)
    cornice(m)
    terrace(m)
    penthouse(m)
