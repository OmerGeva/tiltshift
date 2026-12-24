"""33 Clementina Street and 530-534 Folsom Street, one through-block building.

Local metres. +X runs northeast along Folsom, +Y northwest to Clementina.
Z is lidar NAVD88 height less 13.5 m, the map's ground height at the centre.
Folsom is about 1 m above that and Clementina 1.5 m below. See source.json.
"""
from art import glass, lit, standing_seam, window

PLACE = dict(name="33 Clementina Street", at=[-122.3956614, 37.7868211],
             angle=44.85, group="building", order=96,
             view=[0, 0, 8.5, 18.55, 55, 12], detail=60,
             replace=[[[-12.7, -22.7], [12.4, -22.7], [12.4, 24.3], [-12.7, 24.3]]])

YELLOW, CORAL, RED = "dcc37b", "c97f73", "a65c54"
MAUVE, CREAM, STUCCO = "b18f90", "ddd5c2", "c3c7c3"
TERRACOTTA, TAN, WOOD = "a4644e", "ab9a7c", "7e4231"
WHITE = "dfe1dc"
SEAM = standing_seam("c9bfae")
FLAT = "ded9cd"
GREY = "858b8d"
DARK = glass("3a4a54")
BELOW = -4

# Curved roofs, sampled across the building from the lidar returns.
SOUTH = [(-6.3, 21.85), (-3, 21.7), (0, 21.5), (3, 21.2), (6, 20.78), (9.6, 20.3), (12.45, 20.45)]
NORTH = [(-2.9, 19.3), (.5, 19.3), (3.5, 19.18), (6.5, 18.8), (9.6, 18.32), (12.45, 18.45)]


def height(arc, flat, x):
    if x <= arc[0][0]:
        return flat
    for (a, p), (b, q) in zip(arc, arc[1:]):
        if x <= b:
            return p+(q-p)*(x-a)/(b-a)
    return arc[-1][1]


def skin(m, a, b, z, tint, arc, flat):
    """A wall up to the curve. Split only where the roof slope changes."""
    lo, hi = sorted((a[0], b[0]))
    cuts = sorted({lo, hi, *(x for x, _ in arc if lo < x < hi)})
    if a[0] > b[0]:
        cuts.reverse()
    if len(cuts) == 1:
        top = height(arc, flat, lo)
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        return
    for p, q in zip(cuts, cuts[1:]):
        # Sample just inside the span, so the step at the arc stays vertical.
        e = 1e-6 if q > p else -1e-6
        y = a[1]
        m.quad((p, y, z), (q, y, z), (q, y, height(arc, flat, q-e)),
               (p, y, height(arc, flat, p+e)), tint)


def wing(m, x0, x1, y0, y1, notches, terrace, arc, flat, tint):
    """The upper storeys. Terraces notch the northeast edge at 9.6 m."""
    inner = 9.6
    path = [(x0, y0)]
    y = y0
    solid = []
    for lo, hi in notches:
        if lo > y:
            path += [(x1, y), (x1, lo)]
            solid.append((y, lo))
        path += [(inner, lo), (inner, hi)]
        m.quad((inner, lo, terrace), (x1, lo, terrace), (x1, hi, terrace), (inner, hi, terrace), FLAT)
        y = hi
    if y < y1:
        path += [(x1, y), (x1, y1)]
        solid.append((y, y1))
    path.append((x0, y1))
    for a, b in zip(path, path[1:]+path[:1]):
        if a != b:
            skin(m, a, b, terrace, tint(a, b), arc, flat)
    for (a, p), (b, q) in zip(arc, arc[1:]):
        for lo, hi in ([(y0, y1)] if a < inner else solid):
            m.quad((a, lo, p), (b, lo, q), (b, hi, q), (a, hi, p), SEAM)
    # Shallow fascia under the overhanging northeast eaves.
    for lo, hi in solid:
        w = m.wall((12.45, lo), (12.45, hi))
        w.panel(w.length/2, arc[-1][1]-.28, w.length, .28, WHITE, 0)
        if m.detail:
            z = arc[-1][1]-.28
            m.quad((x1, hi, z), (12.45, hi, z), (12.45, lo, z), (x1, lo, z), WHITE)


