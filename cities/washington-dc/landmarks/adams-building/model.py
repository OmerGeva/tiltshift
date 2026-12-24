"""Two Victorian shopfronts on F Street joined to a wedge-shaped rear block.

The Adams Building and 812 F Street keep their brick fronts. Behind them rise
two stepped glass bays, a diagonal brick wall and a metal penthouse.
"""
from art import brick, glass, metal, washed, window

PLACE = dict(
    name="Adams Building",
    at=[-77.0234741, 38.8968815],
    angle=0,
    group="attraction",
    detail=58,
    replace=[[0, 0, 3, 3]],
    view=[-3, 6, 12, 19.25, 52, 205],
)

RED = brick("a34a3b")
PARTY = brick("b98168")
WEDGE = brick("ad6a50")
BAND = washed("8c5341")
CREAM = "eadfbd"
TAN = "a99a7c"
SLATE = washed("59656c")
STEEL = metal("6f8d8a")
PANEL = "9fb8ba"
COPING = metal("8d9b9a")
ROOF = "d9dcd8"
DARK = glass("3d5360")
LIT = window("6b6a5c")
PANE = glass("6f97a6")
OFFICE = window("7f9da6")
TERRACE = "d3c6b0"
FRAME = washed("d9d0b8")

BASE = -2.5
FLOORS = [0, 4.6, 8.3, 12, 15.8, 19.5, 23.2, 26.9]
LOW, HIGH = FLOORS[5], FLOORS[7]

# Survey corners. The upper and lower brick blocks split at STEP.
STEP = 18.5


def diagonal(x):
    """North edge of the brick wedge, from the surveyed corners."""
    if x > 16:
        return -3.7-(x-16)*5.9/14.7
    return 8.8-(x+16.9)*12.5/32.9


def room(i, j, seed):
    """A sparse, repeatable choice of occupied rooms, equal at both scales."""
    return LIT if (i*7+j*11+seed*5+i*j) % 9 < 2 else DARK


def parapet(m, ring, z, height, thick, tint, cap):
    """An upstand with an open terrace inside it."""
    x = sum(p[0] for p in ring)/len(ring)
    y = sum(p[1] for p in ring)/len(ring)
    inner = []
    for i, (px, py) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        # Intersect the two neighbouring edges after moving each inwards.
        ux, uy = px-ax, py-ay
        vx, vy = bx-px, by-py
        lu, lv = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        ux, uy, vx, vy = ux/lu, uy/lu, vx/lv, vy/lv
        cross = ux*vy-uy*vx
        if abs(cross) < .05:
            inner.append((px-uy*thick, py+ux*thick))
        else:
            k = thick*(1-(ux*vx+uy*vy))/cross
            inner.append((px-uy*thick-ux*k, py+ux*thick-uy*k))
    m.sides(ring, z, ring, z+height, tint)
    m.cap(ring, z+height, cap, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], z+height, tint)
    return inner


