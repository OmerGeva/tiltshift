"""Gordon-White Building, 210 W 24th Street · Austin, Texas.

The 1950s hall by the street carries a hipped tile roof between two flat wings.
The later stone and metal addition steps down the slope behind it.
"""
from zlib import crc32
from art import ashlar, brick, clay, clear_glass, glass, lit_stone, metal, pavers, rectangle, warm
from details import hip, lamp

PLACE = {'name': 'Gordon-White Building',
 'at': [-97.7399129, 30.2878196],
 'angle': -4.81,
 'group': 'building',
 'order': 99,
 'view': [-3, -3, 5.5, 19.05, 54, -30],
 'detail': 67,
 'replace': [[-3.3, -8.5, 45, 16], [2, 9.5, 34, 25]],
 'clear': [[-3.3, -8.5, 47, 18], [2, 11, 36, 24], [-10.5, 17, 16, 11], [-2.7, -19.8, 13.5, 6]],
 'anchor': [-3.3, -8.6, 19]}

BUFF = brick("d6b27a")
STONE = ashlar("eadfc8")
PALE = lit_stone("f0e6d2")
NEW = ashlar("dcc9a2")
PANEL = metal("858079")
BRONZE = metal("493f38")
TILE = clay("b8694b")
RIDGE = "cf7a50"
ROOF = "c9c8c4"
PANE = glass("496069")
SKY = glass("5b8593")
LAMP = warm("5b6a69")

FOOT = -5            # Solid below the lowest ground at the east side.
WEST, EAST = -17.4, 10.6
MID = (WEST+EAST)/2


def occupied(floor, bay, side):
    """The same few rooms stay lit in both models."""
    return crc32(b"1130/%d/%d/%d" % (floor, bay, side)) % 10 < 3


def opening(f, s, z, w, h, key, sill=PALE, dark=PANE, lights=3):
    """Bronze casement over a low hopper, in a plain reveal."""
    pane = LAMP if occupied(*key) else dark
    if not f.model.detail:
        f.panel(s, z, w, h, pane, .1)
        return
    f.panel(s, z, w, h, BRONZE, .05)
    f.panel(s, z+.1, w-.2, h-.2, pane, .1)
    f.panel(s, z+h*.29, w-.2, .09, BRONZE, .15)
    for j in range(1, lights):
        f.panel(s+(w-.2)*(j/lights-.5), z+h*.29, .08, h*.71-.1, BRONZE, .15)
    if sill:
        f.box(s, z-.2, w+.36, .3, .2, sill, .08, )


def balusters(f, z, h, paint, step, size, base=True):
    f.box(f.length/2, z+h-.14, f.length, size*1.9, .14, paint)
    if base:
        f.box(f.length/2, z, f.length, size*1.9, .13, paint)
    if f.model.detail:
        n = max(2, round(f.length/step))
        for j in range(n):
            f.model.column(*f.xy((j+.5)*f.length/n), z+.13, size*.55, h-.27, paint, 4, cap=False)
    else:
        f.panel(f.length/2, z+.2, f.length, h*.42, paint, 0)


def coping(m, ring, z, top, paint, thick=.38):
    for f in m.walls(ring):
        f.box(f.length/2, z, f.length, thick, top-z, paint, -thick/2)


def surround(f, s, balcony):
    """The stone centre bay of a wing. Its ornament is left as a plain block."""
    f.box(s, 1.6, 2.95, .2, 7.65, PALE, .05)
    f.box(s, 5.42, 3.5, .62, .3, PALE, .26)
    if f.model.detail:
        f.box(s, 5.1, .62, .3, .86, STONE, .3)
        f.box(s, 5.16, 3.05, .4, .26, STONE, .18)
    if balcony:
        f.box(s, 2.02, 3.9, .95, .2, PALE, .5)
        r = f.model.wall(f.xy(s-1.9, .92), f.xy(s+1.9, .92))
        balusters(r, 2.22, .95, BRONZE, .2, .05)


