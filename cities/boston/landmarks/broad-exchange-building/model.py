"""Broad Exchange Building, 88 Broad Street. A nine-storey brick office block.

The local front faces -Y, onto Broad Street. Outline and roof heights follow the
city survey. Storey lines, openings and ornament are drawn by eye.
"""
from math import atan2, hypot
from art import ashlar, brick, glass, lit, metal, rectangle, warm, washed, window

PLACE = dict(name="Broad Exchange Building", group="building",
             at=[-71.0523932, 42.357541], angle=-27.5,
             view=[0, -2, 14, 19.1, 50, 350],
             replace=[[0, 1, 15, 15]], detail=52)

# Walls. The front cornice reaches 1.35 m past them, as it does at the sides.
X, FRONT, REAR, ROOF = 12.15, -13.25, 14.85, 33.1
EDGE = -14.6
BRICK = brick("9c6254")
STONE = ashlar("d9cbb1")
TRIM = "ddd0b8"
PALE = "e9dfcb"
SHADE = "a89a83"
JOINT = "74453b"
IRON = "30383a"
FRAME = "2b2f31"
DECK = "62686b"
PANE = glass("43525b")
ROOM = window("5a5b55")
SHOP = warm("56585a")
ZINC = "9aa2a2"

BAY = 4.5
PAIR = .96            # window centres either side of a bay centre
WIDE = 1.2
FLOORS = [(10.0+3.12*i, 1.98) for i in range(6)] + [(29.0, 1.62)]


