"""Fortune House, Brickell. A white slab tower with stacked balconies on its parking podium."""
from math import cos, pi, sqrt
from art import glass, metal, pavers, turf, warm, water

OUTLINE = [(-35.8, -26), (32.7, -26), (45.7, 6.2), (37.5, 10.6), (-13.7, 10.6),
           (-16.25, 12.4), (-16.25, 48.75), (-35.8, 48.75)]

PLACE = dict(name="Fortune House Hotel", at=[-80.1909, 25.7595], angle=-13.26,
             group="tower", order=20, anchor=[-2, -12.8, 96],
             view=[-1, -10, 41, 18.15, 60, 24], detail=80, replace=[OUTLINE],
             lot=dict(ground=[(-36.7, -31.6), (30.6, -31.6), (33.5, -26.9), (46.9, 6.6),
                              (37.8, 11.4), (-13.2, 11.4), (-15.4, 12.9), (-15.4, 49.6),
                              (-36.7, 49.6)], surface="plaza"))

DECK = 16.55            # garden deck and first residential floor
FLOORS = 23
PITCH = 2.897
ROOF = DECK + FLOORS*PITCH
PARAPET = 84.48
SOUTH, NORTH = -23.35, -2.3
SOFFIT = 5.1

WHITE = "eceeee"
TRIM = "f7f7f4"
GRAY = "babec2"
STUCCO = "a5a9ad"
SHADE = "7d8389"
RAIL = metal("dfe3e5")
GLASS = glass("3e4c57")
DOOR = glass("2f3b45")
ROOM = warm("5f6b72")
LOUVER = metal("6c7378")
SCREEN = metal("454c52")
GRAVEL = pavers("a9a69e")
CONCRETE = pavers("b7b6b0")
TILE = pavers("9b9ea0")
SLATE = pavers("6d7376")
HEDGE = turf("4f7446")
COOL = metal("a7bdb8")

# Stacks on each face, as (centre, width, wall line).
SOUTH_STACKS = [(-22.8, 4.2), (-12.6, 4.2), (8.1, 4.2), (18.6, 4.2)]
CENTRE = -2.2
NORTH_STACKS = [(-22.1, 4.4, 7.05, 1.6), (-7, 7.5, NORTH, 1.55),
                (11, 7.5, NORTH, 1.55), (22.4, 3.75, NORTH, 1.55)]
WEST_STACK = (-11.6, 2.8)
LOGGIAS = [(-21.1, -14.4), (9.85, 16.75)]
RECESS = .85


def level(i):
    return DECK + PITCH*i


def occupied(side, bay, i):
    return (side*29 + bay*17 + i*11 + bay*i*5 + i*i*3) % 37 < 6


def tower_ring():
    """Counterclockwise plan. The balcony doors sit in shallow slots."""
    pts = [(-28.8, SOUTH)]
    for x, w in SOUTH_STACKS[:2] + [(CENTRE, 3.7)] + SOUTH_STACKS[2:]:
        pts += [(x-w/2, SOUTH), (x-w/2, SOUTH+RECESS), (x+w/2, SOUTH+RECESS), (x+w/2, SOUTH)]
    pts += [(24.25, SOUTH), (24.25, -14.65), (28.65, -14.65), (28.65, NORTH), (-13.35, NORTH),
            (-13.35, 4.9), (-16.1, 4.9), (-16.1, 6.5), (-19.9, 6.5), (-19.9, 7.05), (-28.8, 7.05)]
    y, w = WEST_STACK
    pts += [(-28.8, y+w/2), (-28.8+RECESS, y+w/2), (-28.8+RECESS, y-w/2), (-28.8, y-w/2)]
    return pts


def pane(m, wall, s, i, side, bay, w=1.34, h=1.3, sill=.95, out=.05):
    z = level(i)+sill
    tint = ROOM if occupied(side, bay, i) else GLASS
    wall.panel(s, z, w, h, tint, out)
    if m.detail:
        wall.panel(s, z+h*.48, w, .07, TRIM, out+.03)
        wall.panel(s, z, .07, h, TRIM, out+.03)
        wall.panel(s, z-.13, w+.24, .13, TRIM, out+.05)


