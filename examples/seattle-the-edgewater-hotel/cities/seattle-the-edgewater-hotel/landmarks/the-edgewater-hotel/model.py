"""The Edgewater Hotel on Pier 67, Seattle.

+X east, +Y north. Zero is the pier deck beside the entrance. The long wing
runs east to west along the bay, bends at B and ends in a broad block with a
folded fan roof. Entrances and the parking deck are on the north side.
"""
from math import cos, sin, radians, hypot
from art import Wall, glass, leaf, metal, pavers, standing_seam, warm

A, B = (-36.6, .1), (11.6, -37.5)
SOUTH, EAST, NORTH = -37.5, 116, -17.9
SPLIT = 30.5                    # where the grey block meets the ribbed wing
FOLD, FOLDS = 4.28, 24          # awning rhythm along the bay

_l = hypot(B[0]-A[0], B[1]-A[1])
_c, _s = (B[0]-A[0])/_l, (B[1]-A[1])/_l


def bay(s, out=0):
    """A point along the angled bay front, with positive `out` over water."""
    return (A[0]+s*_c+out*_s, A[1]+s*_s-out*_c)


def bend(inset, y):
    """Where a line parallel to the angled front meets an east-west line."""
    x, v = bay(0, -inset)
    return (x+(y-v)*_c/_s, y)


BLOCK = [A, bay(SPLIT), (-1.79, -4.87), (3.2, -8.45), (3.2, 21.2), (-36.6, 21.2)]
OUTLINE = [A, B, (EAST, SOUTH), (EAST, -34.6), (125, -34.6), (125, -21.7), (EAST, -21.7),
           (EAST, NORTH), (15.9, -17.4), (3.2, -8.45), (3.2, 21.2), (-36.6, 21.2)]

PLACE = dict(
    name="The Edgewater Hotel", at=[-122.3527, 47.6126], angle=0, group="attraction",
    view=[38, -12, 5, 18.12, 56, 30], detail=52,
    replace=[OUTLINE],
    lot=dict(surface="plaza", ground=[
        (-37.6, -.4), (11.2, -38.5), (125.2, -38.5), (125.2, -21.5), (116.2, -21.5), (116.2, -14.6),
        (31, -14.6), (31, -17.2), (15.8, -17.2), (3.4, -8.35), (3.4, 22.2), (-37.6, 22.2)]))

GREY, PALE = "aeb6bf", "c7ccd1"
RIB = standing_seam("c3cbd3")
TILE = "d2d6d8"
SHADE = "808b96"
FASCIA, SKIRT = "8a6750", standing_seam("5f493f")
ROOF, WHITE = "d9d8d2", "e6e8e8"
LOG, WOOD = "a9623c", "8d5236"
FRAME, RAIL = "c9a77e", "77604f"
APRON = "b9b5ab"
DARK = glass("3c4d5e")
LIT = warm("66727b")
SIGN = metal("a34239")


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+k*k*7+k*13+5) % 1009
    return n % 10 < 3


def pane(m, w, s, z, width, height, on, rail=True, out=.05):
    """A tan-framed hotel window with its shallow guard rail."""
    if m.detail:
        w.panel(s, z-.1, width+.24, height+.2, FRAME, out)
        w.panel(s, z, width, height, LIT if on else DARK, out+.05)
        w.panel(s-width*.2, z, .07, height, FRAME, out+.09)
        if rail:
            w.box(s, z-.02, width+.3, .1, .55, RAIL, out+.14)
    else:
        w.panel(s, z, width+.12, height, LIT if on else DARK, out+.04)


def rail(m, w, a, b, z, tint=WHITE, h=1.0, out=0):
    """Open balustrade. Both levels keep the top line."""
    mid, n = (a+b)/2, b-a
    w.box(mid, z+h-.08, n, .08, .1, tint, out)
    if m.detail:
        w.box(mid, z+.1, n, .05, .06, tint, out)
        k = max(1, round(n/1.05))
        for i in range(k+1):
            w.box(a+n*i/k, z, .06, .06, h, tint, out)


def awning(m, w, s):
    """One folded gable of the serrated canopy above the third floor."""
    a, b, ridge, valley = s-FOLD/2, s+FOLD/2, 10.85, 10.0
    for u, v, zu, zv in ((a, s, valley, ridge), (s, b, ridge, valley)):
        m.quad(w.pt(u, zu, .55), w.pt(v, zv, .55), w.pt(v, zv+.3, -1.55), w.pt(u, zu+.3, -1.55), RIB)
        m.quad(w.pt(u, zu-.24, .55), w.pt(v, zv-.24, .55), w.pt(v, zv, .55), w.pt(u, zu, .55), FRAME)
    m.tri(w.pt(a, valley-.15, .01), w.pt(b, valley-.15, .01), w.pt(s, ridge-.1, .01), PALE)


