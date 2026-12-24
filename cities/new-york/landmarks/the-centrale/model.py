"""Folded glass and terracotta tower with a west shoulder over a louvred base.

Local +y faces 50th Street and -x faces Lexington Avenue.
"""
from art import ceramic, glass, metal, rectangle, warm, window
from details import shrub

PLACE = dict(name="The Centrale", at=[-73.97185165, 40.7560338], angle=-29.164,
             group="tower", order=157, detail=84, view=[0, 1, 150, 17.05, 52, 200],
             anchor=[4.1, 1.75, 244.4], replace=[[-1.26, -0.56, 9, 9]])

# Survey corners. The drive passes below the tower at the east lot line.
WEST, EAST, DRIVE = -15.5, 15.5, 9.7
SOUTH, BACK, FRONT = -15.3, -7.4, 10.9
TERRACE = [(WEST, FRONT), (4.9, FRONT), (-1.6, 12.2), (-1.5, 14.6), (WEST, 15.3)]
SHOULDER = -7.3

BASE, WING, CROWN, TOP = 31, 73, 227.4, 244.4
# Bottom, top, storeys, inset. The folds reverse at each break.
TIERS = [(BASE, WING, 12, 0), (WING, 105, 9, .12), (105, 122, 5, .3), (122, 159, 11, .42),
         (159, 177, 5, .6), (177, 213, 11, .72), (213, CROWN, 4, .9)]

CREAM, COCOA = ceramic("ecdec6"), ceramic("8a7365")
PANES = [glass(c) for c in ("6a94b1", "608aa8", "749cb6")]
SKY = glass("78a9ca")
ROOMS = [window(c) for c in ("8b9aa0", "7f97a5", "969d9b")]
FRAME = metal("33444f")
CONCRETE, SCREEN, SLAT = "a9a6a0", "4d5154", metal("c9c3b9")
ROOF = "c9cbc8"
FOLD = .55


def folds(wall, ribs, flip):
    """Yield start, end, depths and role along a sawtooth wall."""
    step = wall.length/(ribs+.65)
    pane, rib = step*.65, step*.29
    s = 0
    for j in range(ribs+1):
        end = wall.length if j == ribs else s+pane
        yield s, end, 0, 0, "glass"
        if j < ribs:
            a, b = (end, end+rib) if not flip else (end+step-pane-rib, end+step-pane)
            if flip:
                yield end, a, 0, -FOLD, "return"
                yield a, b, -FOLD, 0, "rib"
            else:
                yield a, b, 0, -FOLD, "rib"
                yield b, end+step-pane, -FOLD, 0, "return"
        s = end+step-pane


