"""Slab between blank lot-line walls, over a framed glass box on Fulton Street."""
from art import curtain, glass, leaf, lit, metal, pavers, rectangle, warm

PLACE = dict(name="The Paxton", at=[-73.98151749, 40.68879913], angle=-27.330,
             group="tower", order=139, detail=84, view=[0, 0, 74, 17.3, 54.0, 225],
             anchor=[0, 0, 152.4], replace=[[-0.0, -0.12, 9, 9]])

# Survey outline. Fulton Street is the +Y edge.
SITE = [(-16.7, 21.4), (-16.4, -21.4), (16.6, -21.4), (16.7, 20.8)]
PODIUM, SHOULDER, OFFICE, ROOF, TOP = 27, 36.6, 46.8, 146.4, 152.4
HALF, FRONT, BACK = 16.4, 12.6, -14.8
LEVELS = [PODIUM+6.6*i for i in range(3)] + [OFFICE+(ROOF-OFFICE)*i/17 for i in range(18)]

GOLD, SIDE = metal("cdb68e"), "777a7e"
DARK, DECK = metal("3f4347"), pavers("cbc6bb")


def grid(m, w, levels, bays=8):
    """Two-storey cells. The outer bays run to the corner without a pier."""
    step = w.length/bays
    low, high = levels[0], levels[-1]
    if m.detail:
        for a, b in zip(levels, levels[1:]):
            w.panel(w.length/2, (a+b)/2-.2, w.length, .4, metal("465b69"), .06)
        for j in range(bays):
            for t in (.36, .64):
                w.panel((j+t)*step, low, .1, high-low, DARK, .09)
    for j in range(1, bays):
        w.panel(j*step, low, .85, high-low, GOLD, .2)
    for z in levels[1:]:
        if m.detail:
            w.box(w.length/2, z-.5, w.length+.3, .34, .5, GOLD, .19)
        else:
            w.panel(w.length/2, z-.5, w.length+.3, .5, GOLD, .36)


def seams(m, w, z, top):
    """Faint panel joints on the windowless walls."""
    if m.detail:
        n = round((top-z)/5.86)
        for j in range(1, n):
            w.panel(w.length/2, z+(top-z)*j/n, w.length, .14, "6b6e72", .04)


def yard(m, ring, z, floor, top, faces, t=.45):
    """Open roof enclosure. Each outer face has its own paint."""
    (x0, y0), _, (x1, y1), _ = ring
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    for w, paint in zip(m.walls(ring), faces):
        w.panel(w.length/2, z, w.length, top-z, paint, 0)
    m.cap(ring, top, "b9b5aa", holes=[inner])
    back = inner[::-1]
    m.sides(back, floor, back, top, "8b8d8d")
    m.cap(inner, floor, "a9aaa6")


def planters(m, y, z, xs):
    for x in xs:
        m.box(x, y, z, 3.1, 1, .75, DARK, bottom=False)
        if m.detail:
            for k in (-1, 0, 1):
                m.ellipsoid(x+k, y, z+1.15, .62, .6, .62, leaf("5f8f45"), 7, 4)
        else:
            m.box(x, y, z+.75, 2.9, .9, .8, leaf("5f8f45"), bottom=False)


def podium(m):
    m.prism(SITE, -3, PODIUM, SIDE, DECK)
    front = m.wall(SITE[3], SITE[0])
    n = front.length
    # Recessed shops below a projecting picture frame around five office floors.
    front.panel(n/2, -.5, n, 6, DARK, .04)
    for j in range(8):
        front.panel((j+.5)*n/8, .3, n/8-.55, 3.7,
                    warm("7a6248") if j in (1, 3, 6) else glass("4d6470"), .1)
    front.box(n*.14, 4.1, 6.6, 1.9, .32, GOLD, 1)
    bottom = 5.5
    front.panel(n/2, bottom+.8, n-1.8, PODIUM-bottom-1.9, curtain("6d8a92"), .12)
    floor = (PODIUM-bottom-1.9)/5
    for j in range(1, 5):
        front.panel(n/2, bottom+.8+j*floor-.5, n-1.8, 1, metal("34454f"), .17)
    if m.detail:
        for j in range(1, 20):
            front.panel(.9+(n-1.8)*j/20, bottom+.8, .1, PODIUM-bottom-1.9, DARK, .21)
    front.box(n/2, PODIUM-1.1, n, .65, 1.1, GOLD, .36)
    front.box(n/2, bottom, n, .65, .8, GOLD, .36)
    for s in (.45, n-.45):
        front.box(s, bottom+.8, .9, .65, PODIUM-bottom-1.9, GOLD, .36)
    # The frame's slim light line is part of the building's exterior design.
    glow = lit("ffbe73")
    for z in (bottom+.05, PODIUM-.22):
        front.panel(n/2, z, n-.1, .17, glow, .72)
    for s in (.14, n-.14):
        front.panel(s, bottom+.22, .17, PODIUM-bottom-.44, glow, .72)
    # The rear offices rise two more floors to the amenity terrace.
    rear = [(-HALF, -21.35), (HALF, -21.35), (HALF, BACK), (-HALF, BACK)]
    m.prism(rear, PODIUM, SHOULDER, SIDE, DECK)
    w = m.wall((-HALF, -21.4), (HALF, -21.4))
    w.panel(w.length/2, 5.5, w.length, SHOULDER-5.5, curtain("5f7f8e"), .04)
    grid(m, w, [5.5+(SHOULDER-5.5)*i/5 for i in range(6)])