def west_block(m):
    face, west = Wall(m, A, bay(SPLIT)), Wall(m, (-36.6, 21.2), A)
    m.prism(BLOCK, 0, .62, APRON)
    # The restaurant deck cuts under the two upper hotel floors.
    m.prism([bay(4.5, -2.9), bay(15, -2.9), bay(15, -.1), bay(SPLIT, -.1), (-1.79, -4.87),
             (3.1, -8.4), (3.1, 21.1), (-33.7, 21.1), (-33.7, 1.5)], .62, 3.5, SHADE, cap=False)
    m.prism(BLOCK, 3.5, 10.5, GREY, cap=ROOF)
    for a, b in ((A, bay(SPLIT)), ((-36.6, 21.2), A)):
        w = Wall(m, a, b)
        w.box(w.length/2, 10.5, w.length, .22, .22, WHITE, -.1)
    # Dining glazing glows quietly between dark bays.
    inner, side = Wall(m, bay(4.5, -2.9), bay(15, -2.9)), Wall(m, (-33.7, 21.1), (-33.7, 1.5))
    for w, n in ((inner, 5), (side, 9)):
        k = w.length/n
        for i in range(n):
            w.panel((i+.5)*k, .7, k-.22, 2.6, LIT if i % 3 == 1 else DARK, .05)
    rail(m, face, .1, 14.9, .62, "9fb3bb", .95, -.12)
    rail(m, west, .1, west.length-.1, .62, "9fb3bb", .95, -.12)
    for s in (0.4, 14.7):
        face.box(s, .62, .4, .4, 2.9, PALE, -.3)
    # Paned waterside gallery.
    for i in range(12):
        s = 15.75+i*.98
        face.panel(s, .95, .84, 2.35, LIT if i in (3, 4, 9) else DARK, .02)
        if m.detail:
            face.panel(s, 2.55, .84, .07, WHITE, .05)
    face.box(21.1, .72, 11.9, .16, .16, WHITE, .02)
    face.box(21.1, 3.3, 11.9, .16, .16, WHITE, .02)
    for f in range(2):
        z = 4.35+f*3.2
        for i in range(7):
            pane(m, face, 2.6+i*4.25, z, 2.35, 1.5, occupied(f, i, 1))
        for i in range(5):
            pane(m, west, 2.3+i*4.12, z, 1.75, 1.5, occupied(f, i, 2))
        north = Wall(m, (3.2, 21.2), (-36.6, 21.2))
        for i in range(9):
            pane(m, north, 2.6+i*4.33, z, 1.9, 1.5, occupied(f, i, 3))
        east = Wall(m, (3.2, -8.45), (3.2, 21.2))
        for i in range(7):
            pane(m, east, 2.6+i*4.1, z+.8, 1.8, 1.45, occupied(f, i, 4), False)
    if m.detail:
        for s in (13.9, 21.3):
            face.box(s, 3.6, .11, .12, 6.7, SHADE, .06)

    # Fourth floor, held back behind a terrace on part of the angled front.
    m.prism([bay(15.5, -2.6), bay(22.2, -2.6), bay(22.2), bay(SPLIT), (-1.79, -4.87),
             (-4.4, -4.87), (-4.4, -2), (-20.5, -2)], 10.5, 14.4, GREY, cap=ROOF)
    m.prism([(-23.5, -2), (-4.4, -2), (-4.4, 21.2), (-23.5, 21.2)], 10.5, 14.9, GREY, cap=ROOF)
    m.box(-13.95, 21.05, 14.9, 19.1, .3, .75, GREY)
    m.box(-4.55, 9.6, 14.9, .3, 22.6, .45, GREY)
    m.box(-30.05, 21.05, 10.5, 13.1, .3, .9, GREY)
    for s in (24.35, 28.35):
        pane(m, face, s, 12.35, 3.2, .95, s > 28, False)
    terrace = Wall(m, bay(15.5, -2.6), bay(22.2, -2.6))
    terrace.panel(2.4, 10.7, 2.2, 2.3, DARK, .05)
    terrace.panel(5.1, 11.2, 1.6, 1.6, LIT, .05)
    rail(m, face, 16, 22.1, 10.62, WHITE, .95, -.3)
    upper = Wall(m, (-4.4, -2), (-4.4, 21.2))
    for i in range(5):
        pane(m, upper, 2.6+i*4.5, 11.7, 1.9, 1.5, i == 3, False)


