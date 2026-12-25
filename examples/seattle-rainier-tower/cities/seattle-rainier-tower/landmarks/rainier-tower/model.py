"""Rainier Tower, 1301 Fifth Avenue, Seattle.

A square office shaft balanced on a flared concrete pedestal. In the model
frame Fifth Avenue is on +X and University Street on -Y. Zero is 48.5 m in the
2021 federal survey, the grade beside the middle of the Fifth Avenue front.
"""
from art import glass, lit, metal, warm, washed, window

PLACE = dict(name="Rainier Tower", at=[-122.33436087, 47.60881967], angle=32.25,
             group="attraction", view=[0, 0, 77, 17.35, 62, -72], anchor=[0, 0, 165],
             replace=[[(-21.2, -25.1), (21.2, -25.1), (21.2, 21.2), (-21.2, 21.2)]],
             lot=dict(ground=[-21.3, -28.4, 24.1, 22.2], surface="plaza"))

# Surveyed planes, metres above the datum.
SKIRT, SILL = 36.9, 37.85
DECK, PARAPET = 157.65, 158.85
OUT = 21.15          # outer face of the aluminium piers
PANE = 20.6          # recessed glazing
CROWN = 149.2        # estimated underside of the plain band
BAYS, PITCH, PIER = 14, 2.85, 1.05
FLOORS = 29
STOREY = (CROWN-SILL)/FLOORS
FOOT, HEAD = 10.6, 20.4   # half widths of the pedestal

ALUMINIUM = metal("d6d6d0")
BAND = metal("dddcd6")
SEAM = "a5a7a4"
SPANDREL = "594e45"
DARK = glass("2b3036")
CONCRETE = "bbb4a6"
JOINT = "57534c"
STONE = "cfc8b8"
COPING = "aaa497"
ROOF = "d9dad6"
PLANT = metal("b3b8b8")
STEEL = metal("666c70")


def octagon(half, cut):
    h, k = half, half-cut
    return [(-k, -h), (k, -h), (h, -k), (h, k), (k, h), (-k, h), (-h, k), (-h, -k)]


def square(half):
    return [(-half, -half), (half, -half), (half, half), (-half, half)]


def block(m, w, s, e, n, z, top, paint, cap=None):
    m.prism([(w, s), (e, s), (e, n), (w, n)], z, top, paint, cap=cap)


def lining(m, ring, z, top, paint):
    """Walls that face the inside of an opening."""
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        m.quad((c, d, z), (a, b, z), (a, b, top), (c, d, top), paint)


def flare(z):
    t = max(0, (z-1.5)/(SKIRT-1.5))
    return FOOT+(HEAD-FOOT)*t**3


def pedestal(m):
    levels = [-.6, 5, 10, 14, 17.5, 20.5, 23.2, 25.6, 27.8, 29.8, 31.6, 33.3, 35.2, SKIRT+.03]
    for z, top in zip(levels, levels[1:]):
        m.prism(square(flare(z)), z, top, CONCRETE, cap=False, roof=square(flare(top)))
        # The open joint where two curved faces meet.
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            a, b = flare(z)+.02, flare(top)+.02
            m.wire((x*a, y*a, z), (x*b, y*b, top), .1, JOINT)
    if m.detail:
        # Faint pour lines in the board-formed concrete.
        for z in levels[2:-1:2]:
            h = flare(z)+.03
            r = square(h)
            for (a, b), (c, d) in zip(r, r[1:]+r[:1]):
                m.wire((a, b, z), (c, d, z), .025, "aca597")


def occupied(side, floor, bay):
    """A stable scatter of rooms, usually one to three bays wide."""
    room = (bay+side*3+floor % 3)//2
    n = (side*7919+floor*3571+room*1301+floor*room*97) % 1009
    return (n*n+n*31) % 101 < 17


