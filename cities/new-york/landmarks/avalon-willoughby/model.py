"""Glass mosaic, pale panels and a low west wing above a stepped podium."""
from art import circle, curtain, glass, metal, pavers, rectangle, turf, warm, window

PLACE = dict(name="Avalon Willoughby Square", at=[-73.98483336, 40.69172584], angle=-3.026,
             group="tower", order=133, detail=84, view=[-2, 10, 94.0, 17.3, 57, 30],
             anchor=[-2, 19, 190.5], replace=[[-6.28, 6.22, 9, 9]])

# Volumes read from the 2017 survey, in metres above the sidewalk.
WEST, STEP, NOTCH, EAST = -25.7, -22.2, 3.0, 25.2
SOUTH, MID, NORTH = 6.5, 12.0, 30.9
WING, LEDGE, TERRACE, BAR, ROOF = 89.5, 92.0, 163.5, 177.6, 181.36
FLOOR = 3.04

PALE = "d8d4c9"
STONE = "bcb4a7"
TRIM = "eceae2"
NAVY = curtain("54719c")
SKY = curtain("7ba0ba")
TEAL = "a3bfc3"
SHADE = "39424c"
LOUVRE = "8d8279"
TILES = ("a9c4cf", "c5d3d5", glass("445a70"), glass("5777a0"), "8dafc3")


