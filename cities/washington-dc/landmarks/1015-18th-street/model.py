"""1015 18th Street NW: a six-bay glass front between two party walls."""
from art import ashlar, glass, metal, warm

PLACE = dict(
    name="1015 18th Street",
    at=[-77.0413812, 38.9031696],
    angle=0,
    group="building",
    order=132,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-9, 0, 17, 18.75, 50, 30],
)

# Survey outline, counterclockwise from the south end of the 18th Street front.
SW, SE, NE, NW = (-13.13, -18.26), (13.21, -17.36), (13.18, 17.97), (-13.19, 17.73)
BASE, DECK, TOP, HOUSE = -3, 36.75, 37.5, 41.3
SECOND, THIRD = 4.15, 7.75
RISE = (36.9-THIRD)/9

precast = ashlar("c9bfae")
gravel = "b9a78c"
white = "dcdad3"
pavers = "7d7b7a"
granite = "8d9196"
steel = "b4bdc1"
mullion = metal("a9bac2")
dark = metal("4b555b")
vision = glass("6b9fbb")
deep = glass("3f708a")
strip = glass("5487a1")
shop = glass("42525a")
room = warm("86a4a9")

# Lit runs on 18th Street as (storey above the canopy, bay, first light, lights).
FRONT = [(0, 1, 0, 4), (0, 4, 1, 2), (1, 0, 2, 2), (1, 3, 0, 3), (2, 2, 0, 4),
         (2, 5, 1, 3), (3, 1, 1, 2), (3, 4, 0, 4), (4, 0, 0, 3), (4, 3, 2, 1),
         (5, 2, 1, 3), (5, 5, 0, 2), (6, 1, 0, 2), (6, 4, 3, 1), (7, 0, 1, 1),
         (7, 3, 0, 4), (8, 2, 2, 2), (8, 5, 0, 1)]
REAR = {(1, 2), (1, 8), (2, 5), (3, 1), (3, 9), (4, 6), (5, 3), (6, 10),
        (6, 4), (7, 7), (8, 0), (8, 8), (9, 5)}


def front(m):
    w = m.wall(NW, SW)
    n, step = 6, w.length/6
    c = w.length/2
    light = (step-.8)/4
    # One curtain wall sheet owns the storeys over the shops.
    w.panel(c, BASE, w.length, SECOND-BASE, granite, 0)
    w.panel(c, SECOND, w.length, TOP-SECOND, vision, 0)
    for j in range(10):
        # Deeper glass hides each floor plate.
        w.panel(c, THIRD+j*RISE-.42, w.length, .92, deep, .09)
    for i in range(n+1):
        x = min(max(i*step, .22), w.length-.22)
        w.panel(x, THIRD-.42, .44 if i in (0, n) else .8, TOP-THIRD+.42, strip, .17)
    for j, i, k, count in FRONT:
        w.panel(i*step+.4+(k+count/2)*light, THIRD+j*RISE+.5,
                count*light-.12, RISE-.92, room, .09)
    # Projecting white metal cornice, closing the curtain wall.
    w.box(c, TOP-.12, w.length, .95, .62, "d9dcda", .22)

    # Shops, with the double-height lobby in the third bay.
    for i in range(n):
        x = (i+.5)*step
        if i == 2:
            w.panel(x, .05, step-1.15, 7, warm("a3a08d"), .09)
            if m.detail:
                for u in (-1.5, 1.5):
                    w.panel(x+u, .05, .12, 7, dark, .17)
                for z in (2.75, 4.2):
                    w.panel(x, z, step-1.15, .13, dark, .17)
                w.panel(x, .05, .09, 2.7, dark, .17)
                w.box(x, 2.7, 3.1, .4, .2, dark, .2)
            continue
        w.panel(x, .55, step-.75, 2.65, warm("6b7b7c") if i in (1, 4) else shop, .09)
        w.panel(x, 3.2, step-.75, .7, "3e4548", .13)
        w.panel(x, SECOND+.15, step-.75, 2.95, vision, .09)
        if m.detail:
            w.box(x, 3.94, step-.45, .22, .16, steel, .11)
            for u in (-1, 1):
                w.panel(x+u*(step-.75)/6, .55, .1, 2.65, steel, .17)
            for u in (-1, 0, 1):
                w.panel(x+u*light, SECOND+.15, .09, 2.95, mullion, .17)
    for i in range(1, n):
        w.box(i*step, BASE, .8, .5, THIRD-BASE-.4, granite, .16)
    # Canopy along the four middle bays: a slim beam on open brackets.
    span = 4*step+.9
    w.box(c, 7.3, span, .3, .62, steel, 1.72)
    w.box(c, 7.3, span, .3, .5, steel, .2)
    w.box(2.5*step, 7.12, step+.3, 1.5, .22, metal("c39a6b"), .9, top=steel)
    if m.detail:
        for i in range(17):
            u = c-span/2+.1+i*(span-.2)/16
            if abs(u-2.5*step) > step/2+.2:
                w.box(u, 7.42, .12, 1.25, .26, steel, .95)
        for i in range(n):
            for k in (1, 2, 3):
                w.panel(i*step+.4+k*light, THIRD-.42, .075, TOP-THIRD+.3, mullion, .15)
        for j in range(1, 10):
            for z in (-.44, .48):
                w.panel(c, THIRD+j*RISE+z, w.length, .07, mullion, .21)
        for i in range(1, n):
            for u in (-.4, .4):
                w.panel(i*step+u, THIRD-.42, .07, TOP-THIRD+.3, mullion, .21)
    m.light(*w.xy(2.5*step, 1.5), 5.8, 8, "ffd29a")


