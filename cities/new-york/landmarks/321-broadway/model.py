"""321-323 Broadway, a six storey loft in a recent two-tone panel front.

Local X runs from the rear yard to Broadway. Local Y runs north along the
sidewalk. Heights share the city survey's datum, about 0.6 m below the curb.
"""
from art import brick, glass, metal, warm

PLACE = dict(name="321 Broadway", at=[-74.0051124, 40.7160531], angle=-32,
             group="building", view=[2, 0, 14, 19.2, 55, -87], detail=60,
             anchor=[0, 0, 33], replace=[[0, 0, 8, 8]])

PLAN = [(-14.39, -7.91), (14.44, -7.44), (14.64, 7.47), (-14.22, 7.84)]
INNER = [(-13.95, -7.46), (13.99, -7), (14.18, 7.03), (-13.78, 7.39)]
PENTHOUSE = [(-11.4, -.6), (-9.2, -.6), (-9.2, -1.4), (-7, -1.4), (-7, -2.4),
             (-5.1, -2.4), (-5.1, -1.7), (5.6, -1.9), (5.6, -.8), (12.2, -.9),
             (12.3, 7.2), (-11.3, 7.5)]
DECK, PARAPET, ATTIC, SUMMIT = 24, 25.1, 27.3, 31.8

PALE = "c5c8ca"
CHARCOAL = "54555c"
SIDE = "b8b8b4"
REAR = brick("a08d7e")
ROOF = "c6c4bd"
COPING = "a9aba9"
FRAME = metal("23262b")
STEEL = "949b9e"
VENT = metal("4c5359")
AWNING = "a8609f"
PANE = glass("47637a")
ROOM = warm("66737e")

# Broadway bays, south to north: (centre, width) as fractions of 14.91 m.
BAYS = [(1.46, .74), (3.52, 1.88), (6.14, 1.88), (8.77, 1.88), (11.39, 1.88), (13.45, .74)]
PIERS = [(2.205, .75), (4.83, .75), (7.455, .76), (10.08, .75), (12.705, .75)]
# Base, sill, window head and top of each upper storey.
FLOORS = [(4.8, 6, 8.45, 9.4), (9.4, 10.5, 12.25, 13.15), (13.15, 14.25, 16, 16.9),
          (16.9, 18, 19.75, 20.65), (20.65, 21.65, 23.5, 25.1)]
LIT = {(0, 1), (0, 4), (1, 3), (2, 0), (2, 1), (3, 4), (4, 1), (4, 2)}


def front(m, w):
    """Charcoal bays between pale piers, with offset squares in the bands."""
    for f, (low, sill, head, top) in enumerate(FLOORS):
        last = f == 4
        crown = 24.35 if last else head
        # Dark fields hold each window and its spandrel. End fields reach the party walls.
        for b, (s, width) in enumerate(BAYS):
            a, z = s-width/2, s+width/2
            if b == 0:
                a = .1
            if b == 5:
                z = w.length-.1
            w.panel((a+z)/2, low+.08, z-a, crown-low-.08, CHARCOAL, .05)
            w.panel(s, sill, width, head-sill, FRAME, .09)
            w.panel(s, sill+.09, width-.16, head-sill-.18,
                    ROOM if (f, b) in LIT else PANE, .13)
            if m.detail:
                bar = head-.52 if f else head-.72
                w.panel(s, bar, width-.16, .07, FRAME, .16)
                # Joint between the paired spandrel panels.
                if width > 1:
                    w.panel(s, low+.08, .045, sill-low-.08, "3c3d43", .08)
                    if last:
                        w.panel(s, head, .045, crown-head, "3c3d43", .08)
        if not last:
            for s, width in PIERS:
                w.panel(s, head+.06, width, top-head-.12, CHARCOAL, .05)
        w.box(w.length/2, low-.05, w.length, .16, .12, PALE, .06)
        if m.detail and not last:
            for s, _ in BAYS[1:5]:
                w.panel(s, head+.06, .04, top-head-.12, "a2a5a8", .03)
    # A stepped top moulding is the only cornice.
    w.box(w.length/2, 24.5, w.length, .2, .16, PALE, .08)
    w.box(w.length/2, 24.93, w.length, .34, .2, COPING, .1)