def balcony(m, wall, s, w, i, side, bay, deep=.7, slot=RECESS, solid=False):
    """A slab, a rail and one door. The far version keeps the lit rooms."""
    z = level(i)
    back = -slot+.05
    tint = ROOM if occupied(side, bay, i) else DOOR
    if m.detail or tint is ROOM:
        wall.panel(s, z+.05, min(w-.5, 2.75), 2.16, tint, back)
    if i == 0:
        if not m.detail:
            # One dark shaft stands in for the unlit doors behind the rails.
            wall.panel(s, DECK, min(w-.5, 2.75), ROOF-DECK-.4, DOOR, back-.04)
        return
    skin = GRAY if solid else RAIL
    if m.detail:
        wall.box(s, z-.24, w, deep+slot-.1, .24, GRAY if solid else TRIM, (deep-slot)/2)
        if solid:
            wall.box(s, z, w, .16, 1.0, skin, deep-.08)
        else:
            wall.panel(s, z+.1, w, .92, skin, deep-.05)
            wall.panel(s, z+.94, w+.06, .1, TRIM, deep+.01)
            # Dark gaps suggest pickets without drawing every one.
            n = max(3, round(w/.85))
            for k in range(n):
                wall.panel(s+(k+.5-n/2)*w/n, z+.19, .3, .68, SHADE, deep-.02)
        for q in (-1, 1):
            a, b = wall.xy(s+q*w/2, 0), wall.xy(s+q*w/2, deep-.05)
            if q > 0:
                a, b = b, a
            m.wall(a, b).panel(deep/2, z+.02, deep, 1.0, skin, .01)
    else:
        wall.panel(s, z-.22, w, 1.22, skin, deep)


def south_face(m):
    w = m.wall((-28.8, SOUTH), (24.25, SOUTH))
    at = lambda x: x+28.8
    # The middle bay is a cooler gray than the white wings.
    for a, b in ((-10.5, CENTRE-1.85), (CENTRE+1.85, 6)):
        w.panel(at((a+b)/2), DECK, b-a, ROOF-DECK, GRAY, .025)
    windows = [-27.2, -19.2, -16.4, -8.7, -5.5, 1.1, 4.3, 12.0, 14.8, 22.55]
    for i in range(FLOORS):
        for bay, x in enumerate(windows):
            if i < 9 and any(a < x < b for a, b in LOGGIAS):
                continue
            pane(m, w, at(x), i, 0, bay)
        for bay, (x, width) in enumerate(SOUTH_STACKS):
            balcony(m, w, at(x), width, i, 1, bay)
        if i < 18:
            balcony(m, w, at(CENTRE), 3.7, i, 2, 0, solid=True)
        else:
            w.panel(at(CENTRE), level(i)+.05, 2.75, 2.16,
                    ROOM if occupied(2, 0, i) else DOOR, -RECESS+.05)
    # Five bowed balconies widen toward the roof canopy.
    n = 10 if m.detail else 5
    for i, half in zip(range(18, 24), (1.95, 2.7, 3.25, 4.0, 5.0, 5.55)):
        deep = 1.62
        arc = [(CENTRE-half*cos(pi*k/n), SOUTH-.35-(deep-.35)*sqrt(max(0, 1-cos(pi*k/n)**2)))
               for k in range(n+1)]
        ring = [(CENTRE-half, SOUTH+.02)] + arc + [(CENTRE+half, SOUTH+.02)]
        z = level(i)
        m.prism(ring, z-.24, z+(1.31 if i == 23 else 1.0), TRIM if i == 23 else GRAY,
                cap=TRIM if i == 23 else STUCCO, bottom=True)
    for x, width in SOUTH_STACKS:
        w.box(at(x), ROOF-.24, width+.1, .85, PARAPET-ROOF+.24, TRIM, .425-.06, top=TRIM)


