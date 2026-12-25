"""219 East 42nd Street, a glass apartment slab set back over a 1963 podium."""
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="219 East 42nd Street", at=[-73.9730375, 40.750678],
             angle=-29, group="building", detail=90, replace=[[0, 0, 6, 6]],
             view=[2, -4, 62, 17.55, 52, 86], anchor=[2, 0, 109.5])

PALE = metal("c9c8c1")
PIER = metal("dedcd4")
SLAB = metal("d3d2cb")
DARK = metal("30353a")
TAUPE = metal("83776a")
PARTY = brick("8d7d6d")
DECK = "a5a199"
PANE = glass("435561")
SKY = glass("68859a")
GREEN = "627c48"
ROOMS = [window("8f9a9a"), window("a39a89"), window("7f8d94")]

# Survey plan in metres about the footprint's record point. South is 42nd.
W, E, S, N = -15.7, 24.2, -33.65, 27.05
WEST, COURT, STEP, LINK = -30.95, .55, -11.3, -11.7
FRONT, TENTH, REAR = 36.5, 39.7, 36.3
ROOF, TOP = 106.1, 109.1
TOWER = [(-13.5, -14), (19.5, -14), (19.5, 9), (17, 9), (17, 14.5), (-13.5, 14.5)]
STOREY = (ROOF-TENTH)/19


def occupied(floor, bay, face, share):
    n = (floor*739 + bay*193 + face*47 + floor*bay*13 + bay*bay*11)**2 % 101
    return ROOMS[n % 3] if n < share else None


def podium(m, wall, bays, top, face):
    """Pale spandrels, slim full-height piers and three panes to a bay."""
    first, span = 5.3, wall.length/bays
    pitch = (top-first)/8
    for row in range(8):
        z = first+row*pitch+1.35
        wall.panel(wall.length/2, z, wall.length, pitch-1.55, PANE, .05)
        for j in range(bays):
            room = occupied(row+2, j, face, 15)
            if room:
                side = -1 if (row+j) % 2 else 1
                wall.panel((j+.5)*span+side*span/6, z+.06, span*.6, pitch-1.67, room, .08)
            if m.detail:
                for k in (1, 2):
                    wall.panel((j+k/3)*span, z, .11, pitch-1.55, DARK, .11)
        if m.detail:
            wall.panel(wall.length/2, z-.1, wall.length, .1, DARK, .1)
            for j in range(bays*3):
                wall.panel((j+.5)*span/3, z-1.4, .05, 1.2, metal("aaa9a3"), .07)
    for j in range(bays+1):
        s = min(wall.length-.16, max(.16, j*span))
        if m.detail:
            wall.box(s, first, .3, .32, top-first, PIER, .1)
        else:
            wall.panel(s, first, .32, top-first, PIER, .14)
    # Storefronts sit behind a dark frame. Signs are deliberately blank.
    wall.panel(wall.length/2, 0, wall.length, first, DARK, .04)
    for j in range(bays):
        shop = warm("8d6c48") if (j*5+face) % 4 == 1 else PANE
        wall.panel((j+.5)*span, .4, span-.75, 3.6, shop, .09)
        if m.detail:
            wall.panel((j+.5)*span, .4, .09, 3.6, DARK, .13)
            wall.panel((j+.5)*span, 3.05, span-.75, .09, DARK, .13)
    if m.detail:
        wall.box(wall.length/2, 4.35, wall.length, .5, .3, metal("77716a"), .2)
        entry = (4 if face == 0 else 6)*span+span/2
        wall.box(entry, 3.7, span, 1.9, .24, metal("8a6443"), .95)
        m.light(*wall.xy(entry, 1.1), 3.4, 5, "ffd29c", False)


