"""Rene Cazenave Apartments, 25 Essex Street. Metres. See source.json.

+x runs northeast along Folsom Street and +y faces it. Essex Street is at -x.
Slot positions, roof levels and the low wings come from laser returns.
"""
from art import edges, glass, metal, window

W, E, S, N = -22.4, 22.9, -11.1, 8.4
F2, FLOOR, F8, ROOF, TOP = 4.75, 2.95, 22.45, 25.7, 27.2
DECK, RIM = 5.3, 5.7
# Recesses on both long sides: x range, then open height ranges.
SLOTS = [(-13.5, -11.25, [(F2+2*FLOOR, TOP)]),
         (-2.25, 1.25, [(F2+2*FLOOR, F2+4*FLOOR), (F8, TOP)]),
         (10.15, 14.0, [(F2, F2+4*FLOOR), (F8, TOP)])]
DEPTH = 1.95
END = (-2.1, -.5)                      # corridor slot on each short side
PODIUM = [(-18.3, S), (-18.3, -14.2), (W, -14.2), (W, -31), (.9, -31), (4.2, -27.7),
          (8, -23.4), (8, -21.3), (10, -21.3), (10, -17.7),
          (14.1, -17.7), (14.1, -22.1), (22, -22.1), (22, S)]
COURT = [(-10.7, -30.2), (-2.7, -30.2), (-2.7, -14.7), (-10.7, -14.7)]

PLACE = dict(name="Rene Cazenave Apartments", at=[-122.3952087, 37.7864681], angle=45.1,
             group="building", view=[0, -4, 12, 18.35, 57, 14], detail=60,
             replace=[[0, -1, 46, 26]],
             clear=[[(W, -31), (.9, -31), (8, -23.4), (14.1, -22.1), (22, -22.1), (22, 8), (W, 8)]])

PANEL, TEAL, AQUA = "c4c5c1", "18796d", "62b4b5"
CONCRETE, WHITE = "a5a49e", "d5d9d6"
PANES = [glass("4e6970"), glass("5d7a80"), glass("8fa39f"), glass("546f76")]
LAMPS = [window("c8b795"), window("bfb194"), window("cbbda2")]

# Metres from the west end of a nine metre block. Original arrangements.
# w = wide window, n = narrow window, a = aqua panel.
ROWS = [[(1.2, "w"), (3.2, "n"), (4.5, "a"), (6.2, "w"), (8.1, "n")],
        [(.9, "n"), (2.2, "a"), (3.7, "w"), (5.5, "n"), (7.6, "w")],
        [(.7, "a"), (2.3, "w"), (4.3, "n"), (6.0, "w"), (8.2, "n")],
        [(.9, "n"), (2.8, "w"), (4.8, "w"), (6.5, "a"), (8.1, "n")]]
# The short ends use slim windows and broad colour panels.
END_ROWS = [[(1.0, "n"), (2.7, "a"), (4.6, "A"), (6.1, "n")],
            [(1.0, "n"), (2.5, "A"), (4.6, "n"), (5.7, "a"), (7.3, "n")]]
SIZE = dict(w=1.3, n=.56, a=.52, A=1.35)