def wing(m, x0, x1, east):
    y0, y1 = -16.93, -.14
    plan = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(plan, FOOT, 1.5, STONE, cap=False)
    m.prism(plan, 1.5, 9.2, BUFF, cap=False)
    out = lambda d: [(x0-d, y0-d), (x1+d, y0-d), (x1+d, y1+d), (x0-d, y1+d)]
    m.prism(out(.12), 9.2, 9.95, PALE, cap=False, bottom=True)
    m.prism(out(.12), 9.95, 10.35, PALE, cap=False, roof=out(.52))
    m.prism(out(.52), 10.35, 10.78, TILE, cap=False, roof=out(-.55))
    # Pale membrane behind the narrow sloping rim of tile.
    m.cap(out(-.45), 10.7, ROOF)
    for k, f in enumerate(m.walls(plan)):
        inner = (k == 3) if east else (k == 1)
        if inner:
            continue
        f.box(f.length/2, 1.3, f.length+.24, .2, .32, PALE, .02)
        for s in (.5, f.length-.5):
            f.box(s, 1.6, 1., .16, 7.62, PALE, .04)
        if k == 2:
            # The addition covers the inner half of this rear wall.
            s = 1.95 if east else f.length-2.2
            spots = [(s, 0)] if not east else [(s, 0)]
        elif k == 0:
            spots = [(f.length*t, i) for i, t in enumerate((.245, .5, .755))]
        elif east:
            spots = [(f.length*(i+.5)/4*.92+f.length*.04, i) for i in range(4)]
        else:
            spots = [(f.length*t, i) for i, t in enumerate((.2, .5, .8))]
        feature = k == 0 or (k == 3 and not east)
        if feature:
            surround(f, f.length/2, k == 0)
        for s, i in spots:
            w = 1.62 if feature and i == 1 else 1.86
            lift = .15 if feature and i == 1 else 0
            for floor, z in ((1, 2.5), (2, 6.15)):
                opening(PushOut(f, lift), s, z, w, 2.4, (floor, i, k+4*east),
                        None if lift else PALE)
            if east:
                opening(f, s, -1.05, 1.5, 1.75, (0, i, k), None)


class PushOut:
    """Offset a facade that already has a projecting stone bay."""
    def __init__(self, wall, lift):
        self.wall, self.lift, self.model = wall, lift, wall.model

    def panel(self, s, z, w, h, tint, out=.035):
        self.wall.panel(s, z, w, h, tint, out+self.lift)

    def box(self, s, z, w, depth, h, tint, out=0, top=None):
        self.wall.box(s, z, w, depth, h, tint, out+self.lift, top)


