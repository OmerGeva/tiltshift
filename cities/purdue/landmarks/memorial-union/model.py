"""Purdue Memorial Union · West Lafayette, Indiana.

Plan figures are written in the survey pack's own east/north metres, so each
one can be compared with a lidar cell. P() moves them to the model origin.
"""
from zlib import crc32
from art import (ashlar, brick, edges, glass, lit, lit_stone, metal, pavers,
                 shingle, warm)

EAST, NORTH = 416, -240
PLACE = dict(name="Purdue Memorial Union", at=[-86.91109778, 40.42483867], angle=0,
             group="attraction", view=[-2, 2, 6, 18.25, 55, -27], detail=60,
             anchor=[0, -22, 21], replace=[])

BRICK = brick("a5543f")
DEEP = brick("8f4837")
STONE = ashlar("dccfb4")
TRIM = "e6dbc4"
GLOWSTONE = lit_stone("e0cba4")
SLATE = shingle("59626d")
MEMBRANE = "cfd1cd"
GRAVEL = "74777a"
DARK = glass("34495a")
ROOM = warm("8b7c5c")
IRON = metal("2f3436")
PAVING = pavers("a8644c")
WALK = "cfc6b4"
FOOT = -2.5


def P(x, y):
    return x-EAST, y-NORTH


def ring(*points):
    return [P(*p) for p in points]


def rect(x0, y0, x1, y1):
    return ring((x0, y0), (x1, y0), (x1, y1), (x0, y1))


def pane(w, s, z, share=30):
    """The same rooms stay occupied at both levels of detail."""
    key = f"{w.a[0]:.0f}/{w.a[1]:.0f}/{s:.1f}/{z:.1f}"
    return ROOM if crc32(key.encode()) % 100 < share else DARK


def opening(m, w, s, z, width, h, arch=False, lights=3, share=30):
    """A pale stone frame, one sheet of glass, then mullions and a transom."""
    fill = pane(w, s, z, share)
    if not m.detail:
        if arch and width > 4:
            w.arch(s, z-.12, width+.56, h+.4, TRIM, .08, 5)
            w.arch(s, z, width, h, fill, .16, 5)
        else:
            w.panel(s, z-.15, width+.5, h+.4, TRIM, .08)
            w.panel(s, z, width, h, fill, .16)
        return
    if arch:
        w.arch(s, z-.12, width+.56, h+.4, TRIM, .08, 8)
        w.arch(s, z, width, h, fill, .14, 8)
    else:
        w.panel(s, z-.12, width+.5, h+.36, TRIM, .08)
        w.panel(s, z, width, h, fill, .14)
    for i in range(1, lights):
        d = width*(i/lights-.5)
        w.panel(s+d, z, .15, h*(.86 if arch else 1), TRIM, .19)
    w.panel(s, z+h*.6, width*.98, .11, TRIM, .2)
    w.box(s, z-.26, width+.7, .36, .17, TRIM, .1)


# sill, height, width, arched
GROUND = (.55, 1.65, 2.2, False)
MAIN = (3.7, 2.75, 2.7, True)
UPPER = (7.25, 1.95, 2.7, False)


def front(m, a, b, n, floors=(GROUND, MAIN, UPPER), belt=True, piers=True, share=30):
    """A regular run of bays between two corners, seen from the right of a to b."""
    w = m.wall(P(*a), P(*b))
    step = w.length/n
    for z, h, width, arch in floors:
        for i in range(n):
            opening(m, w, (i+.5)*step, z, min(width, step*.72), h, arch, share=share)
    if belt:
        w.panel(w.length/2, FOOT, w.length, 2.95-FOOT, STONE, .05)
        # Ground floor openings are drawn over the base course.
    if m.detail:
        if belt:
            w.box(w.length/2, 2.95, w.length, .3, .24, TRIM, .06)
        if piers:
            for i in range(1, n):
                tall = max(f[0] for f in floors) > 7
                w.box(i*step, 3.19, .62, .4, 5.95 if tall else 3.3, DEEP, .1, top=TRIM)
                if tall:
                    w.panel(i*step, 6.6, .64, .22, TRIM, .33)
    return w