def occupied(face, floor, bay):
    return (face*37+floor*floor*11+bay*23+face*bay*5+floor*7) % 9 in (0, 4)


def pane(m, w, face, floor, bay, s, z, wide, high, cols=2, rows=3, out=.06):
    """One window. The same rooms light up at both scales."""
    paint = window("536772") if occupied(face, floor, bay) else DARK
    if not m.detail:
        w.panel(s, z, wide, high, paint, out)
        return
    w.panel(s, z, wide, high, WHITE, out)
    bar = .09
    cw, ch = (wide-bar)/cols, (high-bar)/rows
    for i in range(cols):
        for j in range(rows):
            w.panel(s-wide/2+bar/2+cw*(i+.5), z+bar+ch*j, cw-bar, ch-bar, paint, out+.035)


def south(m):
    x0, x1, y0, y1 = -12.3, 12, -22.4, 2.4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, BELOW, ring, 4.8, RED)
    m.sides(ring, 4.8, ring, 11.4, CORAL)
    m.sides(ring, 11.4, ring, 14.7, YELLOW)
    wing(m, x0, x1, y0, y1, [(-22.4, -21.2), (-12, -8.6), (.2, 2.4)], 14.7,
         SOUTH, 20.72, lambda a, b: YELLOW)

    # West roof strip sits behind a parapet, below the edge of the curve.
    m.quad((x0, y0, 20.72), (-6.3, y0, 20.72), (-6.3, y1, 20.72), (x0, y1, 20.72), FLAT)
    m.quad((-6.3, y1, 20.72), (-6.3, y0, 20.72), (-6.3, y0, 21.85), (-6.3, y1, 21.85), YELLOW)
    m.box(x0+.16, (y0+y1)/2, 20.72, .32, y1-y0, 1.13, YELLOW, top=WHITE, bottom=False)
    for y in (y0+.16, y1-.16):
        m.box(-9.14, y, 20.72, 5.68, .32, 1.13, YELLOW, top=WHITE, bottom=False)

    # Lift and stair house, with the pale panel and orange door.
    m.box(-4.5, -18.65, 20.72, 3.6, 6.7, 3.0, YELLOW, top=SEAM, bottom=False)
    side = m.wall((-2.7, -22), (-2.7, -15.3))
    side.panel(2.7, 21.75, 4.4, 1.75, CREAM)
    side.panel(5.7, 21.75, 1.25, 1.75, "c9683a")
    # Mechanical plant on the west strip.
    m.box(-7.9, -5.7, 20.72, 1.9, 3.9, 3.25, GREY, bottom=False)
    m.box(-7.9, -10, 20.72, 1.9, 3.0, 2.6, "9c8b80", bottom=False)
    if m.detail:
        for y in (-6.7, -4.7):
            m.column(-7.9, y, 23.97, .68, .22, "50585b", 10)
        m.box(-2.2, -13.2, 21.5, .8, .8, 1.1, GREY, bottom=False)
        m.box(-1.6, -8.9, 21.45, .7, .7, .85, GREY, bottom=False)

    # Folsom front. The spacing is an estimate based on the visible faces.
    w = m.wall((x0, y0), (x1, y0))
    for i in range(6):
        s = 2.35+i*3.92
        if i == 4:
            w.panel(s, 1.05, 2.2, 3, lit("bd9566"), .06)
            if m.detail:
                for q in (-.72, 0, .72):
                    w.panel(s+q, 1.1, .62, 2.55, glass("52636b"), .1)
        else:
            pane(m, w, 1, 0, i, s, 1.55, 3.1, 2.55, 3, 2)
        for floor, z in enumerate((5.8, 9.0, 12.5, 16.35), 1):
            if floor == 4 and i == 5:
                continue
            pane(m, w, 1, floor, i, s, z, 2.5 if i % 2 else 1.75, 2.1 if floor < 3 else 2.5, 3 if i % 2 else 2)
    w.box(w.length/2, 4.62, w.length, .5, .34, WHITE, .2)
    w.box(w.length/2, 11.28, w.length, .22, .22, YELLOW, .1)
    if m.detail:
        w.box(18, 4.1, 2.7, 1.3, .16, GREY, .65)

    # Small square openings over the open lot.
    w = m.wall((x0, y1), (x0, y0))
    for floor, z in enumerate((9.2, 13.1, 17.0), 2):
        for i in range(5):
            pane(m, w, 2, floor, i, 3.1+i*4.65, z, 1.25, 1.4, 2, 2)

    # Northeast bays, exposed above the lower neighbour.
    w = m.wall((x1, y0), (x1, y1))
    for i, s in enumerate((2.2, 9.1, 15.1, 21.3)):
        for floor, z in enumerate((9.0, 12.2, 16.3), 2):
            pane(m, w, 3, floor, i, s, z, 1.7, 2.35)
    w.panel(12.1, 11.7, 2.9, 2.6, DARK, .06)
    back = m.wall((9.6, -12), (9.6, -8.6))
    pane(m, back, 4, 4, 0, 1.7, 15.5, 2.9, 3.9, 4, 4)
    pane(m, m.wall((9.6, .2), (9.6, 2.4)), 4, 4, 1, 1.1, 15.6, 1.75, 3.2)
    if m.detail:
        for lo, hi in ((-12, -8.6), (.2, 2.4)):
            for z in (15.15, 15.65):
                m.beam((11.92, lo, z), (11.92, hi, z), .035, GREY, 4)

    # Court face, seen past the open stair.
    w = m.wall((x1, y1), (x0, y1))
    for i, s in enumerate((3.8, 7.5, 10.9, 20.7, 22.9)):
        for floor, z in enumerate((5.6, 9.0, 12.6, 16.5), 1):
            pane(m, w, 5, floor, i, s, z, 1.2, 2.3)


