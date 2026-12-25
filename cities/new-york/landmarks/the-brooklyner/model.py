"""A thin slab of staggered red and tan panels between bare concrete ends.

The street front steps up to a cedar tank. A concrete core climbs the rear.
"""
from zlib import crc32
from art import glass, rectangle, warm, window

PLACE = dict(name="The Brooklyner", at=[-73.98595396, 40.69275266], angle=-1.599,
             group="tower", order=138, detail=84, view=[-3, 0, 84, 17.4, 57, 106],
             anchor=[-2, 0, 159.7], replace=[[0.14, -0.14, 9, 9]])

# Surveyed limits of the slab, its street terrace and the levels of the roof.
W, E, S, N = -10.65, 5.86, -23.48, 23.3
FRONT, REAR = -15.19, 15.59
BASE, TERRACE, ROOF, STEP, PLANT, TOP = 12.17, 20.61, 148.35, 151.41, 154.42, 159.67
FLOORS = 44
H = (ROOF-TERRACE)/FLOORS

PANE, NIGHT = "7f98a8", "8299a7"
CONCRETE, JOINT, COPING = "c0b9aa", "a39b8c", "d6ccb9"
LOUVER, MULLION, SLAB = "49302d", "6b747a", "c3a98a"
REDS = ["8a453d", "934c43", "9d564b", "a86257"]
TANS = ["9d8067", "a88b70", "b4977b", "c0a588"]
# G window, L window above a dark cooling grille, R red panel, T tan panel.
WEAVE = ["LGGRTLGRGT", "GRGLGRRGLT", "TLGGRTLGRG", "TGRGLGRRGL"]


def chance(*key):
    return crc32(repr(key).encode())/2**32


def runs(cells):
    """Join equal neighbours into (value, first, last) spans."""
    start = 0
    for i in range(1, len(cells)+1):
        if i == len(cells) or cells[i] != cells[start]:
            yield cells[start], start, i
            start = i


def room(m, w, x, z, width, height, key, out=.2, odds=.17):
    """Light the same rooms at both scales. Close up the mullions cross them."""
    v = chance(*key)
    if v < odds:
        w.panel(x, z, width, height, (warm if v < odds*.6 else window)(NIGHT), out)


