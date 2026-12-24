"""A slim banded slab with ribbed ends, a pool deck and a tall glass crown."""
from math import cos, pi, sin, tau
from art import circle, glass, pavers, warm, water, window

PLACE = dict(name="The Everly", at=[-73.97883003, 40.68945021], angle=6.038,
             group="tower", order=132, detail=60, view=[2.8, -11, 100.4, 17.03, 52.0, -56],
             anchor=[2.8, 0, 185.9], replace=[[0.28, -4.1, 9, 9]])

SITE = [(-13.4, -34.3), (14.4, -34.3), (15.5, 29.7), (10.9, 30.1), (7.7, 11.1), (-4.5, 11.1),
        (-1.4, 32.4), (-12.5, 34.3), (-15.8, 14.4), (-13.5, 14.4)]

PODIUM, DECK, TOP = 12, 167.4, 185.93
WEST, EAST, SOUTH, STEP, NORTH = -6.5, 12.1, -33.4, -9.4, 10.8
FLOORS = 47
FLOOR = (DECK-PODIUM)/FLOORS
PALE, FRAME, RIB, SHADE = "e3e2da", "91a3aa", "d5d2c7", "a9aeab"
PANE, CROWN = glass("83a8b8"), glass("a0c2c8")


def chance(*key):
    """A repeatable value from 0 to 1 for a room."""
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n % 997)/997


def podium(m):
    m.prism(SITE, -3.4, PODIUM, "d9dad3", pavers("cfc9bc"))
    for i, w in enumerate(m.walls(SITE)):
        if i == 0:
            continue  # The south wall adjoins a low neighbour.
        street = i in (1, 2, 6)
        n = max(1, round(w.length/5.4))
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            on = chance(i, j, 3)
            if street:
                w.panel(s, .35, step-.9, 4.75, warm("5c7683") if on < .5 else glass("587482"), .15)
                w.panel(s, 6.05, step-.9, 4.75, window("6b8794") if on > .8 else glass("6b8b99"), .15)
            elif w.length > 8:
                w.panel(s, 6.3, step*.55, 3.6, glass("6b8794"), .15)
            if m.detail and street:
                for t in (-1, 1):
                    w.panel(s+t*(step-.9)/6, .35, .12, 10.45, FRAME, .3)
        if street:
            for j in range(n+1):
                w.box(min(max(j*step, .4), w.length-.4), 0, .8, .5, PODIUM-.6, PALE, .2)
        if m.detail or street:
            w.box(w.length/2, PODIUM-.6, w.length+.3, .55, 1.3, PALE, .1)
    if not m.detail:
        return
    # Private terraces along Ashland Place are separated by low curved screens.
    wall = m.wall(SITE[1], SITE[2])
    for j in range(1, 8):
        s = 1+j*5.5
        path = [wall.xy(s+.9*sin(pi*k/4), -.5-2.5*k/4) for k in range(5)]
        for a, b in zip(path, path[1:]):
            m.wall(a, b).box(.33, PODIUM, .72, .16, 1.5, "eceae2")
        wall.box(s+2.9, PODIUM, 3, .7, .85, "76906a", -.75)
    for x, y in ((12.6, 16), (12.9, 21), (13.2, 26), (-9, 18), (-7, 24), (-9.6, 7), (-9.9, -8), (-9.6, -23)):
        m.box(x, y, PODIUM, 2.2, 2.2, .55, "bdb8aa", top="76906a")
        m.tree(x, y, PODIUM+.5, 3.2, "oak")


def rooms(m, w, side, start, end, count):
    """Keep the same occupied homes in both meshes."""
    step = (end-start)/count
    for f in range(FLOORS):
        for j in range(count):
            v = chance(side, f, j)
            if v > .17:
                continue
            half = chance(side, j, f, 5) < .4
            width = step*(.5 if half else 1)-.12
            w.panel(start+step*(j+(.25 if half else .5)), PODIUM+f*FLOOR+.3, width, FLOOR-.6,
                    window("7a98a5") if v < .10 else warm("7a98a5"), .15)


