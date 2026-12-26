"""The Leslie Hotel, 1244 Ocean Drive, Miami Beach. Street front on -Y."""
from art import glass, metal, rectangle, warm, water

PLACE = dict(name="The Leslie Hotel", at=[-80.13032, 25.783555], angle=82,
             group="attraction", view=[0, -7, 7, 19.98, 57, -52], detail=50,
             replace=[[(-5.9, -19.1), (7.2, -19.1), (7.2, 19.15), (-6.35, 19.15),
                       (-6.35, 10.3), (-5.05, 10.3), (-5.05, -9), (-5.9, -9)]],
             lot=dict(ground=[-7.45, -22.9, 8.7, 19.9], surface="plaza"))

WHITE, SHADE, TRIM = "f3f0e6", "dcd9cf", "fbfaf5"
YELLOW, GOLD, PALE = "f9d239", "e8b826", "f6dc72"
CLOTH, HEM = "f3da84", "e3c25c"
DECK, STONE, ROOF = "c8c2b5", "85847f", "bfbdb6"
TERRAZZO, BASE = "c79c80", "b98a72"
STEEL, UNIT = metal("b9bec1"), "c4c8c8"
GLASS, SHOP = glass("3d505c"), glass("4b626c")
LIT = warm("c9a877")
POOL = water("49b9cb")

FRONT, REAR, MID = -19.1, 19.15, .65        # MID is the facade's centre line
OUTER = PLACE["replace"][0]
INNER = [(-5.65, -18.85), (6.95, -18.85), (6.95, 18.9), (-6.1, 18.9),
         (-6.1, 10.55), (-4.8, 10.55), (-4.8, -9.25), (-5.65, -9.25)]
COPING = 13.25


