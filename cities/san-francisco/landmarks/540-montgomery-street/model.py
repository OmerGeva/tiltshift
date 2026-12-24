"""540-550 Montgomery Street, the 1931 building beside the Bank of Italy.

Local metres, 9 degrees off north. Montgomery Street is west (-X) and
Commercial Street is south (-Y). Large levels come from the laser survey.
Bay spacing and ornament are original estimates. See source.json.
"""
from art import ashlar, edges, glass, metal, pavers, window

PLACE = dict(name="540–550 Montgomery Street", at=[-122.402806, 37.7943966], angle=9,
             group="building", view=[0, 0, 19, 19.25, 42, 18], detail=50,
             replace=[[(-15.7, -9), (15.4, -9), (15.4, 8.3), (-15.7, 8.3)]])

STONE, SHADE, TRIM = "e5decc", "d3cbb8", "eee8d9"
BASE = ashlar("ddd6c5")
PANE, FRAME = glass("39454b"), "555b59"
ROOF, TERRACE = "c9c5ba", pavers("b7a68c")
ROOMS = ("8b7a5c", "857a66", "807054")

# The wall behind the piers. The north side steps out to meet the bank.
CORE = [(-15.1, -8.95), (16.1, -8.95), (16.1, 8.7), (-4.1, 8.7), (-4.1, 9.3), (-15.1, 8.92)]
UPPER = [(-14.6, -8.9), (-3.4, -8.9), (-3.4, -4.3), (16.1, -4.3),
         (16.1, 8.7), (-4.1, 8.7), (-4.1, 9.3), (-14.6, 8.94)]
FACE = .5
SHAFT, FLOOR, ATTIC, CORNICE, LEDGE, TOP = 12.4, 3.1, 31.0, 33.0, 34.6, 38.5


def pane(floor, bay, side):
    """A stable scatter of occupied rooms, the same at both detail levels."""
    n = (floor * 37 + bay * 23 + side * 59 + floor * bay * 11) % 29
    return window(ROOMS[n % 3]) if n < 6 else PANE


def block(w, a, b, z, top, out, paint, bottom=True, start=0):
    """A projecting piece of facade without its concealed back."""
    m, p = w.model, w.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), paint)
    m.quad(p(a, z, start), p(a, z, out), p(a, top, out), p(a, top, start), paint)
    m.quad(p(b, z, out), p(b, z, start), p(b, top, start), p(b, top, out), paint)
    m.quad(p(a, top, out), p(b, top, out), p(b, top, start), p(a, top, start), paint)
    if bottom:
        m.quad(p(a, z, start), p(b, z, start), p(b, z, out), p(a, z, out), paint)


def sash(w, s, z, width, h, paint, bars=2, rail=True):
    w.panel(s, z, width, h, paint, .04)
    if w.model.detail:
        for i in range(1, bars + 1):
            block(w, s - width/2 + width*i/(bars+1) - .035, s - width/2 + width*i/(bars+1) + .035,
                  z, z + h, .1, FRAME, False)
        if rail:
            block(w, s - width/2, s + width/2, z + h*.62, z + h*.62 + .07, .1, FRAME)