def tower(m):
    plan = rectangle(0, (FRONT+BACK)/2, 2*HALF, FRONT-BACK)
    south, east, north, west = m.walls(plan)
    pane = curtain("587f96")
    m.cap(plan, ROOF, "bfbcb2")
    for w in (east, west):
        w.panel(w.length/2, PODIUM, w.length, ROOF-PODIUM, SIDE, 0)
        seams(m, w, PODIUM, ROOF)
    north.panel(north.length/2, PODIUM, north.length, ROOF-PODIUM, pane, 0)
    south.panel(south.length/2, SHOULDER, south.length, ROOF-SHOULDER, pane, 0)
    grid(m, north, LEVELS)
    grid(m, south, [SHOULDER]+LEVELS[2:])


def roof(m):
    floor = ROOF+1.5
    yard(m, rectangle(0, 4.4, 2*HALF, 14.8), ROOF, floor, TOP,
         [SIDE, SIDE, GOLD, SIDE])
    # Round timber tank, enclosed plant and a bank of fan coolers.
    n = 16 if m.detail else 10
    m.column(-12, 6.4, floor, 2.6, 3, "9c7b57", n, cap=False)
    m.column(-12, 6.4, floor+3, 2.75, 1.2, "c09a6c", n, .1)
    m.box(-6.2, 4.6, floor, 3.6, 9, 2.9, metal("98a19d"), bottom=False)
    m.box(3.4, 8, floor, 8.5, 2.5, 2.3, metal("a4aca7"), bottom=False)
    m.box(3.4, 1.8, floor, 12, 3.6, 2.7, metal("b4bbbd"), bottom=False)
    if m.detail:
        for i in range(6):
            m.column(-1.6+2*i, 1.8, floor+2.7, .8, .22, "4b5358", 10)
    m.box(13.3, 4.4, floor, 4.6, 12.4, 3.4, "c9c5ba", bottom=False)
    # Lower service deck along the rear.
    a, b, t = BACK, -3, .35
    for x, y, w, d in ((0, a+t/2, 2*HALF, t), (-HALF+t/2, (a+t+b)/2, t, b-a-t),
                       (HALF-t/2, (a+t+b)/2, t, b-a-t)):
        m.box(x, y, ROOF, w, d, 1.1, "aaa79e", bottom=False)
    m.box(0, -8.2, ROOF, 11.5, 4.6, 2.2, metal("858b8c"), bottom=False)
    for x in (-11.5, 11.2):
        m.box(x, -9, ROOF, 5, 4.4, 1.5, metal("a3aaab"), bottom=False)
    if m.detail:
        for i in range(4):
            m.column(-4.2+2.8*i, -8.2, ROOF+2.2, .85, .22, "4b5358", 10)


def build(m):
    podium(m)
    tower(m)
    roof(m)
    planters(m, 19.2, PODIUM, [-13.6+3.9*i for i in range(8)])
    planters(m, -20.2, SHOULDER, [-13.6+3.9*i for i in range(5)])
    # Outdoor kitchen shelter on the planted ninth-floor terrace.
    m.box(9.5, -18, SHOULDER+2.8, 8, 4.6, .35, DARK)
    for x in (6, 13):
        for y in (-19.9, -16.1):
            m.box(x, y, SHOULDER, .35, .35, 2.8, DARK, bottom=False)
