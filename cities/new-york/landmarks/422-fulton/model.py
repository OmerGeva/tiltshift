"""Reeded brick piers, a green iron palace and a later glass tower on one block.

Local X runs along Fulton Street toward Hoyt. Local Y runs from Livingston
toward Fulton. Survey levels set the old wings, floor counts set the tower.
"""
from art import (ashlar, brick, glass, metal, pavers, rectangle,
                 turf, warm, window)

SITE = [(-37.2, -41.3), (44, -41.3), (48.5, -36.3), (48.5, 11.6), (22.1, 11.6),
        (22.1, 20.2), (23.7, 20.1), (20.4, 50.1), (-35.4, 50.1), (-35.5, 7.9),
        (-48.7, 7.9), (-48.9, -7.2), (-41.4, -7.3), (-40.8, -16.3), (-40.9, -23.9),
        (-37.2, -29.4)]
PLACE = dict(name="422 Fulton Street", at=[-73.9860375, 40.6903037], angle=-27.7,
             group="building", order=160, detail=118, view=[-4, 6, 36, 18.1, 52, 172],
             anchor=[-19, -12, 88], replace=[SITE])

BRICK = brick("735145")
REED = "896354"
CREAM = "ddd2ba"
STONE = ashlar("d2c5ab")
SPANDREL = "4a3f40"
PANE = glass("3f5262")
DARK = glass("2f3f4a")
IRON = "a9cf94"
IRON_LIGHT = "c3e0ae"
IRON_SHADE = "86ad78"
RIBBED = "8b9298"
SILVER = metal("c3c8cb")
FRAME = metal("4c545c")
ROOF = "d9d6cc"
GREY = "8d8f90"


def occupied(seed, i, j, share=17):
    """A stable scatter of lit rooms. The far model repeats the same choice."""
    return (seed*131 + i*57 + j*83 + i*j*19 + 7)**2 % 101 < share


def deco(w, a, b, z, top, floors, bays, seed, *, panes=3, belts=(), pier=1.9, rise=1.1):
    """Tall window columns between broad reeded piers, on part of a wall."""
    m, h, step = w.model, (top-z-1.1)/floors, (b-a-pier)/bays
    clear = step-pier
    size = clear/panes
    for i in range(bays):
        s = a+pier+i*step
        if not m.detail:
            w.panel(s+clear/2, z, clear, top-z-1.1, "57494a", .05)
        for k in range(panes):
            x = s+size*(k+.5)
            if m.detail:
                w.panel(x, z, size-.42, top-z-1.1, SPANDREL, .05)
            for j in range(floors):
                on = occupied(seed, i*panes+k, j)
                if m.detail or on:
                    paint = window("7d7b70") if on else PANE
                    w.panel(x, z+j*h+h*.22, size-.5, h*.62, paint, .1)
                if m.detail:
                    w.panel(x, z+j*h+h*.52, size-.5, .12, "2f3337", .13)
        for j in belts:
            w.panel(s+clear/2, z+j*h-.55, clear, 1.45, CREAM, .17)
        w.panel(s+clear/2, top-1.1, clear, 1.1, CREAM, .17)
    for i in range(bays+1):
        x = a+pier/2+i*step
        w.box(x, z, pier, .5, top-z+rise, REED, .25, top=CREAM)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(x+k*pier*.29, z, pier*.12, top-z+rise-.7, "5f4439", .53)


def shopfront(w, a, b, top, count, seed):
    """Pale stone base with broad bronze show windows under dark awnings."""
    step = (b-a)/count
    w.panel((a+b)/2, 0, b-a, top, STONE, .12)
    w.box((a+b)/2, top-.5, b-a, .6, .5, CREAM, .3)
    for i in range(count):
        x = a+step*(i+.5)
        lit = (i+seed) % 3 != 1
        w.panel(x, .5, step*.72, 3.9, warm("6b5c4c") if lit else DARK, .17)
        if w.model.detail:
            w.panel(x, .3, step*.8, .2, "574a3f", .2)
            w.panel(x, 4.4, step*.8, .55, "574a3f", .22)
            q = [w.pt(x-step*.38, 4.4, .24), w.pt(x-step*.38, 3.6, 1.5),
                 w.pt(x+step*.38, 3.6, 1.5), w.pt(x+step*.38, 4.4, .24)]
            w.model.quad(*q, "3a3b3f")
            w.model.quad(*q[::-1], "3a3b3f")