def shaft(m):
    m.prism(octagon(PANE, .1), SILL-.02, CROWN+.02, DARK, cap=False)
    for side, wall in enumerate(m.walls(square(PANE))):
        mid = wall.length/2
        reach = 7*PITCH*2
        for f in range(FLOORS):
            z = SILL+f*STOREY
            wall.panel(mid, z, reach, 1.45, SPANDREL, .07)
            for bay in range(BAYS):
                if occupied(side, f, bay):
                    s = mid+(bay-6.5)*PITCH
                    # One lit pane or both, split by the slim mullion.
                    both = (f*5+bay*3+side) % 4
                    for k in (-1, 1):
                        if both or k > 0:
                            wall.panel(s+k*.45, z+1.5, .76, STOREY-1.6,
                                       window("7d7262"), .1)
        for i in range(BAYS+1):
            s = mid+(i-7)*PITCH
            m.box(*wall.xy(s, (OUT-PANE)/2), SILL-.02, PIER, OUT-PANE, CROWN-SILL+.04,
                  ALUMINIUM, wall.angle, top=False, bottom=False)
            if m.detail:
                for k in (-.17, .17):
                    m.wire(wall.pt(s+k, SILL, OUT-PANE+.02),
                           wall.pt(s+k, CROWN, OUT-PANE+.02), .022, SEAM)
                for f in range(1, FLOORS):
                    z = SILL+f*STOREY
                    m.wire(wall.pt(s-PIER/2, z, OUT-PANE+.02),
                           wall.pt(s+PIER/2, z, OUT-PANE+.02), .018, SEAM)
        for bay in range(BAYS):
            wall.panel(mid+(bay-6.5)*PITCH, SILL, .1, CROWN-SILL, ALUMINIUM, .2)
    # A narrow glazed facet turns every corner.
    k, h = 7*PITCH+PIER/2, OUT-.06
    for side in range(4):
        def at(x, y, z):
            for _ in range(side):
                x, y = -y, x
            return x, y, z
        m.quad(at(k, -h, SILL), at(h, -k, SILL), at(h, -k, CROWN), at(k, -h, CROWN), DARK)
        for f in range(FLOORS):
            z = SILL+f*STOREY
            a, b = k+.02, h+.02
            m.quad(at(a, -b, z), at(b, -a, z), at(b, -a, z+1.45), at(a, -b, z+1.45), SPANDREL)


def crown(m):
    rim = octagon(21.5, .9)
    m.prism(rim, SKIRT, SILL-.25, BAND, cap=False, bottom=True)
    m.prism(rim, SILL-.25, SILL, BAND, roof=octagon(21.2, .8))
    outer, inner = octagon(21.2, .8), octagon(20.75, .65)
    m.prism(outer, CROWN, PARAPET, BAND, cap=False)
    # Close only the overhang, leaving the deep wells open to their floors.
    core = octagon(20.5, .1)
    for (a, b), (c, d) in zip(zip(outer, core), zip(outer[1:]+outer[:1], core[1:]+core[:1])):
        m.quad((*b, CROWN), (*d, CROWN), (*c, CROWN), (*a, CROWN), BAND)
    m.cap(outer, PARAPET, BAND, [inner])
    lining(m, inner, DECK, PARAPET, BAND)
    # Four surveyed wells sink through the roof, two shallow and two deep.
    wells = [((-17.6, 13.3, -10.4, 18.0), 153.6), ((10.6, 13.2, 18.0, 18.0), 153.6),
             ((-17.5, -17.7, -13.9, -10.3), 146.6), ((13.8, -17.7, 17.5, -10.3), 146.6)]
    rings = [[(w, s), (e, s), (e, n), (w, n)] for (w, s, e, n), _ in wells]
    m.cap(inner, DECK, ROOF, rings)
    for ring, (_, floor) in zip(rings, wells):
        lining(m, ring, floor, DECK, "8d9293")
        m.cap(ring, floor, "4c5153")
    if m.detail:
        for wall in m.walls(square(21.2)):
            for i in range(29):
                s = wall.length/2+(i-14)*PITCH/2
                m.wire(wall.pt(s, CROWN+.05, .02), wall.pt(s, PARAPET-.05, .02), .022, SEAM)
            m.wire(wall.pt(.85, 156.6, .02), wall.pt(wall.length-.85, 156.6, .02), .025, SEAM)


def rooftop(m):
    # Heights and outlines of the main equipment come from the survey.
    block(m, -.25, 2.1, 6.0, 8.75, DECK, 160.6, "d5d6d2", ROOF)
    block(m, 5.95, -3.6, 9.1, 4.25, DECK, 160.6, "d5d6d2", ROOF)
    for s, n in ((10.9, 13.9), (15.2, 18.1)):
        block(m, -5.6, s, 5.6, n, DECK, 159.5, PLANT)
        if m.detail:
            for i in range(5):
                m.column(-4.4+i*2.2, (s+n)/2, 159.5, .85, .18, STEEL, 10, cap="3f4548")
    block(m, -14.9, 4.2, -13.5, 5.7, DECK, 158.95, PLANT)
    block(m, 9.8, 7.6, 11, 9, DECK, 159, PLANT)
    # Window-washing carriage with its parked jib.
    block(m, -12.7, -2.4, -8.3, .4, DECK, 160.0, PLANT)
    m.box(-10.5, -1.0, 160.0, 1.7, 1.7, 1.75, STEEL)
    m.beam((-16.8, -2.2, 159.3), (-4.4, -1.8, 159.3), .2, STEEL, 4)
    m.beam((-10.5, -1.0, 161.5), (-16.5, -2.2, 159.5), .16, STEEL, 4)
    # Two slim aerials near the edge, as seen from the west.
    for x, y, h in ((-19.5, 12.4, 162.2), (17.9, 12.7, 161.6)):
        m.beam((x, y, DECK), (x, y, h), .1, STEEL, 4)


