"""1111 Lincoln Road, Miami Beach. An open stack of thin concrete decks."""
import numpy as np
import mapbox_earcut as earcut
from art import edges, glass, leaf, lit_stone, metal, rectangle, warm, washed, water

PLACE = dict(name="1111 Lincoln Road", at=[-80.1408177, 25.7907895], angle=1.655,
             group="attraction", view=[0, 0, 19, 18.95, 69, 58], detail=72,
             anchor=[0, 0, 42.4],
             replace=[[(-25.9, -24.9), (24.1, -24.9), (24.1, 24.8), (-25.9, 24.8)]],
             lot=dict(ground=[-27.3, -27.2, 25.0, 25.7], surface="plaza"))

DECK = "c3c0b8"
EDGE = "e6e3da"
ROOF = "efeee9"
CONCRETE = "cfcbc1"
SOFFIT = lit_stone("cdc7ba")
FRAME = metal("e3e6e5")
CABLE = metal("a9b0b2")
PANE = glass("5d7680")
DARK = glass("38444b")
SHADE = glass("4c5259")
ROOM = warm("bfae90")
SCONCE = washed("ffe2ad")
WOOD = "9a6b45"
GREEN = leaf("6f8d54")
CAR = ("d9dcdd", "3a3f45", "8f979c", "a63a33", "42597a", "f0efea", "24272b")

# West and south edges come from the laser returns. Lower decks alternate:
# one steps out to the south, the next to the north.
WEST, EAST = -25.92, 23.95
OUT_N, IN_N, OUT_S, IN_S = 24.8, 23.0, -24.9, -23.1
FIRST = 5.4
UPPER = [(12.7, IN_S, OUT_N), (15.4, OUT_S, IN_N), (18.2, IN_S, OUT_N),
         (24.95, OUT_S, IN_N), (27.7, IN_S, OUT_N)]
FLOORS = [FIRST]+[z for z, *_ in UPPER]
UNDER = .44
WELL = (-15.0, -6.4, 7.9, 4.6)

# Long garden opening, wide to the west and tapering toward the stair tower.
GARDEN = [(-18.7, -6.9), (19.7, -6.9), (21.0, -5.9), (21.3, -4.2), (20.6, -2.2), (19.0, -1.1),
          (15.4, -.4), (9.0, .1), (3.0, .7), (-2.1, 1.7), (-7.1, 2.7), (-16.0, 4.3),
          (-18.6, 4.3), (-20.0, 3.0), (-20.2, -5.2)]
MEZZ = 34.4


def flat(m, ring, z, tint, holes=(), up=True):
    """Triangulate a level face and give it one definite direction."""
    pts = list(ring)+[p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    cells = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3)
    for i, j, k in cells:
        a, b, c = pts[i], pts[j], pts[k]
        turn = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if (turn > 0) != up:
            b, c = c, b
        m.tri((*a, z), (*b, z), (*c, z), tint)