def coping(m, a, b, z, width=.5, h=.28):
    w = m.wall(P(*a), P(*b))
    w.box(w.length/2, z, w.length+width*.6, width, h, TRIM)


def slab(m, x0, y0, x1, y1, top, cap, wall=BRICK, base=FOOT):
    m.prism(rect(x0, y0, x1, y1), base, top, wall, cap=cap)


def slope(m, a, b, c, d, low, high, paint=SLATE):
    """A roof plane from the eave a-b up to the ridge c-d, wound upward."""
    m.quad((*P(*a), low), (*P(*b), low), (*P(*c), high), (*P(*d), high), paint)


def gablet(m, a, b, eave, peak, depth, window=None, coped=True):
    """A small brick gable on a wall, with a slate roof running back from it."""
    w = m.wall(P(*a), P(*b))
    n = w.length
    p, q, r = w.pt(0, eave, 0), w.pt(n, eave, 0), w.pt(n/2, peak, 0)
    back = w.pt(n/2, peak, -depth)
    m.tri(p, q, r, BRICK)
    m.quad(q, w.pt(n, eave, -depth), back, r, SLATE)
    m.quad(w.pt(0, eave, -depth), p, r, back, SLATE)
    if coped:
        size = .2 if m.detail else .17
        m.beam(w.pt(-.1, eave, .05), w.pt(n/2, peak+.08, .05), size, TRIM, 4)
        m.beam(w.pt(n/2, peak+.08, .05), w.pt(n+.1, eave, .05), size, TRIM, 4)
    if window:
        z, h, width, arch = window
        opening(m, w, n/2, z, width, h, arch)
    return w