def weave(m, w, z, floors, h, seed, clear=(), first=0):
    """One quad per run of panels, staggered from one storey to the next."""
    n = round(w.length/1.115)
    u = w.length/n
    glazed = {i % n for i in clear}
    each = 1 if m.detail else 2
    for j in range(0, floors, each):
        tone = min(3, (j+first)*4//FLOORS)
        row = WEAVE[(j//each+first) % 4]
        cells = ["G" if i in glazed else row[(i+seed) % 10] for i in range(n)]
        tall = h*min(each, floors-j)
        for kind, a, b in runs(cells):
            x, width = (a+b)*u/2, (b-a)*u
            if kind in "RT":
                w.panel(x, z+j*h, width, tall, (REDS if kind == "R" else TANS)[tone], .1)
            elif kind == "L" and m.detail:
                w.panel(x, z+j*h+.28, width, h*.29, LOUVER, .1)
        if m.detail:
            w.panel(w.length/2, z+j*h, w.length, .27, SLAB, .16)
    for j in range(floors):
        row = WEAVE[(j+first) % 4]
        cells = ["G" if i in glazed or row[(i+seed) % 10] in "GL" else "" for i in range(n)]
        for kind, a, b in runs(cells):
            if kind:
                b = min(b, a+3)
                room(m, w, (a+b)*u/2, z+j*h+h*.4, (b-a)*u-.16, h*.52,
                     (seed, j, a), .045 if m.detail else .2)
    if m.detail:
        for i in range(n+1):
            w.panel(min(w.length-.04, max(.04, i*u)), z, .08, floors*h, MULLION, .075)


def roof(m, ring, inner, z, deck, wall=CONCRETE):
    """A coped parapet around a sunken deck."""
    m.cap(ring, z, COPING, [inner])
    m.sides(inner, z-.85, inner, z, wall)
    m.cap(inner, z-.85, deck)


def railing(m, a, b, z):
    """A thin top rail and widely spaced posts."""
    w = m.wall(a, b)
    w.box(w.length/2, z+1, w.length, .1, .1, "56534f")
    if m.detail:
        n = max(1, round(w.length/1.5))
        for i in range(n+1):
            w.panel(w.length*i/n, z, .09, 1, "56534f", 0)


def end(m, w, seed, low):
    """Board-marked concrete, glazed corners and small stacked windows."""
    c = w.length/2
    w.panel(c, 0, w.length, ROOF, CONCRETE, 0)
    start = round((low-TERRACE)/H)
    base = TERRACE+start*H
    for x in (.95, w.length-.95):
        w.panel(x, base, 1.9, ROOF-.7-base, glass(PANE), .06)
        for j in range(start, FLOORS):
            z = TERRACE+j*H
            if m.detail:
                w.panel(x, z, 1.9, .2, MULLION, .11)
            room(m, w, x, z+.32, 1.72, H-.75, (seed, j, x > c), .16)
    if m.detail:
        for j in range(start, FLOORS, 2):
            w.panel(c, TERRACE+j*H, w.length-3.8, .11, JOINT, .05)
    if seed != "south":
        return
    for j in range(start, FLOORS):
        z = TERRACE+j*H
        high = j >= FLOORS-9
        for i, x in enumerate((-1.45, 1.45) if high else (-3.7, -1.7, 1.7, 3.7)):
            v = chance(seed, "room", j, i)
            if m.detail or high or v < .15:
                paint = (warm if v < .09 else window)(NIGHT) if v < .15 else glass("647985")
                w.panel(c+x, z+1.12, 1.2 if high else .92, 1.35 if high else 1.05, paint, .1)
            if high and m.detail:
                w.panel(c+x, z+.55, 1.2, .5, LOUVER, .1)
    if not m.detail:
        for x in (-3.7, -1.7, 1.7, 3.7):
            w.panel(c+x, base, .92, (FLOORS-9-start)*H, "9f9789", .05)


def street(m, w):
    """Two shopfront storeys, then two tall floors in red and tan frames."""
    n = 10
    u = w.length/n
    w.panel(w.length/2, -3.4, w.length, BASE+3.4, "59312c", 0)
    w.panel(w.length/2, BASE, w.length, TERRACE-BASE, glass(PANE), 0)
    for i in range(n):
        x = (i+.5)*u
        for j, z in enumerate((.35, 6.5)):
            lobby = not j and i in (1, 4, 5, 8)
            w.panel(x, z, u-1.05, 5.25-j*.2,
                    warm("6c665e") if lobby else glass("44545d"), .08)
            if m.detail:
                w.panel(x, z, .12, 5.2-j*.2, LOUVER, .13)
                w.panel(x, z+3.4, u-1.05, .13, LOUVER, .13)
        for j in range(2):
            z, h = BASE+j*4.22, 4.22
            w.panel(x+(.5-j*.7)*u*.5, z, 1.45, h, REDS[1], .1)
            side = x-(.24+j*.1)*u if j else x-u*.18
            if m.detail:
                w.panel(side, z+.3, 1.4, 1.02, LOUVER if (i+j) % 3 else TANS[0], .1)
                w.panel(side, z+1.32, .1, h-1.4, MULLION, .07)
                w.panel(x, z+2.95, u, .1, MULLION, .07)
            room(m, w, side, z+1.45, 1.6, 2.4, ("base", i, j), .2)
    for z in (6.02, BASE, BASE+4.22):
        w.panel(w.length/2, z-.18, w.length, .36, SLAB, .2)


def base(m):
    ring = [(REAR, 22.83), (FRONT-.2, 23.48), (FRONT, S), (REAR, S)]
    walls = m.walls(ring)
    street(m, walls[1])
    for i, a, b in ((0, E, FRONT-.2), (2, FRONT, E)):
        # Party walls carry the terrace level only as far as the slab.
        y = ring[0 if i == 0 else 2][1]
        w = m.wall((a, 23.2 if i == 0 else S), (b, 23.48 if i == 0 else S))
        w.panel(w.length/2, -3.4, w.length, TERRACE+3.4, CONCRETE, .02)
        r = m.wall((REAR, y), (E, y)) if i == 0 else m.wall((E, y), (REAR, y))
        r.panel(r.length/2, -3.4, r.length, BASE+3.4, CONCRETE, 0)
    rear = walls[3]
    rear.panel(rear.length/2, -3.4, rear.length, BASE+3.4, CONCRETE, 0)
    for j in range(2):
        for i in range(9):
            if m.detail or chance("rear", i, j) < .17:
                x, z = rear.length*(i+.5)/9, 1.1+j*5.7
                rear.panel(x, z, 2.5, 3, glass("5d707b"), .08)
                room(m, rear, x, z+.1, 2.3, 2.7, ("rear", i, j), .14)
    m.cap([(E, S), (REAR, S), (REAR, 22.83), (E, 23.2)], BASE, "aaa79e")
    m.cap([(FRONT, S), (W, S), (W, 23.4), (FRONT-.2, 23.48)], TERRACE, "b9ae9c")
    railing(m, (FRONT+.1, 15.5), (FRONT+.1, -14.4), TERRACE)
    # Stepped private terraces close both ends of the street setback.
    for y, d, steps in ((19.35, 7.9, ((-12.05, 23.11), (W, 26.11))),
                        (-18.92, 9.1, ((-12.15, 23.52), (W, 26.0)))):
        x0 = -13.45 if y > 0 else -14.06
        low = TERRACE
        for right, z in steps:
            m.box((x0+W)/2, y, low, W-x0, d, z-low, CONCRETE, top="b9ae9c", bottom=False)
            w = m.wall((x0, y+d/2), (x0, y-d/2))
            w.panel(d/2, low+.25, d-1.2, z-low-.75, glass(PANE), .08)
            railing(m, (x0+.1, y+d/2), (x0+.1, y-d/2), z)
            x0, low = right, z
    for x, y, a, b in ((10.8, 12, 3.2, 5), (11.4, 1, 2.5, 3.4), (10.5, -17, 3, 4)):
        m.box(x, y, BASE, a, b, 1.7, "c3c5c0", bottom=False)


def core(m):
    """The bare rear shaft rises without a break from the low roof."""
    x0, x1, y0, y1 = -1.44, 7.39, -8.98, -1.54
    for a, b, z in (((E, y0), (x1, y0), BASE), ((x1, y0), (x1, y1), BASE),
                    ((x1, y1), (E, y1), BASE), ((E, y1), (x0, y1), ROOF-1),
                    ((x0, y1), (x0, y0), ROOF-1), ((x0, y0), (E, y0), ROOF-1)):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, TOP-z, CONCRETE, 0)
    w = m.wall((x1, y0), (x1, y1))
    c = w.length*.5
    w.panel(c, TERRACE, 1.15, ROOF-TERRACE, LOUVER, .08)
    for j in range(FLOORS):
        z = TERRACE+j*H
        v = chance("core", j)
        if m.detail or v < .15:
            w.panel(c, z+1.05, 1.05, 1.5, window(NIGHT) if v < .15 else glass(PANE), .14)
        if m.detail and j % 2 == 0:
            for x in (c/2-.3, w.length-c/2+.3):
                w.panel(x, z, c-.6, .11, JOINT, .06)
    roof(m, rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0),
         rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-.7, y1-y0-.7), TOP, "bcae98")
    m.box(.7, -4.1, TOP-.85, 1.7, 2.6, .75, "d8d8d2", bottom=False)


