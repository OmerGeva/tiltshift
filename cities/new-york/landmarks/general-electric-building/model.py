"""570 Lexington. East is the avenue, north is 51st Street in this frame."""
from math import sin, cos, pi
from art import brick, glass, window, metal, lit

PLACE = dict(name="General Electric Building", at=[-73.97246, 40.75709],
             angle=-29.2, group="tower", replace=[[.8, .25, 7, 7]], detail=45,
             view=[1, -2, 100, 17.39, 49, -125], anchor=[1, -2, 196])

clay = brick("ce9167")
buff = brick("e3b083")
stone = "f6d9ae"
bronze = metal("745042")
pane = glass("415066")
gold = lit("ffbb59")
slate = "897a71"


def bays(m, wall, n, lo, hi, floors, seed, shaft=False):
    pitch = wall.length / n
    step = (hi - lo) / floors
    for i in range(n):
        s = pitch * (i + .5)
        if shaft and n == 4:
            s += -.27 if i < 2 else .27
        w = min(2.05, pitch * .61)
        if m.detail:
            wall.panel(s, lo, w + .28, hi-lo-.18, brick("b87554"), .05)
            wall.panel(s, lo, w, hi-lo-.24, "c68e69", .10)
        elif not shaft:
            wall.panel(s, lo+.52, w, (floors-.42)*step, pane, .07)
        for j in range(floors):
            z = lo + step*j + .52
            occupied = (i*13 + j*7 + seed*11 + i*j*3 + j*j) % 23 < 5
            if not (occupied or m.detail or shaft):
                continue
            wall.panel(s, z, w, step*.58, window("786657") if occupied else pane, .16)
            if m.detail and shaft:
                wall.panel(s, z, .11, step*.58, bronze, .22)
        if m.detail and i and n > 1:
            width = .85 if i*2 == n else .42
            wall.box(i*pitch, lo, width, .68, hi-lo, buff, .04)


def pin(m, x, y, z, r, tip):
    sides = 6 if m.detail else 4
    m.column(x, y, z, r, (tip-z)*.68, stone, sides, r*.73, cap=False)
    m.column(x, y, z+(tip-z)*.68, r*.73, (tip-z)*.32, gold, sides, .035)


def coronet(m, ring):
    # Four high arches, backed by a smaller, open octagonal lantern.
    for i, wall in enumerate(m.walls(ring)):
        c = wall.length/2
        if i % 2:
            pin(m, *wall.xy(c), 180, .84, 187)
            continue
        for side in (-1, 1):
            def arc(t):
                return wall.pt(c+side*(c-.45)*cos(t), 172+5.8*sin(t), .52)
            if m.detail:
                for k in range(6):
                    m.beam(arc(k*pi/12), arc((k+1)*pi/12), .34, stone, 5)
            pin(m, *wall.xy(c+side*(c-.42)), 179.9, .64, 185)
        wall.box(c, 157, 1.04, 1.1, 24, stone)
        pin(m, *wall.xy(c), 181, .86, 189)
    inner = [(1+(x-1)*.66, -2.2+(y+2.2)*.66) for x, y in ring]
    for i, wall in enumerate(m.walls(inner)):
        pin(m, *wall.a, 180, 1.02, 193)
        c = wall.length/2
        if i % 2 == 0:
            pin(m, *wall.xy(c), 180, .8, 196)
        count = 3 if m.detail else 2
        for j in range(count):
            z = 180+j*12/count
            for sign in (1, -1):
                m.beam(wall.pt(c-sign*c, z), wall.pt(c+sign*c, z+12/count),
                       .26, gold if sign == 1 else stone, 4)


def build(m):
    # Rounded retail corner and the shallow jog at the party wall.
    base = [(-3.7,-16.8), (26.9,-16.8)]
    base += [(23+3.9*cos(i*pi/8), 13.2+3.9*sin(i*pi/8)) for i in range(5)]
    base += [(-26.7,17.1), (-26.7,-14.2), (-3.7,-14.2)]
    m.prism(base, 0, 6.5, "9e6652", cap=False)
    m.prism(base, 6.5, 47.2, clay, cap=slate)
    for i, wall in enumerate(m.walls(base)):
        if wall.length < 3:
            if i != 9:
                wall.panel(wall.length/2, .6, 1.27, 5, pane)
                if i in (2, 4):
                    bays(m, wall, 1, 6.5, 47.2, 11, i)
            continue
        n = round(wall.length/3)
        bays(m, wall, n, 6.5, 47.2, 11, i)
        wall.panel(wall.length/2, 5.9, wall.length, .5, stone)
        for j in range(n):
            s = (j+.5)*wall.length/n
            wall.panel(s, .4, 2.35, 5.1, pane, .08)
            if m.detail:
                wall.panel(s, 4, 2.4, .22, bronze, .16)
        if i == 1:
            wall.box(14.5, 0, 6.6, .8, 8.5, bronze)
            wall.panel(14.5, .1, 5.5, 7.7, glass("293746"), .48)
            for s in (12, 13.7, 15.3, 17):
                wall.panel(s, .1, .14, 7.9, stone, .55)
            wall.box(14.5, 4.6, 6.4, 2.8, .35, metal("c69b60"))

    # Stepping shoulders and projecting bays on the two street fronts.
    lo = 47.2
    for k, (west, east, north, hi) in enumerate([
            (-19.6,24,13.7,58), (-19.6,21.4,11.1,68.9),
            (-19.6,18.9,8.5,79.8), (-19.5,16.3,7.6,90)]):
        tier = [(-3.7,-16.8), (east,-16.8), (east,north-3),
                (east-3,north), (west,north), (west,-14.2), (-3.7,-14.2)]
        m.prism(tier, lo, hi, clay, cap=slate)
        for i, wall in enumerate(m.walls(tier)):
            if wall.length < 3:
                continue
            bays(m, wall, round(wall.length/3), lo, hi, 3, i+7*k)
            if m.detail:
                wall.panel(wall.length/2, hi-.39, wall.length, .33, stone, .24)
        if k < 3:
            for a, b in [((east+2.42,-5.5),(east+2.42,.7)),
                         ((4.2,north+2.42),(-2,north+2.42))]:
                w = m.wall(a,b)
                foot = [a,b,w.xy(6.2,-2.6),w.xy(0,-2.6)]
                m.prism(foot, lo, lo+7, buff, cap=False)
                bays(m, w, 2, lo, lo+7, 2, k+31)
                m.prism(foot, lo+7, lo+10, buff,
                        roof=[w.xy(s,d) for s,d in ((2.8,-1),(3.4,-1),(3.4,-2),(2.8,-2))])
        lo = hi

    shaft = [(-4.5,-11.5),(6.7,-11.5),(10.7,-7.5),(10.7,3.4),
             (6.7,7.4),(-4.5,7.4),(-8.5,3.4),(-8.5,-7.5)]
    m.prism(shaft, 90, 180, buff, cap=slate)
    for i, w in enumerate(m.walls(shaft)):
        n = 1 if i%2 else 4
        bays(m, w, n, 90, 175, 24, i+29, True)
        for s in (.55, w.length-.55):
            w.box(s, 90, .72, .74, 90, clay)
        if m.detail:
            w.panel(w.length/2, 179.2, w.length, .52, stone, .43)
    coronet(m, shaft)
