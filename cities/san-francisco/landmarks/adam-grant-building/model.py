"""Adam Grant Building, 114 Sansome Street. Local metres, see source.json.

+X runs east along Bush Street. The main front looks west over Sansome Street.
"""
from math import cos, pi, sin
from zlib import crc32
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="Adam Grant Building", at=[-122.400495, 37.7914819], angle=9,
             group="building", order=90, detail=54, view=[1, -1, 30, 18.6, 26, 34],
             replace=[[(-17.8, -18.2), (24.1, -17.9), (24.6, -5.3), (20.9, -5.1),
                       (21.2, 9.3), (9.4, 9.6), (7.1, 10.9), (7.1, 20.1), (6, 20.3),
                       (-4.1, 21.6), (-4.1, 23.8), (-17.6, 23.5)]])

BRICK, TERRA, SHADE = brick("bb9d86"), "c9b29b", "a38a74"
STONE, REAR = "d0c8ba", brick("b2a08f")
DECK, TILE, PLANT = "a39788", "a18a78", metal("a3a29d")
PANE, IRON = glass("33424c"), metal("3b3a38")
ROOMS = window("8b7859"), window("7d7462"), window("94805c")

W, S, E, N = -17.7, -18.25, 23.6, 23.5         # lower street and party walls
EAST, COURT = 18.75, -1.9                       # upper east face, west side of light court
BELT, TERRACE, LEDGE, DECKZ, TOP = 10.85, 44.7, 46., 58., 59.5
PITCH, SILL = 3.83, 10.95                       # floors 3 to 11, from repeated sill returns
CROWN = (46.05, 49.85, 53.75)                   # sills of floors 12 to 14
D = .36                                         # window reveal
# Openings measured from gaps in the laser returns, as (start, end) in local X or Y.
BUSH = [(-16.4, -13), (-11, -6.2), (-5.2, -.4), (.65, 5.5), (6.3, 11.15), (12.1, 17), (19.3, 22.35)]
SANSOME = [(-16.6, -13.9), (-11.5, -7), (-5.9, -1.35), (-.1, 4.75), (6, 10.45), (11.6, 16.3), (18.7, 21.4)]
DOOR = 3                                        # arched entrance bay on Sansome


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def block(m, w, s, e, n, z, top, tint, cap=None):
    m.prism(rect(w, s, e, n), z, top, tint, cap=cap)


def slab(w, a, b, lo, hi, back, front, tint, sides=True, top=True, bottom=True):
    """Raised part of a wall, exposed faces only."""
    p, q = w.pt, w.model.quad
    q(p(a, lo, front), p(b, lo, front), p(b, hi, front), p(a, hi, front), tint)
    if sides:
        q(p(a, lo, back), p(a, lo, front), p(a, hi, front), p(a, hi, back), tint)
        q(p(b, lo, front), p(b, lo, back), p(b, hi, back), p(b, hi, front), tint)
    if top:
        q(p(a, hi, front), p(b, hi, front), p(b, hi, back), p(a, hi, back), tint)
    if bottom:
        q(p(a, lo, back), p(b, lo, back), p(b, lo, front), p(a, lo, front), tint)


