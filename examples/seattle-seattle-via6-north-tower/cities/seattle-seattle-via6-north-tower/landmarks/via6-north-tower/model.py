"""Via6 north tower and its end of the shared base.

Local -Y faces Sixth Avenue and +X faces Blanchard Street. The base stops at
X=-29, the near edge of the roof pavilion it shares with the south tower.
"""
from art import glass, metal, warm, window

PLACE = dict(name="Via6 North Tower", at=[-122.340854603, 47.615535435],
             group="tower", angle=139.8, view=[0, 0, 36, 18.25, 60, -92],
             replace=[[(-29, -16.5), (17.6, -16.5), (17.6, -16.2), (22.1, -16.2),
                       (22.1, 14.8), (17.6, 14.8), (17.6, 16.4), (-29, 16.4)]],
             lot=dict(ground=[-29.2, -17.5, 23.1, 16.6], surface="plaza"))

BASE, STEP, ROOF = 20.9, 14.1, 73.8
SHOP, LOW, HIGH = 5.6, (BASE-5.6)/5, (ROOF-BASE)/17
CREAM = "e8e2d4"
TAUPE = "8c8077"
SLAB = "c9c8c2"
BLUE = glass("35506a")
PANE = glass("6f8b9b")
PALE = glass("9fb1b6")
BAND = metal("2b3d50")
NAVY = "343a49"
RAIL = metal("a9babf")
STEEL = metal("777b7c")
ROOFING = "d2d2cc"
VENT = metal("a69d92")
LAMP = ("bfa57f", "b39a78", "c9b593")


def draw(face, bay, floor):
    """Stable number for a room, shared by the two levels of detail."""
    n = (face*7919+bay*3571+floor*1223+bay*floor*389) & 0xffff
    return (n ^ n >> 5)*2654435761 >> 7 & 255


def pane(m, wall, s, z, w, h, key, out, always=False):
    """One room. Occupied rooms survive in the overview, dark ones merge."""
    n = draw(*key)
    if n < 46:
        wall.panel(s, z, w, h, warm(LAMP[n % 3]), out)
    elif m.detail or always:
        wall.panel(s, z, w, h, PALE if n > 212 else PANE, out)


def cream_bay(m, wall, a, b, z, top, floors, h, face, piers):
    """Pale full-height piers with narrow ribbons of glass between them."""
    s, gaps, end = a, [], b-a
    solid = sum(piers)
    ribbon = (end-solid)/(len(piers)-1)
    for i, w in enumerate(piers):
        wall.box(s+w/2, z, w, .5, top-z, CREAM, 0)
        if m.detail and i == len(piers)-2:
            for f in range(floors):
                wall.panel(s+w/2, z+f*h+h-.62, w-.12, .32, VENT, .29)
        s += w
        if i < len(piers)-1:
            gaps.append(s+ribbon/2)
            s += ribbon
    for i, x in enumerate(gaps):
        for f in range(floors):
            pane(m, wall, x-.18, z+f*h+.72, ribbon-.55, h-1.02, (face, i, f), .05)
            if m.detail:
                wall.panel(x, z+f*h, ribbon, .5, BAND, .04)


def glass_bay(m, wall, a, b, z, floors, h, face, n, balcony=None):
    """Blue curtain wall. Room-sized panes, dark floor lines and fine joints."""
    w = (b-a)/n
    for f in range(floors):
        y = z+f*h
        if m.detail:
            wall.panel((a+b)/2, y, b-a, .3, BAND, .05)
        for i in range(n):
            if i == balcony:
                continue
            pane(m, wall, a+(i+.5)*w, y+.74, w*.86, h-1.0, (face, i+5, f), .06)
        if balcony is not None:
            deck(m, wall, a+(balcony+.5)*w, y, w*.95, 0, 1.25)
    if m.detail:
        for i in range(n+1):
            wall.panel(min(max(a+i*w, a+.06), b-.06), z, .1, floors*h, BAND, .08)
            if i < n and i != balcony:   # the narrow opening sash
                wall.panel(a+(i+.68)*w, z, .08, floors*h, BAND, .08)


def deck(m, wall, s, z, w, back, front):
    """Balcony slab and glass guard. The overview keeps the outer edge."""
    if m.detail:
        wall.box(s, z, w, front-back, .2, SLAB, (front+back)/2)
        wall.panel(s, z+.28, w-.1, .82, RAIL, front-.03)
        if front > .5:
            for side in (-1, 1):
                p, q = wall.xy(s+side*(w/2-.05), 0), wall.xy(s+side*(w/2-.05), front-.03)
                if side > 0:
                    p, q = q, p
                m.quad((*p, z+.28), (*q, z+.28), (*q, z+1.1), (*p, z+1.1), RAIL)
    else:
        wall.panel(s, z, w, .85, RAIL, front)