def ballroom_block(m):
    """The broad flat roof west of the tower, with light wells cut through it."""
    top = 12.5
    outer = ring((365, -259), (446, -259), (446, -245), (410, -245), (410, -229),
                 (417.8, -229), (420.2, -226.4), (420.2, -216.2), (417.8, -213.5),
                 (404, -213.5), (404, -196), (414.5, -196), (414.5, -186), (365, -186))
    well = rect(382, -222.5, 395, -194.5)
    # West edge: eave at the wall, then slate up to the membrane.
    for a, b in list(edges(outer))[:-1]:
        m.quad((*a, FOOT), (*b, FOOT), (*b, top), (*a, top), BRICK)
    west = m.wall(P(365, -186), P(365, -259))
    west.panel(west.length/2, FOOT, west.length, 10.5-FOOT, BRICK, 0)
    slope(m, (365, -186), (365, -259), (368, -259), (368, -186), 10.5, top)
    inner = [P(368, -259)]+outer[1:-1]+[P(368, -186)]
    m.cap(inner, top, MEMBRANE, holes=[well[::-1]])
    m.sides(well[::-1], 2.8, well[::-1], top, BRICK)
    m.cap(well, 2.8, GRAVEL)
    slab(m, 382, -214, 388.5, -202.5, 11.9, MEMBRANE, base=2.8)
    # Ballroom roof. Its west slope drops into the wells, its east one to a court.
    side = m.wall(P(388.5, -194.5), P(388.5, -222.5))
    side.panel(14, 2.8, 28, 5.2, BRICK, 0)
    slope(m, (388.5, -194.5), (388.5, -222.5), (395, -222.5), (395, -194.5), 8, 13)
    m.box(*P(399.5, -208.5), 12.4, 9, 28, .6, MEMBRANE)
    slab(m, 404, -213.5, 410, -196, 9, SLATE)
    slope(m, (410, -213.5), (410, -196), (404, -196), (404, -213.5), 9, 12.9)
    m.tri((*P(404, -213.5), 9), (*P(410, -213.5), 9), (*P(404, -213.5), 12.9), BRICK)

    # Survey: pavilion parapet 16.1, deck 14.2, porch 6.5.
    slab(m, 364.4, -214, 378, -202, 16, MEMBRANE)
    if m.detail:
        for a, b in edges([(364.4, -214), (378, -214), (378, -202), (364.4, -202)]):
            coping(m, a, b, 15.86, .55, .26)
    else:
        m.box(*P(371.2, -208), 15.86, 14, 12.4, .26, TRIM, top=MEMBRANE)
    face = m.wall(P(364.4, -202), P(364.4, -214))
    opening(m, face, 6, 7.6, 5, 5, True, 5, 100)
    face.box(6, 13.7, 12.2, .3, .3, TRIM, .06)
    slab(m, 360.8, -212, 364.4, -204, 6.2, WALK, STONE)
    porch = m.wall(P(360.8, -204), P(360.8, -212))
    porch.box(4, 6.1, 8.4, .5, .4, TRIM)
    opening(m, porch, 4, .1, 4, 4.7, True, 4, 100)

    front(m, (365, -186), (365, -201.5), 3)
    front(m, (365, -214), (365, -257.5), 9)
    for y in (-223.7, -250.2):
        slab(m, 364.6, y-2.4, 367, y+2.4, 10.5, SLATE, base=3.2)
        gablet(m, (364.6, y+2.4), (364.6, y-2.4), 10.5, 12.8, 5, (7.25, 2.5, 2.7, False))

    m.box(*P(435, -252), 12.45, 22, 14, .1, GRAVEL)
    # Rooftop plant found in the survey.
    for x0, y0, x1, y1, h in ((394, -193, 405, -188, 15.4), (381, -196, 387.8, -188, 14.4),
                              (396, -254, 404, -246, 14.8), (386, -227, 392, -222.6, 14.7)):
        slab(m, x0, y0, x1, y1, h, "bfc3c2", "a9afaf", 12.4)
    slab(m, 418, -254, 424.4, -246, 15.3, GRAVEL, DEEP, 12.4)
    slab(m, 434, -254, 440, -247, 13.6, GRAVEL, DEEP, 12.4)
    bay = m.wall(P(420.2, -226.4), P(420.2, -216.2))
    for z, h, width, arch in ((3.7, 3.8, 2.7, False), (8.3, 2.7, 2.7, False)):
        for s in (1.8, 5.1, 8.4):
            opening(m, bay, s, z, 2.4, h, arch)
    slab(m, 410, -245, 422.5, -229, 2.7, MEMBRANE)
    front(m, (436, -245), (423, -245), 3, belt=False, piers=False)
    front(m, (422.5, -245), (410, -245), 3, (MAIN, UPPER), False, False)
    slab(m, 412, -212.5, 424, -190, 7.1, MEMBRANE)
    front(m, (424, -212.5), (424, -190), 5, ((.55, 1.65, 2.2, False), (3.6, 2.2, 2.4, False)), False, False)


def north_wing(m):
    slab(m, 365, -186.5, 420.5, -170.5, 9.3, SLATE)
    slope(m, (420.5, -170.5), (365, -170.5), (365, -175.8), (420.5, -175.8), 9.3, 13.1)
    m.prism(rect(365, -186.5, 420.5, -175.8), 9.3, 13.1, BRICK, cap=GRAVEL)
    for x, flip in ((365, False), (420.5, True)):
        tri = [(*P(x, -175.8), 9.3), (*P(x, -175.8), 13.1), (*P(x, -170.5), 9.3)]
        m.tri(*(tri if flip is False else tri[::-1]), BRICK)
        m.beam((*P(x, -170.4), 9.4), (*P(x, -175.8), 13.25), .24, TRIM, 4)
        m.beam((*P(x, -175.8), 13.25), (*P(x, -186.5), 13.25), .24, TRIM, 4)
    front(m, (414, -170.5), (365, -170.5), 11)
    front(m, (365, -170.5), (365, -186), 3)
    front(m, (420.5, -186.5), (420.5, -171), 3)
    slab(m, 414, -170.5, 420.5, -164.4, 9.8, GRAVEL)
    front(m, (420.5, -164.4), (414, -164.4), 1)
    m.box(*P(378, -169.9), FOOT, 2, 1.4, 13.6-FOOT, BRICK, top=TRIM)