def hall(m):
    y0, y1 = -16.1, -.9
    plan = [(WEST, y0), (EAST, y0), (EAST, y1), (WEST, y1)]
    m.prism(plan, FOOT, 1.5, STONE, cap=False)
    m.prism(plan, 1.5, 9.2, BUFF, cap=False)
    m.prism(plan, 9.2, 13.05, PALE, cap=False)
    f, _, rear, _ = m.walls(plan)
    mid = f.length/2
    f.box(mid, 1.3, f.length, .2, .32, PALE, .04)
    f.box(mid, 9.2, f.length, .24, .72, PALE, .06)
    f.box(mid, 9.92, f.length, .62, .3, PALE, .24)
    # Four bays either side of the doorway, on every floor.
    bays = [mid+a*(3.75+2.92*i) for a in (-1, 1) for i in range(4)]
    for i, s in enumerate(bays):
        for floor, z, h in ((1, 2.5, 2.4), (2, 6.15, 2.4), (3, 10.75, 2.1)):
            opening(f, s, z, 1.62, h, (floor, i, 1), PALE if floor < 3 else None)
        if s-mid > 6.6:
            opening(f, s, -.35, 1.45, 1.2, (0, i, 2), None)
    for i in (-1, 0, 1):
        opening(f, mid+i*1.36, 10.75, 1.24, 2.1, (3, i+3, 2), None, lights=2)
    for i in range(9):
        opening(rear, (i+.5)*rear.length/9, 10.9, 1.5, 1.95, (3, i, 6), None)

    # Entrance: an arched portal, balcony and blank crest.
    f.box(mid, 1.6, 3.7, .36, 4.35, PALE, .14)
    f.arch(mid, 2.12, 1.95, 3.15, BRONZE, .36, 10 if m.detail else 5)
    f.panel(mid, 2.2, 1.6, 2.05, LAMP, .42)
    if m.detail:
        f.panel(mid, 2.15, .12, 2.15, BRONZE, .47)
        f.panel(mid, 4.22, 1.9, .12, BRONZE, .47)
        for s in (-1, 1):
            f.box(mid+s*1.42, 3.7, .26, .3, .55, BRONZE, .46)
    f.box(mid, 5.72, 4.3, 1.15, .3, PALE, .58)
    balusters(m.wall(f.xy(mid-2, 1.05), f.xy(mid+2, 1.05)), 6.02, .95, BRONZE, .2, .05)
    f.box(mid, 6.02, 2.5, .26, 3.2, PALE, .08)
    opening(PushOut(f, .21), mid, 6.2, 1.5, 2.35, (2, 9, 1), None)
    f.box(mid, 8.75, 1., .3, 1.25, STONE, .34)
    for s in (-1.72, 1.72):
        m.light(*f.pt(mid+s, 4, .7), 4.2, "ffca86")

    # Bracketless cove, dark gutter and the big hipped roof.
    x0, x1, a, b = -18.2, 11.3, -17.2, -.3
    eave = [(x0, a), (x1, a), (x1, b), (x0, b)]
    m.prism(plan, 13.05, 13.58, PALE, cap=False, roof=eave)
    m.prism(eave, 13.58, 13.74, BRONZE, cap=False)
    x, y = (x0+x1)/2, (a+b)/2
    hip(m, x, y, 13.74, x1-x0, b-a, 4.01, TILE)
    p, q = (x-6.3, y, 17.75), (x+6.3, y, 17.75)
    if m.detail:
        for end, corners in ((p, ((x0, a), (x0, b))), (q, ((x1, a), (x1, b)))):
            for c in corners:
                m.beam((*c, 13.78), end, .13, RIDGE, 5)
        m.beam(p, q, .15, RIDGE, 5)
        # Rain heads and downpipes break the long street front.
        for s in (2.95, f.length-2.95):
            f.box(s, 1.6, .14, .14, 10.1, BRONZE, .3)
            f.box(s, 11.6, .5, .34, .5, BRONZE, .3)
            m.beam(f.pt(s, 12, .3), f.pt(s, 13.5, .95), .07, BRONZE, 4)

    # A broad low dormer continues the ridge over the rear slope.
    u, v, back = -11.4, 4.4, -1.35
    m.quad((u, back, 16.5), (u, y, 17.7), (v, y, 17.7), (v, back, 16.5), TILE)
    m.quad((v, back, 13.8), (u, back, 13.8), (u, back, 16.5), (v, back, 16.5), "a8674b")
    for s, flip in ((u, True), (v, False)):
        tri = [(s, back, 13.8), (s, y, 17.7), (s, back, 16.5)]
        m.tri(*(tri[::-1] if flip else tri), "a8674b")
    if m.detail:
        g = m.wall((v, back), (u, back))
        for i in (0, 1):
            for j in range(5):
                g.panel(g.length*(.2+.6*i), 14.75+j*.3, 3.6, .13, BRONZE, .06)
    # Louvred housings sunk into the two hipped ends.
    for s in (-14.2, 7.3):
        m.box(s, y, 14.2, 4.3, 3.6, 1.95, metal("6e4636"), top="70493a")
        m.box(s, y, 16.15, 4.6, 3.9, .16, "8d5a44")
        if m.detail:
            for g in m.walls(rectangle(s, y, 4.3, 3.6)):
                for j in range(3):
                    g.panel(g.length/2, 15+j*.36, g.length-.4, .13, BRONZE, .06)
    m.box(-7.2, -5.2, 16.8, .8, .8, .75, "d6d6d2")