def loggias(m):
    """Two gray concrete frames climb the first nine residential floors."""
    y = -25.75
    top = level(9)+1.08
    for side, (a, b) in enumerate(LOGGIAS):
        w = m.wall((a, y), (b, y))
        depth = SOUTH-y
        for s in (.24, w.length/2, w.length-.24):
            w.box(s, DECK, .48, depth, top-DECK, STUCCO, -depth/2, top=GRAY)
        m.box((a+b)/2, y+depth/2, level(9)-.3, b-a, depth, .3, STUCCO, top=CONCRETE)
        w.box(w.length/2, level(9)-.05, w.length+.3, .4, 1.13, GRAY, -.05)
        back = m.wall((a, SOUTH), (b, SOUTH))
        back.panel(back.length/2, DECK, b-a-.1, level(9)-DECK, SHADE, .03)
        for i in range(9):
            z = level(i)
            if i:
                if m.detail:
                    w.box(w.length/2, z-.3, w.length-.1, .2, 1.28, STUCCO, -.14)
                    m.box((a+b)/2, y+depth/2, z-.28, b-a-.2, depth-.1, .28, SHADE)
                else:
                    w.panel(w.length/2, z-.3, w.length-.1, 1.28, STUCCO, -.04)
            for k in (0, 1):
                x = w.length*(k*2+1)/4
                back.panel(x, z+.05, 1.9, 2.1, ROOM if occupied(3+side, k, i) else DOOR, .07)


def other_faces(m):
    west = m.wall((-28.8, 7.05), (-28.8, SOUTH))
    y, width = WEST_STACK
    places = [5.0, 2.5, -2.7, -6.1, -8.7, -14.9, -18.5, -21.3]
    for i in range(FLOORS):
        for bay, v in enumerate(places):
            small = bay in (1, 4)
            if small and not m.detail and not occupied(5, bay, i):
                continue
            pane(m, west, 7.05-v, i, 5, bay, .72 if small else 1.34, .8 if small else 1.3,
                 1.2 if small else .95)
        balcony(m, west, 7.05-y, width, i, 6, 0)
    west.box(7.05-y, ROOF-.24, width+.1, 1.0, PARAPET-ROOF+.24, TRIM, .44, top=TRIM)

    for bay, (x, width, line, deep) in enumerate(NORTH_STACKS):
        w = m.wall((x+width/2, line), (x-width/2, line))
        for i in range(FLOORS):
            balcony(m, w, width/2, width, i, 7, bay, deep, -.03)
        w.box(width/2, ROOF-.24, width+.1, deep, PARAPET-ROOF+.24, TRIM, deep/2-.05, top=TRIM)
    north = m.wall((28.65, NORTH), (-13.35, NORTH))
    west_end = m.wall((-13.35, 4.9), (-28.8, 4.9))
    east = m.wall((28.65, -14.65), (28.65, NORTH))
    short = m.wall((24.25, SOUTH), (24.25, -14.65))
    inner = m.wall((-13.35, NORTH), (-13.35, 4.9))
    for i in range(FLOORS):
        for bay, x in enumerate((26.6, 18.7, 16.2, 5.2, 1.8, -1.4, -12.1)):
            pane(m, north, 28.65-x, i, 8, bay)
        if i:
            pane(m, west_end, -13.35+14.7, i, 9, 0, 1.1)
            pane(m, west_end, -13.35+26.6, i, 9, 1, out=2.2)
        for bay, s in enumerate((2.6, 9.4)):
            pane(m, east, s, i, 10, bay)
        pane(m, short, 4.4, i, 11, 0)
        pane(m, inner, 3.9, i, 12, 0)


