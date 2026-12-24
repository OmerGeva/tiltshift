"""McKeldin Library: a brick Georgian block above McKeldin Mall, with a
ten-column portico, a slate skirt roof and a sunken rooftop plant yard.

Local axes follow the building. +X faces the mall. Heights are above the
entrance grade. Roof levels and edges come from USGS lidar returns.
"""
from math import cos, sin, tau, hypot
from art import (ashlar, brick, shingle, glass, warm, rectangle,
                 along, edges)

PLACE = dict(
    name="McKeldin Library",
    at=[-76.94510388, 38.98596411],
    angle=.75,
    group="landmark",
    detail=70,
    replace=[],
    view=[10, 0, 9, 18.35, 57, -58],
)

BRICK = brick("8d4638")
STONE = ashlar("d3c9b4")
LEDGE = "ddd5c3"
WHITE = "f1eee4"
SHADE = "cfccc1"
SLATE = shingle("7b838b")
DARK = glass("44545f")
BLIND = "b9bfbb"
ROOMS = [warm("e8c795"), warm("dcb780")]
IRON = "30383b"
PLANT = "aeb5b5"

# Measured levels.
BELT = 14.8
EAVE = 18.95
FLAT = 22.95
WELL = 20.3
PENT = 24.88
RIDGE = 18.75
# Storey levels judged from public photographs.
BASE = 4.1
FRIEZE = 12.75
ROWS = [(1.15, 1.35, 1.75), (4.95, 1.5, 2.9), (9.35, 1.5, 2.75), (15.35, 1.4, 2.05)]

# Eave line, counterclockwise from the south-west corner of the front block.
PLAN = [(-4.5, -37.8), (32.2, -37.8), (32.2, -28), (31.2, -28), (31.2, -8),
        (32.2, -8), (32.2, 8), (31.2, 8), (31.2, 26.5), (32.2, 26.5),
        (32.2, 37.3), (-4.5, 37.3), (-4.5, 28), (-35, 28), (-35, 25),
        (-38.2, 25), (-38.2, 21.5), (-39, 21.5), (-39, 2.5), (-38.2, 2.5),
        (-38.2, -5), (-39, -5), (-39, -22), (-38.2, -22), (-38.2, -26.4),
        (-35, -26.4), (-35, -28.6), (-4.5, -28.6)]
# Windows on each side of PLAN. None marks a side with its own treatment.
BAYS = [9, None, 0, 5, 0, None, 0, 5, 0, None, 9, 2, 8, 0, 0, 1, 0, 5, 0, 2,
        0, 5, 0, 1, 0, 0, 8, 2]