def forecourt(m):
    """The raised terrace on 24th Street, with split and central steps."""
    x0, x1, y0, y1 = -9, 3.7, -20.9, -16.0
    c = MID
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], FOOT, .65, STONE, pavers("d9cdb6"))
    m.box(c, -17.6, .6, 3.6, 3.2, 1.48, STONE, top=PALE)
    n = 7 if m.detail else 3
    for side in (-1, 1):
        for j in range(n):
            m.box(c+side*(1.8+(j+.5)*2.5/n), -17.9, .6, 2.5/n, 2.4, 1.42*(1-(j+.5)/n), PALE)
        rail = [(c+side*1.8, -19.1, 2.95), (c+side*4.3, -19.1, 1.5)]
        m.rail(rail, .11, PALE, 4)
        if m.detail:
            for j in range(7):
                t = (j+.5)/7
                m.column(c+side*(1.8+2.5*t), -19.1, .7, .09, 2.2-1.45*t, PALE, 4, cap=False)
    balusters(m.wall((c-1.8, -19.15), (c+1.8, -19.15)), 2.08, .92, PALE, .34, .16)
    k = 6 if m.detail else 3
    for j in range(k):
        m.box(c, y0-(j+.5)*1.9/k, -2, 4.2, 1.9/k, 2.55-1.15*(j+1)/k, PALE)
    for a, b in (((x0, y0+.15), (c-2.3, y0+.15)), ((c+2.3, y0+.15), (x1, y0+.15)),
                 ((x1-.15, y0), (x1-.15, y1-.9)), ((x0+.15, y1-.9), (x0+.15, y0))):
        balusters(m.wall(a, b), .65, .95, PALE, .36, .16)
    for s in (-2.3, 2.3):
        m.box(c+s, y0-.75, -2, .42, 2.2, 3.05, STONE, top=PALE)


def pergola(m, x0, x1, y0, y1, z, posts):
    """Bronze frame and slats. The slats run across the short direction."""
    for x, y, foot in posts:
        m.box(x, y, foot, .2, .2, z-foot, BRONZE)
    for x in (x0+.35, x1-.35):
        m.box(x, (y0+y1)/2, z, .16, y1-y0, .28, BRONZE)
    n = round((y1-y0)/.62) if m.detail else round((y1-y0)/1.7)
    for j in range(n):
        m.box((x0+x1)/2, y0+(j+.5)*(y1-y0)/n, z+.28, x1-x0, .11 if m.detail else .3, .2, BRONZE)