def adams(m):
    """Two storeys, two triple windows and a broad blank name board."""
    w, e, s, n, top = -14.9, -4.5, 8.8, 23, 9.3
    m.prism([(w, s), (e, s), (e, n), (w, n)], BASE, top, RED, ROOF)
    f = m.wall((e, n), (w, n))
    c = f.length/2
    # Shopfront
    f.panel(c, .3, 9.5, 3.25, SLATE, .06)
    for i in range(4):
        f.panel(1.62+i*2.39, .55, 2.0, 2.75, window("8a7d63") if i == 1 else DARK, .1)
    f.box(c, 3.55, f.length, .5, .42, SLATE, .2)
    # Triple arched windows under linked brick hoods
    for g, middle in enumerate((c-2.45, c+2.45)):
        for i in range(3):
            p = middle+(i-1)*1.18
            f.arch(p, 4.75, 1.0, 3.2, FRAME, .07, 6 if m.detail else 3)
            f.arch(p, 4.87, .76, 2.95, room(i, g, 1), .1, 6 if m.detail else 3)
            if m.detail:
                f.panel(p, 6.2, .78, .08, FRAME, .13)
                hood = [f.pt(p-.59, 7.75, .15), f.pt(p-.3, 8.12, .15), f.pt(p, 8.25, .15),
                        f.pt(p+.3, 8.12, .15), f.pt(p+.59, 7.75, .15)]
                m.rail(hood, .07, BAND, 4)
        if m.detail:
            f.box(middle, 4.58, 3.75, .3, .16, FRAME, .12)
    if m.detail:
        f.panel(c, 8.5, 9.4, .16, BAND, .07)
    # Name board, brackets, end blocks and centre gable
    f.box(c, 8.85, f.length, .62, .34, CREAM, .2)
    f.box(c, 9.19, f.length-.1, .42, 1.25, CREAM, .05)
    f.panel(c, 9.46, 8.5, .68, SLATE, .3)
    f.box(c, 10.44, f.length+.1, .74, .22, CREAM, .18)
    for sign in (-1, 1):
        f.box(c+sign*4.88, 8.35, .56, .72, 2.5, CREAM, .2)
    f.box(c, 10.66, 1.6, .5, .62, CREAM, .12)
    a, b, t = f.pt(c-.95, 11.28, .4), f.pt(c+.95, 11.28, .4), f.pt(c, 11.75, .4)
    p, q, r = f.pt(c-.95, 11.28, -.15), f.pt(c+.95, 11.28, -.15), f.pt(c, 11.75, -.15)
    m.tri(a, b, t, CREAM)
    m.tri(q, p, r, CREAM)
    m.quad(b, q, r, t, CREAM)
    m.quad(p, a, t, r, CREAM)
    if m.detail:
        for i in range(12):
            f.box(.95+i*.773, 8.58, .2, .34, .27, CREAM, .22)
        # Low party upstands and roof plant
        for x in (w+.16, e-.16):
            m.box(x, (s+n)/2+.5, top, .32, n-s-2, .45, PARTY, bottom=False)
        m.box(-8.2, 14.2, top, 1.5, 1.2, .8, PANEL, bottom=False)
        m.box(-11.8, 17.2, top, 1.1, 1.1, .55, PANEL, bottom=False)
    # The surveyed canopy bows gently over the pavement
    plan = [(-15.1, 23.08), (-4.6, 23.08), (-4.6, 25.4), (-6.6, 25.7),
            (-10.1, 25.7), (-12.9, 25.6), (-15.1, 25.2)]
    with m.drape():
        m.cap([(-15.5, 22.9), (-4.4, 22.9), (-4.4, 25.5), *plan[3:6], (-15.5, 25.3)], .17, "e8e0d6")
    m.prism(plan, 3.62, 4.12, SLATE, "77827f", bottom=True)
    if m.detail:
        m.edge(plan[2:], 4.16, .06, STEEL, 4)
        for x in (-13.2, -9.8, -6.4):
            m.beam((x, 23.1, 5.7), (x, 25.2, 4.14), .035, STEEL, 4)
    m.light(-9.8, 24.6, 3.4, 5.5, "ffc686")


def house(m):
    """Narrow 812 F Street, taller than its neighbour, with a bracketed crown."""
    w, e, s, n = -4.5, .2, 8.8, 23.2
    front, back = 13.2, 11.6
    plan = [(w, s), (e, s), (e, n), (w, n)]
    lift = [back, back, front, front]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*plan[i], BASE), (*plan[j], BASE), (*plan[j], lift[j]), (*plan[i], lift[i]),
               RED if i == 2 else PARTY)
    m.quad(*[(*p, z-.3) for p, z in zip(plan, lift)], ROOF)
    f = m.wall((e, n), (w, n))
    c = f.length/2
    f.panel(c, .3, 4.1, 3.3, SLATE, .06)
    f.panel(c-1.0, .5, 1.6, 2.7, DARK, .1)
    f.panel(c+1.0, .5, 1.6, 2.7, DARK, .1)
    f.box(c, 3.65, f.length-.1, .55, .4, SLATE, .22)
    for k, z in enumerate((5.0, 8.85)):
        for i in (0, 1):
            p = c+(i-.5)*2.15
            f.arch(p, z, 1.22, 2.55, SLATE, .07, 6 if m.detail else 3)
            f.arch(p, z+.12, .94, 2.3, room(i, k, 6), .1, 6 if m.detail else 3)
            if m.detail:
                f.box(p, z-.16, 1.4, .3, .16, SLATE, .12)
                f.panel(p, z+1.15, .96, .08, SLATE, .13)
                hood = [f.pt(p-.78, z+2.1, .16), f.pt(p-.62, z+2.52, .16), f.pt(p, z+2.72, .16),
                        f.pt(p+.62, z+2.52, .16), f.pt(p+.78, z+2.1, .16)]
                m.rail(hood, .11, SLATE, 4)
    f.box(c, 12.0, f.length, .3, 1.25, TAN, .1)
    f.box(c, 13.25, f.length+.1, 1.0, .3, TAN, .32)
    a, b, t = f.pt(c-1.65, 13.55, .78), f.pt(c+1.65, 13.55, .78), f.pt(c, 14.2, .78)
    p, q, r = f.pt(c-1.65, 13.55, -.1), f.pt(c+1.65, 13.55, -.1), f.pt(c, 14.2, -.1)
    m.tri(a, b, t, TAN)
    m.tri(q, p, r, TAN)
    m.quad(b, q, r, t, TAN)
    m.quad(p, a, t, r, TAN)
    for s1 in (.3, 1.62, 3.08, 4.4):
        f.box(s1, 11.9, .26, .62, 1.35, TAN, .32)
    if m.detail:
        for y in (12.6, 17.4):
            m.box(w+.25, y, 11.4, .5, 1.1, 2.0, PARTY, bottom=False)