def south_front(m):
    """Slate-roofed wings to either side of the tower, facing State Street."""
    slab(m, 365, -266, 409, -259, 9.6, SLATE)
    slope(m, (365, -266), (409, -266), (409, -260.2), (365, -260.2), 9.6, 13.7)
    slope(m, (409, -257.6), (365, -257.6), (365, -260.2), (409, -260.2), 12.4, 13.7)
    end = m.wall(P(365, -257.6), P(365, -266.3))
    end.panel(4.3, FOOT, 8.6, 9.6-FOOT, BRICK, .1)
    m.tri(end.pt(0, 9.6, .1), end.pt(8.6, 9.6, .1), end.pt(2.6, 13.9, .1), BRICK)
    m.tri(end.pt(0, 9.6, .1), end.pt(2.6, 13.9, .1), end.pt(0, 12.6, .1), BRICK)
    m.beam(end.pt(0, 12.7, .1), end.pt(2.6, 13.95, .1), .24, TRIM, 4)
    m.beam(end.pt(2.6, 13.95, .1), end.pt(8.7, 9.7, .1), .24, TRIM, 4)
    for level in (GROUND, MAIN, (7.4, 3.2, 2.9, True)):
        opening(m, m.wall(P(364.9, -257.6), P(364.9, -266.3)), 4.3, *level)
    front(m, (365, -266), (382, -266), 3, (MAIN, UPPER))

    # Gabled pavilion, ridge near x 386 at 13.8 m.
    slab(m, 381.6, -268, 391.4, -264, 10.5, SLATE)
    big = gablet(m, (381.6, -268), (391.4, -268), 10.5, 13.8, 7)
    opening(m, big, 4.9, 3.7, 4.2, 2.4, False, 4, 0)
    opening(m, big, 4.9, 7.2, 4.4, 4.4, True, 4, 100)
    for s in (.55, 9.25):
        big.box(s, FOOT, 1.1, .5, 11.4-FOOT, BRICK, .1, top=TRIM)

    # Low hall with four tall arches.
    slab(m, 391.4, -268.4, 408.3, -266, 6.5, MEMBRANE)
    hall = m.wall(P(391.4, -268.4), P(408.3, -268.4))
    hall.panel(hall.length/2, FOOT, hall.length, 1-FOOT, STONE, .05)
    hall.box(hall.length/2, 6.4, hall.length+.4, .6, .32, TRIM, 0)
    for i in range(4):
        s = 2.2+i*4.16
        room = pane(hall, s, 1, 45)
        if m.detail:
            hall.arch(s, .3, 2.7, 5.5, TRIM, .09, 10)
            hall.arch(s, 2.7, 1.9, 2.75, room, .16, 8)
            hall.panel(s, .5, 1.9, 1.75, room, .16)
            hall.panel(s, .5, .14, 4.7, TRIM, .21)
            hall.panel(s, 4, 1.9, .12, TRIM, .22)
        else:
            hall.arch(s, .3, 2.7, 5.5, TRIM, .09, 4)
            hall.panel(s, .5, 1.9, 4.5, room, .17)
    for x in (395.2, 400, 404.8):
        slab(m, x-1.3, -266.15, x+1.3, -263, 10.7, SLATE, base=6.4)
        gablet(m, (x-1.3, -266.15), (x+1.3, -266.15), 10.7, 12.1, 4.2, (7.9, 2.5, 1.7, False))

    # Balustraded ground-floor terrace, surveyed at about 3.1 m.
    slab(m, 365.4, -272.2, 391.4, -266, 2.25, WALK, STONE)
    deck = m.wall(P(365.4, -272.2), P(391.4, -272.2))
    side = m.wall(P(365.4, -266), P(365.4, -272.2))
    for w, n in ((deck, 6), (side, 2)):
        step = w.length/n
        w.box(w.length/2, 2.9, w.length, .34, .2, TRIM)
        for i in range(n+1):
            w.box(i*step, FOOT, .95, .7, 3.25-FOOT, STONE, top=TRIM)
        for i in range(n):
            if m.detail:
                for j in range(8):
                    w.box((i+(j+1.4)/9.8)*step, 2.25, .17, .17, .66, TRIM)
            if w is deck:
                opening(m, w, (i+.5)*step, .12, 2.5, 1.8, False, 4, 55)

    # East wing: ridge 12.6 at y -261, eave about 9.7.
    slab(m, 423, -266, 446, -259, 9.7, SLATE)
    slope(m, (423, -266), (446, -266), (446, -261), (423, -261), 9.7, 12.6)
    slope(m, (446, -258.8), (423, -258.8), (423, -261), (446, -261), 12.45, 12.6)
    front(m, (424, -266), (446, -266), 5, share=42)
    for x in (430.6, 439.4):
        gablet(m, (x-1.8, -266.12), (x+1.8, -266.12), 9.75, 11.5, 3.2)
    bay = ring((424, -266), (424.6, -268), (427, -268), (427.6, -266))
    m.prism(bay, FOOT, 7, STONE, cap=TRIM)
    for z in (3.8, .7):
        opening(m, m.wall(bay[1], bay[2]), 1.2, z, 1.5, 1.9, False, 2)