def corners(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def deck(m, w, s, e, n, z, hole=None):
    """A knife edge at the rim, with the soffit falling to full depth inside."""
    rim, core = corners(w, s, e, n), corners(w+1.4, s+1.4, e-1.4, n-1.4)
    holes = [corners(*hole)] if hole else []
    flat(m, rim, z, DECK, holes)
    m.sides(rim, z-.17, rim, z, EDGE)
    m.sides(core, z-UNDER, rim, z-.17, SOFFIT)
    flat(m, core, z-UNDER, SOFFIT, holes, up=False)
    if hole:
        m.sides(holes[0][::-1], z-UNDER, holes[0][::-1], z, EDGE)


def blade(m, x0, y0, z0, x1, y1, z1, foot, head):
    """A tapering slab used as a column. It can lean and flare."""
    m.sides(rectangle(x0, y0, *foot), z0, rectangle(x1, y1, *head), z1, CONCRETE)


def columns(m, i, z, top):
    """One story of the perimeter. Tall stories lean and flare the most."""
    tall = top-z > 5
    lean = {0: -1.1, 3: 1.1, 5: 1.9}.get(i, .35)
    head = top-(.3 if i == 5 else UNDER-.04)
    lamps = []
    thin = [(.95, .5), (.95, .5)]
    # Alton Road, from north to south.
    west = {
        0: [(17.4, 17.0, (1.0, 1.7), (1.0, 3.1)), (8, 8, *thin), (0, 0, *thin), (-7.9, -7.9, *thin),
            (-18.0, -17.2, (1.0, 5.0), (1.0, 2.1))],
        3: [(17.4, 17.1, (1.0, 2.7), (1.0, 1.5)), (9.0, 9.0, *thin), (-7.1, -7.1, *thin),
            (-17.6, -17.6, (1.0, 1.7), (1.0, 3.1))],
        5: [(17.2, 18.6, (1.0, 1.5), (1.0, 1.7)), (8, 8, *thin), (0, 0, (1.0, 2.2), (1.0, 4.9)),
            (-7.9, -7.9, *thin), (-17.4, -17.9, (1.0, 1.9), (1.0, 3.3))],
    }.get(i, [(17.4, 17.4, (1.0, 1.9), (1.0, 1.9)), (8, 8, (1.0, 1.5), (1.0, 2.5)),
              (-7.9, -7.9, (1.0, 1.5), (1.0, 2.5)), (-17.5, -17.5, (1.0, 1.9), (1.0, 2.2))])
    for a, b, f, h in west:
        blade(m, -21.2, a, z, -21.2-lean, b, head, f, h)
        lamps.append((-21.9, a, 0))
    if i == 0:                       # split leg at the north corner
        blade(m, -21.2, 21.0, z, -21.2, 18.0, head, (1.0, .8), (1.0, 1.0))
    # Lincoln Road and the service side. Blades alternate with wedges.
    for side in (-1, 1):
        for k, x in enumerate((-13.2, -5.0, 3.2, 11.4, 19.4)):
            # The entry ramp takes the northeast edge of the first deck.
            y = 16.3 if i == 0 and side > 0 and x > 2 else side*19.0
            wide = (k+i+(side > 0)) % 2 == 0
            f, h = ((1.5, .9), (2.9, .9)) if wide else ((.75, 1.2), (.75, 1.2))
            if not tall and not wide:
                continue
            blade(m, x, y, z, x+(.5 if wide else 0), y+side*lean, head, f, h)
            lamps.append((x, y+side*.75, 1))
    # The side toward the older office building stays plainer.
    for y in (-10.5, 0, 10.5):
        blade(m, 20.6, y, z, 20.6, y, head, (.7, 1.3), (.7, 1.9))
    if m.detail:
        for x, y in ((-12.5, 11.0), (-1.5, 11.0), (-12.5, -11.0), (-1.5, -11.0), (10.5, -11.0), (10.5, 11.0)):
            blade(m, x, y, z, x, y, head, (.8, .8), (.8, 1.4))
    # Indirect light spreads across the open parking floors.
    for x, y in ((-17, 12), (-17, -12), (0, -15), (15, -15), (1, 14)) if tall else ((-17, 1), (3, -16)):
        m.light(x, y, z+1.6, 8.6, "ffc77c")
    for n, (x, y, turn) in enumerate(lamps):
        if tall:
            if n % 2 == 0:
                m.light(x, y, z+3.1, 5.2, "ffd08a")
            m.box(x, y, z+2.35, *((.95, .3) if turn else (.3, .95)), .2, SCONCE)


def cars(m, i, z, s, n):
    """Generic parked cars. Stalls and colors follow a fixed pattern."""
    stalls = [(-23.3, -15.0+k*2.75, 1) for k in range(11)]
    stalls += [(-17.5+k*2.75, s+2.9, 0) for k in range(14)]
    stalls += [(-17.5+k*2.75, n-2.9, 0) for k in range(14 if i else 7)]
    for k, (x, y, turn) in enumerate(stalls):
        if (k*7+i*5+k*k) % 9 > 3 or (i == 3 and turn and -8 < y < 10):
            continue
        tint = CAR[(k*3+i) % len(CAR)]
        w, d = (4.4, 1.8) if turn else (1.8, 4.4)
        m.box(x, y, z+.24, w, d, .6, tint, bottom=False)
        f, r = rectangle(x, y, w*(.62 if turn else .9), d*(.9 if turn else .62)), \
            rectangle(x, y, w*(.4 if turn else .76), d*(.76 if turn else .4))
        m.prism(f, z+.84, z+1.42, DARK, cap=tint, roof=r)


def rails(m, w, s, e, n, z):
    ring = corners(w+.38, s+.38, e-.38, n-.38)
    for a, b in edges(ring):
        for h in (.35, .7, 1.05):
            m.wire((*a, z+h), (*b, z+h), .022, CABLE)
        for k in range(8):
            t = k/8
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.wire((x, y, z), (x, y, z+1.14), .05, CABLE)


def panes(m, a, b, z, h, n, lit, tint=PANE, frame=FRAME, bars=(.5,)):
    """Full-height glazing. Lit bays are the same in both versions."""
    face = m.wall(a, b)
    step = face.length/n
    face.panel(face.length/2, z, face.length, h, tint, 0)
    for k in range(n):
        if lit(k):
            face.panel(step*(k+.5), z+.12, step*.84, h*.46, ROOM, .05)
    if m.detail:
        for k in range(n+1):
            face.panel(step*k, z, .13, h, frame, .1)
        for t in (0, *bars, 1):
            face.panel(face.length/2, z+(h-.13)*t, face.length, .13, frame, .11)


def street(m):
    """Shops stand far behind the first deck. The Lincoln Road glass is kinked."""
    front = [(-22.4, -20.4), (-9.0, -17.4), (5.6, -20.6), (23.9, -16.9)]
    shop = [*front, (23.9, 16.9), (-22.4, 16.9)]
    top = FIRST-UNDER+.02
    m.wall(shop[3], shop[4]).panel(16.9, .05, 33.8, top-.05, CONCRETE, 0)
    m.wall(shop[4], shop[5]).panel(23.15, .05, 46.3, top-.05, CONCRETE, 0)
    for j, (a, b) in enumerate(zip(front, front[1:])):
        panes(m, a, b, .05, top-.05, 7, lambda k, j=j: (k*3+j*2) % 7 in (1, 4), bars=(.62,))
    panes(m, shop[5], shop[0], .05, top-.05, 17, lambda k: (k*5) % 17 in (2, 6, 9, 13), bars=(.62,))
    for x, y in ((-24.6, 20.6), (-24.6, -23.4), (-10, -23.6), (5, -23.6), (20, -23.6)):
        m.box(x, y, 0, .42, .42, top, CONCRETE, top=False, bottom=False)
    # First deck. Its northeast corner is open where the entry ramp climbs.
    rim = [(-26.76, -26.66), (24, -26.66), (24, 17.4), (2.2, 17.4), (2.2, 22.9), (-26.76, 22.9)]
    core = [(-25.4, -25.3), (22.6, -25.3), (22.6, 16.4), (1.2, 16.4), (1.2, 21.5), (-25.4, 21.5)]
    flat(m, rim, FIRST, DECK)
    m.sides(rim, FIRST-.17, rim, FIRST, EDGE)
    m.sides(core, FIRST-UNDER, rim, FIRST-.17, SOFFIT)
    flat(m, core, FIRST-UNDER, SOFFIT, up=False)
    a, b = (-24.5, .06), (24.0, FIRST)
    ramp = [(a[0], 17.5, a[1]), (b[0], 17.5, b[1]), (b[0], 22.8, b[1]), (a[0], 22.8, a[1])]
    m.quad(*ramp, DECK)
    m.quad(*[(x, y, max(0, z-.4)) for x, y, z in ramp[::-1]], CONCRETE)
    for y, flip in ((22.8, 1), (17.5, 0)):
        side = [(a[0], y, 0), (b[0], y, FIRST-.45), (b[0], y, FIRST+.75), (a[0], y, .8)]
        m.quad(*(side[::-1] if flip else side), EDGE)
        m.quad(*(side if flip else side[::-1]), EDGE)


def boutique(m):
    """The glass shop wedged between two decks, facing Alton Road."""
    z, h = 18.22, 6.32
    x0, x1, y0, y1 = -24.7, -13.0, -6.3, 8.2
    panes(m, (x0, y1), (x0, y0), z, h, 12, lambda k: k in (3, 5, 6, 8), tint=SHADE)
    panes(m, (x0, y0), (x1, y0), z, h, 8, lambda k: k in (2, 5))
    panes(m, (x1, y1), (x0, y1), z, h, 8, lambda k: k == 4)
    m.wall((x1, y0), (x1, y1)).panel(7.25, z, 14.5, h, CONCRETE, 0)


def tower(m):
    # Lift and stair walls rise through every deck. The top is the measured roof volume.
    m.box(11.3, 2.3, FIRST, 6.4, 4.2, 38.2-FIRST, CONCRETE, top=False, bottom=False)
    m.box(9.33, 2.3, 38.2, 2.5, 4.2, 4.15, CONCRETE, top=ROOF, bottom=False)
    if not m.detail:
        return
    w, s, e, n = WELL
    for z, top in zip(FLOORS, FLOORS[1:]):
        lane = [(w, s+.1, z), (e, s+.1, top), (e, -.4, top), (w, -.4, z)]
        m.quad(*lane, DECK)
        m.quad(*[(x, y, t-.32) for x, y, t in lane[::-1]], SOFFIT)
        for y in (s+.1, -.4):
            p = [(w, y, z-.32), (e, y, top-.32), (e, y, top+.55), (w, y, z+.55)]
            m.quad(*p, EDGE)
            m.quad(*p[::-1], EDGE)
        # Open stair, folded at a middle landing.
        mid = (z+top)/2
        for y, za, zb in ((1.2, z, mid), (3.4, top, mid)):
            f = [(-9.5, y, za), (1.5, y, zb), (1.5, y+1.7, zb), (-9.5, y+1.7, za)]
            m.quad(*f, EDGE)
            m.quad(*[(x, v, t-.24) for x, v, t in f[::-1]], CONCRETE)
        m.box(2.6, 3.15, mid-.24, 2.2, 3.9, .24, EDGE)


def penthouse(m):
    """Mezzanine home beneath the roof, open to the planted court."""
    w, s, e, n = -20.6, 5.2, 6.0, 20.6
    flat(m, corners(w, s, e, n), MEZZ, "b9aa94")
    flat(m, corners(w, s, e, n), MEZZ-.4, SOFFIT, up=False)
    m.sides(corners(w, s, e, n), MEZZ-.4, corners(w, s, e, n), MEZZ, EDGE)
    top = 37.75-MEZZ
    a, b, c, d = corners(-17.6, 6.6, 4.6, 19.0)
    panes(m, d, a, MEZZ, top, 6, lambda k: k in (1, 4), tint=DARK, frame=WOOD, bars=())
    panes(m, a, b, MEZZ, top, 9, lambda k: k in (2, 6), tint=DARK, frame=WOOD, bars=())
    panes(m, c, d, MEZZ, top, 9, lambda k: k in (1, 7), tint=DARK, frame=WOOD, bars=())
    m.wall(b, c).panel(6.2, MEZZ, 12.4, top, WOOD, 0)
    if m.detail:
        for h in (.4, .72, 1.04):
            m.wire((w+.1, n, MEZZ+h), (w+.1, s, MEZZ+h), .025, CABLE)
            m.wire((w+.1, s, MEZZ+h), (e, s, MEZZ+h), .025, CABLE)


def court(m):
    """Garden floor inside the roof opening. The northwest corner is open to the deck."""
    tray = [(-20.6, -7.6), (22.0, -7.6), (22.0, 0), (9.0, .9), (-8.0, 3.7), (-12.4, 3.7), (-13.6, -1.6), (-20.6, -1.6)]
    flat(m, tray, MEZZ, "d8d3c6")
    flat(m, tray, MEZZ-.4, SOFFIT, up=False)
    m.sides(tray, MEZZ-.4, tray, MEZZ, EDGE)
    for ring, h in (([(-20.2, -7.2), (-9.0, -7.2), (-11.6, -1.9), (-20.2, -1.9)], 1.1),
                    ([(-11.8, .3), (1.5, -.6), (1.5, .7), (-8.0, 3.2), (-11.8, 3.3)], 1.0),
                    ([(-8.4, -7.3), (20.0, -7.3), (20.0, -6.1), (-6.0, -5.7)], .8)):
        m.prism(ring, MEZZ, MEZZ+h, "b3a68f", cap=GREEN)
    m.prism([(4.0, -4.9), (17.6, -4.9), (18.8, -3.4), (17.0, -2.2), (4.0, -1.9)], MEZZ, MEZZ+.12, EDGE, cap=water("7fb9bd"))
    m.tree(-15.2, -4.3, MEZZ+1, 7.9, "oak")
    m.tree(-10.2, 1.7, MEZZ+1, 5.2, "oak")
    shrubs = [(-18.3, -5.9, 1.5, 3.6), (-12.0, -5.6, 1.6, 3.2), (-6.0, 1.7, 1.4, 1.5),
              (-1.2, .5, 1.1, 1.2), (3.0, -6.6, .8, 1.1), (-3.0, -6.4, 1.0, 1.4),
              (-7.4, -4.9, 1.7, 2.1), (8.2, -6.6, .8, 1.3), (14.0, -6.6, .8, 1.0), (-4.2, 1.2, 1.2, 1.7)]
    for k, (x, y, r, h) in enumerate(shrubs):
        m.ellipsoid(x, y, MEZZ+1+h*.4, r, r*.85, h*.62, GREEN, n=7 if m.detail else 5, rows=4 if m.detail else 3, angle=k)


def roof(m):
    rim, crest = corners(-25.8, -24.7, 25.8, 24.7), corners(-24.8, -23.7, 24.8, 23.7)
    field, core = corners(-22.2, -21.1, 22.2, 21.1), corners(-24.0, -22.9, 24.0, 22.9)
    m.sides(rim, 37.88, rim, 38.05, ROOF)
    m.sides(rim, 38.05, crest, 38.5, ROOF)
    m.sides(crest, 38.5, field, 38.27, ROOF)
    flat(m, field, 38.27, ROOF, [GARDEN])
    m.sides(core, 37.7, rim, 37.88, SOFFIT)
    flat(m, core, 37.7, SOFFIT, [GARDEN], up=False)
    m.sides(GARDEN[::-1], 37.7, GARDEN[::-1], 38.62, EDGE)
    m.sides(GARDEN, 38.27, GARDEN, 38.62, EDGE)
    # Two small wedge skylights and low roof fittings.
    for ring in ([(-20.2, 11.3), (-18.4, 12.1), (-18.6, 13.5)], [(14.4, 2.2), (17.2, 2.0), (16.9, 5.0), (15.6, 5.1)]):
        m.prism(ring, 38.27, 38.4, EDGE, cap=DARK)
    if m.detail:
        for x, y in ((-15.4, 12.3), (12.6, 3.2), (14.0, 14.6), (6.0, 17.5), (16.5, 9.0), (-3.0, -15.0)):
            m.box(x, y, 38.27, .9, .7, .6, "c9cccb", bottom=False)
        for a, b in zip(GARDEN[5:12], GARDEN[6:13]):
            m.wire((*a, 39.55), (*b, 39.55), .03, CABLE)
            m.wire((*a, 38.6), (*a, 39.55), .04, CABLE)


def build(m):
    street(m)
    for z, s, n in UPPER:
        deck(m, WEST, s, EAST, n, z, WELL if m.detail else None)
    tops = FLOORS[1:]+[38.0]
    for i, (z, top) in enumerate(zip(FLOORS, tops)):
        columns(m, i, z, top)
        if m.detail:
            s, n = (OUT_S-1.6, 22.6) if i == 0 else UPPER[i-1][1:]
            cars(m, i, z, s, n)
            if i:
                rails(m, WEST, s, EAST, n, z)
    if m.detail:
        for h in (.35, .7, 1.05):
            m.wire((-26.4, 22.5, FIRST+h), (-26.4, -26.3, FIRST+h), .022, CABLE)
            m.wire((-26.4, -26.3, FIRST+h), (23.8, -26.3, FIRST+h), .022, CABLE)
    boutique(m)
    tower(m)
    penthouse(m)
    court(m)
    roof(m)
