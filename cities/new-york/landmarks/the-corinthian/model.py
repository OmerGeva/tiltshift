"""The Corinthian's staggered ranks of bowed apartment windows."""
from math import cos, sin, pi
from art import glass, metal, warm, window, leaf

PLACE = dict(name="The Corinthian", at=[-73.9727199, 40.7463274], angle=-28.36,
             group="tower", view=[-13, 11, 81, 17.48, 59, -27], detail=96,
             anchor=[-23, 5, 170], replace=[[-18, 1.5, 16, 14]])

STONE = "dec3a4"
TRIM = "f1dbc0"
DECK = "d3bfaa"
PANE = glass("495162")


def arc(x, y, r, start, steps):
    return [(x+r*cos(start+pi*i/steps), y+r*sin(start+pi*i/steps))
            for i in range(steps+1)]


def outline(tier):
    # Walk the perimeter counterclockwise. Each bow is one apartment bay.
    ring, bows = [], set()

    def bow(x, y, r, direction):
        n = 8 if r > 3 else 6
        bows.update(range(len(ring), len(ring)+n))
        ring.extend(arc(x, y, r, direction, n))

    ring.extend([(-51, 3.5), (-39.6, 3.5)])
    bow(-37.4, 2.6, 2.1, pi)
    ring.extend([(-35.3, 4.3), (-33, 4.3)])
    bow(-31, -1.6, 2, pi)
    ring.extend([(-29, .5), (-24, .5)])
    bow(-22, -6.6, 2.1, pi)
    ring.append((-19.9, -4.8))
    bow(-15.7, -10.8, 2.1, pi)
    ring.append((-13.6, -9))
    bow(-6.4, -16, 2.2, pi)
    if tier < 2:
        ring.append((-4.2, -15.6))
        bow(1.4, -20.6, 2.3, pi)
        if tier == 0:
            bow(16.6, -16.2, 4.2, -pi/2)
            ring.append((13.3, -12))
            bow(13.5, -6.8, 2.2, -pi/2)
            ring.append((6, -4.6))
        else:
            bow(9.4, -13.6, 2.2, -pi/2)
            ring.append((4.6, -11.4))
        bow(6.2, 1.2, 2.2, -pi/2)
        ring.append((-2, 3.4))
    else:
        bow(1, -6, 2, -pi/2)
        ring.append((-3.5, -4))
    bow(-2, 9.2, 2.1, -pi/2)
    ring.extend([(-7, 11.3), (-11.5, 14.9)])
    bow(-10, 17, 2.1, -pi/2)
    ring.append((-13, 19.1))
    for x in (-15.7, -26.2, -33.9, -41.6, -49.3):
        bow(x, 23, 2.25, 0)
        ring.append((x-2.25, 21.4))
        if x != -49.3:
            ring.append((x-4.9, 21.4))
    bow(-52.6, 19.5, 2.1, pi/2)
    bow(-51.5, 7.8, 4.2, pi/2)
    return ring, bows


def apartments(m, tier, bottom, top, floors):
    ring, bows = outline(tier)
    dz = (top-bottom-1)/floors
    for i, wall in enumerate(m.walls(ring)):
        curved = i in bows
        width = wall.length
        tint = STONE if m.detail or not curved else glass("877e79")
        wall.panel(width/2, bottom, width, top-bottom, tint, 0)
        if not curved and width < 2.45:
            continue
        # Leave broad limestone piers alongside the flat inset window stacks.
        count = 1 if curved else max(1, round(width/3.6))
        for j in range(count):
            span = width/count
            center = span*(j+.5)
            seed = int(431*wall.a[0]+173*wall.a[1])+j*73
            if not m.detail and not curved:
                wall.panel(center, bottom, span*.65, top-bottom-1, glass("938b85"), .05)
            for k in range(floors):
                code = (seed*37+k*67+k*k*7+seed*k*11) % 211
                occupied = code < 23
                if m.detail or occupied:
                    paint = (warm("605659") if code < 15 else window("596476")) if occupied else PANE
                    wall.panel(center, bottom+.5+k*dz, span*(.97 if curved else .65),
                               dz*.68, paint, .11)
    m.cap(ring, top, DECK)


def podium(m):
    base = [(-62,-28), (5,-28), (12,-24), (12,-20.5), (17,-20.5),
            (21,-17), (21,-14), (16,-9), (31,-9)]
    base += arc(31.5, 1.6, 10.6, -pi/2, 12)
    base += [(15,12.2), (15,22), (12,28), (7,31), (-52,31), (-62,21)]
    m.prism(base, -1, 12.1, STONE, DECK)
    for w in m.walls(base):
        for z in (1, 5, 8.6):
            w.panel(w.length/2, z, w.length*.97, 2.55, PANE, .08)
        if m.detail:
            n = max(1, round(w.length/4))
            for i in range(n):
                w.panel((i+.5)*w.length/n, 0, .38, 11.6, TRIM, .16)
    m.box(32, 1.5, 4.4, 18, 11, .65, metal("73655a"))
    for y in (-3, 6):
        m.column(39, y, 0, .4, 4.4, TRIM, 8)
    m.column(-41, -13, 12.1, 10, .6, TRIM, 20)
    m.column(-41, -13, 12.7, 6, 3.1, STONE, 20)
    m.dome(-41, -13, 15.8, 3, 1.3, glass("49717a"), 10, 2)
    if m.detail:
        track = [(-58,18), (-58,-18), (-52,-24), (0,-24), (6,-21)]
        for a,b in zip(track, track[1:]):
            w = m.wall(a,b)
            m.box(*w.xy(w.length/2), 12.1, w.length, 1.55, .1, "416e79", w.angle)
        for x in range(-48, 5, 6):
            m.column(x, 28, 12.1, 1.1, 1.1, leaf("698454"), 7)


def build(m):
    podium(m)
    apartments(m, 0, 12.1, 139, 46)
    apartments(m, 1, 139, 146.8, 3)
    apartments(m, 2, 146.8, 154.7, 3)
    # Barrel-ended penthouse and cylindrical rooftop lantern.
    plant = arc(-23, -5, 3.6, pi, 8) + arc(-23, 14, 3.6, 0, 8)
    m.prism(plant, 154.7, 162.4, STONE, TRIM)
    m.column(-23, 5.5, 162.4, 3.8, 7.7, STONE, 24)
    m.column(-23, 5.5, 170.1, 3.35, .12, metal("454a50"), 24)
    m.box(-31, 10, 154.7, 3, 4, 2.3, TRIM)
    m.column(.5, -6, 146.8, 2, 10.2, STONE, 12)
    if m.detail:
        for i in range(24):
            a = i*pi/12
            m.box(-23+3.78*cos(a), 5.5+3.78*sin(a), 167.4, .16, .42, 2, PANE, a)
        for x in (-17,-13):
            for y in (1,5,9):
                m.box(x, y, 154.7, 3.6, 3.6, 2.6, metal("acacaa"))
                m.column(x, y, 157.3, 1.25, .22, metal("64696b"), 10)
        for x in range(-48,-31,4):
            m.box(x, 16, 154.7, 3, 1.5, .6, TRIM)
            m.column(x, 16, 155.3, .85, 1.25, leaf("778953"), 7)