def inset(ring, d):
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        def normal(a, b):
            k = sqrt((b[0]-a[0])**2+(b[1]-a[1])**2)
            return -(b[1]-a[1])/k, (b[0]-a[0])/k
        n1, n2 = normal(p, q), normal(q, r)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((q[0]+(n1[0]+n2[0])*k, q[1]+(n1[1]+n2[1])*k))
    return out


def rim(m, ring, z, top, thick, tint, cap=None):
    """A closed parapet with a single top face."""
    inner = inset(ring, thick)
    m.sides(ring, z, ring, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), cap or tint)


def roof(m):
    plan = [(-28.8, SOUTH), (24.25, SOUTH), (24.25, -14.65), (28.65, -14.65), (28.65, NORTH),
            (-13.35, NORTH), (-13.35, 4.9), (-16.1, 4.9), (-16.1, 6.5), (-19.9, 6.5),
            (-19.9, 7.05), (-28.8, 7.05)]
    m.cap(plan, ROOF, GRAVEL)
    rim(m, plan, ROOF-.3, PARAPET, .38, WHITE, TRIM)
    # Open crown. Tall dark screens stand between white posts under a bowed beam.
    x0, x1, y0, y1 = -12.05, 8.1, SOUTH+.05, NORTH-.05
    low, mid, eave, rise = ROOF, 87.65, 91.75, .72

    def crest(x):
        t = (x-(x0+x1)/2)/((x1-x0)/2)
        return eave+.45+(rise-.12)*(1-t*t)

    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for side, w in enumerate(m.walls(corners)):
        n = 6 if side % 2 == 0 else 5
        for k in range(n if side % 2 else n+1):
            if side % 2 and k == 0:
                continue
            w.box(w.length*k/n if 0 < k < n else (.35 if k == 0 else w.length-.35), low,
                  .7 if k in (0, n) else .46, .6, eave-low, TRIM, -.3, top=False)
        w.box(w.length/2, mid, w.length-.1, .5, .6, TRIM, -.3)
        w.panel(w.length/2, low, w.length-.5, mid-low, SCREEN, -.42)
        # The upper tier is glazed or screened on the street and west sides.
        if side in (0, 3):
            for k in range(n):
                w.panel(w.length*(k+.5)/n, mid+.95, w.length/n-.5, 2.45, SCREEN, -.42)
        if side % 2:
            w.box(w.length/2, eave, w.length, .6, .45, TRIM, -.3)
        else:
            parts = 8 if m.detail else 4
            for k in range(parts):
                s0, s1 = w.length*k/parts, w.length*(k+1)/parts
                z0, z1 = crest(w.xy(s0)[0]), crest(w.xy(s1)[0])
                for d, flip in ((0, False), (-.6, True)):
                    a, b = w.pt(s0, eave-.1, d), w.pt(s1, eave-.1, d)
                    c, e = w.pt(s1, z1, d), w.pt(s0, z0, d)
                    m.quad(*((b, a, e, c) if flip else (a, b, c, e)), TRIM)
                m.quad(w.pt(s0, z0, 0), w.pt(s1, z1, 0), w.pt(s1, z1, -.6), w.pt(s0, z0, -.6), TRIM)
                m.quad(w.pt(s0, eave-.1, -.6), w.pt(s1, eave-.1, -.6),
                       w.pt(s1, eave-.1, 0), w.pt(s0, eave-.1, 0), TRIM)
    m.box(1.75, -12.7, ROOF, 11.9, 7.9, 91.6-ROOF, WHITE, top=TRIM, bottom=False)
    m.box(-2.7, -21.7, ROOF, 9.2, 2.3, 87.9-ROOF, STUCCO, top=GRAVEL, bottom=False)
    n = 8
    for y in (-8.1, -16):
        m.column(-7.7, y, ROOF, 2.95, 87-ROOF, COOL, n, cap=metal("c9d3d1"), phase=pi/8)
        if m.detail:
            m.column(-7.7, y, 87, 1.35, .42, SHADE, 12, cap=SCREEN)
    for x, y, w, d, top in ((-16.8, -10.85, 5.6, 2.8, 85.95), (-21.5, 0, 2.2, 5, 85.25),
                            (11.8, -6.3, 2.1, 5, 85.25), (21, -9.4, 2.3, 1.8, 84.5)):
        m.box(x, y, ROOF, w, d, top-ROOF, metal("b9bcb8"), bottom=False)
    if m.detail:
        for x, y, w, d in ((-24.8, -4, .22, 13), (-20, -5.2, 9.3, .22), (15, -8.4, 11, .22),
                           (19.5, -14.2, 7, .22)):
            m.box(x, y, ROOF+.2, w, d, .2, metal("76a49d"), bottom=False)
        for x, y in ((-26, -17), (-20, -19), (14, -19), (20, -17), (25, -6)):
            m.box(x, y, ROOF, .8, .8, .7, metal("c5c8c4"), bottom=False)


