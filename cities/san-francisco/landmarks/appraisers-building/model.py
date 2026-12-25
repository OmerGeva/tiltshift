"""Appraisers Building, 630 Sansome Street. See source.json.

Building axes in metres: +x across the block to Custom House Place, +y north along
Sansome. Heights are above the Sansome Street pavement. Clockwise paths carry the
stepped parapets, and one table of window rows serves every elevation.
"""
from art import Wall, glass, metal, warm, window

PLAN = [(-18.3, -41.4), (-11.6, -41.4), (-11.6, -41.65), (12.1, -41.65), (12.1, -41.4), (18.9, -41.4),
        (18.9, -25.7), (18.6, -25.7), (18.6, 25.4), (18.9, 25.4), (18.9, 41.4), (12.2, 41.4),
        (12.2, 41.65), (-11.9, 41.65), (-11.9, 41.4), (-18.3, 41.4), (-18.3, 34.4), (-18.8, 34.4),
        (-18.8, -34.65), (-18.3, -34.65)]
PLACE = dict(name="Appraisers Building", at=[-122.4014468, 37.7962452], angle=9.159,
             group="building", view=[0, 0, 27, 18.05, 56, 136], detail=60,
             replace=[[list(p) for p in PLAN]])

BASE, COURT, COURT_RIM = 5.75, 19.8, 20.15
CORNER, WING, FRONT, TOP = 52.5, 58.9, 62.4, 68.75
# Sill and head of each row: three tall stores floors, a low service row, offices above.
ROWS = [(6.0, 8.1), (9.95, 12.05), (14.0, 16.1), (18.1, 18.95), (20.65, 22.4), (24.25, 26.0),
        (27.8, 29.55), (31.35, 33.1), (34.95, 36.7), (38.5, 40.25), (42.05, 43.8), (45.6, 47.35),
        (49.2, 50.95), (52.75, 54.5), (56.3, 58.05), (59.9, 61.65), (63.4, 65.1)]
W, HALF, DEPTH = 1.45, 1.06, .24      # window width, half spacing of a pair, reveal

STONE, JOINT, TRIM = "dcd9d0", "c3bfb5", "e6e3db"
PINK, SEAM, SASH = "c07d74", "7c4a46", "2f3135"
GRANITE, BAND, PLINTH = "a3a7ab", "7b8086", "8b9095"
ROOF, INNER, GRIT = "c6c3bb", "d3d0c8", "a9a498"
DARK = [glass(c) for c in ("33414c", "3d4d59", "2c3842", "4a5b66")]
ROOM = [window(c) for c in ("5a6266", "4c585f")]
BRASS, STEEL, WHITE = metal("a98a4c"), metal("8d9599"), "d9dad6"


