"""The Prestige at Pinnacle One Yonge, 28 Freeland Street, Toronto."""
from math import cos, hypot, pi, sin
from art import clear_glass, glass, metal, pavers, rectangle, turf, warm

# Local +X follows the south front. The outline comes from the city's own
# massing rings for this building. The SkyTower and north site are left out.
GROUND = [(-38.3, -5.8), (-39.2, -23.2), (-38.7, -25.2), (-37.2, -27), (-35, -27.9),
          (-23.9, -27.9), (-19.5, -25.4), (1, -25.2), (4.2, -28), (22.8, -28),
          (24.2, -27.3), (24.9, -26.1), (25.9, -15.3), (29.5, -10.4), (33.8, 40.1),
          (1.8, 42.8), (-35.6, 45.4)]


def inset(ring, d):
    """Move each edge of a counterclockwise outline inward by d metres."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        p, q = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        ux, uy, vx, vy = (bx-ax)/p, (by-ay)/p, (cx-bx)/q, (cy-by)/q
        k = d/(1+ux*vx+uy*vy)
        out.append((bx-(uy+vy)*k, by+(ux+vx)*k))
    return out


PLACE = dict(name="The Prestige at Pinnacle One Yonge", at=[-79.374172408, 43.643641942],
             group="building", angle=24, view=[-2, -4, 104, 17.0, 62, -52], detail=60,
             anchor=[-4, -9, 217], replace=[GROUND],
             lot=dict(ground=[(round(x, 2), round(y, 2)) for x, y in inset(GROUND, -1.1)],
                      surface="plaza"))

WHITE = "e8eae8"
SHADE = "cfd3d2"
STONE = "bdbab2"
DARK = glass("2c3b48")
BLUE = glass("3b5870")
PALE = glass("83a5b0")
RAIL = glass("8ea6ab")
CROWN = clear_glass("86b1cc")
FRAME = metal("b9c2c6")
ROOF = pavers("c3c0b8")
LAWN = turf("66864f")
COURT = "5e7a68"
CLAY = "a8604c"
WOOD = "946650"
ROOM = warm("d9c39a")

BASE, STOREY = 12.0, 3.3
DECK = BASE+4*STOREY              # 25.2, podium roof
FLOORS = 57
CROWN_Z, TOP = 209.2, 216.2
RISE = (CROWN_Z-DECK)/FLOORS

W, E, S, N = -18.3, 10.1, -22.7, 3.9


def arc(x, y, r, a, b, n):
    return [(x+r*cos(a+(b-a)*i/n), y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def plan(grow=0, n=3):
    """Broad curves on the lake side and tight ones behind."""
    big, tight = 5.7, 2.2
    w, e, s, t = W-grow, E+grow, S-grow, N+grow
    return (arc(w+big, s+big, big, pi, 1.5*pi, n) + arc(e-big, s+big, big, 1.5*pi, 2*pi, n)
            + arc(e-tight, t-tight, tight, 0, .5*pi, 2) + arc(w+tight, t-tight, tight, .5*pi, pi, 2))


def mix(t, values):
    p = min(max(t, 0), 1)*(len(values)-1)
    i = min(int(p), len(values)-2)
    return values[i]+(values[i+1]-values[i])*(p-i)


def ribbon(m, path, low, high, tint):
    """An outward strip along an open path. Heights may vary at each point."""
    for i in range(len(path)-1):
        a, b = path[i], path[i+1]
        l0, l1 = (low[i], low[i+1]) if isinstance(low, list) else (low, low)
        h0, h1 = (high[i], high[i+1]) if isinstance(high, list) else (high, high)
        m.quad((*a, l0), (*b, l0), (*b, h1), (*a, h0), tint)


def wave(m, i):
    """One balcony. Solid parapets sweep around the corners, then drop to glass."""
    z, t = DECK+i*RISE, (i-1)/(FLOORS-1)
    x0 = -16.2+23.2*mix(t, [.60, .33, .06, .015, .0])
    x1 = -16.2+23.2*mix(t, [.95, .90, .66, .38, .06])
    y0 = mix(t, [-18.9, -16.3, -13.1])
    pts = [((-18.3, -7.9), (W, -7.9), 0), ((-19.7, -8.5), (W, -8.5), 0),
           ((-19.9, y0+1.3), (W, y0+1.3), 0), ((-20.5, y0), (W, y0), 1),
           ((-20.6, -21), (W, -19), 1), ((-17.5, -25.2), (-14.6, S), 1),
           ((x0-1.1, -25.2), (x0-1.1, S), 1), ((x0, -24.6), (x0, S), 0),
           ((x1, -24.6), (x1, S), 0), ((x1+1.1, -25.2), (x1+1.1, S), 1),
           ((9.1, -25.2), (6.4, S), 1), ((12.2, -21.7), (E, -19), 1),
           ((12.1, -17.6), (E, -17.6), 1), ((11.8, -16.3), (E, -16.3), 0),
           ((11.6, -13), (E, -13), 0), ((E, -12.8), (E, -12.8), 0)]
    if not m.detail:
        pts = pts[1:-1]
    outer = [p[0] for p in pts]
    if not m.detail:
        # Lean each distant band inward so it also stands for the pale balcony floor.
        top = [((3*a[0]+2*b[0])/5, (3*a[1]+2*b[1])/5, z+(1.17 if g else .3)) for a, b, g in pts]
        for i in range(len(pts)-1):
            m.quad((*outer[i], z-.3), (*outer[i+1], z-.3), top[i+1], top[i], WHITE)
        return
    ribbon(m, outer, z-.3, [z+(1.17 if p[2] else .06) for p in pts], WHITE)
    for (a, u, g), (b, v, h) in zip(pts, pts[1:]):
        m.quad((*u, z-.3), (*v, z-.3), (*b, z-.3), (*a, z-.3), SHADE)
        m.quad((*a, z), (*b, z), (*v, z), (*u, z), SHADE)
        if not g and not h:
            m.quad((*a, z+.06), (*b, z+.06), (*b, z+1.1), (*a, z+1.1), RAIL)


def stacks(m, z):
    """The regular stacks on the east, north and northwest."""
    for path in ([(E, -6.9), (11.8, -6.9), (11.8, -2.9), (E, -2.9)],
                 [(6.6, N), (6.6, 5.8), (-1.6, 5.8), (-1.6, N)],
                 [(-7.6, N), (-7.6, 5.8), (-20.5, 5.8), (-20.5, .5), (W, .5)]):
        ribbon(m, path, z-.25, z+(.08 if m.detail else .5), WHITE)
        if m.detail:
            ribbon(m, path, z+.08, z+1.1, RAIL)
            if len(path) == 4:
                m.quad(*[(*p, z) for p in path], SHADE)
                m.quad(*[(*p, z-.25) for p in path[::-1]], SHADE)
            else:
                for q in ([(-7.6, N), (-7.6, 5.8), (-20.5, 5.8), (-20.5, N)],
                          [(-20.5, N), (-20.5, .5), (W, .5), (W, N)]):
                    m.quad(*[(*p, z) for p in q], SHADE)
                    m.quad(*[(*p, z-.25) for p in q[::-1]], SHADE)


def tower(m):
    m.prism(plan(), BASE, CROWN_Z+.6, DARK, cap=ROOF)
    for i in range(1, FLOORS+1):
        wave(m, i)
        if i < FLOORS:
            stacks(m, DECK+i*RISE)
    faces = [m.wall((W, N-2.2), (W, S+5.7)), m.wall((W+5.7, S), (E-5.7, S)),
             m.wall((E, S+5.7), (E, N-2.2)), m.wall((E-2.2, N), (W+2.2, N))]
    # Upright piers run past the last floor and into the glass crown.
    for f, places in ((0, ((2.6, .75), (5.6, .75), (8.7, .75))),
                      (2, ((4.6, .5), (6.5, .95), (8.7, .95), (15.8, .95))),
                      (3, ((1, .8), (10.4, .8), (14.6, .8)))):
        for s, w in places:
            faces[f].box(s, DECK, w, .7, TOP-.35-DECK, WHITE, .4)
    # Rooms are shared by both versions. A few pale blinds vary the day view.
    spots = ((1.5, 10.6, 13.4, 16.2), (1.5, 4.4, 7.3, 10.2, 13.1, 15.9),
             (2.2, 7.6, 11.2, 13.4, 17.1), (2.2, 5.1, 12.5, 17.2, 21.1))
    for f, places in enumerate(spots):
        for j, s in enumerate(places):
            for i in range(FLOORS):
                pick = (i*37+j*53+f*29+i*j*11+(i*i) % 17) % 41
                if pick < 5 or m.detail and pick < 11:
                    faces[f].panel(s, DECK+i*RISE+.35, 1.45, 2.05, ROOM if pick < 5 else PALE, .05)
    if m.detail:
        for i in range(FLOORS):
            z = DECK+i*RISE-.2
            faces[0].panel(5, z, 9.2, .4, BLUE, .03)
            faces[2].panel(12, z, 14, .4, BLUE, .03)
            faces[3].panel(12, z, 23.6, .4, BLUE, .03)


def crown(m):
    ring = plan(.45, 4)
    m.sides(ring, CROWN_Z+.2, ring, TOP-.15, CROWN)
    m.sides(ring[::-1], CROWN_Z+.6, ring[::-1], TOP-.15, CROWN)
    lip = plan(.55, 4)
    m.sides(lip, TOP-.25, lip, TOP, WHITE)
    m.cap(lip, TOP, WHITE, holes=[plan(.1, 4)[::-1]])
    # The city records two adjoining rectangles for the plant enclosure.
    m.box(-4.6, -9.45, CROWN_Z+.6, 16.6, 10.7, 4.2, WHITE, bottom=False)
    m.box(-4.6, -.9, CROWN_Z+.6, 16.6, 6.4, 5.3, WHITE, top=SHADE, bottom=False)
    m.box(-3, -8.4, CROWN_Z+4.8, 1.8, 1.8, 1.0, FRAME, bottom=False)
    m.beam((-3, -8.4, CROWN_Z+5.8), (-9.8, -12.4, CROWN_Z+6.1), .24, FRAME, 4)
    if m.detail:
        for x, y in ring:
            m.wire((x, y, CROWN_Z+.6), (x, y, TOP), .07, FRAME)
        for a, b in ((ring[4], ring[5]), (ring[9], ring[10]), (ring[-1], ring[0]), (ring[12], ring[13])):
            n = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/2.2))
            for k in range(1, n):
                x, y = a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n
                m.wire((x, y, CROWN_Z+.6), (x, y, TOP), .06, FRAME)
        for x in (-11, 1.8):
            m.box(x, -11.5, CROWN_Z+4.8, 1.8, 3.4, .7, FRAME, bottom=False)


def apartments(level):
    """The upper podium wraps the south and east. Its folds slip on each floor."""
    down = 4-level
    k, y = .8*down, 1.6*down
    slope = 4.3/50.5
    return [(-38.3, -4.7), (-39.2, -23.2), (-38.7, -25.2), (-37.2, -27), (-35, -27.9),
            (-23.9+k, -27.9), (-19.5+k, -25.4), (1+k, -25.2), (4.2+k, -28), (22.8, -28),
            (24.2, -27.3), (24.9, -26.1), (25.9+y*.09, -15.3+y), (29.5+y*slope, -10.4+y),
            (33.8, 40.1), (1.8, 42.8), (1.4, 37.4), (11.5, 36.5), (9, 7.6), (9, 0),
            (-17, 0), (-17, -4.7)]


def podium(m):
    m.prism(inset(GROUND, 1.5), -.3, 4.7, DARK, cap=False)
    m.prism(GROUND, 4.5, BASE, WHITE, cap=ROOF)
    core = inset(apartments(4), 1.75)
    core[6], core[7] = (core[6][0], -23.2), (core[7][0], -23.2)
    m.prism(core, BASE, DECK, DARK, cap=False)
    for level in range(1, 4):
        ring, z = apartments(level), BASE+level*STOREY
        m.sides(ring, z-.35, ring, z+.5, WHITE)
        if m.detail:
            m.cap(ring, z+.5, SHADE, holes=[inset(ring, 1.8)[::-1]])
            ribbon(m, inset(ring, .12)[:15], z+.5, z+1.2, RAIL)
    roof = apartments(4)
    inner = inset(roof, .8)
    m.sides(roof, DECK-.55, roof, DECK+1.3, WHITE)
    m.sides(inner[::-1], DECK, inner[::-1], DECK+1.3, SHADE)
    m.cap(roof, DECK+1.3, WHITE, holes=[inner[::-1]])
    m.cap(inner, DECK+.1, ROOF)
    # Low community wing, with a parapet on its two open sides.
    for a, b in (((1.8, 42.8), (-35.6, 45.4)), ((-35.6, 45.4), (-38.3, -5.2))):
        wall = m.wall(a, b)
        wall.box(wall.length/2, BASE, wall.length, .6, 1.2, WHITE, -.3)

    # Recessed strips in the white base, and rooms on the fronts above it.
    for a, b, s, w in ((GROUND[4], GROUND[5], 5.5, 10.4), (GROUND[6], GROUND[7], 8, 14),
                       (GROUND[13], GROUND[14], 27, 43), (GROUND[14], GROUND[15], 16, 26),
                       (GROUND[15], GROUND[16], 19, 32), (GROUND[16], GROUND[0], 25, 44)):
        m.wall(a, b).panel(s, 7.1, w, 1.9, DARK, .05)
    fronts = [(core[4], core[5]), (core[6], core[7]), (core[8], core[9]),
              (core[13], core[14]), (core[14], core[15]), (core[17], core[18]), (core[0], core[1])]
    for f, (a, b) in enumerate(fronts):
        wall = m.wall(a, b)
        n = max(2, int(wall.length/3.1))
        for level in range(4):
            for j in range(n):
                pick = (level*31+j*17+f*13+level*j*7+j*j) % 23
                if pick < 3 or m.detail and pick < 9:
                    wall.panel((j+.5)*wall.length/n, BASE+level*STOREY+.6, 1.8, 2, ROOM if pick < 3 else PALE, .06)


def entrance(m):
    """A trapezoid of glass wraps the southeast corner below a blank fascia."""
    path = [(5.4, -28), (10.4, -28), (22.8, -28), (24.2, -27.3), (24.9, -26.1), (25.5, -19.6), (25.9, -15.4)]

    def out(d):
        return [(x+d*u, y+d*v) for (x, y), (u, v) in
                zip(path, ((0, -1), (0, -1), (.2, -1), (.7, -.7), (1, -.2), (1, -.1), (1, -.1)))]
    tops = [4.7, 10.2, 10.5, 10.5, 10.5, 10.2, 4.7]
    # The pale surround reaches the pavement, unlike the open shopfronts.
    ribbon(m, [(-1.2, -25.33), (.95, -25.33), (4.15, -28.13), (5.4, -28.13)], 0, [4.6, 8.4, 11.6, 11.6], STONE)
    ribbon(m, out(.12), 0, [t+.9 for t in tops], WHITE)
    ribbon(m, out(.2), .15, tops, BLUE)
    ribbon(m, out(.75), 4.3, 5.3, WHITE)
    a, b = out(.2), out(.75)
    for i in range(len(path)-1):
        m.quad((*b[i], 5.3), (*b[i+1], 5.3), (*a[i+1], 5.3), (*a[i], 5.3), WHITE)
    south, east = m.wall(path[1], path[2]), m.wall(path[4], path[5])
    for wall, places in ((south, (1.5, 4.6, 7.8, 10.8)), (east, (1.3, 4.7))):
        for j, s in enumerate(places):
            if j % 2 == 0:
                wall.panel(s, 5.9, 1.5, 3.5, ROOM, .26)
            if m.detail:
                wall.panel(s+1.2, 5.4, .2, 4.8, WHITE, .3)
                wall.panel(s+1.2, .15, .16, 4.1, FRAME, .3)
    m.light(17, -29.5, 3.8, 9, "ffd49a")
    m.light(27.5, -21, 3.8, 8, "ffd49a")
    m.light(-30, -29, 3.5, 7, "ffd49a")


def terraces(m):
    def patch(x, y, w, d, z, tint):
        m.quad(*[(*p, z) for p in rectangle(x, y, w, d)], tint)

    low, high = BASE, DECK+.1
    # Sports court, planted void and terrace on the low northwest roof.
    m.quad((-37, -3.2, low+.08), (-16.6, -3.2, low+.08), (-15, 37, low+.08), (-35, 38.5, low+.08), CLAY)
    m.quad((-32, -2, low+.16), (-18, -2, low+.16), (-17, 25, low+.16), (-30, 27, low+.16), COURT)
    patch(-15, 41.2, 30, 3, low+.1, LAWN)
    patch(-9.5, 22, 9.6, 23, low+.1, "4d554d")
    patch(5.6, 21, 5, 26, low+.1, LAWN)
    # Turf, play garden and mature planters on the higher wing.
    patch(18, 38.6, 26, 3, high+.08, LAWN)
    patch(14.7, 21.5, 4.2, 26, high+.08, LAWN)
    m.quad((20.2, 9, high+.08), (30, 9, high+.08), (31.8, 35.5, high+.08), (21.5, 35.5, high+.08), COURT)
    m.quad((25.6, 10, high+.16), (28, 10, high+.16), (30.5, 35, high+.16), (26, 35, high+.16), CLAY)
    patch(-36.6, -17, 2.2, 13, high+.08, LAWN)
    patch(-28, -6.5, 17, 1.6, high+.08, LAWN)
    for x, y, w, d, h in ((21, 31, 3.6, 6.3, 2.5), (20.2, 14.6, 3.6, 6.5, 2.5), (-29, -19.6, 6.3, 6.6, 2.7)):
        m.box(x, y, high, w, d, h, WHITE, bottom=False)
        if m.detail:
            m.box(x, y, high+h, w-1, d-1, .3, FRAME, bottom=False)
    for x, y, w, d in ((26, 10.5, 7, 3.2), (24, -9, 3.6, 3), (22, -17.4, 3.6, 3)):
        if m.detail:
            for i in range(6):
                m.box(x-w/2+(i+.5)*w/6, y, high+2.5, w/11, d, .16, WOOD)
            for u in (-1, 1):
                for v in (-1, 1):
                    m.box(x+u*(w/2-.15), y+v*(d/2-.15), high, .18, .18, 2.5, WOOD, top=False, bottom=False)
        else:
            patch(x, y, w, d, high+2.6, WOOD)
    if m.detail:
        m.column(27, 1.8, high, 2.1, .7, WHITE, 12, cap=LAWN)
        for x, y, w, d, h in ((-31, -11, 5, 2, 1.2), (-24, -13, 2.6, 2.6, 1.4), (-23, -20.5, 2.4, 2.4, 1.1),
                              (17.8, 21, .4, 25, .6)):
            m.box(x, y, high, w, d, h, FRAME, bottom=False)
        for x, y in ((-10.5, 13), (-9.5, 21), (-8.5, 29)):
            m.box(x, y, low, 1.4, 1.4, 1.1, FRAME, bottom=False)
    for x, y, h in ((27, 1.8, 3.2), (22.6, -3.2, 3.8), (25, -5.5, 3.4), (21.5, -23, 3.7), (-35.7, -21, 3.4), (-35.6, -14, 3.6)):
        m.tree(x, y, high+(.6 if y == 1.8 else 0), h)


def build(m):
    podium(m)
    entrance(m)
    tower(m)
    crown(m)
    terraces(m)