def street_front(m):
    # The arcade is open below the garage. Its depth is an estimate.
    west, east, back = -27.5, 27, -21.9
    base = [(-35.8, -26), (west, -26), (west, back), (east, back), (east, -26), (32.7, -26),
            (45.7, 6.2), (37.5, 10.6), (-13.7, 10.6), (-16.25, 12.4), (-16.25, 48.75), (-35.8, 48.75)]
    m.prism(base, -.6, SOFFIT, WHITE, cap=False)
    m.cap([(west, back), (east, back), (east, -26), (west, -26)][::-1], SOFFIT, GRAY)
    m.box((west+east)/2, -23.95, .02, east-west, 4.1, .12, SLATE, bottom=False)
    lobby = m.wall((west, back), (east, back))
    lobby.panel(lobby.length/2, .14, lobby.length, SOFFIT-.14, SHADE, .02)
    piers = (-25.2, -21.7, -18.1, -14.5, -10.9, -7.3, -4.9, -.7, 1.7, 5.3, 8.9, 12.5, 16.1, 19.7, 23.3)
    front = m.wall((-35.8, -26), (32.7, -26))
    for x in piers:
        m.box(x, -25.5, 0, .95, .95, SOFFIT, WHITE, top=False, bottom=False)
        front.panel(x+35.8, .62, .56, 3.72, turf("2f7353"), .02)
        if m.detail:
            front.box(x+35.8, SOFFIT-.55, 1.25, 1.2, .5, GRAY, -.45)
            front.box(x+35.8, 0, 1.2, 1.15, .38, GRAY, -.45)
    for k, (a, b) in enumerate(zip(piers, piers[1:])):
        mid = (a+b)/2
        entry = a == -4.9
        lit_bay = entry or k in (3, 8, 11)
        lobby.panel(mid-west, .2, 3.1 if entry else 2.0, 3.3, ROOM if lit_bay else DOOR, .07)
    for x in (-21, -11, -2.8, 7, 17):
        m.light(x, -25.2, 4.2, 6.2, "ffd2a0")
    # Garage louvers. The mural is omitted and the wall stays plain.
    for r, z in enumerate((7.7, 10.25, 12.85, 15.3)):
        for x in (-33.2, -29.4, -25.6, -21.8, -18, -14.2, -10.4, 4.9, 8.7, 12.5, 16.3, 20.1, 23.9, 28.2):
            if z > 12 and x > 26:
                continue
            front.panel(x+35.8, z, 2.05, 1.05, LOUVER, .03)
            if m.detail:
                for k in (1, 2, 3):
                    front.panel(x+35.8, z+k*.26, 2.05, .05, STUCCO, .05)
    # Raised gable with three framed openings, all without lettering.
    g0, g1, peak = -7.9, 2.35, -2.78
    ring = [(g0, 5.1), (g1, 5.1), (g1, 20.05), (peak, 20.7), (g0, 20.05)]
    y0, y1 = -26.3, -25.55
    m.quad((g0, y0, 5.1), (g1, y0, 5.1), (g1, y0, 20.05), (g0, y0, 20.05), TRIM)
    m.tri((g0, y0, 20.05), (g1, y0, 20.05), (peak, y0, 20.7), TRIM)
    m.quad((g1, y1, DECK), (g0, y1, DECK), (g0, y1, 20.05), (g1, y1, 20.05), TRIM)
    m.tri((g1, y1, 20.05), (g0, y1, 20.05), (peak, y1, 20.7), TRIM)
    for (a, z), (b, t) in zip(ring, ring[1:]+ring[:1]):
        m.quad((a, y0, z), (a, y1, z), (b, y1, t), (b, y0, t), GRAY if z > 20 and t > 20 else TRIM)
    gable = m.wall((g0, y0), (g1, y0))
    for k, s in enumerate((1.85, 5.12, 8.4)):
        gable.panel(s, 17.75, 1.95, 1.45, SHADE, .03)
        gable.panel(s, 17.85, 1.15 if k != 1 else 1.7, 1.2, ROOM if k == 2 else DOOR, .06)
        if m.detail:
            gable.panel(s, 15.2, .6, .55, SCREEN, .03)