def glazed(m, ring, z, top, faces, seed):
    """Floor-high glazing behind an open cage of posts and sun rails."""
    m.sides(ring, BASE, ring, z, PARTY)
    m.sides(ring, z, ring, top, PANE)
    m.cap(ring, top, TERRACE)
    levels = [h for h in FLOORS if z <= h <= top]
    for i in faces:
        w = m.wall(ring[i], ring[(i+1) % len(ring)])
        n = max(1, round(w.length/3.1))
        for h in levels:
            w.box(w.length/2, h-.24, w.length, .24, .4, STEEL, .1)
        # A few occupied rooms, one glazing bay wide, at both scales
        pitch = (w.length-.2)/n
        for k, (h, up) in enumerate(zip(levels, levels[1:])):
            for j in range(n):
                if (j*5+k*7+i*3+seed*4) % 11 < 2:
                    w.panel(.1+pitch*(j+.5), h+.12, pitch-.3, up-h-.5, OFFICE, .07)
        for j in range(n+1):
            s = .1+pitch*j
            w.box(s, z, .17, .42, top-z+.85, STEEL, .24)
        if m.detail:
            for j in range(n):
                s = .1+(w.length-.2)*(j+.5)/n
                w.panel(s, z, .1, top-z, STEEL, .16)
            for h in levels[:-1]:
                for up in (2.62, 2.95):
                    w.box(w.length/2, h+up, w.length+.7, .1, .08, STEEL, .5)
            for up in (.42, .84):
                w.box(w.length/2, top+up, w.length, .07, .06, STEEL, .24)
        else:
            w.box(w.length/2, top+.7, w.length, .1, .14, STEEL, .24)


def pairs(m, wall, spots, levels, seed):
    """Punched double windows in the plain brick."""
    for i, s in enumerate(spots):
        for j, z in enumerate(levels):
            for k in (-.66, .66):
                wall.panel(s+k, z+.85, 1.02, 2.05, room(i*2+(k > 0), j, seed), .06)
                if m.detail:
                    wall.panel(s+k, z+1.55, 1.02, .07, STEEL, .1)
                    wall.box(s+k, z+.72, 1.14, .16, .13, BAND, .05)


def wedge(m):
    upper = [(-16.9, -14.3), (STEP, -15.04), (STEP, diagonal(STEP)), (16, -3.7), (-16.9, 8.8)]
    lower = [(STEP, -15.04), (30.7, -15.3), (30.7, -9.6), (STEP, diagonal(STEP))]
    m.sides(upper, BASE, upper, HIGH, WEDGE)
    m.cap(upper, HIGH, TERRACE)
    parapet(m, upper, HIGH, .95, .42, WEDGE, COPING)
    for i in (0, 1, 2):
        a, b = lower[i], lower[i+1]
        m.quad((*a, BASE), (*b, BASE), (*b, LOW), (*a, LOW), WEDGE)
    m.cap(lower, LOW, TERRACE)
    parapet(m, lower, LOW, .8, .38, WEDGE, COPING)

    north = m.wall((16, -3.7), (-16.9, 8.8))
    end = m.wall((30.7, -9.6), (16, -3.7))
    west = m.wall(upper[4], upper[0])
    step = m.wall(upper[1], upper[2])
    street = m.wall(lower[1], lower[2])
    if m.detail:
        for w in (north, west):
            for z in FLOORS[4:7]:
                w.panel(w.length/2, z-.1, w.length, .2, BAND, .04)
        for z in FLOORS[4:5]:
            end.panel(end.length/2, z-.1, end.length, .2, BAND, .04)
    # Openings appear only above the roofs and glass bays that abut the wall
    pairs(m, north, [32.6], FLOORS[3:7], 2)
    pairs(m, north, [2.2, 5.4, 8.6, 11.8, 15.0], FLOORS[6:7], 3)
    pairs(m, end, [2.4, 5.6, 8.8], FLOORS[4:5], 4)
    pairs(m, west, [3.2, 6.4, 19.4], FLOORS[6:7], 5)
    # Recessed green-glass bay over the Warder Building
    west.panel(12.8, FLOORS[6]+.2, 6.6, 3.2, PANE, .06)
    west.panel(14.8, FLOORS[6]+.3, 1.9, 2.8, OFFICE, .09)
    # Terrace doors in the step, under a steel frame
    z = LOW
    step.panel(step.length/2, z+.05, 5.4, HIGH-z-.7, PANE, .06)
    step.panel(step.length/2+1.8, z+.15, 1.55, 3.1, OFFICE, .09)
    for i in range(4):
        step.box(step.length/2+(i-1.5)*1.8, z, .15, .36, HIGH-z+.5, STEEL, .2)
    for h in (z+3.4, HIGH-.5):
        step.box(step.length/2, h, 5.7, .5, .2, STEEL, .26)

    # Narrow Eighth Street front, with a glazed steel bay between brick piers
    c = street.length/2
    street.box(c, .3, 4.5, .3, 3.5, STEEL, .04)
    for k in (-1, 1):
        street.panel(c+k*1.05, .5, 1.85, 2.85, window("8f8468") if k < 0 else DARK, .24)
    street.box(c, 3.95, 5.0, 1.3, .24, STEEL, .5)
    street.panel(c, 4.7, 4.0, LOW-5.5, PANE, .06)
    for k, h in ((-1, FLOORS[2]), (1, FLOORS[3])):
        street.panel(c+k*.98, h+.4, 1.7, 2.8, OFFICE, .09)
    for k in (-1, 0, 1):
        street.box(c+k*1.98, 4.7, .16, .4, LOW-5.4, STEEL, .2)
    for z in FLOORS[1:6]:
        street.box(c, z-(.75 if z == LOW else 0), 4.3, .5, .32, STEEL, .22)
        if m.detail and z < LOW:
            street.box(c, z+2.75, 4.5, .1, .08, STEEL, .46)
    m.light(31.6, -12.4, 3.5, 4.5, "ffc686")


