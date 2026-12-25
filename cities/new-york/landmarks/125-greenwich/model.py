"""Two glazed volumes hang from paired concrete walls above a dark podium."""
from math import atan2, cos, pi, sin
from art import curtain, glass, metal, warm, window

PLACE = dict(name="125 Greenwich Street", at=[-74.01277945, 40.70911134], angle=-29.361,
             group="tower", order=121, detail=84, view=[0, 0, 158.0, 16.86, 51.0, -65],
             anchor=[0, 0, 278], replace=[[0.87, 0.25, 9, 9]])

# The surveyed lot-line base. The tower stands just inside it and keeps the
# skewed Greenwich Street end.
SITE = [(-14.2, -11.7), (18.3, -11.9), (17.7, 11.9), (-18.3, 11.9)]
TOWER = [(-13.8, -10.9), (17.6, -10.9), (17.0, 10.9), (-17.6, 10.9)]
CORE = [(-7.3, -10.5), (7.3, -10.5), (14.2, -5), (13.9, 5),
        (7.3, 10.5), (-7.3, 10.5), (-13.4, 5), (-11.7, -5)]

PODIUM, LOW, GAP, HIGH, GLASS, TOP = 26, 28, 143, 151, 258, 278
FLOOR = 3.24
SLOT, WALL = 1.65, 7.5      # Half-width of the window slot and of the wall pair


def rounded(ring, r, n):
    """Round each corner of a convex counterclockwise plan."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        start = atan2(y-ay, x-ax)-pi/2
        turn = (atan2(by-y, bx-x)-pi/2-start) % (2*pi)
        ux, uy = cos(start+turn/2), sin(start+turn/2)
        d = r/cos(turn/2)
        for j in range(n+1):
            a = start+turn*j/n
            out.append((x-ux*d+r*cos(a), y-uy*d+r*sin(a)))
    return out


def podium(m):
    dark, pane = metal("46525d"), glass("58798c")
    m.prism(SITE, -3.4, PODIUM, dark, "7c8184")
    walls = m.walls(SITE)
    for side in (2, 3):     # Thames Street, Greenwich Street
        w = walls[side]
        n = round(w.length/4.6)
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            shop = warm("8a8372") if (i*3+side) % 4 == 0 else pane
            w.panel(s, .4, step*.74, 5.3, shop, .07)
            w.panel(s, 8.1, step*.74, 14.2, pane, .07)
            if m.detail:
                w.panel(s-step*.2, 8.1, .3, 14.2, dark, .12)
                for z in (12.8, 17.5):
                    w.panel(s, z, step*.74, .14, dark, .11)
        if m.detail:
            w.box(w.length/2, 6.3, w.length, .5, .35, metal("65717b"), .25)
    if m.detail:
        for w in walls:
            w.panel(w.length/2, 24.1, w.length, .1, metal("2f3942"), .06)


def volume(m, plan, z, top):
    """One glass-wrapped run of apartments with a pale soffit underneath."""
    m.prism(plan, z, top, curtain("7899ab"), "a1a4a2")
    for i in range(1, len(plan)-1):
        m.tri(*[(*plan[k], z) for k in (0, i+1, i)], "b9b3a6")
    if not m.detail:
        return
    joint = metal("9db0ba")
    count = round((top-z)/FLOOR)
    for w in m.walls(plan):
        bays = max(1, round(w.length/2.04))
        runs = [(0, w.length)]
        if w.length > 25:   # The concrete walls cover the middle of these sides
            a, b = sorted(abs(x-w.a[0]) for x in (-WALL, WALL))
            runs = [(0, a), (b, w.length)]
        for i in range(bays):
            s = w.length*i/bays
            if any(a <= s <= b for a, b in runs):
                w.panel(s, z, .1, top-z, joint, .2)
        for a, b in runs:
            for j in range(1, count+1):
                w.panel((a+b)/2, z+(top-z)*j/count-.2, b-a, .2, joint, .26)


def slot(m, side, concrete):
    """The stacked windows between the two halves of an I-beam flange."""
    w = m.wall((side*SLOT, side*10.98), (-side*SLOT, side*10.98))
    mid = w.length/2
    dark = metal("384351")
    for k, (z, top) in enumerate(((PODIUM, GAP), (HIGH, GLASS))):
        w.panel(mid, z, w.length, top-z, glass("4a6b7d"), .02)
        n = round((top-z)/FLOOR)
        h = (top-z)/n
        for j in range(n):
            if (j*7+k*3+(side > 0)*5) % 11 in (0, 4):
                w.panel(mid, z+j*h+.75, w.length*.8, h-1.05, window("b8a98a"), .05)
            if m.detail:
                w.panel(mid, z+j*h, w.length, .72, concrete, .09)
    w.panel(mid, GAP, w.length, HIGH-GAP, dark, .02)


def crown(m, concrete):
    dark = metal("414c57")
    m.prism(CORE, GLASS, 267, dark, "8d9496")
    # The webs of the two I-beams run between the end walls, open to the sky.
    for s in (-1, 1):
        m.box(s*4.4, 0, 267, .7, 21, 9.6, concrete, bottom=False)
    m.box(0, 0, 267, 8.1, 20.4, 2.4, dark, top="737c80", bottom=False)
    m.box(0, 0, 269.4, 5.2, 9.4, 3.1, metal("a9b1b3"), bottom=False)
    for y in (-2.3, 2.3):
        m.column(0, y, 272.5, 1.9, .7, metal("c3c9c9"), 16 if m.detail else 8, cap="35404a")
        if m.detail:
            m.column(0, y, 273.2, .5, .12, metal("9aa4a8"), 8)
            for a in (.4, .4+pi/2):
                m.box(0, y, 273.22, 3.4, .22, .08, metal("9aa4a8"), a, bottom=False)
    if m.detail:
        for y in (-7.4, 7.4):
            m.box(0, y, 269.4, 4.6, 2.6, 1.7, metal("8b9599"), bottom=False)


def build(m):
    concrete = "c5c2b8"
    podium(m)
    plan = rounded(TOWER, 3.1, 4 if m.detail else 2)
    m.sides(CORE, PODIUM, CORE, LOW, metal("384351"))
    volume(m, plan, LOW, GAP)
    m.sides(CORE, GAP, CORE, HIGH, metal("384351"))
    volume(m, plan, HIGH, GLASS)
    crown(m, concrete)
    for side in (-1, 1):
        for s in (-1, 1):
            m.box(s*(SLOT+WALL)/2, side*10.95, PODIUM, WALL-SLOT, .9, TOP-PODIUM,
                  concrete, bottom=False)
            if m.detail:    # Pour joints, three storeys apart
                x, d = s*(SLOT+WALL)/2, side*(WALL-SLOT)/2
                w = m.wall((x+d, side*11.4), (x-d, side*11.4))
                for j in range(1, 26):
                    w.panel(w.length/2, PODIUM+9.72*j, w.length, .12, "a29f96", .06)
        slot(m, side, concrete)
