"""The Hollywood Palladium, 6215 Sunset Boulevard. Gordon B. Kaufmann, 1940.

The origin is near the south edge of the dance floor. Sunset Boulevard is on
the negative Y side and El Centro Avenue on the positive X side. Wall lines
and roof heights follow the federal lidar. All sign faces are blank.
"""
from math import cos, pi, sin

from art import circle, edges, glass, lit, metal, warm

CANOPY = [(-31.7, 33.1), (-32.2, 28), (-32.6, 23.2), (-33.1, 15.2), (-34.0, 11.8), (-35.5, 9.0),
          (-37.3, 6.8), (-39.5, 5.2), (-42.0, 3.9), (-45.4, 2.7), (-45.4, -1.6)]

PLACE = dict(
    name="Hollywood Palladium",
    at=[-118.32428406, 34.09844304],
    angle=.39,
    group="attraction",
    view=[-1, -9, 5, 18.45, 57, -24],
    detail=70,
    replace=[[[-38.2, -32.7], [36.5, -32.7], [39.4, -29.8], [39.3, 33.3], [10.4, 33.4], [10.4, 39],
              [-10.6, 39], [-10.6, 33.2]] + [list(p) for p in CANOPY] + [[-38.2, -1.7]]],
    lot=dict(ground=[[-39.3, -33.7], [37, -33.7], [40.4, -30.2], [40.3, 36.5], [11.4, 36.5], [11.4, 40],
                     [-11.6, 40], [-11.6, 36.5], [-32.8, 36.5], [-33.7, 23.2], [-34.2, 15.4],
                     [-36.4, 9.6], [-40, 6.4], [-46.4, 3.6], [-46.4, -2.7], [-41, -2.9], [-41, -13],
                     [-39.3, -13]], surface="plaza"),
)

GREEN = "7ba58c"
PALE = "94bb9f"                 # the sunlit Sunset Boulevard fronts
SHADE = "628a74"
CREAM = "e9dfc6"
DOOR = "d8caa6"
BLUE = "3e6183"
NAVY = "33475f"
ROOF = "d8d1bf"
VAULT = "ded4bd"
PANE = glass("33505a")
LAMP = warm("3d5a60")
STEEL = metal("9aa29f")
UNIT = metal("bfc3bf")
FACE = lit("f4f1e4")            # blank internally lit letter panels
NEON = lit("8fd0ff")

WEST, EAST = -38.1, 39.1        # outer walls of the storefront wings
FRONT = -31.2                   # upper wall over the storefronts
LEFT, RIGHT = -12.0, 12.3       # central block
HALL_W, HALL_E, HALL_S, HALL_N = -29.1, 33.1, -6.1, 33.2

# Barrel roof, south to north, from the lidar.
BARREL = [(-5.8, 9.1), (-4, 9.8), (-1, 11.15), (2, 12.1), (5, 12.95), (8, 13.4), (11, 13.75), (13.7, 13.85),
          (17, 13.7), (20, 13.4), (23, 12.75), (26, 11.9), (29.4, 10.7), (31, 9.95), (32.9, 9.3)]


def inset(ring, d):
    """Move each edge of a counterclockwise ring inward by d metres."""
    n, out = len(ring), []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u = ((bx-ax)**2+(by-ay)**2)**.5
        v = ((cx-bx)**2+(cy-by)**2)**.5
        px, py, qx, qy = -(by-ay)/u, (bx-ax)/u, -(cy-by)/v, (cx-bx)/v
        k = d/(1+px*qx+py*qy)
        out.append((bx+(px+qx)*k, by+(py+qy)*k))
    return out


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, ring, roof, top, tint, coping=None, z=0, wide=.28, deck=ROOF):
    """Concrete walls with a parapet standing above a flat roof."""
    m.sides(ring, z, ring, top, tint)
    inner = inset(ring, wide)
    m.cap(ring, top, coping or tint, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, tint)
    m.cap(inner, roof, deck)


