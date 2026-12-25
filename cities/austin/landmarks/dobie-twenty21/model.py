"""Dobie Twenty21 (Dobie Center) · 2021 Guadalupe Street, Austin, Texas."""
from math import cos, pi, sin
from art import (
    brick, edges, glass, lit, metal, pavers, rectangle, scale, standing_seam,
    water, window,
)

# Local axes follow the block. The tower is turned 45 degrees inside it.
PLACE = {'name': 'Dobie Twenty21',
 'at': [-97.7413327, 30.283382],
 'angle': -5,
 'group': 'building',
 'view': [4, 0, 36, 18.15, 57, -152],
 'detail': 67,
 'replace': [[0, 0, 4, 4]],
 'anchor': [9.18, -.59, 94]}

TOWER = (9.18, -.59)
DECK, ROOF, PARAPET = 7.0, 81.3, 82.05
FLOORS = 27
RISE = (ROOF-DECK)/FLOORS

BRICK = brick("ddd5c7")
COPING = "c9c1b3"
DARK = metal("38383b")
SPANDREL = metal("3d474c")
PANE = "8abfc2"
DEEP = glass("44747a")
SEAM = standing_seam("8d9a96")
MEMBRANE = "dcdad2"
CREAM = "d9d1bd"

# Half of one elevation, corner to centre: distance along it, then outward.
HALF = [(-14.5, 14.5), (-12.4, 14.5), (-12.1, 15.15), (-8.5, 15.15),
        (-8.2, 15.6), (-7, 15.6), (-4.9, 13.85), (-1.3, 13.85)]


def turn(u, v, a=pi/4):
    return TOWER[0]+u*cos(a)-v*sin(a), TOWER[1]+u*sin(a)+v*cos(a)


def shaft(middle):
    """The folded plan. 'middle' is the centre line's reach on each face."""
    ring = []
    for face in range(4):
        half = HALF+[(0, middle[face])]
        for t, d in half+[(-t, d) for t, d in HALF[:0:-1]]:
            ring.append(turn(d, t, pi/4+face*pi/2))
    return ring


def occupied(face, bay, floor):
    """A fixed scatter of lit rooms, identical at both levels of detail."""
    n = (face*7919+bay*104729+floor*1299709+face*bay*613+floor*bay*3571) & 0xffffff
    n = ((n ^ (n >> 9))*2654435761) & 0xffffffff
    return (n >> 13) % 100 < 15


def tower(m):
    # Northeast and southwest folds turn from a recess into a glazed prow.
    plain = shaft([12.95, 13.85, 12.95, 13.85])
    prow = shaft([14.85, 13.85, 14.85, 13.85])
    low, high = DECK+RISE*24, DECK+RISE*25
    m.prism(plain, DECK-.1, low, SPANDREL, cap=False)
    m.prism(plain, low, high, SPANDREL, cap=False, roof=prow)
    m.prism(prow, high, PARAPET, SPANDREL, cap=False)
    inner = scale(prow, .972, *TOWER)
    m.cap(prow, PARAPET, metal("4a5358"), holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, "8c8b86")
    m.cap(inner, ROOF, "cbc6ba")

    # Each elevation has sixteen planes. Tiny returns stay as dark seams.
    for index, wall in enumerate(m.walls(plain)):
        face, part = divmod(index, 16)
        fold = part in (7, 8)
        if part in (1, 3, 12, 14):
            continue
        sliver = part in (4, 11) and not m.detail
        if sliver:
            # These planes are 1.2 m wide, below a pixel in the overview.
            wall.panel(wall.length/2, DECK+.34, wall.length-.18, ROOF-DECK-.8, DEEP, .03)
        for floor in range(FLOORS):
            z = DECK+floor*RISE+.34
            if sliver and not occupied(face, part*3, floor):
                continue
            if fold and face in (0, 2) and floor >= 24:
                continue
            if fold:
                if not m.detail:
                    if not floor:
                        top = 24 if face in (0, 2) else FLOORS
                        wall.panel(wall.length/2, z, wall.length-.12, top*RISE-.8, DEEP, .04)
                    continue
                wall.panel(wall.length/2, z, wall.length-.12, 1.55, DEEP, .04)
                continue
            # Middle bays read narrow, wide, narrow. Broad planes hold two rooms.
            if part in (6, 9):
                cuts = [.12, .94, 1.12, 2.5, 2.68, wall.length-.1]
            elif part in (2, 5, 10, 13):
                cuts = [.09, wall.length/2-.03, wall.length/2+.03, wall.length-.09]
            else:
                cuts = [.09, wall.length-.09]
            bays = list(zip(cuts[::2], cuts[1::2]))
            lights = [occupied(face, part*3+i, floor) for i in range(len(bays))]
            vent = part in (6, 9) and floor == 14
            if vent:
                lights = [False]*len(bays)
            if not any(lights) and not vent and len(bays) == 2:
                bays, lights = [(cuts[0], cuts[-1])], [False]
            if not m.detail and not vent:
                # Far away, join neighbouring dark panes but keep every lit room.
                joined = []
                for (a, b), on in zip(bays, lights):
                    if joined and not on and not joined[-1][1]:
                        joined[-1] = ((joined[-1][0][0], b), False)
                    else:
                        joined.append(((a, b), on))
                bays, lights = zip(*joined)
            for i, ((a, b), on) in enumerate(zip(bays, lights)):
                tint = metal("a9a693") if vent and i == 1 else (window if on else glass)(PANE)
                wall.panel((a+b)/2, z, b-a, 1.55, tint, .04)
        if m.detail and part in (2, 5, 10, 13):
            wall.panel(wall.length/2, DECK, .07, ROOF-DECK, SPANDREL, .07)
    # The faceted glass prow occupies the last floors of two elevations.
    walls = m.walls(prow)
    for face in (0, 2):
        for part in (7, 8):
            wall = walls[face*16+part]
            for floor in (25, 26):
                wall.panel(wall.length/2, DECK+floor*RISE+.2, wall.length-.1,
                           2.15, glass("9fc4c6"), .04)


