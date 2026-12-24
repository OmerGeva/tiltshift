"""405 Colorado · Austin, Texas. A folded glass office volume on a terracotta garage."""
from math import hypot
from art import (
    clear_glass, curtain, edges, glass, lit_stone, metal, mirror, scale, turf, warm, washed,
)

PLACE = dict(name='405 Colorado', at=[-97.7443964, 30.2667204], angle=-17.37,
             group='building', order=92, view=[0, -2, 47, 17.85, 59, 75], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[0, -3, 107.5])

# Street level, the open garage, the sky lobby and the office floors.
CANOPY, GARAGE, DECK, TOP, ROOF = 6.9, 7.5, 47.6, 107.2, 103.6
LEVELS = 12
STOREY = (DECK-GARAGE)/LEVELS

CLAY = metal('b4593a')
RUST = metal('9b4a32')
SLAT = metal('c4694a')
SAND = 'b99673'
VOID = '453a39'
PALE = washed('d5e6e9')
STEEL = metal('87a6b3')
FRAME = metal('46565f')


def across(poly, z):
    """The horizontal chord of a planar facet at one height, left to right."""
    hits = []
    for a, b in edges(poly):
        if (a[2]-z)*(b[2]-z) < 0:
            t = (z-a[2])/(b[2]-a[2])
            hits.append((a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1]), a[2] < b[2]))
    if len(hits) != 2:
        return None
    # The outline runs anticlockwise from outside, so its left edge descends.
    left = next(h for h in hits if not h[2])
    right = next(h for h in hits if h[2])
    return left[:2], right[:2]


def facet(m, poly, paint):
    """One flat sheet of the office volume, with spandrel lines at close range."""
    for b, c in zip(poly[1:], poly[2:]):
        m.tri(poly[0], b, c, paint)
    if not m.detail:
        return
    for j in range(13):
        z = 56+4*j
        low, high = across(poly, z-.09), across(poly, z+.09)
        if not low or not high or hypot(low[0][0]-low[1][0], low[0][1]-low[1][1]) < .5:
            continue
        w, t = m.wall(*low), m.wall(*high)
        m.quad(w.pt(0, z-.09, .06), w.pt(w.length, z-.09, .06),
               t.pt(t.length, z+.09, .06), t.pt(0, z+.09, .06), STEEL)