def shaft(m, plan, z, top, floors, ribs, flip, tier):
    ring = []
    pitch = (top-z)/floors
    for side, wall in enumerate(m.walls(plan)):
        for bay, (a, b, p, q, role) in enumerate(folds(wall, ribs[side], flip)):
            ring.append(wall.xy(a, p))
            face = PANES[(bay//3+side+tier) % 3] if role == "glass" else CREAM if role == "rib" else COCOA
            m.quad(wall.pt(a, z, p), wall.pt(b, z, q), wall.pt(b, top, q), wall.pt(a, top, p), face)
            if role != "glass":
                continue
            # Each bay pairs a fixed pane with a narrow framed casement.
            width, middle = b-a, (a+b)/2
            vent = min(1.05, width*.32)
            c = b-vent*.72 if flip else a+vent*.72
            for row in range(floors):
                f = z+row*pitch
                seed = (row+tier*13+7)*(bay+3)*131+(side+5)*(row+11)*57+bay*719
                key = seed*seed//97 % 100
                if key < 17:
                    m_width = width-vent*1.5
                    s = a+m_width/2 if flip else b-m_width/2
                    wall.panel(s, f+.28, m_width-.16, pitch-.5, ROOMS[key % 3], .06)
                if m.detail:
                    wall.panel(middle, f-.07, width, .15, FRAME, .09)
                    wall.panel(c, f+.75, vent, pitch-1.25, glass("46667d"), .07)
    m.cap(ring, top, ROOF)


def crown(m, plan, ribs):
    """Unoccupied glass screen, open to the sky and notched at every fold."""
    ring, rim, notch = [], TOP-1.5, TOP-1.35
    for side, wall in enumerate(m.walls(plan)):
        for a, b, p, q, role in folds(wall, ribs[side], False):
            ring.append(wall.xy(a, p))
            paint = SKY if role == "glass" else CREAM if role == "rib" else COCOA
            u, v = (TOP if p == 0 else notch), (TOP if q == 0 else notch)
            if role == "return":
                u = v = notch
            corners = [wall.pt(a, CROWN, p), wall.pt(b, CROWN, q), wall.pt(b, v, q), wall.pt(a, u, p)]
            m.quad(*corners, paint)
            back = [wall.pt(b, rim, q-.06), wall.pt(a, rim, p-.06), wall.pt(a, u, p-.06), wall.pt(b, v, q-.06)]
            m.quad(*back, "8fa9b8" if role == "glass" else COCOA)
            if m.detail and role == "glass":
                for j in range(1, 4):
                    wall.panel((a+b)/2, CROWN+j*(TOP-CROWN)/4, b-a, .16, FRAME, .07)
                wall.panel((a+b)/2, CROWN, .13, TOP-CROWN, FRAME, .07)
    xs, ys = zip(*plan)
    x, y, w, d = sum(xs)/4, sum(ys)/4, max(xs)-min(xs)-2, max(ys)-min(ys)-2
    well = rectangle(x, y, w, d)
    m.cap(ring, rim, "9da5a7", holes=[well[::-1]])
    deck = 238.2
    m.sides(well[::-1], deck, well[::-1], rim, "8c979c")
    m.cap(well, deck, "adb1af")
    # Cooling units to the east, long housings and a facade cradle to the west.
    white, dark = "dfe1dc", "4e5a61"
    m.box(x+w*.36, y-.4, deck, 4.3, 8.4, 2.9, white, bottom=False)
    for v in (-2.4, 1.6):
        m.column(x+w*.36, y+v, deck+2.9, 1.65, .4, dark, 14 if m.detail else 8)
        if m.detail:
            m.column(x+w*.36, y+v, deck+3.3, .5, .12, white, 8)
    m.box(x-.5, y-4.2, deck, 10.5, 4, 2.5, white, bottom=False)
    m.box(x+.4, y+2.2, deck, 8.6, 2.2, 1.9, "cfd3d0", bottom=False)
    m.box(x-w*.38, y-.8, deck, 2.5, 9, 3.4, white, bottom=False)


def louvres(m, wall, a, b, z, top, out, folds_each=3.9):
    """Dense vertical slats between broad folded pilasters."""
    n = max(1, round((b-a)/folds_each))
    step = (b-a)/n
    wall.box((a+b)/2, z, b-a, .3, top-z, SCREEN if m.detail else "85837e", out-.15)
    for j in range(n+1):
        s = min(max(a+j*step, a+.4), b-.4)
        wall.box(s, z-.15, .8, .42, top-z+.4, SLAT, out+.2)
        if m.detail and j < n:
            for k in range(1, 5):
                wall.panel(a+(j+k/5)*step, z-.1, .3, top-z+.3, SLAT, out+.24)


def base(m):
    # Leave the porte cochere open from street to street.
    m.prism([(WEST, SOUTH), (DRIVE, SOUTH), (DRIVE, FRONT), (WEST, FRONT)], -3, 6, CONCRETE, cap=False)
    m.prism(rectangle(EAST-.25, (BACK+FRONT)/2, .5, FRONT-BACK), -3, 6, CONCRETE, cap=False)
    body = [(WEST, BACK), (EAST, BACK), (EAST, FRONT), (WEST, FRONT)]
    m.prism(body, 6, BASE, CONCRETE, ROOF, bottom=True)
    m.prism([(WEST, SOUTH), (DRIVE, SOUTH), (DRIVE, BACK), (WEST, BACK)], 6, 22, CONCRETE, "a4aaab")

    north = m.wall((EAST, FRONT), (WEST, FRONT))
    louvres(m, north, 0, 31, 21.2, BASE-.3, .55)
    louvres(m, north, 0, 25, 16.8, 21, .2)
    louvres(m, north, 0, 7.4, 6.2, 16.6, .2)
    # Great room above the garden terrace. A few bays glow at dusk.
    for j in range(6):
        s = 9.4+j*3.3
        north.panel(s, 11.6, 3.15, 5.1, warm("9b8a70") if j in (1, 2, 4) else glass("3f5968"), .12)
        if m.detail:
            north.panel(s, 14.2, 3.15, .12, FRAME, .16)

    m.prism(TERRACE, -3, 11.4, "77787a", "d9d5ca")
    front = m.wall(TERRACE[3], TERRACE[4])
    louvres(m, front, 0, front.length, 5.9, 12.3, .3, 3.5)
    front.box(front.length/2+1, 4.7, front.length-2, 1.5, .9, "4b5054", .5)
    for j in range(4):
        front.panel(2.9+j*3, .3, 2.6, 4.1, warm("92836c") if j in (1, 2) else glass("44545c"), .1)
    entry = m.wall((DRIVE, FRONT), (4.9, FRONT))
    entry.panel(2.4, .2, 2.6, 4.2, warm("8f7a5e"), .1)
    m.light(12.5, 11.5, 5, 7, "ffc982")
    if m.detail:
        m.box(-5, 12.6, 11.4, 7, .8, .5, "565b59", bottom=False)
        for j in range(5):
            shrub(m, -7.8+j*1.4, 12.6, 11.8, .5, n=6)


def build(m):
    base(m)
    for tier, (z, top, floors, inset) in enumerate(TIERS):
        west = WEST if tier == 0 else SHOULDER+inset
        plan = [(west, BACK+inset), (EAST-inset, BACK+inset), (EAST-inset, FRONT-inset), (west, FRONT-inset)]
        n = 7 if tier == 0 else 5
        shaft(m, plan, z, top, floors, (n, 3, n, 3), tier % 2, tier)
    k = 1.35
    crown(m, [(SHOULDER+k, BACK+k), (EAST-k, BACK+k), (EAST-k, FRONT-k), (SHOULDER+k, FRONT-k)], (5, 3, 5, 3))
    # Clear balustrade around the west terrace.
    rail = [(SHOULDER, FRONT-.9), (WEST+.4, FRONT-.9), (WEST+.4, BACK+.9), (SHOULDER, BACK+.9)]
    for a, b in zip(rail, rail[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, WING, w.length, .12, 1.15, glass("9fc3d3"))