def base(m):
    south = [(W, S), (E, S), (E, COURT), (STEP, COURT), (STEP, LINK), (W, LINK)]
    north = [(WEST, COURT), (E, COURT), (E, N), (WEST, N)]
    # Party walls are plain. The two halves meet along COURT without a wall.
    for ring, skip, top in ((south, 2, FRONT), (north, None, REAR)):
        for i, (a, b) in enumerate(edges(ring)):
            if i == skip:
                continue
            if ring is north and i == 0:
                b = (STEP, COURT)
            street = i == (0 if ring is south else 2)
            wall = m.wall(a, b)
            wall.panel(wall.length/2, 0, wall.length, top, PALE if street else PARTY, 0)
        m.cap(ring, top, DECK)
    podium(m, m.wall((W, S), (E, S)), 9, FRONT, 0)
    podium(m, m.wall((E, N), (WEST, N)), 12, REAR, 1)

    # Tenth floor from the survey, recessed from both streets.
    upper = [(W, -29.5), (E, -29.5), (E, -11.75), (19.5, -11.75), (19.5, 3.2),
             (E, 3.2), (E, 21.3), (-22, 21.3), (-22, 19), (WEST, 19),
             (WEST, 2.65), (STEP, 2.65), (STEP, LINK), (W, LINK)]
    m.prism(upper, REAR, TENTH, PALE, cap=DECK)
    for i in (0, 6):
        w = m.wall(upper[i], upper[i+1])
        n = round(w.length/4.4)
        w.panel(w.length/2, FRONT+.55, w.length-.6, 2.2, PANE, .05)
        for j in range(n):
            room = occupied(10, j, i, 16)
            if room:
                w.panel((j+.5)*w.length/n, FRONT+.6, w.length/n-.5, 2.1, room, .08)
            if m.detail:
                w.panel((j+.5)*w.length/n, FRONT+.55, .12, 2.2, PIER, .11)
    # Two surveyed stair fronts keep the 43rd Street wall flush at the top.
    for x0, x1 in ((-14.4, 3), (18.6, E)):
        m.box((x0+x1)/2, 24.12, REAR, x1-x0, 5.64, TENTH-REAR, PALE, top=DECK, bottom=False)
    for x, w in ((W+.15, .3), (E-.15, .3)):
        m.box(x, -31.6, FRONT, w, 4.1, .9, PALE, bottom=False)
    m.box((W+E)/2, S+.15, FRONT, E-W, .3, .9, PALE, bottom=False)
    for x, y, w, d in ((-6, -32.5, 15, 1.2), (14, -32.5, 14, 1.2)):
        m.box(x, y, FRONT, w, d, 1.35, GREEN, bottom=False)
    for x, w in ((-9, 9), (4, 11), (17, 8)):
        m.box(x, -28.4, TENTH, w, 1.3, .9, GREEN, bottom=False)
    m.box((W+E)/2, -29.35, TENTH, E-W, .3, .7, PALE, bottom=False)
    if m.detail:
        # Paving joints on the 42nd Street terrace.
        for i in range(1, 8):
            m.box((W+E)/2, -27.5+i*1.65, TENTH, E-W-.8, .07, .025, "8b877f", bottom=False)


def curtain_face(m, wall, face, solid=None):
    """Glass with pale slab edges. `solid` is the panelled part of an end wall."""
    n = max(1, round(wall.length/3.3))
    span = wall.length/n
    if solid:
        a, b = solid
        wall.panel((a+b)/2, TENTH, b-a, ROOF-TENTH, TAUPE, .04)
        slots = [a+(b-a)*t for t in (.2, .5, .8)]
        for s in slots:
            wall.panel(s, TENTH, 1.5, ROOF-TENTH, PANE, .07)
    for row in range(19):
        z = TENTH+row*STOREY
        wall.panel(wall.length/2, z-.02, wall.length, .42, SLAB, .16)
        if m.detail:
            wall.panel(wall.length/2, z+.85, wall.length, .1, SLAB, .13)
        for j in range(n):
            s = (j+.5)*span
            room = occupied(row+11, j, face, 15)
            if solid and solid[0]-span/2 < s < solid[1]+span/2:
                continue
            if room:
                wall.panel(s-span/4*(1 if (row+j) % 2 else -1), z+.45,
                           span/2-.12, STOREY-.55, room, .09)
            elif m.detail and (row*17+j*7+face*5+row*j) % 9 < 3:
                wall.panel(s, z+.45, span-.12, STOREY-.55,
                           glass("86a0ae" if (row+j) % 2 else "526b7b"), .06)
        if solid:
            for j, s in enumerate(slots):
                room = occupied(row+11, j, face+3, 18)
                if room:
                    wall.panel(s, z+.45, 1.3, STOREY-.55, room, .1)
    if m.detail:
        for j in range(n*2+1):
            s = min(wall.length-.06, max(.06, j*span/2))
            if solid and solid[0] < s < solid[1]:
                continue
            wall.panel(s, TENTH, .1 if j % 2 else .17, ROOF-TENTH, DARK, .11)


def build(m):
    base(m)
    m.prism(TOWER, TENTH, ROOF, SKY, cap=DECK)
    walls = m.walls(TOWER)
    for face, wall in enumerate(walls):
        solid = {1: (5.5, 21), 5: (6, 23)}.get(face)
        curtain_face(m, wall, face, solid)
        # Pale crown at the parapet, open to the roof terrace inside.
        wall.box(wall.length/2, ROOF-.55, wall.length, .34, 1.65, SLAB, -.02)

    # Rooftop arrangement is estimated. The city photo predates the tower.
    m.box(1.5, 6.6, ROOF, 19, 8.2, TOP-ROOF, metal("777b7c"), top="b1aea6", bottom=False)
    m.box(-9.5, -12.2, ROOF, 6, 1.7, 1.5, GREEN, bottom=False)
    m.box(12.6, -12.2, ROOF, 9, 1.7, 1.5, GREEN, bottom=False)
    m.box(17.6, -3, ROOF, 1.7, 9, 1.4, GREEN, bottom=False)
    if m.detail:
        for x in (-5, -1, 3, 7):
            m.column(x, 6.6, TOP, 1.35, .35, DARK, 14, cap=metal("595f61"))
        for i in range(12):
            m.box(1.5, 2.44, ROOF+.25+i*.22, 18.6, .06, .07, DARK, bottom=False)
        for i in range(9):
            m.box(-6+i*1.4, -6.5, ROOF+2.7, .14, 5, .16, metal("8b745c"))
        for x in (-6, 5.2):
            for y in (-8.8, -4.2):
                m.box(x, y, ROOF, .16, .16, 2.7, metal("8b745c"), bottom=False)
