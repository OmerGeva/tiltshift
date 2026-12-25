"""The Blake Building, 1025 Connecticut Avenue NW, at the corner of L Street."""
from math import hypot
from art import glass, warm, metal, washed, along, edges

PLACE = dict(
    name='Blake Building',
    at=[-77.0392784, 38.9033762],
    angle=0,
    group='building',
    order=84,
    detail=60,
    replace=[[0, 0, 4, 4]],
    view=[-6, 0, 15, 18.35, 56, 122],
)

# Surveyed roof line, counterclockwise from the Connecticut Avenue end of the
# party wall. Edge 0 is the party wall, 1 the alley, 2 L Street, 3-10 the
# rounded corner and 11 Connecticut Avenue.
ROOF = [(-4.45, -40.45), (23.46, -27.74), (23.64, 27.96), (-29.77, 28.08),
        (-30.77, 27.86), (-31.59, 27.47), (-32.31, 26.9), (-32.89, 26.19),
        (-33.3, 25.37), (-33.53, 24.48), (-33.55, 23.56), (-33.38, 22.67)]
ALLEY, L_STREET, CORNER, AVENUE = 1, 2, range(3, 11), 11

# Storey levels. The top is surveyed and the divisions are estimated.
SHOPS, STOREY, FLOORS = 5.2, 3.3, 9
LOGGIA = SHOPS + STOREY*FLOORS
SOFFIT, TOP = 38.95, 39.78
HOUSE = 45.2
# Rooftop proportions judged by eye, as simple fractions of the surveyed
# alley side. The light court is centred there.
SIDE = hypot(ROOF[2][0]-ROOF[1][0], ROOF[2][1]-ROOF[1][1])
MIDDLE = (ROOF[1][1]+ROOF[2][1])/2
COURT = SIDE/6
WING = SIDE/5.5
INNER = ROOF[1][0]-WING
SOUTH, NORTH = MIDDLE-COURT/2, MIDDLE+COURT/2

precast = "66574e"
rib = "7b6a5f"
shade = "3f3732"
slab = "85776c"
gravel = "c4a981"
border = "8f775d"
membrane = "dedfda"
pane = glass("6d8494")
shop = glass("394650")
bronze = metal("4a3d35")
rooms = [warm("66655f"), warm("5e6264"), warm("6b6558")]


def inset(ring, amounts):
    """Move each edge of a convex counterclockwise ring inward."""
    lines = []
    for ((a, b), (c, d)), r in zip(edges(ring), amounts):
        n = hypot(c-a, d-b)
        u, v = (c-a)/n, (d-b)/n
        lines.append((a-v*r, b+u*r, u, v))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        a, b, p, q = lines[i-1]
        t = ((x-a)*v - (y-b)*u)/(p*v - q*u)
        out.append((a+p*t, b+q*t))
    return out


def shell(street, alley=None):
    """Offset from the roof line on open sides, flush at the party wall."""
    return inset(ROOF, [0, street if alley is None else alley] + [street]*10)


def corner():
    """Where the two street frontages would meet without the rounding."""
    (a, b), (c, d) = ROOF[11], ROOF[0]
    t = (ROOF[2][1]-b)/(d-b)
    return a+(c-a)*t, ROOF[2][1]


def court(ring):
    """Open the light court on the alley side."""
    x = (ring[1][0]+ring[2][0])/2
    return ring[:2] + [(x, SOUTH), (INNER, SOUTH), (INNER, NORTH), (x, NORTH)] + ring[2:]


def occupied(side, bay, floor):
    """The same scattered rooms are lit in the near and far models."""
    k = (side*53 + bay*bay*17 + bay*29 + floor*floor*23 + floor*bay*11) % 97
    return rooms[k % 3] if k < 20 else None