def parapet(m, ring, z, tint, h=1, inset=.45):
    """Four thin walls keep the roof edge legible from above."""
    x0, y0, x1, y1 = ring
    m.box((x0+x1)/2, y0+inset/2, z, x1-x0, inset, h, tint, bottom=False)
    m.box((x0+x1)/2, y1-inset/2, z, x1-x0, inset, h, tint, bottom=False)
    m.box(x0+inset/2, (y0+y1)/2, z, inset, y1-y0-2*inset, h, tint, bottom=False)
    m.box(x1-inset/2, (y0+y1)/2, z, inset, y1-y0-2*inset, h, tint, bottom=False)


def railing(m, w, a, b, z):
    if m.detail:
        w.panel((a+b)/2, z+1, b-a, .08, FRAME, 0)
        n = round((b-a)/1.5)
        for i in range(n):
            w.panel(a+(b-a)*(i+.5)/n, z, .07, 1, FRAME, 0)


def ribbons(w, a, b, z, floors, h, groups, seed):
    """Ribbon windows punched in horizontal corrugated metal."""
    m, step = w.model, (b-a)/groups
    if m.detail:
        for j in range(floors*2):
            w.panel((a+b)/2, z+j*h/2+.14, b-a, .1, "747b82", .03)
    for j in range(floors):
        for i in range(groups):
            x = a+step*(i+.5)
            width = step-1.3
            w.panel(x, z+j*h+1.25, width, 2.35, PANE, .06)
            n = max(1, round(width/2.1))
            for k in range(n):
                s = x+width*((k+.5)/n-.5)
                if occupied(seed, i*n+k, j, 20):
                    w.panel(s, z+j*h+1.32, width/n-.16, 2.2, window("8a9696"), .1)
                if m.detail and k:
                    w.panel(s-width/n/2, z+j*h+1.25, .1, 2.35, FRAME, .13)


def iron_front(m):
    """Four bays of the cast-iron palace. The second from Hoyt has the big gable."""
    m.prism([(-35.45, 8), (-4.9, 8), (-4.9, 47.6), (-35.45, 47.6)], -3, 24.1, "a59b8c", ROOF)
    m.box(-20.17, 48.85, -3, 30.55, 2.5, 23, IRON, top=IRON_SHADE, bottom=False)
    w = m.wall((-4.9, 50.1), (-35.45, 50.1))
    shopfront(w, 0, w.length, 9.4, 6, 2)
    step = w.length/4
    for z, h, out in [(9.4, .55, .5), (14.3, .5, .45), (18.8, .5, .5), (19.4, .7, .95)]:
        w.box(w.length/2, z, w.length, out, h, IRON_LIGHT, out/2)
    if m.detail:
        for i in range(44):
            w.box((i+.5)*w.length/44, 18.95, .28, .7, .45, IRON_SHADE, .4)
    for i in range(4):
        c = step*(i+.5)
        for j, z in enumerate((10.5, 15.1)):
            for k, (x, width) in enumerate([(-2.45, 1.45), (0, 2.3), (2.45, 1.45)]):
                on = occupied(5, i*3+k, j, 22)
                w.panel(c+x, z, width, 3.05, window("8b8570") if on else DARK, .08)
                if m.detail:
                    w.panel(c+x, z+1.5, width, .11, IRON_SHADE, .12)
                    w.box(c+x, z+3.05, width+.4, .3, .28, IRON_LIGHT, .15)
            if m.detail:
                for x in (-1.45, 1.45):
                    m.column(*w.xy(c+x, .2), z-.3, .2, 3.6, IRON_LIGHT, 6, .16, cap=False)
        # Mansard slope, dormers and the raised pavilion centres.
        m.quad(w.pt(c-step/2, 20.1, 0), w.pt(c+step/2, 20.1, 0),
               w.pt(c+step/2, 24.1, -2.5), w.pt(c-step/2, 24.1, -2.5), IRON)
        w.box(c, 24.0, step, .5, .5, IRON_LIGHT, -2.5)
        if i == 1:
            w.box(c, 20.1, 4.5, 2.2, 4.4, IRON, -.9)
            w.arch(c, 20.6, 2.3, 3.4, DARK, .25, 8 if m.detail else 4)
            peak(m, w, c, 5.3, 24.5, 1.5)
        else:
            w.box(c, 20.1, 3.4, 2.4, 5.1, IRON, -1.0)
            w.box(c, 25.2, 3.9, 2.7, .35, IRON_LIGHT, -1.0)
            w.arch(c, 20.9, 1.15, 2.3, DARK, .25, 6 if m.detail else 3)
            if m.detail:
                peak(m, w, c, 2.2, 23.4, .7, .5)
        for x in (-2.75, 2.75):
            w.box(c+x, 20.1, 1.35, 1.7, 2.7, IRON_LIGHT, -.65)
            if m.detail:
                w.arch(c+x, 20.6, .75, 1.75, DARK, .23, 6)
                peak(m, w, c+x, 1.75, 22.8, .55)
    for i in range(5):
        x = min(w.length-.5, max(.5, i*step))
        w.box(x, 9.9, 1, .4, 9, IRON_LIGHT, .2)


