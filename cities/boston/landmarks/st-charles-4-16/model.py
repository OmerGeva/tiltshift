"""Seven attached brick rowhouses, Nos. 4 to 16 on the west side of St Charles
Street. Local +X faces the street and +Y runs north along the row."""
from art import brick, ashlar, shingle, metal, glass, warm, rectangle

PLACE = dict(name="4–16 St Charles Street", at=[-71.0722116, 42.3471892], angle=20.29,
             group="building", view=[3, 0, 6, 19.9, 50, -114],
             replace=[[0, 0, 9, 30]], detail=82)

# Survey block, held .5 m short of No. 2's own survey volume at the south.
WEST, EAST = -5.9, 5.67
SOUTH, NORTH = -17.5, 17.95
LOT = (NORTH-SOUTH)/7
BASE = -1.3                     # below the sloping local ground
PARLOR, EAVE, ROOF, CROWN = 2.9, 9.95, 13.0, 13.2
BAY = 1.7                       # bay centre from each house's south wall
DOOR = 4.02

BRICKS = [brick(c) for c in ("c07c68", "c68370", "bb7763", "c5806c", "bf7b67", "c98672", "bd7966")]
REAR = brick("bb7d6a")
STONE = ashlar("b3a695")
LINTEL = "6b625c"
SLATE = shingle("76808b")
MEMBRANE = "8d9498"
IRON = metal("343a3e")
BLACK, CREAM = "4c5054", "e2d8c3"
# Nos. 4 to 16, south to north.
TRIM = [BLACK, BLACK, CREAM, CREAM, BLACK, "66584f", CREAM]
DOORS = ["7c3a30", "39434a", "5c4030", "2f5a4c", "39434a", "7a4a30", "34506a"]
PANE = glass("3d4a57")
LAMP = warm("4b5866")
CEDAR, DECK = "b08d6b", "c6b69d"


def occupied(house, floor, bay):
    return (house*5 + floor*3 + bay*7 + house*floor) % 11 in (0, 4)


def opening(w, s, z, width, h, on, trim, out=.05, lintel=LINTEL):
    """Two-over-two sash. The pane and its light stay the same at a distance."""
    pane = LAMP if on else PANE
    if not w.model.detail:
        w.panel(s, z, width, h, pane, out)
        return
    w.panel(s, z-.05, width+.17, h+.1, trim, out)
    w.panel(s, z+.05, width-.02, h-.1, pane, out+.035)
    w.panel(s, z+h*.5-.035, width, .07, trim, out+.06)
    if lintel:
        w.box(s, z+h+.05, width+.36, .16, .24, lintel, .06)
        w.box(s, z-.19, width+.3, .22, .14, lintel, .09)


def canted(y, half, face, depth):
    return [(EAST-.3, y-half), (EAST, y-half), (EAST+depth, y-face),
            (EAST+depth, y+face), (EAST, y+half), (EAST-.3, y+half)]