def screen(m, wall, start, end, bays, phase, back=RUST, slat=SLAT):
    """Twelve trays of terracotta slats. Open and dense bays trade places in pairs."""
    width = (end-start)/bays
    for i in range(bays):
        s = start+width*(i+.5)
        for j in range(LEVELS):
            low = GARAGE+j*STOREY
            opened = (i+phase+(j//2) % 2) % 2 == 0
            if opened:
                wall.panel(s, low+.92, width-.34, STOREY-1.12, VOID, .05)
            if m.detail:
                for k in range(2 if opened else 3):
                    h = low+(1.42+k*.8 if opened else 1.12+k*.68)
                    wall.panel(s, h, width-.34, .2 if opened else .34, slat, .13)
    for j in range(LEVELS):
        wall.panel((start+end)/2, GARAGE+j*STOREY, end-start, .82, CLAY, .1)
    if m.detail:
        for i in range(bays+1):
            wall.box(start+width*i, GARAGE, .34, .3, DECK-GARAGE, CLAY, .12)


def shopfront(m, wall, start, end, bays, lit, doors=()):
    """Tall frameless glazing below the canopy, with a few bright rooms."""
    width = (end-start)/bays
    for i in range(bays):
        s = start+width*(i+.5)
        wall.panel(s, .12, width-.1, CANOPY-.2, warm('8c8a7c') if i in lit else glass('4f7484'), .05)
        if m.detail:
            wall.panel(start+width*i, .12, .1, CANOPY-.2, FRAME, .1)
            if i in doors:
                wall.box(s, .1, width*.86, .5, 3, metal('a8a69e'), .26)
                wall.panel(s, .2, width*.72, 2.6, glass('38505b'), .54)


def podium(m):
    west, south, east, north = -24.75, -17.55, 24.75, 17.75
    notch = 2.9
    ring = [(west+notch, south), (east, south), (east, north), (west, north),
            (west, south+notch), (west+notch, south+notch)]
    m.prism(ring, GARAGE, DECK, RUST, cap='b08d6e')
    # The glazed lobby reaches the true corner beneath the canopy.
    ground = [(west+.9, south+.9), (east, south+.9), (east, north), (west+.9, north)]
    m.prism(ground, -2.2, GARAGE, lit_stone('a9805f'), cap=False)
    s, e, n, w = m.walls(ground)
    shopfront(m, s, .3, 25.8, 11, (1, 2, 4, 8), (6,))
    shopfront(m, s, 28.2, 46.2, 7, (1, 5), (3,))
    shopfront(m, w, w.length-21.5, w.length-.3, 9, (3, 5, 6), (4,))
    # Vehicle opening on Colorado and a service opening on the parking lot side.
    w.panel(6.6, 0, 9.4, 5.1, VOID, .08)
    w.panel(6.6, 5.1, 10.2, .5, CLAY, .14)
    e.panel(26, 0, 7.4, 4.5, VOID, .08)
    # The soffit of the overhanging trays, visible from the footway.
    m.quad((west, south, GARAGE), (west, north, GARAGE), (west+.9, north, GARAGE),
           (west+.9, south, GARAGE), 'd9d5ca')
    m.quad((west, south, GARAGE), (west+.9, south+.9, GARAGE), (east, south+.9, GARAGE),
           (east, south, GARAGE), 'd9d5ca')

    front, side, back, left, a, b = m.walls(ring)
    lift = 15.2                       # distance along the south front to the lift shaft
    screen(m, front, .2, lift, 5, 0)
    screen(m, front, lift+6, front.length-.2, 9, 1)
    screen(m, side, .2, side.length-.2, 11, 0)
    screen(m, left, 7.1, left.length-.2, 8, 1)
    # Sandy slatted stair at the north end of Colorado.
    left.panel(3.55, GARAGE, 7, DECK-GARAGE, SAND, .06)
    for j in range(LEVELS*3 if m.detail else 0):
        left.panel(3.55, GARAGE+.5+j*STOREY/3, 6.7, .3, '806650', .1)
    for z in (GARAGE, GARAGE+STOREY*4, GARAGE+STOREY*8):
        left.panel(3.55, z, 7.1, .9, CLAY, .14)
    # Plain party side facing its close neighbour.
    for j in range(0, LEVELS, 1 if m.detail else 2):
        back.panel(back.length/2, GARAGE+j*STOREY, back.length, .5, CLAY, .06)
    for f in (a, b):
        f.panel(f.length/2, GARAGE, f.length, DECK-GARAGE, SAND, .05)
        for j in range(1, LEVELS if m.detail else 1):
            f.panel(f.length/2, GARAGE+j*STOREY, f.length, .12, '8d7059', .09)

    # Lift cars climb a glass slot below the point of the fold.
    c = lift+3
    front.panel(c, GARAGE, 5.7, DECK-GARAGE, glass('4c7888'), .14)
    for j in range(LEVELS):
        z = GARAGE+j*STOREY
        front.panel(c, z, 5.7, .3, CLAY, .2)
        if j in (2, 7, 10):
            front.panel(c-1.4+(j % 3)*.9, z+.5, 1.5, 2.3, warm('9a937e'), .18)
    if m.detail:
        for u in (-2.85, -.95, .95, 2.85):
            front.panel(c+u, GARAGE, .14, DECK-GARAGE, STEEL, .24)

    # A thin canopy turns the corner. A glazed lantern stands in the notch.
    pale = lit_stone('c9cfce')
    m.box(-11.4, south-.65, CANOPY, 28.5, 2.9, .5, pale)
    m.box(west-.05, -5.3, CANOPY, 2.5, 21.4, .5, pale)
    m.box(14.2, south-.3, 5.4, 19, 2, .35, CLAY)
    m.prism([(west+.3, south+.3), (west+2.6, south+.3), (west+2.6, south+2.6), (west+.3, south+2.6)],
            GARAGE, GARAGE+3.1, glass('86a6ae'), cap=STEEL,
            roof=[(west+.6, south+.6), (west+2.4, south+.6), (west+2.4, south+2.4), (west+.6, south+2.4)])
    for x in (-21, -14, -7, 0):
        m.light(x, south-1, 6.6, 5.5, 'ffcf94')
    for y in (-11, -3):
        m.light(west-.6, y, 6.6, 5.5, 'ffcf94')
    if m.detail:
        for x in (9, 14, 19):
            m.light(x, south-.7, 5.1, 3.6, 'ffbd76')


def lobby(m):
    """The recessed fourteenth floor, planted outdoors and glazed within."""
    room = [(-19.4, -11.6), (19.6, -11.6), (19.6, 8), (-19.4, 8)]
    m.sides(room, DECK, room, 53.8, curtain('4d6d78'))
    for x, y in ((-20.8, -14.2), (-11.2, -14.6), (7.2, -14.6), (20.9, -14.2), (21.6, 4.5), (-21.6, 4.5)):
        m.box(x, y, DECK, 1.25, 1.25, 5.9, 'a59d92', top=False, bottom=False)
    # Glass balustrade above the clay parapet.
    for a, b in (((-21.8, -17.4), (-9.4, -17.4)), ((-.9, -17.4), (24.6, -17.4)),
                 ((24.6, -17.4), (24.6, 17.6)), ((-24.6, 17.6), (-24.6, -14.6))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .3, .35, CLAY)
        if m.detail:
            w.panel(w.length/2, DECK+.35, w.length, .95, clear_glass('a8d2dc'), 0)
            w.box(w.length/2, DECK+1.28, w.length, .07, .07, FRAME)
    for x, w in ((-15.4, 6.5), (4.4, 5.2), (14.6, 7.4)):
        m.box(x, -16.2, DECK, w, 1.1, .8, '53636b', top=turf('65904f'), bottom=False)
        if m.detail:
            for k in range(3):
                m.tree(x+(k-1)*w*.32, -16.2, DECK+.7, 2.1, 'palm')
    # The lift slot continues through the terrace to meet the crystal.
    m.box(-3.65, -15.4, DECK, 5.7, 4.2, 4.3, glass('6d9aa8'), top=False, bottom=False)
    if m.detail:
        for u in (-6.5, -4.6, -2.7, -.8):
            m.box(u, -17.52, DECK, .12, .1, 4.1, STEEL, top=False, bottom=False)
        for x in (-16, -10, 6, 14):
            m.light(x, -13.2, 52, 5, 'ffbf7d')


def crystal(m):
    """Two flat sheets split by a tapering cleft that deepens towards the roof."""
    y, back, mid = -18.0, 7.6, 72
    swb, sw, swt = (-24.6, y, 53.8), (-25.4, y, mid), (-24.1, y, TOP)
    seb, se, set_ = (24.5, y, 53.1), (25.4, y, mid), (23.1, y, TOP)
    nwb, nw, nwt = (-24.6, back, 53.8), (-25.4, back, mid), (-24.1, back, TOP)
    neb, ne, net = (24.5, back, 53.1), (25.4, back, mid), (23.1, back, TOP)
    tip = (-3.6, y, 51.2)
    fold, rim = (-4.9, -13.4, TOP), (2.7, y, TOP)
    blue, bright, deep = mirror('4a90ae'), mirror('6db4cc'), mirror('123f5b')
    facet(m, [tip, swt, sw, swb], blue)
    facet(m, [tip, fold, swt], bright)
    facet(m, [tip, rim, fold], deep)
    facet(m, [tip, seb, se, set_, rim], blue)
    facet(m, [seb, neb, ne, se], blue)
    facet(m, [se, ne, net, set_], bright)
    facet(m, [nwb, swb, sw, nw], blue)
    facet(m, [nw, sw, swt, nwt], bright)
    # The back of the glass volume shows beside the narrower core.
    facet(m, [neb, nwb, nw, ne], deep)
    facet(m, [ne, nw, nwt, net], deep)
    wood = lit_stone('b9793f')
    for a, b in ((swb, nwb), (nwb, neb), (neb, seb)):
        m.tri(tip, a, b, wood)

    for a, b in ((tip, swt), (tip, rim)):
        m.beam(a, b, .19, PALE, 4)
    for a, b in ((tip, fold), (swb, sw), (sw, swt), (seb, se), (se, set_)):
        m.beam(a, b, .1, STEEL, 4)
    for a, b in ((swb, tip), (tip, seb), (seb, neb), (nwb, swb)):
        m.beam(a, b, .16, FRAME, 4)

    # Tall parapets hide a white roof and its plant.
    crown = [p[:2] for p in (swt, fold, rim, set_, net, nwt)]
    inner = scale(crown, .975, 0, -5)
    m.cap(crown, TOP, STEEL, holes=[inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, 'a4b3b8')
    m.cap(inner, ROOF, 'e8e9e3')
    m.box(-7.5, 1.2, ROOF, 9.2, 5.2, 2.5, metal('9aa9ad'))
    for x in (-9.8, -5.2):
        m.column(x, 1.2, ROOF+2.5, 1.85, .35, '4d5b63', 14 if m.detail else 8)
        if m.detail:
            m.column(x, 1.2, ROOF+2.85, .6, .16, 'b9c4c6', 8)
    for x, v, w, d, h in ((4.5, 1.6, 6.2, 3.2, 1.9), (14.2, .2, 5, 6.4, 1.5), (7.4, -6.3, 6.4, 2.6, 1.2),
                          (-16.6, -4.4, 4.2, 3, 1.3)):
        m.box(x, v, ROOF, w, d, h, 'b7bfc0', bottom=False)
        if m.detail:
            for k in range(3):
                m.box(x+(k-1)*w*.29, v, ROOF+h, w*.17, d*.7, .12, '66747b', bottom=False)
    if m.detail:
        # Bracing lines of the roof screen follow the cleft in plan.
        m.edge(scale(crown, .87, 0, -5), ROOF+.32, .1, 'a9b1b2', 4)
        for p, q in zip(inner, scale(crown, .87, 0, -5)):
            m.beam((*p, TOP-1), (*q, ROOF+.3), .09, 'a9b1b2', 4)


def core(m):
    """Lift and stair spine on the north, with clay ledges in both recesses."""
    plan = [(-20.6, 7.6), (20.4, 7.6), (20.4, 17.9), (-20.6, 17.9)]
    skin = metal('71899a')
    m.prism(plan, DECK, 106.7, skin, cap='e6e6e0')
    walls = m.walls(plan)
    for f in (walls[1], walls[3]):
        f.panel(f.length*.5, 53.8, 7.2, 50, mirror('3f7892'), .08)
    north = walls[2]
    for s in (6.2, 34.8):
        north.panel(s, 53.8, 7.4, 50, mirror('3f7892'), .08)
    if m.detail:
        for j in range(12):
            north.panel(north.length/2, 56+4*j, north.length, .16, FRAME, .12)
    inner = scale(plan, .95, 0, 12.7)
    for a, b in zip(edges(plan), edges(inner)):
        w, t = m.wall(*a), m.wall(*b)
        m.quad(w.pt(0, 107.49), w.pt(w.length, 107.49), t.pt(t.length, 107.49), t.pt(0, 107.49), 'dfe3df')
        w.panel(w.length/2, 106.6, w.length, .89, 'cfd6d5', .035)
        m.quad(t.pt(t.length, 106.7), t.pt(0, 106.7), t.pt(0, 107.49), t.pt(t.length, 107.49), 'b9c2c2')
    m.box(9, 12.6, 106.7, 5.2, 3, .55, 'a8b2b4', bottom=False)
    for j in range(6):
        z = 58+8*j
        m.box(22.25, 12.9, z, 3.5, 9.2, .7, CLAY)
        m.box(-22.5, 12.9, z, 3.5, 9.2, .7, CLAY)


def street(m):
    """Young oaks in the widened footways, placed by eye from the photos."""
    for i in range(7):
        m.tree(-20+6.1*i, -22.7, 0, 5.4+(i*5) % 3*.4, 'oak')
    for i in range(4):
        m.tree(-27.3, -12+6.4*i, 0, 5.5+(i*2) % 3*.4, 'oak')


def build(m):
    with m.drape():
        street(m)
    podium(m)
    lobby(m)
    crystal(m)
    core(m)
