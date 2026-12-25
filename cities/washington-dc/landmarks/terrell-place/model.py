"""Terrell Place: the terracotta Hecht's store, a Victorian row and a modern tower."""
from math import sin, pi
from art import (ashlar, brick, curtain, glass, metal, pavers,
                 rectangle, standing_seam, warm, washed, window)
from architecture import mechanical

PLACE = dict(
    name="Terrell Place",
    at=[-77.0213072, 38.8969592],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-6, 2, 17, 18.05, 52, 137],
)

terracotta = ashlar("ece7dc")
ivory = "f3eee3"
shade = "d5cec0"
bronze = metal("8a5a3c")
dark_bronze = "5f4233"
pane = glass("3d5a68")
room = window("4c6470")
shop = glass("567672")
shop_lit = warm("8a8b75")
precast = "ddd7ca"
steel = metal("77827f")
silver = metal("c3c9c8")
gravel = "cfc5ae"
sedum = "718253"

# Vertical module: the District's median roof height over the nine published
# storeys of the wing. The eight-storey store and row fronts count in the same unit.
ROOF = 37.32
F = ROOF/9
TERRACE = 8*F-1.2
# Plan module: the surveyed 7th Street frontage has seven bays. Setbacks and
# roof rooms are illustrative fractions of it, placed between survey corners.
BAY = 38.7/7
WEST = -40.9+1.5*BAY    # setback above the row fronts
INNER = -40.2+1.5*BAY   # setback above the store
NORTH = 29.1-2*BAY
SLOT = 28.6-1.25*BAY
PENT = 1.3*F


def occupied(i, j, seed=0):
    """A sparse, repeatable set of rooms, identical at both detail levels."""
    return (i*7 + j*11 + i*j*3 + seed) % 9 in (0, 4)


def slab(w, s, z, width, h, out, tint):
    """Front, underside, top and ends of a projecting band. No hidden back."""
    m = w.model
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), tint)
    m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h), w.pt(a, z+h), tint)
    if m.detail:
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, out), w.pt(a, z, out), tint)
    m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, z+h, out), w.pt(a, z+h), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, z+h), w.pt(b, z+h, out), tint)


def store_front(w, bays, seed, door):
    """Seven visible storeys: shops, broad windows, then five paired rows."""
    m = w.model
    c, length = w.length/2, w.length
    rows = [((2.65+j)*F, h) for j, h in enumerate((2.65, 2.6, 2.55, 2.45, 1.85))]
    for i, (a, b) in enumerate(bays):
        s, width = (a+b)/2, b-a
        narrow = width < 4
        opening = width-1.35
        # Granite base, transom and bronze shop frame.
        w.panel(s, .55, opening, 4.75, shop_lit if i % 3 == 1 or i == door else shop, .06)
        w.panel(s, 6.95, opening-.25, 2.0, pane, .06)
        if m.detail:
            w.panel(s, 4.05, opening, .17, bronze, .1)
            w.panel(s, 8.4, opening-.25, .1, bronze, .1)
            for t in ([0] if narrow else [-.25, .25]):
                w.panel(s+t*opening, .55, .12, 4.75, bronze, .1)
                w.panel(s+t*opening, 6.95, .12, 2.0, bronze, .1)
            w.panel(s, 9.05, opening+.1, .16, shade, .12)
            w.panel(s, 9.42, opening+.1, .4, shade, .1)
        # Projecting cast-iron balcony with a pointed lattice and pendants.
        slab(w, s, 5.3, width-.75, 1.4, .7, bronze)
        if m.detail:
            n = 3 if narrow else 7
            step = (width-.95)/n
            for k in range(n):
                x = s+(k+.5-n/2)*step
                m.tri(w.pt(x-step*.4, 5.82, .73), w.pt(x+step*.4, 5.82, .73),
                      w.pt(x, 6.5, .73), dark_bronze)
                m.tri(w.pt(x-step*.4, 5.3, .7), w.pt(x, 5.0, .7),
                      w.pt(x+step*.4, 5.3, .7), bronze)
        # Paired upper windows, with one light in the narrow end bay.
        spots = [0] if narrow else [-width*.205, width*.205]
        size = 1.45 if narrow else 1.62
        for j, (z, h) in enumerate(rows):
            for k, d in enumerate(spots):
                paint = room if occupied(2*i+k, j, seed) else pane
                w.panel(s+d, z, size, h, paint, .05)
                if m.detail:
                    w.panel(s+d, z-.14, size+.12, .14, shade, .1)
                    w.panel(s+d, z+h*.72, size, .07, "39474c", .085)
                    w.panel(s+d, z, .07, h, "39474c", .085)
                    if j == 4:
                        w.panel(s+d, z-.95, size, .62, shade, .08)
        if m.detail and not narrow:
            slab(w, s, 10.45, .42, TERRACE-13.1, .2, ivory)
    # Broad piers divide the bays and stop beneath the frieze.
    for i, x in enumerate([bays[0][0]]+[b for _, b in bays]):
        x = min(max(x, .5), length-.5)
        slab(w, x, -3, .98, 12.75, .34, terracotta)
        slab(w, x, 10.1, .98, TERRACE-12.55, .34, ivory)
        if m.detail:
            w.panel(x, -.5, 1.02, 2.25, "aaa7a0", .38)
            m.beam(w.pt(x, 9.9, .5), w.pt(x, 11.05, .5), .19, ivory, 5, .05)
    slab(w, c, 9.75, length, .4, .52, ivory)
    slab(w, c, TERRACE-2.45, length, .27, .42, ivory)
    slab(w, c, TERRACE-.05, length+.7, .5, .72, ivory)
    slab(w, c, TERRACE+.45, length+1.1, .4, 1.0, ivory)
    if m.detail:
        # A pointed corbel table below the cornice.
        n = round(length/1.1)
        for k in range(n):
            x = (k+.5)*length/n
            m.tri(w.pt(x-.4, TERRACE-1.65, .09), w.pt(x+.4, TERRACE-1.65, .09), w.pt(x, TERRACE-.55, .09), "beb5a4")
            w.panel(x, TERRACE+.85, .4, .35, ivory, .85)