def drum(m, u, v, z, a, r):
    """A shrouded microwave dish, facing outward from the penthouse."""
    p, q = turn(u, v), turn(u+cos(a), v+sin(a))
    n = 14 if m.detail else 6
    tip = turn(u+1.12*cos(a), v+1.12*sin(a))
    m.beam((*p, z), (*q, z), r, "e9e4d6", n)
    m.beam((*q, z), (*tip, z), r, "f3efe4", n, .01)
    if m.detail:
        m.beam((*p, z), (*turn(u-.4*cos(a), v-.4*sin(a)), z), r, "c9c3b4", n, .15)


def rooftop(m):
    x, y = turn(-.2, .55)
    m.box(x, y, ROOF, 10.8, 10.5, 8.2, CREAM, pi/4, top="cfcabd", bottom=False)
    for u, v, w, d, h in ((0, -2.1, 2.3, 2.5, 1.5), (-1.5, 4.1, 1, 1, 1.2)):
        m.box(*turn(u, v), 89.5, w, d, h, "aeb1ad", pi/4, bottom=False)
    for u, v, z, a, r in ((-5.75, 4.3, 87.1, pi, 1.6), (-1.5, 5.95, 87.0, pi/2, 1.45),
                          (4, 5.95, 87.6, pi/2, 1.4), (-4, -4.85, 86.9, -pi/2, 1.5),
                          (3, -4.85, 84.3, -pi/2, 1.2)):
        drum(m, u, v, z, a, r)
    # Whip antennas and the warning light define the highest survey returns.
    for u, v, z, top in ((4.5, 0, 89.5, 92.3), (-4.3, -3.3, 89.5, 91.9),
                         (-10.5, -4.5, ROOF, 84.6)):
        m.beam((*turn(u, v), z), (*turn(u, v), top), .09, "d5d3ca", 4 if m.detail else 3)
    m.column(*turn(4.5, 0), 92.3, .17, .34, lit("ff5548"), 6)
    for u, v in ((-9, 9), (9, 9), (9, -9), (-9, -9)):
        m.box(*turn(u, v), ROOF, 1.5, 1, 1.35, "b4b6b1", pi/4, bottom=False)
    if m.detail:
        for u, v in ((-13.6, 11.5), (-13.6, 13), (13.6, 11.5), (13.6, 13),
                     (-13.6, -12.2), (13.6, -12.2)):
            m.box(*turn(u, v), ROOF, .3, .3, 2.05, "d8d7d0", pi/4, bottom=False)
        for z in (83.9, 86.4):
            for wall in m.walls(rectangle(x, y, 10.8, 10.5, pi/4)):
                wall.panel(wall.length/2, z, wall.length, .12, "bcb39e", .03)


