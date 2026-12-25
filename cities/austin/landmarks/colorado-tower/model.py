"""Colorado Tower · Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, brick, curtain, edges, glass, metal, mirror, warm, window,
)
from architecture import mechanical

PLACE = {'name': 'Colorado Tower',
 'at': [-97.7446569, 30.2660055],
 'angle': -17.75,
 'group': 'building',
 'order': 94,
 'view': [-4, -8, 58, 17.75, 48, 24],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-11, -15, 120.6]}

# Roof levels and edges come from the 2017 airborne survey, in metres.
CANOPY, LOUVRE, PODIUM, ROOF, CROWN = 5.9, 33.2, 47.2, 109.1, 119.7
FLOORS = 16


def soffit(m, ring, z, tint):
    m.cap(ring[::-1], z, tint)


def grid(m, wall, z, top, floors, mullion, rail, *, step=1.55, belts=1):
    """Flush curtain wall. Fine vertical bars, with floor lines at intervals."""
    c, n = wall.length/2, max(1, round(wall.length/step))
    for j in range(n+1):
        if m.detail or j in (0, n):
            wall.panel(.06+(wall.length-.12)*j/n, z, .12, top-z, mullion, .11)
    for j in range(1, floors):
        if m.detail and j % belts == 0:
            wall.panel(c, z+(top-z)*j/floors-.09, wall.length, .18, rail, .07)


def bands(m, wall, z, top, floors, blade, sash, *, step=3.1):
    """Paired horizontal sunshades on each storey, with few uprights."""
    c, h = wall.length/2, (top-z)/floors
    for j in range(floors):
        b = z+j*h
        if m.detail:
            wall.box(c, b, wall.length+.3, .42, .2, blade, .2)
            wall.panel(c, b+.86, wall.length, .15, blade, .1)
        else:
            wall.panel(c, b, wall.length, .42, blade, .12)
    if m.detail:
        n = max(1, round(wall.length/step))
        for j in range(1, n):
            wall.panel(wall.length*j/n, z, .07, top-z, sash, .06)


def louvres(m, wall, z, top, pairs, dark, pale, start=1.1, end=1.1):
    """Tall garage openings in pairs, screened by thin horizontal slats."""
    pitch = (wall.length-start-end)/pairs
    for i in range(pairs):
        for side in (-1, 1):
            s = start+pitch*(i+.5)+side*pitch*.217
            wall.panel(s, z, pitch*.39, top-z, dark, .1)
            if m.detail:
                for j in range(1, 18):
                    wall.panel(s, z+(top-z)*j/18, pitch*.39, .13, pale, .15)
        if i:
            wall.box(start+pitch*i, z, .5, .3, top-z, "d3dbde", .16)


def warehouse(m):
    """The two-storey corner building on West Fourth, with its set-back top."""
    walls, trim = brick("a4674c"), ashlar("cdb99b")
    shut, room = glass("37434b"), window("5b4a3c")
    plan = [(-22.6, 14.6), (22.2, 14.6), (22.2, 41.45), (-22.6, 41.45)]
    m.prism(plan, -1.6, 9.1, walls, cap="b9b4a9")
    green = metal("3f6b58")
    for i, w in enumerate(m.walls(plan)):
        if not i:
            continue
        doors, small = round(w.length/4.5), round(w.length/2.95)
        for j in range(doors):
            s = w.length*(j+.5)/doors
            pane = room if (3*j+i) % 7 in (1, 4) else shut
            w.panel(s, 2.15, 2.05, 2.75, green, .05)
            w.panel(s, 2.25, 1.7, 2.5, pane, .09)
            if m.detail:
                w.panel(s, 2.25, .09, 2.5, green, .13)
                w.panel(s, 3.95, 1.7, .09, green, .13)
        for j in range(small):
            s = w.length*(j+.5)/small
            w.panel(s, 6.75, 1.05, 1.35, room if (5*j+i) % 9 == 2 else shut, .06)
            if m.detail:
                w.panel(s, 6.6, 1.3, .15, trim, .1)
                w.panel(s, 8.1, 1.3, .2, "7f4a38", .1)
        if m.detail:
            w.panel(w.length/2, 8.62, w.length, .2, "7f4a38", .09)
    for (a, b), side in zip(edges(plan), range(4)):
        f = m.wall(a, b)
        if side:
            f.box(f.length/2, 9.1, f.length, .34, .55, walls, -.17, top=trim)
    m.box(3.1, 26.05, 9.1, 38.2, 22.9, 4.05, "b9a68f", top="d8d6cd", bottom=False)
    m.box(-11.75, 39.4, 9.1, 7.5, 3.8, 3.5, walls, top="c9c5bb", bottom=False)
    m.box(-18.9, 23.2, 9.1, 4.9, 6.2, .9, "8b8d8b", bottom=False)
    deck = m.wall((22.2, 37.5), (-7.9, 37.5))
    deck.panel(deck.length/2, 9.4, deck.length-1.4, 2.7, shut, .06)
    # Pavement awnings on Fourth and along the alley.
    north, east = m.wall((22.2, 41.45), (-22.6, 41.45)), m.wall((22.2, 14.6), (22.2, 41.45))
    dark = metal("4b5054")
    north.box(north.length/2, 5.5, north.length-.6, 2.1, .24, dark, 1.05)
    east.box(18.3, 5.5, 16.6, 2.0, .24, dark, 1.0)
    # Raised loading dock beneath the long awning.
    north.box(north.length/2, -1, north.length-1, 1.9, 3.1, "aaa69c", .95)
    if m.detail:
        north.box(north.length/2, 3, north.length-1.2, .07, .07, green, 1.8)
        for j in range(16):
            north.box(.7+j*(north.length-1.4)/15, 2.1, .07, .07, .9, green, 1.8)
        for j in range(9):
            deck.panel(1.9+3.3*j, 9.4, .13, 2.7, trim, .12)
            x, y = 20.1-3.3*j, 39.55
            m.box(x, y, 9.1, 1.3, 1.3, .72, "a9443a", bottom=False)
        for j in range(8):
            s = 2.9+j*(north.length-5.8)/7
            m.wire(north.pt(s, 7.6), north.pt(s, 5.74, 1.95), .04, dark)
        for x, y in ((1, 23.5), (9, 29), (15, 20.5), (-7, 30)):
            mechanical(m, x, y, 13.15, 2.9, 2.1, 1.05, "a4a8a7", vents=1)
        for s in (6, 17, 28, 39):
            m.light(*north.xy(s, 1.2), 3.6, 1.75, "ffc27e", True)


def street(m):
    """Recessed lobby, stone piers and the timber-lined canopy."""
    stone, wood = ashlar("c08a56"), "a8623c"
    trim, pane, glow = metal("b9c0c0"), glass("46626b"), warm("8a6a4c")
    turn = [(-12.5-6*sin(pi*t/8), -33.5-6*cos(pi*t/8)) for t in range(4, -1, -1)]
    plan = turn+[(22, -39.5), (22, -38.2), (26.2, -38.2), (26.2, 9.1), (22.2, 9.1),
                 (22.2, 13.4), (-18.5, 13.4)]
    for i, w in enumerate(m.walls(plan)):
        service = 5 <= i < len(plan)-1
        w.panel(w.length/2, -1.7, w.length, CANOPY+1.7, "aaa79f" if service else stone, 0)
        curved, south, west = i < 4, i == 4, i == len(plan)-1
        if not (curved or south or west):
            continue
        n = 1 if curved else round(w.length/3.05)
        for j in range(n):
            s = w.length*(j+.5)/n
            bright = curved or (south and j in (0, 1, 6)) or (west and j in (11, 13, 14, 5))
            w.panel(s, -.45, w.length/n-.22, 5.55, glow if bright else pane, .06)
            if m.detail:
                w.panel(s, 2.55, w.length/n, .13, trim, .13)
                w.panel(s-w.length/n/2+.06, -.45, .12, 5.55, trim, .13)
    garage = m.wall((26.2, -38.2), (26.2, 9.1))
    garage.panel(13, -.6, 7.2, 4.3, glass("2b3033"), .08)
    garage.panel(33, -.2, 5.2, 4.1, glass("2b3033"), .08)
    # One continuous edge follows the west and south pavements.
    eave = [(-25, -45.1), (22, -45.1), (22, -39.2), (-17.9, -39.2), (-17.9, 13.35), (-25, 13.35)]
    m.sides(eave, CANOPY-.62, eave, CANOPY, metal("cbd2d2"))
    m.cap(eave, CANOPY, "aeb6b6")
    soffit(m, eave, CANOPY-.62, wood)
    for y in (-30.4, -20.4, -10.4, -.4, 9.2):
        m.box(-21.3, y, -1.7, 1.45, 1.9, CANOPY+1.08, stone, top=False, bottom=False)
    for x in (-13, -3, 7, 17):
        m.box(x, -41.6, -1.7, 1.9, 1.45, CANOPY+1.08, stone, top=False, bottom=False)
    # Suspended slatted canopy at the main doors, left blank.
    m.box(-22.6, -25.4, 3.3, 3.1, 7.4, .24, wood)
    if m.detail:
        for j in range(9):
            y = -42.4+6.6*j
            m.light(-23.1, y, CANOPY-.75, 3.3, "ffc484", True)
        for j in range(6):
            m.light(-14+6.4*j, -43.6, CANOPY-.75, 3.3, "ffc484", True)
        for y in (-28.4, -22.4):
            m.wire((-22.6, y, 3.5), (-22.6, y, CANOPY-.6), .05, metal("30363a"))


def build(m):
    pale, line = metal("b4c4cd"), metal("8398a6")
    blade, sash = metal("a3b5c0"), metal("5d7484")
    slab, dusk = curtain("7391aa"), curtain("56788f")
    dark, slat = glass("30363b"), metal("6d777c")
    frost, roof = metal("aebfc8"), "d3d1c8"
    street(m)
    warehouse(m)

    # Garage podium. The upper three storeys turn from louvres to clear glazing.
    podium = [(-18.2, -42.75), (21.95, -42.75), (21.95, -38.2), (26.2, -38.2), (26.2, 9.1),
              (22.2, 9.1), (22.2, 13.4), (-18.4, 13.4), (-18.4, 9.3), (-22.5, 9.3),
              (-22.5, -27.3), (-18.2, -27.3)]
    m.prism(podium, CANOPY, PODIUM, mirror("7f98a5"), cap="c5c5bf")
    for i, w in enumerate(m.walls(podium)):
        if i in (0, 1):
            bands(m, w, CANOPY, PODIUM, 10, blade, sash)
            continue
        if i in (3, 9):
            louvres(m, w, CANOPY+.5, LOUVRE, 4, dark, slat)
            grid(m, w, LOUVRE, PODIUM, 4, pale, line)
        else:
            grid(m, w, CANOPY, PODIUM, 10, pale, line)
        w.box(w.length/2, PODIUM, w.length, .3, .55, pale, -.15)

    # Office floors east of the slab, with a slightly bowed south face.
    office = [(-3.5, -42.2), (5, -42.75), (21.8, -42.75), (21.8, 12.8), (-3.5, 12.8)]
    m.prism(office, PODIUM, ROOF, dusk, cap=roof)
    for i, w in enumerate(m.walls(office)):
        if i < 4:
            bands(m, w, PODIUM, ROOF, FLOORS, blade, sash)
            w.box(w.length/2, ROOF, w.length, .4, .75, pale, -.2)

    # The tall slab leans gently away from Colorado at its north end.
    plan = [(-18.2, -43.2), (-3.5, -43.2), (-3.5, 12.95), (-15.9, 12.95), (-17.15, 1), (-18.2, -19)]
    well = [(-16.3, -41.3), (-5.4, -41.3), (-5.4, 11), (-14.1, 11), (-15.25, 1), (-16.3, -19)]
    lower = [(-18.2, -43.2), (-3.5, -43.2), (-3.5, -42.2), (-18.2, -42.2)]
    m.prism(lower, 12.4, PODIUM, slab, cap=False)
    soffit(m, lower, 12.4, pale)
    m.sides(plan, PODIUM, plan, ROOF, slab)
    m.sides(plan, ROOF, plan, CROWN, frost)
    m.cap(plan, CROWN, "d9d3c4", [well])
    m.sides(well[::-1], ROOF+.3, well[::-1], CROWN, "a9a79e")
    m.cap(well, ROOF+.3, "bfbcb2")
    grid(m, m.wall(*lower[:2]), 12.4, PODIUM, 9, pale, line)
    for i, w in enumerate(m.walls(plan)):
        if i != 1:
            grid(m, w, PODIUM, ROOF, FLOORS, pale, line)
        # Warm uprights glow behind the screen that hides the roof plant.
        n = max(1, round(w.length/2.45))
        for j in range(n):
            w.panel(w.length*(j+.5)/n, ROOF+1.1, .46, CROWN-ROOF-1.5, warm("e0c08c"), .06)
        w.panel(w.length/2, ROOF, w.length, .3, line, .09)
        w.panel(w.length/2, CROWN-.3, w.length, .3, pale, .13)
        if m.detail:
            for j in range(1, 4):
                w.panel(w.length/2, ROOF+j*2.65, w.length, .09, line, .1)

    # Horizontally banded bay at the south-west corner.
    bay = [(-23.4, -37.5), (-18.2, -39.6), (-18.2, -27.3), (-23.4, -27.3)]
    m.prism(bay, CANOPY, ROOF-.6, dusk, cap=roof)
    for i, w in enumerate(m.walls(bay)):
        if i != 1:
            bands(m, w, CANOPY, PODIUM, 10, blade, sash, step=2.6)
            bands(m, w, PODIUM, ROOF-.6, FLOORS, blade, sash, step=2.6)
            w.box(w.length/2, ROOF-.6, w.length, .3, .5, pale, -.15)

    # Penthouse on the main roof and cooling plant within the open crown.
    m.box(2.3, -14.45, ROOF, 11.6, 28.9, 6.1, "c9c8c0", top="dddbd3", bottom=False)
    for y in (8.1, 2.6):
        m.box(-10.6, y, ROOF+.3, 5.5, 4.5, 9.3, "9aa0a0", bottom=False)
        if m.detail:
            for x in (-12, -9.2):
                m.column(x, y, ROOF+9.6, 1.15, .3, "4f5a60", 12)
    m.box(-10.6, -15.2, ROOF+.3, 4.4, 7.8, 4.1, "b3b8b7", bottom=False)
    for y in (-1.1, -9.6, -19.8, -28.3, -38.6):
        m.box(-10.8, y, ROOF+4.1, 10.7, .5, .7, "c8c2b2")
    if m.detail:
        edge = m.wall((8.1, -28.9), (8.1, 0))
        for j in range(1, 9):
            edge.panel(j*edge.length/9, ROOF+.3, .1, 5.5, "a9aaa4", .05)
        for x, y in ((14, 5), (15, -36), (3, 6)):
            m.box(x, y, ROOF, 1.5, 1.5, .8, "a7aaa7", bottom=False)
    m.light(-4.4, 11.9, CROWN+.4, 5, "ff735e", True)