def canopy(m, w, s, reach, width):
    """Entrance marquee, held by rods. Survey bumps fix its reach and width."""
    w.box(s, 4.15, width, reach, .62, bronze, reach/2, top="6b5a4d")
    if m.detail:
        n = 9
        for k in range(n):
            x = s+width*((k+.5)/n-.5)
            m.tri(w.pt(x-.27, 4.15, reach+.02), w.pt(x, 3.8, reach+.02),
                  w.pt(x+.27, 4.15, reach+.02), bronze)
        for d in (-1, 1):
            m.beam(w.pt(s+d*width*.45, 4.7, reach*.8), w.pt(s+d*width*.45, 8.0, .35), .07, bronze, 4)
        for t in (-.23, 0, .23):
            w.panel(s+t*4.2, .15, .82, 2.8, warm("9d7d43"), .14)
    m.light(*w.xy(s, reach*.55), 3.7, 7, "ffcf91")


def corner_clock(m):
    """Bronze four-sided clock off the corner of 7th and F."""
    x, y = -41.35, 30.25
    m.beam((-40.0, 28.9, 10.4), (x, y, 10.4), .3, bronze, 5)
    ring = rectangle(x, y, 1.9, 1.9)
    m.prism(ring, 9.5, 11.55, bronze, bottom=True)
    m.column(x, y, 8.75, .15, .75, bronze, 8, .75, cap=False)
    m.column(x, y, 11.55, .8, .75, bronze, 8, .1)
    for i, w in enumerate(m.walls(ring)):
        if m.detail and i in (2, 3):
            w.clock(.95, 10.52, .73, .06)
        else:
            w.panel(.95, 9.9, 1.25, 1.25, washed("fff2d0"), .05)


def grid(w, z, top, floors, bay, seed, size=.5, skip=0, s0=0, s1=None):
    """Punched windows in a plain modern wall."""
    s1 = w.length if s1 is None else s1
    n = max(1, round((s1-s0)/bay))
    h = (top-z)/floors
    for j in range(floors):
        for i in range(n):
            if skip and i % skip == skip-1:
                continue
            w.panel(s0+(i+.5)*(s1-s0)/n, z+j*h+.95, bay*size, h*.54,
                    room if occupied(i, j, seed) else pane, .05)


def louvre(m, w, z, reach, a=0, b=None):
    """Open metal sunshade projecting from the top of the modern elevations."""
    b = w.length if b is None else b
    c, width = (a+b)/2, b-a
    if not m.detail:
        slab(w, c, z, width, .18, reach, silver)
        return
    for k in range(4):
        w.box(c, z, width, .26, .16, silver, reach*(k+.6)/4)
    n = round(width/2.8)
    for k in range(n+1):
        m.beam(w.pt(a+width*k/n, z-.9, .02), w.pt(a+width*k/n, z, reach), .07, silver, 4)