def podium(m):
    street_front(m)
    # Garden deck, east parking roof and the open ramp have separate levels.
    deck = [(-35.8, -26), (25.4, -26), (25.4, -14.65), (28.0, -14.65), (28.0, NORTH),
            (-13.7, NORTH), (-13.7, 10.6), (-16.25, 12.4), (-16.25, 48.75), (-35.8, 48.75)]
    m.prism(deck, SOFFIT, DECK, WHITE, cap=TILE)
    parking = [(25.4, -26), (32.7, -26), (45.7, 6.2), (37.5, 10.6), (28.0, 10.6), (28.0, -14.65),
               (25.4, -14.65)]
    m.prism(parking, SOFFIT, 13.62, WHITE, cap=CONCRETE)
    m.quad((-13.7, NORTH, 13.7), (28, NORTH, 11.0), (28, 10.6, 11.0), (-13.7, 10.6, 13.7), CONCRETE)
    top, t = 17.62, .34

    def parapet(a, b, z, low=None):
        w = m.wall(a, b)
        # Outer walls continue flush from the garage, with no exposed bottom.
        w.box(w.length/2, z, w.length, t, top-z, WHITE, -t/2, top=TRIM)

    parapet((-35.8, 48.75), (-35.8, -26), DECK)
    parapet((-35.8, -26), (-7.9, -26), DECK)
    parapet((2.35, -26), (25.4, -26), DECK)
    parapet((25.4, -26), (32.7, -26), 13.62)
    parapet((32.7, -26), (45.7, 6.2), 13.62)
    parapet((45.7, 6.2), (37.5, 10.6), 13.62)
    parapet((37.5, 10.6), (28, 10.6), 13.62)
    parapet((28, 10.6), (-13.7, 10.6), SOFFIT)
    parapet((-16.25, 48.75), (-35.8, 48.75), DECK)
    parapet((-16.25, 16.9), (-16.25, 48.75), DECK)
    # Shade beams above the north parking bays.
    m.box(11.7, 4.95, 16.62, 51, .42, .5, TRIM)
    for x in (-7.1, -.8, 5.5, 11.8, 18, 24.2, 27.9, 37.1):
        m.box(x, 7.7, 16.62, .42, 5.2, .5, TRIM)
        floor = 13.62 if x > 27 else 13.7-(x+13.7)*2.7/41.7
        if m.detail:
            m.box(x, 4.95, floor, .42, .42, 16.62-floor, WHITE, top=False, bottom=False)
    # Painted stalls at the east end.
    if m.detail:
        for y in (-22, -17.6, -13.2, -8.8, -4.4, 0):
            edge = 32.7+(y+26)*13/32.2
            m.box(edge-3.1, y, 13.64, 4.6, .11, .03, "eceae1", bottom=False)
    east = m.wall((32.7, -26), (45.7, 6.2))
    for z in (6.6, 10.0):
        for k in range(7):
            east.panel(3.2+k*4.7, z, 3.4, 1.25, SCREEN, .03)
    west = m.wall((-35.8, 48.75), (-35.8, -26))
    for r, z in enumerate((6.9, 9.9, 12.9)):
        for k in range(12):
            west.panel(4.2+k*6.05, z, 3.9 if (k+r) % 3 else 2.5, 1.2, LOUVER, .03)
    north = m.wall((-16.25, 48.75), (-35.8, 48.75))
    court = m.wall((-16.25, 12.4), (-16.25, 48.75))
    for z in (6.9, 9.9, 12.9):
        for k in range(3):
            north.panel(3.4+k*6.3, z, 4, 1.2, LOUVER, .03)
        for k in range(6 if m.detail else 0):
            court.panel(3.5+k*5.8, z, 4, 1.2, LOUVER, .03)

    # The amenity room fills the inside corner and has a green roof coating.
    block = [(-30.35, 7.05), (-19.9, 7.05), (-19.9, 6.5), (-16.1, 6.5), (-16.1, 4.9), (-13.7, 4.9),
             (-13.7, 10.4), (-16.5, 12.3), (-16.5, 16.9), (-30.35, 16.9)]
    m.prism(block, DECK, 19.48, WHITE, cap=pavers("638b7b"))
    rim(m, block, 19.4, 20.3, .28, WHITE, TRIM)
    room = m.wall((-16.5, 16.9), (-30.35, 16.9))
    for k in range(4):
        room.panel(1.9+k*3.35, DECK+.1, 2.3, 2.2, ROOM if k == 1 else DOOR, .05)

    # Pool terrace.
    m.box(-26.05, 36.8, DECK, 8.5, 16, .16, TRIM, bottom=False)
    m.box(-26.05, 36.8, DECK+.05, 7.5, 15, .17, water("48adc4"), bottom=False)
    m.light(-26.05, 36.8, DECK+.5, 9, "79dcec")
    for x, y, w, d in ((-30.5, 22.75, 5.3, 4.7), (-21.25, 22.75, 5.3, 4.7)):
        m.box(x, y, DECK+3.55, w, d, .3, metal("92999c"))
        for a in (-1, 1):
            for b in (-1, 1):
                m.box(x+a*(w/2-.2), y+b*(d/2-.2), DECK, .2, .2, 3.55, TRIM, top=False, bottom=False)
    for x, y, w, d in ((-34.8, 22, 1.2, 50), (-17.2, 34, 1.1, 27), (-26, 47.6, 17, 1.2)):
        m.box(x, y, DECK, w, d, .9, HEDGE, bottom=False)
    if m.detail:
        for x in (-31.7, -20.3):
            for k in range(8):
                m.box(x, 30.5+k*1.8, DECK+.05, 1.85, .66, .3, TRIM, bottom=False)
        for x, y in ((-33.8, 45.6), (-18.4, 45.6), (-18.4, 27.6), (-33.8, 27.6), (-33.9, 12)):
            m.tree(x, y, DECK+.4, 3.6, "palm")


def build(m):
    podium(m)
    ring = tower_ring()
    m.prism(ring, DECK, ROOF, WHITE, cap=False)
    south_face(m)
    loggias(m)
    other_faces(m)
    roof(m)
    # Planting inside the drop-off, clear of the public sidewalk.
    for x, y, w, d in ((-31.6, -28.7, 7.6, 3.6), (17.5, -29.6, 9.5, 2.6)):
        m.box(x, y, .02, w, d, .35, TRIM, top=HEDGE, bottom=False)
    for x, y, h in ((-33.4, -28.6, 5.2), (-29.9, -28.8, 4.7), (14.4, -29.5, 6.1),
                    (17.6, -29.7, 7.3), (20.6, -29.5, 6.4)):
        m.tree(x, y, .3, h, "palm")