def shop(m, w):
    """Glazed storefronts beneath a blank fabric awning."""
    w.panel(w.length/2, .55, w.length-1.7, 3.2, FRAME, .05)
    for s, width, on in ((2.45, 2.7, 0), (5.35, 2.5, 1), (7.75, 1.7, 0),
                         (10.05, 2.3, 1), (12.7, 2.1, 0)):
        w.panel(s, .95, width, 2.5, ROOM if on else PANE, .1)
        if m.detail:
            w.panel(s, 2.95, width, .08, FRAME, .14)
    if m.detail:
        w.panel(7.75, .95, .08, 2, FRAME, .14)
        w.panel(12.7, .95, .08, 2, FRAME, .14)
    # Flat fascia with a sloping skirt.
    n = w.length
    w.box(n/2, 4, n-.1, .3, .78, AWNING, .15)
    a, b = 1.15, n-.2
    p, q = w.pt(a, 4.35, .3), w.pt(b, 4.35, .3)
    r, s = w.pt(b, 3.62, 1.25), w.pt(a, 3.62, 1.25)
    u, v = w.pt(b, 3.35, 1.25), w.pt(a, 3.35, 1.25)
    m.quad(s, r, q, p, AWNING)
    m.quad(v, u, r, s, AWNING)
    # Closed underside and cheeks, so no two faces share a plane.
    c, d = w.pt(a, 3.35, .06), w.pt(b, 3.35, .06)
    m.quad(c, d, u, v, "6f3c6a")
    m.quad(c, v, s, p, AWNING)
    m.quad(d, q, r, u, AWNING)
    if m.detail:
        m.light(*w.pt(5.35, 2.8, 1.5), 5)


def rear(m, w):
    for f, (_, sill, head, _) in enumerate(FLOORS):
        for b in range(5):
            s = 1.75+b*(w.length-3.5)/4
            on = (f*7+b*3) % 11 == 2
            w.panel(s, sill, 1.35, head-sill, ROOM if on else PANE, .06)
            if m.detail:
                w.panel(s, sill-.16, 1.6, .16, SIDE, .1)
                w.panel(s, (sill+head)/2-.04, 1.35, .08, FRAME, .1)


def unit(m, x, y, w, d, top, fans=0):
    """Rooftop air handler raised on a dark steel dunnage frame."""
    m.box(x, y, DECK, w-.3, d-.3, .35, VENT, top=False, bottom=False)
    m.box(x, y, DECK+.35, w, d, top-DECK-.35, STEEL)
    if m.detail:
        for i in range(fans):
            m.column(x-w/2+(i+.5)*w/fans, y, top, min(d, w/fans)*.34, .1, VENT, 10)


def roof(m):
    m.cap(INNER, DECK, ROOF)
    m.prism(INNER[::-1], DECK, PARAPET, SIDE, cap=False)
    m.cap(PLAN, PARAPET, COPING, holes=[INNER[::-1]])

    m.prism(PENTHOUSE, DECK, ATTIC, SIDE, cap=ROOF)
    face = m.wall((12.2, -.9), (12.3, 7.2))
    for i in range(3):
        face.panel(1.6+2.45*i, 25.25, 1.5, 1.35, PANE, .05)
    # Stair and lift bulkhead, with a lower shoulder toward the north wall.
    m.box(.65, -.95, DECK, 4.9, 3.8, SUMMIT-DECK, SIDE, top=ROOF, bottom=False)
    m.box(1.3, 6.2, ATTIC, 4.7, 1.7, 1.65, SIDE, top=ROOF, bottom=False)
    if m.detail:
        bulk = m.wall((3.1, -2.85), (3.1, .95))
        bulk.panel(2.7, ATTIC+.05, .95, 2.05, VENT, .04)
        for w in m.walls([(-1.8, -2.85), (3.1, -2.85), (3.1, .95), (-1.8, .95)]):
            w.panel(w.length/2, SUMMIT-.2, w.length, .2, COPING, .05)

    # Low U-shaped ducts on the penthouse.
    for x, y, w, d in ((-4.9, 3.1, 7, .65), (-4.9, 5.4, 7, .65), (-8.05, 4.25, .65, 1.65),
                       (6.4, 4.7, 5.4, .8), (4.3, 2.9, .8, 2.8)):
        m.box(x, y, ATTIC, w, d, .55, STEEL, bottom=False)

    # Mechanical courts either side of the open centre bay.
    unit(m, -8.95, -5.75, 3.2, 1.6, 25.05, 3)
    unit(m, 8.6, -5.7, 6, 1.65, 25.2, 4)
    # Three surveyed cooling units.
    for x, y in ((4.5, -5.35), (-4.1, -6.67), (-4.1, -4.6)):
        unit(m, x, y, 1.3, 1.75, 25.4, 1)
    if m.detail:
        m.box(-6.3, -5.7, DECK+.35, 2, .5, .5, STEEL)
        for x in (-10.4, -7.5):
            m.box(x, -3.9, DECK, .4, .4, .7, STEEL, bottom=False)
        for x, y in ((-10.5, 1.2), (9.6, 1.2), (10.8, 6)):
            m.column(x, y, ATTIC, .16, .75, VENT, 8)


def build(m):
    walls = m.walls(PLAN)
    for w, paint in zip(walls, (SIDE, PALE, SIDE, REAR)):
        m.quad(w.pt(0, -.6), w.pt(w.length, -.6), w.pt(w.length, PARAPET),
               w.pt(0, PARAPET), paint)
    shop(m, walls[1])
    front(m, walls[1])
    rear(m, walls[3])
    roof(m)