def front(m, i):
    south = SOUTH+i*LOT
    red, trim = BRICKS[i], TRIM[i]
    wall = m.wall((EAST, south), (EAST, south+LOT))
    y = south+BAY
    bay = canted(y, 1.5, .87, 1.3)
    m.prism(bay, BASE, 9.5, red, cap=False)
    m.prism(canted(y, 1.62, .95, 1.44), 9.5, EAVE+.08, trim)
    # The canted dormer rises through the slate directly above the brick bay.
    m.prism(canted(y, 1.36, .78, 1.12), EAVE+.08, 12.45, trim, cap=False)
    m.prism(canted(y, 1.5, .88, 1.3), 12.45, 12.72, trim, cap=MEMBRANE)
    if m.detail:
        m.prism(canted(y, 1.54, .9, 1.36), 2.58, 2.78, STONE)
        m.prism(canted(y, 1.54, .9, 1.36), 9.22, 9.34, red)

    ring = bay[1:5]
    for k in range(3):
        w = m.wall(ring[k], ring[k+1])
        width = .98 if k == 1 else .74
        opening(w, w.length/2, .95, width, 1.15, occupied(i, 0, 0), trim)
        opening(w, w.length/2, 3.75, width, 2.2, occupied(i, 1, 0), trim)
        opening(w, w.length/2, 7.05, width, 1.85, occupied(i, 2, 0), trim)
    ring = canted(y, 1.36, .78, 1.12)[1:5]
    for k in range(3):
        w = m.wall(ring[k], ring[k+1])
        opening(w, w.length/2, 10.5, 1.0 if k == 1 else .6, 1.65, occupied(i, 3, 0), trim, lintel=None)

    # Entry: paired doors, transom, projecting hood and a tall stone stoop.
    s = DOOR
    wall.panel(s, PARLOR, 1.74, 3.05, trim, .05)
    wall.panel(s, PARLOR+.06, 1.3, 2.22, DOORS[i], .09)
    wall.panel(s, PARLOR+2.4, 1.3, .42, LAMP if i % 3 == 0 else PANE, .09)
    wall.box(s, 6.0, 2.02, .95, .24, trim, .47)
    if m.detail:
        wall.panel(s, PARLOR+.06, .05, 2.22, trim, .11)
        for d in (-.31, .31):
            wall.panel(s+d, PARLOR+1.0, .34, 1.05, PANE, .115)
            wall.panel(s+d, PARLOR+.25, .38, .48, trim, .105)
        for d in (-.86, .86):
            wall.box(s+d, 5.42, .16, .5, .6, trim, .25)
            wall.box(s+d, 5.12, .13, .24, .32, trim, .12)
        wall.box(s, 6.24, 2.1, 1.04, .08, MEMBRANE, .5)
        if i % 2:
            m.light(*wall.xy(s, .6), 5.75, 2.6, "ffc58a")
    opening(wall, s, 7.05, .95, 1.85, occupied(i, 2, 1), trim)

    n = 11 if m.detail else 3
    run = 2.35
    for j in range(n):
        wall.box(s, BASE, 1.5, run/n, PARLOR*(1-j/n)-BASE, STONE, .35+run*(j+.5)/n)
    wall.box(s, BASE, 1.5, .4, PARLOR-BASE, STONE, .18)
    for d in (-.82, .82):
        if m.detail:
            a, b = wall.pt(s+d, PARLOR+.88, .15), wall.pt(s+d, 1.0, .35+run)
            m.beam(a, b, .035, IRON, 4)
            for t in (0, .33, .67, 1):
                x, q, z = (u+(v-u)*t for u, v in zip(a, b))
                m.beam((x, q, z-.95), (x, q, z), .028, IRON, 4)
    if m.detail:
        # Granite course at the parlor floor, clear of the bay and the stoop.
        wall.box(LOT-.13, 2.58, .26, .12, .2, STONE, .04)
        # Party-wall rib on the slate, corbelled brick under the cornice.
        if i:
            m.beam((EAST+.05, south, EAVE+.1), (EAST-.36, south, ROOF), .085, trim, 4)
        for k in range(7):
            wall.box(3.32+k*.27, 9.28, .13, .2, .22, red, .08)
        # Window boxes on some of the parlor bays.
        if i in (1, 3, 6):
            f = m.wall(bay[2], bay[3])
            f.box(f.length/2, 3.42, 1.15, .3, .2, BLACK, .2)
            f.box(f.length/2, 3.6, 1.05, .28, .2, "62834f", .2)
    wall.box((3.2+LOT)/2, 9.5, LOT-3.2, .3, EAVE+.08-9.5, trim, .1)


def rear(m, i):
    north = SOUTH+(i+1)*LOT
    w = m.wall((WEST, north), (WEST, north-LOT))
    for floor, (z, h) in enumerate([(.55, 1.9), (3.65, 1.95), (6.95, 1.75), (10.15, 1.6)]):
        for k, s in enumerate((1.4, 3.65)):
            opening(w, s, z, 1.02, h, occupied(i+3, floor, k+1), BLACK if i % 2 else CREAM)
    if m.detail:
        w.box(LOT-.14, 0, .11, .11, 12.7, IRON, .08)