def street_front(m, w, bays, side):
    # The west front owns the shared corner.
    end = w.length + (FACE if side == 0 else 0)
    margin, pier = .45, 1.25
    pitch = (w.length - 2*margin) / bays
    centers = [margin + pitch*(i + .5) for i in range(bays)]
    half = (pitch - pier) / 2
    openings = [(c - half, c + half) for c in centers]
    piers = list(zip([0] + [b for _, b in openings], [a for a, _ in openings] + [end]))

    for a, b in piers:
        block(w, a, b, -1, 8.9, FACE + .04, BASE, False)
        block(w, a, b, 8.9, CORNICE, FACE, STONE, False)
    for i, (a, b) in enumerate(openings):
        s, width = (a + b)/2, b - a
        # Two clad floors, a plain third floor, then the recessed shafts.
        block(w, a, b, 4.25, 5.85, FACE + .04, BASE)
        block(w, a, b, 7.95, 8.9, FACE + .04, BASE)
        block(w, a, b, 8.9, 9.3, FACE, STONE)
        block(w, a, b, 11.7, SHAFT + .55, FACE, STONE)
        sash(w, s, 5.85, width, 2.1, pane(1, i, side))
        sash(w, s, 9.3, width, 2.4, pane(2, i, side))
        for f in range(6):
            z = SHAFT + f*FLOOR
            sash(w, s, z + .95, width, FLOOR - 1.25, pane(3 + f, i, side))
            if f:
                block(w, a, b, z - .3, z + .95, .2, SHADE)
            else:
                block(w, a, b, z + .55, z + .95, .2, SHADE)
            if m.detail:
                block(w, a, b, z + .82, z + .97, .36, TRIM)
                block(w, a, b, z + FLOOR - .32, z + FLOOR - .18, .34, TRIM)
        block(w, a, b, ATTIC - .3, ATTIC + .5, FACE, STONE)
        # Paired small attic lights below the cornice.
        w.panel(s, ATTIC + .5, width, 1.15, PANE, .04)
        block(w, s - .22, s + .22, ATTIC + .5, ATTIC + 1.65, FACE - .02, STONE, False)
        block(w, a, b, ATTIC + 1.65, CORNICE, FACE, STONE)

        # Ground floor. Two Montgomery bays hold recessed entrances.
        door = side == 0 and i in (0, 3)
        if door:
            w.panel(s, 0, width, 4.25, SHADE, .03)
            w.panel(s, .1, width*.62, 3.2, window("a08a63") if i == 0 else PANE, .06)
            if m.detail:
                block(w, s - .04, s + .04, .1, 3.3, .12, FRAME, False)
                block(w, s - width*.34, s + width*.34, 3.3, 3.45, .16, FRAME)
        else:
            sill = .55 if side == 0 else 1.05
            block(w, a, b, -1, sill, FACE - .06, BASE, False)
            sash(w, s, sill, width, 4.25 - sill,
                 window("988868") if (i + side) % 4 == 2 else PANE, 1 if side == 0 else 2)

    # Thin courses make the change from cladding to plaster readable.
    def course(z, h, out, paint):
        block(w, 0, w.length + (out if side == 0 else 0), z, z + h, out, paint)
    course(8.84, .14, FACE + .12, TRIM)
    course(ATTIC - .08, .16, FACE + .13, TRIM)
    course(CORNICE, .42, .72, TRIM)
    course(CORNICE + .42, .5, .86, SHADE)
    course(CORNICE + .92, .34, 1.48, TRIM)
    course(CORNICE + 1.26, LEDGE - CORNICE - 1.26, 1.62, TRIM)
    if m.detail:
        n = round(w.length / .86)
        for i in range(n):
            s = (i + .5)*w.length/n
            block(w, s - .17, s + .17, CORNICE + .5, CORNICE + .92, 1.36, STONE, True, .86)
        n = round(w.length / .43)
        for i in range(n):
            s = (i + .5)*w.length/n
            block(w, s - .11, s + .11, CORNICE + .1, CORNICE + .34, .81, STONE, True, .72)