def pavilion(m):
    """Eight pleats fan from one point over a mostly glazed lounge."""
    x, y, top = -23.5, 5, 15.1

    def at(angle, r, z):
        return (x+r*cos(radians(angle)), y+r*sin(radians(angle)), z)

    ridges = [102+24.6*i for i in range(8)]
    valleys = [89.7+24.6*i for i in range(9)]
    for i, mid in enumerate(ridges):
        a, b = valleys[i], valleys[i+1]
        p, q, r = at(a, 12.15, 13.25), at(mid, 12.75, 13.95), at(b, 12.15, 13.25)
        m.tri((x, y, top), p, q, ROOF)
        m.tri((x, y, top), q, r, WHITE)
        for u, v in ((p, q), (q, r)):
            lo_u, lo_v = (*u[:2], u[2]-.28), (*v[:2], v[2]-.28)
            m.quad(lo_u, lo_v, v, u, WHITE)
        # Lounge wall below each pleat, with a gabled head. Facing outward.
        solid = i in (0, 4, 7)
        tint = PALE if solid else (LIT if i in (3, 6) else DARK)
        l, r2, h = at(a, 10.4, 10.5), at(b, 10.4, 10.5), at(mid, 10.4*cos(radians(12.3)), 13.85)
        m.quad(l, r2, (*r2[:2], 13.25), (*l[:2], 13.25), tint)
        m.tri((*l[:2], 13.25), (*r2[:2], 13.25), h, PALE if solid else DARK)
        m.box(l[0], l[1], 10.5, .34, .34, 2.8, WHITE, radians(a))
        if m.detail and not solid:
            w = Wall(m, l[:2], r2[:2])
            for t in (1/3, 2/3):
                w.box(w.length*t, 10.5, .08, .1, 3.0, WHITE, .05)
            w.box(w.length/2, 13.1, w.length, .1, .12, WHITE, .05)


def wing_core(m):
    base = [bay(SPLIT), B, (EAST, SOUTH), (EAST, NORTH), (29.5, NORTH),
            (29.5, -17.4), (15.9, -17.4), (3.2, -8.45), (-1.79, -4.87)]
    m.prism(base, 0, .62, APRON)
    # Angled part and a recessed core behind the balcony bays.
    m.prism([bay(SPLIT), B, (B[0]+2*FOLD, SOUTH), (B[0]+2*FOLD, -35.9), (29.5, -35.9), (29.5, -17.4),
             (15.9, -17.4), (3.2, -8.45), (-1.79, -4.87)], .62, 10.1, RIB, cap=ROOF)
    m.box((29.5+EAST)/2, -27.7, .62, EAST-29.5, 16.4, 9.48, SHADE, top=ROOF)
    # Set-back fourth floor beneath one long brown eave.
    m.prism([bay(SPLIT, -3.2), bend(3.2, -34.2), (113.9, -34.2), (113.9, -20.2), (29.5, -20.2),
             (29.5, -17.4), (15.9, -17.4), (3.2, -8.45), (-1.79, -4.87)], 10.1, 13.6, RIB, cap=False)
    eave = [bay(SPLIT, -1.6), bend(1.6, -35.7), (110.4, -35.7), (110.4, -37.8), (116.3, -37.8),
            (116.3, -18.9), (29.6, -18.9), (29.6, -17.1), (16, -17.1), (3.3, -8.2), (-1.7, -4.6)]
    m.prism(eave, 13.5, 14.2, FASCIA, cap=ROOF)
    if m.detail:
        # Fine turned-up metal edge.
        for w in m.walls(eave)[:10]:
            w.box(w.length/2, 14.2, w.length, .16, .1, metal("a58670"), -.09)