def peak(m, w, c, width, z, rise, out=.4):
    """Low triangular pediment with a short solid depth."""
    a, b = c-width/2, c+width/2
    m.tri(w.pt(a, z, out), w.pt(b, z, out), w.pt(c, z+rise, out), IRON_LIGHT)
    m.quad(w.pt(b, z, out), w.pt(b, z, -2), w.pt(c, z+rise, -2), w.pt(c, z+rise, out), IRON_SHADE)
    m.quad(w.pt(c, z+rise, out), w.pt(c, z+rise, -2), w.pt(a, z, -2), w.pt(a, z, out), IRON_SHADE)
    m.quad(w.pt(a, z, out), w.pt(a, z, -2), w.pt(b, z, -2), w.pt(b, z, out), IRON_SHADE)


def store(m):
    """The brick store wings, stepped back from Livingston Street."""
    front = [(-37.2, -41.3), (44, -41.3), (48.5, -36.3), (48.5, -32.3), (-37.2, -32.3)]
    m.prism(front, -3, 44.1, BRICK, ROOF)
    rear = [(-37.2, -32.3), (48.5, -32.3), (48.5, 11.6), (22.1, 11.6), (22.1, 20.2),
            (23.7, 20.1), (20.4, 50.1), (-4.9, 50.1), (-4.9, 7.9), (-41, 7.9),
            (-41.4, -7.3), (-40.8, -16.3), (-40.9, -23.9), (-37.2, -29.4)]
    m.prism(rear, -3, 49.2, BRICK, ROOF)
    m.prism([(-48.7, 7.9), (-48.9, -7.2), (-41.2, -7.3), (-41, 7.9)], -3, 50.7,
            "a58a72", GREY)
    # Upper store floor behind the setback, then the lift and stair houses on Hoyt.
    m.box(24.8, -11.75, 49.2, 46.4, 26.5, 4.8, BRICK, top="55575a", bottom=False)
    m.box(41.95, -11.6, 54, 6.9, 13, 9.7, BRICK, top=ROOF, bottom=False)
    m.box(41.95, -21.5, 54, 6.9, 6.8, 4.7, BRICK, top=ROOF, bottom=False)
    m.box(41.95, -1.8, 54, 6.9, 6.6, 5.4, BRICK, top=ROOF, bottom=False)
    m.box(43.3, 9.4, 49.2, 10.4, 4.0, 4.7, BRICK, top=ROOF, bottom=False)
    m.box(6.6, 8.4, 49.2, 9.2, 7.6, 3.8, "a7836b", top=ROOF, bottom=False)

    south, corner, hoyt = m.wall((-37.2, -41.3), (44, -41.3)), m.wall((44, -41.3), (48.5, -36.3)), \
        m.wall((48.5, -36.3), (48.5, 11.6))
    deco(south, 0, south.length, 8.6, 44.1, 7, 11, 11, panes=2, belts=(1, 5))
    deco(corner, 0, corner.length, 8.6, 44.1, 7, 1, 23, panes=2, belts=(1, 5), pier=1.2)
    deco(hoyt, 0, hoyt.length, 8.6, 49.2, 8, 7, 31, panes=2, belts=(1, 5))
    shopfront(south, 0, 14.5, 8.6, 3, 0)
    shopfront(south, 26.5, south.length, 8.6, 9, 1)
    shopfront(corner, 0, corner.length, 8.6, 1, 0)
    shopfront(hoyt, 0, hoyt.length, 8.6, 7, 2)
    # Livingston Street office entrance under a broad metal arch.
    south.panel(20.5, 0, 12, 8.6, STONE, .12)
    south.arch(20.5, .1, 10.6, 7.3, SILVER, .2, 14 if m.detail else 8)
    south.arch(20.5, .1, 9.6, 6.6, warm("8a7a60"), .28, 14 if m.detail else 8)
    if m.detail:
        south.panel(20.5, 3.1, 9.6, .35, FRAME, .34)
        for i in range(-2, 3):
            south.panel(20.5+i*1.7, .1, .12, 5.2, FRAME, .33)
    m.light(*south.xy(20.5, 3), 3.2, 7, "ffc584")

    # The next step has shorter windows between the same pier lines.
    attic = m.wall((-37.2, -32.3), (48.5, -32.3))
    band = m.wall((1.6, -25), (38.5, -25))
    for w, z, h, n, seed in [(attic, 44.1, 5.1, 22, 41), (band, 49.2, 4.8, 9, 47)]:
        step = w.length/n
        w.panel(w.length/2, z+h-.7, w.length, .7, CREAM, .1)
        for i in range(n):
            on = occupied(seed, i, 1)
            if m.detail or on:
                w.panel(step*(i+.5), z+1.2, step*.62, 2.4, window("7d7b70") if on else PANE, .1)

    fulton = m.wall((20.4, 50.1), (-4.9, 50.1))
    deco(fulton, 3, fulton.length, 9.4, 49.2, 7, 3, 53, belts=(1, 5), pier=2.1)
    fulton.box(1.2, 9.4, 2.4, .5, 40.9, REED, .25, top=CREAM)
    for j in range(7):
        fulton.panel(2.7, 11+j*5.5, .7, 2.6, PANE, .1)
    shopfront(fulton, 0, fulton.length, 9.4, 5, 0)
    # The party wall above the iron front is clad in flat brown panels.
    side = m.wall((-4.9, 50.1), (-4.9, 42.8))
    side.panel(side.length/2, 24, side.length, 25.2, metal("5d4037"), .06)
    railing(m, m.wall((44, -41), (-37, -41)), 1, 80, 44.1)
    railing(m, m.wall((19.8, 49.7), (-4.4, 49.7)), 1, 23.5, 49.2)
    if m.detail:
        # Sparse punched windows on the plain court and Gallatin Place walls.
        for a, b, z, rows, n in [((48.5, 11.6), (22.1, 11.6), 20, 5, 6), ((23.7, 20.1), (20.4, 50.1), 22, 5, 7),
                                 ((-48.7, 7.9), (-48.9, -7.2), 39.5, 2, 3)]:
            w = m.wall(a, b)
            for j in range(rows):
                for i in range(n):
                    w.panel(w.length*(i+.5)/n, z+j*5, 1.5, 2.3, PANE, .07)
        for x, y in [(15, -8), (17.5, -8), (20, -8), (15, -12), (17.5, -12), (28, -5), (30, -17)]:
            m.box(x, y, 54, 1.4, .8, .7, "c7ccca", bottom=False)
        m.box(20.2, 17.5, 49.2, 2.7, 9, 2.4, "aeb2ae", bottom=False)


