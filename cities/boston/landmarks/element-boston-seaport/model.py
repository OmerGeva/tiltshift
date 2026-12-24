"""Element Boston Seaport · 391-395 D Street, Boston.

Local +x runs northeast along D Street and +y faces D Street. Two six-storey
wings and a D Street bar surround a low podium with an open garden court.
"""
from art import glass, lit, metal, pavers, turf, warm, window

PLACE = dict(name="Element Boston Seaport", at=[-71.0453898, 42.3429361], angle=48.82,
             group="building", order=90, view=[2, 0, 9, 18.45, 57, 264], detail=60,
             anchor=[24, 8, 25], replace=[[0, 0, 6, 6]],
             clear=[[0, -1.5, 63.4, 43.4]])

ROOF = 21.4
BASE = 5.2           # top of the street floor
RISE = 3.2           # five guest floors
RING = [(-31.9, -20), (-25.2, -20), (-25.2, -22.4), (-16, -22.4), (-16, 3.4), (15.5, 3.4),
        (15.5, -23.2), (26.9, -23.2), (26.9, -20), (31.5, -20), (31.5, 19.3), (-31.9, 19.3)]

CREAM = "d9d3c7"
SEAM = "bfb9ae"
DARK = metal("4a4852")
SLATE = metal("565e69")
RIB = metal("737c87")
BROWN = metal("6d5750")
WHITE = "efede7"
GREEN = "86a844"
MEMBRANE = "e9e8e3"
COPING = metal("5c5e65")
EQUIP = metal("b9bdbd")
DUCT = metal("d0d3d2")
PANE = glass("67909b")
LOW = glass("9cc3c3")
ROOM = window("bdb8a0")
SHOP = glass("4e6266")
SHOPLIT = warm("c4a47c")


def occupied(face, floor, bay):
    """A steady scatter of lit rooms, shared by both detail levels."""
    return (face*37+floor*floor*11+floor*23+bay*bay*7+bay*31) % 17 < 3


def pane(m, wall, key, floor, bay, s, w, out=.05, green=0):
    """One room window with a paler vent light below the main sash."""
    z = BASE+floor*RISE+.55
    room = ROOM if occupied(key, floor, bay) else PANE
    if m.detail:
        wall.panel(s, z+.52, w, 1.73, room, out)
        wall.panel(s, z, w, .52, LOW, out)
        wall.panel(s+w/2+.05, z, .12, 2.25, "e4e5e1", out+.03)
        if green:
            wall.panel(s+green*(w/2+.16), z-.05, .22, 2.35, GREEN, out+.05)
            wall.panel(s, z+2.25, w, .1, GREEN, out+.05)
    else:
        wall.panel(s, z, w, 2.25, room, out)


def bay_box(m, wall, key, bay, s, w, low, high, deep=.38):
    """Dark projecting surround joining several floors of wide windows."""
    z = BASE+low*RISE+.12
    top = ROOF-.05 if high == 5 else BASE+high*RISE+.12
    wall.box(s, z, w, deep*2, top-z, DARK)
    for f in range(low, high):
        pane(m, wall, key, f, bay, s, w-.85, deep+.04, -1 if bay % 2 else 1)


def stacks(m, wall, key, columns, w=1.2):
    """Narrow windows as (position, floors)."""
    for bay, (s, floors) in enumerate(columns):
        for f in floors:
            pane(m, wall, key, f, bay+20, s, w)


def joints(m, wall, spans):
    if m.detail:
        for f in range(6):
            for a, b in spans:
                wall.panel((a+b)/2, BASE+f*RISE-.04, b-a, .07, SEAM, .02)


def ribbed(m, wall, top=ROOF, low=.5):
    """Horizontally corrugated siding."""
    wall.panel(wall.length/2, low, wall.length, top-low, SLATE, .02)
    if m.detail:
        n = round((top-low)/.8)
        for i in range(n):
            wall.panel(wall.length/2, low+(i+.5)*(top-low)/n, wall.length, .3, RIB, .06)


def storefront(m, wall, key, a, b, z, h, n, out=.06):
    step = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*step
        wall.panel(s, z, step-.14, h, SHOPLIT if (i*5+key) % 7 < 3 else SHOP, out)
        if m.detail:
            wall.panel(a+i*step, z, .14, h, DARK, out+.03)
            wall.panel(s, z+h*.74, step, .09, DARK, out+.03)