def victorian(m):
    """Three retained row fronts, each with its own bays, colour and skyline."""
    red = brick("a54b3e")
    dark = brick("80483b")
    buff = brick("bd9465")
    plum = "6d4950"
    slim, broad, low = 5.15*F, 4.5*F, 3.9*F
    # Slender front with the green metal oriel.
    m.prism([(-40.9, -16.5), (WEST, -16.5), (WEST, -9.6), (-40.9, -9.6)], -3, slim, dark, "93918b")
    w = m.wall((-40.9, -9.6), (-40.9, -16.5))
    w.panel(3.45, .4, 5.6, 3.3, shop_lit, .06)
    green = metal("3e5a50")
    oriel = [w.xy(.9), w.xy(1.7, 1.05), w.xy(5.2, 1.05), w.xy(6.0)]
    m.prism(oriel[::-1], 4.3, 15.3, green, bottom=True)
    for face_no, (a, b) in enumerate(zip(oriel, oriel[1:])):
        f = m.wall(a, b)
        for j in range(3):
            n = 2 if face_no == 1 else 1
            for k in range(n):
                f.panel(f.length*(k+.5)/n, 5.2+3.5*j, f.length/n*.72, 2.25,
                        room if (j, k, face_no) in ((1, 0, 1), (2, 0, 2)) else pane, .05)
    for k in range(3):
        w.arch(1.6+k*1.85, 16.3, 1.05, 2.5, pane, .06, 7 if m.detail else 3)
    slab(w, 3.45, slim-2, 6.9, .5, .5, red)
    slab(w, 3.45, slim-.8, 6.9, .8, .95, dark)
    if m.detail:
        for k in range(6):
            w.box(.6+k*1.14, slim-1.5, .3, .7, .7, red, .35)
    # Broad red front, four bays with a broken parapet.
    m.prism([(-41, -32), (WEST, -32), (WEST, -16.5), (-41, -16.5)], -3, broad, red, "93918b")
    w = m.wall((-41, -16.5), (-41, -32))
    for i in range(4):
        s = 1.95+i*3.87
        w.panel(s, .4, 3.05, 3.5, shop_lit if i == 1 else shop, .06)
        for j, z in enumerate((5.1, 8.7, 12.2, 15.3)):
            for d in (-.8, .8):
                paint = room if occupied(2*i+(d > 0), j, 5) else pane
                h = 2.35 if j < 3 else 1.85
                if j < 2:
                    w.panel(s+d, z, 1.05, h, paint, .06)
                else:
                    w.arch(s+d, z, 1.05, h, paint, .06, 6 if m.detail else 3)
                if m.detail:
                    w.panel(s+d, z-.2, 1.25, .2, "c5685a" if j > 1 else plum, .12)
    for i in range(5):
        x = min(max(i*3.87, .35), 15.15)
        slab(w, x, 0, .65, broad+.9, .28, red)
        if m.detail:
            m.box(*w.xy(x, .05), broad+.9, .75, .75, .55, "bd6457")
    w.panel(7.75, 4.0, 15.5, .6, plum, .3)
    for z in (7.9, 11.4, 14.7, 17.9):
        slab(w, 7.75, z, 15.5, .3, .36, "b65c4e" if z > 8 else plum)
    for i in (0, 2, 3):
        w.box(1.95+i*3.87, broad, 2.4, .4, 1.05, red, -.2)
    # Low buff-brick front.
    m.prism([(-40.8, -39.8), (WEST, -39.8), (WEST, -32), (-40.8, -32)], -3, low, buff, "a19b8f")
    w = m.wall((-40.8, -32), (-40.8, -39.8))
    w.panel(3.9, .4, 6.6, 3.2, shop, .06)
    for j in range(3):
        for i in range(3):
            w.panel(1.45+2.45*i, 5.0+3.45*j, 1.25, 2.2, room if (i, j) in ((2, 0), (0, 2)) else pane, .06)
            if m.detail:
                w.panel(1.45+2.45*i, 7.2+3.45*j, 1.5, .28, "ddcfae", .1)
                w.panel(1.45+2.45*i, 4.82+3.45*j, 1.5, .18, "ddcfae", .1)
    slab(w, 3.9, 3.9, 7.8, .35, .3, "ddcfae")
    slab(w, 3.9, low-.7, 7.8, .85, .65, "c9b48c")