def recess(m, wall, a, b, z, floors, h, face, depth, canopy):
    """Set-back bay with a pair of balconies and dark doors on each floor."""
    w = (b-a)/2
    for f in range(floors):
        for i in range(2):
            x = a+(i+.5)*w
            pane(m, wall, x-.35, z+f*h+.25, w*.56, h-.72, (face, i+20, f), .05-depth, True)
            if f:
                deck(m, wall, x, z+f*h, w-.16, -depth, .72+.28*i)
    if canopy:
        wall.box((a+b)/2, z+floors*h-.35, b-a+.3, depth+1.2, .35, CREAM, .6-depth/2)


# One closed outline. Each entry is a corner and the material of the wall after it.
WHITE, SET, SHEER = CREAM, TAUPE, BLUE
TOWER = [
    (-14.6, -14.8, SHEER), (-4.4, -14.8, SET), (-4.4, -13.4, SET), (3.2, -13.4, SET),
    (3.2, -14.8, SHEER), (17.7, -14.8, SHEER), (17.7, -5.1, SET), (16.3, -5.1, SET),
    (16.3, 2.4, SET), (17.7, 2.4, SHEER), (17.7, 11.9, WHITE), (14.6, 11.9, WHITE),
    (14.6, 14.8, SHEER), (7.2, 14.8, SET), (7.2, 13.4, SET), (-1.7, 13.4, SET),
    (-1.7, 14.8, SHEER), (-17.7, 14.8, SHEER), (-17.7, 2.5, SET), (-16.3, 2.5, SET),
    (-16.3, -5.2, SET), (-17.7, -5.2, SHEER), (-17.7, -11.9, WHITE), (-14.6, -11.9, WHITE),
]


def tower(m):
    ring = [(x, y) for x, y, _ in TOWER]
    for (x, y, tint), (u, v) in zip(TOWER, ring[1:]+ring[:1]):
        m.quad((x, y, BASE), (u, v, BASE), (u, v, ROOF), (x, y, ROOF), tint)
    m.cap(ring, ROOF, ROOFING)
    north = m.wall((-17.7, -14.8), (17.7, -14.8))   # Sixth Avenue
    west = m.wall((17.7, -14.8), (17.7, 14.8))      # Blanchard Street
    alley = m.wall((17.7, 14.8), (-17.7, 14.8))
    deckside = m.wall((-17.7, 14.8), (-17.7, -14.8))
    cream_bay(m, north, 3.1, 13.3, BASE, ROOF-1.1, 17, HIGH, 0, (1.65, 1.7, 1.2, .85))
    recess(m, north, 13.3, 20.9, BASE, 17, HIGH, 0, 1.4, True)
    glass_bay(m, north, 20.9, 35.4, BASE, 17, HIGH, 0, 5)
    glass_bay(m, west, 0, 9.7, BASE, 17, HIGH, 1, 3)
    recess(m, west, 9.7, 17.2, BASE, 17, HIGH, 1, 1.4, True)
    cream_bay(m, west, 17.2, 26.7, BASE, ROOF-1.1, 17, HIGH, 1, (1.2, 1.3, 1.9))
    cream_bay(m, alley, 3.1, 10.5, BASE, ROOF-1.1, 17, HIGH, 2, (1.7, 1.2, 1.0))
    recess(m, alley, 10.5, 19.4, BASE, 17, HIGH, 2, 1.4, True)
    glass_bay(m, alley, 19.4, 35.4, BASE, 17, HIGH, 2, 5)
    glass_bay(m, deckside, 0, 12.3, BASE, 17, HIGH, 3, 4)
    recess(m, deckside, 12.3, 20, BASE, 17, HIGH, 3, 1.4, True)
    cream_bay(m, deckside, 20, 26.7, BASE, ROOF-1.1, 17, HIGH, 3, (1.1, 1.0, 1.75))
    # Balconies tucked into the two cut corners.
    for side, sx in ((north, -1), (alley, 1)):
        for f in range(1, 17):
            z = BASE+f*HIGH
            if m.detail:
                m.box(sx*16.25, sx*13.45, z, 3.3, 3.1, .2, SLAB)
                m.box(sx*17.82, sx*13.45, z+.25, .06, 3.1, .85, RAIL, bottom=False)
                m.box(sx*16.25, sx*14.97, z+.25, 3.2, .06, .85, RAIL, bottom=False)
            else:
                side.panel(1.5, z, 3.1, .85, RAIL, .15)
                other = deckside if sx < 0 else west
                other.panel(28.1, z, 3, .85, RAIL, .15)
        m.box(sx*16.2, sx*13.4, ROOF-.35, 3.4, 3.2, .35, CREAM)
    # Head beams and parapets, by bay. The balconies interrupt the roof edge.
    for wall, a, b, top, tint in (
            (north, 3.1, 13.3, 75.6, CREAM), (north, 20.9, 35.4, 75.3, BLUE),
            (west, 0, 9.7, 75.3, BLUE), (west, 17.2, 26.7, 75.6, CREAM),
            (alley, 3.1, 10.5, 75.6, CREAM), (alley, 19.4, 35.4, 75.6, BLUE),
            (deckside, 0, 12.3, 75.3, BLUE), (deckside, 20, 26.7, 75.6, CREAM)):
        low = ROOF-1.1 if tint == CREAM else ROOF
        wall.box((a+b)/2, low, b-a, .5 if tint == CREAM else .3, top-low, tint,
                 0 if tint == CREAM else -.15, SLAB)