def pane(side, row, k):
    """Lit rooms cluster in twos. Both detail levels call this with the same keys."""
    n = (side*7919 + row*104729 + (k//2)*1299709) % 1009 % 100
    if row != 3 and (n < 9 or (side*31 + row*57 + k*83 + row*k*13) % 100 < 7):
        return ROOM[(row+k) % 2]
    return DARK[(side+row*3+k*5+row*k) % 4]


def grille(m, w, s, z):
    """Pierced panel below the coping, an original cross-hatch of small voids."""
    if not m.detail:
        return w.panel(s, z+.1, 1.6, 1.5, "cbc7bd", .05)
    w.panel(s, z, 1.9, 1.75, TRIM, .05)
    for i in range(4):
        for j in range(3):
            tall = (i+j) % 2
            w.panel(s+(i-1.5)*.43, z+.14+j*.53+(0 if tall else .1), .17 if tall else .3,
                    .42 if tall else .2, "8e8b84", .08)


def pier(w, l, r, z0, z1):
    """Precast panels between window strips, scored once at every sill."""
    w.panel((l+r)/2, z0, r-l, z1-z0, STONE, 0)
    if r-l > 1:
        for z, _ in ROWS:
            if z0+1 < z < z1-1:
                w.panel((l+r)/2, z-.16, r-l, .07, JOINT, .015)


def face(m, a, b, z0, z1, side, strips, grilles=None):
    """A wall with vertical window strips. Each strip is (centre, [(first row, last row), ...])."""
    w = Wall(m, a, b)
    strips = sorted(strips)
    if not m.detail:
        w.panel(w.length/2, z0, w.length, z1-z0, STONE, 0)
    edge = 0
    for k, (s, groups) in enumerate(strips):
        l, r = s-W/2, s+W/2
        if m.detail:
            pier(w, edge, l, z0, z1)
        edge, at = r, z0
        for i, j in groups:
            lo = z0 if ROWS[i][0]-z0 < 1.2 else ROWS[i][0]-.12
            hi = ROWS[j][1]+.05
            skin = -DEPTH if m.detail else .04
            w.panel(s, lo, W, hi-lo, PINK, skin)
            if m.detail:
                if lo > at:
                    w.panel(s, at, W, lo-at, STONE, 0)
                    p = [w.pt(l, lo, 0), w.pt(r, lo, 0), w.pt(r, lo, -DEPTH), w.pt(l, lo, -DEPTH)]
                    m.quad(*p, TRIM)
                p = [w.pt(l, hi, -DEPTH), w.pt(r, hi, -DEPTH), w.pt(r, hi, 0), w.pt(l, hi, 0)]
                m.quad(*p, TRIM)
                m.quad(w.pt(l, lo, 0), w.pt(l, lo, -DEPTH), w.pt(l, hi, -DEPTH), w.pt(l, hi, 0), TRIM)
                m.quad(w.pt(r, lo, -DEPTH), w.pt(r, lo, 0), w.pt(r, hi, 0), w.pt(r, hi, -DEPTH), TRIM)
            for row in range(i, j+1):
                z, top = ROWS[row]
                w.panel(s, z, W-.12, top-z, pane(side, row, k), skin+.05)
                if m.detail:
                    if row != 3:
                        w.panel(s, (z+top)/2-.04, W-.12, .08, SASH, skin+.08)
                    if row < j:
                        gap = ROWS[row+1][0]-top
                        for t in ((.33, .67) if gap > 1.4 else ()):
                            w.panel(s, top+gap*t, W, .06, SEAM, skin+.03)
            at = hi
        if m.detail:
            w.panel(s, at, W, z1-at, STONE, 0)
    if m.detail:
        pier(w, edge, w.length, z0, z1)
    for s in grilles or ():
        grille(m, w, s, z1-3.05)
    return w


def pairs(centres, groups):
    return [(c+q*HALF, groups) for c in centres for q in (-1, 1)]


def rim(m, outer, inner, deck, top):
    """Parapet with real thickness. Both paths run clockwise around the roof."""
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*c, top), (*d, top), (*b, top), (*a, top), TRIM)
        m.quad((*c, deck), (*d, deck), (*d, top), (*c, top), INNER)