def penthouse(m):
    """Metal-clad plant floor following the diagonal, with an open fan well."""
    z, top = HIGH, 31.5
    ring = [(-12.5, -10.8), (5.5, -10.8), (5.5, -12), (14.3, -12), (14.3, -8.2), (-12.5, 2)]
    well = [(-6, -10.2), (5, -10.2), (5, -5.4), (-6, -1.2)]
    m.sides(ring, z, ring, top, PANEL)
    m.cap(ring, top, "7f8583", [well[::-1]])
    floor = top-2.2
    m.sides(well[::-1], floor, well[::-1], top, "76807f")
    m.cap(well, floor, "505a5c")
    # The survey's highest returns belong to equipment above the screen
    m.box(-1, -7.4, floor, 1.9, 4.2, 3.2, PANEL, bottom=False)
    m.box(2.7, -7.7, floor, 3.1, 3.4, 3.7, COPING, bottom=False)
    m.box(-4.1, -6.3, floor, 2.8, 5.2, 1.5, PANEL, bottom=False)
    if not m.detail:
        return
    for x in (1.95, 3.45):
        for y in (-8.5, -6.9):
            m.column(x, y, floor+3.7, .62, .14, "46525a", 10)
    for y in (-8.2, -6.3, -4.4):
        m.box(-4.1, y, floor+1.5, 2.5, 1.0, .16, "59656a", bottom=False)
    for i, w in enumerate(m.walls(ring)):
        w.box(w.length/2, top-.05, w.length+.1, .22, .16, COPING, .03)
        n = round(w.length/2.7)
        for j in range(1, n):
            w.panel(w.length*j/n, z+.95, .06, top-z-1, COPING, .04)
        if i == 5:
            continue
    w = m.wall(ring[4], ring[5])
    for s in (4.4, 8.2):
        w.panel(s, z+1.5, 2.8, 1.5, "5e6c70", .07)
    for x, y in ((-14.6, -12.6), (-14.6, 4.6), (16.8, -13.2), (16.8, -7.2)):
        m.box(x, y, z, .9, .9, .55, "777d76", bottom=False)
        m.box(x, y, z+.55, .7, .7, .5, "62834f", bottom=False)


def build(m):
    adams(m)
    house(m)
    # Tall bay behind the two shopfronts. It overlooks their roofs.
    west = [(-12.9, diagonal(-12.9)), (.2, diagonal(.2)), (.2, 10.3), (-12.9, 10.3)]
    glazed(m, west, 8.9, FLOORS[6], (1, 2, 3), 1)
    # One floor lower behind the LeDroit Building
    east = [(.2, diagonal(.2)), (15.9, diagonal(15.9)), (15.9, 3.2), (.2, 3.2)]
    glazed(m, east, 8.3, FLOORS[5], (1, 2), 2)
    wedge(m)
    penthouse(m)