def rooftop(m):
    m.box(-3.1, -.7, ROOF, 20.6, 7.5, 3.2, "b9b5aa", top=ROOFING, bottom=False)
    m.box(-9.9, 5.25, ROOF, 7.2, 4.4, 3.2, "b9b5aa", top=ROOFING, bottom=False)
    m.box(-1.6, -.4, ROOF+3.2, 11.6, 6.3, 3.6, metal("9ba4a7"), top=ROOFING, bottom=False)
    m.column(-5.2, -1.2, ROOF+6.8, .09, 1.2, STEEL, 5)
    for x, y, w, d, h in ((10.4, -8, 2.8, 5, 3.2), (10.4, 5.9, 2.8, 5.6, 3.2),
                          (-11.2, -6.4, 2.6, 3, 2.5), (4.3, 6, 1.7, 5, 1.7)):
        m.box(x, y, ROOF, w, d, h, VENT, top="8b8c87", bottom=False)
    m.box(5.4, -8.9, ROOF, 4.2, 6, .3, "758354", bottom=False)
    if m.detail:
        for x in (-6, -.8, 1.9):
            for y in (-9.8, -7.4):
                m.box(x, y, ROOF, 1.5, 1.6, 1.6, STEEL, top="4c5358", bottom=False)
        for x in (-6, -1.6, 2.8):
            m.box(x, 8.5, ROOF, 1.2, 1.2, .9, SLAB, bottom=False)


def awning(m, wall, s, w, out=0, reach=2):
    wall.box(s, 4.75, w, reach, .22, STEEL, out+reach/2)
    if m.detail:
        for t in (-w/2+.35, w/2-.35):
            m.beam(wall.pt(s+t, 6.1, out+.05), wall.pt(s+t, 4.95, out+reach-.2), .045, STEEL, 4)


def shops(m, wall, a, b, n, face, out=.04):
    """Tall storefronts. Some are lit, separated by solid dark stone."""
    w = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*w
        lit = draw(face, i, 3) % 5 < 2
        if lit or m.detail:
            wall.panel(s, .5, w*.76, 3.75, window("c49b68") if lit else glass("3d4a50"), out)
        if m.detail:
            for t in (-.13, .13):
                wall.panel(s+t*w, .5, .1, 3.75, "443a34", out+.03)
            wall.panel(s, 3.05, w*.76, .12, "443a34", out+.03)


