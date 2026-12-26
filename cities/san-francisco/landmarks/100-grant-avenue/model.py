"""100 Grant Avenue, with 88 Geary Street and 77 Maiden Lane.

Metres in the street grid. +X runs east along Geary, +Y north to Maiden Lane.
Wall planes, openings, ledges and roof levels follow the laser survey in source.json.
"""
from math import cos, pi, sin
from zlib import crc32
from art import ashlar, glass, metal, warm, window

W, S, N, E = -8.05, -21.3, 16.3, 28.55          # street planes and the east party wall
SPLIT, HALL, TOWER = 4.35, 10.3, 22.35          # joints between the three joined parts

PLACE = dict(
    name="100 Grant Avenue", at=[-122.4048889, 37.7880757], angle=9.2,
    group="building", view=[8, -4, 12, 18.75, 55, 42], detail=54,
    replace=[[(-8.6, -21.9), (28.75, -21.9), (28.75, 16.9), (-8.6, 16.9)]])

CREAM, BUFF, STUCCO = ashlar("e4dac3"), "d0c7b4", "ddd3bd"
TRIM, JOINT, SIDE = "ede4cf", "b9ae97", "cdc4b1"
ROOF, CURB, PLANT = "dedcd4", "e8e5dc", metal("a7aaa7")
IRON, BRONZE, GREY = metal("2f3435"), metal("4c463d"), metal("99968a")
PANE, SHADE, SHOP = glass("414d53"), glass("56646a"), glass("3a464a")
ROOM, BLACK = window("747f7f"), "35383b"
BACK = .3                                       # glass sits behind the wall face

# Openings along each front, then sill and head heights by floor.
GRANT = [(-19.45, -17.8), (-15.95, -14.3), (-12.6, -10.95), (-9.2, -7.5), (-5.5, -4), (-3.35, -1.65),
         (-1.1, .55), (2.5, 4.05), (5.7, 7.45), (9.1, 11), (12.65, 14.45)]
CORNER = [(-6.1, -4.45), (-2.85, -1.1), (.85, 2.5)]
GEARY = [(5.3, 7.9), (8.4, 12.4), (12.8, 15.7), (17.5, 20.2), (20.6, 24.5), (24.9, 27.5)]
LANE = [(-6.2, -4.5), (-3.8, -2), (-1.3, .5), (2, 3.7), (4.4, 6.1), (6.75, 8.6)]
LOW = [(7.1, 10.3), (11.65, 14.2), (15.25, 17.85), (18.95, 21.55), (22.35, 24.7)]
HIGH = [(7.5, 10.2), (11.5, 13.9), (15.3, 17.7), (19, 21.4), (22.7, 25.1)]