def deck(m, x0, y0, x1, y1, z, tint=ROOF):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def plain(m, a, b, z0, z1, tint=STONE):
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def shell(m):
    strip = [(0, 11)]
    # Sansome Street: nine paired bays between two single-bay corners.
    front = [(0, 12), (13, 14)]
    face(m, (-18.8, 34.4), (-18.8, -34.65), BASE, FRONT, 0,
         pairs([34.4-7.3*k for k in range(-4, 5)], front), [34.4-7.3*k for k in range(-4, 5)])
    face(m, (-18.3, 41.4), (-18.3, 34.4), BASE, CORNER, 1, [(3.5, strip)], [3.5])
    face(m, (-18.3, -34.65), (-18.3, -41.4), BASE, CORNER, 2, [(3.25, strip)], [3.25])
    # Washington and Jackson streets.
    ends = [(0, 12), (13, 13)]
    south = [4.85, 11.8, 18.75]
    face(m, (-11.6, -41.65), (12.1, -41.65), BASE, WING, 3, pairs(south, ends), south)
    face(m, (-18.3, -41.4), (-11.6, -41.4), BASE, CORNER, 4, [(3.3, strip)], [3.3])
    face(m, (12.1, -41.4), (18.9, -41.4), BASE, CORNER, 5, [(3.4, strip)], [3.4])
    north = [5.05, 12, 18.95]
    face(m, (12.2, 41.65), (-11.9, 41.65), BASE, WING, 6, pairs(north, ends), north)
    face(m, (18.9, 41.4), (12.2, 41.4), BASE, CORNER, 7, [(3.4, strip)], [3.4])
    face(m, (-11.9, 41.4), (-18.3, 41.4), BASE, CORNER, 8, [(3.1, strip)], [3.1])
    # Custom House Place: the wing ends, then the light court above the stores roof.
    face(m, (18.9, -41.4), (18.9, -25.7), BASE, CORNER, 9, pairs([4.55, 11], strip), [4.55, 11])
    face(m, (18.9, 25.4), (18.9, 41.4), BASE, CORNER, 10, pairs([5, 11.5], strip), [5, 11.5])
    office = [(4, 16)]
    court = [-23.1, -15.7, -7.9, 0, 7.9, 15.7, 23.1]
    face(m, (4.6, -25.7), (4.6, 25.4), COURT, TOP, 11, pairs([c+25.7 for c in court], office))
    for z, x in ((WING, 0), (CORNER, 7.6)):
        i = 0 if x == 0 else 1
        wide = 7.6 if i == 0 else 6.7
        rows = [[(4, 12), (13, 13)], [(4, 11)]][i]
        mid = [3.75, 1.95][i]
        face(m, (4.6+x, 25.4), (4.6+x+wide, 25.4), COURT, z, 12+i, pairs([mid], rows))
        face(m, (4.6+x+wide, -25.7), (4.6+x, -25.7), COURT, z, 14+i, pairs([wide-mid], rows))
    # Shallow returns where the centre of each street face steps forward.
    for x0, x1, y, s in ((-18.8, -18.3, 34.4, 1), (-18.8, -18.3, -34.65, -1)):
        plain(m, *(((x1, y), (x0, y)) if s > 0 else ((x0, y), (x1, y))), BASE, 48)
    for x, s in ((12.2, 1), (-11.9, -1)):
        plain(m, *(((x, 41.4), (x, 41.65)) if s > 0 else ((x, 41.65), (x, 41.4))), BASE, CORNER)
    for x, s in ((12.1, 1), (-11.6, -1)):
        plain(m, *(((x, -41.65), (x, -41.4)) if s > 0 else ((x, -41.4), (x, -41.65))), BASE, CORNER)
    plain(m, (18.9, -25.7), (18.6, -25.7), BASE, COURT_RIM)
    plain(m, (18.6, 25.4), (18.9, 25.4), BASE, COURT_RIM)
    # Upper walls that rise from the corner terraces and wing roofs.
    plain(m, (-11.9, 41.4), (-11.9, 34.4), 48.2, WING)
    plain(m, (12.2, 25.4), (12.2, 41.4), 48.2, WING)
    plain(m, (-11.6, -34.65), (-11.6, -41.4), 48.2, WING)
    plain(m, (12.1, -41.4), (12.1, -25.7), 48.2, WING)
    plain(m, (4.6, 34.4), (-18.8, 34.4), 48.2, FRONT)
    plain(m, (-18.8, -34.65), (4.6, -34.65), 48.2, FRONT)
    for a, b, z in ((25.4, 30.3, TOP), (30.3, 34.4, FRONT), (-30.35, -25.7, TOP), (-34.65, -30.35, FRONT)):
        plain(m, (4.6, a), (4.6, b), 55.3, z)
    plain(m, (4.6, 30.3), (-12.2, 30.3), FRONT, TOP)
    plain(m, (-12.2, -30.35), (4.6, -30.35), FRONT, TOP)
    plain(m, (-12.2, 30.3), (-12.2, -30.35), 61.85, TOP)