def crown(m):
    """Step the street facade up twice, ending at the tank platform."""
    y0, y1 = -15.01, 4.67
    for a, b in (((W, y0), (2.62, y0)), ((2.62, y0), (2.62, -8.98)),
                 ((2.62, -1.54), (2.62, y1)), ((2.62, y1), (W, y1))):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF-.85, w.length, STEP-ROOF+.85, CONCRETE, 0)
    ring = [(W, y0), (2.62, y0), (2.62, y1), (W, y1)]
    m.cap(ring, STEP, "b9b1a3")
    top = [(W, -12.53), (-5.38, -12.53), (-5.38, -8.92), (-3.23, -8.92),
           (-3.23, -1.46), (-5.3, -1.46), (-5.3, 2.54), (W, 2.54)]
    inner = [(W+.35, -12.18), (-5.73, -12.18), (-5.73, -8.57), (-3.58, -8.57),
             (-3.58, -1.81), (-5.65, -1.81), (-5.65, 2.19), (W+.35, 2.19)]
    m.sides(top, STEP, top, PLANT, CONCRETE)
    roof(m, top, inner, PLANT, "bcae98")
    for a, b, z, z1, k in ((y1, y0, ROOF, STEP, 44), (2.54, -12.53, STEP, PLANT, 45)):
        w = m.wall((W, a), (W, b))
        w.panel(w.length/2, z, w.length, z1-z, glass(PANE), .02)
        weave(m, w, z, 1, z1-z-.7, 3, (0, 1, -2, -1), k-1)
        w.panel(w.length/2, z1-.7, w.length, .7, COPING, .2)
    # The round cedar tank stands clear of the platform, below the core top.
    n = 20 if m.detail else 10
    m.column(-7.65, -4.4, PLANT-.85, 2.05, .8, "675c51", n, cap=False)
    m.column(-7.65, -4.4, PLANT-.05, 2.5, 4.35, "85796c", n, cap="b29b7b")
    if m.detail:
        for z in (.7, 1.6, 2.5, 3.4):
            m.column(-7.65, -4.4, PLANT-.05+z, 2.55, .09, "5f5147", n, cap=False)