def south_wing(m):
    """Modern storeys set behind the row: bronze glass bays and pale panels."""
    w = m.wall((WEST, -9.6), (WEST, -39.8))
    w.panel(11, 5.2*F, 20.5, 2.75*F, curtain("6b8790"), .06)
    for i in range(5):
        x = 1.0+i*5.0
        slab(w, x, 5*F, .42, 3.05*F, .95, bronze)
        if m.detail and i < 4:
            w.panel(x+2.5, 5.2*F, .13, 2.75*F, silver, .13)
    for z in (6*F, 7*F, 8*F-.2):
        slab(w, 11, z, 20.9, .32, .8, bronze)
    grid(w, 4*F, 8*F, 4, 3.4, 3, .55, s0=22.5, s1=30.2)
    n = 9
    for i in range(n):
        w.panel(30.2*(i+.5)/n, 8*F+1, 2.2, 1.9, room if i in (2, 7) else pane, .05)
    louvre(m, w, ROOF, 1.8)
    south = m.wall((WEST, -39.8), (-3.4, -39.8))
    grid(south, 4.5*F, ROOF, 5, 3.6, 1, .5)
    east = m.wall((-.6, -32.2), (-.6, -9.7))
    grid(east, 1.3, ROOF, 9, 3.7, 6, .5, skip=0 if m.detail else 2)


def tower(m):
    """650 F Street: shallow glazed bows in a metal frame, crowned by louvres."""
    front = [(16.5, SLOT), (49.6, SLOT), (49.6, 28.6), (16.5, 28.6)]
    m.prism(front, -3, ROOF, precast, gravel)
    # The narrow glazed bay beside the old store stays lower.
    m.prism([(7.9, SLOT), (16.5, SLOT), (16.5, 28), (7.9, 28)], -3, 27.6, precast, "8f9797")
    blue = curtain("5c7b83")
    for a, b, y, top in ((10.1, 14.9, 28, 26.6), (18.0, 24.3, 28.6, 29.2),
                         (27.2, 33.8, 28.6, 29.2), (35.9, 42.6, 28.6, 29.2)):
        n = 6 if m.detail else 3
        arc = [(b+(a-b)*k/n, y+.12+.62*sin(pi*k/n)) for k in range(n+1)]
        ring = [(a, y-.2), (b, y-.2)]+arc
        m.prism(ring, 4.6, top, blue, silver, bottom=True)
        for j in range(1, 7):
            z = 4.6+(top-4.6)*j/7
            if m.detail or j % 2 == 0:
                for p, q in zip(arc, arc[1:]):
                    f = m.wall(p, q)
                    f.panel(f.length/2, z, f.length, .36, steel, .07)
        if m.detail:
            for p in arc[1:-1]:
                m.beam((*p, 4.6), (*p, top), .075, steel, 4)
    w = m.wall((49.6, 28.6), (16.5, 28.6))
    for x in (17.2, 25.75, 34.85, 43.3, 49.0):
        slab(w, 49.6-x, -3, .72, 32.6, .95, steel)
    slab(w, w.length/2, 29.6, w.length, .5, 1.0, silver)
    slab(w, w.length/2, 4.1, w.length, .45, .95, steel)
    for i, (a, b) in enumerate(((17.8, 25.2), (26.3, 34.3), (35.4, 42.8), (43.9, 48.4))):
        w.panel(49.6-(a+b)/2, .4, b-a, 3.4, shop_lit if i in (0, 2) else shop, .06)
    grid(w, 4.6, 29.4, 7, 4.2, 2, .75, s0=1.1, s1=5.7)
    n = 11
    for j, z in enumerate((30.7, 34.1)):
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z, 2.05, 2.15, room if occupied(i, j, 4) else pane, .05)
    louvre(m, w, ROOF+.5, 2.1)
    slot = m.wall((16.5, 28), (7.9, 28))
    slot.panel(4.3, .4, 7.2, 3.4, shop_lit, .06)
    upper = m.wall((16.5, SLOT), (7.9, SLOT))
    grid(upper, 28, ROOF, 2, 2.9, 1, .6)
    side = m.wall((49.6, -18.1), (49.6, 28.6))
    grid(side, 5.0, ROOF, 8, 4.2, 7, .52)
    if m.detail:
        for j in range(1, 8):
            side.panel(side.length/2, 5+j*4.04+.1, side.length, .16, shade, .07)