def hips(m, x0, y0, x1, y1, steps):
    """The low curved roofs over the storefront wings."""
    ring, z = inset(rect(x0, y0, x1, y1), steps[0][0]), steps[0][1]
    for d, top in steps[1:]:
        upper = inset(rect(x0, y0, x1, y1), d)
        m.sides(ring, z, upper, top, VAULT)
        ring, z = upper, top
    m.cap(ring, z, VAULT)


def storefronts(m, x0, x1, doors, lamps):
    """Metal-framed glazing under a continuous thin canopy."""
    w = m.wall((x0, FRONT), (x1, FRONT))
    w.panel(w.length/2, .55, w.length-.3, 2.6, PANE, .05)
    w.panel(w.length/2, 0, w.length, .55, BLUE, .06)
    n = round(w.length/1.9)
    step = w.length/n
    for i in range(n):
        s = step*(i+.5)
        if i in lamps:
            w.panel(s, .7, step-.25, 2.0, LAMP, .1)
        if m.detail:
            w.panel(step*i, .55, .09, 2.6, CREAM, .13)
            if i in doors:
                w.panel(s, .05, 1.25, 2.65, CREAM, .15)
                w.panel(s, .3, .9, 2.15, PANE, .18)
    if m.detail:
        w.panel(w.length/2, 2.62, w.length-.3, .07, CREAM, .14)
    w.box(w.length/2, 3.17, w.length, 1.25, .33, CREAM, out=.6)


