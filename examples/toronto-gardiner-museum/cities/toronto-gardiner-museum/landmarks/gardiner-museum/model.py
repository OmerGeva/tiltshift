"""The Gardiner Museum, 111 Queen's Park, Toronto. Street on the negative Y side."""
from math import pi
from art import ashlar, clear_glass, glass, metal, warm

# Envelope of City massing record 703, in this model's frame.
OUTLINE = [(-23.15, -2.24), (-15.9, -2.24), (-15.9, -5.45), (-7.75, -5.45), (-7.75, -9.12),
           (-5.15, -9.12), (-5.15, -21.4), (6.71, -21.4), (6.71, -27.77), (13.33, -27.77),
           (13.33, -1.34), (14.32, -1.34), (14.32, 9.8), (13.33, 9.8), (13.33, 16.38), (-23.15, 16.38)]
# The service lane follows the north and east walls, so paving stops close to them.
GROUND = [(-23.35, -3.1), (-16.8, -3.1), (-16.8, -6.3), (-8.7, -6.3), (-8.7, -10),
          (-6.1, -10), (-6.1, -22.4), (5.8, -22.4), (5.8, -28.8), (13.95, -28.8),
          (13.95, -2), (14.9, -2), (14.9, 10.5), (13.55, 10.5), (13.55, 16.58), (-23.35, 16.58)]