def solar(m, x0, y0, x1, y1, z):
    m.box((x0+x1)/2, (y0+y1)/2, z+.35, x1-x0, y1-y0, .15, glass("26384f"))
    if m.detail:
        for i in range(1, 6):
            x = x0+(x1-x0)*i/6
            m.box(x, (y0+y1)/2, z+.52, .09, y1-y0, .03, "8596a5", bottom=False)
        for j in range(1, 7):
            y = y0+(y1-y0)*j/7
            m.box((x0+x1)/2, y, z+.52, x1-x0, .09, .03, "8596a5", bottom=False)


def parapet(m, ring, z, h, tint):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .32, h, tint, -.16)


def roofscape(m, upper):
    """Illustrative roof rooms, sized in bays and set out from survey corners."""
    deck = pavers("ded9ce")
    dark = "4b4f50"
    # Store terrace: planted edges, pale paving and an L-shaped pergola.
    m.box(-16, 29.1-.4*BAY, TERRACE, 7.5*BAY, .45*BAY, .55, sedum, bottom=False)
    m.box(-40.2+.35*BAY, 10, TERRACE, .4*BAY, 4*BAY, .55, sedum, bottom=False)
    a, z = INNER-.55*BAY, TERRACE+2.8
    n = 20 if m.detail else 6
    south, north = -4.0, NORTH+.6*BAY
    for k in range(n+1):
        m.box(a+.2*BAY, south+(north-south)*k/n, z+.24, .5*BAY, .12, .14, dark)
    for k in range(1, n//2+1):
        m.box(a+.4*BAY+2.2*BAY*k/(n//2), north-.2*BAY, z+.24, .12, .5*BAY, .14, dark)
    for x in (a, a+.4*BAY):
        m.box(x, (south+north)/2, z, .18, north-south, .22, dark)
    for y in (north, north-.4*BAY):
        m.box(a+1.3*BAY, y, z, 2.6*BAY, .18, .22, dark)
    if m.detail:
        for k in range(5):
            m.box(a, south+(north-south)*k/4, TERRACE, .16, .16, 2.8, dark, top=False, bottom=False)
    # Upper roof garden and its small outdoor rooms.
    core = -.6-2.9*BAY   # west side of the central plant
    c, w = (INNER+core)/2, core-INNER
    m.box(c, 4, ROOF+.03, w-1.2, 4.6*BAY, .09, deck, bottom=False)
    m.box((WEST-3.4)/2, -39.8+1.35*BAY, ROOF+.03, -3.4-WEST-1.4, 2.4*BAY, .09, deck, bottom=False)
    m.box(c, NORTH-.4*BAY, ROOF+.05, w-2, .4*BAY, .5, sedum, bottom=False)
    m.box(c, -15, ROOF+.05, w-2, .8*BAY, .5, sedum, bottom=False)
    m.box(-18, -39.8+.25*BAY, ROOF+.12, 4*BAY, .25*BAY, .45, sedum, bottom=False)
    rooms = [(c, y) for y in (NORTH-1.6*BAY, NORTH-3*BAY, -21.5)]
    rooms += [(WEST+(k+.5)*(-3.4-WEST)/3, -39.8+1.45*BAY) for k in range(3)]
    for x, y in rooms:
        m.box(x, y, ROOF+2.7, .9*BAY, BAY, .16, "e5e4de")
        if m.detail:
            for i in (-1, 1):
                m.box(x+.42*BAY*i, y, ROOF+.12, .2, BAY-.2, 2.58, "686d6b", top=False, bottom=False)
            m.box(x, y, ROOF+.12, 2.2, 3.1, .5, "a5937b", bottom=False)
    # Central plant enclosures, solar arrays and the green pyramidal stair cap.
    pent = "d5ccb9"
    m.box(-.9-1.25*BAY, -4, ROOF, 2.5*BAY, 2.4*BAY, PENT, pent, top=gravel, bottom=False)
    m.box(-.9-1.45*BAY, -4-2.3*BAY, ROOF, 2.9*BAY, 2.2*BAY, PENT-.9, pent, top=gravel, bottom=False)
    solar(m, -.9-2.25*BAY, -4-BAY, -.9-.25*BAY, -4+BAY, ROOF+PENT)
    solar(m, -.9-1.2*BAY, -4-3.1*BAY, -.9-.2*BAY, -4-1.5*BAY, ROOF+PENT-.9)
    x, y, size = -2.6-.8*BAY, -4+1.95*BAY, 1.5*BAY
    cap = 48.77-4.2      # The survey maximum is the peak.
    m.box(x, y, ROOF, size, size, cap-ROOF, pent, top=False, bottom=False)
    eave = rectangle(x, y, size+.6, size+.6)
    for p, q in zip(eave, eave[1:]+eave[:1]):
        m.tri((*p, cap), (*q, cap), (x, y, 48.77), standing_seam("5d746d"))
    m.quad(*[(*p, cap) for p in eave[::-1]], shade)
    # Long pyramidal skylight over the atrium that joins the three parts.
    base = rectangle(3.4, -9.4+.85*BAY, 1.2*BAY, 1.7*BAY)
    tip = (3.4, -9.4+1.6*BAY, ROOF+3.2)
    for p, q in zip(base, base[1:]+base[:1]):
        m.tri((*p, ROOF+.25), (*q, ROOF+.25), tip, glass("759ba3"))
        if m.detail:
            m.beam((*p, ROOF+.25), tip, .09, ivory, 4)
            for t in (.33, .67):
                m.beam((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, ROOF+.25), tip, .05, ivory, 4)
    # Tower plant fills four fifths of its width and three fifths of its depth.
    wide, deep = .8*33.1, .6*46.7
    x, y = 16.9+wide/2, (28.6-18.1)/2-1.5
    m.box(x, y, ROOF, wide, deep, PENT, pent, top=gravel, bottom=False)
    for i in (-1, 1):
        solar(m, x+i*wide*.24-wide*.21, y-deep*.45, x+i*wide*.24+wide*.21, y+deep*.24, ROOF+PENT)
    mechanical(m, x, y+deep*.37, ROOF+PENT, wide*.85, deep*.18, .9, "9ca4a4", vents=5 if m.detail else 1)
    # Follow the outside of the joined volumes, without a rim across the tower.
    k = upper.index((49.6, SLOT))
    rim = upper[:k]+[(49.6, 28.6), (16.5, 28.6), (16.5, SLOT)]+upper[k+1:]
    parapet(m, rim, ROOF, .75, precast)
    if m.detail:
        for i in range(3):
            m.box(28+3*i, 24.5, ROOF, 1.4, 3.4, 1.2, "9ba2a0", bottom=False)
        for y in (-14.2, -15.9):
            m.beam((10, y, ROOF+.9), (24, y, ROOF+.9), .5, silver, 7)
        for y in (-14, -4, 6, 14):
            m.box(46.8, y, ROOF, 1.5, 2, 1.1, "9ba2a0", bottom=False)
        for x in (10, 13):
            m.box(x, 17, ROOF, 2, 3.2, 1.4, silver, bottom=False)


def build(m):
    upper = [(WEST, -39.8), (-3.4, -39.8), (-3.4, -32.2), (-.6, -32.2),
             (-.6, -9.7), (7, -9.7), (7, -18.1), (49.6, -18.1), (49.6, SLOT),
             (7.9, SLOT), (7.9, 2*BAY), (-2.6, 2*BAY), (-2.6, NORTH), (INNER, NORTH),
             (INNER, -9.6), (WEST, -9.6)]
    m.prism(upper, -3, ROOF, precast, gravel)
    # Low roof in the service court, inside the surveyed outline.
    m.box(3.2, -13.9, -3, 7.6, 8.4, 7.5, shade, top="777b7a", bottom=False)
    store = rectangle(-16.15, 9.75, 48.1, 38.7)
    m.prism(store, -3, TERRACE, terracotta, pavers("d9d4c9"))
    parapet(m, store, TERRACE, 1.2, ivory)
    south, east, north, west = m.walls(store)
    step = 45.3/8
    store_front(north, [(0, 2.8)]+[(2.8+i*step, 2.8+(i+1)*step) for i in range(8)], 2, 5)
    store_front(west, [(i*38.7/7, (i+1)*38.7/7) for i in range(7)], 0, 3)
    canopy(m, north, 7.9+20.6, 6.5, 5.4)
    canopy(m, west, 29.1-9.3, 5.4, 5.5)
    corner_clock(m)
    grid(m.wall((INNER, NORTH), (INNER, -9.6)), TERRACE+.6, ROOF, 1, 3.6, 2, .7)
    grid(m.wall((-2.6, NORTH), (INNER, NORTH)), TERRACE+.6, ROOF, 1, 3.6, 5, .7)
    victorian(m)
    south_wing(m)
    tower(m)
    roofscape(m, upper)