def north(m):
    x0, x1, y0, y1 = -12.7, 12, 10, 24.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, BELOW, ring, 3.0, TAN)

    def tint(a, b):
        if a[1] == b[1]:
            return STUCCO if a[1] > y0 else CREAM
        if a[0] < 0:
            return MAUVE
        return CREAM if max(a[1], b[1]) < 13 else MAUVE

    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*a, 3), (*b, 3), (*b, 13), (*a, 13), tint(a, b))
    wing(m, x0, x1, y0, y1, [(10, 12.5), (22, 24.2)], 13, NORTH, 18.2, tint)
    m.quad((x0, y0, 18.2), (-2.9, y0, 18.2), (-2.9, y1, 18.2), (x0, y1, 18.2), "d6cdbd")
    m.quad((-2.9, y1, 18.2), (-2.9, y0, 18.2), (-2.9, y0, 19.3), (-2.9, y1, 19.3), MAUVE)
    m.box(x0+.15, (y0+y1)/2, 18.2, .3, y1-y0, .7, MAUVE, top=WHITE, bottom=False)
    for y, c in ((y0+.15, CREAM), (y1-.15, STUCCO)):
        m.box(-7.65, y, 18.2, 9.5, .3, .7, c, top=WHITE, bottom=False)
    # The lift house reads as a grey cross strip from above.
    m.box(-1.2, 19.55, 18.2, 3.4, 9.1, 4.05, "8d8580", top="a8a49c", bottom=False)
    if m.detail:
        m.box(-1.2, 17.4, 22.25, 1.2, 1.2, .75, GREY, bottom=False)

    # Clementina front. S runs from the northeast end to the southwest end.
    w = m.wall((x1, y1), (x0, y1))
    w.panel(12.55, 3, 2.6, 16.1, "8f6f6b", .05)
    w.panel(19.75, 3, 2.1, 15.1, TERRACOTTA, .05)
    for i, (s, wide) in enumerate(((6.4, 3.2), (16.9, 3.6), (22.75, 3.5))):
        w.box(s, 3.05, wide, .9, 14.3, WHITE, .45)
        for floor in range(4):
            z = 3.95+floor*3.5
            pane(m, w, 6, floor, i, s, z, wide-.35, 2.4, 3, 3, .95)
            if m.detail:
                for end in (-1, 1):
                    q = s+end*(wide/2+.03)
                    a, b = w.xy(q, .82), w.xy(q, .12)
                    side = m.wall(a, b) if end > 0 else m.wall(b, a)
                    side.panel(.35, z, .55, 2.4, DARK, 0)
    for floor in range(4):
        pane(m, w, 6, floor, 4, 12.55, 4.3+floor*3.5, .95, 1.6, 1, 2, .1)
    for s, wide in ((6.85, 6.1), (13.95, 1.5), (21.55, 6.1)):
        w.panel(s, -1.7, wide, 4.6, WOOD, .06)
        if m.detail:
            for k in range(7):
                w.panel(s, -1.05+k*.55, wide, .045, "5c3026", .09)
    if m.detail:
        w.panel(6.85, -1.5, 3.2, 3.0, WHITE, .12)
        for i in range(3):
            for j in range(5):
                w.panel(5.82+i*1.03, -1.4+j*.58, .9, .48, "a9a89d", .15)
    else:
        w.panel(6.85, -1.5, 3.2, 3.0, "b9b9b0", .12)
    w.panel(16.35, -1.5, 2.8, 3.9, lit("bd9566"), .12)
    if m.detail:
        for i in range(3):
            for j in range(4):
                w.panel(15.45+i*.9, -1.4+j*.94, .8, .84, glass("566a72"), .16)
        w.box(16.35, 2.6, 3.2, 1.2, .14, GREY, .6)

    # Party and court sides.
    w = m.wall((x0, y1), (x0, y0))
    for floor, z in enumerate((4.8, 8.4, 12.0, 15.5)):
        for i, s in enumerate((3.4, 10.6)):
            pane(m, w, 7, floor, i, s, z, 1.15, 1.3, 2, 2)
    w = m.wall((x1, y0), (x1, y1))
    for floor, z in enumerate((9.6, 14.7)):
        for i, s in enumerate((4.5, 9.8)):
            pane(m, w, 8, floor, i, s, z, 1.3, 1.6, 2, 2)
    pane(m, m.wall((9.6, 10), (9.6, 12.5)), 8, 2, 3, 1.25, 13.8, 1.9, 3.2)
    pane(m, m.wall((9.6, 22), (9.6, 24.2)), 8, 2, 4, 1.1, 13.8, 1.7, 3.2)
    w = m.wall((x0, y0), (x1, y0))
    for i, s in enumerate((3, 14.3, 17.3, 20.3)):
        for floor, z in enumerate((3.9, 7.4, 10.4, 14.3)):
            pane(m, w, 9, floor, i, s, z, 1.8, 2.2)