def deck(m):
    """North sun deck, planting, and equipment along the slab's south edge."""
    z = ROOF-.85
    m.box(-1.8, 19.3, z, 7.6, 5.7, .1, "d2c5b3", bottom=False)
    m.box(-1.8, 11.2, z, 8.2, 6.4, .1, "cdb9a6", bottom=False)
    green = "6e8853"
    for x, y, a, b in ((-1.8, 15.4, 6.8, 1.6), (3.1, 12.4, 1.2, 6), (-6.6, 12.2, 1, 5),
                       (-3.4, -17.3, 5, 1.3)):
        m.box(x, y, z, a, b, .75, green, bottom=False)
    for x, y, a, b, h in ((-8.8, 19, 1.7, 4.6, 1.5), (-8.8, 12.8, 1.7, 3.6, 1.7),
                          (4.6, 18.4, 1.3, 4.5, 1.4), (4.6, 9.2, 1.3, 5, 1.6),
                          (-1.7, -21, 5.2, 1.9, 1.8), (-6.7, -21.2, 3, 1.3, 1.2),
                          (3.1, -21.2, 2.2, 1.4, 1.3)):
        m.box(x, y, z, a, b, h, "c5cac9", bottom=False)
    m.box(-2.4, -18.6, z, 15.4, .18, 1.6, "79634f", bottom=False)
    m.box(-2.7, -11.6, STEP, 3.6, 2.4, 1.6, "dcdcd6", bottom=False)
    if m.detail:
        for x in (-3.7, -2.7, -1.7):
            m.column(x, -11.6, STEP+1.6, .38, .08, "4e5659", 8)
        for i in range(4):
            for y in (18, 20.6):
                m.box(-4.5+i*1.8, y, z+.1, .65, 1.8, .4, "f0ece2", bottom=False)
        for x in (-3, .2):
            m.box(x, 11.4, z+.1, 1.1, 2.4, .75, "90705a", bottom=False)


def build(m):
    base(m)
    for a, b, z in (((W, N), (W, S), TERRACE), ((E, S), (E, -8.98), BASE),
                    ((E, -1.54), (E, N), BASE)):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, ROOF-z, glass(PANE), 0)
        if a[0] == W:
            weave(m, w, TERRACE, FLOORS, H, 0, (0, 1, 18, 19, 25, 26, -2, -1))
        else:
            south = a[1] == S
            weave(m, w, BASE, 2, (TERRACE-BASE)/2, 6, (0, -1))
            weave(m, w, TERRACE, FLOORS, H, 5 if south else 7,
                  (0, 1, -2, -1) if south else (0, -2, -1))
    end(m, m.wall((W, S), (E, S)), "south", 34)
    end(m, m.wall((E, N), (W, N)), "north", 40)
    # The cream coping gives way where the street front continues upward.
    for a, b in (((W, N), (W, 4.67)), ((W, -15.01), (W, S)), ((W, S), (E, S)),
                 ((E, S), (E, -8.98)), ((E, -1.54), (E, N)), ((E, N), (W, N))):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF-.7, w.length, .7, COPING, .2)
    x, y = (W+E)/2, (S+N)/2
    roof(m, rectangle(x, y, E-W, N-S), rectangle(x, y, E-W-.7, N-S-.7), ROOF, "a99d8d")
    crown(m)
    core(m)
    deck(m)