def base(m):
    outline = [(-29, -16.5), (17.6, -16.5), (17.6, 16.4), (-29, 16.4)]
    m.prism(outline, 0, SHOP, "4b4c50", cap=False)
    m.prism(outline, SHOP, BASE, NAVY, cap="aaa79c")
    m.box(19.85, -.7, 0, 4.5, 31, STEP, NAVY, top="aaa79c", bottom=False)
    north = m.wall((-18, -16.5), (17.6, -16.5))
    garden = m.wall((-29, -16.5), (-18, -16.5))
    west = m.wall((22.1, -16.2), (22.1, 14.8))
    alley = m.wall((17.6, 16.4), (-18, 16.4))
    end = m.wall((17.6, -16.2), (22.1, -16.2))
    upper = m.wall((17.6, -16.5), (17.6, 16.4))
    # The cut through the shared base is a plain, quiet wall.
    m.wall((-29, 16.4), (-29, -16.5)).panel(16.45, 0, 32.9, BASE, "777c83", .03)
    # Sixth Avenue continues the bays of the tower down to the shops.
    north.panel(8.5, SHOP, 10.2, BASE-SHOP, BLUE, .02)
    cream_bay(m, north, 3.4, 13.6, SHOP, BASE, 5, LOW, 0, (1.65, 1.7, 1.2, .85))
    north.panel(17.4, SHOP, 7.6, BASE-SHOP, TAUPE, .02)
    north.panel(28.4, SHOP, 14.4, BASE-SHOP, BLUE, .02)
    glass_bay(m, north, 21.2, 35.6, SHOP, 5, LOW, 4, 5, 2)
    for f in range(5):
        z = SHOP+f*LOW
        pane(m, north, 1.7, z+.3, 1.9, LOW-.75, (4, 40, f), .05, True)
        deck(m, north, 1.7, z, 2.8, 0, 1)
        for i in range(2):
            x = 15.5+i*3.8
            pane(m, north, x, z+.3, 2.3, LOW-.75, (4, 20+i, f), .05, True)
            deck(m, north, x, z, 3.6, 0, 1)
        for i, x in enumerate((1.9, 9.1)):
            pane(m, garden, x, z+.6, 2, LOW-1.05, (4, 30+i, f), .05, True)
        pane(m, garden, 5.5, z+.3, 3, LOW-.7, (4, 32, f), .05, True)
        deck(m, garden, 5.5, z, 3.2, 0, 1.1)
        for i in range(12):
            pane(m, alley, 2.1+i*3.85, z+.7, 2.1, LOW-1.15, (5, i, f), .05, True)
        if f > 2:
            for i in range(8):
                pane(m, upper, 2.4+i*4, z+.75, 2.3, LOW-1.2, (6, i, f), .05, True)
    rise = (STEP-SHOP)/3
    for f in range(3):
        z = SHOP+f*rise
        for i in range(8):
            pane(m, west, 1.95+i*3.87, z+.6, 2.4, rise-.95, (7, i, f), .05, True)
        pane(m, end, 2.25, z+.6, 2.6, rise-.95, (8, 0, f), .05, True)
    shops(m, north, .6, 35, 9, 9)
    shops(m, garden, .5, 10.8, 3, 12)
    shops(m, west, .5, 30.5, 8, 10)
    shops(m, end, .5, 4, 1, 11)
    for s in ((8, 24, 38) if m.detail else ()):
        alley.panel(s, .1, 5.6, 3.7, metal("61676a"), .05)
    for s, w in ((3.2, 5.4), (9.2, 5.6), (24.8, 6.4), (31.8, 6.2)):
        awning(m, north, s, w)
    awning(m, garden, 5.6, 9.6)
    for s in (6.6, 14.6, 22.6):
        awning(m, west, s, 6.6)
    # Guards around the garden level and the lower Blanchard Street terrace.
    for wall, z in ((north, BASE), (garden, BASE), (alley, BASE), (upper, BASE), (west, STEP), (end, STEP)):
        wall.box(wall.length/2, z, wall.length, .16, .32, SLAB, -.08)
        if m.detail:
            wall.panel(wall.length/2, z+.32, wall.length, .8, RAIL, -.02)
            back = m.wall(wall.xy(wall.length, -.12), wall.xy(0, -.12))
            back.panel(wall.length/2, z+.32, wall.length, .8, RAIL, 0)
    for wall, s in ((garden, 5.5), (north, 6), (north, 17.4), (north, 29), (west, 10), (west, 22)):
        m.light(*wall.xy(s, 1.5), 3.9, 6.5, "ffcc91")


def garden_roof(m):
    """Planting and decking between the tower and the shared pavilion."""
    m.box(-22, 0, BASE, 5.6, 27, .35, "6f8250", bottom=False)
    m.box(-26.7, 0, BASE, 3.6, 31, .12, "9c8570", bottom=False)
    m.box(-22.6, .8, BASE, 1.7, 1.7, 2.9, VENT, top="77756f", bottom=False)
    for x, y, h in ((-22.8, -10.2, 4.2), (-20.8, -5.3, 3.6), (-22.9, 6.4, 4.1), (-21.1, 11.4, 3.7)):
        m.tree(x, y, BASE+.3, h, "maple")


def build(m):
    m.box(-3.05, -.45, 0, 52.3, 34.1, .06, "a5a39c", bottom=False)
    base(m)
    garden_roof(m)
    tower(m)
    rooftop(m)