def shed(m, x0, x1, y0, y1, a, b, base):
    """A single-pitch roof between x0 (height a) and x1 (height b)."""
    m.quad((x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a), SEAM)
    m.quad((x0, y0, base), (x1, y0, base), (x1, y0, b), (x0, y0, a), BRICK)
    m.quad((x1, y1, base), (x0, y1, base), (x0, y1, a), (x1, y1, b), BRICK)
    m.quad((x1, y0, base), (x1, y1, base), (x1, y1, b), (x1, y0, b), BRICK)
    m.quad((x0, y1, base), (x0, y0, base), (x0, y0, a), (x0, y1, a), BRICK)


BLOCK = [(-39.2, -31.4), (39.2, -31.4), (41.8, -28.3), (41.8, 5.4), (32, 5.4),
         (32, 13.5), (41.8, 13.5), (41.8, 27.7), (37.4, 32.5), (.4, 32.5),
         (.4, 29.8), (-1.1, 25.8), (-8.3, 25.8), (-8.2, 32.3), (-37.2, 32.3),
         (-41.2, 27.8), (-41.2, -25.8), (-39.2, -25.8)]
WEST = [(-39.2, -31.4), (-9.3, -31.4), (-9.3, -18.7), (-14, -18.7), (-14, -14.5),
        (-18.3, -14.5), (-18.3, -10.3), (-23.5, -10.3), (-23.5, -4.8), (-27.5, -4.8),
        (-27.5, 0), (-32.3, 0), (-32.3, 6), (-33.5, 6), (-33.5, 14), (-27.2, 14),
        (-27.2, 22), (-39.2, 22)]


def podium(m):
    m.prism(BLOCK, -3, DECK, BRICK, cap=pavers("c5bfb2"))
    m.prism([(-18, 6), (-8.4, 15.5), (-8.2, 32.3), (-25, 32.3), (-25, 12)],
            DECK, 9, BRICK, cap=pavers("cfc8ba"))
    m.prism([(-41.2, 22), (-25, 22), (-25, 32.3), (-37.2, 32.3), (-41.2, 27.8)],
            DECK, 8.3, BRICK, cap=MEMBRANE)
    m.box(-31.1, 30.85, 8.3, 12.2, 2.9, 3, BRICK, top=SEAM, bottom=False)
    m.prism(WEST, DECK, 11.45, BRICK, cap=MEMBRANE)
    # Pitched skylines along Guadalupe, separated by a low roof over the entry.
    shed(m, -36.1, -41.2, 22, -7.5, 13.4, 11, DECK)
    shed(m, -35.4, -41.2, -13.5, -25.6, 14.1, 11, DECK)
    # Six pitched bays step diagonally around the foot of the tower.
    for x, w, y0, y1, high, low in (
            (-33.5, 6.9, 6, 14, 12.4, 9.6), (-32.3, 9.4, 0, 6, 13.1, 9.8),
            (-27.5, 9.4, -4.8, 0, 13.1, 9.7), (-23.5, 10.4, -10.3, -4.8, 13.1, 9.5),
            (-18.3, 9.3, -14.5, -10.3, 13.1, 10), (-14, 9.6, -18.7, -14.5, 13.1, 9.8)):
        shed(m, x, x+w, y0, y1, high, low, DECK)
    # The last bay turns a valley into the long roof above the south wall.
    a, b, c, d = (-9.3, -31.4), (0, -22.8), (0, -18.7), (-9.3, -18.7)
    e, f = (27, -31.4), (27, -22.8)
    m.tri((*a, 13.1), (*b, 9.7), (*d, 13.1), SEAM)
    m.tri((*b, 9.7), (*c, 9.7), (*d, 13.1), SEAM)
    m.quad((*a, 13.1), (*e, 13.1), (*f, 9.7), (*b, 9.7), SEAM)
    for p, q, u, v in ((a, e, 13.1, 13.1), (f, b, 9.7, 9.7), (b, c, 9.7, 9.7),
                       (c, d, 9.7, 13.1), (d, a, 13.1, 13.1), (e, f, 13.1, 9.7)):
        m.quad((*p, DECK), (*q, DECK), (*q, v), (*p, u), BRICK)
    # Plant rooms, the cooling enclosure and the stair on Whitis.
    m.box(-21, -17.4, 11.45, 7.1, 6.2, 3.05, "d2cabb", top="c4bfb4", bottom=False)
    m.box(32.2, -26.95, DECK, 10.4, 8.9, 6.4, BRICK, top="8a8b88", bottom=False)
    m.prism([(37.4, -31.4), (39.2, -31.4), (41.8, -28.3), (41.8, -22), (37.4, -22)],
            DECK, 12, BRICK, cap=MEMBRANE)
    for y in (-29.4, -26.9, -24.4):
        m.column(33.4, y, 13.4, 1.05, .5, "a9adaa", 12 if m.detail else 4, cap="5b5f60")
    for x, y in ((-21, -26), (-13, -26), (-31, -20), (-31, -4)):
        m.box(x, y, 11.45, 2.1, 1.7, 1.1, "b7b9b4", bottom=False)
    if m.detail:
        for w in m.walls(BLOCK):
            w.panel(w.length/2, DECK-.32, w.length, .32, COPING, .06)