def entrance_front(m, w):
    """Northeast side, facing the drive shared with the taller hotel."""
    allf, k = range(5), 1
    joints(m, w, [(0, 5.6), (16.9, 35.8)])
    # South bay
    bay_box(m, w, k, 0, 2.75, 3.2, 0, 3)
    stacks(m, w, k, [(1.7, (3, 4)), (3.8, (3, 4))])
    for s in (1.7, 3.8):
        w.panel(s, 1.1, 1.25, 2.6, PANE)
    # Dark field above the entrance portal
    w.panel(11.25, 11.6, 11.3, ROOF-11.6, DARK, .03)
    cols = (6.9, 8.95, 12.8, 15)
    stacks(m, w, k+1, [(s, (2, 3, 4)) for s in cols])
    # White portal: one pier reaches the ground, the other folds into the canopy
    w.panel(11.8, BASE, 11.8, 6, BROWN, .22)
    for bay, s in enumerate(cols):
        for f in (0, 1):
            pane(m, w, k+2, f, bay, s+.3, 1.2, .28)
    w.box(5.45, 0, .9, 2.4, 11.9, WHITE)
    w.box(11.85, 11.05, 11.9, 2.4, .85, WHITE)
    w.box(18.25, 4.6, .9, 2.4, 7.3, WHITE)
    w.panel(11.85, 10.9, 11.6, .12, lit("ffe2ad"), .95)
    w.panel(6, BASE, .1, 5.7, lit("ffe2ad"), .95)
    # Lobby, recessed fascia and a blank marquee over the doors
    storefront(m, w, 2, 6.2, 35, .35, 3.75, 14)
    w.panel(20.6, 4.1, 29, 1.05, BROWN, .08)
    w.box(9.4, 3.85, 3.6, 3.8, .3, DUCT)
    if m.detail:
        for s in (7.8, 11):
            w.box(s, 0, .16, .16, 3.85, DUCT, 1.7)
        for s in (8.5, 13, 17, 22, 27, 32):
            m.light(*w.xy(s, .9), 3.7, 4, "ffc27a", True)
    # Staggered window bays, then paired rooms towards D Street
    bay_box(m, w, k, 1, 20.5, 3.9, 1, 4)
    bay_box(m, w, k, 2, 24.5, 3.9, 2, 5)
    stacks(m, w, k+3, [(19.5, (0, 4)), (21.5, (0, 4)), (23.5, (0, 1)), (25.5, (0, 1)),
                       (28.4, allf), (31.4, allf), (34, (1, 3))])