def occupied(side, floor, i):
    """Same few rooms at both scales. Neighbouring windows often share one."""
    room = (side*37 + floor*53 + (i//2)*29 + floor*(i//2)*11) % 17
    return room in (2, 9) or (room in (5, 13) and (i+floor+side) % 2 == 0)


def centres(w, n):
    return [w.length/2 + (i-(n-1)/2)*BAY for i in range(n)]


def lintel(w, s, z, fancy):
    """Flared stone head. The street fronts have a stepped, scalloped top."""
    m = w.model
    a, b, h, out = WIDE/2+.04, WIDE/2+.25, .36, .07
    if not fancy:
        w.panel(s, z, 2*a+.16, .3, TRIM, out)
        return
    m.quad(w.pt(s-a, z, out), w.pt(s+a, z, out), w.pt(s+b, z+h, out), w.pt(s-b, z+h, out), PALE)
    if m.detail:
        w.panel(s, z+h, .42, .17, PALE, out)
        for k in (-1, 1):
            w.panel(s+k*(b-.12), z+h, .24, .11, PALE, out)


def opening(w, s, z, h, on, sill=True):
    m = w.model
    if m.detail:
        w.panel(s, z, WIDE, h, FRAME, .035)
        w.panel(s, z+.07, WIDE-.16, h*.5-.11, ROOM if on else PANE, .065)
        w.panel(s, z+h*.5+.04, WIDE-.16, h*.5-.11, ROOM if on else PANE, .065)
        if sill:
            w.panel(s, z-.15, WIDE+.2, .15, TRIM, .1)
    else:
        w.panel(s, z, WIDE, h, ROOM if on else PANE, .065)


def upper(w, side, n, fancy):
    for f, (z, h) in enumerate(FLOORS):
        for b, c in enumerate(centres(w, n)):
            for k in (0, 1):
                s = c + (2*k-1)*PAIR
                opening(w, s, z, h, occupied(side, f+2, 2*b+k), f != 6)
                lintel(w, s, z+h, fancy)


def second(w, side, n, stone):
    """Low second storey between two belts, richest on Broad Street."""
    z, h = 6.4, 2.05
    for b, c in enumerate(centres(w, n)):
        if stone:
            w.panel(c, 6.05, 3.7, 2.8, STONE, .03)
            if w.model.detail:
                for j in range(3):
                    w.panel(c, 6.55+j*.72, .16, .42, BRICK, .055)
        for k in (0, 1):
            s = c+(2*k-1)*PAIR
            opening(w, s, z, h, occupied(side, 1, 2*b+k), False)
            if not stone:
                lintel(w, s, z+h, side != 2)


def drop(w, s, out=.05):
    """A plain disc and hanging strip, standing in for the carved drops."""
    from details import roundel
    w.panel(s, 6.6, .32, 1.55, PALE, out)
    roundel(w, s, 8.42, .3, PALE, TRIM, out+.05, .06, 8)


def ground(w, side, n, stone):
    m = w.model
    face, line = (STONE, SHADE) if stone else (BRICK, JOINT)
    wide, top = (2.6, 4.45) if stone else (2.35, 4.35)
    if stone:
        w.panel(w.length/2, -1, w.length, 6.6, STONE, .03)
    else:
        # The Broad Street stone turns the corner, and a stone band marks the piers.
        near = w.length-.5 if side == 3 else .5
        if m.detail:
            for j in range(10):
                width = 1.0 if j % 2 else .7
                w.panel(w.length-width/2 if side == 3 else width/2, .2+j*.54, width, .54, TRIM, .03)
        else:
            w.panel(near, 0, 1, 5.6, TRIM, .03)
        w.panel(w.length/2, 1.25, w.length, .22, TRIM, .045)
    if m.detail:
        for j in range(8):
            w.panel(w.length/2, 1.62+j*.47, w.length, .055, line, .055)
    for b, c in enumerate(centres(w, n)):
        door = stone and b == n//2
        steps = 12 if m.detail else 6
        w.arch(c, -1, wide+.75, top+1.36, face, .075, steps)
        if m.detail:
            w.arch(c, -1, wide+.3, top+1.13, line, .1, steps)
        w.arch(c, -1, wide, top+1, FRAME, .13, steps)
        glaze = metal("b48c49") if door else PANE
        if m.detail:
            w.arch(c, 3.1, wide-.3, top-3.22, glaze, .16, steps)
        # Lower sash, lit in a few shopfronts, above an iron stall riser.
        on = not door and (b*5+side*3) % 4 == 1
        w.panel(c, 1.2, wide-.3, 1.72, SHOP if on else glaze, .16)
        w.box(c, top-.05, .46, .3, .78, PALE if side != 2 else TRIM, .1)
        if not m.detail:
            continue
        if door:
            for k in (-1, 0, 1):
                w.panel(c+k*.72, 0, .09, 2.95, metal("7d5f31"), .19)
            w.panel(c, 0, wide-.3, 1.2, metal("9b783e"), .165)
        else:
            for k in (-1, 1):
                w.panel(c+k*(wide-.3)*.25, .2, (wide-.3)*.42, .75, "474e4f", .165)


def entrance(w):
    """Iron balcony on two scrolled brackets, with a globe lamp to each side."""
    m, c = w.model, w.length/2
    w.box(c, 5.55, 5.2, 1.05, .42, TRIM, .5)
    for k in (-1, 1):
        w.box(c+k*2.1, 4.85, .5, .8, .72, SHADE, .4)
        w.box(c+k*2.1, 4.3, .42, .45, .58, SHADE, .24)
    if not m.detail:
        return
    a, b = c-2.5, c+2.5
    for z in (6.12, 6.92):
        m.rail([w.pt(a, z, .06), w.pt(a, z, .93), w.pt(b, z, .93), w.pt(b, z, .06)], .035, IRON, 4)
    for j in range(17):
        s = a+(b-a)*j/16
        m.quad(w.pt(s-.03, 5.97, .93), w.pt(s+.03, 5.97, .93), w.pt(s+.03, 6.92, .93), w.pt(s-.03, 6.92, .93), IRON)
    for k in (-1, 1):
        s = c+k*2.12
        w.box(s, 2.55, .16, .34, .5, IRON, .2)
        m.dome(*w.xy(s, .38), 3.05, .21, .38, lit("ffe2ae"), 8, 3)
        m.light(*w.xy(s, .8), 3.1, 5, "ffc27a")


def cornice(m, front, sides):
    """Deep overhang on Broad Street, returning one short bay at each end."""
    top = rectangle(.1, (EDGE-11.95)/2, 27.15, 2.65)
    m.prism(top, 32.42, ROOF, PALE, cap=False, bottom=True)
    inner = rectangle(.1, (EDGE+.28-11.95)/2, 26.55, 2.37)
    m.prism(inner, 32.05, 32.42, TRIM, cap=False, bottom=True)
    s0 = front.length/2
    front.box(s0, 31.42, front.length, .5, .63, TRIM, .2)
    piers = [s0+(j-2.5)*BAY for j in range(6)]
    piers[0], piers[-1] = .5, front.length-.5
    for s in piers:
        front.box(s, 31.05, .62, 1.05, 1.0, PALE, .5)
        front.box(s, 29.35, .5, .42, 1.7, PALE, .19)
        if m.detail:
            front.box(s, 28.95, .58, .3, .4, TRIM, .15)
    for w, s in sides:
        w.box(s, 31.05, .62, 1.05, 1.0, PALE, .5)
        w.box(s, 29.35, .5, .42, 1.7, PALE, .19)
    if m.detail:
        for a, b in zip(piers, piers[1:]):
            for j in range(3):
                front.box(a+(b-a)*(j+1)/4, 31.72, .4, .85, .33, PALE, .52)
            for j in range(12):
                front.panel(a+.45+(b-a-.9)*(j+.5)/12, 31.5, .13, .3, SHADE, .47)


def duct(m, path):
    for (a, b), (c, d) in zip(path, path[1:]):
        m.box((a+c)/2, (b+d)/2, ROOF+.35, hypot(c-a, d-b)+.42, .52, .5, "bcc2c1", atan2(d-b, c-a))


def rooftop(m):
    outline = [(-13.475, EDGE), (13.675, EDGE), (13.675, -11.95), (X, -11.95),
               (X, REAR), (-X, REAR), (-X, -11.95), (-13.475, -11.95)]
    m.cap(outline, ROOF, DECK)
    # Penthouse, plant and vents at their surveyed positions and heights.
    m.box(1.92, -1.68, ROOF, 5.18, 5.36, 4.2, "7b8082", top=DECK, bottom=False)
    m.box(6.31, -.68, ROOF, 2.48, 2.39, 4.2, ZINC, bottom=False)
    m.box(-2.52, 13.02, ROOF, 3.26, 3.55, 2.2, "85807a", top=DECK, bottom=False)
    m.box(4.78, -5.89, ROOF+.4, 3.6, 1.8, 2.5, "b9bfbf")
    m.box(3.05, 8.71, ROOF+.35, 1.3, 5.1, 1.15, "b3baba")
    duct(m, [(-.2, 13.95), (8.6, 13.95), (11.1, 12.1), (11.1, -7.2), (10.1, -8.2), (7.6, -8.2)])
    if not m.detail:
        return
    m.box(3.3, 4.05, ROOF, .8, 4.2, 1.1, ZINC, bottom=False)
    m.box(-1.63, 6.68, ROOF, .98, 1.98, 1.2, "b77e63", top="d8cdbb", bottom=False)
    for k in (-1, 1):
        m.column(-1.63, 6.68+k*.45, ROOF+1.2, .24, .35, "8f5a47", 8, cap=IRON)
    m.box(11.53, 9.44, ROOF, .95, .95, 1.5, ZINC, bottom=False)
    # Skylights on the Franklin Street side, placed by eye.
    for y in (.4, 4.7, 9.0):
        m.box(-5.6, y, ROOF, 1.9, 2.3, .3, "c4c9c6", top=False, bottom=False)
        m.prism(rectangle(-5.6, y, 1.9, 2.3), ROOF+.3, ROOF+.72, glass("9fb0b2"),
                roof=rectangle(-5.6, y, .3, .9))
    # Open screen round the plant in front of the penthouse.
    for x, y, w, d in ((2.9, -7.75, 8.4, .16), (-1.22, -6.1, .16, 3.14), (7.02, -6.1, .16, 3.14),
                       (2.55, -6.1, .16, 3.14)):
        m.box(x, y, ROOF, w, d, 2.0, "8a8f8e", top=PALE, bottom=False)
    for x, y in ((7.0, 1.3), (-2.4, -2.8), (8.6, -3.5)):
        m.column(x, y, ROOF, .22, 1.1, ZINC, 7)
    # Low curb and coping behind the flat roof edge.
    for x, y, w, d in ((0, REAR-.17, 2*X, .3), (-X+.17, 1.45, .3, 26.5), (X-.17, 1.45, .3, 26.5)):
        m.box(x, y, ROOF, w, d, .2, "8c8579", bottom=False)
    m.box(0, -11.7, ROOF, 24, .22, .12, "555b5e", bottom=False)


def build(m):
    ring = [(-X, FRONT), (X, FRONT), (X, REAR), (-X, REAR)]
    m.prism(ring, -1, ROOF, BRICK, cap=False)
    walls = m.walls(ring)
    for side, w in enumerate(walls):
        n = 5 if side % 2 == 0 else 6
        street = side != 2
        ground(w, side, n, side == 0)
        second(w, side, n, side == 0)
        upper(w, side, n, street)
    # Continuous belts at the storey breaks, each owned by one ring.
    centre = (FRONT+REAR)/2
    for z, out, h, tint in ((5.55, .22, .16, TRIM), (5.71, .36, .24, PALE),
                            (9.02, .16, .2, TRIM), (9.22, .3, .22, PALE),
                            (28.12, .16, .2, TRIM), (28.32, .3, .24, PALE)):
        if not m.detail and out < .2:
            continue
        m.box(0, centre, z, 2*(X+out), REAR-FRONT+2*out, h, tint)
    front, right, _, left = walls
    if m.detail:
        for j in range(6):
            s = front.length/2+(j-2.5)*BAY
            drop(front, min(max(s, .55), front.length-.55))
        drop(left, left.length-.5)
        drop(right, .5)
    entrance(front)
    cornice(m, front, [(left, left.length-.5), (right, .5)])
    rooftop(m)