def openings(m, wall, places, z, w, h, tint, frame=True):
    """Deep dark slots in the masonry, optionally with a slim head."""
    for s in places:
        wall.panel(s, z, w, h, tint(s) if callable(tint) else tint, .05)
        if m.detail and frame:
            wall.panel(s, z+h, w+.16, .16, COPING, .09)
            wall.panel(s-w/2, z, .13, h, "aaa294", .08)


def street(m):
    walls = m.walls(BLOCK)
    shop = glass("37494f")
    # 21st Street: four upper slots over four square lights, and a tall niche.
    north = walls[8]
    openings(m, north, (2.6,), 1.2, 2, 4.5, DARK)
    openings(m, north, (6.4, 8.9, 11.4, 13.9), 3.2, 1.55, 2.7, shop)
    openings(m, north, (6.4, 8.9, 11.4, 13.9), 1.25, 1.55, 1, window("5a6868"))
    openings(m, north, (22, 25, 28, 31), 1.3, 2.1, 3.7,
             lambda s: window("8b9488") if s in (22, 31) else shop)
    # Whitis Avenue has tall narrow windows beside the corner entrance.
    openings(m, walls[6], (3, 5.4, 8.1, 10.8), .5, 1.3, 5.1,
             lambda s: window("7e928f") if s == 5.4 else shop)
    openings(m, walls[2], [3+4.2*i for i in range(7)], 2.3, 2.7, 1.5, DARK)
    # The recessed garage court opens from Whitis.
    openings(m, walls[4], (4.05,), -.6, 6, 3.5, DARK, False)
    m.light(33.8, 9.5, 2.8, 6, "ffd79d")
    # The south wall is almost blank above the neighbouring lot.
    openings(m, walls[0], (52, 58, 64, 70), 2.6, 3.2, 1.3, DARK)
    # Guadalupe shopfronts sit below brick piers and the pitched roofs.
    west = walls[15]
    for i in range(10):
        s = 4+5.1*i
        bright = i in (1, 4, 5, 8)
        west.panel(s, -.9, 3.9, 3.5, window("9aa89f") if bright else shop, .05)
        west.panel(s, 3.7, 2.6, 2.3, shop, .05)
        if m.detail:
            west.box(s, 2.75, 4.2, 1.1, .16, DARK, .5)

        if m.detail:
            west.panel(s, -.9, .09, 3.5, DARK, .09)
            for side in (-1, 1):
                west.box(s+side*2.55, -2, .5, .3, 9, BRICK, .12)
    for s in (9, 29, 45):
        m.light(*west.xy(s, 2), 1.3, 7, "ffd49b")
    northwest = walls[13]
    openings(m, northwest, (3, 6.4, 9.8, 20, 23.4), 1.6, 1.9, 4, shop)
    openings(m, walls[14], (3,), -.2, 3, 3.6, window("b0ab94"))
    # Steps climb to an upper arcade in the gap between the two north blocks.
    m.box(-4.7, 28.2, -1, 6.6, 4.7, 2.4, "b8b0a3", bottom=False)
    for i in range(7 if m.detail else 1):
        h = 2.1-(.3 if m.detail else 1.05)*i
        m.box(-4.7, 30.75+(.4 if m.detail else 1.3)*i, -1, 4.5, .42 if m.detail else 1.3,
              h, "aaa295", bottom=False)
    back = walls[11]
    back.panel(3.6, 1.45, 5.6, 2.6, window("a3aa9e"), .05)
    back.box(3.6, 4.3, 7, 1.8, .22, DARK, .85)
    m.light(-4.7, 28.5, 3.7, 6, "ffc887")