def slab(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


def well(m, ring, z, top, tint):
    """Inward faces of an open recess."""
    back = ring[::-1]
    m.sides(back, z, back, top, tint)


def pane(m, face, s, z, w, h, lit, out=.05):
    """A white casement with one mullion and two bars."""
    if m.detail:
        face.panel(s, z-.09, w+.2, h+.18, TRIM, out)
    face.panel(s, z, w, h, LIT if lit else GLASS, out+.04)
    if m.detail:
        face.panel(s, z, .06, h, TRIM, out+.07)
        for t in (1/3, 2/3):
            face.panel(s, z+h*t-.02, w, .04, TRIM, out+.07)


def shell(m):
    # The lobby front stands back below the upper floors.
    low = [(-5.9, -17.1), (7.2, -17.1)] + OUTER[2:]
    m.sides(low, 0, low, 4.4, WHITE)
    m.sides(OUTER, 4.4, OUTER, COPING, WHITE)
    m.cap(OUTER, COPING, TRIM, holes=[INNER])
    well(m, INNER, 12.35, COPING, SHADE)


def bay(m):
    """The canted window stack between fluted yellow pilasters."""
    front = m.wall((-5.9, FRONT), (7.2, FRONT))
    s = MID+5.9
    # Parapet, stepping up toward the middle. Tops follow the survey.
    slab(m, -5.9, -19.1, -5.35, -18.82, COPING, 13.5, WHITE, TRIM, False)
    slab(m, 6.65, -19.1, 7.2, -18.82, COPING, 13.5, WHITE, TRIM, False)
    slab(m, -5.35, -19.1, 6.65, -18.82, COPING, 14.15, WHITE, TRIM, False)
    slab(m, -1.85, -19.3, 3.15, -18.76, 5.9, 14.45, YELLOW, bottom=False)
    slab(m, MID-1.3, -19.36, MID+1.3, -18.7, 5.9, 14.85, PALE, bottom=False)
    # North and south returns of the taller street front.
    slab(m, -5.9, -18.82, -5.65, -17, COPING, 13.5, WHITE, TRIM, False)
    slab(m, 6.95, -18.82, 7.2, -17, COPING, 13.5, WHITE, TRIM, False)
    if m.detail:
        for side in (-1, 1):
            for i in range(5):
                front.box(s+side*(1.45+i*.235), 5.9, .12, .1, 8.55, PALE if i % 2 else GOLD, .23)
    plan = lambda w, n, d: [(MID-w, FRONT-.24), (MID-n, FRONT-d), (MID+n, FRONT-d), (MID+w, FRONT-.24)]
    ring = plan(1.18, .66, .62)
    m.prism(ring, 5.9, 10.47, PALE)
    for k, z in enumerate((5.98, 8.98)):
        for j, (a, b) in enumerate(zip(ring, ring[1:])):
            f = m.wall(a, b)
            pane(m, f, f.length/2, z, f.length-.16, 1.4, k == 1, .015)
        m.prism(plan(1.75, 1.05, 1.02), z+1.47, z+1.77, YELLOW, bottom=True)


def wings(m):
    front = m.wall((-5.9, FRONT), (7.2, FRONT))
    for i, (x, corner, inner) in enumerate(((-3.87, -6.6, -2.05), (5.17, 7.9, 3.35))):
        for u in ((-.08, .08) if m.detail else (0,)):
            front.box(x+5.9+u*1.5, 5.9, .12 if m.detail else .36, .12, 8.25, YELLOW, .05)
        for k, z in enumerate((5.95, 8.95)):
            for j, u in enumerate((-1.02, 1.02)):
                pane(m, front, x+u+5.9, z, 1.05, 1.42, (i, k, j) in ((0, 1, 0), (1, 0, 1)))
            # The thin sunshades turn the corner and stop at the first room.
            a, b = sorted((corner, inner))
            slab(m, a, -19.95, b, FRONT, z+1.5, z+1.8, YELLOW)
            a, b = (-6.6, -5.9) if i == 0 else (7.2, 7.9)
            slab(m, a, FRONT, b, -15.4, z+1.5, z+1.8, YELLOW)


def street(m):
    """Main canopy, blank sign band, open porch and raised terrace."""
    slab(m, -7.35, -20.2, 8.6, -17.1, 4.3, 4.65, YELLOW)
    slab(m, -7.35, -17.1, -5.9, -9.3, 4.3, 4.65, YELLOW)
    slab(m, 7.2, -17.1, 8.6, -10.9, 4.3, 4.65, YELLOW)
    slab(m, -5.2, -19.75, 6.5, FRONT, 4.65, 5.9, YELLOW, PALE, False)
    if m.detail:
        for z in (4.74, 5.66):
            slab(m, -5.27, -19.82, 6.57, FRONT, z, z+.14, GOLD)
    for a, b in ((-5.9, -4.2), (5.5, 7.2)):
        slab(m, a, FRONT, b, -17.1, 0, 4.3, WHITE, False, False)
        c = (a+b)/2
        slab(m, c-.45, FRONT-.1, c+.45, FRONT, .42, 4.3, YELLOW, False, False)
        if m.detail:
            for i in range(-1, 2):
                slab(m, c+i*.26-.05, FRONT-.17, c+i*.26+.05, FRONT-.1, .42, 4.3, GOLD, False, False)
    lobby = m.wall((-4.2, -17.1), (5.5, -17.1))
    for i, (s, w) in enumerate(((1.55, 2.5), (4.85, 2.9), (8.15, 2.5))):
        lobby.panel(s, .5, w, 3.1, LIT if i == 1 else SHOP, .06)
        if m.detail:
            for t in (-.5, -.25, 0, .25, .5):
                lobby.panel(s+t*w, .46, .08, 3.2, TRIM, .1)
            for z in (.46, 2.75, 3.56):
                lobby.panel(s, z, w+.08, .09, TRIM, .1)
    # Terrace platform with a stair notch on the street side.
    a, b = MID-1.4, MID+1.4
    m.prism([(-5.9, -22.6), (a, -22.6), (a, -21.9), (b, -21.9), (b, -22.6), (7.2, -22.6),
             (7.2, -17.1), (-5.9, -17.1)], 0, .42, BASE, TERRAZZO)
    slab(m, a, -22.3, b, -21.9, 0, .21, TERRAZZO, bottom=False)
    for x0, x1 in ((-5.9, a), (b, 7.2)):
        slab(m, x0, -22.6, x1, -22.38, .42, .58, PALE, bottom=False)
        slab(m, x0, -22.62, x1, -22.36, 1.2, 1.34, YELLOW)
        n = 9 if m.detail else 3
        for i in range(n):
            x = x0+.12+(x1-x0-.24)*i/(n-1)
            slab(m, x-.09, -22.57, x+.09, -22.41, .58, 1.2, PALE, False, False)
    # Fabric drops from the canopy to a row of square parasols.
    p = [(-5.9, -20.21, 4.3), (7.1, -20.21, 4.3), (7.1, -20.95, 3.45), (-5.9, -20.95, 3.45)]
    m.quad(p[3], p[2], p[1], p[0], CLOTH)
    m.quad(*p, HEM)
    for x in (-4.6, -2.45, 3.75, 5.9):
        ring = rectangle(x, -21.6, 1.95, 1.4)
        m.prism(ring, 2.45, 2.85, CLOTH, cap=False, roof=rectangle(x, -21.6, .06, .06))
        m.prism(ring, 2.27, 2.45, HEM, cap=False, bottom=True)
        if m.detail:
            m.column(x, -21.6, .42, .035, 1.9, STEEL, 5, cap=False)
            m.column(x, -21.6, 1.12, .4, .06, TRIM, 8)
            for u in (-.62, .62):
                slab(m, x+u-.2, -21.8, x+u+.2, -21.4, .42, .87, STONE, bottom=False)


def rooms(m):
    """Punched windows on the two long walls and the lane."""
    south, south_front, south_rear = (m.wall((-5.05, 10.3), (-5.05, -9)),
                                      m.wall((-5.9, -9), (-5.9, FRONT)),
                                      m.wall((-6.35, REAR), (-6.35, 10.3)))
    north, lane = m.wall((7.2, FRONT), (7.2, REAR)), m.wall((7.2, REAR), (-6.35, REAR))
    runs = ((south, (1.7, 4.9, 8.1, 11.3, 14.5, 17.6)), (south_front, (1.7, 4.9, 8.5)),
            (south_rear, (2.2, 6.4)), (north, (1.7, 5.2, 8.7, 12.2, 15.7, 19.2, 22.7, 26.2, 29.7, 33.2, 36.4)))
    for r, (face, places) in enumerate(runs):
        for f, z in enumerate((1.35, 5.95, 8.95)):
            for i, s in enumerate(places):
                pane(m, face, s, z, 1.15, 1.42, (r*5+f*7+i*3+f*i) % 11 == 2)
                if m.detail:
                    face.box(s, z-.2, 1.45, .16, .1, SHADE, .06)
    for f, z in enumerate((2.15, 5.15, 8.25)):
        for i, s in enumerate((2, 5.2, 8.4, 11.6)):
            pane(m, lane, s, z, 1.1, 1.3, (f, i) in ((1, 2), (2, 0)))
            if m.detail:
                lane.box(s, z+1.42, 1.6, .4, .12, SHADE, .18)


def terrace(m):
    """Pool deck between the street terrace and the plant roof."""
    court = [(3.3, -10.9), (6.95, -10.9), (6.95, -5.2), (3.3, -5.2)]
    pool = [(-2.6, -2.4), (1.7, -2.4), (1.7, 8.2), (-2.6, 8.2)]
    m.cap([(-5.65, -18.85), (6.95, -18.85), (6.95, -11.3), (-5.65, -11.3)], 12.35, DECK)
    m.cap([(-5.65, -11.3), (6.95, -11.3), (6.95, 9.9), (-4.8, 9.9), (-4.8, -9.25), (-5.65, -9.25)],
          13.05, DECK, holes=[court, pool])
    m.quad((-5.65, -11.3, 12.35), (6.95, -11.3, 12.35), (6.95, -11.3, 13.05), (-5.65, -11.3, 13.05), SHADE)
    m.quad((6.95, 9.9, 12.4), (-4.8, 9.9, 12.4), (-4.8, 9.9, 13.05), (6.95, 9.9, 13.05), SHADE)
    m.cap([(-4.8, 9.9), (6.95, 9.9), (6.95, 18.9), (-6.1, 18.9), (-6.1, 10.55), (-4.8, 10.55)], 12.4, ROOF)
    well(m, pool, 12.8, 13.05, "a7c9cc")
    m.cap(pool, 12.93, POOL)
    slab(m, -2.6, -2.4, 1.7, -1.5, 12.8, 13, TRIM, bottom=False)
    # Open stair court on the north side.
    well(m, court, 8.35, 13.05, SHADE)
    m.cap(court, 8.35, STONE)
    n = 8 if m.detail else 3
    for i in range(n):
        d, z = 3.6/n, 8.35+4.2*(i+1)/n
        slab(m, 3.3, -7.3-(i+1)*d, 4.75, -7.3-i*d, 8.35, z, SHADE, STONE, False)
    # Small raised tub and the stone planters beside it.
    slab(m, -4.75, -13.45, -2.4, -11.4, 12.35, 13, STONE, bottom=False)
    slab(m, -4.5, -13.25, -2.65, -11.6, 13, 13.02, POOL, bottom=False)
    slab(m, -3.55, -11.4, -2.35, -6.2, 13.05, 14, STONE, bottom=False)
    slab(m, -2.1, -11.2, -.3, -9.3, 13.05, 13.65, STONE, bottom=False)
    for x, y, z, r, h in ((-1.55, -10.45, 14.75, .85, 1.35), (-.85, -10.05, 14.4, .75, 1.05)):
        m.ellipsoid(x, y, z, r, r, h, "557b45", 7 if m.detail else 5, 4 if m.detail else 3)
    # The L-shaped pool awning.
    awning = [(-4.85, 9.8), (3.3, 9.8), (3.3, -4.9), (7.02, -4.9), (7.02, 12.9), (-4.85, 12.9)]
    m.prism(awning, 15.78, 16.05, HEM, CLOTH, bottom=True)
    slab(m, -4.7, 12.6, 6.9, 12.8, 12.4, 15.78, WHITE, False, False)
    for x, y in ((3.45, -4.7), (3.45, 0), (3.45, 4.8), (3.45, 9.65), (-.6, 9.95), (-4.7, 9.95)):
        slab(m, x-.07, y-.07, x+.07, y+.07, 13.05, 15.78, TRIM, False, False)
    if m.detail:
        for i in range(12):
            slab(m, 3.32, -4.4+i*1.18, 7, -4.34+i*1.18, 16.05, 16.09, HEM, bottom=False)
        for y in (-3.3, -.7, 1.9, 4.5, 7.1):
            slab(m, 4.3, y, 6.3, y+.75, 13.05, 13.45, TRIM, bottom=False)
        for y in (-17.6, -15.9, -14.2):
            slab(m, 3.6, y, 5.5, y+.65, 12.35, 12.72, TRIM, bottom=False)
            slab(m, .2, y, 2.1, y+.65, 12.35, 12.72, TRIM, bottom=False)
    # Guardrail along the south edge.
    rail = [(-4.93, 9.6, 14.12), (-4.93, -9.12, 14.12), (-5.78, -9.12, 14.12), (-5.78, -13.6, 14.12)]
    for a, b in zip(rail, rail[1:]):
        m.beam(a, b, .045, STEEL, 4)
    if m.detail:
        for z in (.33, .62):
            for a, b in zip(rail, rail[1:]):
                m.wire((*a[:2], COPING+z), (*b[:2], COPING+z), .015, STEEL)
        for i in range(11):
            m.beam((-4.93, 9.6-i*1.872, COPING), (-4.93, 9.6-i*1.872, 14.12), .035, STEEL, 4)
    for y in ((-9.12, -10.6, -12.1, -13.6) if m.detail else (-13.6,)):
        m.beam((-5.78, y, COPING), (-5.78, y, 14.12), .035, STEEL, 4)
    # Flag on the centre line. The pole height is estimated.
    m.column(MID, -18.45, 12.35, .06, 5.2, TRIM, 6, .035)
    m.column(MID, -18.45, 17.55, .1, .14, GOLD, 6)
    def flag(y0, y1, z0, z1, tint, out=0):
        for d, turn in ((.02+out, 1), (-.02-out, -1)):
            q = [(MID+d, -18.4+y0, z0), (MID+d, -18.4+y1, z0), (MID+d, -18.4+y1, z1), (MID+d, -18.4+y0, z1)]
            m.quad(*q[::turn], tint)
    if m.detail:
        for i in range(7):
            flag(0, 1.5, 16.5+i*.13, 16.63+i*.13, "f4f1ea" if i % 2 else "b8323c")
    else:
        flag(0, 1.5, 16.5, 17.41, "cf7f82")
    flag(0, .62, 16.89, 17.41, "2f4274", .015)


def plant(m):
    """Stair head, screens and condensers above the lane."""
    slab(m, .1, 15.3, 2.25, 17.65, 12.4, 16.12, WHITE, ROOF, False)
    slab(m, -.45, 17.65, 2.4, 18.9, 12.4, 14.83, WHITE, ROOF, False)
    slab(m, 2.7, 17.5, 6.6, 18.85, 13.7, 15.5, UNIT)
    slab(m, 5.75, 14.6, 6.7, 17.4, 14, 15.45, UNIT)
    if m.detail:
        for x, y in ((2.85, 17.65), (6.45, 17.65), (2.85, 18.7), (6.45, 18.7), (5.85, 14.75), (6.6, 14.75)):
            slab(m, x-.06, y-.06, x+.06, y+.06, 12.4, 14, STEEL, False, False)
        for i in range(4):
            m.column(3.25+i*.95, 18.17, 15.5, .34, .05, "555c5e", 8)
        for i in range(2):
            m.column(6.22, 15.35+i*1.3, 15.45, .34, .05, "555c5e", 8)
    for i in range(4):
        for x in (-5.5, -4.45):
            y = 13.6+i*1.32
            slab(m, x-.4, y-.42, x+.4, y+.42, 12.4, 13.15, UNIT, bottom=False)
            if m.detail:
                m.column(x, y, 13.15, .29, .04, "555c5e", 8)


def build(m):
    shell(m)
    bay(m)
    wings(m)
    street(m)
    rooms(m)
    terrace(m)
    plant(m)
    for x in (-3.4, MID, 4.7):
        m.light(x, -18.1, 3.9, 4.6, "ffcf8a")
    m.light(-.45, 3, 13.4, 6, "7fdde6")
    m.light(5.1, 2, 15.3, 4.5, "ffd79a")