def windows(w, x, side, bay, dressed):
    """One bay, with a pair of tall narrow panes on each floor."""
    m = w.model
    for j in range(FLOORS):
        z = SHOPS+j*STOREY
        paint = occupied(side, bay, j)
        if m.detail or paint:
            for s in (-.69, .69):
                w.panel(x+s, z+.78, .98, 2.2, paint or pane, .05)
        else:
            w.panel(x, z+.78, 2.36, 2.2, pane, .05)
        if m.detail and dressed:
            # A dark spandrel sits between projecting head and sill ledges.
            w.panel(x, z, 2.36, .63, shade, .04)
            for y in (.63, 2.98):
                w.box(x, z+y, 2.5, .3, .15, rib, .15)


def frontage(w, side, count):
    """Paired ribs at each joint and a raised frame around the windows."""
    m = w.model
    step = w.length/count
    height = LOGGIA-SHOPS
    for i in range(count+1):
        for s in ((-.3, .3) if m.detail else (0,)):
            x = min(max(step*i+s, .1), w.length-.1)
            w.box(x, SHOPS, .2 if m.detail else .6, .46, height, rib, .23)
    for i in range(count):
        x = step*(i+.5)
        windows(w, x, side, i, True)
        if m.detail:
            for s in (-1.34, 1.34):
                w.box(x+s, SHOPS, .2, .38, height, rib, .19)
            w.box(x, SHOPS, .3, .24, height, rib, .12)
            for s in (-1.76, 1.76):
                w.panel(x+s, SHOPS+.2, .32, height-.4, shade, .03)
    # The recessed top floor stands behind a screen of slender uprights.
    n = count*(4 if m.detail else 1)
    for i in range(n+1):
        x = min(max(w.length*i/n, .1), w.length-.1)
        w.box(x, LOGGIA, .22, .4, SOFFIT-LOGGIA, rib, .05)


def top_floor(w, side, count):
    step = w.length/count
    for i in range(count):
        paint = occupied(side, i, FLOORS)
        w.panel(step*(i+.5), LOGGIA+.7, step-.9, 2.7, paint or pane, .05)
        if w.model.detail:
            w.panel(step*(i+.5), LOGGIA+.7, .16, 2.7, rib, .09)


def shopfronts(w, outer, side, count):
    """Set-back retail glazing between piers under the office floors."""
    m = w.model
    step = w.length/count
    for i in range(count):
        x = step*(i+.5)
        w.panel(x, .35, step-.7, 3.75, shop, .05)
        if (i*5+side) % 7 in (1, 4):
            w.panel(x+step*.2, .55, step*.33, 2.6, warm("8d8069"), .09)
        if m.detail:
            for s in (-.22, .02, .4):
                w.panel(x+s*step, .35, .1, 3.75, bronze, .12)
            w.panel(x, 3.1, step-.7, .13, bronze, .13)
    step = outer.length/count
    for i in range(count+1):
        x = min(max(step*i, .42), outer.length-.42)
        outer.box(x, -2, .84, .8, SHOPS+1.7, precast, -.4)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, "a9afae", 12 if m.detail else 6, cap="50585b")
    if m.detail:
        m.column(x, y, z+.5, r*.28, .12, "c0c5c3", 6)


