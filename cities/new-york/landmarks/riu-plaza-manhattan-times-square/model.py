"""West 47th Street hotel, with the street along local -Y."""
from random import Random

from art import glass, metal, window, warm

PLACE = dict(name="Hotel Riu Plaza Manhattan Times Square",
             at=[-73.98339089, 40.75894675], angle=-29, group="building",
             view=[0, 0, 81, 17.64, 59, 7], detail=100,
             replace=[[0, 0, 36.5, 30.9]])

silver = metal("c9cdd1")
slate = metal("465361")
panes = [glass(c) for c in ("59788e", "7391a4", "638297", "496a82")]
occupied = window("819ba8")


def podium(m):
    m.box(0, 0, 0, 36.6, 31.1, 23, silver)
    street = m.wall((-18.3, -15.55), (18.3, -15.55))
    street.panel(18.3, 0, 35, 5.4, slate)
    street.panel(18.3, 5.6, 34.5, 10.2, metal("384358"))
    for i in range(14):
        s = 1.4 + (i+.5)*33.8/14
        street.panel(s, .2, 2.25, 4.8, warm("927b65") if 5 <= i <= 8 else panes[3], .12)
        street.panel(s, 16.2, 2.29, 3.25, occupied if i % 3 == 1 else panes[2])
        street.panel(s, 19.7, 2.29, 2.7, slate if i % 4 else panes[0])
    street.box(18.3, 4.35, 11, 3, .48, slate, 1.45)
    if m.detail:
        street.box(18.3, 4.23, 10.7, .16, .12, warm("ffe2af"), 2.8)
        for i in range(4):
            street.panel(3.8, .45+i, 4.5, .08, slate, .21)
        for x in (-12, 12):
            m.box(x, 13, 23, 7, 3, 1.3, slate)
            for j in range(3):
                m.column(x+2*j-2, 13, 24.3, .84, .22, silver, 10)


def tier(m, start, count, width, front, back):
    z = 23 + start*3
    depth = back-front
    h = 3*count
    m.box(0, (front+back)/2, z, width, depth, h, silver, bottom=False)
    r = width/2
    ring = [(-r, front), (r, front), (r, back), (-r, back)]
    for side, wall in enumerate(m.walls(ring)):
        # Below the shoulder the front half of each return is blind metal.
        blind = 11 if not start and side % 2 else 0
        left = blind if side == 1 else 0
        span = wall.length-blind
        n = round(span/3.25)
        pitch = span/n
        center = left + span/2
        wall.panel(center, z, span, h, slate, .06)
        rooms = Random(100*start + side)
        for i in range(count):
            sill = z+3*i
            wall.panel(center, sill+.12, span, 2.55, panes[0], .13)
            if m.detail:
                wall.box(center, sill+2.7, span, .42, .25, silver, .15)
            for bay in range(n):
                key = rooms.randrange(100)
                if key < 18 or m.detail:
                    wall.panel(left+(bay+.5)*pitch, sill+.21, pitch-.21, 2.35,
                               occupied if key < 18 else panes[key % 4], .2)
        if m.detail:
            for bay in range(1, n):
                wall.panel(left+bay*pitch, z, .11, h, silver, .25)
                if side == 0 and not start and bay in (2, n-2):
                    wall.box(left+bay*pitch, z, .18, .85, 42, slate, .48)
            if blind:
                for j in range(1, 6):
                    wall.panel((0 if left else span)+j*blind/6, z, .06, h, metal("99a6af"), .08)


def build(m):
    podium(m)
    tier(m, 0, 26, 29.6, -10.8, 12)
    tier(m, 26, 11, 29.6, -7, 12)
    tier(m, 37, 5, 24, -4, 12)
    m.box(0, 4, 149, 24, 16, 6.5, silver, bottom=False)
    m.box(0, 4, 155.5, 23.95, 15.95, .45, slate, bottom=False)
    m.box(0, 4, 155.95, 24.35, 16.35, .45, silver, bottom=False)
    m.box(1, 5, 156.4, 16, 9, 2.1, metal("939fa7"))
    if m.detail:
        for wall in m.walls([(-12,-4), (12,-4), (12,12), (-12,12)]):
            wall.panel(wall.length/2, 150, wall.length-2, 4.6, metal("98a8b1"), .1)
            for i in range(1, int(wall.length)):
                wall.panel(i, 150, .26, 4.6, silver, .19)