def rim(ring, d):
    """Move every edge of a rectangular plan inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        def normal(p, q):
            u, v = q[0] - p[0], q[1] - p[1]
            n = (u*u + v*v)**.5
            return -v/n, u/n
        a, b = normal(ring[i-1], (x, y)), normal((x, y), ring[(i+1) % len(ring)])
        k = d / (1 + a[0]*b[0] + a[1]*b[1])
        out.append((x + (a[0] + b[0])*k, y + (a[1] + b[1])*k))
    return out


def light_court(m):
    """The plain north wall above the low roofs toward Clay Street."""
    w = m.wall(CORE[2], CORE[3])
    for f in range(8):
        z = 8.85 + f*FLOOR
        for i in range(6):
            s = 4.6 + i*2.72
            wide = 1.75 if i > 1 else 1.05
            w.panel(s, z, wide, 1.65, pane(f + 2, i, 2), .05)
            if m.detail:
                block(w, s - wide/2 - .06, s + wide/2 + .06, z - .16, z, .13, TRIM)
                block(w, s - .03, s + .03, z, z + 1.65, .1, FRAME, False)
    for s, width in ((8.5, 5.6), (15.7, 5.9)):
        w.panel(s, 35.65, width, 1.35, PANE, .05)
        w.panel(s - width*.3, 35.65, width*.2, 1.35, window(ROOMS[1]), .07)
        if m.detail:
            for i in range(1, 5):
                q = s - width/2 + width*i/5
                block(w, q - .04, q + .04, 35.65, 37, .12, FRAME, False)


def top_floor(m):
    m.sides(UPPER, LEDGE, UPPER, TOP + .55, STONE)
    inner = rim(UPPER, .28)
    m.cap(UPPER, TOP + .55, TRIM, [inner[::-1]])
    m.sides(inner[::-1], TOP, inner[::-1], TOP + .55, SHADE)
    m.cap(inner, TOP, ROOF)
    front, side = m.wall(UPPER[-1], UPPER[0]), m.wall(UPPER[0], UPPER[1])
    for w, n, k in ((front, 5, 0), (side, 3, 1)):
        pitch = w.length/n
        for i in range(n):
            s = pitch*(i + .5)
            w.panel(s, 35.75, 2.15, 1.05, PANE, .04)
            if (i + k) % 3 == 1:
                w.panel(s - .54, 35.75, 1.0, 1.05, window(ROOMS[0]), .06)
            if m.detail:
                for j in range(5):
                    q = s - 1.075 + 2.15*j/4
                    block(w, q - .03, q + .03, 35.75, 36.8, .1, FRAME, False)
    # Doors and windows open to the lower southeast terrace.
    w = m.wall(UPPER[2], UPPER[3])
    for i in range(5):
        w.panel(2.6 + i*3.45, 35.1, 2.1, 2.25, window(ROOMS[1]) if i in (0, 3) else PANE, .05)
        if m.detail:
            block(w, 2.57 + i*3.45, 2.63 + i*3.45, 35.1, 37.35, .11, FRAME, False)


def roof(m):
    # Survey: a southeast terrace, raised western deck and eastern bulkhead.
    m.box(6.35, -6.55, LEDGE, 19.4, 4.45, .42, "a7a49b", top=pavers("aaa79d"), bottom=False)
    m.box(6.35, -8.83, LEDGE, 19.4, .2, 1.05, STONE, bottom=False)
    m.box(15.98, -6.55, LEDGE, .2, 4.4, 1.05, STONE, bottom=False)
    m.box(-7.9, 4.65, TOP, 5.2, 7.5, .5, SHADE, top=TERRACE, bottom=False)
    m.box(13.1, -.35, TOP, 5.2, 6.1, 1.9, STONE, top="b8b5ab", bottom=False)
    m.box(11.5, 3.0, TOP, 2.4, 1.1, 1.5, "a9aca8", bottom=False)
    if not m.detail:
        return
    grey, dark = metal("a4aaa9"), metal("5e6666")
    m.box(13.1, -.35, TOP + 1.9, 5.45, 6.35, .13, TRIM)
    m.wall((10.5, 2.7), (10.5, -3.4)).panel(2, TOP + .05, .95, 1.75, dark, .04)
    # Roof plant. Positions and sizes are simplified from survey highs.
    for x, y, w, d, h in ((9.7, 5.7, 1.5, 1.5, 1.35), (5.2, 4.8, 2.0, 1.1, .75),
                          (1.2, 5.8, 1.2, 1.1, .7), (-1.0, -1.4, 1.5, 1.0, .65)):
        m.box(x, y, TOP, w + .2, d + .2, .16, dark, bottom=False)
        m.box(x, y, TOP + .16, w, d, h - .16, grey, bottom=False)
        m.column(x, y, TOP + h, .32, .1, dark, 10)
    m.column(-6.7, .2, TOP, .3, 1.75, grey, 10)
    m.beam((5.2, 4.2, TOP + .22), (5.2, -2.8, TOP + .22), .09, grey, 5)
    m.beam((5.2, -2.8, TOP + .22), (10.4, -2.8, TOP + .22), .09, grey, 5)
    for x, y, w in ((1.2, -6.1, 1.5), (4.1, -5.8, 1.1), (12.3, -6.4, 1.3)):
        m.box(x, y, LEDGE + .42, w, 1.0, .75, grey, bottom=False)
    # Low lounge furniture, planters and a guard rail on the west deck.
    for y in (2.1, 7.2):
        m.box(-8.9, y, TOP + .5, 2.0, .65, .4, "8f6d50", bottom=False)
    m.box(-7.0, 4.7, TOP + .5, 1.1, 1.1, .35, "6a5948", bottom=False)
    for x in (-12.9, -10.9, -8.0, -5.2):
        m.box(x, -7.9, TOP, 1.3, .5, .5, "74634f", bottom=False)
        m.box(x, -7.9, TOP + .5, 1.15, .38, .4, "68805a", bottom=False)
    corner = [(-14.3, 8.4), (-14.3, -8.6), (-3.8, -8.6)]
    for a, b in zip(corner, corner[1:]):
        m.beam((*a, TOP + 1.12), (*b, TOP + 1.12), .035, dark, 4)
        for i in range(8):
            t = i/7
            x, y = a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t
            m.beam((x, y, TOP + .5), (x, y, TOP + 1.12), .025, dark, 4)


def fire_escape(m, w):
    """A slim stack toward the east end of Commercial Street."""
    iron, s, out = metal("3e4545"), w.length - 5.8, FACE
    for f in range(7):
        z = 9.15 + f*FLOOR
        block(w, s - 1.65, s + 1.65, z, z + .08, out + .95, iron, True, out)
        for h in (.5, 1.0):
            m.rail([w.pt(s - 1.65, z + h, out), w.pt(s - 1.65, z + h, out + .95),
                    w.pt(s + 1.65, z + h, out + .95), w.pt(s + 1.65, z + h, out)], .025, iron, 4)
        for q in (-1.65, 0, 1.65):
            m.beam(w.pt(s + q, z, out + .95), w.pt(s + q, z + 1, out + .95), .025, iron, 4)
        if f < 6:
            for q in (.2, .7):
                m.beam(w.pt(s - 1.2, z + .08, out + q), w.pt(s + 1.1, z + FLOOR, out + q), .03, iron, 4)


def build(m):
    m.sides(CORE, -1, CORE, LEDGE, STONE)
    m.cap(CORE, LEDGE, ROOF)
    west, south = m.wall(CORE[-1], CORE[0]), m.wall(CORE[0], CORE[1])
    street_front(m, west, 5, 0)
    street_front(m, south, 9, 1)
    light_court(m)
    top_floor(m)
    roof(m)
    if m.detail:
        fire_escape(m, south)
        # A plain folded awning marks the second bay. No sign lettering.
        s, z = 5.45, 3.05
        a, b, c, d = [west.pt(s + q, h, o) for q, h, o in
                      ((-1.25, z, 1.65), (1.25, z, 1.65), (1.25, z + 1, FACE + .06), (-1.25, z + 1, FACE + .06))]
        cloth = "d8d9d3"
        m.quad(a, b, c, d, cloth)
        m.quad(d, c, b, a, cloth)
        block(west, s - 1.25, s + 1.25, z - .28, z, 1.65, cloth, True, 1.6)
