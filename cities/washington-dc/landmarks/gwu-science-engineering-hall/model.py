"""Terracotta screens, louvred glass corners and roof plant of a GW laboratory."""
from art import (rectangle, ashlar, curtain, glass, metal, warm, clear_glass,
                 standing_seam, pavers, turf)

PLACE = dict(
    name="Science and Engineering Hall",
    at=[-77.04947894, 38.90013391],   # the District plan is offset from this point
    angle=0,
    group="civic",
    order=94,
    detail=62,
    replace=[[12.7, -7.4, 3, 3]],     # only DC footprint 3472
    view=[4, -4, 14, 18.1, 57, -47],
    anchor=[14, -8, 41],
)

# Storeys. The double-height base, five laboratory floors, a glazed top floor.
SOFFIT, LAB, FLOOR = 6.9, 8.1, 4.2
TERRACE = LAB+4*FLOOR
CROWN = LAB+5*FLOOR
ROOF, PARAPET, PLANT = 32.9, 33.6, 38.6
BASE = -3.2

clay = ashlar("ecd6ae")
clay_edge = "f0dcb8"
dark = glass("35454c")
pane = glass("55707a")
box_glass = curtain("83a3aa")
high_glass = curtain("7593a0")
spandrel = "9db1b3"
blade = "a4b3b3"
steel = metal("59646a")
stone = "8c8982"
concrete = "aaa69c"
white = "dcded9"
screen = metal("b8bfc1")
sedum = turf("66734a")
room = warm("5f5c4e")

# Outer walls, counterclockwise. The north side steps around the dormitories.
MAIN = [(-13.4, -47.6), (42.5, -47.6), (42.5, 49.6), (17.7, 49.6), (17.7, 36.1),
        (25.7, 36.1), (25.7, 17), (14.1, 16.4), (-7.7, 15.1), (-7.7, 9.4), (-13.4, 9.4)]
WING = [(-42.3, -9.7), (-28, -9.7), (-28, 9.4), (-41.4, 9.4), (-41.4, -1), (-42.3, -1)]


def occupied(*key):
    """The same scattered rooms stay lit at either level of detail."""
    a = 17
    for k in key:
        a = (a*73+k*151+29) % 1009
    return a % 100 < 15


def parapet(m, ring, z, top, paint=white, thick=.5):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, thick, top-z, paint, -thick/2+.04)


def punched(w, a, b, z, floors, bay, key, width=.7, height=2.55):
    """Dark openings between terracotta piers."""
    n = max(1, round((b-a)/bay))
    for f in range(floors):
        for i in range(n):
            s = a+(b-a)*(i+.5)/n
            y = z+f*FLOOR+.95
            d = (b-a)/n*width
            w.panel(s, y, d, height, room if occupied(key, f, i) else dark, .05)
            if w.model.detail:
                w.panel(s, y, .12, height, steel, .1)
                w.panel(s, y+height*.7, d, .1, steel, .1)


