"""277 Fifth Avenue — indigo blades around a stack of corner loggias."""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="277 Fifth Avenue", at=[-73.9862, 40.7456], angle=-29,
             group="tower", view=[-2, 0, 103, 17.23, 56, 46], detail=92,
             anchor=[-2, -1, 202.08], replace=[[-2, 1, 8, 8]])

BASE = [(-16.8, -7.9), (12.9, -7.9), (12.9, 4.4), (9.3, 4.4),
        (9.3, 10.4), (.8, 10.4), (.8, 14.2), (-16.8, 14.2)]
INDIGO = metal("30394e")
EDGE = metal("80939f")
PANE = glass("638a9e")
BAY = 23 / 6
STEP = 3.65
# Each open gallery turns one or both corners. Walls run S, E, N, W.
OPEN = {20: [(0, 0, 6), (1, 0, 1), (3, 5, 6)],
        32: [(0, 5, 6), (1, 0, 2)],
        39: [(3, 5, 6), (0, 0, 1)],
        43: [(0, 0, 6), (1, 0, 1), (3, 5, 6)]}


def podium(m):
    m.prism(BASE, 0, 9, glass("82a9b5"), cap=metal("56616a"))
    for j, w in enumerate(m.walls(BASE)):
        n = max(1, round(w.length / 2.5))
        for i in range(n):
            s = w.length / n * i
            w.box(s, 0, .16, .19, 9, EDGE)
            if j in (5, 6, 7) and i % 3 == 1:
                w.panel(s + w.length/n/2, .4, w.length/n-.3, 4.3, warm("87a4ad"))
        for z in (4.85, 8.65):
            w.box(w.length/2, z, w.length, .23, .24, INDIGO)
    m.box(-4, 14.9, 4, 6, 1.9, .32, metal("b29b7d"))
    for x in (-6.5, -1.5):
        m.box(x, 14.4, 0, .28, .4, 4, INDIGO)
    lower = rectangle(-2.2, 1.2, 22.8, 18)
    m.prism(lower, 9, 19.5, PANE, cap=False)
    for w in m.walls(lower):
        for i in range(7):
            w.box(i*w.length/6, 9, .63, .32, 10.5, INDIGO)
        for z in (12.5, 16):
            w.panel(w.length/2, z, w.length, .23, EDGE)
    m.box(-2.2, -1.1, 19.5, 23, 23, .5, INDIGO, top=False)


def gallery(w, a, b, z, h):
    mid, width = (a+b)*BAY/2, (b-a)*BAY
    # Give the south deck ownership of the shared corner.
    trim = 3.4 if w.sn else 0
    center = mid + (trim/2 if a == 0 else -trim/2)
    w.box(center, z, width-trim, 3.4, .24, metal("98826d"), -1.7)
    w.box(center, z+h-.22, width-trim, 3.4, .22, INDIGO, -1.7)
    w.panel(mid, z+.24, width, h-.46, glass("203340"), -3.35)
    for i in (a, b):
        if i not in (0, 6):
            w.box(i*BAY, z+.24, .14, 3.3, h-.46, INDIGO, -1.65)
    w.panel(mid, z+.24, width, .98, glass("536f7d"), -.18)
    w.box(mid, z+1.22, width, .12, .1, EDGE, -.18)


def build(m):
    podium(m)
    ring = rectangle(-2.2, -1.1, 23, 23)
    for side, w in enumerate(m.walls(ring)):
        holes = [(f, a, b) for f, spans in OPEN.items()
                 for face, a, b in spans if face == side]
        for f, a, b in holes:
            gallery(w, a, b, 20+STEP*f, STEP*2)
        # Split each ribbon at actual voids, retaining uninterrupted outer piers.
        for i in range(6):
            s = (i+.5)*BAY
            start = 0
            for stop in [f for f, a, b in holes if a <= i < b] + [47]:
                z, h = 20+start*STEP, (stop-start)*STEP
                w.panel(s, z, BAY, h, PANE, 0)
                if m.detail:
                    w.panel(s, z, .09, h, INDIGO, .11)
                for floor in range(start, stop):
                    base = 20+floor*STEP
                    key = (floor*37 + side*67 + i*13 + floor*i*7 + floor**2 + i*i*5 + side*i*3) % 41
                    if key < 8:
                        tint = warm("7997a3") if key < 5 else window("7491a4")
                        w.panel(s, base+.36, BAY-1.47, STEP-.64, tint, .055)
                    if m.detail:
                        w.panel(s, base, BAY, .21, metal("40596c"), .04)
                start = stop+2
        for i in range(7):
            width = 1.35 if i in (1, 5) else 1.12
            s = i*BAY
            if i in (0, 6):
                width = .56
                s += .28 if i == 0 else -.28
            w.box(s, 20, width, .46, 182.08, INDIGO, .05)
            if m.detail:
                w.panel(s-width/2+.055, 20, .09, 182.08, EDGE, .30)
        crown = 20+47*STEP
        w.panel(11.5, crown, 23, 202.08-crown, glass("4d687b"), 0)
        w.box(11.5, 200.6, 23, .22, 1.48, INDIGO, -.14)
        if m.detail:
            for i in range(15):
                w.panel(11.5, crown+.4+i*.65, 23, .13, INDIGO, .05)
    m.cap(ring, 200.6, metal("414a54"))
    m.box(-2.2, -1.1, 200.6, 10, 13, 1.3, EDGE, bottom=False)
    if m.detail:
        for x in (-10, 5.6):
            for y in (-6, 0, 6):
                m.box(x, y, 200.6, 3, 4, .68, metal("71818b"))
                m.column(x, y, 201.28, 1.18, .12, INDIGO, 12)