def addition(m):
    # Two-storey block in stone and metal, linked to the hall by a glass lobby.
    ring = [(-15.04, -1.2), (9.4, -1.2), (9.4, 11.94), (-15.87, 11.94), (-15.87, 2.64), (-15.04, 2.64)]
    m.prism(ring, FOOT, 5.65, NEW, cap=False)
    m.prism(ring, 5.65, 10.05, PANEL, cap=False)
    m.cap(ring, 9.7, ROOF)
    coping(m, ring, 9.7, 10.08, "a09b94")
    walls = m.walls(ring)
    north, west, lobby = walls[2], walls[3], walls[5]
    s = lobby.length-1.95
    lobby.panel(s, 1.6, 3.5, 7.9, SKY, .06)
    lobby.panel(s, 1.7, 2.1, 2.35, LAMP, .1)
    for z in (4.15, 5.2, 7.3, 9.35):
        lobby.panel(s, z, 3.5, .14, BRONZE, .15)
    if m.detail:
        for d in (-1.7, -1.05, 0, 1.05, 1.7):
            lobby.panel(s+d, 1.6, .1, 7.8 if abs(d) != 0 else 2.5, BRONZE, .17)
    # West ribbon, with three slots cut in the stone below.
    for a, w, n in ((2.75, 4.7, 3), (7.35, 3.1, 2)):
        for j in range(n):
            opening(west, a+w*((j+.5)/n-.5), 6.7, w/n, 2, (4, j, n), None, SKY, 2)
    for i, a in enumerate((2.45, 6.05, 7.55)):
        west.panel(a, 1.4, .76, 1.4, PANEL, .06)
        opening(west, a, 2.85, .76, 2.05, (1, i, 5), None, SKY, 1)
    # The rear ribbon runs west to east above the terrace and lower roof.
    n = 13
    for j in range(n):
        if j != 7:
            opening(north, north.length*(j+.5)/n, 6.95, north.length/n-.02, 1.9, (4, j, 7), None, SKY, 2)
    if m.detail:
        for f in (north, west):
            for z in (6.3, 9.25):
                f.panel(f.length/2, z, f.length, .045, "6b6660", .03)

    # Single-storey wing over the lower entrance on the east slope.
    low = [(9.4, -.3), (15.9, -.3), (15.9, 4.41), (19.72, 4.41), (19.72, 22.43),
           (-3.4, 22.43), (-3.4, 11.5), (9.4, 11.5)]
    m.prism(low, FOOT, 6.7, NEW, cap=False)
    m.cap(low, 6.25, ROOF)
    coping(m, low, 6.25, 6.73, NEW)
    entry, _, east, north, patio, *_ = m.walls(low)[1:]
    L = east.length
    for a, w, count in ((3.55, 5.6, 3), (12.55, 6.3, 2)):
        east.panel(a, 2.05, w, 3.6, PANEL, .05)
        for j in range(count):
            u = a+w*((j+.5)/count-.5)
            opening(PushOut(east, .06), u, 2.95, 1.25 if count == 3 else 1.75, 1.95,
                    (1, j, count), None, SKY, 2)
    # Tall stair window between the two metal fields.
    east.panel(7.75, -2.2, 2.1, 4.2, PANEL, .05)
    east.panel(7.75, 2, 2.1, 4.1, SKY, .1)
    east.panel(4.8, -1.9, 2, 2.9, "76746f", .06)
    for z in (2, 3.35, 4.7, 6.05):
        east.panel(7.75, z, 2.1, .1, BRONZE, .15)
    if m.detail:
        for d in (-1, 0, 1):
            east.panel(7.75+d, 2, .09, 4.1, BRONZE, .16)
        for j in range(8):
            east.panel(4.8, -1.75+j*.34, 1.85, .09, "5c5a57", .1)
    north.panel(10.4, 2.05, 16.4, 3.6, PANEL, .05)
    for j in range(7):
        opening(PushOut(north, .06), 10.4+(j-3)*2.3, 2.95, 1.15, 1.95, (1, j, 8), None, SKY, 2)
    patio.panel(5.4, 2.6, 9.6, 3.2, PANEL, .05)
    for i, a in enumerate((2.6, 5.6)):
        opening(PushOut(patio, .06), a, 3.4, 1.7, 1.9, (1, i, 3), None, SKY, 2)
    patio.panel(8.7, 2.7, 2.1, 2.7, BRONZE, .1)
    patio.panel(8.7, 2.8, 1.7, 2.1, LAMP, .14)
    if m.detail:
        patio.panel(8.7, 2.8, .1, 2.1, BRONZE, .18)
    # Lower lobby and its slatted canopy in the eastern notch.
    door = entry
    door.panel(2.5, -2.3, 3.1, 3.4, SKY, .06)
    door.panel(2.5, -2.3, 1.8, 2.3, LAMP, .1)
    if m.detail:
        for d in (-1.5, -.9, 0, .9, 1.5):
            door.panel(2.5+d, -2.3, .1, 3.4, BRONZE, .15)
        door.panel(2.5, 0, 3.1, .12, BRONZE, .16)
    pergola(m, 15.95, 19.9, .15, 4.3, 1.45, [(19.6, .5, FOOT), (19.6, 4., FOOT)])
    m.light(18, 2.3, .6, 5, "ffc888")

    # Raised curved terrace behind a stone retaining wall.
    deck = [(-3.2, 11.7), (-3.2, 22.4), (-5.2, 22.4), (-9.6, 22.2), (-12, 21.4), (-14.8, 19.5),
            (-16.2, 17.8), (-17.4, 15.7), (-17.9, 13.8), (-18.2, 11.95), (-15.6, 11.7)]
    m.prism(deck, FOOT, 2.6, NEW, pavers("a5a4a5"))
    for a, b in zip(deck[1:-2], deck[2:-1]):
        f = m.wall(a, b)
        f.box(f.length/2, 2.6, f.length+.1, .4, .16, PALE, -.2)
    pergola(m, -7, -3.45, 12.1, 22.1, 5.55, [(-6.65, y, 2.6) for y in (12.6, 17.1, 21.6)])
    m.light(-5.4, 17, 5, 6, "ffc888")


def build(m):
    hall(m)
    wing(m, -26.44, WEST, False)
    wing(m, EAST, 19.82, True)
    forecourt(m)
    addition(m)
    with m.drape():
        for x, y in ((-23.5, 13.5), (24.2, 9.5), (22.5, 25)):
            lamp(m, x, y, .05, 4.1)
