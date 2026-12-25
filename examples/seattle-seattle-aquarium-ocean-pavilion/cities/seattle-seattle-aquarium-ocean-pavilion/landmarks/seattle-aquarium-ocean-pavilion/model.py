"""Seattle Aquarium Ocean Pavilion, 2024.

Local +Y runs up Elliott Way and the glass front faces the plaza on -Y. The
cedar wall sweeps along the promenade on -X. Zero is the plaza, about +16.5 ft.
Heights follow the published levels. The plan is an original estimate by eye.
"""
from math import hypot, sin

from art import glass, leaf, metal, rectangle, warm, window

LOW, HIGH = 14.0, 15.4            # roof levels at +62.5 and +67 ft
SOFFIT = 5.2                      # underside of the 48 ft cantilever
SILL = 5.5
TOWER = 18.7                      # elevator shaft
FRONT, BACK = -34.5, -26.0        # glass front, start of the street wall
EAST = 9.5
LEAN = 1.2                        # the cedar wall flares outward as it rises

# Cedar wall, from the plaza corner north and around the rounded end.
KNOTS = [(-12, -34.5), (-15.3, -21), (-18.6, -7), (-21.1, 5), (-21.5, 15),
         (-19, 24.5), (-13.5, 31), (-6, 35), (2, 36.2), (8, 33.8)]
SOUTH = [(5.5, FRONT), (5.5, BACK), (EAST, BACK), (EAST, 29)]
OUTLINE = KNOTS[:1] + SOUTH + KNOTS[:0:-1]

PLACE = dict(
    name="Seattle Aquarium Ocean Pavilion",
    at=[-122.342756, 47.608144],
    angle=33,
    group="attraction",
    view=[-4, -4, 6, 18.35, 60, 12],
    detail=60,
    replace=[[list(p) for p in OUTLINE]],
    lot=dict(ground=[[-13.5, -36.5], [15, -36.5], [15, -24.5], [11, -24.5], [11, 30], [8.8, 35.5],
                     [2, 37.8], [-7, 36.8], [-15.5, 33.5], [-23.5, 27.5], [-27.5, 15], [-27, 4],
                     [-24.5, -8], [-21.5, -19], [-17, -21]], surface="plaza"),
)

CEDAR = ["b98650", "b07d49", "c08e59", "b5834e"]
FAR_CEDAR = "ad7c4a"
GAP = "6f4a2b"
TIMBER = "a98a66"
CONCRETE = "cbc8bf"
DECK = "d2cfc6"                   # plain, since a lot fades paving at its edge
STEEL = metal("50565b")
SEAM = metal("3d4247")
DARK = "2c3033"
FRAME = metal("6b7378")
RAIL = metal("8c8478")
UNIT = "a3a9aa"
PANE = glass("34474f")
CLEAR = glass("5b7781")
ROOM = warm("4a5f66")
REEF = window("3f7f88")
PLANT = [leaf("5d7440"), leaf("6d8248"), leaf("4f683a")]


def spline(knots, n):
    """Evenly spaced points on a smooth curve through the knots."""
    p = [tuple(2*a-b for a, b in zip(knots[0], knots[1]))] + knots
    p += [tuple(2*a-b for a, b in zip(knots[-1], knots[-2]))]
    fine = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(24):
            t = i/24
            fine.append(tuple(.5*(2*q+(r-o)*t+(2*o-5*q+4*r-s)*t*t+(3*q-o-3*r+s)*t**3)
                              for o, q, r, s in zip(a, b, c, d)))
    fine.append(knots[-1])
    run = [0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    out, j = [], 0
    for i in range(n+1):
        s = run[-1]*i/n
        while j < len(run)-2 and run[j+1] < s:
            j += 1
        t = (s-run[j])/(run[j+1]-run[j])
        out.append(tuple(u+(v-u)*t for u, v in zip(fine[j], fine[j+1])))
    return out


def offset(path, d):
    """Move an open path sideways. Positive is away from the building."""
    out = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(i-1, 0)], path[min(i+1, len(path)-1)]
        l = hypot(b[0]-a[0], b[1]-a[1])
        out.append((x-(b[1]-a[1])/l*d, y+(b[0]-a[0])/l*d))
    return out


def under(m, ring, z, tint):
    """A ceiling, seen from below."""
    start = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[start:] = [(c, b, a, t) for a, b, c, t in m.faces[start:]]


