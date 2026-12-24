"""Commerce Department: tiled ranges, six light courts and Doric colonnades."""
from math import hypot
from art import rectangle, edges, ashlar, warm, metal, glass, ceramic
from architecture import pillar, steps
from details import flag

PLACE = dict(
    name='Herbert C. Hoover Building',
    at=[-77.03286512, 38.89383932],
    angle=0,
    group='civic',
    order=67,
    detail=62,
    replace=[[3.43, -3.8, 4, 4]],
    view=[5.84, 0.0, 19.11, 17.036, 61, -74],
)

stone = ashlar("d8cfbe")
rustic = ashlar("c9bfac")
trim = "e6dcc9"
shade = "aa9f8d"
ledge = "b9b3a6"
tiles = ceramic("b8624a")
terrace = "a5625a"
gravel = "cbb68f"
plant = "b7bab6"
dark = ["47515a", "4d555c", "424b54", "515860"]
lamp = warm("4f585c")

BASE, ORDER, FRIEZE, CORNICE, DECK, PARAPET, EAVE, RIDGE = (
    11.13, 12.57, 25.37, 27.2, 28.3, 29.3, 32.6, 37.3)
HALF, INNER = 7.9, 3
LOWER = [(2.3, 2.45), (6.75, 2.2)]
UPPER = [(13.35, 2.95), (18.15, 2.35), (22.35, 2.2)]


def offset(path, d, closed=True):
    """Mitred parallel path. Positive distances lie right of travel."""
    n, out = len(path), []
    for i, (x, y) in enumerate(path):
        pair = []
        for j in (i-1, i):
            if closed or 0 <= j < n-1:
                (a, b), (c, e) = path[j % n], path[(j+1) % n]
                size = hypot(c-a, e-b)
                pair.append(((e-b)/size, (a-c)/size))
        (a, b), (c, e) = pair[0], pair[-1]
        k = d/(1+a*c+b*e)
        out.append((x+k*(a+c), y+k*(b+e)))
    return out


def band(m, ring, z, top, out, tint):
    """One continuous moulding with a canted underside."""
    if not m.detail and out < .3:
        return
    outer = offset(ring, out)
    m.sides(ring, z-out*.7, outer, z, tint)
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, tint, [ring])


def occupied(i, floor, seed):
    return (i*37+floor*61+seed*29+(i*i*7+floor*i*13) % 41) % 100 < 19


def openings(w, n, rows, seed, margin=0, hoods=False, out=.08):
    """The same rooms light up at either scale."""
    step = (w.length-2*margin)/n
    if not w.model.detail:
        # Unlit panes share one soft vertical strip in each bay and storey group.
        for group in ([r for r in rows if r[0] < BASE], [r for r in rows if r[0] > BASE]):
            if group:
                z, end = group[0][0], sum(group[-1])
                for i in range(n):
                    w.panel(margin+step*(i+.5), z, 2.1, end-z, "716f6c", out)
    for j, (z, h) in enumerate(rows):
        for i in range(n):
            s = margin+step*(i+.5)
            on = occupied(i, j, seed)
            if on or w.model.detail:
                w.panel(s, z, 2.1, h, lamp if on else dark[(i*3+j+seed) % 4],
                        out if w.model.detail else out+.06)
            if hoods and w.model.detail and z == UPPER[0][0]:
                w.panel(s, z+h+.12, 2.9, .3, trim, .14)
                w.model.tri(w.pt(s-1.6, z+h+.42, .16), w.pt(s+1.6, z+h+.42, .16),
                            w.pt(s, z+h+1.18, .16), trim)


def courses(w):
    if w.model.detail:
        for z in (1.45, 5.55, 9.75):
            w.panel(w.length/2, z, w.length, .2, shade, .04)


def court(m, x0, y0, x1, y1, seed, top=EAVE, sides=(0, 1, 2, 3)):
    ring = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    for i, w in enumerate(m.walls(ring)):
        if i not in sides:
            continue
        m.quad(w.pt(0, -4), w.pt(w.length, -4), w.pt(w.length, top), w.pt(0, top), stone)
        n = round(w.length/5.05)
        step = w.length/n
        for j in range(7):
            z = 3.6+3.97*j
            if z+2.2 > top:
                continue
            if not m.detail:
                w.panel(w.length/2, z, w.length-2.4, 2.1, "898780", .06)
            for k in range(n):
                on = occupied(k, j, seed+i)
                if on or m.detail:
                    w.panel(step*(k+.5), z, 2.05, 2.1,
                            lamp if on else dark[(k+j*3+i) % 4], .1)
    return ring


