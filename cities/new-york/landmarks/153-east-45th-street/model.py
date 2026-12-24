"""153 East 45th Street, the mid-block wing of the 730 Third Avenue offices.

Local -Y faces East 45th Street. The east side joins the avenue building.
"""
from art import brick, glass, leaf, metal, pavers, warm, washed, window

PLACE = dict(name="153 East 45th Street", at=[-73.9736568, 40.7532146],
             angle=-29.1, group="building", view=[0, -2, 40, 18.2, 50, -14],
             detail=80, replace=[[0, 0, 8, 8]])

W, E = -14.52, 15.58            # survey tiers, metres from the pin
STREET, FRONT, BACK, YARD = -15.65, -9.5, 7.96, 14.15
BASE, TERRACE, ROOF = 8.2, 23.4, 76.8

PIER = brick("aeaba5")
COPING = "d3d0c8"
SPANDREL = glass("3c434c")
PANE = glass("5d7480")
FRAME = metal("c3c5c3")
DARK = metal("292b2d")
MARBLE = "dddcd8"
DECK = pavers("b3aca0")
SOIL = "4e4a3f"


def occupied(floor, bay, face):
    seed = floor*73 + bay*41 + face*97 + floor*bay*13 + bay*bay*19
    return (seed ^ (seed >> 4)) % 19


def bays(m, wall, face, count, z, floors, pitch, first, start=0, end=None):
    """Tall dark glazed slots between masonry piers."""
    end = wall.length if end is None else end
    step = (end-start)/count
    pier = step*.27
    top = z+floors*pitch
    for i in range(count+1):
        s = start+i*step
        lo = max(s-pier/2, start)
        hi = min(s+pier/2, end)
        if m.detail:
            wall.box((lo+hi)/2, z, hi-lo, .3, top-z, PIER, .07)
        else:
            wall.panel((lo+hi)/2, z, hi-lo, top-z, PIER, .16)
    for f in range(floors):
        sill = z+f*pitch+1.4
        height = pitch-1.5
        if not m.detail:
            wall.panel((start+end)/2, sill, end-start, height, PANE, .04)
        for i in range(count):
            s = start+(i+.5)*step
            clear = step-pier
            on = occupied(first+f, i, face)
            paint = warm("a18f74") if on == 0 else window("8c8a7c") if on < 3 else PANE
            if m.detail:
                wall.panel(s, sill, clear, height, paint, .04)
                wall.panel(s, sill-.09, clear, .1, FRAME, .08)
                wall.panel(s, sill+height-.01, clear, .1, FRAME, .08)
                wall.panel(s, sill, .08, height, FRAME, .08)
            elif on < 3:
                wall.panel(s, sill, clear, height, paint, .1)


def ground(m, wall):
    """Two floors of pale marble with four broad black-framed openings."""
    wall.panel(wall.length/2, 0, wall.length, BASE, MARBLE, .16)
    step = wall.length/4
    for i in range(4):
        s = (i+.5)*step
        door = i == 2
        wide = step-1.1
        wall.panel(s, .1, wide, 6.9, DARK, .2)
        for z, h in ((.45, 3.0), (4.45, 2.3)):
            if door and z > 1:
                z, h = 3.55, 3.2
            for side in (-1, 1):
                on = door or (i == 0 and side < 0 and z < 1)
                wall.panel(s+side*wide*.24, z, wide*.44, h,
                           warm("a98f6c") if on else PANE, .24)
        if m.detail:
            for k in (-1, 1):
                wall.box(s+k*(wide/2+.02), .1, .12, .3, 6.9, DARK, .2)
            wall.box(s, 6.95, wide+.16, .3, .14, DARK, .2)
            if door:
                for k in (-.3, -.1, .1, .3):
                    wall.panel(s+k*wide, .2, .09, 3.0, DARK, .28)
                m.light(*wall.xy(s, 1.3), 3.4, 4.5, "ffd6a2")
    wall.box(wall.length/2, BASE-.26, wall.length, .34, .26, "8f8e88", .1)


def parapet(m, a, b, z, top, inside=.36):
    """A low wall whose outer face continues the elevation below."""
    wall = m.wall(a, b)
    wall.box(wall.length/2, z, wall.length, inside, top-z, PIER, -inside/2, COPING)
    if m.detail:
        n = max(2, round(wall.length/2.5))
        for rise in (.35, .7, 1.02):
            m.beam(wall.pt(.18, top+rise, -.2), wall.pt(wall.length-.18, top+rise, -.2),
                   .035, FRAME, 3)
        for i in range(n+1):
            s = .18+(wall.length-.36)*i/n
            m.beam(wall.pt(s, top, -.2), wall.pt(s, top+1.02, -.2), .04, FRAME, 3)


def bed(m, x, y, w, d, z, tall=0):
    """A planted trough with irregular low foliage."""
    m.box(x, y, z, w, d, .42, "77736a", top=SOIL, bottom=False)
    if not m.detail:
        m.box(x, y, z+.42, w*.8, d*.8, .55, leaf("687953"), bottom=False)
        return
    n = max(1, round(max(w, d)/1.35))
    for i in range(n):
        t = (i+.5)/n-.5
        u, v = (t*w, 0) if w > d else (0, t*d)
        h = .42+.16*((i*7+round(x*3)) % 4)
        m.ellipsoid(x+u, y+v, z+.28, min(w, 1.5)*.48, min(d, 1.5)*.48, h*1.5,
                    leaf(("6d7f55", "7e8a5c", "596e4c")[(i+round(y)) % 3]), 6, 3, i)
    for i in range(tall):
        t = (i+.5)/tall-.5
        m.tree(x+t*w if w > d else x, y+t*d if d >= w else y, z+.4, 3.1+.4*(i % 2))