def corner(m, x0, x1, y0, y1):
    """Glazed north corner with dark floor bands wrapping both streets."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    z = BASE+.12
    m.prism(ring, z, ROOF-.05, DARK, cap=DARK, bottom=True)
    faces = m.walls(ring)
    for f in range(5):
        for wall, key in ((faces[1], 9), (faces[2], 10)):
            q = BASE+f*RISE+.75
            tint = ROOM if occupied(key, f, 2) else LOW
            wall.panel(wall.length/2, q, wall.length-.3, 2.15, tint, .04)
            if m.detail and wall.length > 3:
                wall.panel(wall.length*.55, q, .12, 2.15, DARK, .07)


def street_front(m, w):
    """D Street. Four full-height bays break up the cream panels."""
    k, allf = 5, range(5)
    strips = (12.1, 25, 35, 51.1)
    edges = [1.8, *[e for s in strips for e in (s-1.55, s+1.55)], 63.4]
    joints(m, w, list(zip(edges[::2], edges[1::2])))
    for bay, s in enumerate(strips):
        bay_box(m, w, k, bay, s, 3.1, 0, 5)
    for bay, s in enumerate((5.7, 15.7, 21.9, 31.7, 47.8, 56.7)):
        bay_box(m, w, k+1, bay+3, s, 3, 1, 4, .28)
    pair = (0, 4)
    stacks(m, w, k+2, [(4.9, pair), (6.7, pair), (9, allf), (14.8, pair), (16.6, pair),
                       (18.8, allf), (21, pair), (22.8, pair), (28.5, allf), (30.8, pair),
                       (32.6, pair), (38.3, allf), (40.5, allf), (43.8, allf), (46.9, pair),
                       (48.7, pair), (55.8, pair), (57.6, pair), (60.8, allf)])
    storefront(m, w, 4, 1, 18.5, .35, 3.75, 8)
    w.panel(9.6, 4.1, 17.8, .7, BROWN, .08)
    for i in range(12):
        w.panel(21.5+i*3.5, 1, 1.9, 2.8, SHOPLIT if i in (3, 8) else SHOP)


def side_front(m, w):
    """Southwest side. Its bay positions are an estimate from the other fronts."""
    k, allf = 11, range(5)
    joints(m, w, [(0, 10.4), (13.6, 26.4), (29.6, 39.3)])
    for bay, s in enumerate((12, 28)):
        bay_box(m, w, k, bay, s, 3.1, 0, 5)
    for bay, s in enumerate((7.6, 23)):
        bay_box(m, w, k+1, bay+3, s, 3, 1, 4, .28)
    stacks(m, w, k+2, [(1.8, allf), (4.2, allf), (6.8, (0, 4)), (8.6, (0, 4)), (15.6, allf),
                       (18, allf), (22.2, (0, 4)), (24, (0, 4)), (31.4, allf), (34, allf), (37, allf)])
    for i in range(10):
        w.panel(2.5+i*3.8, 1, 1.7, 2.6, SHOPLIT if i == 6 else SHOP)


def court_front(m, w, key, low, n):
    ribbed(m, w, low=low)
    for i in range(n):
        for f in range(1, 5):
            pane(m, w, key, f, i, (i+.5)*w.length/n, 1.45, .09)


def podium(m):
    """Single-storey link, with a notch for the garden court."""
    z = 6.5
    ring = [(-16, -20.5), (-.4, -20.5), (-.4, -4), (9, -4), (9, -20.5), (15.5, -20.5),
            (15.5, 3.4), (-16, 3.4)]
    m.prism(ring, -.7, z, SLATE, cap=MEMBRANE)
    walls = m.walls(ring)
    for i in (1, 2, 3):
        storefront(m, walls[i], i, .6, walls[i].length-.6, .4, 3.4, round(walls[i].length/2.6))
    storefront(m, walls[0], 1, 1, 14.6, 1, 3, 5)
    # Low screen around the rooftop unit
    for x, y, w, d in ((-7.25, -.15, 8.1, .45), (-11.1, -2.9, .45, 5.6), (-3.45, -2.9, .45, 5.6)):
        m.box(x, y, z, w, d, 1.7, SLATE, bottom=False)
    m.box(-6.95, -2.8, z, 3.8, 2.3, 1.7, EQUIP, bottom=False)
    m.quad((-.4, -20.5, .1), (9, -20.5, .1), (9, -4, .1), (-.4, -4, .1), pavers("c5bba9"))
    m.box(4.3, -20.6, 0, 9.4, .16, 2.3, DARK, bottom=False)
    if m.detail:
        m.box(4.3, -4.9, .1, 8.4, 1, .6, SLATE, top=turf("6d9450"), bottom=False)
        m.box(.5, -13, .1, 1, 11, .6, SLATE, top=turf("6d9450"), bottom=False)
        m.box(6, -12.5, .1, 1.5, 3, .55, SLATE, top=lit("ffb45e"), bottom=False)
        for x, y in ((3.2, -9), (3.2, -12.5), (3.2, -16), (7.3, -8), (7.3, -17)):
            m.box(x, y, .1, 1.4, 1.4, .5, "a58c6e", bottom=False)
        for x in (1.2, 7.2):
            m.tree(x, -5, .7, 3.8, "birch")
        m.light(5, -12.5, 1.2, 5, "ffb968")


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, EQUIP, 10, cap="4c5357")
    if m.detail:
        for a, b in ((r*.8, .16), (.16, r*.8)):
            m.box(x, y, z+.52, a*2, b*2, .06, DUCT, bottom=False)


def rooftop(m):
    m.cap(RING, ROOF, MEMBRANE)
    # Dark metal edge, kept low as the roof is almost flush with the walls
    for w in m.walls(RING):
        w.box(w.length/2, ROOF, w.length, .32, .22, COPING, -.12)
    # Screens beside the court
    m.box(15.9, -.85, ROOF, .7, 14.3, 2, SLATE, bottom=False)
    m.box(-16.2, -.75, ROOF, .6, 13.5, 2, SLATE, bottom=False)
    # Stair head and air handlers
    m.box(21.05, 6.6, ROOF, 3.4, 6.4, 2.8, WHITE, top=MEMBRANE, bottom=False)
    m.box(19.45, -3.9, ROOF, 2, 4.3, 2.3, EQUIP, bottom=False)
    m.box(-20.45, -4, ROOF, 2.8, 4.3, 2, EQUIP, bottom=False)
    m.box(-23.75, -4.45, ROOF, 2.7, 1.7, 2.8, EQUIP, bottom=False)
    for x, y in ((23.4, -1.4), (-23.2, -7)):
        m.box(x, y, ROOF, 1.3, 3.6, 1.3, DUCT, bottom=False)
        m.box((x+(19.5 if x > 0 else -20.5))/2, y+.9, ROOF+.3, 3, 1.1, 1.1, DUCT)
    fan(m, 19.45, -5, ROOF+2.3, .7)
    fan(m, -20.45, -3, ROOF+2, .7)
    # Open-topped plant enclosure on the southwest wing
    top = 25.7
    for x, y, w, d in ((-25, -15, .45, 14.8), (-16.25, -15, .5, 14.8),
                       (-20.6, -7.8, 8.3, .45), (-20.6, -22.2, 8.3, .45)):
        m.box(x, y, ROOF, w, d, top-ROOF, SLATE, bottom=False)
    if m.detail:
        for w in m.walls([(-25.23, -22.43), (-16, -22.43), (-16, -7.57), (-25.23, -7.57)]):
            for i in range(5):
                w.panel(w.length/2, ROOF+.4+i*.8, w.length, .3, RIB, .04)
    m.box(-19.5, -20.4, ROOF, 6, 3.1, top-ROOF, SLATE, top=MEMBRANE, bottom=False)
    m.box(-20.65, -11.9, ROOF, 5.2, 2.2, 27.1-ROOF, EQUIP, bottom=False)
    m.box(-20.8, -15.9, ROOF, 6.2, 4.2, 2.6, EQUIP, bottom=False)
    fan(m, -22.3, -15.9, ROOF+2.6, 1.3)
    fan(m, -19.3, -15.9, ROOF+2.6, 1.3)
    if m.detail:
        for x, y in ((29.4, 12), (-28, 16.4), (-29.6, -12), (12, 16.8), (28.6, -8)):
            m.box(x, y, ROOF, .8, .8, .45, DUCT, bottom=False)
        # Supports for the long service line behind the court
        for i in range(12):
            m.box(-14.5+i*2.6, 8.1, ROOF, .28, .28, .35, COPING, bottom=False)
        m.box(-.2, 8.1, ROOF+.35, 29.5, .14, .12, DUCT, bottom=False)


def build(m):
    m.prism(RING, -.7, ROOF, CREAM, cap=False)
    walls = m.walls(RING)
    for w in walls:
        if w.length > 3 and w not in walls[3:6]:
            w.panel(w.length/2, -.7, w.length, 1.15, COPING, .04)
    for i in (1, 2, 6, 7):
        ribbed(m, walls[i])
    court_front(m, walls[3], 14, 6.5, 6)
    court_front(m, walls[4], 15, 6.5, 8)
    court_front(m, walls[5], 16, 6.5, 6)
    # Short returns that run past the podium front
    walls[3].panel(.95, -.7, 1.9, 7.2, SLATE, .02)
    walls[5].panel(25.25, -.7, 2.7, 7.2, SLATE, .02)
    # Stair and corridor windows in the ribbed end walls
    for key, i in ((17, 2), (18, 6)):
        for f in range(5):
            pane(m, walls[i], key, f, 0, walls[i].length/2, 1, .1)
    joints(m, walls[0], [(0, 6.7)])
    joints(m, walls[8], [(0, 4.6)])
    entrance_front(m, walls[9])
    street_front(m, walls[10])
    side_front(m, walls[11])
    corner(m, 29.6, 31.9, 15.9, 19.7)
    # Thin canopy folding round the north corner
    ring = [(31.4, -1.3), (33.5, -1.3), (33.5, 21.2), (13.5, 21.2), (13.5, 19.2), (31.4, 19.2)]
    m.prism(ring, 4.75, 5.3, WHITE, bottom=True)
    podium(m)
    rooftop(m)