def colonnade(m, a, b, out, bays, margin, seed, columns, gable=False):
    """Rusticated base, open Doric order and entablature on a projecting bay."""
    w = m.wall(a, b)
    n = w.length
    ring = [w.xy(0, out), w.xy(n, out), w.xy(n, -.2), w.xy(0, -.2)]
    m.prism(ring, -4, ORDER, rustic, trim)
    band(m, ring, BASE, BASE+.55, .22, trim)
    front = m.wall(w.xy(0, out), w.xy(n, out))
    courses(front)
    openings(w, bays, UPPER, seed, margin)
    step = (n-2*margin)/bays
    for s in columns:
        x, y = w.xy(margin+step*s, out-1.15)
        if m.detail:
            pillar(m, x, y, ORDER, FRIEZE-ORDER, .93, stone, trim)
        else:
            m.column(x, y, ORDER, .95, FRIEZE-ORDER, stone, 4, .82, cap=False)
    for s in (.7, n-.7):
        w.box(s, ORDER, 1.4, out, FRIEZE-ORDER, stone, out/2)
    top = CORNICE+.55 if gable else PARAPET
    m.prism(ring, FRIEZE, top, stone, ledge, bottom=True)
    band(m, ring, CORNICE-.25, CORNICE+.5, .75, trim)
    if gable:
        z, rise, back = CORNICE+.55, 3.35, -2.4
        for f, g in ((0, n/2), (n/2, n)):
            u, v = (z, z+rise) if f == 0 else (z+rise, z)
            e, k = (-.75, 0) if f == 0 else (0, .75)
            m.quad(w.pt(f+e, u, out+.75), w.pt(g+k, v, out+.75),
                   w.pt(g+k, v, back), w.pt(f+e, u, back), ledge)
        m.tri(front.pt(0, z, .05), front.pt(n, z, .05), front.pt(n/2, z+rise-.2, .05), stone)
        if m.detail:
            m.rail([front.pt(-.6, z+.1, .5), front.pt(n/2, z+rise-.05, .5),
                    front.pt(n+.6, z+.1, .5)], .32, trim, 4)
    return front


def tiled(m):
    """One mitred outer slope follows both courts and the long west range."""
    axis = (-43.5-23.7)/2
    path = [(axis, 90.7), (54.1, 90.7), (54.1, 157.4), (-41.5, 157.4),
            (-41.5, -157.4), (54.1, -157.4), (54.1, -90.7), (axis, -90.7)]
    strip(m, path)
    for s in (-1, 1):
        link = [(42.8, s*56.5), (42.8, s*98)]
        strip(m, link if s > 0 else link[::-1])
    # The inner tile slope continues to the courts through the middle.
    u, v, z = axis+INNER, axis+HALF, RIDGE-(RIDGE-EAVE)*INNER/HALF
    m.quad((u, -58.6, z), (v, -58.6, EAVE), (v, 58.6, EAVE), (u, 58.6, z), tiles)
    m.tri((u, -58.6, EAVE), (v, -58.6, EAVE), (u, -58.6, z), stone)
    m.tri((v, 58.6, EAVE), (u, 58.6, EAVE), (u, 58.6, z), stone)
    # Cross wings are centred between their two surveyed courts.
    for y in ((42+58.6)/2, (8.2-10.9)/2):
        z, h = EAVE+.05, 4.2
        m.quad((-32, y-8, z), (28, y-8, z), (28, y, z+h), (-32, y, z+h), tiles)
        m.quad((28, y+8, z), (-32, y+8, z), (-32, y, z+h), (28, y, z+h), tiles)


def strip(m, path):
    """Ridge on the centreline of a surveyed range, with a short inner slope."""
    ridge, inner = offset(path, -HALF, False), offset(path, -HALF-INNER, False)
    for i in range(len(path)-1):
        a, b, c, d, e, f = path[i], path[i+1], ridge[i], ridge[i+1], inner[i], inner[i+1]
        low = RIDGE-(RIDGE-EAVE)*INNER/HALF
        m.quad((*a, EAVE), (*b, EAVE), (*d, RIDGE), (*c, RIDGE), tiles)
        m.quad((*c, RIDGE), (*d, RIDGE), (*f, low), (*e, low), tiles)
        m.quad((*e, low), (*f, low), (*f, EAVE), (*e, EAVE), stone)