def wings(m):
    west = [(WEST, FRONT), (LEFT+.1, FRONT), (LEFT+.1, HALL_S+.1), (-31, HALL_S+.1), (WEST, -7.2)]
    block(m, west, 5.6, 6.2, PALE, CREAM)
    hips(m, WEST, FRONT, LEFT, -16, [(.35, 5.62), (2.8, 6.4), (5.2, 7.1), (7.0, 7.42)])
    east = [(RIGHT-.1, FRONT), (36.2, FRONT), (EAST, -28.3), (EAST, -15.3), (RIGHT-.1, -15.3)]
    block(m, east, 5.6, 6.2, PALE, CREAM)
    hips(m, RIGHT, FRONT, EAST-.6, -15.3, [(.35, 5.62), (2.8, 6.4), (5.2, 7.1), (7.2, 7.5)])

    storefronts(m, -31, LEFT, (3, 7), (1, 6))
    storefronts(m, RIGHT, 30.2, (2, 6), (4,))

    # West end bay: a square cream frame around a recessed green panel.
    y = -32.65
    m.box(-34.6, (y+FRONT)/2, 6.22, 7.3, FRONT-y+.6, .38, CREAM)
    m.box(-34.6, (y+FRONT)/2, 3.15, 6.7, FRONT-y, .35, CREAM)
    for x in (-38.0, -31.15):
        m.box(x, (y+FRONT)/2, 0, .42, FRONT-y, 6.22, CREAM, top=False, bottom=False)
    m.quad((-37.8, FRONT-.03, 3.5), (-31.35, FRONT-.03, 3.5), (-31.35, FRONT-.03, 6.22),
           (-37.8, FRONT-.03, 6.22), GREEN)
    w = m.wall((-37.8, FRONT), (-31.35, FRONT))
    w.panel(3.22, .5, 6.2, 2.55, PANE, .05)
    w.panel(3.22, 0, 6.4, .5, BLUE, .06)
    if m.detail:
        for s in (1.15, 2.5, 4.4):
            w.panel(s, .5, .09, 2.55, CREAM, .1)
        w.panel(.6, .1, .95, 2.9, CREAM, .1)
        w.panel(.6, .35, .66, 2.3, PANE, .13)

    # East corner bay with its cut corner over round columns.
    outer = [(30.0, -32.85), (36.6, -32.85), (39.5, -29.87), (39.5, -25.1)]
    inner = [(EAST-.3, -25.1), (EAST-.3, -28.2), (36.1, FRONT+.3), (30.0, FRONT+.3)]
    m.cap(outer+inner, 6.6, CREAM)
    front = [(30.2, -32.7), (36.55, -32.7), (39.35, -29.8), (39.35, -25.2)]
    for low, high, line, tint in ((3.42, 6.32, front, PALE), (6.32, 6.6, outer, CREAM)):
        for p, q in zip(line, line[1:]):
            m.quad((*p, low), (*q, low), (*q, high), (*p, high), tint)
    m.quad((30.0, FRONT+.3, 6.2), (30.0, -32.85, 6.2), (30.0, -32.85, 6.6), (30.0, FRONT+.3, 6.6), CREAM)
    ledge = [(30.1, -32.8), (36.58, -32.8), (39.45, -29.85), (39.45, -25.15), (30.1, -25.15)]
    m.prism(ledge, 3.1, 3.42, CREAM, bottom=True)
    m.box(30.55, -32.05, 0, 1.0, 1.75, 6.35, CREAM, top=False, bottom=False)
    m.box(39.1, -25.35, 0, .65, .5, 6.35, CREAM, top=False, bottom=False)
    for x, y in ((36.3, -32.2), (38.85, -29.65)):
        m.column(x, y, 0, .23, 3.1, BLUE, 10 if m.detail else 6, cap=False)
    glazing = [(31.1, FRONT), (36.2, FRONT), (EAST, -28.3), (EAST, -25.6)]
    for k, (a, b) in enumerate(zip(glazing, glazing[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, .5, w.length, 2.6, PANE, .05)
        w.panel(w.length/2, 0, w.length, .5, BLUE, .06)
        if k == 1:
            w.panel(w.length*.62, .7, 1.7, 2.1, LAMP, .09)
        if m.detail:
            for i in range(1, 4):
                w.panel(w.length*i/4, .5, .09, 2.6, CREAM, .12)


def rotunda(m):
    """The round Argyle lobby under its shallow dome."""
    n = 32 if m.detail else 16
    ring = circle(-30.8, -7.1, 7.35, n)
    m.sides(ring, 0, ring, 6.15, GREEN)
    m.cap(ring, 6.15, CREAM, holes=[circle(-30.8, -7.1, 7.05, n)[::-1]])
    ring, z = circle(-30.8, -7.1, 7.05, n), 6.05
    for r, top in ((4.9, 6.85), (2.6, 7.45), (.9, 7.65)):
        upper = circle(-30.8, -7.1, r, n)
        m.sides(ring, z, upper, top, VAULT)
        ring, z = upper, top
    m.cap(ring, z, VAULT)


def lattice(m, a, b):
    """Open concrete screen. The sky shows through every square."""
    y, z0, z1, rows = -30.85, 4.5, 12.3, 6
    t = .3
    for i in range(4):
        x = a+(b-a)*i/3
        m.box(x, y, z0, t, .62, z1-z0, CREAM, bottom=False)
        if m.detail:
            m.beam((x, y-.36, z0), (x, y-.36, z1), .085, BLUE, 5)
    for j in range(rows):
        z = z1-(z1-z0)*j/rows
        for i in range(3):
            u, v = a+(b-a)*i/3+t/2, a+(b-a)*(i+1)/3-t/2
            m.box((u+v)/2, y, z-t, v-u, .58, t, CREAM)
        if m.detail:
            m.beam((a, y-.36, z-t/2), (b, y-.36, z-t/2), .085, BLUE, 5)


def tower(m):
    """The fin and its blade. The sign face is left blank."""
    x = .17
    for y in (-32.4, -29.2):
        m.light(x, y, 8.6, 6, "ffd9a0")
    m.box(x-.72, -30.55, 3.5, .8, 1.5, 9.0, CREAM, bottom=False)
    m.box(x, -31.15, 3.5, .5, 3.6, 10.6, GREEN, bottom=False)
    m.box(x, -33.2, 4.9, .78, .84, 10.35, "4d6f8a")
    m.box(x, -33.2, 15.25, .56, .62, .45, NAVY)
    for s in (-1, 1):
        m.box(x+s*.45, -33.45, 5.3, .12, .3, 9.7, NEON)
    if m.detail:
        for i in range(17):
            m.box(x, -33.2, 5.35+i*.59, .86, .92, .07, metal("7e9bb0"))
        for i in range(14):
            m.box(x, -31.15, 4.9+i*.65, .56, 3.3, .06, SHADE)


def marquee(m):
    front = [(-9.3, -32.1), (-8, -32.7), (-6, -33.5), (-4, -34.25), (-2, -34.68), (.17, -34.85),
             (2.3, -34.68), (4.3, -34.15), (6.3, -33.35), (8.3, -32.65), (9.6, -32.1)]
    if not m.detail:
        front = front[::2]
    back = [(5.4, -30.7), (-5.2, -30.7)]
    m.cap(front+back, 3.5, ROOF)
    m.cap((front+back)[::-1], 3.0, CREAM)
    for (a, b), (c, d) in zip(front, front[1:]):
        m.quad((a, b, 3.0), (c, d, 3.0), (c, d, 4.6), (a, b, 4.6), CREAM)
        m.quad((c, d+.2, 3.5), (a, b+.2, 3.5), (a, b+.2, 4.6), (c, d+.2, 4.6), CREAM)
        m.quad((a, b, 4.6), (c, d, 4.6), (c, d+.2, 4.6), (a, b+.2, 4.6), CREAM)
        w = m.wall((a, b), (c, d))
        w.panel(w.length/2, 3.24, w.length, 1.1, FACE, .06)
        if m.detail:
            for z in (3.18, 3.6, 3.97, 4.34):
                w.panel(w.length/2, z, w.length, .035, "a8aeb0", .09)
            w.panel(0, 3.24, .05, 1.1, "a8aeb0", .1)
    for a, b in ((front[-1], back[0]), (back[1], front[0])):
        m.quad((*a, 3.0), (*b, 3.0), (*b, 3.5), (*a, 3.5), CREAM)
    for x in (-5.2, 0, 5.5):
        m.light(x, -33.2, 2.8, 5, "ffe2b0")


def entrance(m):
    """Splayed cream walls, blue glass base, doors and the island booth."""
    court = [(-5.25, -30.75), (5.45, -30.75), (4.4, -17.75), (-4.5, -17.75)]
    outline = [(LEFT, -32.55), (-5.2, -30.8), (-4.5, -17.8), (4.4, -17.8), (5.4, -30.8), (RIGHT, -32.55),
               (RIGHT, HALL_S), (LEFT, HALL_S)]
    block(m, outline, 8.9, 9.8, CREAM, wide=.3)
    m.prism(court, 0, 3.48, DOOR, cap=ROOF)
    for a, b in ((outline[0], outline[1]), (outline[4], outline[5])):
        w = m.wall(a, b)
        mid = w.length*(.42 if a[0] < 0 else .58)
        w.panel(w.length/2, 0, w.length, 2.98, BLUE, .05)
        w.panel(mid, .75, 3.7, 1.75, DOOR, .1)
        for i in (-1, 0, 1):
            w.panel(mid+i*1.2, .87, 1.05, 1.5, PANE, .14)
        x, y = w.xy(mid, 1.4)
        m.light(x, y, 6.6, 4.5, "ffdfae")
    w = m.wall((-5.2, -30.75), (5.4, -30.75))
    w.panel(5.3, 2.35, 10.2, .55, PANE, .05)
    if m.detail:
        for s in (1.0, 2.2, 3.4, 7.2, 8.4, 9.6):
            w.panel(s, .05, 1.1, 2.2, CREAM, .06)
            w.panel(s, .05, .04, 2.2, SHADE, .09)
    m.box(.17, -31.35, 0, 2.3, 1.2, 1.0, BLUE)
    m.box(.17, -31.35, 1.0, 2.1, 1.05, 1.5, LAMP)
    m.box(.17, -31.35, 2.5, 2.5, 1.35, .48, CREAM)
    # Plant on the low roof behind the screen, and on the block above.
    m.box(1.3, -23.4, 3.48, 1.6, 2.9, 3.0, UNIT, bottom=False)
    m.box(3.4, -24.0, 3.48, 1.5, 2.6, 3.3, UNIT, bottom=False)
    m.box(-1.4, -20.6, 3.48, 4.8, 3.9, 1.35, STEEL, bottom=False)
    for x in (-4.4, 4.6):
        m.box(x, -10.6, 8.9, 1.3, 2.4, 1.7, UNIT, bottom=False)
    if m.detail:
        m.box(9.6, -19, 8.95, .45, 20, .5, STEEL, bottom=False)
        m.box(7.4, -10, 8.95, 3.6, .4, .4, STEEL, bottom=False)
        for y in (-27, -21, -15):
            m.box(-8.6, y, 8.9, .9, .9, .6, UNIT, bottom=False)


def hall(m):
    # The south-west corner is cut back around the round lobby.
    ring = [(-23.4, HALL_S), (HALL_E, HALL_S), (HALL_E, HALL_N), (HALL_W, HALL_N), (HALL_W, .1), (-25.2, -2.2)]
    block(m, ring, 9.0, 9.55, GREEN)

    def west(y):
        return -28.6 if y > .2 else -25.6 if y > -2.2 else -22.9+(y+5.8)*-.22
    rows = []
    for y, z in BARREL if m.detail else BARREL[::2]:
        a, b = west(y), HALL_E-.5
        n = 5 if m.detail else 2
        ramp = [i/n for i in range(n+1)]
        rows.append([(a+(-22.7-a)*t, y, 9.03+(z-9.03)*t) for t in ramp]
                    + [(b+(26.4-b)*t, y, 9.03+(z-9.03)*t) for t in ramp[::-1]])
    for p, q in zip(rows, rows[1:]):
        for i in range(len(p)-1):
            # Fold each facet outward, so the curve stays smooth.
            if p[i+1][2]+q[i][2] > p[i][2]+q[i+1][2]:
                m.quad(p[i+1], q[i+1], q[i], p[i], VAULT)
            else:
                m.quad(p[i], p[i+1], q[i+1], q[i], VAULT)
    for row in (rows[0], rows[-1][::-1]):
        for a, b in zip(row, row[1:]):
            m.quad((*a[:2], 9.0), (*b[:2], 9.0), b, a, VAULT)
    # Round ventilators at both ends of the barrel.
    n = 12 if m.detail else 8
    for x, s in ((-25.4, -1), (29.1, 1)):
        for y in (8.0, 19.2):
            for r, d, tint in ((.8, 1.0, VAULT), (.6, 1.04, metal("6d675b"))):
                p = [(x+s*d, y+s*r*cos(2*pi*i/n), 11.2+r*sin(2*pi*i/n)) for i in range(n)]
                for a, b in edges(p):
                    m.tri((x+s*d, y, 11.2), a, b, tint)
                    if d == 1.0:
                        m.quad(a, (a[0]-s*1.9, *a[1:]), (b[0]-s*1.9, *b[1:]), b, VAULT)
    # Raised roof over the stage, 2008.
    stage = rect(-10.4, 12.5, 10.7, HALL_N+.25)
    m.sides(stage, 0, stage, 14.45, GREEN)
    m.prism(inset(stage, -.12), 14.45, 14.7, CREAM, cap=ROOF, bottom=True)
    m.box(13.0, 13.45, 11, 4.6, 2.2, 3.62, GREEN, top=ROOF, bottom=False)
    if m.detail:
        for a, b in (((-3, 31), (3, 31)), ((3, 31), (3, 29)), ((-3, 31), (-3, 29))):
            for z in (15.0, 15.3):
                m.beam((*a, z), (*b, z), .03, STEEL, 4)
            m.beam((*a, 14.7), (*a, 15.3), .03, STEEL, 4)
    # Service block behind the stage, with its air handlers.
    block(m, rect(-10.6, HALL_N, 10.3, 38.9), 8.65, 9.75, GREEN)
    for x, w in ((-7.3, 4.2), (-2.6, 4.4), (2.3, 4.2), (6.9, 4.0)):
        m.box(x, 36.2, 8.65, w, 3.0, 3.25, UNIT, bottom=False)
        if m.detail:
            m.box(x, 36.2, 11.9, w*.7, 2.0, .07, "77807d")
            m.box(x, 34.68, 9.9, w-.5, .06, 1.6, "8a928f")


def argyle(m):
    """The drop-off canopy sweeping round to the Argyle Avenue lobby."""
    path = CANOPY if m.detail else CANOPY[::2]
    ring = path+[(-35.6, -1.6), (-29.0, 1.2), (-29.0, 33.1)]
    m.cap(ring, 4.5, ROOF)
    m.cap(ring[::-1], 3.75, CREAM)
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((a, b, 3.75), (c, d, 3.75), (c, d, 5.3), (a, b, 5.3), BLUE)
        w = m.wall((a, b), (c, d))
        w.panel(w.length/2, 4.2, w.length, .95, FACE, .06)
        # Rear of the raised lip, seen from above.
        x, y = w.xy(0, -.2)
        u, v = w.xy(w.length, -.2)
        m.quad((u, v, 4.5), (x, y, 4.5), (x, y, 5.3), (u, v, 5.3), CREAM)
        m.quad((a, b, 5.3), (c, d, 5.3), (u, v, 5.3), (x, y, 5.3), CREAM)
    m.quad((-45.4, -1.6, 3.75), (-35.6, -1.6, 3.75), (-35.6, -1.6, 4.5), (-45.4, -1.6, 4.5), BLUE)
    m.quad((-31.7, 33.1, 4.5), (-29, 33.1, 4.5), (-29, 33.1, 3.75), (-31.7, 33.1, 3.75), BLUE)
    for x, y in ((-31.4, 29), (-31.8, 21.5), (-32.3, 14), (-34.6, 7.6), (-38.6, 3.4), (-43.6, 1.6), (-43.6, -.6)):
        m.column(x, y, 0, .24, 3.75, BLUE, 10 if m.detail else 5, cap=False)
        if m.detail:
            m.column(x, y, 3.6, .8, .14, CREAM, 12, cap=False)
    # Slatted concrete screen between the drop-off and the car park.
    m.box(-40.1, -6.9, 4.15, .7, 10.6, .35, CREAM)
    for i in range(18 if m.detail else 9):
        y = -11.9+i*(10.0/(17 if m.detail else 8))
        m.box(-40.1, y, 0, .6, .16, 4.15, CREAM, top=False, bottom=False)
    # Exits and shuttered openings along the hall.
    w = m.wall((HALL_W, HALL_N), (HALL_W, .1))
    w.panel(w.length/2, 0, w.length, 3.7, NAVY, .04)
    for i in range(6):
        w.panel(3.0+i*5.2, .1, 4.2, 2.9, DOOR, .08)
        if i < 5:
            w.panel(5.0+i*5.8, 5.75, 4.6, 1.75, DOOR, .06)
        if m.detail:
            w.panel(3.0+i*5.2, .1, .06, 2.9, SHADE, .11)
    # Lobby doors set in the round wall, with two lit booths.
    for k, deg in enumerate((112, 124, 136, 148, 160)):
        a = deg*pi/180
        x, y = -30.8+7.42*cos(a), -7.1+7.42*sin(a)
        p = m.wall((x+.68*sin(a), y-.68*cos(a)), (x-.68*sin(a), y+.68*cos(a)))
        p.panel(.68, .1, 1.3, 2.6, LAMP if k in (0, 4) else BLUE, .06)
    for x, y in ((-33, 6), (-39, 1.8), (-31.6, 19)):
        m.light(x, y, 3.3, 5.5, "ffd9a0")


def sash(m, w, s, z, width, h, cols, rows, lamp=False):
    w.panel(s, z, width, h, LAMP if lamp else PANE, .05)
    if m.detail:
        for i in range(cols+1):
            w.panel(s-width/2+width*i/cols, z, .06, h, "cfd3c8", .08)
        for i in range(rows+1):
            w.panel(s, z+h*i/rows-.03, width, .06, "cfd3c8", .085)


def el_centro(m):
    """Service side: board-marked concrete, steel sash and few doors."""
    middle = rect(RIGHT-.05, -15.3, EAST, HALL_S+.05)
    block(m, middle, 8.05, 8.75, GREEN)
    hips(m, RIGHT, -15.3, HALL_E, HALL_S, [(.4, 8.07), (2, 8.5), (3.2, 8.65)])
    block(m, rect(HALL_E-.05, HALL_S, EAST, 6.4), 8.05, 8.75, GREEN)
    block(m, rect(HALL_E-.05, 6.35, EAST+.1, 26.9), 4.4, 4.85, GREEN)
    block(m, rect(HALL_E-.05, 26.85, EAST+.15, HALL_N), 7.4, 7.95, GREEN)
    for x in (18, 23, 31):
        m.box(x, -11.6, 8.5, .9, .9, .75, UNIT, bottom=False)

    w = m.wall((EAST, -25), (EAST, 6.4))
    sash(m, w, 21.5, 5.0, 3.3, 2.0, 5, 3, True)
    w.panel(26.6, .05, 2.3, 2.4, SHADE, .05)
    w.panel(26.6, .05, 1.7, 2.15, NAVY, .08)
    w.panel(8.0, .05, 1.3, 2.3, SHADE, .05)
    if m.detail:
        for i in range(12):
            w.panel(1.2+i*2.65, 0, .06, 6.1 if i < 4 else 8.6, SHADE, .02)
    w = m.wall((EAST+.1, 6.4), (EAST+.1, 26.9))
    for i, s in enumerate((2.4, 5.8, 9.2, 17.9)):
        sash(m, w, s, 2.35, 2.3, .85, 4, 2, i == 2)
    w.panel(13.6, .05, 3.0, 2.7, SHADE, .05)
    w.panel(13.6, .05, 2.4, 2.4, NAVY, .08)
    if m.detail:
        for s in (.8, 4.1, 7.5, 11.2, 16.0, 19.8):
            w.panel(s, 0, .06, 4.75, SHADE, .02)
    w = m.wall((EAST+.15, 26.9), (EAST+.15, HALL_N))
    sash(m, w, 3.2, 1.9, 3.6, .85, 6, 2)
    sash(m, w, 3.2, 5.5, 3.6, 1.1, 6, 2, True)
    # Shuttered clerestory above the low service range.
    w = m.wall((HALL_E, 6.4), (HALL_E, 26.9))
    for s in (3.8, 10.2, 16.6):
        w.panel(s, 5.3, 4.4, 2.2, DOOR, .05)


def north(m):
    w = m.wall((EAST, HALL_N), (10.3, HALL_N))
    for s in (12.2, 18.3, 24.4):
        w.panel(s, 1.2, 4.6, 5.4, DOOR, .06)
    w.panel(3, 4.2, 1.2, 2.2, NAVY, .06)
    m.box(35.8, 34.1, 3.95, 5.6, 1.8, .22, GREEN)
    w2 = m.wall((-10.6, HALL_N), (HALL_W, HALL_N))
    for s in (4.8, 12.4):
        w2.panel(s, 4.6, 5.0, 2.3, DOOR, .06)
    m.box(-20.2, 34.1, 3.6, 4, 1.8, .22, GREEN)
    if m.detail:
        # Two steel exit stairs against the hall.
        for x0, s, top in ((33.0, -1, 3.95), (-22.2, -1, 3.6)):
            for i in range(9):
                m.box(x0+s*(i+.5)*.5, 34.1, top*(1-(i+1)/9), .5, 1.5, .1, STEEL)
            for y in (33.4, 34.9):
                m.beam((x0, y, top+1), (x0+s*4.5, y, 1), .04, STEEL, 4)
                m.beam((x0, y, top), (x0+s*4.5, y, .1), .07, STEEL, 4)
        for x0, x1, z in ((33, 38.6, 3.95), (-22.2, -18.2, 3.6)):
            for h in (.6, 1.1):
                m.beam((x0, 34.95, z+h), (x1, 34.95, z+h), .04, STEEL, 4)
            for x in (x0, (x0+x1)/2, x1):
                m.beam((x, 34.95, 0), (x, 34.95, z+1.1), .05, STEEL, 4)


def build(m):
    wings(m)
    rotunda(m)
    hall(m)
    el_centro(m)
    north(m)
    argyle(m)
    entrance(m)
    lattice(m, -5.05, -1.05)
    lattice(m, .8, 5.25)
    tower(m)
    marquee(m)