def terraces(m):
    # Tall pierced parapets hide a sunken deck on every wing and corner.
    rim(m, [(-11.9, 34.4), (-11.9, 41.65), (12.2, 41.65), (12.2, 25.4), (4.6, 25.4)],
        [(-11.2, 34.4), (-11.2, 40.95), (11.5, 40.95), (11.5, 26.1), (4.6, 26.1)], 55.3, WING)
    deck(m, -11.2, 34.4, 11.5, 40.95, 55.3)
    deck(m, 4.6, 26.1, 11.5, 34.4, 55.3)
    rim(m, [(4.6, -25.7), (12.1, -25.7), (12.1, -41.65), (-11.6, -41.65), (-11.6, -34.65)],
        [(4.6, -26.4), (11.4, -26.4), (11.4, -40.95), (-10.9, -40.95), (-10.9, -34.65)], 55.3, WING)
    deck(m, -10.9, -40.95, 11.4, -34.65, 55.3)
    deck(m, 4.6, -34.65, 11.4, -26.4, 55.3)
    rim(m, [(12.2, 41.4), (18.9, 41.4), (18.9, 25.4), (12.2, 25.4)],
        [(12.2, 40.4), (17.9, 40.4), (17.9, 26.4), (12.2, 26.4)], 48.2, CORNER)
    deck(m, 12.2, 26.4, 17.9, 40.4, 48.2)
    rim(m, [(12.1, -25.7), (18.9, -25.7), (18.9, -41.4), (12.1, -41.4)],
        [(12.1, -26.7), (17.9, -26.7), (17.9, -40.4), (12.1, -40.4)], 48.2, CORNER)
    deck(m, 12.1, -40.4, 17.9, -26.7, 48.2)
    rim(m, [(-18.3, 34.4), (-18.3, 41.4), (-11.9, 41.4)],
        [(-17.3, 34.4), (-17.3, 40.4), (-11.9, 40.4)], 48.2, CORNER)
    deck(m, -17.3, 34.4, -11.9, 40.4, 48.2)
    rim(m, [(-11.6, -41.4), (-18.3, -41.4), (-18.3, -34.65)],
        [(-11.6, -40.4), (-17.3, -40.4), (-17.3, -34.65)], 51.4, CORNER)
    deck(m, -17.3, -40.4, -11.6, -34.65, 51.4)
    # The long exercise terrace is a trench behind the Sansome Street parapet.
    trench = [(-17.4, -33.4), (-14, -33.4), (-14, 33.2), (-17.4, 33.2)]
    tower = [(-12.2, -30.35), (4.6, -30.35), (4.6, 30.3), (-12.2, 30.3)]
    outer = [(-18.8, -34.65), (4.6, -34.65), (4.6, 34.4), (-18.8, 34.4)]
    # Around the tower, written as four strips so its east wall can stay flush.
    deck(m, -18.8, -34.65, -17.4, 34.4, FRONT, TRIM)
    deck(m, -17.4, 33.2, 4.6, 34.4, FRONT, TRIM)
    deck(m, -17.4, -34.65, 4.6, -33.4, FRONT, TRIM)
    deck(m, -14, 30.3, 4.6, 33.2, FRONT, ROOF)
    deck(m, -14, -33.4, 4.6, -30.35, FRONT, ROOF)
    deck(m, -14, -30.35, -12.2, 30.3, FRONT, ROOF)
    m.sides(trench[::-1], 58.8, trench[::-1], FRONT, INNER)
    m.cap(trench, 58.8, ROOF)
    # Top block: flat margins around a sunken plant court.
    well = [(-10.8, -18.3), (3.6, -18.3), (3.6, 18.2), (-10.8, 18.2)]
    m.cap(tower, TOP, ROOF, [well])
    m.sides(well[::-1], 65.3, well[::-1], TOP, INNER)
    m.cap(well, 65.3, GRIT)
    if m.detail:
        for c in (-12.4, 12.5):          # louvred openings high on the court wall
            w = Wall(m, (4.6, c-5.9), (4.6, c+5.9))
            w.panel(5.9, 65.55, 11.8, 2.85, "a7a59f", .04)
            for k in range(5):
                w.panel(5.9, 65.75+k*.54, 11.4, .2, "77787a", .07)


def stores(m):
    """Glazed screen of the old warehouse floors, with the stone band above it."""
    a, b = (18.6, -25.7), (18.6, 25.4)
    w = Wall(m, a, b)
    c, n = w.length/2, 34
    w.panel(c, BASE, w.length, COURT_RIM-BASE, STONE, 0)
    w.panel(c, 5.9, w.length-1, 11.1, PINK, .05)
    pitch = (w.length-1)/n
    for row, (z, h) in enumerate(((6.1, 2.4), (9.9, 2.7), (13.9, 2.9))):
        w.panel(c, z, w.length-1, h, DARK[1], .09)
        for k in range(n):
            if (row*37+k*k*5+k*11) % 23 in (2, 9, 13):
                w.panel(.5+(k+.5)*pitch, z+h*.34, pitch-.14, h*.62, ROOM[k % 2], .12)
        if m.detail:
            for t in (.34, .67):
                w.panel(c, z+h*t, w.length-1, .07, SASH, .15)
    if m.detail:
        for k in range(n+1):
            w.panel(.5+k*pitch, 5.9, .09, 11.1, SASH, .18)
    deck(m, 4.6, -25.7, 18.2, 25.4, COURT, "b7b8b4")
    deck(m, 18.2, -25.7, 18.6, 25.4, COURT_RIM, TRIM)
    plain(m, (18.2, 25.4), (18.2, -25.7), COURT, COURT_RIM, INNER)


