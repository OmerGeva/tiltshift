"""177 Post Street, a 1908 through-block office building from Post Street to Maiden Lane.

Local metres. +Y faces Post Street, -Y faces Maiden Lane. See source.json.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, window

PLACE = dict(
    name="177 Post Street", at=[-122.4047669, 37.7885037], angle=8.9,
    group="building", order=72, view=[0, 5, 20, 18.9, 56, 160], detail=60,
    replace=[[[-7.1, -18.5], [7.8, -18.5], [8.0, -6.5], [4.1, -6.5],
              [4.1, 5.6], [8.1, 5.6], [8.3, 18.4], [-7.5, 18.4]]])

# Wall planes behind the projecting piers. DataSF outline, turned 8.9 degrees.
NW, NE = (-7.93, 17.85), (8.68, 17.85)
SW, SE = (-7.41, -18.5), (8.1, -18.5)
E1, E2 = (8.35, 5.33), (4.4, 5.3)          # north side of the light court
E3, E4 = (4.38, -6.12), (8.38, -6.08)      # south side of the light court
STEP = 1.5                                 # rear block rises above the front roof here
FRONT, REAR = 37.0, 42.25                  # roof decks
FRONT_TOP, REAR_TOP = 38.05, 43.2          # parapets
FLOORS = [6.3, 10.05, 13.9, 17.6, 21.25, 25.0, 28.7, 32.6]

CREAM = ashlar("e9e2d5")
WHITE = "efeae0"
BROWN = "594447"
BRONZE = "7a6547"
TAUPE = ashlar("b7a996")
BRICK = brick("94705a")
STONE = "cdbfa5"
SIDE = "dcd2c7"
DECK = "9da0a0"
DARK = metal("373a3d")
IRON = metal("bdb29c")
STEEL = metal("a9adab")
PANE = glass("47545b")
ROOM = window("cba875")
SHOP = window("b89a6e")

# Occupied half bays as (floor, bay, side). The same rooms glow at both scales.
POST_LIT = {(1, 0, 1), (1, 2, 0), (2, 3, 1), (3, 1, 0), (3, 1, 1), (4, 2, 1),
            (5, 0, 0), (6, 3, 0), (7, 1, 1), (7, 2, 0)}
LANE_LIT = {(0, 1, 0), (1, 2, 1), (2, 0, 0), (3, 2, 0), (3, 3, 1), (4, 1, 1),
            (5, 0, 1), (6, 2, 1), (8, 1, 0), (8, 1, 1)}


def bar(w, s, z, width, h, depth, tint, back=0.):
    """A projecting course or post between two distances from the wall plane."""
    w.box(s, z, width, depth-back+.04, h, tint, out=(depth+back)/2-.02)


def sash(m, w, s, z, width, h, lit=(), out=.04, tint=WHITE):
    """A pair of double-hung windows in one bay."""
    w.panel(s, z, width, h, PANE, out)
    for side in lit:
        w.panel(s+(side-.5)*width/2, z+.06, width/2-.16, h-.12, ROOM, out+.05)
    if m.detail:
        bar(w, s, z, .16, h, out+.12, tint)
        bar(w, s, z+h*.5, width, .07, out+.09, tint)
        for q in (s-width/2+.05, s+width/2-.05):
            bar(w, q, z, .1, h, out+.12, tint)


def arcade(m, w, s, half, spring, top, r):
    """Wall with a round-headed opening, its deep soffit and white archivolt."""
    n = 12 if m.detail else 6
    face, back = .32, .03
    arc = [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (s0, z0), (s1, z1) in zip(arc, arc[1:]):
        m.quad(w.pt(s1, z1, face), w.pt(s0, z0, face), w.pt(s0, top, face), w.pt(s1, top, face), BROWN)
        m.quad(w.pt(s0, z0, face), w.pt(s1, z1, face), w.pt(s1, z1, back), w.pt(s0, z0, back), WHITE)
    for q in (s-(half+r)/2, s+(half+r)/2):
        w.panel(q, spring, half-r, top-spring, BROWN, face)
    rim = r+.2
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p = [(r*cos(b), r*sin(b)), (r*cos(a), r*sin(a)), (rim*cos(a), rim*sin(a)), (rim*cos(b), rim*sin(b))]
        m.quad(*[w.pt(s+u, spring+v, face+.09) for u, v in p], WHITE)
        if m.detail:
            m.quad(w.pt(s+p[3][0], spring+p[3][1], face+.09), w.pt(s+p[2][0], spring+p[2][1], face+.09),
                   w.pt(s+p[2][0], spring+p[2][1], face), w.pt(s+p[3][0], spring+p[3][1], face), WHITE)


def post_street(m, w):
    L, mid = w.length, w.length/2
    end, inner = 1.05, .72
    pitch = (L-2*end)/4
    bays = [end+pitch*(i+.5) for i in range(4)]
    piers = [end+pitch*i for i in (1, 2, 3)]
    clear = pitch-inner

    # Taupe shopfront: three shop bays, transom lights and a deep dark door at the west end.
    bar(w, mid, -1.5, L, 7.35, .5, TAUPE)
    for i, s in enumerate(bays[:3]):
        w.panel(s, .55, 2.75, 2.5, PANE, .54)
        w.panel(s, 3.65, 2.75, 1.25, PANE, .54)
        if i != 1:
            w.panel(s-.55, .7, 1.25, 2.2, SHOP, .58)
        if m.detail:
            bar(w, s, .55, .08, 2.5, .62, BRONZE, .5)
            bar(w, s, 3.65, .08, 1.25, .62, BRONZE, .5)
            bar(w, s, .42, 2.95, .13, .64, BRONZE, .5)
    w.panel(bays[3], 0, 2.5, 4.9, DARK, .54)
    w.panel(bays[3]+.35, .1, 1.35, 2.7, PANE, .58)
    bar(w, mid, 3.12, L-.3, .3, .68, TAUPE, .5)
    bar(w, mid, 5.45, L, .5, .78, CREAM, .4)

    # Wide second-floor display windows between slim posts.
    w.panel(mid, 6.45, L-1.1, 3.3, PANE, .08)
    for i, s in enumerate(bays):
        if i in (0, 2):
            w.panel(s+.62, 6.6, 1.15, 2.95, SHOP, .13)
        if m.detail:
            bar(w, s, 6.45, .09, 3.3, .2, WHITE)
    for s in piers:
        bar(w, s, 5.85, .42, 4.1, .4, CREAM)
    for s in (.36, L-.36):
        bar(w, s, 5.85, .72, 4.1, .5, CREAM)

    # Dark friezes and cream cornices above the second and third floors.
    for z in (9.8, 13.6):
        bar(w, mid, z, L, .42, .56, BROWN)
        bar(w, mid, z+.42, L, .2, .68, CREAM)
        bar(w, mid, z+.62, L, .24, .86, WHITE)
    for b, s in enumerate(bays):
        sash(m, w, s, 10.95, 2.7, 2.5, [q for q in (0, 1) if (1, b, q) in POST_LIT])
    for s in piers:
        bar(w, s, 10.66, .6, 2.94, .42, CREAM)
        bar(w, s, 13.25, .7, .35, .5, BRONZE)
    for s in (end/2, L-end/2):
        bar(w, s, 10.66, end, 2.94, .5, CREAM)

    # Four tall bays. Unbroken piers rise to the arches on the eighth floor.
    for f in range(2, 6):
        z = FLOORS[f]+.95
        for b, s in enumerate(bays):
            sash(m, w, s, z, 2.72, 2.2, [q for q in (0, 1) if (f, b, q) in POST_LIT])
            bar(w, s, z+2.2, clear+.1, FLOORS[f+1]+.95-z-2.2, .2, CREAM)
            if m.detail:
                bar(w, s, FLOORS[f+1]+.76, clear+.1, .19, .38, WHITE)
                bar(w, s, z+2.2, clear+.1, .16, .3, WHITE)
            w.panel(s, z+2.52, 2.3, .72, BROWN, .23)
            if m.detail:
                for q in (-.72, 0, .72):
                    w.panel(s+q, z+2.68, .5, .4, "937e76", .25)
    spring, r = 30.35, 1.32
    for b, s in enumerate(bays):
        z = FLOORS[6]+.95
        w.panel(s, z, 2.64, spring-z, PANE, .04)
        w.arch(s, z, 2.64, spring-z+r, PANE, .04, 12 if m.detail else 6)
        for q in (0, 1):
            if (6, b, q) in POST_LIT:
                w.panel(s+(q-.5)*1.2, z+.05, 1.05, 1.2, ROOM, .09)
        if m.detail:
            bar(w, s, z, .16, spring-z+r, .15, WHITE)
            bar(w, s, spring-.04, 2.64, .1, .14, WHITE)
        arcade(m, w, s, pitch/2, spring, 32.1, r)
        bar(w, s, spring+r-.12, .3, .5, .6, BRONZE)
    for s in piers:
        bar(w, s, 14.4, inner, 15.55, .55, CREAM)
        bar(w, s, 29.95, inner+.12, .55, .62, BRONZE)
    for s in (end/2, L-end/2):
        bar(w, s, 14.4, end, 18, .55, CREAM)
        bar(w, s+(.17 if s < mid else -.17), 29.95, .62, .5, .62, BRONZE)

    # String course, ninth-floor colonnade, dark frieze and bracketed cornice.
    bar(w, mid, 32.1, L, .3, .62, CREAM)
    bar(w, mid, 32.4, L, .28, .84, WHITE)
    for b, s in enumerate(bays):
        sash(m, w, s, 33.15, 2.5, 2.2, [q for q in (0, 1) if (7, b, q) in POST_LIT])
    for s in piers:
        bar(w, s, 32.68, .58, 2.5, .55, CREAM)
        bar(w, s, 35.18, .72, .32, .6, BRONZE)
    for s in (end/2, L-end/2):
        bar(w, s, 32.68, end, 2.82, .55, CREAM)
    bar(w, mid, 35.5, L, .3, .55, WHITE)
    bar(w, mid, 35.8, L, .72, .5, BROWN)
    bar(w, mid, 36.52, L, .2, .62, WHITE)
    bar(w, mid, 37.1, L, .45, 1.33, WHITE, -.75)
    bar(w, mid, 37.55, L, .5, .5, WHITE, -.75)
    bar(w, mid, 36.72, L, .38, .58, CREAM)
    n = 25 if m.detail else 13
    for i in range(n):
        bar(w, .3+(L-.6)*i/(n-1), 36.74, .28 if m.detail else .4, .36, 1.08, WHITE, .56)
    if m.detail:
        for i in range(48):
            w.box(.3+(L-.6)*i/47, 32.2, .16, .1, .18, WHITE, out=.68)


def maiden_lane(m, w):
    L, mid = w.length, w.length/2
    # Brick piers follow the relief in the laser survey.
    posts = [(.36, .72), (3.68, .92), (7.36, .92), (10.86, .92), (14.98, 1.06)]
    bays = [((a+aw/2+b-bw/2)/2, b-bw/2-a-aw/2) for (a, aw), (b, bw) in zip(posts, posts[1:])]
    for s, width in posts:
        bar(w, s, -1.5, width, 43.75, .45, BRICK)
    bar(w, mid, -1.5, L, 1.9, .38, "706153")
    levels = FLOORS+[38.0]
    for f, floor in enumerate(levels):
        z, h = (floor+.85, 2.3) if f < 8 else (38.85, 2.3)
        top = levels[f+1]+.85 if f < 8 else REAR
        for b, (s, width) in enumerate(bays):
            sash(m, w, s, z, width-.12, h, [q for q in (0, 1) if (f, b, q) in LANE_LIT], tint=STONE)
            bar(w, s, z+h, width+.02, top-z-h, .3, BRICK)
            if m.detail:
                bar(w, s, top-.16, width+.02, .16, .42, STONE)
    # Ground floor: raised door at the west end, tall dark-framed windows beside it.
    for b, (s, width) in enumerate(bays):
        w.panel(s, .4, width-.1, 4.85, DARK, .06)
        w.panel(s, 1.0 if b else 3.4, width-.4, 2.25 if b else 1.6, PANE, .11)
        if b:
            w.panel(s, 3.5, width-.4, 1.5, PANE, .11)
        if b == 2:
            w.panel(s-.55, 1.1, 1.0, 2.0, SHOP, .15)
        bar(w, s, 5.2, width+.02, 1.95, .3, BRICK)
    if m.detail:
        for k in range(3):
            bar(w, bays[0][0], .4, 1.5, .5-k*.15, .7+k*.3, STONE, .4)
    # Pale stone courses, then the plain parapet and its coping.
    for z, h, d in ((5.45, .42, .66), (9.3, .55, .72), (32.0, .35, .6), (37.6, .3, .56)):
        bar(w, mid, z, L, h, d, STONE)
    bar(w, mid, 42.2, L, .3, .6, STONE)
    bar(w, mid, 42.5, L, REAR_TOP-42.5, .46, BRICK, -.3)
    bar(w, mid, REAR_TOP-.18, L, .18, .74, STONE, -.35)
    # Downpipe and the fire escape that fills the east bay.
    m.beam(w.pt(10.86, .4, .55), w.pt(10.86, 42, .55), .09, IRON, 6 if m.detail else 4)
    fire_escape(m, w, 13.15, 4.3, [6.2, 10.2, 13.95, 17.6, 21.3, 25.0, 28.75, 32.55, 37.9])


def fire_escape(m, w, s, width, levels):
    near, far = .5, 2.2
    for k, z in enumerate(levels):
        bar(w, s, z-.1, width, .14, far, IRON, near)
        e = width/2-.04
        rim = [w.pt(s-e, z+1, near), w.pt(s-e, z+1, far-.05), w.pt(s+e, z+1, far-.05), w.pt(s+e, z+1, near)]
        m.rail(rim, .04, IRON, 4 if m.detail else 3)
        if m.detail:
            m.rail([(x, y, q-.5) for x, y, q in rim], .025, IRON, 3)
            for i in range(9):
                q = s-e+2*e*i/8
                m.beam(w.pt(q, z, far-.05), w.pt(q, z+1, far-.05), .025, IRON, 3)
        if not k:
            continue
        low, side = levels[k-1]+.05, 1 if k % 2 else -1
        for d in (1.05, 1.6):
            m.beam(w.pt(s-side*1.4, low, d), w.pt(s+side*1.2, z, d), .05, IRON, 4 if m.detail else 3)
        if m.detail:
            for i in range(1, 11):
                c = s+side*(2.6*i/11-1.4)
                q = low+(z-low)*i/11
                m.beam(w.pt(c, q, 1.05), w.pt(c, q, 1.6), .03, IRON, 3)


def small_windows(m, w, columns, floors, occupied, width=1.15):
    for f, floor in enumerate(floors):
        for c, s in enumerate(columns):
            w.panel(s, floor+.95, width, 1.75, ROOM if (f, c) in occupied else PANE, .04)
            if m.detail:
                bar(w, s, floor+.83, width+.2, .12, .14, STONE)
                bar(w, s, floor+1.8, width, .07, .1, WHITE)


def face(m, a, b, z, top, tint=SIDE):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    return m.wall(a, b)


def curb(m, w, z, top, thick=.3, tint=WHITE):
    """Parapet on the inside of a wall that already rises to its top."""
    ends = [w.xy(0), w.xy(w.length), w.xy(w.length, -thick), w.xy(0, -thick)]
    m.quad(*[(*p, top) for p in ends], tint)
    m.quad((*ends[2], z), (*ends[3], z), (*ends[3], top), (*ends[2], top), SIDE)
    for i, j in ((0, 3), (2, 1)):
        m.quad((*ends[i], z), (*ends[j], z), (*ends[j], top), (*ends[i], top), SIDE)


def body(m):
    west = (-7.68, -.4)
    notch = (-7.64, -2.5)
    m.cap([west, (4.39, -.4), E2, E1, NE, NW], FRONT, DECK)
    rear = [SW, SE, E4, E3, (4.39, STEP), (-.3, STEP), (-.3, -.4), (-4.3, -.4), (-4.3, -2.5), notch]
    m.cap(rear, REAR, "a9abaa")
    # Street and party walls.
    post_street(m, face(m, NE, NW, -1.5, 37.2, CREAM))
    maiden_lane(m, face(m, SW, SE, -1.5, REAR+.3, BRICK))
    curb(m, face(m, E1, NE, -1.5, FRONT_TOP), FRONT, FRONT_TOP)
    curb(m, face(m, NW, west, -1.5, FRONT_TOP), FRONT, FRONT_TOP)
    curb(m, face(m, SE, E4, -1.5, REAR_TOP), REAR, REAR_TOP)
    side = face(m, notch, SW, -1.5, REAR+.25)
    curb(m, side, REAR, REAR+.25)
    small_windows(m, side, (1.0, 11.8), FLOORS[3:], {(1, 1), (3, 0)}, .95)
    # Low plant room between the two roof levels.
    face(m, west, notch, -1.5, 40.8)
    m.cap([notch, (-4.3, -2.5), (-4.3, -.4), west], 40.8, "b8b4ab")
    face(m, (-4.3, -2.5), notch, 40.8, REAR)
    face(m, (-4.3, -.4), (-4.3, -2.5), 40.8, REAR)
    face(m, (-4.3, -.4), west, FRONT, 40.8)
    face(m, (-.3, -.4), (-4.3, -.4), FRONT, REAR)
    face(m, (-.3, STEP), (-.3, -.4), FRONT, REAR)
    face(m, (4.39, STEP), (-.3, STEP), FRONT, REAR)
    # Light court, open to the east. Its low roofs come from the laser survey.
    long = face(m, E3, (4.39, STEP), 14.4, REAR)
    small_windows(m, long, (1.1, 2.9, 6.6), FLOORS[3:7]+[32.6, 37.6], {(0, 2), (2, 0), (3, 2)}, 1.3)
    small_windows(m, face(m, (4.39, STEP), E2, 14.4, FRONT), (1.9,), FLOORS[3:], {(1, 0)}, 1.3)
    small_windows(m, face(m, E2, E1, 14.4, FRONT), (2.0,), FLOORS[3:], {(4, 0)}, 1.5)
    small_windows(m, face(m, E4, E3, 14.4, REAR), (2.0,), FLOORS[3:]+[37.6], {(2, 0)}, 1.5)
    m.cap([E3, E4, E1, E2], 14.4, "aaa79f")
    face(m, E4, E1, -1.5, 14.4)
    m.box(6.4, -.4, 14.4, 3.7, 2.2, 4.6, "bdb7ad", bottom=False)
    m.box(7.6, -3.75, 14.4, 1.4, 4.4, 4.1, "b3ada3", bottom=False)


def equipment(m):
    # Front roof: lift and stair heads by the west wall.
    m.box(-5.95, 7.9, FRONT, 2.6, 6.8, 2.35, "c9c4b9", bottom=False)
    m.box(-5.1, 12.5, FRONT, 2.0, 2.2, 2.9, "d6d2c8", bottom=False)
    m.box(-4.15, 8.2, FRONT, .9, 3.6, 2.0, STEEL, bottom=False)
    m.box(-5.9, 3.0, FRONT, 2.0, 1.8, 1.0, STEEL, bottom=False)
    for x, y, a, b in ((-.6, 8.9, .5, 11.0), (-2.1, 14.15, 3.5, .5), (3.6, -2.9, .5, 6.2)):
        # Low tan service runs seen from above.
        m.box(x, y, FRONT if y > 0 else REAR, a, b, .32, "beb196", bottom=False)
    m.box(2.6, 6.9, FRONT, 1.6, 1.0, .45, STEEL, bottom=False)
    # Rear roof: cooling tower on its frame, duct and curb.
    m.box(-5.75, -10.0, REAR+.35, 2.8, 5.2, 2.2, metal("b9bebc"))
    for y in (-11.3, -8.7):
        m.column(-5.75, y, REAR+2.55, .95, .5, STEEL, 14 if m.detail else 8, cap=DARK)
    for x in (-6.8, -4.7):
        m.box(x, -10.0, REAR, .2, 5.0, .35, DARK, bottom=False)
    m.box(-2.2, -5.9, REAR, 4.0, .7, .7, STEEL, bottom=False)
    m.box(-5.7, -4.6, REAR, 2.6, 1.6, .8, STEEL, bottom=False)
    m.box(.2, -9.9, REAR, 1.5, 1.1, .5, "c5c2ba", bottom=False)
    if m.detail:
        for y in (-11.9, -10.9, -9.9, -8.9, -7.9):
            m.box(-4.33, y, REAR+.55, .06, .8, 1.7, DARK)
        m.box(-4.62, 5.4, FRONT, .06, .95, 2.05, DARK)
        for x, y in ((4.8, 12.6), (6.6, 9.4), (1.7, 10.8), (4.4, -11.5), (1.6, -15.3), (6.2, -13.2)):
            z = FRONT if y > 0 else REAR
            m.column(x, y, z, .16, .75, STEEL, 7)


def build(m):
    body(m)
    equipment(m)
