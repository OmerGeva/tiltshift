"""354 Pine Street. Local measurements in metres. See source.json.

Local +X runs east along Pine Street, and the facade looks toward -Y.
"""
from art import glass, metal, window

PLACE = dict(name='354 Pine Street', at=[-122.40191413, 37.79221468], angle=8.95,
             group='building', order=90, view=[0, -3, 14, 19.2, 35, 328], detail=54,
             replace=[[[-5.54, -12.49], [5.52, -12.49], [5.54, 12.49], [-5.52, 12.49]]])

W, E, S, N = -5.5, 5.35, -12.9, 12.05
ROOF = 27.15
BASE = 10.1            # top of the two-storey order
FLOORS = [10.75 + 3.27 * i for i in range(5)]
BAYS = [-3.12, -.075, 2.97]
PIERS = [-4.98, -1.6, 1.45, 4.83]
# floor, bay. The same rooms stay lit in both detail levels.
OCCUPIED = {(0, 2), (1, 0), (3, 1), (3, 2), (4, 0)}
REAR = {(1, 1), (2, 0), (4, 2)}
SIDE = {(0, 3), (2, 1), (3, 4), (4, 2)}


def slab(m, x0, x1, y0, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, paint,
          top=top, bottom=bottom)


def build(m):
    stone, trim = 'cfcbc0', 'dedad0'
    grey, side = 'aaa9a3', 'bdb8ac'
    roof, plant = metal('8d8e8c'), metal('9fa5a5')
    dark, room, frame = glass('3c4d58'), window('5b6e78'), metal('4b5250')

    # Shell. Front pilasters and cornices sit forward of the wall plane.
    ring = [(W, S), (E, S), (E, N), (W, N)]
    for (a, b), paint in zip(zip(ring, ring[1:] + ring[:1]), (stone, side, side, side)):
        m.wall(a, b).panel(m.wall(a, b).length / 2, -1.2, m.wall(a, b).length,
                           ROOF + 1.2, paint, 0)
    m.cap(ring, ROOF, roof)

    # Measured parapets.
    slab(m, W, E, S, S + .85, ROOF, 27.85, stone, trim)
    slab(m, E - .38, E, S + .85, N, ROOF, 27.65, side, trim)
    slab(m, W, W + .38, S + .85, N, ROOF, 27.55, side, trim)
    slab(m, W + .38, E - .38, N - .32, N, ROOF, 27.4, side, trim)

    front = m.wall((W, S), (E, S))
    at = lambda x: x - W

    # Two-storey pilastered base.
    for x in PIERS:
        w = 1.02 if abs(x) > 4 else .78
        front.box(at(x), -1.2, w, .62, 9.65, grey, .13)
        if m.detail:
            front.box(at(x), 0, w + .16, .8, .5, trim, .15)
            front.box(at(x), 7.95, w + .2, .84, .3, trim, .16)
    slab(m, W, E, S - .55, S, 8.45, 9.45, grey, bottom=True)
    slab(m, W, E, S - 1.2, S, 9.45, BASE, trim, bottom=True)
    if m.detail:
        # A plain blank fascia. No lettering.
        front.panel(front.length / 2, 8.72, 8.9, .46, trim, .59)
        for i in range(19):
            front.box(.34 + i * (front.length - .68) / 18, 9.2, .24, .38, .25, trim, .72)
    for i, x in enumerate(BAYS):
        s = at(x)
        front.panel(s, .45 if i != 1 else .08, 2.2, 3.55 if i != 1 else 3.92, dark, .05)
        front.panel(s, 5.0, 2.2, 2.75, dark, .05)
        front.box(s, 4.15, 2.34, .3, .72, grey, .1)
        if m.detail:
            for dx in (-.55, .55):
                front.box(s + dx, 5.0, .08, .1, 2.75, frame, .08)
            front.box(s, 6.95, 2.2, .1, .09, frame, .08)
            front.box(s, 3.05, 2.2, .12, .11, frame, .08)
            if i == 1:
                front.box(s, .08, .09, .12, 2.97, frame, .08)
                front.box(s, 3.16, 2.5, .72, .14, frame, .36)
            else:
                front.box(s, .1, 2.24, .22, .36, grey, .1)
                front.box(s, .46, .08, .1, 2.6, frame, .08)

    # Five office floors, three broad tripartite openings on each.
    for f, z in enumerate(FLOORS):
        top = f == 4
        h = 1.95 if top else 2.12
        for b, x in enumerate(BAYS):
            s = at(x)
            if m.detail:
                for k in range(3):
                    lit = (f, b) in OCCUPIED and k != (f + b) % 3
                    front.panel(s + (k - 1) * .73, z, .68, h, room if lit else dark, .05)
                for dx in (-.365, .365):
                    front.box(s + dx, z, .07, .12, h, frame, .07)
                front.box(s, z + h * .67, 2.16, .1, .07, frame, .07)
                front.box(s, z - .2, 2.45, .34, .2, trim, .13)
                for dx in (-1.17, 1.17):
                    front.box(s + dx, z, .15, .2, h, trim, .07)
                front.box(s, z + h, 2.49, .24, .16, trim, .08)
            else:
                front.panel(s, z, 2.19, h, dark, .05)
                if (f, b) in OCCUPIED:
                    for k in range(3):
                        if k != (f + b) % 3:
                            front.panel(s + (k - 1) * .73, z, .68, h, room, .09)
                front.box(s, z - .2, 2.45, .34, .2, trim, .13)
        if top and m.detail:
            for x in PIERS:
                front.box(at(x), z + .12, .56 if abs(x) < 4 else .5, .12, h - .24, trim, .05)
                front.panel(at(x), z + .5, .26, h - 1, grey, .13)

    # Belt below the attic storey, then the shallow surviving crown.
    slab(m, W, E, S - .24, S, FLOORS[4] - .72, FLOORS[4] - .42, trim, bottom=True)
    slab(m, W, E, S - .4, S, 25.85, 26.13, trim, bottom=True)
    slab(m, W, E, S - .78, S, 26.13, 26.45, trim, bottom=True)
    slab(m, W, E, S - .16, S, 27.55, 27.85, trim, bottom=True)
    if m.detail:
        for i in range(25):
            front.box(.22 + i * (front.length - .44) / 24, 25.9, .2, .26, .23, trim, .53)

    # Modest estimated windows on the alley and rear walls.
    alley, rear = m.wall((E, S), (E, N)), m.wall((E, N), (W, N))
    for wall, n, w, rooms in ((alley, 5, 1.25, SIDE), (rear, 3, 1.5, REAR)):
        for f, z in enumerate(FLOORS):
            for i in range(n):
                s = wall.length * (i + .7) / (n + .4)
                wall.panel(s, z + .1, w, 1.75, room if (f, i) in rooms else dark, .04)
                if m.detail:
                    wall.box(s, z - .04, w + .22, .16, .14, trim, .06)
                    wall.box(s, z + .94, w, .08, .07, frame, .05)

    # Rooftop tiers and equipment, from local laser returns.
    slab(m, -5.1, -1.95, -8.9, -4.3, ROOF, 31.6, side, plant)
    slab(m, -5.1, -.25, -4.3, -1.35, ROOF, 30.05, side, roof)
    slab(m, -5.1, -3.55, -1.35, 1.35, ROOF, 29.7, side, roof)
    slab(m, -5.1, -3.95, 1.35, 3.05, ROOF, 33.05, side, plant)
    slab(m, -1.2, .65, -5.05, -4.3, ROOF, 31.8, plant)
    slab(m, -1.1, -.05, -6.15, -5.05, ROOF, 31.35, plant)
    m.column(-4.5, 1.72, 33.05, .22, 1.15, frame, 8)
    if m.detail:
        slab(m, -4.0, -2.0, 3.45, 4.3, ROOF, 27.5, plant)
        # Coping, access door and a louvred equipment face.
        slab(m, -5.18, -1.87, -8.98, -8.84, 31.42, 31.7, trim, bottom=True)
        slab(m, -1.99, -1.85, -8.84, -5.1, 31.42, 31.7, trim, bottom=True)
        deck = m.wall((-.25, -4.3), (-.25, -1.35))
        deck.panel(1.55, ROOF + .08, .92, 2.05, frame, .04)
        south = m.wall((-5.1, -8.9), (-1.95, -8.9))
        for i in range(6):
            south.box(1.6, 28.35 + i * .36, 1.9, .1, .13, frame, .03)