def bay_front(m):
    """Folded canopies, staggered window boxes and open balconies."""
    front, angled = Wall(m, B, (EAST, SOUTH)), Wall(m, bay(SPLIT), B)
    for i in range(FOLDS):
        awning(m, front, (i+.5)*FOLD)
    for i in range(5):
        awning(m, angled, angled.length-(i+.5)*FOLD)
    for f in range(3):
        z = .62+3.16*f
        for i in range(2):
            pane(m, front, (i+.5)*FOLD, z+.95, 1.85, 1.6, occupied(f, i, 5))
        for i in range(5):
            pane(m, angled, angled.length-(i+.5)*FOLD, z+.95, 2.35, 1.6, occupied(f, i, 6))
        for j in range(11):
            s = (2+2*j+1)*FOLD
            if (j+f) % 2:
                front.box(s, z, 2*FOLD, 1.62, 3.16, RIB, -.81, top=PALE if f == 2 else False)
                for k in (-1, 1):
                    pane(m, front, s+k*1.55, z+.85, 1.35, 1.75, occupied(f, j, k+3))
            else:
                front.box(s, z-.1, 2*FOLD, 1.62, .2, PALE, -.81)
                rail(m, front, s-FOLD, s+FOLD, z+.1, RAIL, 1.0, -.06)
                for k in (-1, 1):
                    front.panel(s+k*2.1, z+.15, 2.5, 2.4, LIT if occupied(f, j, k+7) else DARK, -1.55)
                if m.detail:
                    front.box(s, z, .14, 1.6, 3.1, PALE, -.81)
    # Lobby gallery with a triangular window above it.
    for i in range(4):
        angled.panel(1.35+i*1.9, .72, 1.76, 2.6, LIT if i == 1 else DARK, .05)
    m.tri(angled.pt(.95, 3.95, .06), angled.pt(7.35, 3.95, .06), angled.pt(4.15, 6.45, .06), DARK)
    if m.detail:
        angled.box(4.15, 3.95, .1, .08, 2.45, PALE, .08)
    for s in (2.4, 6.3):
        pane(m, angled, s, 7.9, 2.1, 1.5, s > 5)
    angled.box(4.2, 9.95, 8.4, 1.7, .2, PALE, -.8)
    # Long private terrace on the setback.
    rail(m, angled, .2, angled.length-.1, 10.65, WHITE, 1.05, -1.35)
    rail(m, front, .1, 98.6, 10.65, WHITE, 1.05, -1.35)
    upper = Wall(m, bend(3.2, -34.2), (113.9, -34.2))
    n = 23
    for i in range(n):
        s = upper.length*(i+.5)/n
        upper.panel(s, 10.75, 2.2, 2.3, LIT if occupied(i, 9, 2) else DARK, .05)
        if m.detail and i:
            upper.box(upper.length*i/n, 10.6, .12, 1.4, 2.9, PALE, .7)
    top = Wall(m, bay(SPLIT, -3.2), bend(3.2, -34.2))
    for i in range(7):
        top.panel((i+.5)*top.length/7, 10.75, 1.9, 2.3, LIT if i in (1, 5) else DARK, .05)


def tower(m):
    """Glazed timber entry tower rising through the street-side roof."""
    x, y = 66.7, -17
    m.box(x, -18.7, 0, 5.4, 3.4, 14.3, WOOD, top=ROOF)
    w = Wall(m, (69.4, y), (64, y))
    for i, (z, h) in enumerate(((.5, 2.6), (3.4, 2.7), (6.4, 2.7), (11, 2.7))):
        w.panel(2.7, z, 2.7, h, LIT if i != 2 else DARK, .05)
        if m.detail:
            w.panel(2.7, z, .1, h, WOOD, .09)
            w.box(2.7, z+h, 6.2, .2, .2, LOG, .42)
    for s in (.75, 4.65):
        m.column(*w.xy(s, .42), 0, .24, 14.9, LOG, 8 if m.detail else 5)
    m.light(x, y+1.6, 3.2, 5.5, "ffc27a")