def pergola(m, x, y, w, d, z):
    """Dark posts and a louvred canopy."""
    if not m.detail:
        m.box(x, y, z+2.85, w, d, .22, "575653")
        return
    for sx in (-1, 1):
        m.box(x+sx*(w/2-.1), y, z+2.8, .2, d, .28, DARK)
        for t in (-.5, 0, .5):
            m.box(x+sx*(w/2-.1), y+t*(d-.2), z, .2, .2, 2.8, DARK, top=False, bottom=False)
    for t in (-.5, 0, .5):
        m.box(x, y+t*(d-.2), z+2.8, w-.4, .2, .28, DARK)
    n = round(d/.55)
    for i in range(n):
        yy = y-d/2+(i+.5)*d/n
        if min(abs(yy-y-t*(d-.2)) for t in (-.5, 0, .5)) > .2:
            m.box(x, yy, z+2.93, w-.4, .3, .07, "77736b")


def rooftop(m):
    # The bulkhead straddles the survey boundary and meets its eastern half.
    m.box((8.22+E)/2, 2.4, ROOF, E-8.22, 9.2, 3.5, PIER, top="c9c4b8", bottom=False)
    if m.detail:
        front = m.wall((8.22, -2.2), (E, -2.2))
        front.panel(5.6, ROOF, 1.1, 2.2, DARK, .05)
        m.box((8.22+E)/2, -2.1, ROOF+3.5, E-8.22, .2, .16, COPING)
        m.box(8.32, 2.4, ROOF+3.5, .2, 9.2, .16, COPING)
    pergola(m, -9.6, -.6, 4.4, 13.2, ROOF)
    pergola(m, 4.7, -.9, 4.4, 13.2, ROOF)
    bed(m, -13.2, -.8, 1.5, 14.6, ROOF, 4)
    bed(m, -4.3, 6.7, 6.4, 1.3, ROOF, 1)
    bed(m, -2.4, -8.3, 8.4, 1.2, ROOF, 1)
    bed(m, 11.7, -8.3, 6.6, 1.2, ROOF, 2)
    bed(m, 11.9, -2.95, 5.8, .9, ROOF)
    bed(m, -5.7, -1.1, 1.6, 2.6, ROOF, 1)
    bed(m, .5, -1.4, 1.9, 3.0, ROOF, 1)
    if m.detail:
        for x in (-3.7, -1.9):
            m.box(x, 3.1, ROOF+.7, .85, 2.5, .1, "4e4a45")
            m.box(x, 3.1, ROOF, .4, 1.7, .7, "4e4a45", top=False, bottom=False)
        for x, y in ((-3.4, -4.6), (9.2, -5.5)):
            m.column(x, y, ROOF, .1, .7, DARK, 5, cap=False)
            m.column(x, y, ROOF+.7, .75, .07, washed("d9d3c6"), 10)
        for x, y in ((-5.8, 2.2), (1.6, -5.2), (7.6, -6.2)):
            m.light(x, y, ROOF+.5, 2.4, "ffc98c", True)


def build(m):
    low = [(W, STREET), (E, STREET), (E, FRONT), (W, FRONT)]
    slab = [(W, FRONT), (E, FRONT), (E, BACK), (W, BACK)]
    yard = [(W, BACK), (E, BACK), (E, YARD), (W, YARD)]

    # Street-wall terrace, four office floors above the marble base.
    m.prism(low, -.8, TERRACE, SPANDREL, cap=DECK)
    street = m.wall(low[0], low[1])
    ground(m, street)
    bays(m, street, 0, 8, BASE, 4, (TERRACE-BASE)/4, 2)
    street.panel(street.length/2, TERRACE-.1, street.length, 1.2, PIER, .17)
    parapet(m, low[0], low[1], TERRACE, 24.5)
    parapet(m, (W, FRONT), (W, STREET+.36), TERRACE, 24.5)
    side = m.wall((W, FRONT), (W, STREET))
    side.panel(side.length/2, -.8, side.length, 24.5+.8, PIER, .02)

    # Main slab, fifteen further floors.
    m.prism(slab, -.8, ROOF, SPANDREL, cap=DECK)
    pitch = (ROOF-TERRACE)/15
    front = m.wall(slab[0], slab[1])
    bays(m, front, 1, 8, TERRACE, 15, pitch, 6)
    rear = m.wall(slab[2], slab[3])
    bays(m, rear, 2, 8, 8.2, 19, (ROOF-8.2)/19, 2)
    west = m.wall(slab[3], slab[0])
    ends = 4.6
    for s, w in ((ends/2, ends), (west.length-ends/2, ends)):
        west.panel(s, -.8, w, ROOF+.8, PIER, .02)
    west.panel(west.length/2, -.8, west.length-2*ends, TERRACE+.8, PIER, .02)
    bays(m, west, 3, 2, TERRACE, 15, pitch, 6, ends, west.length-ends)
    for wall in (front, rear, west):
        wall.panel(wall.length/2, ROOF-.1, wall.length, .5, PIER, .17)
    parapet(m, slab[0], slab[1], ROOF, 77.2)
    parapet(m, slab[2], slab[3], ROOF, 77.2)
    parapet(m, (W, BACK-.36), (W, FRONT+.36), ROOF, 77.2)
    rooftop(m)

    # Planted setback above the sidewalk.
    for x in (-10.9, -3.3, 4.3, 11.7):
        bed(m, x, -14.1, 5.2, 1.4, TERRACE)

    # Low rear extension behind the East 46th Street houses.
    m.prism(yard, -.8, 7.4, PIER, cap="8d8981")
    if m.detail:
        for x in (-9, -1, 8):
            m.box(x, 11.3, 7.4, 3, 1.9, 1.4, metal("8f9493"), bottom=False)