def offset(ring, d):
    """Move every side of a right-angled counterclockwise plan outwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        px = py = 0
        for (u, v), (p, q) in ((a, (x, y)), ((x, y), b)):
            n = hypot(p-u, q-v)
            px += (q-v)/n*d
            py -= (p-u)/n*d
        out.append((x+px, y+py))
    return out


def band(m, out, z, top, paint, inner=-1.2):
    ring = offset(PLAN, out)
    m.sides(ring, z, ring, top, paint)
    m.cap(ring, top, paint, holes=[offset(PLAN, inner)])


def opening(w, s, z, width, h, key):
    """A white sash. The same rooms are occupied at both levels of detail."""
    i, j, k = key
    n = (i*37 + j*101 + k*59 + i*j*k*13 + k*k*7) % 23
    pane = ROOMS[n % 2] if n < 5 else BLIND if n in (9, 14) and j else DARK
    w.panel(s, z-.12, width+.3, h+.26, WHITE, .05)
    w.panel(s, z, width, h, pane, .1)
    if w.model.detail:
        for t in (-1/6, 1/6):
            w.panel(s+t*width, z, .05, h, WHITE, .14)
        rows = 5 if h > 2.4 else 4
        for r in range(1, rows):
            w.panel(s, z+h*r/rows-.025, width, .09 if r == rows//2 else .05, WHITE, .145)
        w.box(s, z-.2, width+.42, .22, .13, LEDGE, .1)


def column(m, x, y, z, top, r):
    """Smooth shaft with an attic base and a simplified leafy capital."""
    h = top-z
    if not m.detail:
        m.box(x, y, z, 2.5*r, 2.5*r, .22, WHITE, bottom=False)
        m.column(x, y, z+.2, r, h-1.2, WHITE, 7, r*.86, cap=False)
        m.column(x, y, top-1, r*.86, 1, WHITE, 7, r*1.35, cap=False)
        return
    m.box(x, y, z, 2.6*r, 2.6*r, .16, WHITE, bottom=False)
    m.lathe(x, y, [(r*1.26, z+.16), (r*1.28, z+.3), (r*1.08, z+.36),
                   (r*1.14, z+.48), (r, z+.56), (r*.98, z+h*.4),
                   (r*.84, top-1.12), (r*.94, top-1.08), (r*.94, top-1.0),
                   (r*.84, top-.98), (r*1.0, top-.3)], WHITE, 12)
    for tier, count, rise, reach in ((top-.98, 8, .42, 1.12), (top-.66, 8, .46, 1.32)):
        for i in range(count):
            a = tau*(i+(.5 if tier > top-.8 else 0))/count
            c, s = cos(a), sin(a)
            u, v = -s*.15, c*.15
            p, q = r*.88, r*reach
            m.quad((x+c*p+u*-1, y+s*p-v, tier), (x+c*p+u, y+s*p+v, tier),
                   (x+c*q+u, y+s*q+v, tier+rise), (x+c*q-u, y+s*q-v, tier+rise), WHITE)
            m.tri((x+c*q-u, y+s*q-v, tier+rise), (x+c*q+u, y+s*q+v, tier+rise),
                  (x+c*(q+.06), y+s*(q+.06), tier+rise-.16), SHADE)
    m.box(x, y, top-.17, 2.55*r, 2.55*r, .17, WHITE)


def dentils(w, z, out, start=0, end=None, step=.55):
    if not w.model.detail:
        return
    end = w.length if end is None else end
    n = max(1, round((end-start)/step))
    w.panel((start+end)/2, z, end-start, .24, SHADE, out)
    for i in range(n):
        w.panel(start+(end-start)*(i+.5)/n, z, (end-start)/n*.55, .24, WHITE, out+.09)


def arcade(m, w, centres, r, spring, top, depth):
    """A stone wall pierced by real round-headed openings."""
    n = 10 if m.detail else 5
    cuts = [0]
    for s in centres:
        cuts += [s-r, s+r]
    cuts.append(w.length)
    for a, b in zip(cuts[::2], cuts[1::2]):
        w.panel((a+b)/2, -1.5, b-a, top+1.5, STONE, 0)
    for s in centres:
        arc = [(s-r*cos(tau*i/n/2), spring+r*sin(tau*i/n/2)) for i in range(n+1)]
        for (a, p), (b, q) in zip(arc, arc[1:]):
            m.quad(w.pt(a, p), w.pt(b, q), w.pt(b, top), w.pt(a, top), STONE)
            m.quad(w.pt(a, p, -depth), w.pt(b, q, -depth), w.pt(b, q), w.pt(a, p), LEDGE)
        for side in (-1, 1):
            e = [w.pt(s+side*r, -.3), w.pt(s+side*r, -.3, -depth),
                 w.pt(s+side*r, spring, -depth), w.pt(s+side*r, spring)]
            m.quad(*(e if side < 0 else e[::-1]), LEDGE)
        m.quad(w.pt(s-r, .15, 0), w.pt(s+r, .15, 0), w.pt(s+r, .15, -depth),
               w.pt(s-r, .15, -depth), LEDGE)
        w.panel(s, -.3, 2*r, spring+.3, DARK, -depth)
        w.arch(s, spring-.2, 2*r, r+.2, ROOMS[0], -depth+.03, n)
        if m.detail:
            w.panel(s, .15, .1, spring-.15, IRON, -depth+.05)
            w.panel(s, spring-.1, 2*r, .16, IRON, -depth+.06)
            for i in range(-2, 3):  # radiating voussoir joints
                a = i*.42
                p, q = r+.05, r+.72
                m.quad(w.pt(s+p*sin(a)-.025, spring+p*cos(a), .03),
                       w.pt(s+p*sin(a)+.025, spring+p*cos(a), .03),
                       w.pt(s+q*sin(a)+.025, spring+q*cos(a), .03),
                       w.pt(s+q*sin(a)-.025, spring+q*cos(a), .03), "aaa08b")


def portico(m):
    face, front, half = 31.8, 38.15, 7.35
    south = m.wall((face, -half), (front, -half))
    east = m.wall((front, -half), (front, half))
    north = m.wall((front, half), (face, half))
    arcade(m, east, [half-3.2, half, half+3.2], .92, 2.05, BASE, 1.25)
    for w in (south, north):
        arcade(m, w, [w.length/2], .92, 2.05, BASE, 1.05)
    m.box((face+front)/2, 0, BASE-.3, front-face+.36, 2*half+.36, .32, LEDGE)
    m.box(front+.9, 0, -.6, 1.9, 12.4, .72, LEDGE)

    floor, top = BASE+.02, FRIEZE
    for y in (-6.45, -4.85, -1.62, 1.62, 4.85, 6.45):
        column(m, 37.25, y, floor, top, .53)
    for side in (-1, 1):
        for x in (35.7, 33.75):
            column(m, x, 6.45*side, floor, top, .53)
        m.box(32.05, 6.45*side, floor, .62, 1.0, top-floor-.9, WHITE)
        m.box(32.1, 6.45*side, top-.95, .85, 1.25, .95, WHITE)

    # Entablature, ceiling and a pediment over the full depth.
    m.box(34.75, 0, FRIEZE, 6.1, 14.1, 1.5, WHITE)
    m.box(34.95, 0, FRIEZE+.42, 5.9, 14.3, .1, SHADE)
    z = BELT-.42
    m.box(35.2, 0, z, 7.0, 15.3, .42, WHITE)
    for w, a, b in ((m.wall((32.2, -7.05), (37.8, -7.05)), 0, 5.6),
                    (m.wall((37.8, -7.05), (37.8, 7.05)), 0, 14.1),
                    (m.wall((37.8, 7.05), (32.2, 7.05)), 0, 5.6)):
        dentils(w, z-.26, .12, a, b, .46)
    back, tip, eave = 31.7, 38.75, 7.72
    for side in (-1, 1):
        a, b = (back, side*eave, BELT), (tip, side*eave, BELT)
        c, d = (tip, 0, RIDGE), (back, 0, RIDGE)
        m.quad(*((a, b, c, d) if side < 0 else (d, c, b, a)), SLATE)
        # Raking cornice, drawn as a flat white board with a soffit.
        lo = [(tip, side*eave, BELT), (tip, 0, RIDGE), (tip, 0, RIDGE-.52),
              (tip, side*(eave-.95), BELT)]
        m.quad(*(lo if side > 0 else lo[::-1]), WHITE)
        under = [(tip, 0, RIDGE-.52), (tip, side*(eave-.95), BELT),
                 (37.85, side*(eave-.95), BELT), (37.85, 0, RIDGE-.52)]
        m.quad(*(under if side < 0 else under[::-1]), SHADE)
        if m.detail:
            for i in range(17):
                t = (i+.5)/17
                y, h = side*(eave-1.1)*(1-t), BELT+(RIDGE-.62-BELT)*t
                m.box(38.05, y, h-.2, .3, .22, .24, WHITE, bottom=False)
    m.tri((37.85, -6.8, BELT), (37.85, 6.8, BELT), (37.85, 0, RIDGE-.5), "f4efdc")
    gable = m.wall((37.85, -7), (37.85, 7))
    n = 16 if m.detail else 8
    for r, paint, out in ((.86, WHITE, .05), (.64, DARK, .09)):
        ring = [gable.pt(7+r*cos(tau*i/n), BELT+1.65+r*sin(tau*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], paint)
    if m.detail:
        for t in (-.3, 0, .3):
            gable.panel(7+t, BELT+1.09, .05, 1.12, WHITE, .12)
            gable.panel(7, BELT+1.62+t, 1.12, .05, WHITE, .125)
        # Iron balcony rail between the columns.
        for a, b in (((37.25, -4.3), (37.25, -2.15)), ((37.25, -1.1), (37.25, 1.1)),
                     ((37.25, 2.15), (37.25, 4.3)), ((35.2, -6.45), (34.25, -6.45)),
                     ((35.2, 6.45), (34.25, 6.45))):
            for h in (.2, 1.0):
                m.beam((*a, floor+h), (*b, floor+h), .035, IRON, 4)
            count = round(hypot(a[0]-b[0], a[1]-b[1])/.27)
            for i in range(1, count):
                m.beam((*along(a, b, i/count), floor+.2), (*along(a, b, i/count), floor+1), .017, IRON, 3)

    # Three bays on the wall behind, with a broken pediment over the door.
    wall = m.wall((31.8, -8), (31.8, 8))
    for i in (-1, 0, 1):
        s = 8+3.23*i
        opening(wall, s, 9.35, 1.5, 2.75, (5, 2, i+3))
        if i:
            opening(wall, s, 4.95, 1.5, 2.9, (5, 1, i+3))
    wall.box(8, BASE, 2.35, .4, 3.75, WHITE, .16)
    wall.panel(8, BASE, 1.45, 3.35, ROOMS[1], .4)
    if m.detail:
        wall.panel(8, BASE, .08, 3.35, WHITE, .44)
        for z in (5.2, 6.3, 6.9):
            wall.panel(8, z, 1.45, .08, WHITE, .45)
        wall.box(8, 7.85, 2.75, .62, .2, WHITE, .22)
        for side in (-1, 1):
            m.beam(wall.pt(8+1.3*side, 8.1, .35), wall.pt(8+.4*side, 8.8, .35), .12, WHITE, 5)
        m.column(*wall.xy(8, .35), 8.05, .13, .7, WHITE, 8, .24)
    for y in (-3.2, 3.2):
        m.light(35, y, 11.6, 6.5, "ffc98a")
    m.light(39.6, 0, 2.4, 6, "ffc98a")


def pavilion(m, w, key):
    """End bay with two engaged columns and a blank stone attic panel."""
    c = w.length/2
    w.panel(c, BASE, 5.1, FRIEZE-BASE, "7a3b30", .02)
    for side in (-1, 1):
        s = c+2.45*side
        column(m, *w.xy(s, .12), BASE+.02, FRIEZE, .5)
    plinth = m.wall(w.xy(0, .13), w.xy(w.length, .13))
    opening(plinth, c, *ROWS[0], (key, 0, 1))
    opening(w, c, 4.95, 1.5, 2.9, (key, 1, 1))
    opening(w, c, 9.35, 1.5, 2.75, (key, 2, 1))
    w.panel(c, 15.55, 5.5, 1.75, WHITE, .06)
    w.panel(c, 15.73, 5.14, 1.39, STONE, .1)


def skirt(m):
    """Slate slopes that hide the flat roofs, with measured hips and jogs."""
    e, t = EAVE+.03, FLAT
    def face(*pts):
        if len(pts) == 3:
            m.tri(*pts, SLATE)
        else:
            m.quad(*pts, SLATE)
    # Front block. Its four top corners sit on one level.
    ne, nw, sw, se = (25.9, 32, t), (.8, 32, t), (.8, -32.5, t), (25.9, -32.5, t)
    face((31.7, 36.8, e), (-4, 36.8, e), nw, ne)
    face((-4, -37.3, e), (31.7, -37.3, e), se, sw)
    face((-4, 36.8, e), (-4, -37.3, e), sw, nw)
    face((30.7, -28, e), (30.7, 26.5, e), ne, se)
    # The end pavilions and centre step forward and carry shallower facets.
    face((31.7, -37.3, e), (31.7, -28, e), se)
    face((31.7, -28, e), (30.7, -28, e), se)
    face((31.7, 26.5, e), (31.7, 36.8, e), ne)
    face((30.7, 26.5, e), (31.7, 26.5, e), ne)
    peak = (25.9, 0, t+.02)
    face((31.7, -8, e), (31.7, 8, e), peak)
    face((30.7, -8, e), (31.7, -8, e), peak)
    face((31.7, 8, e), (30.7, 8, e), peak)
    # Rear wing, notched at the two western corners.
    a, b, c, d = (-13.9, 23.1, t), (-34, 23.1, t), (-34, -23.7, t), (-13.9, -23.7, t)
    face((-9.5, 27.3, e), (-34.5, 27.3, e), b, a)
    face((-34.5, 27.3, e), (-34.5, 24.5, e), b)
    face((-34.5, 24.5, e), (-37.8, 24.5, e), b)
    face((-37.8, 24.5, e), (-37.8, -25.9, e), c, b)
    face((-37.8, -25.9, e), (-34.5, -25.9, e), c)
    face((-34.5, -25.9, e), (-34.5, -27.9, e), c)
    face((-34.5, -27.9, e), (-9.5, -27.9, e), d, c)
    face((-9.5, -27.9, e), (-9.5, 27.3, e), a, d)
    # The link between them is set back behind small flat pockets.
    face((-4, 24.7, e), (-13.9, 24.7, e), (-13.9, 20, t), (.8, 20, t))
    face((-13.9, -25.5, e), (-4, -25.5, e), (.8, -21, t), (-13.9, -21, t))

    # Flat roofs and the sunken plant yard.
    m.cap([(.8, -32.5), (25.9, -32.5), (25.9, 32), (.8, 32)], t, "a3a19a",
          holes=[[(7, -24.7), (21.7, -24.7), (21.7, 23), (7, 23)]])
    m.cap([(-34, -23.7), (-13.9, -23.7), (-13.9, 23.1), (-34, 23.1)], t, "b3aa9a")
    m.cap([(-13.9, -21), (.8, -21), (.8, 20), (-13.9, 20)], t, "aea697")
    yard = [(7, -24.7), (7, 23), (21.7, 23), (21.7, -24.7)]
    m.sides(yard, WELL, yard, t, "8f8b84")
    m.cap(yard[::-1], WELL, "92908b")
    if m.detail:
        m.rail([(25.9, -32.5, t), (25.9, 32, t), (.8, 32, t), (.8, 20, t)], .11, WHITE, 4)
        m.rail([(.8, -21, t), (.8, -32.5, t), (25.9, -32.5, t)], .11, WHITE, 4)


def rooftop(m):
    # Raised rear roof: 24.88 m, with a sloping slate edge.
    low = [(-27.9, -18.7), (-7.6, -18.7), (-7.6, 18.1), (-27.9, 18.1)]
    top = [(-26.2, -16.9), (-9.2, -16.9), (-9.2, 16.2), (-26.2, 16.2)]
    m.prism(low, FLAT, PENT, SLATE, "b0a797", roof=top)
    m.box(-6.9, -12.8, FLAT, 5.8, 10.6, 25.55-FLAT, BRICK, top="aaa08f")
    # Six roof lights at the measured high point of the library.
    for x, y in ((-23.4, -12.65), (-23.4, -7.8), (-23.4, 7),
                 (-15.25, -12.65), (-15.25, -4.6), (-15.25, 7)):
        m.box(x, y, PENT, 4, 1.9, 26.45-PENT, "b9bcb6", bottom=False)
        if m.detail:
            m.box(x, y, 26.45, 3.6, 1.5, .05, glass("8ea2a8"), bottom=False)
            for side in (-1, 1):
                for i in range(3):
                    m.box(x, y+side*.97, PENT+.3+.36*i, 3.6, .05, .13, "8d9493")
    # Cooling towers and housings stand in the yard.
    for x, y, w, d, z in ((10.1, 18.2, 5.2, 4.8, 25.2), (17.3, 18.2, 6.4, 4.8, 25.2),
                          (10.2, 10.2, 4.4, 4.4, 25.2), (17.2, 9.8, 8, 4.2, 23.7),
                          (12.7, -3.1, 3, 6.1, 23.35)):
        tall = z > 25
        m.box(x, y, WELL, w, d, z-WELL, PLANT if z != 23.35 else BRICK,
              top="8e9696" if z != 23.35 else "857a70", bottom=False)
        if m.detail and z != 23.35:
            for w1 in m.walls(rectangle(x, y, w, d)):
                for i in range(5):
                    w1.panel(w1.length/2, WELL+.9+i*(z-WELL-1.1)/5, w1.length-.5, .18, "7d8787", .05)
            for i in ((-1, 1) if tall else (-2, 0, 2)):
                m.column(x+i*w*.22, y, z, .8 if tall else .65, .18, "59666a", 12)
    if m.detail:
        m.beam((8, 8, 21.1), (8, -23, 21.1), .22, "a4a9a7", 6)
        m.beam((8.8, 8, 21.1), (8.8, -23, 21.1), .22, "a4a9a7", 6)
    # Louvered exhaust hoods seen above the front slope.
    for x, y in ((8, 28.8), (20, 28.8), (23.2, 8), (23.4, -7.5), (23.4, -16.5),
                 (18.5, -29.5), (7, -29.5)):
        m.box(x, y, FLAT, 1.15, 1.15, 1.35, "a9adaa", bottom=False)
        m.box(x, y, FLAT+1.35, 1.4, 1.4, .13, "c8cac5")
        if m.detail:
            for i in range(3):
                m.box(x, y, FLAT+.3+i*.33, 1.25, 1.25, .1, "777e7f")


def build(m):
    walls = offset(PLAN, -.4)
    m.sides(walls, BASE-.1, walls, EAVE-.5, BRICK)
    band(m, -.27, -1.5, BASE, STONE, -.6)
    band(m, -.18, BASE-.05, BASE+.16, LEDGE, -.6)
    band(m, -.28, FRIEZE, BELT-.4, WHITE, -.6)
    band(m, .12, BELT-.4, BELT, WHITE, -.6)
    band(m, -.18, EAVE-.75, EAVE-.4, WHITE, -.6)
    top = offset(PLAN, 0)
    m.sides(top, EAVE-.4, top, EAVE, WHITE)
    m.cap(top, EAVE, "989c9c")

    for i, ((a, b), count) in enumerate(zip(edges(walls), BAYS)):
        w = m.wall(a, b)
        front = i in (1, 2, 3, 4, 5, 6, 7, 8, 9)
        if front and i != 5:
            dentils(w, BELT-.66, .14, step=.6)
        if count is None:
            if i != 5:
                pavilion(m, w, i)
            continue
        if not count:
            continue
        # The front has five evenly spaced bays between its projections.
        for j, (z, width, h) in enumerate(ROWS):
            for k in range(count):
                s = w.length*(k+.5)/count
                if front:
                    s = w.length/2+3.5*(k-(count-1)/2)
                shift = .13 if j == 0 else 0  # clear the stone plinth
                q = m.wall(w.xy(0, shift), w.xy(w.length, shift))
                opening(q, s, z, width, h, (i, j, k))
                if front and m.detail and j == 2:
                    # Plain round bosses on the frieze, without copied ornament.
                    ring = [w.pt(s+.2*cos(tau*n/8), 13.45+.2*sin(tau*n/8), .16) for n in range(8)]
                    for n in range(1, 7):
                        m.tri(ring[0], ring[n], ring[n+1], SHADE)
    skirt(m)
    rooftop(m)
    portico(m)