def fins(w, a, b):
    """Five floors of closely spaced clay fins over continuous dark glazing."""
    m = w.model
    n = round((b-a)/1.36)
    step = (b-a)/n
    for f in range(5):
        z = LAB+f*FLOOR+.12
        h = FLOOR-1.12
        w.panel((a+b)/2, z, b-a, h, dark, .04)
        w.panel((a+b)/2, z, b-a, .62, spandrel, .075)
        for i in range(n):
            if occupied(3, f, i//2):
                w.panel(a+(i+.5)*step, z+.66, step*.62, h-.7, room, .09)
        for i in range(n+1):
            s = a+i*step
            if m.detail:
                p, q = s-.17, s+.17
                m.quad(w.pt(p, z, .5), w.pt(q, z, .5), w.pt(q, z+h, .5), w.pt(p, z+h, .5), clay_edge)
                m.quad(w.pt(p, z, .04), w.pt(p, z, .5), w.pt(p, z+h, .5), w.pt(p, z+h, .04), clay_edge)
                m.quad(w.pt(q, z, .5), w.pt(q, z, .04), w.pt(q, z+h, .04), w.pt(q, z+h, .5), clay_edge)
            elif i % 2 == 0:
                w.panel(s, z, .62, h, clay_edge, .14)
    for f in range(6):      # floor edges stand in front of the glass
        z = LAB+f*FLOOR-1
        w.box((a+b)/2, z, b-a, .56, 1.12, clay, .28)


def louvred(m, ring, z, floors, sides):
    """A projecting glass bay with pale floor edges and external sun blades."""
    top = z+floors*FLOOR
    m.prism(ring, z, top, box_glass, white, bottom=True)
    walls = m.walls(ring)
    for i in sides:
        w = walls[i]
        c, n = w.length/2, max(1, round(w.length/3.1))
        for f in range(floors+1):
            y = min(top-.5, max(z, z+f*FLOOR-.45))
            w.panel(c, y, w.length, .5 if f in (0, floors) else .9, spandrel, .07)
        if m.detail:
            for f in range(floors):
                for h in (.95, 2.35, 2.85, 3.35):
                    w.panel(c, z+f*FLOOR+h, w.length+.3, .13, blade, .34)
                    a, b = w.pt(-.15, z+f*FLOOR+h+.13, .34), w.pt(w.length+.15, z+f*FLOOR+h+.13, .34)
                    m.quad(a, b, w.pt(w.length, z+f*FLOOR+h+.13, .08), w.pt(0, z+f*FLOOR+h+.13, .08), blade)
            for j in range(n+1):
                w.panel(.08+(w.length-.16)*j/n, z, .13, top-z, steel, .1)
            w.panel(c, top, w.length, 1.05, clear_glass("b7d3d6"), -.12)


def storefront(w, a, b, z, top, bay, key):
    n = max(1, round((b-a)/bay))
    for i in range(n):
        s = a+(b-a)*(i+.5)/n
        lamp = occupied(key, i, 4) or occupied(key, i, 9)
        w.panel(s, z, (b-a)/n-.3, top-z, room if lamp else pane, .06)
        if w.model.detail:
            w.panel(s, z+(top-z)*.55, (b-a)/n-.3, .16, steel, .1)
            w.panel(s, z, .1, top-z, steel, .1)


def entrance(m, w, s, width):
    """Lit vestibule and a plain canopy, with no lettering."""
    w.panel(s, -.4, width, 3.5, warm("b7a47c"), .12)
    w.box(s, 3.15, width+.8, 1.7, .26, steel, .8)
    if m.detail:
        n = round(width/1.1)
        for i in range(n+1):
            w.panel(s-width/2+width*i/n, -.4, .1, 3.5, steel, .17)
    m.light(*w.xy(s, 2), 3, 7, "ffd19a")


def base(m):
    # Recessed street storey beneath the overhang, open at 22nd and H.
    lower = [(-13, -46.2), (31, -46.2), (31, -36.4), (39.7, -36.4), (39.7, 47.6),
             (18.2, 47.6), (18.2, 36), (25.6, 36), (25.6, 16.9), (-7.6, 15), (-7.6, 9.3), (-13, 9.3)]
    m.prism(lower, BASE, SOFFIT, stone, cap=False)
    w = m.walls(lower)
    storefront(w[0], 7, 43, .5, 6.1, 3.6, 1)
    storefront(w[1], .5, 9.3, .1, 6.2, 3, 2)
    storefront(w[2], .5, 8.2, .1, 6.2, 2.6, 3)
    storefront(w[3], 2, 40, .7, 6.1, 3.8, 4)
    storefront(w[3], 52, 83, .7, 6.1, 3.8, 5)
    storefront(w[4], .5, 20.8, .3, 6.2, 3.4, 6)
    entrance(m, w[1], 4.6, 5.2)
    entrance(m, w[3], 80.2, 4.4)
    # Loading and plant doors punctuate the middle of the 22nd Street base.
    for s in (43.5, 48.4):
        w[3].panel(s, -.2, 3.6, 5.2, steel, .06)
        if m.detail:
            for j in range(1, 8):
                w[3].panel(s, -.2+.65*j, 3.6, .14, "879094", .1)
    for i in range(12):
        y = -30.5+6.7*i
        m.box(41.5, y, BASE, .62, .85, SOFFIT-BASE, concrete, top=False, bottom=False)
    for x in (11, 17.3, 23.6, 29.6):
        m.box(x, -47, BASE, .7, .62, SOFFIT-BASE, concrete, top=False, bottom=False)
    # Leaning concrete legs hold the open southeast corner.
    n = 5 if m.detail else 4
    m.beam((36.4, -45.3, BASE), (41.4, -46.3, SOFFIT+.2), .62, concrete, n)
    m.beam((40.9, -39.2, BASE), (41.3, -44.6, SOFFIT+.2), .58, concrete, n)
    with m.drape():
        m.cap([(-13.4, -48.8), (43.2, -48.8), (43.2, 49.6), (39, 49.6), (39, -36), (31, -36), (31, -45.8), (-13.4, -45.8)],
              .09, pavers("c4b49b"))


def main_block(m):
    m.prism(MAIN, SOFFIT, ROOF, clay, "c9cbc5", bottom=True)
    parapet(m, MAIN, ROOF, PARAPET)
    south, east, north, court_w, step, court_e, court_n, court_s, _, link, west = m.walls(MAIN)

    # 22nd Street. s runs from H Street north to Eye Street.
    fins(east, 33.6, 91.4)
    east.panel(48.6, CROWN+.95, 97.8, 2.85, high_glass, .3)
    east.box(48.6, CROWN+.66, 97.5, .5, .3, steel, .15)
    east.box(48.6, CROWN+3.78, 97.5, .5, .3, white, .15)
    if m.detail:
        for i in range(1, 40):
            east.panel(97.2*i/40, CROWN+.95, .13, 2.85, blade, .36)
    # Glazing returns around both ends of the top floor.
    for w, a, b in ((south, 48.8, 56.2), (north, -.3, 5.5)):
        w.panel((a+b)/2, CROWN+.95, b-a, 2.85, high_glass, .3)
        w.box((a+b)/2, CROWN+3.78, b-a, .5, .3, white, .15)

    # Louvred corners, a recessed terrace floor and its dark canopy.
    louvred(m, [(35.4, -49), (43.35, -49), (43.35, -20.3), (42.3, -20.3), (42.3, -47.4), (35.4, -47.4)],
            LAB-.6, 4, (0, 1))
    louvred(m, [(42.3, 45.1), (43.8, 45.1), (43.8, 50.7), (37, 50.7), (37, 49.4), (42.3, 49.4)],
            LAB-.6, 4, (0, 1, 2))
    for w, a, b in ((south, 48.8, 55.95), (east, -.05, 27.3), (east, 92.7, 97.25), (north, -.05, 5.5)):
        w.panel((a+b)/2, TERRACE-.6, b-a, FLOOR+.3, pane, .05)
        w.panel((a+b)/2, TERRACE+2.4, b-a, .14, steel, .1)
    canopy = metal("4a5359")
    m.box(39.65, -48.25, CROWN-.28, 9.1, 2.9, .42, canopy)
    m.box(43.2, -33.3, CROWN-.28, 2, 26.99, .42, canopy)
    m.box(43.2, 48, CROWN-.28, 2.2, 6.5, .42, canopy)
    m.box(39.65, 50.3, CROWN-.28, 5.1, 1.9, .42, canopy)

    # H Street: the atrium bay below a two-storey opening in the clay frame.
    louvred(m, [(9.8, -49), (29, -49), (29, -47.4), (9.8, -47.4)], LAB-.6, 4, (0, 1, 3))
    south.panel(32.8, TERRACE-.6, 19.2, 7.2, high_glass, .05)
    if m.detail:
        for i in range(9):
            south.panel(23.3+19*i/8, TERRACE-.6, .13, 7.2, blade, .1)
        south.panel(32.8, CROWN-.4, 19.2, .3, blade, .12)
    south.box(32.6, 31.8, 20.4, 1.2, 1.76, clay, .6, top=white)
    south.panel(45.8, LAB, .8, 20.6, pane, .05)
    punched(south, 1.2, 8.4, LAB, 4, 3.6, 7, .78)
    for f in range(4):
        south.panel(20.4, LAB+f*FLOOR+.5, .7, 3, dark, .05)
    # Plain clay louvre field where the building carries its seal.
    south.panel(16.2, 25.4, 12.6, 7.1, "a68f69", .06)
    if m.detail:
        for j in range(14):
            south.panel(16.2, 25.6+.5*j, 12.6, .16, "c5aa7e", .16)
    south.panel(4.9, TERRACE+.2, 9.4, 7.2, high_glass, .07)
    south.panel(4.9, CROWN-.1, 9.4, .5, spandrel, .12)

    # Eye Street: a tall glass hall beside the solid clay pier.
    north.panel(16.2, LAB, 17, 23.3, high_glass, .06)
    north.box(16.2, 31.4, 17.4, .9, 2.16, clay, .45, top=white)
    for f in range(6):
        north.panel(16.2, LAB+f*FLOOR-.3, 17, .55, spandrel, .11)
    if m.detail:
        for i in range(8):
            north.panel(7.8+16.8*i/7, LAB, .13, 23.3, steel, .15)

    # Quieter elevations around the dormitory courts.
    punched(west, 20, 56, LAB, 4, 4, 11, .72)
    west.panel(38, TERRACE+.2, 37, 7.2, high_glass, .07)
    west.panel(38, CROWN-.1, 37, .5, spandrel, .12)
    punched(court_e, 1, 18, LAB, 6, 3.6, 12, .8)
    punched(court_n, .7, 11, LAB, 6, 3.6, 13, .8)
    punched(court_s, .8, 21, LAB, 6, 3.6, 14, .8)
    punched(court_w, 1, 12.5, LAB, 6, 3.8, 15)


def west_wing(m):
    # A three-storey laboratory window opens the lower wing to 23rd Street.
    m.prism(WING, 8, TERRACE, clay, "77705f", bottom=True)
    parapet(m, WING, TERRACE, TERRACE+.8)
    hall = [(-40.9, -9.1), (-14, -9.1), (-14, 9.2), (-40.9, 9.2)]
    m.prism(hall, BASE, 8, stone, cap=False)
    h = m.walls(hall)
    storefront(h[3], .6, 17.7, .3, 7.3, 3.4, 21)
    storefront(h[0], .6, 13, .3, 7.3, 3.1, 22)
    entrance(m, h[0], 15.6, 3.6)
    louvred(m, [(-43.1, -11), (-37.3, -11), (-37.3, -9.6), (-42.2, -9.6), (-42.2, -1), (-43.1, -1)],
            LAB+.2, 4, (0, 1, 5))
    walls = m.walls(WING)
    punched(walls[0], 5.2, 14, LAB, 4, 2.9, 23, .74)
    for f in range(4):
        walls[3].panel(8.6, LAB+f*FLOOR+.6, .75, 3, dark, .05)
    # Glazed connector and its ridged skylight, one storey above the wing.
    link = [(-28, -9.8), (-13.4, -9.8), (-13.4, 9.4), (-28, 9.4)]
    m.prism(link, 8, CROWN, box_glass, "7c8a8c", bottom=True)
    parapet(m, link, CROWN, CROWN+.8)
    for w in (m.walls(link)[0], m.walls(link)[2]):
        for f in range(6):
            w.panel(7.3, LAB+f*FLOOR-.1, 14.6, .8, spandrel, .08)
    light = rectangle(-19.4, -.2, 10.2, 17.4)
    m.prism(light, CROWN, CROWN+.95, white, glass("7197a3"))
    if m.detail:
        for i in range(7):
            m.box(-19.4, -8.6+2.8*i, CROWN+.95, 10.2, .3, .25, white, bottom=False)
        for i in range(1, 5):
            m.box(-24.5+2.04*i, -.2, CROWN+.95, .12, 17.4, .14, white, bottom=False)


def roof(m):
    # Planted margins remain visible around the plant enclosure.
    for x, y, w, d in ((39.4, -.5, 4, 72), (18, -44, 45, 4.6), (30.2, 43.2, 21.5, 11), (8.6, 12, 29, 4)):
        m.box(x, y, ROOF, w, d, .16, sedum, bottom=False)
    # Two white shells face a deep exhaust court.
    for x, w in ((1.4, 18.8), (27.3, 17.4)):
        m.box(x, -22, ROOF, w, 37, PLANT-ROOF, screen, top=white, bottom=False)
    m.box(14.7, -40.1, ROOF, 7.8, .8, PLANT-ROOF, screen, top=white, bottom=False)
    m.box(14.7, -21.8, ROOF, 7.8, 35.8, 2.2, "687176", bottom=False)
    n = 10 if m.detail else 6
    for x in (12.5, 16.9):
        for i in range(10):
            y = -38+3.05*i+(i//4)*1.6
            m.column(x, y, ROOF+2.2, .82, 4.9, metal("d9dcda"), n, .68, cap="4b5356")
    for y in (-27.1, -13.1, -5.2):
        for x in (9.8, 19.6):
            m.box(x, y, PLANT-.02, 3, 2.7, .24, "a4abad", bottom=False)
    # The lower north range follows the building's elbow.
    cap = standing_seam("d6d9d5")
    ell = [(-8, -3.5), (36, -3.5), (36, 24.6), (28, 24.6), (28, 8.6), (-2, 8.6), (-2, 5), (-8, 5)]
    m.prism(ell, ROOF, PLANT-.5, screen, cap)
    well = rectangle(32, 30.5, 8, 11.8)
    m.prism(well, ROOF, PLANT-2, screen, "3f474a")
    parapet(m, well, PLANT-2, PLANT-.5, screen, .3)
    for x, y in ((30.2, 34), (30.2, 31.4), (33.8, 34), (33.8, 27.4), (30.4, 27.2)):
        m.column(x, y, PLANT-2, .7, 1.7, metal("c8cdcc"), n, cap="566064")
    if m.detail:
        m.box(1.2, 6, PLANT-.5, 3.8, 4.4, .3, "4a5255", bottom=False)
        for i in range(19):
            m.box(-5+2*i, .8, PLANT-.5, 1.6, .55, .12, "a99378", bottom=False)
        for i in range(10):
            m.box(32.6, 3+2*i, PLANT-.5, .55, 1.6, .12, "a99378", bottom=False)
        for ring in ([(-8, -40.5), (36, -40.5), (36, 24.6)],):
            for a, b in zip(ring, ring[1:]):
                w = m.wall(a, b)
                for j in range(1, 7):
                    w.panel(w.length/2, ROOF+.75*j, w.length, .16, "a7afb2", .08)


def build(m):
    base(m)
    main_block(m)
    west_wing(m)
    roof(m)