def room(face, floor, bay, sash, share=15):
    k = crc32(f"grant/{face}/{floor}/{bay}/{sash}".encode())
    return ROOMS[k // 100 % 3] if k % 100 < share else None


def inset(ring, d):
    """Move every edge of a square-cornered ring inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        a = ((x > px)-(x < px), (y > py)-(y < py))
        b = ((nx > x)-(nx < x), (ny > y)-(ny < y))
        out.append((x-d*(a[1]+b[1]), y+d*(a[0]+b[0])))
    return out


def shaft(m, w, face, bays, sills, lo, hi, spandrel):
    """Dark recessed sheet, brick piers, then a spandrel under every window."""
    w.panel(w.length/2, lo, w.length, hi-lo, PANE, -D)
    stops = [0]+[v for bay in bays for v in bay]+[w.length]
    piers = list(zip(stops[::2], stops[1::2]))
    for i, (a, b) in enumerate(piers):
        slab(w, a, b, lo, hi, -D, 0, BRICK, m.detail or i in (0, len(piers)-1), False, False)
    for i, (a, b) in enumerate(bays):
        n = 3 if b-a > 4 else 2
        step = (b-a)/n
        for f, z in enumerate(sills):
            head = sills[f-1]+2.62 if f else lo
            slab(w, a, b, head, z, -D, -.08, spandrel, False, m.detail, m.detail)
            if m.detail:
                slab(w, a-.06, b+.06, z-.17, z+.02, -D, .12, TERRA)
                for k in range(n):              # sash meeting rails
                    w.panel(a+step*(k+.5), z+1.3, step, .09, IRON, -.29)
                if b-a > 4:
                    slab(w, a+.35, b-.35, head+.28, z-.42, -.08, -.02, TERRA, False, False, False)
            for k in range(n):
                tint = room(face, f+round(lo), i, k)
                if tint:
                    w.panel(a+step*(k+.5), z+.06, step-.5, 2.5, tint, -.31)
        slab(w, a, b, sills[-1]+2.62, hi, -D, -.08, spandrel, False, False, m.detail)
        for k in range(1, n):
            slab(w, a+step*k-.22, a+step*k+.22, lo, hi, -D, -.05, BRICK, m.detail, False, False)


def base(m, w, face, bays, door=None):
    """Two-storey shop base below the bracketed belt."""
    top = 8.75
    stops = [0]+[v for bay in bays for v in bay]+[w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        slab(w, a, b, -1.8, 2.45, -D, .1, STONE, True, True, False)
        slab(w, a, b, 2.45, top, -D, 0, BRICK, True, False, False)
        if m.detail:
            slab(w, a, b, 2.4, 2.62, 0, .17, TERRA)
            slab(w, a, b, top-.5, top-.2, 0, .1, TERRA)
    for i, (a, b) in enumerate(bays):
        if i == door:
            entrance(m, w, a, b, top)
            continue
        c, n = (a+b)/2, 3 if b-a > 4 else 2
        step = (b-a)/n
        w.panel(c, -1.8, b-a, top+1.8, PANE, -D)
        slab(w, a, b, -1.8, .55, -D, -.12, IRON, False, True, False)
        slab(w, a, b, 4.75, 5.65, -D, -.12, IRON, False, m.detail, m.detail)
        for k in range(n):
            if crc32(f"shop/{face}/{i}/{k}".encode()) % 100 < 38:
                w.panel(a+step*(k+.5), .7, step-.45, 2.6, warm("8a7354"), -.31)
            tint = room(face, 2, i, k)
            if tint:
                w.panel(a+step*(k+.5), 5.8, step-.45, 2.7, tint, -.31)
        if m.detail:
            for k in range(n+1):
                x = min(max(a+step*k, a+.11), b-.11)
                slab(w, x-.09, x+.09, .55, top, -D, -.06, IRON, True, False, False)
            slab(w, a, b, 3.35, 3.5, -D, -.16, IRON, False)
            slab(w, a, b, 7.75, 7.86, -D, -.2, IRON, False)
            slab(w, a, b, top-.22, top, -D, -.06, IRON, False)
    # Frieze, cornice and brackets.
    slab(w, 0, w.length, top, 10.2, -D, .06, TERRA, True, False, True)
    slab(w, 0, w.length, 10.2, BELT, -D, .85, TERRA)
    if m.detail:
        slab(w, 0, w.length, top+.02, top+.26, .06, .2, TERRA)
        n = round(w.length/1.25)
        for i in range(n):
            x = w.length*(i+.5)/n
            slab(w, x-.17, x+.17, 9.72, 10.2, .06, .62, SHADE, True, False)
            w.panel(x+w.length/n/2 if i < n-1 else x, 9.2, .5, .36, SHADE, .09)


def entrance(m, w, a, b, top):
    """Deep arched porch with a plain ribbed vault, standing in for the coffers."""
    c, r, spring, deep = (a+b)/2, (b-a)/2-.35, 6.05, -2.3
    n = 12 if m.detail else 6
    p = w.pt
    arc = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for x0, x1 in ((a, c-r), (c+r, b)):
        slab(w, x0, x1, -1.8, top, -D, .06, TERRA, True, False, False)
    for (x, z), (u, v) in zip(arc, arc[1:]):
        m.quad(p(x, z, .06), p(u, v, .06), p(u, top, .06), p(x, top, .06), TERRA)
        m.quad(p(x, z, deep), p(u, v, deep), p(u, v, .06), p(x, z, .06), SHADE)
    for x, y0, y1 in ((c-r, .06, deep), (c+r, deep, .06)):
        m.quad(p(x, -1.8, y0), p(x, -1.8, y1), p(x, spring, y1), p(x, spring, y0), TERRA)
    w.panel(c, -1.8, 2*r, spring+1.8+r, SHADE, deep)
    m.quad(p(c-r, .1, .06), p(c+r, .1, .06), p(c+r, .1, deep), p(c-r, .1, deep), STONE)
    w.panel(c, .1, 3.3, 4.6, PANE, deep+.06)
    w.panel(c, .2, 1.7, 2.5, warm("a5875c"), deep+.1)
    m.light(*p(c, 4.4, -.6), 5, "ffc78c")
    if m.detail:
        for x in (c-1.65, c-.85, c, c+.85, c+1.65):
            slab(w, x-.06, x+.06, .1, 4.7, deep+.06, deep+.18, IRON, True, False, False)
        for z in (2.75, 4.65):
            slab(w, c-1.7, c+1.7, z, z+.14, deep+.06, deep+.2, IRON, False)
        for y in (-.75, -1.5):                  # vault ribs
            for (x, z), (u, v) in zip(arc, arc[1:]):
                k = .94
                g = lambda s, t: (c+(s-c)*k, spring+(t-spring)*k)
                (x2, z2), (u2, v2) = g(x, z), g(u, v)
                m.quad(p(x2, z2, y), p(u2, v2, y), p(u, v, y), p(x, z, y), TERRA)
                m.quad(p(x2, z2, y-.2), p(u2, v2, y-.2), p(u2, v2, y), p(x2, z2, y), TERRA)
        slab(w, c-.32, c+.32, spring+r-.12, top+.05, .06, .3, STONE)
        for side in (-1, 1):                    # simplified swag, two drops
            path = [(c+side*(.35+1.75*t), 8.42-.42*sin(pi*t), .2) for t in (0, .25, .5, .75, 1)]
            path.append((c+side*2.12, 7.2, .2))
            m.rail([p(*q) for q in path], .13, STONE, 5)


def crown(m, w, face, bays, ends=(True, True)):
    """Three upper storeys, cornice and roof parapet."""
    shaft(m, w, face, bays, CROWN, TERRACE, 57.5, TERRA)
    slab(w, 0, w.length, 57.5, 58.8, -D, .1, TERRA, True, False, True)
    slab(w, 0, w.length, 58.8, TOP, -D, .7, TERRA)
    slab(w, 0, w.length, 48.75, 49., 0, .2, TERRA, True, True, True)
    if m.detail:
        n = max(3, round(w.length/1.05))
        for i in range(n):
            x = w.length*(i+.5)/n
            slab(w, x-.15, x+.15, 58.38, 58.8, .1, .5, SHADE, True, False)


def plain(m, a, b, z, top, sills, count, face, tint=REAR):
    """Rear or court wall with estimated single windows."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z, tint, 0)
    for f, s in enumerate(sills):
        for i in range(count):
            x = w.length*(i+.5)/count
            glow = room(face, f, i, 0, 13)
            if m.detail or glow:
                w.panel(x, s, 1.35, 2.05, glow or PANE, .05)
            if m.detail:
                slab(w, x-.8, x+.8, s-.16, s, 0, .14, TERRA)
                w.panel(x, s+1, 1.35, .08, IRON, .08)
    if not m.detail and sills:                  # dark columns, same rooms on top
        for i in range(count):
            x = w.length*(i+.5)/count
            for s in sills:
                w.panel(x, s, 1.35, 2.05, PANE, .03)


def body(m):
    west, bush = m.wall((W, N), (W, S)), m.wall((W, S), (E, S))
    sansome = [(N-b, N-a) for a, b in SANSOME[::-1]]
    street = [(a-W, b-W) for a, b in BUSH]
    floors = [SILL+.05+PITCH*i-(.27 if i else 0) for i in range(9)]
    door = len(SANSOME)-1-DOOR
    for w, face, bays, d in ((west, "w", sansome, door), (bush, "s", street, None)):
        base(m, w, face, bays, d)
        shaft(m, w, face, bays, floors, BELT, TERRACE-.3, BRICK)
        slab(w, 0, w.length, TERRACE-.3, LEDGE, -D, .12, TERRA, True, True, True)
        slab(w, 0, w.length, LEDGE-.28, LEDGE, .12, .34, TERRA)

    upper = [z for z in floors if z < 42]
    high = [z for z in floors+list(CROWN) if z > 27]
    court = [z for z in floors+list(CROWN)]
    # Party walls and the light court.
    plain(m, (E, S), (E, -5.7), -1.8, LEDGE, [z for z in upper if z > 38], 3, "e")
    plain(m, (E, -5.7), (EAST, -5.7), -1.8, LEDGE, [z for z in upper if z > 30], 1, "en")
    plain(m, (EAST, -5.), (COURT, -5.), 6, TOP, court, 6, "cs")
    plain(m, (COURT, -5.), (COURT, 10.35), 6, 61.5, court, 5, "cw")
    plain(m, (COURT, 10.35), (6.95, 10.35), 6, TOP, court, 3, "cn")
    plain(m, (6.95, 10.35), (6.95, 21.6), 6, TOP, high, 3, "ne")
    plain(m, (6.95, 21.6), (-4, 21.6), -1.8, TOP, high, 3, "nn")
    plain(m, (-4, 21.6), (-4, N), -1.8, TOP, [], 1, "nx")
    plain(m, (-4, N), (-12.7, N), -1.8, TOP, high, 2, "n")
    plain(m, (-12.7, N), (W, N), -1.8, LEDGE, [z for z in upper if z > 27], 1, "nw")

    # Crown above the corner terraces.
    x, y = W+.15, S+.15
    crown(m, m.wall((x, 18.35), (x, -13.1)), "cw", [(18.35-b, 18.35-a) for a, b in SANSOME[1:6][::-1]])
    crown(m, m.wall((-12.7, y), (EAST, y)), "cs", [(a+12.7, b+12.7) for a, b in BUSH[1:6]])
    for i, (a, b) in enumerate((((x, -13.1), (-12.7, -13.1)), ((-12.7, -13.1), (-12.7, y)),
                                ((-12.7, 18.35), (x, 18.35)), ((-12.7, N), (-12.7, 18.35)))):
        w = m.wall(a, b)
        crown(m, w, f"t{i}", [(1.05, w.length-1.05)])
    crown(m, m.wall((EAST, y), (EAST, -5.)), "te", [(1.5, 5.1), (7.9, 11.5)])

    # Corner terraces, inner parapet faces and the four restored urns.
    for w, s, e, n, inner in (
            (W, S, -12.7, -13.1, (((W+.4, -13.1), (W+.4, S+.4)), ((W+.4, S+.4), (-12.7, S+.4)))),
            (W, 18.35, -12.7, N, (((-12.7, N-.4), (W+.4, N-.4)), ((W+.4, N-.4), (W+.4, 18.35)))),
            (EAST, S, E, -5.7, (((EAST, S+.4), (E-.4, S+.4)), ((E-.4, S+.4), (E-.4, -6.1)),
                               ((E-.4, -6.1), (EAST, -6.1))))):
        m.cap(rect(w, s, e, n), TERRACE, DECK)
        for a, b in inner:                      # seen from the terrace side
            v = m.wall(b, a)
            v.panel(v.length/2, TERRACE, v.length, LEDGE-TERRACE, TERRA, 0)
            slab(v, 0, v.length, LEDGE-.02, LEDGE, -.4, 0, TERRA, False, True, False)
    n = 12 if m.detail else 6
    for ux, uy in ((-16.45, -17), (-16.45, 22.25), (22.35, -17), (22.35, -6.95)):
        m.box(ux, uy, TERRACE, 1.25, 1.25, 1.35, TERRA, bottom=False)
        if m.detail:
            m.lathe(ux, uy, [(.42, 46.05), (.42, 46.2), (.2, 46.4), (.52, 46.8), (.68, 47.25),
                             (.6, 47.5), (.36, 47.7), (.5, 47.8), (.38, 48.05), (.1, 48.25), (0, 48.4)], STONE, n)
        else:
            m.lathe(ux, uy, [(.3, 46.05), (.66, 47.2), (.45, 47.8), (0, 48.4)], STONE, n)

    # Rear wing and covered court floor.
    plain(m, (8.7, 9.7), (8.7, -5), 6, 26.55, [z for z in floors if z < 24], 5, "rw")
    plain(m, (20.75, -5), (20.75, 9.7), -1.8, 26.55, [z for z in floors if z < 24], 5, "re")
    plain(m, (20.75, 9.7), (8.7, 9.7), -1.8, 26.55, [], 1, "rn")
    m.cap(rect(8.7, -5, 20.75, 9.7), 25.4, DECK)
    curb(m, rect(8.7, -5, 20.75, 9.7), 25.4, 26.55, .3)
    m.cap(rect(COURT, -5, 8.7, 10.35), 6.9, "8d8a83")
    block(m, 8.75, -5, 14.6, -4, 25.4, 53.1, REAR, DECK)


def curb(m, ring, z, top, d):
    inner = inset(ring, d)
    m.cap(ring, top, TERRA, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, REAR)


def roof(m):
    x, y = W+.15, S+.15
    ring = [(-12.7, y), (EAST, y), (EAST, -5.), (COURT, -5.), (COURT, 10.35), (6.95, 10.35),
            (6.95, 21.6), (-4., 21.6), (-4., N), (-12.7, N), (-12.7, 18.35), (x, 18.35),
            (x, -13.1), (-12.7, -13.1)]
    m.cap(inset(ring, .4), DECKZ, DECK)
    curb(m, ring, DECKZ, TOP, .45)

    # Hipped penthouse over the west wing, with equipment housings on both hips.
    block(m, -12., -6.95, -2.9, 11.6, DECKZ, 63.4, REAR, TERRA)
    a, b, c, d = eaves = [(-11.35, -6.2), (-3.2, -6.2), (-3.2, 11.3), (-11.35, 11.3)]
    south, north = (-7.2, -2.2, 68.65), (-7.2, 7.4, 68.65)
    lift = lambda q: (*q, 63.42)
    m.tri(lift(a), lift(b), south, TILE)
    m.quad(lift(b), lift(c), north, south, TILE)
    m.tri(lift(c), lift(d), north, TILE)
    m.quad(lift(d), lift(a), south, north, TILE)
    block(m, -8.1, -6.1, -6.1, -2.9, 63.4, 66.1, PLANT)
    block(m, -8.1, 7.9, -6.1, 11.95, 63.4, 66.1, PLANT)
    m.box(-7.05, 7, 68.2, .8, .8, 1.25, PLANT)
    m.column(-6.95, 2.7, 68.3, .16, 9.2, metal("d8d8d3"), 6, upper=.07)
    block(m, -2.9, -7.4, COURT-.02, 10.35, DECKZ, 61.5, REAR, DECK)

    # Flat-roofed blocks to the north and stair heads to the south.
    pent = rect(-6, 11.6, 6, 20.2)
    m.sides(pent, DECKZ, pent, 63.45, REAR)
    m.cap(pent, 62.7, PLANT)
    curb(m, pent, 62.7, 63.45, .3)
    block(m, -6.1, 11.7, -3.2, 14.6, 62.7, 64.7, PLANT)
    block(m, -9.7, 11.6, -6, 17.6, DECKZ, 61.5, REAR, DECK)
    block(m, -14.9, 11.1, -11.3, 13.9, DECKZ, 60.3, PLANT)
    block(m, -10, -10.2, -6, -6.95, DECKZ, 61.5, REAR, DECK)
    block(m, -10, -13, -6, -10.2, DECKZ, 59.1, PLANT)
    block(m, -3.1, -13.4, -.7, -7.4, DECKZ, 61.3, PLANT)
    if m.detail:
        for i, (u, v, w, d, h) in enumerate(((3, -9, 1.6, 1.1, .8), (7.5, -13, 1.2, 1.2, .55),
                                              (13, -8.5, 2, 1.1, .7), (15.5, -13.2, .9, .9, .5))):
            m.box(u, v, DECKZ, w, d, h, PLANT, bottom=False)
        for v in range(8):                      # penthouse windows, west side
            m.wall((-12, 11.6), (-12, -6.95)).panel(1.5+v*2.2, 59.6, 1.2, 2.2, PANE, .04)
        m.box(-.68, -10.4, DECKZ, .06, 1, 2.1, IRON, bottom=False)
        for u, v in ((-1, 13), (2, 16.5), (4, 13)):
            m.box(u, v, 62.7, 1.2, 1.2, .5, PLANT, bottom=False)


def build(m):
    body(m)
    roof(m)