def base(m):
    # Honed and polished granite, pierced on the alley side by the loading dock.
    g = .2
    low = [(-18.8-g, -41.65-g), (18.9+g, -41.65-g), (18.9+g, 41.65+g), (-18.8-g, 41.65+g)]
    dock, back = 36.6, 14.5
    notch = low[:2]+[(low[1][0], -dock), (back, -dock), (back, dock), (low[1][0], dock)]+low[2:]
    m.sides(notch, -1.5, notch, 3.8, GRANITE)
    m.sides(low, 3.8, low, BASE, GRANITE)
    m.cap(low, BASE, TRIM, [PLAN])
    x = low[1][0]
    m.quad((back, dock, 3.8), (x, dock, 3.8), (x, -dock, 3.8), (back, -dock, 3.8), "4b4f54")
    d = Wall(m, (back, -dock), (back, dock))
    d.panel(dock, -1, 2*dock, 4.8, "3a3e43", .03)
    d.box(dock, -1, 2*dock, 1.8, 2.1, "70757a", .9)
    for k in range(10):
        s = 3.7+k*7.3
        m.column(18.2, s-dock, -1, .42, 4.8, "56646f", 8 if m.detail else 4, cap=False)
        if k < 9:
            d.panel(s+3.65, 1.1, 4.6, 2.5, warm("9b7b4e") if k in (2, 6) else "5b6167", .06)
    m.box(19.95, 0, 3.85, 1.9, 77, .3, "454b51")       # steel canopy
    walls = [Wall(m, low[i], low[(i+1) % 4]) for i in range(4)]
    for i, w in enumerate(walls):
        if i == 1:
            spans = [(2.6, 5.2), (w.length-2.6, 5.2)]
            w.panel(w.length/2, 4.75, w.length, .42, BAND, .03)
        else:
            spans = [(w.length/2, w.length)]
            w.panel(w.length/2, 4.75, w.length, .42, BAND, .03)
        for s, run in spans:
            w.panel(s, -1.5, run, 2.75, PLINTH, .05)
            for z in (2.2, 3.45):
                w.panel(s, z, run, .4, BAND, .03)
    west, south, north = walls[3], walls[0], walls[2]
    y0 = 41.85
    for k in range(-4, 5):
        for q in (-1, 1):
            if k:
                hole(m, west, y0-(7.3*k+q*2.05), 0, k*2+q)
    for y in (37.9, -38):
        hole(m, west, y0-y, 0, 5)
    for x in (-15, -7.8, -5, 2, 15.5):
        hole(m, south, x+19, 1, int(x+20))
    for x in (15.5, 1.2, -5.6, -8, -15):
        hole(m, north, 19.1-x, 2, int(x+20))
    # Jackson Street service door and the Washington Street door under its awning.
    north.panel(19.1-7, 0, 5.6, 3.5, "4a5056", .07)
    if m.detail:
        for k in range(1, 7):
            north.panel(19.1-7, k*.5, 5.6, .06, "33383d", .1)
    south.panel(28.5, 0, 5.8, 3.5, "23272b", .07)
    south.panel(28.5, .1, 3.6, 2.5, warm("a37b45"), .1)
    south.box(28.5, 3.55, 6.6, 1.7, .22, "33404c", .85)
    entrance(m, west)


def hole(m, w, s, side, k):
    w.panel(s, 1.35, 1.35, 2.2, pane(16+side, 0, k), .08)
    if m.detail:
        w.panel(s, 1.25, 1.55, .12, TRIM, .12)
        w.panel(s, 2.45, 1.35, .07, SASH, .11)


def entrance(m, w):
    """Pale granite frame around brass doors. The sign rail stays blank."""
    c, half, top = 41.85, 2.95, 4.05
    for q in (-1, 1):
        w.box(c+q*(half+.85), -1, 1.7, .5, 6.95, "c4c6c6", .2)
    w.box(c, top, 2*half, .5, 5.95-top, "c4c6c6", .2)
    w.panel(c, -.3, 2*half, top+.3, "1d1f21", .07)
    w.panel(c, 0, 5.2, 2.2, warm("a8763c"), .1)
    w.panel(c, 2.75, 5.2, 1.1, warm("b98a4e"), .1)
    w.box(c, 2.25, 5.4, .16, .42, BRASS, .16)
    if m.detail:
        for k in range(5):
            w.box(c+(k-2)*1.3, 0, .12, .1, 3.9, BRASS, .16)
        for k in range(-3, 4):
            m.column(*w.xy(c+k*2.1, 3.2), -.2, .22, 1.15, "d2d0c9", 8, .18)
        m.light(*w.xy(c, 1.8), 3.2, 7, "ffc985")