def noise(*key):
    """A repeatable integer, so both detail levels share every pane."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k)+977))*16777619) & 0xffffffff
        n ^= n >> 13
    return n


def span(w, a, b, z, top, paint, out=0):
    w.panel((a+b)/2, z, b-a, top-z, paint, out)


def lines(m, w, a, b, z, top, paint, h=.16):
    """Slab edges on the common floor grid."""
    if m.detail:
        for j in range(1, 60):
            y = j*FLOOR
            if z+.5 < y < top-.5:
                span(w, a, b, y-h/2, y+h/2, paint, .06)


def mosaic(m, w, a, b, z, top, seed):
    """Staggered glass runs over a room-lit curtain wall."""
    span(w, a, b, z, top, SKY)
    lines(m, w, a, b, z, top, "6c8497")
    for j in range(int(z/FLOOR), 60):
        low, high = max(z, j*FLOOR+.12), min(top, (j+1)*FLOOR-.12)
        if high-low < 1:
            continue
        s, i = a, 0
        while s < b-.8:
            r = noise(seed, j, i)
            e = min(b, s+1.45*(1+r % 4))
            if (r >> 5) % 100 < 49:
                span(w, s+.05, e-.05, low, high, TILES[(r >> 12) % 5], .09)
            elif m.detail and (r >> 5) % 100 < 78:
                span(w, s, e, high-.42, high, TRIM, .11)
            s, i = e, i+1


def navy(m, w, a, b, z, top, vents=()):
    span(w, a, b, z, top, NAVY)
    lines(m, w, a, b, z, top, "445a80", .13)
    if m.detail:
        for s in vents:
            for j in range(int(z/FLOOR)+1, int(top/FLOOR)):
                span(w, s-.7, s+.7, j*FLOOR+.12, j*FLOOR+.62, SHADE, .1)


def panes(m, w, s, width, z, top, seed, grille=True):
    """One column of separate apartments. About one room in five is lit.

    At a distance the dark rooms merge into bands and the lit rooms remain.
    """
    if not m.detail:
        for low, high in ((z, min(top, LEDGE-.9)), (max(z, LEDGE+2.4), top)):
            if high-low > 3:
                span(w, s-width/2, s+width/2, low, high, glass("7d929f"), .055)
    for j in range(int(z/FLOOR), 60):
        low = j*FLOOR+.75
        if low < z or low+1.95 > top or abs(low+.7-LEDGE) < 1.9:
            continue
        r = noise(seed, j) % 23
        if not m.detail and r > 4:
            continue
        paint = warm("647d8c") if r < 3 else window("6c8a9e") if r < 5 else glass("57748c")
        span(w, s-width/2, s+width/2, low, low+1.95, paint, .08)
        if m.detail and grille:
            span(w, s-width*.36, s+width*.36, low-.5, low-.06, SHADE, .08)


def roof(m, ring, deck, top, paint, rim=TRIM, t=.38):
    """Deck behind a parapet. The outside of the parapet belongs to the wall."""
    m.cap(ring, deck, paint)
    n = len(ring)
    inner = []
    for i in range(n):
        p, q, r = ring[i-1], ring[i], ring[(i+1) % n]
        a, b = m.wall(p, q), m.wall(q, r)
        # Axis-aligned corners: move in along both normals.
        inner.append((q[0]-t*(a.sn+b.sn), q[1]+t*(a.cs+b.cs)))
    for i in range(n):
        a, b, c, d = ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), rim)
        m.quad((*c, deck), (*d, deck), (*d, top), (*c, top), rim)


def podium(m, ring, deck, top, sides, seed, floor=pavers("cbc6ba")):
    """Pale panel base with wide dark windows over a glazed ground floor."""
    for i, w in enumerate(m.walls(ring)):
        span(w, 0, w.length, -3.4, top, STONE)
        if i not in sides:
            continue
        n = max(1, round(w.length/5.1))
        step = w.length/n
        rows = max(1, int((top-6.7)/3.05))
        span(w, .35, w.length-.35, .3, 5.0, glass("3a4a55"), .07)
        for k in range(n):
            s = step*(k+.5)
            if noise(seed, i, k, 9) % 5 < 2:
                span(w, s-step*.4, s+step*.4, .55, 4.2, warm("6c675a"), .12)
            if m.detail:
                span(w, step*k-(.0 if k else -.3), step*k+(.3 if k else .6), .3, 5, STONE, .17)
            for j in range(rows):
                z = 7.15+j*(top-6.7)/rows
                r = noise(seed, i, j, k) % 11
                paint = warm("6e7f86") if r < 2 else glass("4a6478")
                wide = min(3.5, step*.72) if (k+i) % 4 != 1 else min(2.5, step*.5)
                span(w, s-wide/2, s+wide/2, z, z+2.05, paint, .08)
                if m.detail:
                    span(w, s-wide*.2-.05, s-wide*.2+.05, z, z+2.05, SHADE, .12)
                    span(w, s-.85, s+.85, z-.48, z-.05, "6f6a63", .08)
        if m.detail:
            for j in range(rows):
                y = 6.62+j*(top-6.7)/rows
                span(w, 0, w.length, y-.05, y+.05, "8d867b", .05)
        # Thin canopy between the shops and the apartments.
        w.box(w.length/2, 5.0, w.length, .9, .5, metal("4a4f55"), .4)
    roof(m, ring, deck, top, floor, "c9c3b8")


def base(m):
    podium(m, [(-29.3, -35.9), (-5.6, -35.8), (-5.6, -5), (-29.79, -5)],
           11.2, 12.2, (3,), 1)
    podium(m, [(-29.79, -5), (-25.2, -5), (-25.2, 30.5), (-14.7, 30.5),
               (-14.7, 35.86), (-30.43, 35.94)], 17.9, 18.9, (4, 5), 2)
    podium(m, [(-14.7, 30.5), (3.2, 30.5), (3.2, 35.77), (-14.7, 35.86)],
           10.9, 11.8, (2,), 3)
    podium(m, [(24.7, 14.9), (30.43, 14.9), (30.42, 35.64), (3.2, 35.77),
               (3.2, 30.5), (24.7, 30.5)], 24.4, 25.5, (1, 2), 4)
    podium(m, [(24.7, 7.51), (30.43, 7.51), (30.43, 14.9), (24.7, 14.9)],
           10.0, 10.8, (1,), 5)
    # Courtyard floor and the narrow glazed roof along the lot line.
    m.prism(rectangle(-2.7, 3.5, 11.6, 17), -3.4, 11.0, STONE, pavers("c4bfb3"))
    lane = [(-5.6, -35.8), (.66, -35.72), (.12, -5), (-5.6, -5)]
    m.prism(lane, -3.4, 7.2, STONE, glass("5e7988"))
    if m.detail:
        for k in range(16):
            m.box(-2.6, -34.6+k*1.93, 7.2, 5.6, .22, .3, TRIM, bottom=False)
    # Planted south terrace, two rounded lawns as seen from above.
    for x, y, rx, ry in ((-23.4, -17.3, 4.0, 3.0), (-14.6, -20.6, 7.2, 4.6)):
        ring = [(x+(px-x)*rx, y+(py-y)*ry) for px, py in circle(x, y, 1, 20)]
        m.prism(ring, 11.2, 11.55, "a9a28f", turf("7c9d5b"))
    for x, y in ((-27, -21.5), (-25.6, -25), (-7.6, -16.2), (-18.5, -27)):
        m.tree(x, y, 11.2, 3.6, "oak")


def tower(m):
    # North, from Duffield Street to Bridge Street.
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    n = w.length
    span(w, 0, 12.9, 10.5, ROOF, PALE)
    span(w, 4.4, 7.1, 25, 160, "dedad0", .04)
    for s, width, seed in ((1.05, 2.0, 21), (3.25, 1.9, 22), (8.4, 1.8, 23), (11.7, 1.6, 24)):
        panes(m, w, s, width, 25, TERRACE if s < 9 else BAR, seed)
    span(w, 9.45, 10.75, 25, BAR, TEAL, .06)
    lines(m, w, 0, 12.9, 25, TERRACE, "a9a69c", .09)
    navy(m, w, 12.9, 20.6, 10.5, ROOF, (14.9, 18.9))
    mosaic(m, w, 21.2, n, 10.5, TERRACE, 31)
    navy(m, w, 21.2, n-(STEP-WEST), TERRACE, ROOF, (24.5, 29.5, 34.5, 39.5, 44.5))
    span(w, 20.6, 21.2, TERRACE, ROOF, NAVY)
    span(w, 20.6, 21.2, 10.5, TERRACE, TRIM)
    w.box(20.9, 11, .6, .35, TERRACE-11, TRIM, .17)

    # Bridge Street, the lower wing continuing south from the slab.
    w = m.wall((WEST, NORTH), (WEST, -13))
    mosaic(m, w, 0, NORTH-MID, 10.9, TERRACE, 32)
    mosaic(m, w, NORTH-MID, w.length, 10.9, WING, 33)
    navy(m, m.wall((STEP, NORTH), (STEP, MID)), 0, NORTH-MID, TERRACE-1, ROOF, (5, 13))
    mosaic(m, m.wall((WEST, -13), (-8.2, -13)), 0, 17.5, 10.9, WING, 34)
    mosaic(m, m.wall((-8.2, -13), (-8.2, MID)), 0, 25, 10.9, WING, 35)

    # South, a framed mosaic, a navy reveal and the nearly blank pale bar.
    w = m.wall((WEST, MID), (NOTCH, MID))
    mosaic(m, w, 0, 21.4, 87.8, TERRACE, 36)
    navy(m, w, 21.4, w.length, 10.9, TERRACE, (23.6, 26.7))
    span(w, 17.4, 21.4, 10.9, 87.8, NAVY)
    navy(m, w, STEP-WEST, w.length, TERRACE, ROOF, (7, 12, 17, 23.6, 26.7))
    w.box(21.4, 87.8, .75, .4, TERRACE-87.8, TRIM, .2)
    w.box(10.7, TERRACE-.75, 21.4, .4, .75, TRIM, .2)
    navy(m, m.wall((NOTCH, MID), (NOTCH, SOUTH)), 0, MID-SOUTH, 10.9, BAR, (2.7,))
    w = m.wall((NOTCH, SOUTH), (EAST, SOUTH))
    span(w, 0, w.length-1.5, 0, BAR, PALE)
    span(w, w.length-1.5, w.length, 0, BAR, NAVY)
    span(w, 11.7, 13.3, 84, BAR-1, TEAL, .05)
    panes(m, w, 12.5, 1.5, 84, BAR, 25, False)
    lines(m, w, 0, w.length-1.5, 12, BAR, "b7b4a9", .11)
    if m.detail:
        for k in range(1, 9):
            if k != 5:
                span(w, k*2.32-.05, k*2.32+.05, 12, BAR, "bfbcb1", .05)

    # Duffield Street, navy shoulder beside the punched pale face.
    w = m.wall((EAST, SOUTH), (EAST, NORTH))
    navy(m, w, 0, MID-SOUTH, 10, BAR, (1.4, 4.2))
    span(w, MID-SOUTH, w.length, 10, ROOF, PALE)
    lines(m, w, MID-SOUTH, w.length, 25, TERRACE, "a9a69c", .09)
    for s, width, seed in ((7.9, 1.8, 41), (11.9, 1.8, 42), (15.9, 1.7, 43),
                           (19.4, 1.5, 44), (23.3, 1.9, 45)):
        panes(m, w, s, width, 25, TERRACE if s > 9 else BAR, seed, s < 19)
    for a, b in ((12.95, 14.9), (20.4, 22.2)):
        span(w, a, b, 25, TERRACE, TEAL, .06)

    # Ventilation storey, then the ledge at the wing's roofline.
    for w, bays in ((m.wall((EAST, SOUTH), (EAST, NORTH)), ((7, 9.4), (11, 16.7), (18.4, 24.1))),
                    (m.wall((EAST, NORTH), (WEST, NORTH)), ((.3, 4.2), (7.5, 12.6)))):
        for a, b in bays:
            span(w, a, b, LEDGE-.35, LEDGE+1.85, LOUVRE, .1)
    w = m.wall((EAST, NORTH), (WEST, NORTH))
    w.box(w.length-6.7, LEDGE-.45, 13.4, .5, .75, "59646f", .2)
    w = m.wall((WEST, NORTH), (WEST, MID))
    w.box(w.length/2, LEDGE-.45, w.length, .5, .75, "59646f", .2)

    # Projecting navy crown at Willoughby and Duffield.
    crown = [(EAST-.3, 16.3), (EAST+.5, 16.3), (EAST+.5, NORTH+.3), (14.4, NORTH+.3),
             (14.4, NORTH-.1), (EAST-.3, NORTH-.1)]
    for i, w in enumerate(m.walls(crown)):
        if i in (0, 1, 2, 3):
            navy(m, w, 0, w.length, TERRACE+1, ROOF,
                 {1: (4.5, 8.5, 12.4), 2: (2.5, 6, 9.4)}.get(i, ()))
    m.cap(crown, ROOF+.01, TRIM)
    m.box(EAST+.12, 23.75, TERRACE-.1, .6, 14.9, 1.1, SHADE)
    m.box(19.9, NORTH+.05, TERRACE-.1, 10.9, .3, 1.1, SHADE)


def rooftops(m):
    slab = [(STEP, MID), (EAST, MID), (EAST, NORTH), (STEP, NORTH)]
    roof(m, slab, 179.7, ROOF, "b5b0a6")
    # Exposed face where the slab rises above the lower south bar.
    span(m.wall((NOTCH, MID), (EAST, MID)), 0, EAST-NOTCH, 176, ROOF, "e2e0d8")
    roof(m, [(NOTCH, SOUTH), (EAST, SOUTH), (EAST, MID), (NOTCH, MID)], 176, BAR, "d5d3cc")
    roof(m, [(WEST, MID), (STEP, MID), (STEP, NORTH), (WEST, NORTH)], 162.6, TERRACE, "d5d3cc")
    roof(m, [(WEST, -13), (-8.2, -13), (-8.2, MID), (WEST, MID)], 87.9, WING, "d9d7d0")

    # White service storey with its taller housings and two timber tanks.
    m.box(-1.6, 18.9, 179.7, 28.6, 13.0, 4.6, "e4e2da", bottom=False)
    m.box(-12.9, 17.6, 184.3, 6, 7, 5.4, "a6a29a", bottom=False)
    m.box(10, 20.6, 184.3, 5, 9, 3.7, "c9c6be", bottom=False)
    m.box(18.8, 22.3, 179.7, 11, 3.6, 4.3, "c5c8c8", bottom=False)
    for x, y in ((-1, 22.1), (3, 16.4)):
        m.column(x, y, 184.3, 2.35, 4.1, "a78b6b", 12 if m.detail else 8)
        m.column(x, y, 188.4, 2.55, 1.6, "8f7a63", 12 if m.detail else 8, .15)
    # Cooling fans and the long equipment row on the wing.
    for y in (8.1, 3.6, -.9):
        m.column(-20.2, y, 87.9, 2.15, 1.2, "8b9295", 14 if m.detail else 8, cap="343c42")
        if m.detail:
            m.column(-20.2, y, 89.1, .6, .2, "c3c7c6", 8)
    m.box(-12.4, -.6, 87.9, 3.6, 21.5, 1.5, "a9aeae", bottom=False)
    if m.detail:
        for k in range(8):
            m.box(-12.4, -9.8+k*2.6, 89.4, 2.7, 1.6, .5, "7f878a", bottom=False)
        for k in range(5):
            m.box(-7+k*2.1, 27.6, 179.7, 1.4, 2.4, 1.3, "9aa0a1", bottom=False)
        # Open lattice above the northeast roof lounge.
        for k in range(7):
            m.box(14.3+k*1.7, 27.5, 183.2, .16, 5.6, .22, TRIM)
        for y in (24.8, 27.5, 30.2):
            m.box(19.4, y, 183.0, 10.6, .2, .2, TRIM)
        for x in (14.3, 24.5):
            for y in (24.8, 30.2):
                m.box(x, y, 179.7, .22, .22, 3.3, TRIM)


def build(m):
    base(m)
    tower(m)
    rooftops(m)