def rooftop(m):
    # Flat attic behind the 14th Street order.
    m.prism(rectangle(35.8, 0, 17.2, 115), EAVE, 36.4, stone, gravel)
    band(m, rectangle(35.8, 0, 17.2, 115), 36.1, 36.65, .3, trim)
    m.box(35.8, 0, 36.4, 4, 12, 1.1, plant, top=glass("8fa9b0"))
    for x, y, w, d, h in ((32, -50.5, 7, 5, 2.2), (32, 50.3, 5, 4, 1.7),
                         (39, -20, 2.4, 2.4, 1.3), (39, -28, 2.4, 2.4, 1.3)):
        m.box(x, y, 36.4, w, d, h, plant)
    # Plain stair and lift heads on the court corners and wing axes.
    for x, y, w, d in ((-26.7, 144.5, 6, 5), (39.5, 144.5, 6, 5), (6.2, 104.5, 14.8, 5),
                       (-26.7, -143.9, 6, 5), (39.6, -143.9, 6, 5), (6.2, -104.2, 14.8, 5),
                       (-28.7, -1.35, 10, 14)):
        # The west head stands clear of the ridges that meet beneath it.
        m.box(x, y, EAVE, w, d, 5.2 if y == -1.35 else 3.95, plant, top="d3d5d2", bottom=False)
    # Three banks of cooling fans on the wing south of the centre.
    m.box(1.9, -50.5, EAVE, 40, 8.5, 3.3, plant, top="8e9493")
    for i in range(3):
        for j in range(3):
            x = 1.9+13*(i-1)+4*(j-1)
            if not m.detail:
                m.cap(rectangle(x, -50.5, 2.9, 2.9), EAVE+3.5, "4d5557")
            else:
                m.column(x, -50.5, EAVE+3.3, 1.65, .42, "dadedb", 12, cap="4d5557")
                m.box(x, -50.5, EAVE+3.75, 2.9, .3, .05, "c9cecc", .6)
                m.box(x, -50.5, EAVE+3.76, .3, 2.9, .05, "c9cecc", .6)
    for y in (-33, 33):
        m.beam((35.8, y, 36.4), (35.8, y, 40.2), .12, metal("9aa19f"), 4)
    flag(m, 43.07, 0, 36.4, 8.92)