def east_range(m):
    # Long gable, ridge 14.0 at x 452, with a flat-roofed aisle along Grant Street.
    m.prism(rect(446, -267.5, 458.4, -234), FOOT, 10.4, BRICK, cap=False)
    slope(m, (458.4, -267.5), (458.4, -234), (452.2, -234), (452.2, -267.5), 10.4, 14)
    slope(m, (446, -234), (446, -267.5), (452.2, -267.5), (452.2, -234), 10.4, 14)
    for a, b in (((446, -267.5), (458.4, -267.5)), ((458.4, -234), (446, -234))):
        w = m.wall(P(*a), P(*b))
        m.tri(w.pt(0, 10.4), w.pt(12.4, 10.4), w.pt(6.2, 14), BRICK)
        m.beam(w.pt(0, 10.5), w.pt(6.2, 14.1), .24, TRIM, 4)
        m.beam(w.pt(6.2, 14.1), w.pt(12.4, 10.5), .24, TRIM, 4)
    south = m.wall(P(446, -267.5), P(458.4, -267.5))
    south.panel(6.2, FOOT, 12.4, 2.95-FOOT, STONE, .05)
    opening(m, south, 6.2, 3.8, 4.8, 7, True, 5, 100)
    for s in (2.6, 6.2, 9.8):
        opening(m, south, s, *GROUND)
    slab(m, 458.4, -267.5, 462.6, -237.5, 7.8, MEMBRANE)
    coping(m, (462.6, -267.5), (462.6, -237.5), 7.7)
    coping(m, (458.4, -267.5), (462.6, -267.5), 7.7)
    front(m, (462.6, -267.5), (462.6, -237.5), 7, (GROUND, MAIN))
    front(m, (458.4, -267.5), (462.6, -267.5), 1, (GROUND, MAIN))

    # Range beside the court: slate edges at 10.7 and a 12.5 m crown.
    base, crown = rect(436, -245, 454.3, -198), rect(439.2, -245, 451.2, -198)
    m.prism(base, FOOT, 10.7, BRICK, cap=False)
    m.prism(base, 10.7, 12.5, SLATE, cap=GRAVEL, roof=crown)
    front(m, (436, -198), (436, -244.6), 10)
    front(m, (454.3, -213.5), (454.3, -201), 3)
    for y in (-215.5, -229.5):
        gablet(m, (454.4, y-1.9), (454.4, y+1.9), 10.7, 12.3, 3.3)
        opening(m, m.wall(P(454.4, y-1.9), P(454.4, y+1.9)), 1.9, 7.8, 2.4, 2.2)
    # Grant Street entrance pavilion: ridge 7.3 near x 458, eaves near 4.6.
    m.prism(rect(454.3, -232, 461.8, -214), FOOT, 4.5, BRICK, cap=False)
    slope(m, (461.8, -232), (461.8, -214), (458, -214), (458, -232), 4.5, 7.3)
    slope(m, (454.3, -214), (454.3, -232), (458, -232), (458, -214), 4.5, 7.3)
    for a, b in (((454.3, -232), (461.8, -232)), ((461.8, -214), (454.3, -214))):
        w = m.wall(P(*a), P(*b))
        m.tri(w.pt(0, 4.5), w.pt(7.5, 4.5), w.pt(3.75, 7.3), BRICK)
        m.beam(w.pt(0, 4.6), w.pt(3.75, 7.4), .18, TRIM, 4)
        m.beam(w.pt(3.75, 7.4), w.pt(7.5, 4.6), .18, TRIM, 4)
    door = m.wall(P(461.8, -232), P(461.8, -214))
    door.panel(9, FOOT, 18, .7-FOOT, STONE, .05)
    for s in (2, 4.6, 13.4, 16):
        opening(m, door, s, 1.1, 1.7, 2.6, True, 2)
    slab(m, 461, -226, 463, -220, 4.7, SLATE, STONE)
    entry = m.wall(P(463, -226), P(463, -220))
    m.tri(entry.pt(0, 4.7), entry.pt(6, 4.7), entry.pt(3, 7), STONE)
    m.quad(entry.pt(6, 4.7), entry.pt(6, 4.7, -4.5), entry.pt(3, 7, -4.5), entry.pt(3, 7), SLATE)
    m.quad(entry.pt(0, 4.7, -4.5), entry.pt(0, 4.7), entry.pt(3, 7), entry.pt(3, 7, -4.5), SLATE)
    m.beam(entry.pt(0, 4.75), entry.pt(3, 7.1), .18, TRIM, 4)
    m.beam(entry.pt(3, 7.1), entry.pt(6, 4.75), .18, TRIM, 4)
    opening(m, entry, 3, .1, 3.4, 4.4, True, 4, 100)

    # Early hotel ranges sharing the Union roof. The five-storey 1955 wing is excluded.
    slab(m, 445.4, -198, 461, -166, 12.9, GRAVEL)
    m.prism(rect(461, -198, 464, -166), FOOT, 10.3, BRICK, cap=False)
    slope(m, (464, -198), (464, -166), (461, -166), (461, -198), 10.3, 12.9)
    m.tri((*P(461, -166), 10.3), (*P(461, -166), 12.9), (*P(464, -166), 10.3), BRICK)
    front(m, (464, -192), (464, -166), 6)
    front(m, (445.4, -166), (445.4, -196.8), 7, (MAIN, UPPER), False)
    slab(m, 440.5, -191, 445.4, -168, 4.6, GRAVEL)
    slab(m, 456.4, -200.6, 464.2, -192, 14.4, GRAVEL)
    for a, b in edges([(456.4, -200.6), (464.2, -200.6), (464.2, -192), (456.4, -192)]):
        w = m.wall(P(*a), P(*b))
        w.box(w.length/2, 14.35, w.length, .4, .8, BRICK, -.15, top=TRIM)
    front(m, (464.2, -200.6), (464.2, -192), 2, (GROUND, MAIN, UPPER, (10.7, 2, 2.4, False)), piers=False)
    front(m, (456.4, -200.6), (464.2, -200.6), 2, (GROUND, MAIN, UPPER, (10.7, 2, 2.4, False)), piers=False)