def rear(m):
    # Precast bays above the alley. The front renovation left this face alone.
    w = m.wall(SE, NE)
    n, step = 11, w.length/11
    c = w.length/2
    w.panel(c, BASE, w.length, DECK+.45-BASE, precast, 0)
    for j in range(10):
        z = 4.75+j*3.23
        w.panel(c, z, w.length-.9, 1.75, glass("4d626c"), .08)
        for i in range(n):
            if (j, i) in REAR:
                w.panel((i+.5)*step, z, step-.62, 1.75, warm("6c7c80"), .13)
    if m.detail:
        for i in range(1, n):
            w.panel(i*step, 4.4, .5, 33-.8, precast, .2)
        for s, wide in ((6, 5.2), (17, 1.3), (27, 5.2)):
            w.panel(s, -.4, wide, 3.2, "767d80", .09)


def slab(m, x0, x1, y0, y1, z, top, side, cap):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, side, top=cap, bottom=False)


def roof(m):
    ring = [SW, SE, NE, NW]
    m.cap(ring, DECK, gravel)
    # Terrace, raised membrane and the parapets that enclose them.
    slab(m, -11.2, -7.5, -17.6, 17.4, DECK, DECK+.14, pavers, pavers)
    slab(m, -9.3, 9.8, 10.6, 17.45, DECK, TOP, white, white)
    slab(m, -9.3, 9.8, -17.3, -10.4, DECK, TOP, white, white)
    slab(m, 5.8, 9.8, -10.4, 10.6, DECK, TOP, white, white)
    for i in (0, 1, 2):
        # South, east and north copings. The glass front has its own cornice.
        w = m.wall(ring[i], ring[(i+1) % 4])
        w.box(w.length/2, DECK, w.length, .3, .62, precast, -.17, top="d5d0c4")

    # Penthouse: glass toward the terrace, metal elsewhere, gravel within a rim.
    x0, x1, y0, y1 = -7.4, 5.8, -10.4, 10.6
    slab(m, x0, x1, y0, y1, DECK, HOUSE, "a4abad", "c4bbac")
    slab(m, -5.5, 4.1, -8.8, 5.4, HOUSE, HOUSE+.1, gravel, gravel)
    p = m.wall((x0, y1), (x0, y0))
    p.panel(9.2, DECK+.4, 16.4, 3.3, glass("5d8597"), .08)
    for s in (4, 11.5):
        p.panel(s, DECK+.4, 3.1, 3.3, warm("8ba3a6"), .14)
    for x, y, a, b in ((x0, .1, .55, 21.8), (x1, .1, .55, 21.8),
                       (-.8, y0, 12.65, .8), (-.8, y1, 12.65, .8)):
        m.box(x, y, HOUSE-.12, a, b, .59, "b4bcc0")
    # Cooling well at the north end.
    m.box(-2.6, 8.4, HOUSE, 8, 3, .12, "343b40", bottom=False)
    for x in (-4.6, -.6):
        m.box(x, 8.4, HOUSE+.12, 3.5, 1.8, .47, metal("6f7d85"), bottom=False)
    # South and north air handlers on the membrane.
    for x, y, a, b, h in ((-5, -13.3, 2.4, 2.1, 1.5), (-1, -13.3, 2, 2.1, 1.5),
                          (3.7, -12.9, 2.6, 1.3, 1.2), (5.6, 13.2, 2.8, 2, 1.1)):
        m.box(x, y, TOP, a, b, h, "bdb6a9", bottom=False)
        if m.detail:
            m.column(x+.35, y-.1, TOP+h, .45, .16, "444b4f", 10)
    if not m.detail:
        return
    for s in (4, 7, 10, 13, 16.2):
        p.panel(s-1.55, DECK+.4, .12, 3.3, steel, .2)
    m.box(4, 8.2, HOUSE, 3, .9, .22, white, bottom=False)
    m.box(4, 8.2, HOUSE+.22, 2.5, .45, .05, "30363a", bottom=False)
    m.box(-1.2, 4, HOUSE+.1, 1.5, 1.5, .4, white, bottom=False)
    for x, y in ((-4.2, -2.7), (-2.7, -3.6), (1.4, -2.6), (1.4, -5.8), (1.4, -7.2)):
        m.box(x, y, HOUSE+.1, .6, .6, .5, "8f9698", bottom=False)
    # Four hooded exhausts beside the penthouse and a flue near the alley.
    for y, b in ((4.7, 1.2), (-1.2, 1.2), (-4.1, 1.2), (-7.8, 1.9)):
        m.box(6.9, y, TOP, 1.3, b, .75, metal("99a2a6"), bottom=False)
    m.column(6.6, 8, TOP, .38, .8, steel, 10, cap="3b4145")
    m.column(10.8, 14.3, DECK, .5, 1.7, steel, 12, cap="3b4145")
    for y in (-13.2, -11, -6, 0, 6, 12):
        m.box(11.5, y, DECK, 2.9, .16, .22, "a99a85", bottom=False)
    for x, y in ((-1.3, 14.2), (2, 14.5)):
        m.box(x, y, TOP, 1, 1, .8, "a9adab", bottom=False)
    # Guard rail, furniture and seating on the terrace.
    rail = m.wall((-11.35, 17.2), (-11.35, -17.7))
    for h in (.65, 1.15):
        m.beam(rail.pt(0, DECK+h), rail.pt(rail.length, DECK+h), .035, steel, 4)
    for i in range(18):
        s = i*rail.length/17
        m.beam(rail.pt(s, DECK), rail.pt(s, DECK+1.15), .035, steel, 4)
    for x, y in ((-10.2, -3.9), (-8.5, -5.6), (-10.1, -16)):
        m.column(x, y, DECK+.14, .07, .72, steel, 6)
        m.column(x, y, DECK+.84, .5, .07, "eeeae0", 12)
        for u, v in ((-.75, .2), (.65, .5), (.1, -.8)):
            m.box(x+u, y+v, DECK+.14, .42, .42, .46, "dcdcd6", bottom=False)
    m.box(-8.5, -1.9, DECK+.14, 1.5, 2.2, .62, "5b5753", bottom=False)


def build(m):
    front(m)
    rear(m)
    # Exposed only where a neighbor stops short of the lot line.
    for a, b in ((SW, SE), (NE, NW)):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, DECK-BASE, precast, 0)
    roof(m)