def build(m):
    fine = m.detail

    def block(x0, y0, x1, y1, z, top, paint, lid=None):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=lid, bottom=False)

    def front(a, b, start, sign):
        """A street wall. The second value turns a surveyed x or y span into a run."""
        w = m.wall(a, b)
        return w, lambda span: tuple(sorted(sign*(p-start) for p in span))

    def rect(w, a, b, z, top, paint, out=0):
        if b-a > .01 and top-z > .01:
            w.panel((a+b)/2, z, b-a, top-z, paint, out)

    def ledge(w, a, b, z, high, out, paint=TRIM):
        w.box((a+b)/2, z, b-a, out, high, paint, out/2)

    def opening(w, a, b, z, top, paint, cols=1, rows=2, frame=IRON):
        s, wide = (a+b)/2, b-a
        w.panel(s, z, wide, top-z, paint, -BACK if fine else .05)
        if not fine:
            return
        for p in (a, b):
            q = [w.pt(p, z, 0), w.pt(p, z, -BACK), w.pt(p, top, -BACK), w.pt(p, top, 0)]
            m.quad(*(q if p == a else q[::-1]), SIDE)
        m.quad(w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, -BACK), w.pt(a, z, -BACK), TRIM)
        m.quad(w.pt(a, top, -BACK), w.pt(b, top, -BACK), w.pt(b, top, 0), w.pt(a, top, 0), SIDE)
        for i in range(1, cols):
            w.panel(a+wide*i/cols, z, .09, top-z, frame, .05-BACK)
        for i in range(1, rows):
            w.panel(s, z+(top-z)*i/rows-.045, wide, .09, frame, .08-BACK)

    def skin(w, a, b, z, top, bands, paint):
        """A wall face with real holes up close, or one flat face far away."""
        if not fine:
            return rect(w, a, b, z, top, paint)
        for low, high, spans in bands:
            rect(w, a, b, z, low, paint)
            p = a
            for c, d in sorted(spans):
                rect(w, p, c, low, high, paint)
                p = d
            rect(w, p, b, low, high, paint)
            z = high
        rect(w, a, b, z, top, paint)

    def cope(w, a, b, roof, top, paint, thick=.4):
        """The top and back of a parapet whose outer face is already drawn."""
        m.quad(w.pt(a, top, 0), w.pt(b, top, 0), w.pt(b, top, -thick), w.pt(a, top, -thick), TRIM)
        m.quad(w.pt(b, roof, -thick), w.pt(a, roof, -thick), w.pt(a, top, -thick), w.pt(b, top, -thick), paint)

    def room(face, floor, bay):
        """The same scattered rooms stay lit at both levels of detail."""
        return ROOM if crc32(bytes((face, floor, bay, 2))) % 100 < 19 else \
            SHADE if (floor*3+bay*5+face) % 4 == 0 else PANE

    def floors(w, at, face, bays, levels, cols=1, wide=0):
        for f, (z, top) in enumerate(levels):
            for i, span in enumerate(bays):
                a, b = at(span)
                grow = wide if f == 0 else 0
                opening(w, a-grow, b+grow, z, top, room(face, f, i),
                        max(cols, 1+round((b-a+2*grow)/1.25)) if cols > 1 or not f else 1)
                if fine and f:
                    w.box((a+b)/2, z-.24, b-a+.5, .16, .2, TRIM, .08)

    def bands(at, bays, levels, wide=0):
        out = []
        for f, (z, top) in enumerate(levels):
            grow = wide if f == 0 else 0
            out.append((z, top, [(a-grow, b+grow) for a, b in map(at, bays)]))
        return out

    def grooves(w, spans, z, top):
        """Horizontal joints of the banded stone base."""
        for a, b in spans if fine else ():
            for i in range(round((top-z)/.64)):
                rect(w, a, b, z+.64*i, z+.64*i+.055, JOINT, .015)

    def shop(w, a, b, foot, top, bays, lit, surround=GREY):
        """Glazed shopfront in one wide opening, under a plain blank fascia."""
        out = -BACK if fine else .05
        rect(w, a, b, -3, foot+.3, surround, out)
        rect(w, a, b, foot+.3, top-1.45, SHOP, out)
        rect(w, a, b, top-1.45, top, surround, out)
        step = (b-a)/bays
        for i in range(bays):
            if i in lit:
                rect(w, a+step*i+.14, a+step*(i+1)-.14, foot+.45, top-1.6, warm("94795a"), out+.04)
        if fine:
            for i in range(bays+1):
                rect(w, max(a, a+step*i-.06), min(b, a+step*i+.06), foot+.3, top-1.45, BRONZE, out+.08)
            w.box((a+b)/2, top-1.5, b-a, .12, .12, BRONZE, out+.06)
            for p in (a, b):
                q = [w.pt(p, -3, 0), w.pt(p, -3, -BACK), w.pt(p, top, -BACK), w.pt(p, top, 0)]
                m.quad(*(q if p == a else q[::-1]), SIDE)
            m.quad(w.pt(a, top, -BACK), w.pt(b, top, -BACK), w.pt(b, top, 0), w.pt(a, top, 0), SIDE)

    def escape(w, a, b, levels, down, deep=.85):
        """Iron balconies and their ladders. Platforms and stairs stay in the overview."""
        for k, z in enumerate(levels):
            w.box((a+b)/2, z, b-a, deep, .1, IRON, deep/2+.02)
            if fine:
                for h in (.5, 1):
                    m.wire(w.pt(a, z+h, deep), w.pt(b, z+h, deep), .025, IRON)
                    for p in (a, b):
                        m.wire(w.pt(p, z+h, .05), w.pt(p, z+h, deep), .025, IRON)
                n = round((b-a)/.55)
                for i in range(n+1):
                    p = a+(b-a)*i/n
                    m.wire(w.pt(p, z+.1, deep), w.pt(p, z+1, deep), .018, IRON)
            if k:
                p, q, top = *down, levels[k-1]
                m.beam(w.pt(p, top, deep*.6), w.pt(q, z+.1, deep*.6), .07, IRON, 3)
                if fine:
                    m.beam(w.pt(p, top, deep*.95), w.pt(q, z+.1, deep*.95), .05, IRON, 3)

    # --- Roofs and the inner walls between them.
    low = [(W, S), (16.5, S), (16.5, 9.4), (HALL, 9.4), (HALL, N), (W, N)]
    m.cap(low, 26, ROOF)
    m.cap([(16.5, -17.6), (E, -17.6), (E, -4.1), (TOWER, -4.1), (TOWER, N), (HALL, N),
           (HALL, 9.4), (16.5, 9.4)], 29.8, ROOF)
    for a, b, top in (((HALL, N), (HALL, 9.4), 30.4), ((HALL, 9.4), (16.5, 9.4), 29.8),
                      ((16.5, 9.4), (16.5, -17.6), 29.95)):
        w = m.wall(a, b)
        rect(w, 0, w.length, 26, top, STUCCO)
    for y0, y1, top in ((-4.1, 2.9, 33.5), (2.9, 10.7, 35), (10.7, N, 32.9)):
        m.quad((TOWER, y0, top), (E, y0, top), (E, y1, top), (TOWER, y1, top), ROOF)
        m.quad((TOWER, y1, 29.8), (TOWER, y0, 29.8), (TOWER, y0, top), (TOWER, y1, top), STUCCO)
    m.quad((TOWER, -4.1, 29.8), (E, -4.1, 29.8), (E, -4.1, 34.3), (TOWER, -4.1, 34.3), STUCCO)
    m.quad((TOWER, 2.9, 33.5), (E, 2.9, 33.5), (E, 2.9, 36.1), (TOWER, 2.9, 36.1), STUCCO)
    m.quad((E, 10.7, 32.9), (TOWER, 10.7, 32.9), (TOWER, 10.7, 35.8), (E, 10.7, 35.8), STUCCO)
    m.quad((E, -3.7, 33.5), (TOWER, -3.7, 33.5), (TOWER, -3.7, 34.3), (E, -3.7, 34.3), CURB)
    m.quad((TOWER, -4.1, 34.3), (E, -4.1, 34.3), (E, -3.7, 34.3), (TOWER, -3.7, 34.3), CURB)
    block(TOWER, 2.92, E-.4, 3.3, 35, 36.1, CURB)
    block(TOWER, 10.3, E-.4, 10.68, 35, 35.8, CURB)

    # Blank party wall on the east, stepped with the roofs behind it.
    east = m.wall((E, S), (E, N))
    for y0, y1, roof, top in ((S, -17.6, 28.6, 30.1), (-17.6, -4.1, 29.8, 31.05), (-4.1, 2.9, 33.5, 34.3),
                              (2.9, 10.7, 35, 36.1), (10.7, N, 32.9, 33.8)):
        rect(east, y0-S, y1-S, -3, top, STUCCO)
        cope(east, y0-S, y1-S, roof, top, CURB)

    # Sloped studio glass above the eastern half of the Geary front.
    def slope(x0, x1, y0, y1, lift, paint):
        z = lambda y: 28.6+(y+20.9)*.8/3.3+lift
        m.quad((x0, y0, z(y0)), (x1, y0, z(y0)), (x1, y1, z(y1)), (x0, y1, z(y1)), paint)
    slope(16.5, E, -20.9, -17.6, 0, CURB)
    m.quad((16.5, -20.9, 27.9), (E, -20.9, 27.9), (E, -20.9, 28.6), (16.5, -20.9, 28.6), CURB)
    m.quad((16.5, -17.6, 29.4), (E, -17.6, 29.4), (E, -17.6, 29.8), (16.5, -17.6, 29.8), CURB)
    m.quad((16.5, -17.6, 26), (16.5, -20.9, 26), (16.5, -20.9, 28.6), (16.5, -17.6, 29.4), STUCCO)
    m.tri((16.5, -17.6, 29.4), (16.5, -17.6, 29.95), (16.5, -17.65, 29.4), STUCCO)
    for x0, x1 in ((16.95, 22.15), (22.65, 27.9)):
        slope(x0, x1, -20.7, -17.8, .06, SHADE)
        if fine:
            for i in range(1, 6):
                x = x0+(x1-x0)*i/6
                slope(x-.04, x+.04, -20.7, -17.8, .1, GREY)
            slope(x0, x1, -19.3, -19.2, .11, GREY)

    # --- Grant Avenue: eleven bays grouped four, three and four.
    west, at = front((W, N), (W, S), N, -1)
    size = N-S
    shops = [at(p) for p in ((1.6, 15.3), (-5.4, .5), (-20.1, -6.8))]
    skin(west, 0, size, -3, 26.95, [(-3, 5.1, shops)]+bands(at, GRANT, LOW, .35), CREAM)
    floors(west, at, 0, GRANT, LOW, wide=.35)
    for (a, b), foot, n, lit in zip(shops, (.55, .35, .1), (6, 3, 6), ((0, 2, 3), (1,), (1, 2, 4))):
        shop(west, a, b, foot, 5.1, n, lit)
        ledge(west, a+.1, b-.1, 5.15, .2, 1.1, GREY)
    cope(west, 0, size, 26, 26.95, CURB)

    # --- Geary Street: the banded corner returns for three bays.
    south, at = front((W, S), (E, S), W, 1)
    joint = SPLIT-W
    span = at((-6.7, 3.3))
    skin(south, 0, joint, -3, 26.95, [(-3, 5.1, [span])]+bands(at, CORNER, LOW, .35), CREAM)
    floors(south, at, 1, CORNER, LOW, wide=.35)
    shop(south, *span, 0, 5.1, 5, (0, 3))
    ledge(south, span[0]-.1, span[1]+.1, 5.15, .2, .38, GREY)
    cope(south, .4, joint, 26, 26.95, CURB)

    # The 88 Geary front has two groups of broad three-part windows.
    size = E-W
    wide = at((5.1, 15.7))
    doors = at((17.3, 27.3))
    skin(south, joint, size, -3, 27.9, [(-3, 3.2, [wide, doors]), (3.2, 5.1, [wide])]+bands(at, GEARY, HIGH), BUFF)
    floors(south, at, 2, GEARY, HIGH, cols=2)
    shop(south, *wide, -.35, 5.1, 5, (1, 2, 4))
    shop(south, *doors, -.6, 3.2, 5, (2,), BRONZE)
    ledge(south, wide[0]-.1, wide[1]+.1, 5.15, .2, .38, GREY)
    ledge(south, joint, size, 27.45, .4, .55)
    ledge(south, joint, size, 25.35, .22, .16)
    middle = at((4.35, 16.5))
    rect(south, *middle, 27.9, 28.2, BUFF)
    cope(south, *middle, 26, 28.2, CURB)
    cope(south, middle[1], size, 27.8, 27.9, CURB)
    m.quad((SPLIT, S+.4, 26.95), (SPLIT, S, 26.95), (SPLIT, S, 28.2), (SPLIT, S+.4, 28.2), STUCCO)
    m.quad((16.5, S, 27.9), (16.5, S+.4, 27.9), (16.5, S+.4, 28.2), (16.5, S, 28.2), STUCCO)
    if fine:                                    # slim piers frame each group of windows
        for x in (4.85, 16.05, 17.05, 27.98):
            south.box(x-W, 6.2, .5, .2, 21.2, BUFF, .1)
        for z, top in HIGH[:-1]:
            for x0, x1 in ((5.3, 15.7), (17.5, 27.5)):
                south.box((x0+x1)/2-W, top+.25, x1-x0, .1, .14, TRIM, .05)

    # --- Maiden Lane: corner block, plain seven-floor block and stair tower.
    north, at = front((E, N), (W, N), E, -1)
    size, tower, hall = E-W, E-TOWER, E-HALL
    dark = at((-7.1, 9.1))
    skin(north, hall, size, -3, 26.95, [(-3, 5.1, [dark])]+bands(at, LANE, LOW, .25), CREAM)
    floors(north, at, 3, LANE, LOW, wide=.25)
    shop(north, *dark, .3, 5.1, 7, (1, 4), BLACK)
    ledge(north, dark[0]-.1, dark[1]+.1, 5.15, .2, .44, GREY)
    cope(north, hall, size-.4, 26, 26.95, CURB)

    pair, single = [(17.6, 19.7), (19.95, 22.05)], [(14.1, 16.5)]
    steps = [(7.5, 9.7), (11.6, 13.8), (15.3, 17.5), (19, 21.2), (23, 25.2), (26.3, 28.5)]
    entry = [at(p) for p in ((10.9, 13.1), (17.3, 22.05))]
    skin(north, tower, hall, -3, 30.35, [(.4, 3.4, entry)]+bands(at, pair+single, steps), STUCCO)
    floors(north, at, 4, pair+single, steps, cols=2)
    for (a, b), n in zip(entry, (2, 4)):
        opening(north, a, b, .4, 3.4, SHOP if n == 2 else warm("94795a"), n)
    cope(north, tower, hall, 29.8, 30.35, CURB)
    ledge(north, tower, hall, 6.1, .16, .12)

    stair = [(25.6, 26.9), (23.5, 24.6)]
    steps = [(7.7, 9.6), (12.1, 14), (15.8, 17.7), (19.5, 21.4), (23.2, 25.1), (26.5, 28.4)]
    gate = at((23.6, 27.2))
    skin(north, 0, tower, -3, 33.8, [(-3, 4.6, [gate])]+bands(at, stair, steps), STUCCO)
    floors(north, at, 5, stair, steps)
    shop(north, *gate, .1, 4.6, 3, (1,), BRONZE)
    ledge(north, *at((23.3, 27.5)), 5.45, .18, .72, BRONZE)
    ledge(north, 0, tower, 6.45, .16, .12)
    cope(north, .4, tower, 32.9, 33.8, CURB)
    m.quad((TOWER, N, 29.8), (TOWER, N-.4, 29.8), (TOWER, N-.4, 33.8), (TOWER, N, 33.8), STUCCO)

    # The string course above the shops and the main belt wrap both corners.
    for w, a, b, c, d in ((west, 0, N-S, 1, 1), (south, 0, joint, 0, 0), (north, hall, E-W, 0, 0)):
        for z, high, out in ((6.55, .22, .16), (11.2, .32, .44)):
            ledge(w, a-c*out, b+d*out, z, high, out)
        if fine:
            ledge(w, a-c*.2, b+d*.2, 10.85, .35, .2)
            ledge(w, a-c*.12, b+d*.12, 24.95, .22, .12)
            ledge(w, a-c*.12, b+d*.12, 26.68, .27, .12)
    gaps = lambda w, spans, a, b: [(p, q) for p, q in zip([a]+[s[1] for s in spans], [s[0] for s in spans]+[b])]
    grooves(west, gaps(west, shops, 0, N-S), .5, 6.4)
    grooves(south, gaps(south, [span], 0, joint), .1, 6.4)
    grooves(north, gaps(north, [dark], hall, E-W), .6, 6.4)
    for w, run, bays, grow, a, b in ((west, lambda p: (N-p[1], N-p[0]), GRANT, .35, 0, N-S),
                                     (south, lambda p: (p[0]-W, p[1]-W), CORNER, .35, 0, joint),
                                     (north, lambda p: (E-p[1], E-p[0]), LANE, .25, hall, E-W)):
        spans = sorted((p-grow, q+grow) for p, q in map(run, bays))
        grooves(w, gaps(w, spans, a, b), 7.35, 10.3)

    # --- Fire escapes, two on Geary Street and one on Maiden Lane.
    escape(south, -3.5-W, -.2-W, (22.2, 18.5, 14.8, 11.6, 7), (-2.7-W, -1.1-W))
    escape(south, 12.7-W, 20.4-W, (22.1, 18.4, 14.7, 11, 7.1), (13.8-W, 15.3-W))
    escape(north, E+1.2, E+4.5, (22, 18.4, 14.7, 11.6, 6.7), (E+2, E+3.6))

    # --- Rooftop plant, skylights and masts.
    block(SPLIT, S+.4, SPLIT+.5, -2.6, 26, 27, CURB)
    block(11.7, -14.9, 15.95, -11, 26, 31.8, STUCCO, ROOF)
    block(6.6, -8.8, 9, -5.1, 26, 28.4, PLANT)
    block(9.3, -8.8, 11, -5.4, 26, 29.3, CURB)
    block(4.1, -7, 5, -2.9, 26, 28.4, CURB)
    block(5, -3.3, 8, -2.9, 26, 27.6, CURB)
    block(11.1, -9.9, 15.9, -8.5, 26, 27.5, PLANT)
    block(11.1, -4.2, 16.4, -3.8, 26, 27.9, CURB)
    for y in (-6, -7.9):
        m.column(7.6, y, 28.4, .55, 1.4, PLANT, 12 if fine else 6)
    for y0, y1 in ((-.2, .6), (1.05, 2.15), (3, 4.15), (5.35, 6.2)):   # roof monitors
        block(10.9, y0, 16.4, y1, 26, 27.45, SHADE, CURB)
    for box in ((1.2, 1, 2.8, 9.4), (1.2, -.5, 10.2, 1), (4.15, 2, 5.5, 9.4)):
        block(*box, 26, 27.35, PLANT)
    block(6.2, 4.5, 9.1, 8.9, 26, 27, CURB, SHADE)

    def hip(x, y, a, b, high):
        base = [(x-a, y-b), (x+a, y-b), (x+a, y+b), (x-a, y+b)]
        m.sides(base, 26, base, 26.2, CURB)
        for p, q in zip(base, base[1:]+base[:1]):
            m.tri((*p, 26.2), (*q, 26.2), (x, y, high), SHADE)
    hip(1.1, -12, 1.7, 1.3, 27.1)
    hip(1.1, -5.5, 1.7, 1.3, 26.85)
    hip(7.5, -11.6, 1.1, 1.1, 27)

    # Long vaulted skylight on the upper roof.
    block(18, -7.3, 21.95, -2.2, 29.8, 30.15, CURB)
    n = 8 if fine else 4
    arc = [(19.97-1.35*cos(pi*i/n), 30.15+.32*sin(pi*i/n)) for i in range(n+1)]
    for (a, c), (b, d) in zip(arc, arc[1:]):
        m.quad((b, -7, d), (b, -2.5, d), (a, -2.5, c), (a, -7, c), SHADE)
        for y, p, q in ((-7, a, b), (-2.5, b, a)):
            m.tri((p, y, c if p == a else d), (q, y, d if q == b else c), (19.97, y, 30.15), CURB)

    block(23.7, -2.2, 25.7, 1.3, 33.5, 34.7, PLANT)
    block(23.4, 6.3, 27.2, 9.6, 35, 35.9, PLANT)
    block(23.6, 3.8, 25.4, 5.2, 35, 36, PLANT)
    if fine:
        for x, y, z, r, h in ((26.4, 4.5, 35, .45, .9), (20, 11, 29.8, .35, .6), (13, 13, 29.8, .35, .6),
                              (24, -13.5, 29.8, .5, .7), (19, -13, 29.8, .35, .6), (-4, 11, 26, .3, .7),
                              (-4.5, -14, 26, .3, .6), (24, -6, 29.8, .45, .8), (26, -6, 29.8, .45, .8)):
            m.column(x, y, z, r, h, PLANT, 8)
    m.beam((-7.2, -20.4, 26), (-7.2, -20.4, 35.2), .08, metal("d9d8d0"), 6 if fine else 3, .04)
    for y in (-11, -8.4):
        m.beam((27.9, y, 31), (27.9, -9.7, 33.5), .07, IRON, 3)
    m.beam((27.9, -9.7, 29.8), (27.9, -9.7, 33.5), .09, IRON, 4 if fine else 3)