def lower(y):
    """Bottom edge of the cedar: soffit, then the long rounded window."""
    if y <= -6:
        return SOFFIT
    if y >= 18:
        return 0
    t = abs((y-6)/12)
    return SOFFIT+4.5*max(0, 1-t**3.2)**.5


def cedar(m, path):
    inner = offset(path, -LEAN)

    def at(i, z, out=0):
        t = (LOW-z)/(LOW-SOFFIT)
        (x, y), (u, v) = path[i], inner[i]
        return x+(u-x)*(t-out), y+(v-y)*(t-out), z

    glazing = offset(path, -LEAN-.9)
    for i in range(len(path)-1):
        j = i+1
        a, b = lower(path[i][1]), lower(path[j][1])
        if path[j][1] >= 18 and i < len(path)*.7:     # north end of the window
            b = a if path[i][1] < 18 else 0
        tint = CEDAR[(i//2*7+i//6) % 4] if m.detail else FAR_CEDAR
        m.quad(at(j, b), at(i, a), at(i, LOW), at(j, LOW), tint)
        if m.detail:
            for k in range(26):
                z = .45+k*.52
                if z > max(a, b)+.08:
                    m.quad(at(j, z, .03), at(i, z, .03), at(i, z+.1, .03), at(j, z+.1, .03), GAP)
        y = path[i][1]
        if -7.5 < y < 18:
            p, q = glazing[i], glazing[j]
            pane = ROOM if (i*len(path)//97) % 5 == 1 else CLEAR
            m.quad((*q, SILL), (*p, SILL), (*p, 10), (*q, 10), pane)
            # Reveal between the cedar and the recessed glass.
            m.quad(at(i, a), at(j, b), (*q, b), (*p, a), GAP)
            if y > 0:
                m.quad(at(j, 0), at(i, 0), at(i, SILL), at(j, SILL), FAR_CEDAR)
            m.quad(at(j, SILL), at(i, SILL), (*p, SILL), (*q, SILL), CONCRETE)
            if path[j][1] >= 18:
                m.quad(at(j, SILL), (*q, SILL), (*q, a), at(j, a), FAR_CEDAR)
            if m.detail and i % 2 == 0:
                m.beam((*p, SILL), (*p, a+.1), .06, FRAME, 4)


def front(m):
    """The cantilevered glass box over the entrance plaza."""
    w = m.wall((-12+LEAN*.5, FRONT), (5.5, FRONT))
    l = w.length
    # The plaza corner follows the flare of the cedar wall.
    low, top = (-12+LEAN, FRONT, SOFFIT), (-12, FRONT, LOW)
    m.quad(low, (5.5, FRONT, SOFFIT), (5.5, FRONT, LOW), top, PANE)
    rows = [(6.45, 2.2), (8.8, 2.35), (11.3, 2.35)]
    n = 8
    for r, (z, h) in enumerate(rows):
        for i in range(n):
            if (i*5+r*3) % 7 in (1, 4):
                w.panel(1+(l-1)*(i+.5)/n, z, (l-1)/n-.12, h, REEF, .05)
    # Plain spandrel where the building carries its sign.
    w.panel(l/2, SOFFIT, l-.4, 1.05, SEAM, .07)
    w.panel(l/2, LOW-.35, l, .35, FRAME, .08)
    for z, h in rows[1:] if not m.detail else rows:
        w.panel(l/2, z-.12, l-.2, .1, FRAME, .09)
    for i in range(n+1):
        if m.detail or i % 2 == 0:
            w.box(1+(l-1)*i/n if i else .7, 6.3, .1, .22, LOW-6.35, FRAME, out=.06)
    side = m.wall((5.5, FRONT), (5.5, BACK))
    m.quad((5.5, FRONT, SOFFIT), (5.5, BACK, SOFFIT), (5.5, BACK, LOW), (5.5, FRONT, LOW), PANE)
    for i in range(1, 5 if m.detail else 1):
        side.box(i*1.7, SOFFIT, .1, .2, LOW-SOFFIT, FRAME)
    m.quad((5.5, BACK, 0), (EAST, BACK, 0), (EAST, BACK, 15.6), (5.5, BACK, 15.6), STEEL)


def ground(m, path):
    """Recessed entrance level, dark ceiling and the oculus above the plaza."""
    west = [p for p in offset(path, -LEAN-3.2) if -18 < p[1] < 4]
    line = [(EAST-.6, BACK), (5, -22.5), (-1, -20.6), (-7, -20)] + west
    for i, (b, a) in enumerate(zip(line, line[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, SOFFIT, PANE, 0)
        n = max(1, round(w.length/1.6))
        for k in range(n):
            if (i*3+k) % 5 in (0, 3) and i < 9:
                w.panel(w.length*(k+.5)/n, .15, w.length/n-.14, 2.9, ROOM, .05)
            if m.detail:
                w.box(w.length*k/n, 0, .09, .16, SOFFIT, FRAME)
        w.panel(w.length/2, 3.1, w.length, .14, FRAME, .07)
    rim = [p for p in offset(path, -LEAN) if p[1] < 8]
    under(m, [rim[0], (5.5, FRONT), (5.5, BACK), (EAST, BACK), (EAST, 8)] + rim[:0:-1], SOFFIT, DARK)
    if m.detail:
        # A steel cone opens to the reef tank.
        for r1, z1, r2, z2, tint in ((3.4, 4.95, 1.9, 5.12, FRAME), (3.4, 4.95, 3.7, 5.18, SEAM)):
            m.column(-2, -27.5, z1, r1, z2-z1, tint, 24, r2, cap=False)
        under(m, [(-2+x, -27.5+y) for x, y in rectangle(0, 0, 2.7, 2.7)], 5.13, REEF)
        for i in range(12):
            y = FRONT+.8+i*.95
            if abs(y+27.5) > 3.8:
                m.box(-3, y, 4.85, 14.5-i*.08, .07, .33, SEAM)
    # Inclined concrete pier near the promenade.
    m.prism(rectangle(-11.2, -15.5, 1.1, 4.2), 0, SOFFIT, DARK, cap=False,
            roof=rectangle(-12.2, -17.2, 1.1, 4.8))
    m.light(-2, -27, 3.6, 8, "9fd3dc")


def terrace(m, path):
    """Cedar-clad plinth with the stair that climbs beside the west wall."""
    a = next(i for i, p in enumerate(path) if p[1] > -17)
    b = next(i for i, p in enumerate(path) if p[1] > 28)
    piece = path[a:b+1]
    n = 66 if m.detail else 22
    line = spline(piece[::max(1, len(piece)//9)] + piece[-1:], n)
    inner, outer = offset(line, -1.9), offset(line, 3.6)
    # The far end curves back to the wall, where the public steps carry on.
    for i in range(n+1):
        t = max(0, (i/n-.74)/.26)
        k = 1-(1-t*t)**.5
        outer[i] = tuple(u+(v-u)*k*.8 for u, v in zip(outer[i], inner[i]))
    steps = n*5//11
    rise = [SILL*min(1, (i+1)/steps) for i in range(n)]
    last = 0
    for i in range(n):
        z = rise[i]
        p, q, r, s = outer[i], outer[i+1], inner[i+1], inner[i]
        m.quad((*q, z), (*p, z), (*s, z), (*r, z), CONCRETE)
        m.quad((*q, 0), (*p, 0), (*p, z), (*q, z), CEDAR[i//4 % 4] if m.detail else FAR_CEDAR)
        if z > last:
            m.quad((*p, last), (*s, last), (*s, z), (*p, z), "b4b0a6")
        if m.detail:
            for k in range(10):
                if .3+k*.52 < z-.1:
                    e, f = offset([p, q], .03)
                    m.quad((*f, .3+k*.52), (*e, .3+k*.52), (*e, .4+k*.52), (*f, .4+k*.52), GAP)
        last = z
    m.quad((*inner[-1], 0), (*outer[-1], 0), (*outer[-1], SILL), (*inner[-1], SILL), CONCRETE)
    top = [(*outer[i], rise[min(i, n-1)]+1.05) for i in range(0, n+1, 3 if m.detail else 11)]
    m.rail(top, .05, RAIL, 4 if m.detail else 3)
    if m.detail:
        for x, y, z in top:
            m.beam((x, y, z-1.05), (x, y, z), .035, RAIL, 3)
        m.rail([(x, y, z-.5) for x, y, z in top], .02, RAIL, 3)


def street(m):
    """Seamed metal wall on Elliott Way, with the animal-care windows."""
    top = 15.6
    m.quad((EAST, BACK, 0), (EAST, 29, 0), (EAST, 29, top), (EAST, BACK, top), STEEL)
    m.quad((EAST, 29, 0), (8, 33.8, 0), (8, 33.8, LOW), (EAST, 29, LOW), STEEL)
    w = m.wall((EAST, BACK), (EAST, 29))
    w.panel(w.length/2, 0, w.length, 1.6, CONCRETE, .06)
    if m.detail:
        for i in range(1, 74):
            w.panel(i*.75, 1.6, .07, top-1.6, SEAM, .03)
    # Centre, sill, width, height, columns, rows and occupied panes.
    for s, z, wide, high, c, r, on in ((4, 6.6, 4.6, 3.6, 3, 2, (1,)), (20, 5, 7.5, 7.8, 5, 3, (3, 6, 12)),
                                      (29.5, 8.3, .9, 2.4, 1, 1, ()), (37, 5, 4.8, 7.8, 3, 3, (2, 7)),
                                      (43.5, 8.3, .9, 2.4, 1, 1, (0,)), (12, 2.2, 6, 1.5, 4, 1, (2,)),
                                      (47, 1.9, 2, 2.6, 1, 1, ())):
        w.panel(s, z-.12, wide+.24, high+.24, FRAME, .08)
        w.panel(s, z, wide, high, PANE, .11)
        for k in on:
            w.panel(s-wide/2+wide*(k % c+.5)/c, z+high*(k//c)/r+.05, wide/c-.1, high/r-.1, ROOM, .14)
        if m.detail:
            for k in range(1, c):
                w.panel(s-wide/2+wide*k/c, z, .08, high, FRAME, .17)
            for k in range(1, r):
                w.panel(s, z+high*k/r, wide, .08, FRAME, .18)


def bed(m, ring, z, h, seed):
    """Planted strip: a low green mass with a few rounded shrubs."""
    m.prism(ring, z, z+h, PLANT[seed % 3])
    if not m.detail:
        return
    n = len(ring)//2
    left, right = ring[:n], ring[:n-1:-1]
    for i, (a, b, c, d) in enumerate(zip(left, left[1:], right, right[1:])):
        wide = hypot(a[0]-c[0], a[1]-c[1]) > 3.5
        for k in range(8 if wide else 4):
            t = (k+.5)/(8 if wide else 4)
            s = .5+(.36 if wide else .24)*sin(seed+i*9+k*5)
            p = [u+(v-u)*t for u, v in zip(a, b)]
            q = [u+(v-u)*t for u, v in zip(c, d)]
            r = .55+.3*abs(sin(seed*3+i*5+k*7))
            m.dome(p[0]+(q[0]-p[0])*s, p[1]+(q[1]-p[1])*s, z+h-.1, r, r*.95, PLANT[(i+k+seed) % 3], 6, 2)


def roof(m, path):
    """Public terrace on two levels, its gardens and the equipment well."""
    m.cap([path[0]] + [(5.5, FRONT), (5.5, BACK), (2.2, BACK), (2.2, 27), (EAST, 29)] + path[:0:-1], LOW, DECK)
    upper = [(-5.2, -25.5), (2.2, BACK), (2.2, 27), (EAST-.5, 29.2), (7.6, 33), (2, 35.2), (-5.6, 34),
             (-11, 29.5), (-14, 22), (-14.8, 14), (-14, 5), (-11.3, -7), (-8.2, -17)]
    m.prism(upper, LOW, HIGH, CONCRETE, cap=DECK)
    # Timber seating, on the plaza corner and in the west bend.
    for i in range(3):
        m.box(-1.6, -26.3-i*.95, LOW, 7.2, .95, 1.05-i*.35, TIMBER, bottom=False)
    west = [(-11, 29.5), (-14, 22), (-14.8, 14), (-14, 5)]
    for i in range(3):
        a, b = offset(west[::-1], i*.8), offset(west[::-1], (i+1)*.8)
        z = LOW+1.05-i*.35
        for j in range(3):
            m.quad((*b[j+1], z), (*b[j], z), (*a[j], z), (*a[j+1], z), TIMBER)
            m.quad((*b[j+1], z-.35), (*b[j], z-.35), (*b[j], z), (*b[j+1], z), "8f7354")
    bed(m, [(-14.1, 3.5), (-13.2, -7), (-9.7, -18), (-6.3, -26.5),
            (-5.6, -25.8), (-7.9, -17), (-11, -7), (-13.8, 3.5)], LOW, 1.75, 1)
    bed(m, [(-9.4, -2.5), (-7.4, -10.5), (-4.6, -18), (-1.8, -24.3),
            (-.8, -23.8), (-2.9, -16.8), (-6, -9.5), (-9, -2.5)], HIGH, .35, 2)
    bed(m, [(-14.6, 19.5), (-12.6, 25), (-9.5, 29.5), (-8.7, 28.7), (-11.4, 24), (-14, 19.5)], HIGH, .35, 3)
    bed(m, [(2.2, 30), (-1.4, 22), (-3, 10), (-2.7, -3), (-.6, -15), (2, -25),
            (2.2, -25), (2.2, -15), (2.2, -3), (2.2, 10), (2.2, 22), (7.5, 30)], HIGH, .45, 4)
    # Equipment well behind the garden.
    z = 14.3
    m.cap([(2.2, BACK), (EAST, BACK), (EAST, 29), (2.2, 27)], z, "8b9092")
    m.box(2.3, -2, HIGH, .25, 48, .75, CONCRETE, bottom=False)
    for x, y, w, d, h in ((4.3, -17.5, 3.4, 15.5, 2.45), (4, 4.5, 2.6, 21, 2.1), (7.4, 9, 3.2, 5, 2.35),
                          (7.3, 16.5, 3, 6, 1.7), (6, 23.5, 3, 4.5, 1.6), (7.9, -20.5, 2, 7, 1.7)):
        m.box(x, y, z, w, d, h, UNIT, bottom=False)
    # Two rows of heat-pump modules with round fans.
    m.box(7.7, -5.2, z, 2.6, 20, 1.75, "929a9c", bottom=False)
    for i in range(12 if m.detail else 0):
        for x in (7.05, 8.35):
            m.cap([(x+.5*u, -14.3+i*1.65+.5*v) for u, v in
                   ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], z+1.79, DARK)
    # Handrail around the public edge.
    rim = offset(path, -.25)
    line = [(2.2, BACK+.2), (5.3, BACK+.2), (5.3, FRONT+.2)] + rim[::1 if m.detail else 3]
    line = [(*p, LOW+1.15) for p in line]
    m.rail(line, .07, TIMBER, 4 if m.detail else 3)
    if m.detail:
        for d in (.4, .75):
            m.rail([(x, y, h-d) for x, y, h in line], .02, RAIL, 3)
        for x, y, h in line[::2]:
            m.beam((x, y, LOW), (x, y, h), .04, RAIL, 3)
    for i in range(3, len(path)-1, len(path)//9):
        m.light(*offset(path, -1)[i], LOW+.5, 2.4, "ffd2a0")


def tower(m):
    """Public elevator and the open steel stair beside it."""
    x, y, w, d = 11.3, -32.6, 3.8, 4.4
    m.box(x, y, 0, w, d, TOWER, STEEL, bottom=False)
    ring = rectangle(x, y, w, d)
    for k, wall in enumerate(m.walls(ring)):
        if k == 0:
            wall.panel(w*.62, .3, w*.62, TOWER-.9, CLEAR, .05)
            for i in range(1, 9 if m.detail else 4):
                wall.panel(w*.62, TOWER*i/(9 if m.detail else 4), w*.62, .12, FRAME, .08)
            wall.panel(w*.62, .3, .08, TOWER-.9, FRAME, .09)
        elif m.detail:
            for i in range(1, 6):
                wall.panel(wall.length*i/6, 0, .08, TOWER, SEAM, .03)
    # Covered landing back to the roof terrace.
    m.box(x-.3, -27.6, 17.1, 3.4, 5.6, .35, STEEL)
    m.box(x-.3, -27.6, HIGH-.3, 3.4, 5.6, .3, CONCRETE)
    for u in (9.6, 12.4):
        m.box(u, -25.1, 0, .25, .25, 17.1, STEEL, bottom=False)
    # Zigzag flights in the slot between the glass box and the elevator.
    levels = 5
    for i in range(levels):
        z0, z1 = i*HIGH/levels, (i+.5)*HIGH/levels
        z2 = (i+1)*HIGH/levels
        for u, a, b, p, q in ((6.7, -33.2, -28, z0, z1), (8.2, -28, -33.2, z1, z2)):
            m.quad((u-.65, a, p), (u+.65, a, p), (u+.65, b, q), (u-.65, b, q), SEAM)
            if m.detail:
                for s in (-.65, .65):
                    m.quad((u+s, a, p-.15), (u+s, b, q-.15), (u+s, b, q+.15), (u+s, a, p+.15), STEEL)
                    m.beam((u+s, a, p+1.05), (u+s, b, q+1.05), .03, RAIL, 3)
        m.box(7.45, -27.4, z1-.15, 2.9, 1.2, .15, SEAM)
        m.box(7.45, -33.8, z2-.15, 2.9, 1.2, .15, SEAM)


def build(m):
    path = spline(KNOTS, 72 if m.detail else 30)
    cedar(m, path)
    front(m)
    ground(m, path)
    terrace(m, path)
    street(m)
    roof(m, path)
    tower(m)