def corner(m):
    """The canopied market entrance and dark trellis at 21st and Whitis."""
    f = m.walls(BLOCK)[7]
    mid = f.length/2
    f.panel(mid, .1, 2.5, 2.5, window("8c9488"), .05)
    f.panel(mid, 3.75, 1.1, 2.2, glass("45595c"), .05)
    f.box(mid, 3.2, 5.6, 1.7, .22, DARK, .8)
    m.light(*f.xy(mid, 1.4), 2.8, 6, "ffd093", True)
    for side in (-1, 1):
        f.box(mid+side*2.35, -.4, 1.9, .9, 1.25, BRICK, .5, top="71895a")
    # The screen follows the clipped corner and folds onto both streets.
    path = [(41.95, 21.5), (41.95, 27.75), (37.45, 32.65), (31, 32.65)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        n = max(2, round(w.length/(1.05 if m.detail else 4.5)))
        for i in range(n+1):
            if m.detail:
                w.box(w.length*i/n, 5.5, .12, .12, 5.6, DARK)
            else:
                m.beam(w.pt(w.length*i/n, 5.5), w.pt(w.length*i/n, 11.1), .1, DARK, 3)
        for z in ((5.5, 6.9, 8.3, 9.7, 11) if m.detail else (5.5, 8.3)):
            if m.detail:
                w.box(w.length/2, z, w.length, .1, .1, DARK)
            else:
                m.beam(w.pt(0, z), w.pt(w.length, z), .08, DARK, 3)
        for out, extra in ((.75, .25), (-1.6, -.35)):
            if m.detail:
                w.box(w.length/2, 11.12, w.length+2*extra, .16, .2, DARK, out)
            else:
                m.beam(w.pt(-extra, 11.22, out), w.pt(w.length+extra, 11.22, out), .13, DARK, 3)
        for i in range(n+1):
            if m.detail:
                w.box(w.length*i/n, 11.32, .14, 2.9, .13, DARK, -.42)
            else:
                s = w.length*i/n
                m.quad(w.pt(s-.1, 11.35, 1), w.pt(s+.1, 11.35, 1),
                       w.pt(s+.1, 11.35, -1.8), w.pt(s-.1, 11.35, -1.8), DARK)


def terraces(m):
    # Artificial lawn on the northeast roof, with a diagonal paved edge.
    m.prism([(3, 22), (26.5, 18.8), (39.6, 18.8), (39.6, 27), (36.4, 30.7), (3, 30.7)],
            DECK, DECK+.1, "6c9a55")
    # The pool deck fills the northwest corner above 21st Street.
    m.box(-18.1, 18, 9, 7.2, 13, .12, "e8e1d2", bottom=False)
    m.box(-18.1, 18, 9.12, 5.8, 11.6, .05, water("58b8d2"), bottom=False)
    m.light(-18.1, 18, 10, 9, "73d8ea")
    for x, y, h in ((38.4, 20.8, 4.8), (5, 29.4, 4.5), (-10.2, 30.2, 3.7), (-10.2, 17.8, 3.5)):
        z = DECK if x > 0 else 9
        m.box(x, y, z, 1.7, 1.7, .75, DARK, top="6b8150")
        m.tree(x, y, z+.7, h, "oak")
    rails = [([(41.6, 13.7), (41.6, 21.4)], DECK), ([(30.9, 32.3), (.6, 32.3)], DECK),
             ([(41.6, -21.8), (41.6, 5.2), (32, 5.2)], DECK),
             ([(-8.5, 15.7), (-8.5, 32.1), (-24.8, 32.1)], 9)]
    for path, z in rails:
        if m.detail:
            for h in (.55, 1.1):
                m.rail([(*p, z+h) for p in path], .05, "e4e1d8", 4)
            for a, b in zip(path, path[1:]):
                w = m.wall(a, b)
                n = max(1, round(w.length/2.4))
                for i in range(n+1):
                    m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+1.1), .045, "e4e1d8", 4)
    if m.detail:
        for i in range(5):
            for x in (-22.8, -13.4):
                m.box(x, 13.4+i*2.3, 9, 1.8, .7, .38, "f2eee2", bottom=False)
        for i, x in enumerate((9, 14, 19, 24, 29, 34)):
            m.box(x, 25+i % 2*2.6, DECK+.1, 1.5, 1.5, .5, "d48445", .4*i, bottom=False)


def build(m):
    podium(m)
    street(m)
    corner(m)
    terraces(m)
    tower(m)
    rooftop(m)