def opening(m, wall, s, w, z, h, rows=1, light=()):
    """Dark shopfront with a slim frame. Some panes hold a warm interior."""
    n = max(2, round(w/1.6))
    wall.panel(s, z, w, h, DARK, .06)
    for i in light:
        wall.panel(s-w/2+(i+.5)*w/n, z+.15, w/n-.14, h-.3, warm("9a8a6c"), .1)
    if m.detail:
        for i in range(n+1):
            wall.box(s-w/2+i*w/n, z, .09, .16, h, STEEL, .1)
        for j in range(rows+1):
            wall.box(s, z+j*h/rows-.04, w, .16, .09, STEEL, .1)


def base(m):
    # Low stone shop building along University Street, surveyed roof at 5.3 m.
    shop = [(-10.7, -25), (21, -25), (21, -9.4), (-10.7, -9.4)]
    m.prism(shop, -.6, 4.75, STONE, cap=False)
    edge = [(-10.8, -25.1), (21.1, -25.1), (21.1, -9.3), (-10.8, -9.3)]
    m.prism(edge, 4.75, 5.3, COPING, cap="b9b7b0", bottom=True)
    south, east, north, west = m.walls(shop)
    for i, (s, w) in enumerate(((5, 6.2), (12.8, 6.2), (20.4, 6.2), (27.6, 5.4))):
        opening(m, south, s, w, .35, 3.5, 2, ((0, 2), (1,), (0, 1, 3), (2,))[i])
    for i, s in enumerate((4.1, 11.3)):
        opening(m, east, s, 5.6, .35, 3.5, 2, ((1, 2), (0,))[i])
    # Thin corner canopy that reaches over both frontages.
    canopy = [(9.6, -27.7), (23.1, -27.7), (23.1, -8.3), (21, -8.3), (21, -25), (9.6, -25)]
    m.prism(canopy, 4.35, 4.72, STEEL, bottom=True)
    # Rooftop units beside the pedestal.
    for x in (-7.5, -4.6):
        m.box(x, -19.5, 5.3, 2, 2.1, 1.25, PLANT, bottom=False)

    # Glazed lobby west of the pedestal with a stair to University Street.
    lobby = [(-21.1, -17.2), (-10.7, -17.2), (-10.7, 17), (-21.1, 17)]
    m.prism(lobby, -.6, 7.05, glass("52646a"), cap=False)
    lid = [(-21.2, -17.7), (-10.7, -17.7), (-10.7, 17.1), (-21.2, 17.1)]
    m.prism(lid, 7.05, 7.5, COPING, cap="b7b8b2", bottom=True)
    front = m.wall((-21.1, -17.2), (-10.7, -17.2))
    for i in range(6):
        if i in (1, 2, 4):
            front.panel((i+.5)*10.4/6, 1.0, 1.5, 2.5, warm("a89470"), .06)
        if i in (0, 3, 4):
            front.panel((i+.5)*10.4/6, 4.2, 1.5, 2.6, window("8b8472"), .06)
    m.box(-15.9, -18.4, 3.75, 9.6, 2.5, .25, BAND)
    for i in range(7):
        front.box(i*10.4/6, .9, .12, .2, 6.2, STEEL, .1)
    steps = 6 if m.detail else 3
    for i in range(steps):
        block(m, -20.7, -24.6+i*(5.0/steps), -10.7, -17.2, 0 if i else -.3,
              .9*(i+1)/steps, "c3bfb5")
    if m.detail:
        for x in (-20.3, -17.3, -14.2, -11.2):
            m.wire((x, -24.4, 1.0), (x, -19.8, 1.9), .035, STEEL)
            for y, z in ((-24.4, .1), (-22.1, .55), (-19.8, .9)):
                m.wire((x, y, z), (x, y, z+.95), .03, STEEL)

    # Entry from Fifth Avenue. Its width and frame are estimates.
    door = m.wall((FOOT, -7.6), (FOOT, 7.6))
    opening(m, door, 7.6, 8.2, .05, 3.2, 1, (1, 2, 3))
    m.box(FOOT+1.1, 0, 3.4, 2.4, 9.4, .28, BAND)

    # Soft light on the flare, from the street and the terrace.
    for x, y in ((14.5, 0), (0, 14.5), (15, 13)):
        m.light(x, y, 3.0, 9, "ffd9a6")
    for x, y in ((-5, -26.4), (5, -26.4), (15, -26.4), (-15.9, -21.5)):
        m.light(x, y, 2.6, 6, "ffd19a")
    for x, y in ((0, -17.5), (17.5, 0), (0, 17.5), (-17.5, 0)):
        m.light(x, y, 31, 10, "ffdcb0")


def build(m):
    pedestal(m)
    shaft(m)
    crown(m)
    rooftop(m)
    base(m)
