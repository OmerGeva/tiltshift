"""Wesley Methodist Church, 5 Fort Canning Road, Singapore.

The origin is where the 1908 nave and transept ridges cross. Fort Canning Road
is on the negative Y side, the tower is on the left and the plaza on the right.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, clay, glass, metal, warm, washed

REAR = [(5.65, 6.55), (27.85, 6.55), (27.85, 16.1), (33.95, 16.1), (33.95, 27.6),
        (22.15, 27.6), (22.15, 24.3), (15.95, 24.3), (15.95, 22.1), (6.45, 22.1),
        (6.45, 19.7), (-3.65, 19.7), (-3.65, 9.2), (5.65, 9.2)]
OUTLINE = [(-12.2, -10.5), (-5.65, -10.5), (-5.65, -18.2), (5.65, -18.2), (5.65, -14.3),
           (7.2, -14.3), (7.2, -6.6), (25.5, -6.6), (25.5, 6.55), (27.85, 6.55),
           (27.85, 16.1), (33.95, 16.1), (33.95, 27.6), (22.15, 27.6), (22.15, 24.3),
           (15.95, 24.3), (15.95, 22.1), (6.45, 22.1), (6.45, 19.7), (-3.65, 19.7),
           (-3.65, 9.2), (-5.65, 9.2), (-5.65, 4.2), (-12.2, 4.2)]
# The rear edge stays tight to the walls, clear of the service road behind.
GROUND = [(-13.4, -11.7), (-7, -11.7), (-7, -19.8), (7, -19.8), (8.5, -15.6), (8.5, -8),
          (27, -8), (29.2, 5.2), (29.2, 14.9), (34.3, 14.9), (34.3, 27.9), (21.85, 27.9),
          (21.85, 24.6), (15.65, 24.6), (15.65, 22.4), (6.15, 22.4), (6.15, 20), (-3.95, 20),
          (-3.95, 10.4), (-7, 10.4), (-7, 5.4), (-13.4, 5.4)]

PLACE = dict(
    name="Wesley Methodist Church",
    at=[103.8477023, 1.2970767],
    angle=146.3,
    group="attraction",
    view=[4, -1, 8.5, 19.6, 60, -112],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=GROUND, surface="plaza"),
)

OLD = brick("a4584a")
NEW = brick("84473d")
STONE = ashlar("ebe7dc")
WHITE = washed("f1eee6")
TRIM = "eeebe2"
SHADE = "c5c2b9"
ROOF = clay("a95c43")
RIDGE = "8d4938"
DECK = "b3b3aa"
DARK = glass("33434a")
GREEN = glass("416d61")
GLOW = warm("a9b98a")
IRON = metal("4b4f50")
EAVE, PEAK, HALF = 7.6, 13.4, 6.55


def lancet(width, height, steps):
    """Outline of an equilateral pointed arch around s=0, starting at the sill."""
    h = width/2
    spring = height-width*.866
    points = [(-h, 0), (h, 0), (h, spring)]
    for i in range(1, steps+1):
        a = pi/3*i/steps
        points.append((-h+width*cos(a), spring+width*sin(a)))
    for i in range(steps-1, -1, -1):
        a = pi/3*i/steps
        points.append((h-width*cos(a), spring+width*sin(a)))
    return points


def fan(m, wall, s, z, shape, tint, out):
    points = [wall.pt(s+x, z+y, out) for x, y in shape]
    centre = wall.pt(s, z+max(y for _, y in shape)*.5, out)
    for a, b in zip(points, points[1:]+points[:1]):
        m.tri(centre, a, b, tint)


def pointed(m, wall, s, z, width, height, pane, frame=.24, lights=2):
    steps = 4 if m.detail else 2
    fan(m, wall, s, z-frame, lancet(width+2*frame, height+2.1*frame, steps), WHITE, .06)
    fan(m, wall, s, z, lancet(width, height, steps), pane, .11)
    if not m.detail:
        return
    wall.box(s, z-frame-.12, width+2*frame+.2, .3, .16, TRIM, out=.1)
    spring = height-width*.866
    for i in range(1, lights):
        x = s-width/2+width*i/lights
        wall.box(x, z, .09, .08, spring+width*(.42 if lights == 2 else .3), TRIM, out=.13)
    # Two sub-arches carry the tracery.
    if width > 1.2:
        part = width/lights
        for i in range(lights):
            c = s-width/2+part*(i+.5)
            for side in (-1, 1):
                m.beam(wall.pt(c+side*part/2, z+spring, .15),
                       wall.pt(c, z+spring+part*.8, .15), .045, TRIM, 3)


def rose(m, wall, s, z, r, pane, petals=8):
    n = 20 if m.detail else 10
    for radius, tint, out in ((r+.2, WHITE, .06), (r, pane, .11)):
        ring = [(radius*cos(tau*i/n), radius*sin(tau*i/n)) for i in range(n)]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.tri(wall.pt(s, z, out), wall.pt(s+a[0], z+a[1], out),
                  wall.pt(s+b[0], z+b[1], out), tint)
    if m.detail and petals:
        for i in range(petals):
            a = tau*i/petals
            m.beam(wall.pt(s+.18*r*cos(a), z+.18*r*sin(a), .15),
                   wall.pt(s+r*cos(a), z+r*sin(a), .15), .05, TRIM, 3)


def pinnacle(m, x, y, z, size, height):
    """Square shaft, crocketed spirelet and a small cross finial."""
    shaft = height*.34
    m.box(x, y, z, size, size, shaft, WHITE, bottom=False)
    m.box(x, y, z+shaft, size*1.25, size*1.25, height*.05, TRIM)
    base = z+height*.39
    m.column(x, y, base, size*.6, height*.51, WHITE, 4, upper=size*.1, phase=pi/4)
    m.box(x, y, base+height*.5, size*.34, size*.34, height*.11, TRIM)
    if m.detail:
        for j in range(3):
            r = size*(.52-.13*j)
            h = base+height*(.09+.13*j)
            for i in range(4):
                a = pi/4+i*pi/2
                m.box(x+r*cos(a), y+r*sin(a), h, size*.2, size*.2, height*.045, TRIM, a)
        m.box(x, y, base+height*.54, size*.72, size*.16, height*.035, TRIM, pi/4)


def gable(m, wall, eave, peak, tint):
    a, b, c = wall.pt(0, eave), wall.pt(wall.length, eave), wall.pt(wall.length/2, peak)
    m.tri(a, b, c, tint)


def coping(m, wall, eave, peak, height=.6, depth=.45):
    """A raking white parapet, stood in the plane of a gable wall."""
    mid, end = wall.length/2, wall.length
    for s, t in ((0, mid), (mid, end)):
        zs, zt = (eave, peak) if s == 0 else (peak, eave)
        f = [wall.pt(s, zs, .1), wall.pt(t, zt, .1), wall.pt(t, zt+height, .1), wall.pt(s, zs+height, .1)]
        r = [wall.pt(s, zs, .1-depth), wall.pt(t, zt, .1-depth),
             wall.pt(t, zt+height, .1-depth), wall.pt(s, zs+height, .1-depth)]
        m.quad(*f, WHITE)
        m.quad(*r[::-1], WHITE)
        m.quad(f[3], f[2], r[2], r[3], TRIM)


def slope(m, a, b, c, d):
    """A tiled roof plane, seen from above, with a dark soffit just below."""
    m.quad(a, b, c, d, ROOF)
    m.quad(*[(x, y, z-.16) for x, y, z in (d, c, b, a)], SHADE)
    m.quad((*a[:2], a[2]-.16), (*b[:2], b[2]-.16), b, a, TRIM)


def nave(m):
    """The 1908 nave with its later bays, running toward the plaza."""
    right = 25.1
    m.box((5.65+right)/2, 0, 0, right-5.65, HALF*2, EAVE, NEW, top=False, bottom=False)
    drop = .75*(PEAK-EAVE)/HALF
    for side in (-1, 1):
        y = side*(HALF+.75)
        low, high = [(0, y, EAVE-drop), (right, y, EAVE-drop)], [(right, 0, PEAK), (0, 0, PEAK)]
        ring = low+high
        slope(m, *(ring if side < 0 else [ring[1], ring[0], ring[3], ring[2]]))
    m.box(right/2, 0, PEAK-.05, right, .3, .2, RIDGE)
    # Street side: brick bays between white piers under a white band.
    front = m.wall((5.65, -HALF), (right, -HALF))
    front.box(front.length/2+.8, 4.05, front.length-1.6, .3, .75, WHITE, out=.12)
    front.box(front.length/2, 0, front.length, .24, .5, STONE, out=.08)
    for i in range(6):
        s = 2.2+i*3.25
        front.box(s, .5, .42, .36, 6.3, WHITE, out=.16)
        if i < 5:
            c = s+1.62
            lit = i in (1, 4)
            pointed(m, front, c, 1.1, 1.35, 2.75, GLOW if lit else GREEN, .18)
            rose(m, front, c, 5.75, .52, DARK, 0)
    # Plaza front.
    end = m.wall((right, -HALF), (right, HALF))
    gable(m, end, EAVE, PEAK, NEW)
    coping(m, end, EAVE, PEAK)
    end.box(HALF, 6.6, 2*HALF, .34, .75, WHITE, out=.14)
    rose(m, end, HALF, 9.6, 1.25, GLOW)
    for s in (2.15, 2*HALF-2.15):
        end.panel(s, .5, 1.1, 5.6, DARK, .1)
    end.box(HALF, 0, 4.6, .5, 4.3, WHITE, out=.2)
    end.panel(HALF, .1, 3.7, 3.6, DARK, .5)
    if m.detail:
        for s in (-.95, 0, .95):
            end.box(HALF+s, .1, .1, .08, 3.6, TRIM, out=.53)
    fins(m, right, -HALF, 11.6)
    fins(m, right, HALF, 11.6)


def fins(m, x, y, top):
    """Paired square concrete piers that rise above the later eaves."""
    for dx, dy, cut in ((.1, 0, 0), (-.62, 0, .55)):
        m.box(x+dx, y+dy, 0, .62, .8, top-cut, WHITE, bottom=False)
        if m.detail:
            m.box(x+dx, y+dy, 4.05, .7, .88, .12, SHADE)
            m.box(x+dx, y+dy, top-cut, .5, .66, .1, SHADE)


def transept(m):
    """The cross wing. Its street end was rebuilt with paired white piers."""
    w, south, north = 5.65, -18.2, 9.2
    m.box(0, (south+north)/2, 0, 2*w, north-south, EAVE, NEW, top=False, bottom=False)
    drop = .75*(PEAK-EAVE)/w
    for side in (-1, 1):
        x = side*(w+.75)
        ring = [(x, south, EAVE-drop), (x, north, EAVE-drop), (0, north, PEAK), (0, south, PEAK)]
        slope(m, *(ring if side > 0 else [ring[1], ring[0], ring[3], ring[2]]))
    m.box(0, (south+north)/2, PEAK-.05, .3, north-south, .2, RIDGE)

    street = m.wall((-w, south), (w, south))
    gable(m, street, EAVE, PEAK, NEW)
    coping(m, street, EAVE, PEAK, .7)
    street.box(w, 6.55, 2*w, .34, .75, WHITE, out=.14)
    street.box(w, 3.1, 2*w, .3, .55, WHITE, out=.12)
    rose(m, street, w, 9.75, 1.2, GLOW)
    for s in (1.45, 2*w-1.45):
        street.panel(s, 3.65, 1.05, 2.9, DARK, .1)
        street.panel(s, .5, 1.05, 2.6, DARK, .1)
    street.box(w, 0, 2*w, .22, .5, STONE, out=.08)
    for x in (-w, w):
        fins_y(m, x, south, 12.2)

    # Side toward the museum, between the street and the tower.
    side = m.wall((-w, -9.9), (-w, south))
    side.box(side.length/2, 4.05, side.length, .3, .75, WHITE, out=.12)
    for i, s in enumerate((1.8, 5.4)):
        rose(m, side, s, 5.75, .52, GLOW if i else DARK, 0)
        side.box(s-1.5, .4, .4, .34, 6.2, WHITE, out=.14)
        side.panel(s+1.05, .5, .75, 3.5, DARK, .1)
        side.panel(s+1.05, 4.85, .75, 1.8, DARK, .1)
    # Low aisle on the garden side.
    m.box(6.42, -10.45, 0, 1.55, 7.7, 3.7, NEW, top=False, bottom=False)
    slope(m, (7.55, -14.5, 3.62), (7.55, -6.6, 3.62), (5.65, -6.6, 5), (5.65, -14.5, 5))
    aisle = m.wall((7.2, -14.3), (7.2, -6.6))
    for i in range(3):
        aisle.panel(1.35+i*2.5, .7, 1.6, 2.4, GLOW if i == 1 else DARK, .08)
        aisle.box(2.6+i*2.5, 0, .3, .26, 3.5, WHITE, out=.1)
    porch = m.wall((w, south), (w, -14.3))
    porch.box(2.1, 4.05, 3.4, .3, .75, WHITE, out=.12)
    rose(m, porch, 2.1, 5.75, .52, DARK, 0)

    # Rear 1908 gable, above the flat sanctuary extension.
    rear = m.wall((w, north), (-w, north))
    gable(m, rear, EAVE, PEAK, OLD)
    coping(m, rear, EAVE, PEAK, .5)
    rose(m, rear, w, 9.4, 1, DARK)
    for x in (-w, w):
        pinnacle(m, x, north, EAVE-1, .75, 4.6)


def fins_y(m, x, y, top):
    for dy, cut in ((0, 0), (.72, .55)):
        m.box(x, y+dy, 0, .8, .62, top-cut, WHITE, bottom=False)
        if m.detail:
            m.box(x, y+dy, 3.1, .88, .7, .12, SHADE)
            m.box(x, y+dy, top-cut, .66, .5, .1, SHADE)


def chancel(m):
    left, right, half, peak = -11.3, -5.65, 4, 12.2
    m.box((left+right)/2, 0, 0, right-left, 2*half, EAVE, OLD, top=False, bottom=False)
    for side in (-1, 1):
        y = side*half
        ring = [(left, y, EAVE), (0, y, EAVE), (0, 0, peak), (left, 0, peak)]
        slope(m, *(ring if side < 0 else [ring[1], ring[0], ring[3], ring[2]]))
    end = m.wall((left, half), (left, -half))
    gable(m, end, EAVE, peak, OLD)
    coping(m, end, EAVE, peak, .6)
    end.box(half, 0, 2*half, .3, 2, STONE, out=.1)
    pointed(m, end, half, 2.7, 3.7, 6.2, GLOW, .3, 4)
    pinnacle(m, left+.1, half, EAVE-.9, .8, 4.7)
    m.box(left+.1, half, 0, .95, .95, EAVE-.9, WHITE, bottom=False)
    m.box(left+.1, 0, peak+.5, .3, .3, 1.1, TRIM)


def tower(m):
    cx, cy, h = -8.75, -7.1, 2.65
    ring = [(cx-h, cy-h), (cx+h, cy-h), (cx+h, cy+h), (cx-h, cy+h)]
    m.prism(ring, 0, 20, OLD, cap=DECK)
    walls = m.walls(ring)
    m.box(cx, cy, 0, 2*h+.5, 2*h+.5, 1.1, STONE, bottom=False)
    # String courses divide three stages.
    for z, extra, tall in ((7, .3, .3), (13.1, .35, .35), (19.1, .35, .3), (19.4, .75, .28), (19.68, 1.05, .32)):
        m.box(cx, cy, z, 2*h+extra, 2*h+extra, tall, WHITE)
    # Stepped angle buttresses against both outer faces of every corner.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx+sx*h, cy+sy*h
            for z, top, size in ((0, 7.2, 1.5), (7.2, 12.4, 1.2)):
                m.box(x-sx*.15, y-sy*.15, z, size, size, top-z, WHITE, bottom=False, top=False)
                m.column(x-sx*.15, y-sy*.15, top, size*.7071, .75, TRIM, 4, upper=.5, phase=pi/4)
            for k in range(8 if m.detail else 1):
                if m.detail:
                    wide = .95 if k % 2 else .62
                    m.box(x+sx*(.05-wide/2), y+sy*(.05-wide/2), 13.45+k*.706, wide, wide, .706,
                          TRIM, top=False, bottom=False)
                else:
                    m.box(x-sx*.32, y-sy*.32, 13.45, .76, .76, 5.65, TRIM, top=False, bottom=False)
            pinnacle(m, x, y, 19.95, .82, 5)
    for i, wall in enumerate(walls):
        # Street, nave, rear and museum faces in turn.
        if i in (0, 3):
            if i:
                pointed(m, wall, h, 2, 1.8, 4.2, GREEN)
            else:
                pointed(m, wall, h, 1.1, 1.6, 4.4, DARK)
            for k, s in enumerate((h-.95, h+.95)):
                pointed(m, wall, s, 8.05, 1.1, 4.2, GLOW if (i, k) == (0, 1) else GREEN, .2)
        pointed(m, wall, h, 14.3, 1.75, 4.2, GLOW if i in (0, 3) else GREEN, .27)
        # Pierced parapet with a raised centre.
        for s, wide, top in ((h, 2*h-.6, 1.05), (h, 1.55, 1.75)):
            wall.box(s, 20, wide, .3 if wide > 2 else .4, top, WHITE, out=.1)
        if m.detail:
            for k in range(7):
                s = h+(k-3)*.58
                wall.panel(s, 20.18, .27, .68 if abs(k-3) > 1 else 1.15, SHADE, .34)
            for s in (h-1.55, h+1.55):
                wall.box(s, 21.05, .55, .3, .4, WHITE, out=.1)
            for k in range(11):
                wall.box(.4+k*.45, 19.12, .18, .22, .27, TRIM, out=.32)
    m.beam((cx, cy, 20), (cx, cy, 24.4), .05, IRON, 4)


def extension(m):
    """Flat-roofed sanctuary extension on the hill side."""
    top = 4.7
    m.prism(REAR, 0, top, NEW, cap=DECK)
    for i, wall in enumerate(m.walls(REAR)):
        if i in (0, 12, 13):
            continue
        wall.box(wall.length/2, top-.6, wall.length+.25, .3, 1.35, WHITE, out=.02)
        wall.box(wall.length/2, 0, wall.length, .16, .45, STONE, out=.05)
        n = max(1, round(wall.length/3.1))
        if wall.length < 4:
            continue
        for k in range(n):
            s = wall.length*(k+.5)/n
            wall.panel(s, 1.2, 1.15, 2.4, GLOW if (i*3+k*5) % 7 == 1 else DARK, .07)
            if m.detail and k:
                wall.box(wall.length*k/n, .45, .32, .2, 3.65, WHITE, out=.07)
    # Rounded stair head beside the end of the nave.
    n = 8 if m.detail else 5
    arc = [(23.4+1.3*cos(-pi/2+pi*i/n), 9.6+1.3*sin(-pi/2+pi*i/n)) for i in range(n+1)]
    m.prism([(20.6, 8.3)]+arc+[(20.6, 10.9)], top, 7.3, WHITE, cap=DECK)
    if m.detail:
        for x, y, w in ((1.2, 18.7, 6), (11.2, 21, 7), (28, 26.4, 8)):
            m.box(x, y, top, w, .9, .4, TRIM)
            m.box(x, y, top+.4, w-.3, .7, .45, "587447")


def marks(m):
    """Small finials keep the ends of the original roofs legible."""
    m.box(15.2, 0, PEAK+.1, .34, .34, 1.5, WHITE)
    m.box(0, -9.8, PEAK+.1, .34, .34, 1.5, WHITE)
    if m.detail:
        for x, y in ((15.2, 0), (0, -9.8)):
            m.box(x, y, PEAK+1.05, .85 if x == 0 else .22, .85 if x else .22, .22, TRIM)
    pinnacle(m, 5.75, -HALF, 3.7, .7, 5.6)


def build(m):
    nave(m)
    transept(m)
    chancel(m)
    tower(m)
    extension(m)
    marks(m)
    m.light(-8.75, -11.4, 2.5, 6, "ffd49a")
    m.light(26.5, 0, 3, 6, "ffd49a")
    m.light(8.4, -10.4, 2, 4, "ffd49a")