def flag(m, x, y, top):
    m.beam((x, y, TOP), (x, y, top), .1, "e3e3df", 6 if m.detail else 4, .06)
    m.box(x, y, TOP, 1, 1, .5, GRIT, bottom=False)
    p = lambda t, z: (x+.1+t*1.9, y+t*.9, z-t*.35)
    n = 5 if m.detail else 1
    for s in (1, -1):
        def cloth(a, b, lo, hi, tint, o):
            q = [(u, v-s*o, z) for u, v, z in (p(a, lo), p(b, lo), p(b, hi), p(a, hi))]
            m.quad(*(q if s > 0 else q[::-1]), tint)
        for k in range(n):
            cloth(0, 1, top-1.7+k*1.5/n, top-1.7+(k+1)*1.5/n, "b9464a" if k % 2 == 0 else "efece4", 0)
        cloth(0, .42, top-1, top-.2, "33466f", .04)


def aerial(m, x, y, z, top, arms):
    """Mast with a horizontal boom and a few short elements."""
    m.beam((x, y, z), (x, y, top), .12, STEEL, 5 if m.detail else 3, .07)
    for h, reach in arms:
        m.wire((x-reach*.3, y-reach, h), (x+reach*.3, y+reach, h), .06, STEEL)
        if m.detail:
            for k in range(-2, 3):
                t = k*reach/2.2
                m.wire((x+t*.3-.9, y+t+.27, h), (x+t*.3+.9, y+t-.27, h), .035, STEEL)


def rooftop(m):
    # Lift and plant housings inside the sunken court.
    m.box(-6.6, 14.3, 65.3, 4.2, 2.6, 7.85, "bdbab2", bottom=False)
    m.box(-7.9, 15.3, 73.15, 1.3, 1.1, 1.1, STEEL, bottom=False)
    m.box(-6.3, 5.45, 65.3, 6.5, 2.7, 3.2, WHITE, bottom=False)
    m.box(2.9, 0, 65.3, 1.4, 13.4, 3.3, "bab8b1", bottom=False)
    m.box(-1.5, 27.2, 71.5, 1.4, 1.4, 1, STEEL)
    m.box(-1.5, 27.2, TOP, .3, .3, 2.75, STEEL, bottom=False)
    # Low plant on the wings and the stores roof.
    m.box(.8, 35.7, 55.3, 8.5, 1.8, 1.6, WHITE, bottom=False)
    m.box(7.3, -34.4, 55.3, 4, 4.2, 2, WHITE, bottom=False)
    m.box(16.2, 15.7, COURT, 1.6, 3, 2.1, STEEL, bottom=False)
    m.box(9.3, -19.2, COURT, 3.2, 3.6, 2.1, WHITE, bottom=False)
    flag(m, -3.3, -26.6, 79.8)
    flag(m, -3.4, 26.3, 79.4)
    aerial(m, 3.8, 1.7, 68.6, 79.8, [(78, 3.6), (75, 2.2)])
    aerial(m, -16.2, -21.5, 58.8, 74.3, [(71, 3)])
    aerial(m, -16.5, 21.2, 58.8, 74.7, [(71, 3)])
    if m.detail:
        for x, y, w, d, h in ((-8, 27, 1.4, 1.8, .7), (-8, -26.4, 1.4, 1.8, .7), (-2, 24, 1, 1, .6),
                              (-5, -23, 2.2, 1.2, .5), (1.2, -25, 1.2, 2, .8)):
            m.box(x, y, TOP, w, d, h, STEEL, bottom=False)
        for x, y, w, d, h in ((-7, -4, 2.4, 2.4, .5), (-6.6, -10.5, 2.2, 2.2, .5), (-1.4, 10, .7, 9, .6),
                              (-1.4, -6, .5, 17, .4), (-6, 9.7, 5, .4, .9)):
            m.box(x, y, 65.3, w, d, h, STEEL, bottom=False)
        for k in range(9):
            m.box(-15.7, -29+k*7.2, 58.8, .5, .5, .4, STEEL, bottom=False)
        # Handrail along the exercise terrace.
        for h in (63, 63.45):
            m.wire((-13.8, -33, h), (-13.8, 33, h), .03, STEEL)


def build(m):
    base(m)
    shell(m)
    stores(m)
    terraces(m)
    rooftop(m)