PLACE = dict(name="Gardiner Museum", at=[-79.3931, 43.668122], angle=-73.0844,
             group="attraction", view=[-1, -9, 6.5, 19.55, 58, 58], detail=60,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("d3c6b1")
TRIM = ashlar("e0d6c4")
SOFFIT = ashlar("b8ab98")
GRANITE = ashlar("30333a")
LOUVRE = metal("b5a998")
SHADE = metal("6b655d")
PANE = glass("40566a")
DEEP = glass("2b3a47")
ROOM = warm("9b8c74")
SHOP = warm("b49c78")
MULLION = metal("33383f")
RAIL = clear_glass("a8cdd3")
ROOF = "a2988b"
GRAVEL = "938a7e"
WHITE = metal("d8d9d4")
YELLOW = metal("cfa744")

SOFFIT_Z, BAND, SHOP_TOP, TIER_TOP, DECK, EAVE, TOP = 3.95, 4.7, 4.7, 8.85, 9.3, 14.2, 16.6


def block(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def side(m, name, x0, y0, x1, y1):
    """One outward wall of a box: front to the street, then right, back, left."""
    return m.wall(*dict(front=((x0, y0), (x1, y0)), right=((x1, y0), (x1, y1)),
                        back=((x1, y1), (x0, y1)), left=((x0, y1), (x0, y0)))[name])


def glazing(m, wall, s0, s1, z0, z1, bays, rooms=(), rail=None, out=.05, lit=ROOM, dark=PANE):
    """A dark sheet with separate occupied panes, identical at both detail levels."""
    w = (s1-s0)/bays
    wall.panel((s0+s1)/2, z0, s1-s0, z1-z0, dark, out)
    for i in rooms:
        wall.panel(s0+w*(i+.5), z0+.12, w-.14, (rail or z1)-z0-.24, lit, out+.05)
    if m.detail:
        for i in range(bays+1):
            wall.panel(s0+w*i, z0, .09, z1-z0, MULLION, out+.1)
        if rail:
            wall.panel((s0+s1)/2, rail-.04, s1-s0, .09, MULLION, out+.12)


def portal(m, x0, x1, y0, y1, z0, z1, t=.5, foot=True):
    """Limestone picture frame projecting toward the street."""
    block(m, x0, y0, x0+t, y1, z0, z1-t, STONE, top=False, bottom=foot)
    block(m, x1-t, y0, x1, y1, z0, z1-t, STONE, top=False, bottom=foot)
    block(m, x0, y0, x1, y1, z1-t, z1, TRIM, bottom=True)
    if foot:
        block(m, x0+t, y0, x1-t, y1, z0, z0+t, TRIM, bottom=True)


def parapet(m, a, b, z, h=.32, t=.42):
    """Pale coping on the roof edge, inside the line a to b."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, t, h, TRIM, -t/2)


def balustrade(m, a, b, z, h=1.05):
    w = m.wall(a, b)
    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, z+h), w.pt(0, z+h), RAIL)
    m.quad(w.pt(w.length, z), w.pt(0, z), w.pt(0, z+h), w.pt(w.length, z+h), RAIL)
    if m.detail:
        m.wire(w.pt(0, z+h), w.pt(w.length, z+h), .025, WHITE)


def galleries(m):
    """The large rear block, with a glass band under a thin dark roof."""
    x0, y0, x1, y1 = -23.15, -2.24, 7.59, 16.38
    block(m, x0, y0, x1, y1, -.3, 14.55, STONE, top=False)
    block(m, x0+.12, y0+.12, x1-.12, y1-.12, 14.55, 16.2, PANE, top=False)
    block(m, x0-.15, y0-.15, x1+.15, y1+.15, 16.2, TOP, metal("5a5752"), top=ROOF, bottom=True)
    if m.detail:
        for name, n in (("front", 20), ("right", 12), ("back", 20), ("left", 12)):
            w = side(m, name, x0+.12, y0+.12, x1-.12, y1-.12)
            for i in range(1, n):
                w.panel(w.length*i/n, 14.55, .08, 1.65, MULLION, .04)
    for name, slots, rooms in (("left", (4, 9.3, 14.6), (1,)), ("back", (5, 11.4, 17.8, 24.2), (0, 6))):
        w = side(m, name, x0, y0, x1, y1)
        for i, s in enumerate(slots):
            for f, z in enumerate((5.3, 10)):
                w.panel(s, z, 1.05, 3.1, ROOM if i*2+f in rooms else DEEP, .05)
                if m.detail:
                    w.box(s, z-.15, 1.35, .24, .15, TRIM, .1)
    back = side(m, "back", x0, y0, x1, y1)
    back.panel(3.4, -.02, 3.2, 3.1, metal("50565b"), .06)
    # Hatch, vents and the pale rooftop unit near the southeast corner.
    block(m, 4.4, 12.6, 5.5, 14, TOP, 17.05, WHITE)
    if m.detail:
        for x, y in ((-18, 4), (-13, 9), (-9, 3.5), (-5, 11), (-1, 6), (2.5, 9.5), (-19, 13)):
            m.column(x, y, TOP, .13, .38, WHITE, 6)


def north_steps(m):
    """Three glass boxes that step down and out toward the garden."""
    block(m, -15.9, -5.45, -7.75, -2.24, -.3, EAVE, STONE, top=GRAVEL)
    # Upper tier.
    block(m, -7.75, -8.44, .36, -2.24, -.3, EAVE-.02, PANE, top=GRAVEL)
    portal(m, -7.75, .36, -9.12, -8.44, -.3, EAVE, .48, False)
    block(m, -7.8, -8.44, -7.75, -5.45, -.3, EAVE, STONE)
    glazing(m, side(m, "front", -7.27, -8.44, -.12, -2), 0, 7.15, 9, 13.65, 6, (2, 4), 12.35)
    glazing(m, side(m, "front", -7.27, -8.44, -5.15, -2), 0, 2.12, .2, 8.9, 2)
    # Middle tier.
    block(m, -5.15, -14.43, .36, -8.45, 0, TIER_TOP-.02, STONE, top=GRAVEL)
    portal(m, -5.15, .36, -15.43, -14.43, SHOP_TOP, TIER_TOP, .5, False)
    glazing(m, side(m, "front", -4.65, -14.43, -.14, -8), 0, 4.51, 4.75, 8.3, 4, (1, 2), 7.35)
    balustrade(m, (-5, -15.28), (.36, -15.28), TIER_TOP)
    # The shop at garden level.
    block(m, -5.15, -20.32, .36, -14.43, -.3, SHOP_TOP-.02, STONE, top=GRAVEL)
    portal(m, -5.15, .36, -21.4, -20.32, -.02, SHOP_TOP, .5, False)
    glazing(m, side(m, "front", -4.65, -20.32, -.14, -14), 0, 4.51, .08, 4.18, 4, (0, 2, 3),
            lit=SHOP)
    balustrade(m, (-5, -21.2), (.36, -21.2), SHOP_TOP)
    m.light(-2.4, -22, 1.5, 5.2, "ffd9a0")
    # Plant and roof lights on the middle tier.
    block(m, -4.5, -13.3, -2.6, -11.6, TIER_TOP, 9.75, WHITE)
    for x, y in ((-3.6, -10.2), (-1.1, -10.2), (-1.1, -12.4)):
        block(m, x-.45, y-.75, x+.45, y+.75, TIER_TOP, 9.05, glass("8ba3a9"))


def restaurant(m):
    """Limestone louvres, then a glass corner, under one deep eave."""
    # Black granite base. Two tall slots interrupt the wall.
    block(m, .36, -20.3, 7.59, -2.24, -.3, SOFFIT_Z, GRANITE, top=False)
    base = side(m, "front", .36, -20.3, 6.71, 0)
    for s in (1.65, 5.65):
        base.panel(s, .25, .95, 3.35, ROOM if s > 3 else DEEP, .05)
    if m.detail:
        for s in (.45, 2.9, 4.4):
            base.box(s, 0, .55, .22, SOFFIT_Z, GRANITE, .1)
    block(m, .36, -21.39, 6.71, -20.3, SOFFIT_Z, BAND, TRIM, bottom=True)
    # Glass upper floors, with a slot on the south face.
    block(m, .75, -20.3, 10.98, -8.1, BAND, 13.45, PANE, top=False)
    block(m, .36, -8.1, 7.8, -2.24, BAND, EAVE, STONE, top=GRAVEL)
    block(m, .3, -14.4, .75, -8.1, BAND, 13.45, STONE, top=False)
    glazing(m, side(m, "front", 6.8, -20.3, 10.98, 0), 0, 4.18, DECK, 13.45, 3, (1,), 12.1)
    glazing(m, side(m, "right", 0, -20.3, 10.98, -8.1), 0, 12.2, DECK, 13.45, 8, (2, 5), 12.1)
    glazing(m, side(m, "left", .75, -20.3, 9, -14.4), 0, 5.9, DECK, 13.45, 4, (1,), 12.1)
    block(m, .3, -21.45, 11.9, -8.1, 13.45, EAVE, TRIM, top=GRAVEL, bottom=True)
    # Louvres. The far version keeps the average tone of stone and shadow.
    if m.detail:
        block(m, .4, -21.2, 6.66, -21.05, BAND, 13.45, SHADE, top=False)
        n = 27
        screen = m.wall((.36, -21.2), (6.71, -21.2))
        pitch = (13.45-BAND)/n
        for i in range(n):
            z = BAND+pitch*(i+.24)
            a, b, c, d = (screen.pt(s, h, .2) for s, h in
                          ((0, z), (6.35, z), (6.35, z+pitch*.56), (0, z+pitch*.56)))
            m.quad(a, b, c, d, LOUVRE)
            m.quad(d, c, screen.pt(6.35, z+pitch*.56), screen.pt(0, z+pitch*.56), TRIM)
    else:
        block(m, .4, -21.35, 6.66, -21.05, BAND, 13.45, metal("988e80"), top=False)
    for a, b in (((.3, -8.1), (.3, -21.45)), ((.3, -21.45), (11.9, -21.45)),
                 ((11.9, -21.45), (11.9, -8.1)), ((11.9, -8.1), (7.8, -8.1))):
        parapet(m, a, b, EAVE, .3, .5)


def lantern(m):
    """The projecting gallery on two dark piers, with a roof terrace."""
    x0, x1, y0 = 6.71, 13.33, -27.77
    # Side walls continue as the second floor on the south side.
    block(m, x0, y0+1.1, x1, -20.3, SOFFIT_Z, DECK-.12, STONE, top="a18f7b", bottom=True)
    portal(m, x0, x1, y0, y0+1.1, SOFFIT_Z, DECK, .62)
    glazing(m, side(m, "front", x0+.62, y0+1.1, x1-.62, 0), 0, 5.38, SOFFIT_Z+.62, DECK-.62, 6, (1, 4),
            dark=DEEP)
    block(m, 10.98, -20.3, x1, -8.1, SOFFIT_Z, DECK-.12, STONE, top="a18f7b", bottom=True)
    block(m, 6.71, -20.3, 10.98, -8.1, SOFFIT_Z, BAND, SOFFIT, top=False, bottom=True)
    south = side(m, "right", x0, y0, x1, -8.1)
    glazing(m, south, 9.8, 18.4, 5.45, 7.8, 7, (2, 5), dark=DEEP)
    # Low stone curb and frameless glass around the terrace.
    parapet(m, (x0, -21.5), (x0, y0+1.1), DECK-.12, .12, .4)
    parapet(m, (x1, y0+1.1), (x1, -8.1), DECK-.12, .12, .4)
    balustrade(m, (x0+.2, -21.5), (x0+.2, y0+.35), DECK)
    balustrade(m, (x0+.2, y0+.35), (x1-.2, y0+.35), DECK)
    balustrade(m, (x1-.2, y0+.35), (x1-.2, -8.1), DECK)
    # Piers and the transparent entrance below.
    for x in (7.19, 12.84):
        block(m, x-.33, -26.39, x+.33, -25.39, -.3, SOFFIT_Z, GRANITE, top=False)
    block(m, 8.06, -22.88, 11.96, -19.89, 0, SOFFIT_Z, PANE, top=False)
    glazing(m, side(m, "front", 8.06, -22.88, 11.96, 0), 0, 3.9, .06, 3.85, 4, (1, 2), 2.75, lit=SHOP)
    block(m, 7.59, -19.89, x1, 4.6, -.3, SOFFIT_Z, GRANITE, top=False)
    m.light(10, -24.6, 1.8, 6.2, "ffdca9")
    if m.detail:
        for y in (-26, -24.8, -23.6):
            block(m, 7.7, y-.05, 12.3, y+.05, SOFFIT_Z-.04, SOFFIT_Z-.01, WHITE, bottom=True)
    # A pale square shade over the terrace tables.
    m.column(10, -24.1, DECK-.12, .06, 2.75, WHITE, 6)
    m.column(10, -24.1, 11.55, 2.35, .62, "e8e2d7", 4, .05, phase=pi/4)
    m.column(10, -24.1, 11.55, 2.35, .01, "c9c2b7", 4, cap=False, phase=pi/4)
    if m.detail:
        for x, y in ((8.8, -25.2), (11.3, -25), (8.9, -22.9), (11.4, -22.7)):
            m.column(x, y, DECK-.12, .05, .72, MULLION, 5)
            m.column(x, y, DECK+.6, .43, .05, WHITE, 10)


def south_side(m):
    """Stone stair block, projecting bays and the low rear roof."""
    block(m, 7.59, -6.2, 13.33, 4.6, SOFFIT_Z, EAVE, STONE, top=GRAVEL)
    block(m, 7.8, -8.1, 12.7, -6.2, SOFFIT_Z, 13.6, DEEP, top=ROOF)
    block(m, 7.59, 4.6, 10.75, 16.38, -.3, EAVE, STONE, top=GRAVEL)
    block(m, 10.75, 4.6, 13.33, 16.38, -.3, DECK, STONE, top=GRAVEL)
    for y0, y1, rooms in ((-1.34, 3.81, (1,)), (4.65, 9.8, (2,))):
        block(m, 13.33, y0, 14.32, y1, 4.75, 8.7, TRIM, bottom=True)
        glazing(m, side(m, "right", 13.33, y0, 14.32, y1), .3, 4.85, 5.1, 8.35, 4, rooms, 7.45)
    upper = side(m, "right", 10.75, 4.6, 10.75, 16.38)
    glazing(m, upper, 1.2, 9.8, 10.1, 13.2, 6, (3,))
    if m.detail:
        for y in (6.2, 9.2, 12.2):
            block(m, 11.35, y, 12.75, y+2.3, DECK, DECK+.16, glass("8ba3a9"))
    for a, b in (((7.8, -6.2), (13.33, -6.2)), ((13.33, -6.2), (13.33, 4.6)),
                 ((13.33, 4.6), (10.75, 4.6)), ((10.75, 4.6), (10.75, 16.38)),
                 ((10.75, 16.38), (7.74, 16.38))):
        parapet(m, a, b, EAVE, .3, .5)
    parapet(m, (13.33, 4.6), (13.33, 16.38), DECK, .2)
    parapet(m, (13.33, 16.38), (10.75, 16.38), DECK, .2)


def roof_details(m):
    for a, b in (((-15.9, -2.4), (-15.9, -5.45)), ((-15.9, -5.45), (-7.75, -5.45)),
                 ((-7.75, -5.45), (-7.75, -9.12)), ((-7.75, -9.12), (.3, -9.12))):
        parapet(m, a, b, EAVE, .3, .5)
    # Two narrow skylights beside the gallery, each with its safety rail.
    for x0, x1, y0, y1 in ((-5.2, 1, -4.3, -3.1), (7.95, 9.5, -4.4, -1.6)):
        block(m, x0, y0, x1, y1, EAVE, 14.5, glass("708b96"))
        ring = [(x0-.3, y0-.3), (x1+.3, y0-.3), (x1+.3, y1+.2), (x0-.3, y1+.2)]
        for (a, b) in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, 15.15), (*b, 15.15), .035, YELLOW)
            m.wire((*a, EAVE), (*a, 15.15), .035, YELLOW)


def build(m):
    galleries(m)
    north_steps(m)
    restaurant(m)
    lantern(m)
    south_side(m)
    roof_details(m)