def square(half, cut, y=-262.2):
    """Tower outline with clipped corners."""
    h, c, x = half, half-cut, 416
    return ring((x-c, y-h), (x+c, y-h), (x+h, y-c), (x+h, y+c),
                (x+c, y+h), (x-c, y+h), (x-h, y+c), (x-h, y-c))


def tower_window(m, w, s, z, r):
    """Five leaded lights beneath a round head."""
    n = 14 if m.detail else 8
    w.arch(s, z-.35, r*2+.9, r+2.35, TRIM, .1, n)
    w.arch(s, z, r*2, r+1.6, ROOM, .17, n)
    for i in range(1, 5):
        d = r*(i*.4-1)
        w.panel(s+d, z, .2, 1.6+(r*r-d*d)**.5*.96, TRIM, .23)
    if m.detail:
        w.panel(s, z+1.55, r*1.98, .16, TRIM, .25)
        for i in range(10):
            if i % 2 == 0:
                d = r*(i*.2-.8)
                w.panel(s+d, z+1.6, .08, (r*r-d*d)**.5*.85, TRIM, .24)


def tower(m):
    # Survey: 16 x 16 m, parapet 19.4-19.8, recessed deck 18.2.
    stages = [(8.2, FOOT, 14.9), (8.02, 14.9, 17.3), (7.84, 17.3, 19.35)]
    for half, z, top in stages:
        m.prism(square(half, 1.2), z, top, BRICK, cap=TRIM if top < 19 else False)
    crown, deck = square(7.84, 1.2), square(7.2, 1.1)
    m.sides(crown, 19.35, crown, 19.6, TRIM)
    m.cap(crown, 19.6, TRIM, holes=[deck[::-1]])
    m.sides(deck[::-1], 18.2, deck[::-1], 19.6, DEEP)
    m.cap(deck, 18.2, GRAVEL)
    base = square(8.2, 1.2)
    m.sides(square(8.3, 1.2), FOOT, square(8.3, 1.2), 1.25, STONE)
    m.cap(square(8.3, 1.2), 1.25, TRIM)

    for half, z, h in ((8.2, 14.75, .28), (8.02, 17.15, .26), (7.84, 18.55, .2)):
        plan = square(half+.1, 1.2)
        m.sides(plan, z, plan, z+h, TRIM)
        m.cap(plan, z+h, TRIM, holes=[square(7.2, 1.1)[::-1]])
    for k in range(4):
        w = m.walls(base)[k*2]
        c = w.length/2
        # Pale upper window surround on each face.
        if k == 0:
            w.panel(c, 1.25, 7.3, 13.5, GLOWSTONE, .05)
        else:
            w.panel(c, 12.6, 6.8, 2.15, STONE, .05)
        tower_window(m, w, c, 12.95 if k == 0 else 13.05, 2.55)
        cap = m.walls(crown)[k*2]
        cc = cap.length/2
        # Uncarved bands and blank panels stand in for the ornament.
        for s in (-3.65, 3.65):
            cap.box(cc+s, 17.4, .42, .3, 2.2, TRIM, .06)
        cap.box(cc, 17.75, 1.5, .34, 1.95, TRIM, .06)
        for s in (-5.5, 5.5):
            cap.box(cc+s, 18.75, 1.3, .3, .95, TRIM, .06)
        cap.box(cc, 19.55, .5, .3, .25, TRIM)
        if m.detail:
            for s in (-1.9, 1.9):
                cap.box(cc+s, 17.9, .3, .24, 1.6, TRIM, .06)
            for s in (-6.2, -4.8, 4.8, 6.2):
                cap.box(cc+s, 17.55, .26, .24, 1.3, TRIM, .06)
    if m.detail:
        # Alternating stone courses at the clipped corners.
        for w in m.walls(base)[1::2]:
            for z in range(3, 15, 2):
                w.panel(w.length/2, z+.2, w.length, .25, TRIM, .04)
        for w in m.walls(square(8.02, 1.2))[1::2]:
            for z in (15.5, 16.3):
                w.panel(w.length/2, z, w.length, .25, TRIM, .04)

    face = m.walls(base)[0]
    c = face.length/2
    for i in range(5):
        s = c+(i-2)*1.04
        face.panel(s, 7.7, .78, 2.8, ROOM, .13)
        if m.detail:
            face.panel(s, 9.55, .78, .16, TRIM, .19)
            face.panel(s, 8.6, .78, .07, TRIM, .19)
            face.panel(s, 7.7, .07, 2.8, TRIM, .2)
    face.box(c, 11.55, 6, .3, .2, TRIM, .05)
    if m.detail:
        for i in range(4):
            face.box(c+(i-1.5)*1.25, 10.85, .24, .26, .75, TRIM, .05)

    # Projecting portal. Survey balcony 7.4, paired pylons 10.3-11.0.
    slab(m, 412.2, -274, 419.8, -270.3, 7.4, WALK, STONE)
    w = m.wall(P(412.2, -274), P(419.8, -274))
    c = w.length/2
    n = 16 if m.detail else 8
    w.arch(c, .9, 5.6, 5, TRIM, .08, n)
    w.arch(c, .9, 4.8, 4.5, ROOM, .14, n)
    w.panel(c, .9, 4.6, 2.05, "8a7462", .19)
    w.panel(c, 2.95, 4.8, .2, "8a7462", .24)
    if m.detail:
        for i in range(4):
            w.panel(c+(i-1.5)*1.14, 1.75, .66, .85, ROOM, .24)
        for i in (-1, 0, 1):
            w.panel(c+i*1.14, .9, .07, 2.05, "594b40", .25)
            w.panel(c+i*1.14, 3.1, .12, 1.95, "8a7462", .24)
        for i in range(7):
            w.box(c+(i-3)*.72, 6.05, .16, .2, 1.1, TRIM, .06)
    w.box(c, 7.25, 7.6, .4, .3, TRIM)
    for x in (412.35, 419.65):
        m.box(*P(x, -273.6), FOOT, 1.9, 2.6, 7.6-FOOT, STONE)
        a = P(x, -273.6)
        plan = [(a[0]+u, a[1]+v) for u, v in ((-.8, -1.1), (.8, -1.1), (.8, 1.1), (-.8, 1.1))]
        m.prism(plan, 7.6, 10.5, STONE, cap=TRIM)
        m.box(*a, 10.5, 1.35, 1.9, .35, TRIM)

    count = 6 if m.detail else 3
    for i in range(count):
        depth = 4.2*(i+1)/count
        slab(m, 413.2, -274.9-depth, 418.8, -274.05-depth+4.2/count, .9*(1-i/count), WALK, WALK)
    for x in (412.4, 419.6):
        slab(m, x-.75, -279.4, x+.75, -274.9, .95, TRIM, STONE)
        slab(m, x-.8, -279.6, x+.8, -278, 1.75, TRIM, STONE)
        q = P(x, -278.8)
        m.column(*q, 1.75, .2, 3, IRON, 8, .1)
        m.dome(*q, 4.75, .36, .38, lit("fff0cd"), 10, 3)
        if m.detail:
            m.box(*q, 4.2, 1.3, .1, .1, IRON)
            for d in (-.6, .6):
                m.ellipsoid(q[0]+d, q[1], 4.5, .19, .19, .19, lit("fff0cd"), 8, 4)
        m.light(*q, 4.9, 9, "ffdca6")