FLOOR = 4.95
DECK = 24.3+9*FLOOR


def tower(m):
    """Nine tall office floors on the old iron building, with a stepped south end."""
    north = [(-35.45, .8), (-4.6, .8), (-4.6, 42.4), (-35.45, 42.4)]
    south = [(-40.3, -24.9), (-4.6, -24.9), (-4.6, .8), (-40.3, .8)]
    m.prism(north, 24, DECK, RIBBED, pavers("b5b1a9"))
    m.prism(south, 40, DECK, RIBBED, pavers("b5b1a9"))
    # Fulton Street curtain wall, recessed in a bright metal portal.
    w = m.wall((-4.6, 42.4), (-35.45, 42.4))
    for j in range(9):
        z = 24.3+j*FLOOR
        w.panel(w.length/2, z, w.length, FLOOR, glass("3d5f78"), .04)
        for k in range(16):
            if occupied(61, k, j, 20):
                w.panel(.9+(k+.5)*(w.length-1.8)/16, z+.5, 1.6, 3.4, window("7993a0"), .09)
        w.panel(w.length/2, z-.14, w.length, .28, SILVER, .16)
        if m.detail:
            w.panel(w.length/2, z+3.85, w.length, .1, FRAME, .14)
    if m.detail:
        for k in range(1, 16):
            w.panel(.9+k*(w.length-1.8)/16, 24.3, .1, DECK-24.3, FRAME, .13)
    for s in (.35, w.length-.35):
        w.box(s, 24, .7, 1.5, DECK-23, SILVER, .75)
    w.box(w.length/2, DECK, w.length-1.4, 1.5, 1, SILVER, .75)

    ribbons(m.wall((-35.45, 42.4), (-35.45, .8)), 1, 41, 24.3, 9, FLOOR, 4, 67)
    ribbons(m.wall((-35.45, .8), (-40.3, .8)), .2, 4.8, 49.05, 4, FLOOR, 1, 71)
    ribbons(m.wall((-40.3, .8), (-40.3, -24.9)), .8, 25, 49.05, 4, FLOOR, 3, 73)
    ribbons(m.wall((-40.3, -24.9), (-4.6, -24.9)), .8, 35, 49.05, 4, FLOOR, 5, 79)

    # Lower east strip and the glass stair at its Fulton end.
    strip = DECK-FLOOR
    m.box(-1.5, 5.4, 49.2, 6.2, 60.6, strip-49.2, RIBBED, top=ROOF, bottom=False)
    ribbons(m.wall((1.6, -24.9), (1.6, 35.7)), 1, 59.6, 49.2, 3, FLOOR, 8, 83)
    ribbons(m.wall((-4.6, -24.9), (1.6, -24.9)), .3, 5.9, 49.2, 3, FLOOR, 1, 89)
    railing(m, m.wall((1.4, -24.7), (1.4, 35)), .5, 59, strip)
    top = DECK+1.6
    m.box(-1.4, 38.7, 49.2, 6.4, 6, top-49.2, glass("6fa3b8"), top=FRAME, bottom=False)
    for a, b in [((1.8, 35.7), (1.8, 41.7)), ((1.8, 41.7), (-4.6, 41.7))]:
        w = m.wall(a, b)
        w.panel(w.length/2, top-1.2, w.length, 1.2, FRAME, .12)
        w.panel(w.length/2, 49.2, w.length, .7, FRAME, .12)
        for j in range(4):
            if j != 1:
                w.panel(w.length/2, 50.4+j*FLOOR, w.length*.72, 1.5, window("a4c6cc"), .05)
        if m.detail:
            for j in range(1, 8):
                w.panel(w.length/2, 49.2+j*FLOOR/2, w.length, .11, FRAME, .1)
            for k in range(5):
                w.panel(.08+(w.length-.16)*k/4, 49.2, .14, top-49.2, FRAME, .11)
            for j in range(4):
                z = 49.6+j*FLOOR
                m.beam(w.pt(.5, z, .08), w.pt(w.length-.5, z+FLOOR*.8, .08), .1, "dce5e4", 4)
    roof(m)