def build(m):
    walls = [(-43.5, -159.4), (55.9, -159.4), (55.9, -89.5), (44.4, -89.5), (44.4, -59.5),
             (46, -59.5), (46, 59.5), (44.4, 59.5), (44.4, 89.5), (55.9, 89.5),
             (55.9, 159.4), (-43.5, 159.4)]
    attic = [(-41.2, -157.2), (53.9, -157.2), (53.9, -91), (42.5, -91), (42.5, -57),
             (44.4, -57), (44.4, 57), (42.5, 57), (42.5, 91), (53.9, 91), (53.9, 157.2), (-41.2, 157.2)]
    m.sides(walls, -4, walls, BASE, rustic)
    m.sides(walls, BASE, walls, PARAPET, stone)
    band(m, walls, BASE, BASE+.55, .22, trim)
    band(m, walls, CORNICE-.25, CORNICE+.5, .75, trim)
    inside = offset(walls, -.6)
    m.cap(walls, PARAPET, trim, [inside])
    m.sides(inside, PARAPET, inside, DECK, stone)
    m.cap(inside, DECK, ledge, [attic])
    m.sides(attic, DECK, attic, EAVE, stone)

    holes = [court(m, *box, 11*i, sides=sides) for i, (box, sides) in enumerate([
        ((-23.7, 107.5, 36.5, 142), (0, 1, 2, 3)), ((-23.7, 58.6, 27.1, 91), (0, 1, 2, 3)),
        ((-23.7, 8.2, 27.2, 42), (0, 1, 2, 3)), ((-23.3, -42.3, 27.1, -10.9), (0, 1, 2, 3)),
        ((-23.7, -90.9, 27.1, -58.7), (0, 1, 2, 3)), ((-23.4, -141.4, 36.6, -106.7), (0, 1, 2, 3))])]
    m.cap(attic, EAVE, terrace, holes)
    # A lower planted link divides the southern court.
    link = rectangle(6.2, -124.05, 14.8, 34.7)
    m.prism(link, -4, 29.28, stone, "8b9068")
    m.box(6.2, -124.05, 29.28, 1.8, 34, .12, "cfc8b8", bottom=False)
    for i in (1, 3):
        w = m.walls(link)[i]
        if m.detail:
            openings(w, 7, [(3.6+3.97*j, 2.1) for j in range(6)], 70+i)
            continue
        for j in range(6):
            w.panel(w.length/2, 3.6+3.97*j, w.length-2.4, 2.1, "898780", .06)
            for k in range(7):
                if occupied(k, j, 70+i):
                    w.panel(w.length*(k+.5)/7, 3.6+3.97*j, 2.1, 2.1, lamp, .1)

    # Outer bays. East: 13 + 6 + 25 + 6 + 13, the documented sixty-three.
    face = m.walls(walls)
    every = LOWER+UPPER
    for i, n in ((1, 13), (9, 13), (3, 6), (7, 6)):
        w = face[i]
        courses(w)
        openings(w, n, UPPER if n == 6 else every, i, .8, True)
    for i in (2, 8):
        openings(face[i], 2, every, i, 1, True)
    arcs = 8 if m.detail else 5
    for i in (3, 7):
        w = face[i]
        for j in (-1, 0, 1):
            s = w.length/2+j*8.8
            w.arch(s, 0, 6.3, 7.3, trim, .14, arcs)
            w.arch(s, 0, 4.7, 6.4, "433f39", .24, arcs)
    for (a, b), n, seed in (
            (((-43.5, 159.4), (-43.5, 108.4)), 10, 21), (((-43.5, 89.8), (-43.5, 59.6)), 6, 22),
            (((-43.5, 41.1), (-43.5, -41.1)), 16, 23), (((-43.5, -59.6), (-43.5, -89.8)), 6, 24),
            (((-43.5, -108.4), (-43.5, -159.4)), 10, 25),
            (((-43.5, -159.4), (-26.8, -159.4)), 3, 26), (((39.6, -159.4), (55.9, -159.4)), 3, 27),
            (((55.9, 159.4), (39.6, 159.4)), 3, 28), (((-26.8, 159.4), (-43.5, 159.4)), 3, 29)):
        w = m.wall(a, b)
        courses(w)
        openings(w, n, every, seed, .5, True)
    if m.detail:
        ring = m.walls(attic)
        for i, n in ((0, 19), (1, 13), (9, 13), (10, 19), (11, 62)):
            openings(ring[i], n, [(30.35, 1.35)], 40+i, 1)
        # Balustrade openings in the parapet, away from the porticoes.
        for i, n in ((1, 13), (9, 13), (3, 6), (7, 6)):
            face[i].row(n, 28.15, .8, 3.2, shade, .8, .05)

    # Four pedimented, three-bay porticoes on 15th Street.
    for i, y in enumerate((99.1, 50.35, -50.35, -99.1)):
        front = colonnade(m, (-43.5, y+9.25), (-43.5, y-9.25), 3.9, 3, 1.9, 30+i,
                          range(4), True)
        openings(front, 3, LOWER, 34+i, 1.9)
    # Constitution and Pennsylvania avenue ends.
    for i, (a, b) in enumerate((((-26.8, -159.4), (39.6, -159.4)),
                               ((39.6, 159.4), (-26.8, 159.4)))):
        front = colonnade(m, a, b, 2.6, 13, 3.3, 50+i, range(14))
        openings(front, 13, LOWER, 52+i, 3.3)
    # Twenty-four columns and three pedimented doors on 14th Street.
    east = colonnade(m, (46, -59.5), (46, 59.5), 3.6, 25, 0, 60, range(1, 25))
    openings(east, 25, LOWER[1:], 61)
    openings(m.wall(east.xy(0), east.xy(47.6)), 10, LOWER[:1], 62)
    openings(m.wall(east.xy(71.4), east.xy(119)), 10, LOWER[:1], 63)
    c = east.length/2
    for k in (-1, 0, 1):
        s = c+k*6.6
        east.arch(s, .75, 4.3, 5.35, trim, .2, arcs)
        east.arch(s, .75, 2.9, 4.6, lamp, .3, arcs)
        m.tri(east.pt(s-2.6, 6.2, .34), east.pt(s+2.6, 6.2, .34), east.pt(s, 7.5, .34), trim)
    steps(east, c, .75, 20, 2.4, .75, stone, count=5, base=-2)
    for k in (-1.5, 1.5):
        m.light(*east.xy(c+k*6.6, 1), 3.2, 9, "ffcb7d")

    # Small entrance canopy recorded at the southern central portico.
    m.box(-51.6, -50.25, 3.5, 8.4, 6.2, .45, "d9dad5")
    for y in (-52.8, -47.7) if m.detail else ():
        m.box(-55.3, y, -2, .3, .3, 5.5, "8a8f8d")
    tiled(m)
    rooftop(m)