def terraces(m):
    """Post-survey dining terraces. Position and size are visual estimates."""
    with m.drape():
        m.cap(ring((366, -279), (407, -279), (407, -268.5), (391.5, -268.5),
                   (391.5, -272.4), (366, -272.4)), .12, PAVING)
        m.cap(rect(427.8, -281, 437, -266.1), .12, PAVING)
        m.cap(rect(424.5, -281, 427.8, -268.2), .12, PAVING)
        m.cap(rect(412.8, -284, 419.2, -278.2), .1, WALK)
    slab(m, 366, -279.7, 407, -279, .55, TRIM, STONE)
    for box in ((424.5, -281.6, 437.6, -281), (437, -281, 437.6, -268)):
        slab(m, *box, .55, TRIM, STONE)
    # Black steel pergola over the west seating.
    for i in range(8):
        x = 368+i*3
        m.box(*P(x, -278.4), 0, .24, .24, 2.85, IRON)
        m.box(*P(x, -276.8), 2.7, .18, 3.7, .2, IRON)
        if m.detail and i < 7:
            for j in range(8):
                m.box(*P(x+1.5, -278.4+j*.46), 2.9, 3, .12, .09, "76513c", bottom=False)
    if not m.detail:
        m.box(*P(378.5, -276.8), 2.9, 21, 3.4, .08, "76513c")
    for x, y in ((427.3, -271.5), (431, -271.5), (434.7, -271.5),
                 (427.3, -277.5), (431, -277.5), (434.7, -277.5),
                 (396, -275.5), (400.3, -275.5), (404.5, -275.5)):
        q = P(x, y)
        m.column(*q, 2.35, 1.45, .4, "ece8dc", 8 if m.detail else 4, .06, cap=False)
        if m.detail:
            m.column(*q, .1, .05, 2.5, IRON, 5)
            m.column(*q, .75, .5, .07, IRON, 8)


def build(m):
    ballroom_block(m)
    north_wing(m)
    south_front(m)
    east_range(m)
    tower(m)
    terraces(m)