def court(m):
    """Raised courts either side of a roofed, open stair."""
    m.quad((-12.5, 2.4, 1.7), (12.2, 2.4, 1.7), (12.2, 10, 1.7), (-12.5, 10, 1.7), "a6a097")
    for x in (-12.35, 12.05):
        m.box(x, 6.2, BELOW, .3, 7.6, 7.1, RED if x < 0 else CREAM, bottom=False)
    m.box(-3.9, 6.2, 1.7, 3.6, 7.6, 17.1, glass("4a5154"), top=False, bottom=False)
    for z in (4.9, 8.4, 12, 15.6):
        m.box(-3.9, 6.2, z, 5.2, 7.6, .28, GREY)
    m.quad((-7, 2.4, 19.65), (-.9, 2.4, 19.2), (-.9, 10, 19.2), (-7, 10, 19.65), SEAM)
    m.quad((-7, 10, 19.4), (-.9, 10, 18.95), (-.9, 2.4, 18.95), (-7, 2.4, 19.4), GREY)
    for x, z in ((-7, 19.4), (-.9, 18.95)):
        a, b = ((x, 10), (x, 2.4)) if x < -2 else ((x, 2.4), (x, 10))
        m.quad((*a, z), (*b, z), (*b, z+.25), (*a, z+.25), WHITE)
    if m.detail:
        for x in (-6.4, -1.4):
            for y in (2.8, 6.2, 9.6):
                m.box(x, y, 1.7, .18, .18, 17.4, GREY, top=False, bottom=False)
            for z in (5.9, 9.4, 13, 16.6):
                m.beam((x, 2.5, z), (x, 9.9, z), .04, GREY, 4)
        for x, y, h in ((.7, 5.2, 3.6), (1.3, 7.2, 3.2)):
            m.box(x, y, 1.7, 1.1, 1.1, .55, WOOD, bottom=False)
            m.tree(x, y, 2.2, h)


def build(m):
    south(m)
    north(m)
    court(m)
