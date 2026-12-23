"""599 Lexington Avenue. Successive diagonal cuts leave a triangular lantern."""
from art import glass, metal, window, warm

PLACE = dict(name="599 Lexington Avenue", at=[-73.9707317, 40.757802],
             angle=-29, group="tower", detail=92, replace=[[-1.2, 4.5, 8, 8]],
             view=[-3, 5, 104, 17.15, 55, 155], anchor=[-4, 5, 202])

# Street grid coordinates. Align the almost coincident survey edges.
A, B, C = (-36, -19), (-11, -19), (14, -19)
D, E, F = (14, 6), (14, 31), (-11, 31)
G = (-36, 5)
EAST = [(29.4, -19), (29.4, -16.2), (23, -16.2), (23, -6.7),
        (29.4, -6.7), (29.4, 31)]
BASE = [A, C, *EAST, E, F, G]
ALLOY = metal("afbdca")
EDGE = metal("d7e5e8")
SEAM = metal("344f60")
PANE = glass("417392")
SKY = glass("79b5c7")
DECK = metal("778994")


def offices(m, ring, low, high, floors, first):
    m.prism(ring, low, high, PANE, cap=False)
    step = (high-low)/floors
    for side, w in enumerate(m.walls(ring)):
        span = w.length
        bays = max(1, round(span/1.55))
        pitch = span/bays
        for i in range(floors):
            z = low+i*step
            w.panel(span/2, z, span, .27*step, ALLOY, .09)
            if m.detail:
                w.panel(span/2, z+.68*step, span, .32*step, SKY, .05)
                w.panel(span/2, z+.66*step, span, .09, SEAM, .12)
            for j in range(bays):
                key = (first+i)*137 + side*311 + j*71
                mix = (key*key*13 + key*37) % 997
                if mix < 158:
                    w.panel((j+.5)*pitch, z+.29*step, pitch-.14, .36*step,
                            warm("6792a2") if mix < 49 else window("59889e"), .08)
                elif m.detail and mix > 896:
                    w.panel((j+.5)*pitch, z+.29*step, pitch-.14, .36*step,
                            glass("305975"), .08)
        for j in range(bays):
            if j % 6 == 0:
                w.panel(j*pitch+.11, low, .22, high-low, EDGE, .16)
            elif m.detail:
                w.panel(j*pitch, low, .075, high-low, SEAM, .13)
        w.panel(span/2, high-.32, span, .32, EDGE, .12)


def build(m):
    # Deep splayed lobby facing Lexington and 53rd.
    portal = m.wall(F, G)
    left, right = portal.xy(9, -7), portal.xy(portal.length-9, -7)
    for w in m.walls([*BASE[:-1], left, right, G]):
        span = w.length
        if w.a == F or w.b == G:
            w.panel(span/2, -1, span, 16, ALLOY, 0)
            continue
        w.panel(span/2, -1, span, 16, glass("345366"), 0)
        n = max(1, round(span/3))
        for j in range(n):
            w.panel(j*span/n+.15, 0, .3, 15, ALLOY, .11)
            if j%3 == 1 or w.a == left:
                w.panel((j+.5)*span/n, .4, span/n-.52, 4, warm("70959e"), .06)
        for z in (4.5, 9.2, 14.5):
            w.panel(span/2, z, span, .42, ALLOY, .14)
    m.quad((*G, 15), (*right, 15), (*left, 15), (*F, 15), SEAM)
    m.column(*portal.xy(portal.length/2, -.86), -1, .84, 16, ALLOY, 12)
    m.prism(BASE, 15, 18.7, ALLOY, cap=False)
    offices(m, BASE, 18.7, 26.8, 2, 0)
    m.cap([C, *EAST, E], 26.8, DECK)
    offices(m, [A, C, E, F, G], 26.8, 30.7, 1, 2)
    m.cap([A, B, G], 30.7, DECK)
    offices(m, [B, C, E, F, G], 30.7, 133.6, 26, 3)
    m.cap([B, F, G], 133.6, DECK)
    offices(m, [B, C, E, F], 133.6, 167.6, 9, 29)
    for terrace in ([B, C, D], [D, E, F]):
        m.cap(terrace, 167.6, DECK)
    crown = [B, D, F]
    offices(m, crown, 167.6, 194.2, 7, 38)
    m.cap(crown, 194.2, DECK)
    # Hollow screen enclosing the recessed mechanical roof.
    inner = [(-10.35, -17.4), (13.1, 6), (-10.35, 29.4)]
    m.sides(crown, 194.2, crown, 202.2, SKY)
    m.sides(inner[::-1], 194.2, inner[::-1], 202.2, SEAM)
    m.cap(crown, 202.2, EDGE, holes=[inner])
    for w in m.walls(crown):
        for z in (194.2, 198, 201.7):
            w.panel(w.length/2, z, w.length, .5, ALLOY, .1)
        if m.detail:
            for j in range(round(w.length/1.6)):
                w.panel(j*1.6+.12, 194.2, .16, 8, EDGE, .15)
    m.box(-6.55, 6, 194.2, 7.5, 9, 4.2, ALLOY)
    m.box(-.55, 6, 194.2, 4.5, 9, 7, SEAM, top=ALLOY)
    m.box(2.7, 6, 194.2, 2, 5, 7, SEAM, top=ALLOY)
    if m.detail:
        for y in (3.55, 8.45):
            m.column(-6.55, y, 198.4, 1.85, .42, EDGE, 12)
            m.column(-6.55, y, 198.82, 1.57, .12, SEAM, 12)