def shaft(m):
    plan = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.prism(plan, PODIUM, DECK, PANE, pavers("ddd6c8"))
    for i, w in enumerate(m.walls(plan)):
        L = w.length
        if i % 2:
            rooms(m, w, i, 0, L, 15)
            spans = [(0, L)]
        else:
            spans = [(0, 3.4), (L-3.4, L)]
            for a, b in spans:
                rooms(m, w, i*10+round(a), a, b, 1)
            # A full-height metal screen fills the narrow end between glass corners.
            w.box(L/2, PODIUM, L-6.8, .5, DECK-PODIUM, SHADE, .15)
            ribs = 11 if m.detail else 6
            for j in range(ribs):
                w.box(3.4+(L-6.8)*(j+.5)/ribs, PODIUM, (L-6.8)/ribs*.56, .42,
                      DECK-PODIUM, RIB, .6)
        for a, b in spans:
            for f in range(FLOORS+1):
                w.panel((a+b)/2, PODIUM+f*FLOOR-(.3 if f else 0), b-a,
                        .3 if f in (0, FLOORS) else .6, PALE, .46)
            if m.detail:
                n = round((b-a)/1.47)
                for j in range(n+1):
                    s = a+.07+(b-a-.14)*j/n
                    w.panel(s, PODIUM, .17, DECK-PODIUM, FRAME, .3)
    # Broad piers mark the taller north half and continue through the crown.
    for i in (1, 3):
        w = m.wall(plan[i], plan[(i+1) % 4])
        for j in range(5):
            y = STEP+.4+j*3.35
            s = y-SOUTH if i == 1 else NORTH-y
            w.panel(s, PODIUM, .85, DECK+9.2-PODIUM, PALE, .62)


def crown(m):
    plan = [(WEST, STEP), (EAST, STEP), (EAST, NORTH), (WEST, NORTH)]
    roof = TOP-1.35
    m.prism(plan, DECK, roof, CROWN, "cfd2cd")
    levels = [DECK, DECK+4.6, DECK+9.2, DECK+13.8, TOP]
    for i, w in enumerate(m.walls(plan)):
        L = w.length
        w.box(L/2, roof, L, .3, TOP-roof-.3, CROWN, -.15)
        w.box(L/2, TOP-.35, L+1.1, 1.1, .35, PALE, .05)
        for z in levels[1:-1]:
            w.panel(L/2, z-.3, L, .6, PALE, .46)
        for s in (.3, L-.3):
            w.panel(s, DECK, .6, TOP-DECK-.35, PALE, .55)
        # The lounge is occupied in separate bays. The plant levels stay dark.
        for j in range(5):
            if chance(i, j, 29) < .44:
                w.panel(L*(j+.5)/5, DECK+.35, L/5-.95, 3.85, warm("86a5ad"), .15)
        if i == 0:
            for j in range(1, 4):
                w.panel(L*j/4, DECK, .8, 9.2, PALE, .62)
        if m.detail:
            n = round(L/1.47)
            for j in range(1, n):
                w.panel(L*j/n, DECK, .17, TOP-DECK-.35, FRAME, .3)
    # Low plant remains behind the parapet, below the surveyed roof height.
    m.box(2.8, 1, roof, 9, 11, .75, "b2b8b7", top="c3c8c5")
    if m.detail:
        for y in (-2.2, 1, 4.2):
            m.column(2.8, y, roof+.75, 1.15, .2, "65747b", 12)


def pool(m):
    plan = [(WEST, STEP), (WEST, SOUTH), (EAST, SOUTH), (EAST, STEP)]
    for a, b in zip(plan, plan[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .35, 1.15, PALE, -.175)
    n = 28 if m.detail else 14

    def outline(grow):
        ring = []
        for k in range(n):
            t = tau*k/n
            x, y = (3.1+grow)*cos(t), (6.4+grow)*sin(t)
            ring.append((4.6+x+.8*cos(pi*y/6.4), -22.6+y))
        return ring
    m.prism(outline(.55), DECK, DECK+.16, "f1ede2")
    m.cap(outline(0), DECK+.26, water("4fb9d6"))
    m.column(-1.8, -13.6, DECK, 1.75, .3, "f1ede2", 12)
    m.cap(circle(-1.8, -13.6, 1.35, 12), DECK+.4, water("6cc9dc"))
    # Planting follows the west and south edges.
    m.box(-5.3, -22, DECK, 1.4, 20, .8, "aaa99f", top="718e60")
    m.box(3.2, -32.3, DECK, 14, 1.2, .8, "aaa99f", top="718e60")
    if not m.detail:
        return
    for x, y, h in ((-5.2, -31.6, 4), (-5.2, -25, 3.3), (-5.2, -18, 3.6),
                    (1, -32.2, 3.2), (9.6, -32.1, 3.8), (10.4, -11.4, 2.8)):
        m.tree(x, y, DECK+.7, h, "oak")
    for j in range(6):
        for x, y, a in ((-2.2, -30+j*2.3, 0), (1.6+j*1.45, -12.4, pi/2)):
            m.box(x, y, DECK, 1.9, .75, .38, "f5f2ea", a)
            m.box(x-.75*cos(a), y+.75*sin(a), DECK+.38, .4, .75, .5, "f5f2ea", a)


def build(m):
    podium(m)
    shaft(m)
    crown(m)
    pool(m)