def shell(m):
    row = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    for i in range(7):
        a = SOUTH+i*LOT
        m.quad((EAST, a, BASE), (EAST, a+LOT, BASE), (EAST, a+LOT, EAVE), (EAST, a, EAVE), BRICKS[i])
    top = EAST-.42
    # One face for the back and each end, following the mansard at the street.
    m.quad((WEST, NORTH, BASE), (WEST, SOUTH, BASE), (WEST, SOUTH, ROOF), (WEST, NORTH, ROOF), REAR)
    for y, flip in ((SOUTH, 0), (NORTH, 1)):
        p = [(WEST, y, BASE), (EAST, y, BASE), (EAST, y, EAVE), (top, y, ROOF), (0, y, CROWN), (WEST, y, ROOF)]
        for j in range(1, 5):
            tri = (p[0], p[j], p[j+1])
            m.tri(*(tri[::-1] if flip else tri), REAR)
    m.quad((EAST, SOUTH, EAVE), (EAST, NORTH, EAVE), (top, NORTH, ROOF), (top, SOUTH, ROOF), SLATE)
    m.quad((0, SOUTH, CROWN), (top, SOUTH, ROOF), (top, NORTH, ROOF), (0, NORTH, CROWN), MEMBRANE)
    m.quad((WEST, SOUTH, ROOF), (0, SOUTH, CROWN), (0, NORTH, CROWN), (WEST, NORTH, ROOF), MEMBRANE)
    # Continuous fine cornice at the roof edge; exposed north party wall coping.
    length = NORTH-SOUTH
    m.box(top+.05, (SOUTH+NORTH)/2, 12.86, .34, length, .2, BLACK)
    m.box(WEST-.08, (SOUTH+NORTH)/2, 12.72, .3, length, .32, "a06a5a")
    m.box(-.35, NORTH-.15, 12.9, 10.9, .34, .86, REAR, top=False)
    m.box(-.35, NORTH-.15, 13.76, 11.05, .46, .1, "cfd4cf")


def railing(m, ring, z, h=1.05):
    """Open roof-deck rail: a few posts and lines rather than a solid screen."""
    for a, b in zip(ring, ring[1:]):
        m.beam((*a, z+h), (*b, z+h), .045, IRON, 4)
        if m.detail:
            for k in (.35, .7):
                m.beam((*a, z+k), (*b, z+k), .02, IRON, 3)
        n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/(1.5 if m.detail else 3)))
        for j in range(n+1):
            x, y = (u+(v-u)*j/n for u, v in zip(a, b))
            m.box(x, y, z, .08, .08, h, IRON, bottom=False)