def street_front(m):
    # Runs are measured westward from the east corner. True is a balcony pair.
    w = Wall(m, (EAST, NORTH), (29.5, NORTH))
    runs = [(9.4, 0), (9.4, 1), (9.2, 0), (9.4, 1), (9.2, 0), (5.4, None),
            (8.3, 0), (9.4, 1), (8.4, 0), (8.4, 1)]
    s = 0
    for j, (n, open_) in enumerate(runs):
        mid = s+n/2
        if open_ == 0:
            w.box(mid, .62, n, 1.62, 9.3, TILE, -.81, top=False)
            for f in range(3):
                z = .62+3.1*f
                for k in (-1, 1):
                    if f == 0 and k == 1 and j in (2, 8):
                        w.panel(mid+k*n*.24, .15, 1.5, 2.5, warm("d9a95e"), .06)
                        continue
                    pane(m, w, mid+k*n*.24, z+.85, 1.7, 1.75, occupied(f, j, k+4), False)
        elif open_ == 1:
            for f in range(3):
                z = .62+3.1*f
                if f:
                    w.box(mid, z-.1, n, 1.62, .2, WOOD, -.81)
                    w.box(mid, z+.1, n, .1, .95, WOOD, -.06)
                for k in (-1, 1):
                    w.panel(mid+k*n*.25, z+.1, 2.3, 2.35, LIT if occupied(f, j, k+2) else DARK, -1.55)
            for k in (-1, 0, 1):
                m.column(*w.xy(mid+k*(n/2-.2), .16), 0, .23, 9.7, LOG, 7 if m.detail else 4)
            if m.detail:
                w.box(mid, .62, .14, 1.55, 9.1, WOOD, -.8)
                for f in (3.6, 6.7):
                    w.box(mid, f, n+.5, .16, .16, LOG, .2)
            m.light(*w.xy(mid, 1), 2.4, 3.2, "ffb566")
        s += n
    # Broad sloping roof above the third floor, interrupted by the tower.
    for a, b in ((69.4, 116.3), (29.5, 64)):
        m.box((a+b)/2, -17.45, 9.35, b-a, .5, .7, FASCIA, top=False)
        m.quad((b, -17.2, 10.05), (a, -17.2, 10.05), (a, -20.22, 11.85), (b, -20.22, 11.85), SKIRT)
    m.tri((116.3, -20.22, 10.05), (116.3, -17.2, 10.05), (116.3, -20.22, 11.85), TILE)
    top = Wall(m, (113.9, -20.2), (29.5, -20.2))
    for i in range(20):
        s = (i+.5)*top.length/20
        if 43.8 < s < 50.6:
            continue
        pane(m, top, s, 12.0, 1.7, 1.3, occupied(i, 4, 8), False)
        if m.detail:
            m.beam(top.pt(s+1.75, 11.9, .1), top.pt(s+1.75, 13.35, 1.35), .13, LOG, 5)
            m.beam(top.pt(s+1.75, 13.2, .05), top.pt(s+1.75, 13.35, 1.4), .11, LOG, 5)
    # Plain ribbed link beside the arrival court.
    for a, b, n in (((29.5, -17.4), (15.9, -17.4), 3), ((15.9, -17.4), (3.2, -8.45), 3)):
        link = Wall(m, a, b)
        for f in range(4):
            for i in range(n):
                pane(m, link, (i+.5)*link.length/n, 1.4+3.15*f+(.6 if f == 3 else 0), 1.75, 1.55,
                     occupied(f, i, n+int(a[0])), False)


def east_end(m):
    # The tiled end wall returns onto both long elevations.
    m.box(115.15, (SOUTH-20.2)/2, .62, 1.72, -20.2-SOUTH, 12.9, TILE, top=False)
    m.box(115.15, -19.05, .62, 1.72, 2.3, 9.4, TILE, top=False)
    m.box(112.2, -36, 10.1, 4.2, 3, 3.4, TILE, top=False)
    w = Wall(m, (EAST, SOUTH), (EAST, -20.2))
    # Blank sign field. Lettering is intentionally absent.
    w.box(8.6, 11.15, 8.2, .16, 1.15, PALE, .1)
    w.box(12.9, 11.6, 3.2, .12, .2, FASCIA, .1)
    if m.detail:
        for i in range(1, 11):
            w.panel(w.length/2, .62+i*1.16, w.length, .05, "b4bac0", .012)
        w.panel(1.9, 11.5, .9, 1.0, SHADE, .05)
        for a in (3.5, 3.95):
            w.box(a, 6.7, .22, .22, 3.3+a-3.5, metal("aeb4b6"), .25)
            w.box((a+8.2)/2, 9.8+a-3.5, 8.2-a, .22, .22, metal("aeb4b6"), .25)
    # Low kitchen wing beneath its own flat brown roof.
    m.box(120.2, -28.15, 0, 8.4, 11.3, 6.3, RIB, top=False)
    m.box(120.5, -28.15, 6.3, 9.1, 12.9, .65, FASCIA, top=ROOF)
    m.box(119, -31.5, 6.95, .8, .8, 1.6, metal("b8bcba"))
    m.box(120.4, -36.1, 0, 8.8, 2.4, 2.6, "bfb6a4")
    e = Wall(m, (124.4, -33.8), (124.4, -22.5))
    e.panel(3, 3.7, 2.5, 1.5, LIT, .05)
    e.panel(7.8, 3.7, 2.5, 1.5, DARK, .05)