def roof(m):
    """Garden deck to the north. Plant and two stepped floors to the south."""
    z = DECK
    for x, y, wide, deep in [(-20, 42.15, 30.9, .5), (-35.2, 21.35, .5, 41.1), (-37.6, .55, 5.3, .5),
                             (-40.05, -12.05, .5, 24.7), (-22.45, -24.65, 35.7, .5),
                             (-4.85, 8.75, .5, 66.3)]:
        m.box(x, y, z, wide, deep, 1, RIBBED, bottom=False)
    m.box(-22, 32.5, z, 15.5, 13.5, .5, "7d4a33", top=turf("72864a"), bottom=False)
    for ring in [[(-18, 21.5), (-9, 21.5), (-8, 15.5), (-17.5, 13)],
                 [(-17.5, 11.2), (-8, 13.8), (-7.6, 4), (-13, 2.6)],
                 [(-12, .8), (-7.4, 2), (-7.4, -8), (-9.6, -8)]]:
        m.prism(ring[::-1], z, z+.6, "7d4a33", "8d7650")
    if m.detail:
        for x, y in [(-16, 20.3), (-11.5, 19.7), (-12, 14.7), (-9.5, 6), (-10.6, .6)]:
            m.column(x, y, z+.6, 1, 1, "ece7da", 10, cap="b9ad93")
        for x, y in [(-14, 17.5), (-10, 9.5), (-8.8, -4.5), (-27, 27.8), (-16.5, 37)]:
            m.tree(x, y, z+.5, 3.6, "oak")
    # Open plant pen and cooling towers along the west edge.
    parapet(m, (-34.6, 13, -21, 24.5), z, FRAME, 4.2, .3)
    m.box(-27.8, 18.7, z, 9.4, 7, 2.8, "a9b0b2", bottom=False)
    m.box(-34, 4.4, z, 2.4, 6, 3, "a9b0b2", bottom=False)
    m.box(-28.8, 5.6, z, 7.6, 8, 5.6, "c0c3c0", bottom=False)
    m.box(-20.7, 5.2, z, 4.6, 11.5, 5, "aab0b1", bottom=False)
    for x, y, high, r in [(-30.7, 5.6, 5.6, 1.6), (-26.9, 5.6, 5.6, 1.6),
                          (-20.7, 1.5, 5, 1.6), (-20.7, 5.2, 5, 1.6), (-20.7, 8.9, 5, 1.6)]:
        m.column(x, y, z+high, r, .6, "d8dbd6", 14 if m.detail else 8, cap="3f474c")
        if m.detail:
            m.box(x, y, z+high+.62, 2.8, .3, .1, "c9cecb", bottom=False)
            m.box(x, y, z+high+.62, .3, 2.8, .1, "c9cecb", bottom=False)
    first, second = z+6, 85.34
    m.box(-23.8, -11.6, z, 25.4, 18.6, first-z, RIBBED, top=ROOF, bottom=False)
    parapet(m, (-36.5, -20.9, -11.1, -2.3), first, RIBBED, .5)
    m.box(-26.4, -10.4, first, 17, 13, second-first, "9aa0a4", top=ROOF, bottom=False)
    for a, b, base, h, n in [((-36.5, -20.9), (-11.1, -20.9), z, 6, 5),
                             ((-11.1, -20.9), (-11.1, -2.3), z, 6, 3)]:
        w = m.wall(a, b)
        for i in range(n):
            on = occupied(97, i, n, 25)
            w.panel(w.length*(i+.5)/n, base+1, w.length/n-1.2, 3,
                    window("8a9696") if on and n == 3 else PANE, .07)
    if m.detail:
        for j in range(1, 10):
            for w in m.walls(rectangle(-26.4, -10.4, 17, 13)):
                w.panel(w.length/2, first+j*1.05, w.length, .14, "868c91", .04)
    m.box(-23, -8, second, 2.2, 1.8, 1.0, "a9b0b2", bottom=False)
    m.box(-31, -13, second, 1.4, 1.2, .8, "a9b0b2", bottom=False)


def build(m):
    store(m)
    iron_front(m)
    tower(m)