def build(m):
    seed = [0]

    def pane(wall, s, z, w, h, out=.12):
        """One room. The same rooms are occupied at both levels of detail."""
        seed[0] += 1
        k = (seed[0]*7919+seed[0]*seed[0]*31) % 101
        paint = LAMPS[k % 3] if k < 15 else PANES[k % 4]
        if m.detail:
            wall.panel(s, z-.08, w+.18, h+.16, WHITE, out-.06)
        wall.panel(s, z, w, h, paint, out)
        if m.detail:
            wall.panel(s, z+h*.3, w, .08, WHITE, out+.05)

    def row(wall, start, items, z, span):
        for x, kind in items:
            if x < span:
                if kind in "aA":
                    wall.panel(start+x, z+.1, SIZE[kind], FLOOR-.2, AQUA, .06)
                else:
                    pane(wall, start+x, z+.35, SIZE[kind], 2.25)

    # Ground floor: concrete piers and shopfronts below the overhanging blocks.
    base = [(W+.5, S), (E-.5, S), (E-.5, N-.7), (W+.5, N-.7)]
    m.sides(base, -2, base, F2, CONCRETE)
    outer = [(W, S), (E, S), (E, N), (W, N)]
    m.cap(outer[::-1], F2, CONCRETE)
    shop = m.wall((E-.5, N-.7), (W+.5, N-.7))
    for i in range(10):
        s = shop.length*(i+.5)/10
        shop.panel(s, .45, 3.65, 2.65, window("d2bd8f") if i in (1, 4, 8) else glass("3f5559"), .08)
        shop.panel(s, 3.45, 3.65, .85, glass("5e7376"), .08)
        if m.detail:
            for t in (-.95, .95):
                shop.box(s+t, .45, .09, .12, 3.85, WHITE, .1)
    for i in range(11):
        m.box(E-.7-i*(E-W-1.4)/10, N-.45, -2, .5, .5, F2+2, CONCRETE, top=False, bottom=False)
    lobby = m.wall((W+.5, N-.7), (W+.5, S))
    for i, s in enumerate((2.2, 5.5, 8.8, 14.6)):
        lobby.panel(s, 1.0, 2.7, 2.7, window("c7c878") if i == 3 else glass("48605f"), .08)
        if m.detail:
            lobby.box(s, 1.0, .09, .12, 2.7, WHITE, .1)
    for y in (N-.35, 3.2, -1.3, -6, S+.35):
        m.box(W+.35, y, -2, .5, .5, F2+2, CONCRETE, top=False, bottom=False)
    for a, b in ((W, -13.5), (-11.25, -2.25), (1.25, 10.15), (14, E)):
        m.box((a+b)/2, N+.4, 3.2, b-a-.5, 1.3, .2, WHITE)

    # Long sides. Each floor is one strip of cladding, broken at open recesses.
    for side, a, b in ((0, (W, S), (E, S)), (1, (E, N), (W, N))):
        wall = m.wall(a, b)
        sx = (lambda x: x-W) if side == 0 else (lambda x: E-x)
        y, back = (S, S+DEPTH) if side == 0 else (N, N-DEPTH)
        # Four towers from second floor to parapet
        for x0, x1 in ((W, -13.5), (-11.25, -2.25), (1.25, 10.15), (14.0, E)):
            wall.panel((sx(x0)+sx(x1))/2, F2, x1-x0, TOP-F2, PANEL, 0)
        for x0, x1, gaps in SLOTS:
            mid, width = (sx(x0)+sx(x1))/2, x1-x0
            z = F2
            for lo, hi in gaps:
                if lo > z:
                    wall.panel(mid, z, width, lo-z, PANEL, 0)
                top = min(hi, ROOF+.2)
                wall.panel(mid, lo, width, top-lo, TEAL, -DEPTH)
                for x in (x0, x1):
                    p, q = ((x, y), (x, back)) if (x == x0) == (side == 0) else ((x, back), (x, y))
                    m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), TEAL)
                rect = [(x0, min(y, back)), (x1, min(y, back)), (x1, max(y, back)), (x0, max(y, back))]
                m.cap(rect, lo, "8d9792")
                if hi < TOP:
                    m.cap(rect[::-1], hi, TEAL)
                for f in range(round((top-lo)/FLOOR)):
                    pane(wall, mid-width*.18, lo+f*FLOOR+.35, .7, 2.1, -DEPTH+.12)
                    if m.detail:
                        wall.panel(mid+width*.22, lo+f*FLOOR+2.05, min(1, width*.35), .32,
                                   metal("b9c2bf"), -DEPTH+.08)
                if m.detail and lo > F2:
                    wall.box(mid, lo+1.0, width, .06, .07, WHITE, -.12)
                    wall.box(mid, lo+.5, width, .04, .05, WHITE, -.12)
                z = hi
        for f in range(7):
            z = F2+f*FLOOR
            for i, x0 in enumerate((W, -11.25, 1.25, 14.0)):
                items = ROWS[(f+i*3+side*2) % 4]
                if side:
                    row(wall, sx(x0+8.9), items, z, 9)
                else:
                    row(wall, sx(x0), items, z, 9)
            # Rooms bridge the recesses on the filled floors.
            for x0, x1, gaps in SLOTS:
                if not any(lo-.1 <= z < hi-.1 for lo, hi in gaps):
                    mid = (sx(x0)+sx(x1))/2
                    if x1-x0 > 3:
                        pane(wall, mid-.75, z+.35, .56, 2.25)
                        wall.panel(mid+.55, z+.1, .9, FLOOR-.2, AQUA, .06)
                    else:
                        wall.panel(mid, z+.1, .9, FLOOR-.2, AQUA, .06)

    # Short ends, split by a tall corridor window with an open top storey.
    for side, x, inward in ((0, W, 1), (1, E, -1)):
        a, b = ((x, N), (x, S)) if side == 0 else ((x, S), (x, N))
        wall = m.wall(a, b)
        sy = (lambda y: N-y) if side == 0 else (lambda y: y-S)
        for y0, y1 in ((S, END[0]), (END[1], N)):
            wall.panel((sy(y0)+sy(y1))/2, F2, y1-y0, TOP-F2, PANEL, 0)
        mid, width = (sy(END[0])+sy(END[1]))/2, END[1]-END[0]
        for lo, hi, d in ((F2, F8, .7), (F8, TOP, DEPTH)):
            wall.panel(mid, lo, width, min(hi, ROOF+.2)-lo, TEAL, -d)
            for y in END:
                p, q = (x, y), (x+inward*d, y)
                if (y == END[1]) != (side == 0):
                    p, q = q, p
                m.quad((*q, lo), (*p, lo), (*p, hi), (*q, hi), TEAL)
            rect = [(min(x, x+inward*d), END[0]), (max(x, x+inward*d), END[0]),
                    (max(x, x+inward*d), END[1]), (min(x, x+inward*d), END[1])]
            m.cap(rect, lo, "8d9792")
        for f in range(6):
            wall.panel(mid, F2+f*FLOOR+.3, width-.16, 2.45,
                       LAMPS[f % 3] if f in (0, 1, 4) else PANES[f % 4], -.6)
        for f in range(7):
            for start in (0, sy(END[0]) if side == 0 else sy(END[1])):
                row(wall, start+.15, END_ROWS[(f+(start > 0)) % 2], F2+f*FLOOR, 8.4)
        if m.detail:
            wall.box(mid, F8+1.0, width, .06, .07, WHITE, -.12)

    # Thin shadow joints at each floor on the four towers.
    if m.detail:
        for side, a, b in ((0, (W, S), (E, S)), (1, (E, N), (W, N))):
            wall = m.wall(a, b)
            for f in range(8):
                for x0, x1 in ((W, -13.5), (-11.25, -2.25), (1.25, 10.15), (14.0, E)):
                    s = (x0+x1)/2-W if side == 0 else E-(x0+x1)/2
                    wall.panel(s, F2+f*FLOOR-.03, x1-x0, .08, "9fa19d", .04)
        for x, a, b in ((W, N, S), (E, S, N)):
            for y0, y1 in ((S, END[0]), (END[1], N)):
                wall = m.wall((x, y1 if x < 0 else y0), (x, y0 if x < 0 else y1))
                for f in range(8):
                    wall.panel(wall.length/2, F2+f*FLOOR-.03, wall.length, .08, "9fa19d", .04)

    # Roof and parapets. The recesses stay open to the sky.
    plan = [(W, S)]
    for x0, x1, _ in SLOTS:
        plan += [(x0, S), (x0, S+DEPTH), (x1, S+DEPTH), (x1, S)]
    plan += [(E, S), (E, END[0]), (E-DEPTH, END[0]), (E-DEPTH, END[1]), (E, END[1]), (E, N)]
    for x0, x1, _ in SLOTS[::-1]:
        plan += [(x1, N), (x1, N-DEPTH), (x0, N-DEPTH), (x0, N)]
    plan += [(W, N), (W, END[1]), (W+DEPTH, END[1]), (W+DEPTH, END[0]), (W, END[0])]
    m.cap(plan, ROOF, "aeb0ac")
    t = .3
    for a, b in edges(plan):
        horizontal = abs(a[1]-b[1]) < .01
        inner = (horizontal and S+.1 < a[1] < N-.1) or (not horizontal and W+.1 < a[0] < E-.1
                                                       and abs(a[1]-b[1]) < 1.7)
        if inner:
            continue                   # back of a recess, lower than the parapet
        wall = m.wall(a, b)
        p, q = (0, wall.length)
        m.quad(wall.pt(p, TOP), wall.pt(q, TOP), wall.pt(q, TOP, -t), wall.pt(p, TOP, -t), WHITE)
        m.quad(wall.pt(q, ROOF, -t), wall.pt(p, ROOF, -t), wall.pt(p, TOP, -t), wall.pt(q, TOP, -t), "b3b5b1")

    # Steel canopy carrying two level solar arrays and a tilted centre row.
    frame, solar, thermal = "c3c9c7", glass("3b5068"), glass("2c3d57")
    bays = [-20.1, -15.4, -11.2, -7.0, -2.8, 1.4, 5.6, 9.8, 14.0, 18.2, 20.5]
    for y in (-8.9, -3.7, 1.5, 6.1):
        m.box(.2, y, 28.5, 40.6, .2, .26, frame)
    for i, x in enumerate(bays):
        m.box(x, -1.4, 28.28, .2, 15.6, .22, frame)
        if m.detail or i % 2 == 0:
            for y in (-8.9, -3.7, 1.5, 6.1):
                m.box(x, y, ROOF, .2, .2, 2.6, frame, top=False, bottom=False)

    def sheet(x0, x1, y0, y1, z, paint):
        """z gives the four corner heights. Dark glass above, pale back below."""
        top = [(x0, y0, z[0]), (x1, y0, z[1]), (x1, y1, z[2]), (x0, y1, z[3])]
        m.quad(*top, paint)
        low = [(a, b, c-.1) for a, b, c in top]
        m.quad(*low[::-1], "8b9396")
        for i in range(4):
            j = (i+1) % 4
            m.quad(low[i], low[j], top[j], top[i], frame)

    for x0, x1 in zip(bays, bays[1:]):
        lo, hi = 28.88, 29.3
        for y0, y1 in ((-9.3, -3.6), (1.3, 6.6)):
            sheet(x0+.12, x1-.12, y0, y1, (lo, hi, hi, lo), solar)
            if m.detail:
                for k in (1, 2):
                    y = y0+(y1-y0)*k/3
                    m.quad((x0+.12, y-.04, lo+.04), (x1-.12, y-.04, hi+.04),
                           (x1-.12, y+.04, hi+.04), (x0+.12, y+.04, lo+.04), "8296a6")
        sheet(x0+.12, x1-.12, -3.1, 1.1, (29.05, 29.05, 30.25, 30.25), thermal)
        if m.detail:
            x = (x0+x1)/2
            m.quad((x-.04, -3.1, 29.09), (x+.04, -3.1, 29.09), (x+.04, 1.1, 30.29), (x-.04, 1.1, 30.29), "71859a")
    for y in (-3.35, 1.15):
        m.column(-18.3, y, ROOF, .28, 5.05, metal("a8aeac"), 8)
    # Stair and plant enclosures in the shade of the canopy.
    m.box(-13.2, 3.4, ROOF, 5.2, 2.6, 2.1, "b9bcb8", bottom=False)
    m.box(15.2, -4.4, ROOF, 3.6, 5.2, 2.1, "b9bcb8", bottom=False)
    m.box(1.0, -1.1, ROOF, 9, 2.2, 1.5, metal("9da5a4"), bottom=False)

    # Low wings around a courtyard, with planted roofs.
    m.sides(PODIUM, -2, PODIUM, RIM, PANEL)
    m.sides(COURT[::-1], -1, COURT[::-1], RIM, PANEL)
    m.cap(PODIUM, DECK, "b4b6b1", [COURT])
    m.cap(COURT, 2.0, "a18a70")
    # The tower closes the north side, so the outer rim is an open path.
    rims = list(zip(PODIUM, PODIUM[1:])) + list(edges(COURT[::-1]))
    for a, b in rims:
        wall = m.wall(a, b)
        m.quad(wall.pt(0, RIM), wall.pt(wall.length, RIM), wall.pt(wall.length, RIM, -.3),
               wall.pt(0, RIM, -.3), WHITE)
        m.quad(wall.pt(wall.length, DECK, -.3), wall.pt(0, DECK, -.3), wall.pt(0, RIM, -.3),
               wall.pt(wall.length, RIM, -.3), "a7aaa5")
        if m.detail and wall.length > 3:
            wall.box(wall.length/2, RIM+.75, wall.length-.4, .05, .06, WHITE, -.5)
            n = max(2, round(wall.length/2.6))
            for i in range(n+1):
                wall.box(.2+(wall.length-.4)*i/n, RIM, .06, .06, .75, WHITE, -.5)

    sage, moss, rust, gravel = "7f8d5a", "66793f", "9b8156", "d9d8ce"
    beds = [(-21.4, -16.7, -29.9, -23.2, moss), (-16.3, -11.8, -29.9, -23.2, sage),
            (-21.4, -16.7, -22.0, -15.4, sage), (-16.3, -11.8, -22.0, -15.4, rust),
            (-1.7, 2.0, -29.6, -23.6, sage), (-1.7, 3.2, -22.6, -16, moss),
            (3.7, 7.2, -21, -16, rust), (15.1, 21, -21.1, -18.4, sage), (15.1, 21, -17.7, -15.2, rust)]
    for x0, x1, y0, y1, c in beds:
        m.box((x0+x1)/2, (y0+y1)/2, DECK, x1-x0, y1-y0, .16, c, bottom=False)
    for x0, x1, y in ((-21.4, -11.8, -22.6), (-1.7, 3.2, -23.1), (15.1, 21, -18.05)):
        m.box((x0+x1)/2, y, DECK, x1-x0, .55, .12, gravel, bottom=False)
    for x in (-15.6, -9.4, -5.2, 3.2, 7.4, 17.2):
        m.column(x, -12.75, DECK, 1.15, .5, WHITE, 16 if m.detail else 10, cap=glass("7f9ba1"))

    # Wing glazing on Essex Street, the south court and the parking side.
    street = m.wall((W, -14.2), (W, -31))
    for s, w, lit in ((2.6, 3.9, 0), (6.8, 3.9, 1), (12.2, 2.6, 0)):
        street.panel(s, 1.5, w, 2.4, window("b9bd67") if lit else glass("53705a"), .08)
        if m.detail:
            for d in (-w/4, w/4):
                street.box(s+d, 1.5, .08, .1, 2.4, WHITE, .1)
    street.panel(15.4, 1.5, 1.7, 2.4, metal("8d9795"), .08)
    yard = m.wall((22, -22.1), (22, S))
    for i in range(3):
        yard.panel(2+i*3.4, 1.2, 2.6, 2.3, glass("4f676b"), .08)
    for i, (a, b) in enumerate(edges(COURT[::-1])):
        # Walls face inward around this opening.
        wall = m.wall(a, b)
        n = max(2, round(wall.length/3.8))
        for j in range(n):
            wall.panel(wall.length*(j+.5)/n, 2.1, wall.length/n-.5, 2.2,
                       window("cbb27f") if i == 1 and j == 1 else glass("536c70"), .08)
    # Entry canopy on Essex Street
    m.box(-21.6, -12.7, 3.95, 6.7, 2.8, .3, WHITE)
    m.box(-18.45, -12.65, -1, .2, 3.0, 4.9, window("c9b581"), top=False, bottom=False)
    m.box(-22.6, -14.0, -1, .35, .35, 4.95, WHITE, top=False, bottom=False)
    m.tree(-8.1, -23.6, 2.0, 6.2)
    m.tree(-4.6, -27.4, 2.0, 3.9)
    # Street trees seen in the laser returns but absent from the inventory.
    for x, y, z, h in ((-10.2, 11.3, .15, 7.8), (-2, 11.2, 0, 8.4), (4.7, 11.3, -.2, 8.2), (16.2, 11.2, -.5, 6.2),
                       (-24.9, 3.2, .45, 4), (-24.5, -1.4, .5, 4.2)):
        m.tree(x, y, z, h)
    if m.detail:
        m.box(-6.2, -20.6, 2.0, 5.2, .6, .5, "4c4a47", bottom=False)
        m.box(-9.6, -18, 2.0, 1.2, 4.2, .35, "68734b", bottom=False)
        m.light(-21.5, -12.7, 3.8, 5, "ffcf91", False)
        for x in (-18, -6.7, 5.7, 18.4):
            m.light(x, N+.6, 3.0, 5, "ffcf91", False)