def roof(m):
    def deck(x0, y0, x1, y1, z, paint):
        m.box((x0+x1)/2, (y0+y1)/2, 13.0, x1-x0, y1-y0, z-13, CEDAR, top=paint, bottom=False)
        if m.detail:
            n = int((y1-y0)/.55)
            for j in range(1, n):
                m.box((x0+x1)/2, y0+(y1-y0)*j/n, z+.012, x1-x0-.1, .035, .01, CEDAR, bottom=False)
    deck(-3.0, 13.75, 3.1, 17.3, 13.52, DECK)                    # No. 16
    railing(m, [(3.05, 13.8), (3.05, 17.25)], 13.52)
    railing(m, [(-2.95, 17.25), (-2.95, 13.8), (-1.6, 13.8)], 13.52)
    deck(-5.35, 2.95, .85, 7.3, 13.72, DECK)                     # No. 12
    railing(m, [(.8, 7.25), (-5.3, 7.25), (-5.3, 3.0), (.8, 3.0), (.8, 7.25)], 13.72)
    deck(-3.5, -2.45, 2.65, 1.3, 13.52, "b9977f")                # No. 10
    railing(m, [(-3.45, 1.25), (-3.45, -2.4), (.4, -2.4)], 13.52, .9)

    # Chimneys on the party walls: x, y, width, depth, top.
    for x, y, w, d, top in [(-2.0, 8.3, 1.5, .85, 14.35), (3.3, 7.62, 1.35, .7, 14.45),
                            (2.35, 12.95, 1.1, .8, 14.2), (-3.35, 2.25, 1.0, .85, 15.25),
                            (3.75, 2.2, .85, .8, 14.15), (3.25, -2.9, .8, .85, 14.35),
                            (-3.2, -7.95, 1.35, 1.0, 14.6), (3.6, -8.1, 1.2, .75, 14.35),
                            (-3.2, -13.35, 1.1, .75, 14.2), (3.9, -12.9, 1.4, 1.5, 14.2),
                            (-3.35, -17.0, 1.0, .7, 14.2)]:
        m.box(x, y, 13, w, d, top-13.12, REAR, bottom=False)
        m.box(x, y, top-.12, w+.14, d+.14, .12, "a39a8e")
        if m.detail:
            for s in (-.25, .25):
                m.column(x+s*w, y, top, .13, .3, "c98f74", 7)
    m.column(-3.2, 7.75, 13, .11, 3.0, metal("8f979b"), 6)       # tall flue
    m.box(-3.2, 7.75, 13, .55, .55, 1.3, REAR, bottom=False)

    # Stair bulkheads and raised hatches.
    for x, y, w, d, top, c in [(1.1, -6.35, 2.3, 1.75, 14.3, "a7adaf"), (-.35, -11.85, 1.35, 1.7, 14.6, "8f979b"),
                               (1.6, 1.65, 1.5, .8, 14.35, "a7adaf"), (-.8, 14.5, 1.9, 1.35, 14.2, "a48d73"),
                               (1.65, -3.0, 1.3, .8, 14.3, "a7adaf")]:
        m.box(x, y, 13, w, d, top-13.1, c, bottom=False)
        m.box(x, y, top-.1, w+.12, d+.12, .1, "c7cbca")
        if m.detail and d > 1.5:
            m.wall((x-w/2, y+d/2), (x-w/2, y-d/2)).panel(d/2, 13.2, .7, .95, PANE, .04)
    # Low skylights. Glazing stays dark at night.
    for x, y, w, d in [(-3.2, 12.1, 2.4, .85), (-.2, 11.5, 1.05, .95), (-.3, 9.0, 1.1, 1.0),
                       (3.4, -9.8, 1.4, 1.1), (-.9, -8.7, 1.1, 1.0), (-4.2, -6.4, .8, .7),
                       (0, -14.75, 1.3, .8), (2.7, 13.7, .9, .6)]:
        m.box(x, y, 13, w, d, .52, "d3d6d2", bottom=False)
        if m.detail:
            m.box(x, y, 13.52, w-.18, d-.18, .03, glass("71848d"), bottom=False)


def yard(m):
    # Back porch of No. 4 and the top iron balcony behind No. 16.
    m.box(-7.15, -15.6, 3.0, 2.5, 3.3, .2, CEDAR)
    railing(m, [(-5.95, -13.98), (-8.35, -13.98), (-8.35, -17.2), (-5.95, -17.2)], 3.2, 1)
    for y in (-14.05, -17.1):
        m.box(-8.27, y, BASE, .16, .16, 3-BASE, CEDAR)
    m.box(-6.4, 14.5, 9.75, .95, 2.5, .08, IRON)
    railing(m, [(-5.95, 13.28), (-6.85, 13.28), (-6.85, 15.72), (-5.95, 15.72)], 9.83, 1)


def build(m):
    shell(m)
    for i in range(7):
        front(m, i)
        rear(m, i)
    roof(m)
    yard(m)