def penthouse(m):
    """White-roofed plant room, with cooling fans in an open well."""
    # Set back a quarter of the side from both streets, a fifth from the
    # party wall and level with the light court on the alley side.
    sides = [ROOF[0], ROOF[1], ROOF[2], corner()]
    sw, se, ne, nw = inset(sides, [SIDE/5, WING+.2, SIDE/4, SIDE/4])
    # The open well takes the south third of the avenue side.
    a = along(nw, sw, 2/3)
    c = along(sw, se, .8)
    b = (a[0]+c[0]-sw[0], a[1]+c[1]-sw[1])
    m.prism([nw, a, b, c, se, ne], TOP, HOUSE, "8a6c5b", membrane)
    m.prism([a, sw, c, b], TOP, HOUSE-2.4, "6d625b", "777a78")
    for p, q in ((a, sw), (sw, c)):
        w = m.wall(p, q)
        w.box(w.length/2, HOUSE-2.4, w.length, .25, 2.4, "8a6c5b", -.125, membrane)
    for i in range(6):
        x, y = along(along(a, b, .45), along(sw, c, .45), (i+.5)/6)
        fan(m, x, y, HOUSE-2.4, .95)
    # One unit stands in the middle of each alley wing.
    x = INNER+WING*.3
    north, south = (NORTH+ROOF[2][1])/2, (SOUTH+ROOF[1][1])/2
    m.box(x, north, TOP, 2.6, 5, 1.9, "a2a7a5")
    m.box(x+.6, south, TOP, 4.4, 1.5, 1.6, "5fa793")
    if m.detail:
        for y in (-1.2, 1.2):
            fan(m, x, north+y, TOP+1.9, .95)
        # Positive depth points into the plant room. Small roof boxes, flues and vents are placed illustratively.
        w = m.wall(sw, nw)
        for s, d, u, v, h in ((.5, 8, 2, 1.1, .8), (.5, 11, 1.5, 1.1, .8),
                              (.4, 9, 2.4, 1.6, 1), (.4, 13, 1.7, 1.6, 1.1)):
            w.box(w.length*s, HOUSE, u, v, h, "c6c7c1", d)
    for d in (3, 6):
        m.column(ne[0]-d, ne[1]-7, HOUSE, .3, 1.8, "8d7a69", 8)
    if not m.detail:
        return
    for s in (.1, .4, .7, .95):
        m.column(*w.xy(w.length*s, -SIDE/8), TOP, .42, .55, "e2dfd2", 8)
    for d in (1, 2.8):
        m.box(se[0]+d, se[1]+1.5, TOP, 1, 1, .3, "aaa79c")


def build(m):
    skin = shell(1.3)
    walls = m.walls(skin)
    # Shops, then the office block, then the recessed top floor.
    base = shell(3, 1.3)
    m.prism(base, -2, SHOPS, shade, cap=precast)
    m.prism(court(skin), SHOPS, LOGGIA, precast, bottom=True)
    top = shell(2.7, 1.3)
    m.prism(court(top), LOGGIA, SOFFIT, shade, cap=False)
    # Broad overhanging roof slab, a darker border and the gravel field.
    lid = court(ROOF)
    m.prism(lid, SOFFIT, TOP-.12, slab, border, bottom=True)
    field = inset(ROOF, [.3] + [1.7]*11)
    m.prism(court(field), TOP-.12, TOP, border, gravel)

    for side, count in ((AVENUE, 12), (L_STREET, 9)):
        frontage(walls[side], side, count)
        top_floor(m.walls(top)[side], side, count)
        shopfronts(m.walls(base)[side], walls[side], side, count)
    # Closely ribbed curve joining the two streets.
    for i in CORNER:
        w = walls[i]
        if m.detail or i % 2:
            w.box(w.length/2, SHOPS, .2, .46, SOFFIT-SHOPS, rib, .23)
    for i in (5, 8):
        walls[i].box(walls[i].length/2, -2, .7, .8, SHOPS+1.7, precast, -.4)
    for i in (AVENUE, L_STREET, *CORNER):
        w = walls[i]
        w.box(w.length/2, SHOPS-.55, w.length+.1, .5, .55, rib, .1)
        w.box(w.length/2, LOGGIA-.05, w.length+.1, .5, .32, rib, .27)
    # Simpler openings face the alley and the light court.
    x = (skin[1][0]+skin[2][0])/2
    for side, a, b, count in ((20, skin[1], (x, SOUTH), 3), (21, (x, NORTH), skin[2], 4),
                              (22, (INNER, SOUTH), (INNER, NORTH), 1)):
        w = m.wall(a, b)
        for i in range(count):
            windows(w, w.length*(i+.5)/count, side, i, False)
    # Glazed canopy at the avenue entrance.
    w = walls[AVENUE]
    s = w.length*.6
    w.box(s, 3.7, 5.4, 3.5, .2, glass("a9c0c4"), 2.05)
    if m.detail:
        for i in range(5):
            w.box(s-2.6+1.3*i, 3.9, .1, 3.5, .1, bronze, 2.05)
        for d in (.35, 2.05, 3.75):
            w.box(s, 3.9, 5.4, .1, .1, bronze, d)
    m.light(*w.xy(s, 2), 3.5, 5, "ffcf94")
    penthouse(m)