def arrivals(m):
    """Low lobby roofs and the timber-framed covered drive."""
    m.box(4.7, 6, 0, 3, 28, 5.1, WOOD, top=False)
    m.box(4.8, 6, 5.1, 3.4, 28.6, .45, FASCIA, top=ROOF)
    m.box(7.7, 13.3, 3.9, 3.4, 14.6, .45, FASCIA, top=SKIRT)
    lobby = Wall(m, (6.2, -8), (6.2, 20))
    for i in range(7):
        lobby.panel(2+i*4, .3, 3.1, 3.1, LIT if i in (1, 2, 4) else DARK, .05)
    m.box(13.9, -1.1, 4.85, 15, 6.7, .22, glass("8c979c"))
    for y in (3.85, -6.1):
        m.box(14, y, 5.75, 14.8, 3.3, .42, FASCIA, top=SKIRT)
        for x in (8.2, 14, 20.6):
            m.column(x, y, 0, .32, 5.8, LOG, 8 if m.detail else 5)
    for x in (8.2, 14, 20.6):
        m.box(x, -1.1, 5.1, .34, 13, .4, LOG)
    if m.detail:
        for i in range(9):
            m.box(14, -4+i*.72, 5.12, 14.2, .12, .14, LOG)
    m.light(14, -1.1, 3.9, 7.5, "ffc27a")


def rooftop(m):
    cap = metal("7a5a48")
    for x, y, w, d, top in ((19.65, -25.3, 6.3, 3.9, 16.9), (92.9, -25.8, 5.3, 4.6, 16.9),
                            (67.3, -21.6, 5.0, 3.2, 16.9), (66.6, -25.1, 3.9, 4.0, 19.0)):
        m.box(x, y, 14.2, w, d, top-14.45, RIB, top=False)
        m.box(x, y, top-.25, w+.35, d+.35, .25, cap, top=ROOF)
    m.beam((65.4, -25.1, 19), (65.4, -25.1, 19.9), .05, metal("8d9291"), 4)
    m.box(46.6, -27.3, 14.2, 4, 2.4, 1.3, metal("c6c9c7"))
    m.box(-13.75, 5.4, 14.9, 3.4, 4.5, 2.9, RIB, top=WHITE)
    m.box(-18.3, 5.6, 14.9, 3.2, 2.6, 1.6, metal("bcc2c4"))
    m.box(-17.3, 16.3, 14.9, 1.6, 2.4, 1.7, metal("bcc2c4"))
    # Equipment room and an empty rooftop sign frame at the surveyed height.
    x, y, turn = -9.25, -1.55, radians(52)
    m.box(x, y, 14.4, 5.4, 3.9, 3.5, RIB, turn, top=WHITE)

    def at(u, v, z):
        return (x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn), z)

    corners = [(-2.5, -1.5), (2.5, -1.5), (2.5, 1.5), (-2.5, 1.5)]
    n = 6 if m.detail else 4
    for u, v in corners:
        m.beam(at(u, v, 17.9), at(u, v, 25.6), .17, SIGN, n)
    for z in (19.3, 25.5):
        for a, b in zip(corners, corners[1:]+corners[:1]):
            m.beam(at(*a, z), at(*b, z), .17, SIGN, n)
    if m.detail:
        for v in (-1.5, 1.5):
            m.beam(at(-2.5, v, 19.3), at(2.5, v, 25.5), .08, SIGN, 4)
            m.beam(at(2.5, v, 19.3), at(-2.5, v, 25.5), .08, SIGN, 4)
        for vx, vy in ((36, -29), (56, -24), (78, -30), (104, -26), (2, -20), (-10, -13), (-9, 12), (-15, 11)):
            z = 14.9 if vy > 0 else 14.2
            m.box(vx, vy, z, .8, .8, .7, metal("b8bcba"))


def pier(m):
    brick_walk = pavers("a98873")
    m.box(73.4, -16.3, 0, 84.6, 3.2, .09, brick_walk)
    if m.detail:
        for x in (34, 43, 52, 61.5, 72, 80, 89, 98, 107):
            m.column(x, -15.1, .09, .42, .85, "6c5a4e", 8, .52)
            m.dome(x, -15.1, .9, .62, .95, leaf("5c7a42"), 7, 3)


def build(m):
    west_block(m)
    pavilion(m)
    wing_core(m)
    bay_front(m)
    tower(m)
    street_front(m)
    east_end(m)
    arrivals(m)
    rooftop(m)
    pier(m)
