"""Narrow brick apartment house on the 22nd Street corner, under a green metal roof.

Local +X runs along West 22nd Street toward Fifth Avenue, +Y toward 23rd.
"""
from art import brick, glass, warm, window, metal, standing_seam
from lofts import escape

PLACE = dict(name="172 Fifth Avenue", at=[-73.9903106, 40.7411102], angle=-28.97,
             group="building", view=[1, 0, 10.5, 19.35, 56, -34],
             replace=[[-.56, .76, 3, 3]], detail=46)

BRICK = brick("8c6453")
RELIEF = "9c7563"
SHADE = "5b4136"
STONE = "e6d6bd"
TRIM = "f1e4cd"
FRAME = "3b3735"
IRON = "34363a"
ROOF = standing_seam("84b59c")
FASCIA = "4c554f"
AWNING = "3f70ab"
DARK = glass("4b5f69")

# Survey plan: W is the end of the full lot, M the start of the tall block.
W, M, E = -15.29, -12.80, 15.29
S, N = -3.745, 3.715
BASE, EAVE, RIDGE = 5.3, 22.4, 23.9
FLOOR = 3.16
FLAT = -7.5                       # east end of the flat service roof

# Distance from the west corner of the tall block, and width.
SOUTH = [(1.55, 1.3), (3.75, .62), (5.95, 1.3), (8.75, 1.3), (10.85, .62), (12.25, .62),
         (14.4, 1.3), (16.75, 1.3), (18.8, .62), (20.75, 1.3), (23.55, 1.3), (26.4, 1.3)]
EAST = [(2.25, 1.4), (5.3, 1.4)]
SHOPS = [(6.25, 3.3), (10.3, 3.3), (14.35, 3.3), (18.4, 3.3), (22.95, 4.0)]


def build(m):
    walls = shell(m)
    roof(m)
    south, east, rear = walls
    for k, (wall, bays) in enumerate([(south, SOUTH), (east, EAST), (rear, [(3.05, 1.3)])]):
        for row in range(5):
            for j, (s, w) in enumerate(bays):
                on = (j*5+row*3+k*4+row*j) % 11 in (1, 6, 8) and w > 1
                corner = k == 1 or (k == 0 and j in (0, len(bays)-1))
                sash(m, wall, s, BASE+.62+row*FLOOR, w, row, on, corner)
    street(m, south, east)
    if m.detail:
        trim(m, south, east, rear)


def shell(m):
    # Shop floor, with the entrance cut back behind a free corner pier.
    shop = [(M, S), (13.2, S), (13.2, -1.55), (E, -1.55), (E, N), (M, N)]
    m.prism(shop, -.3, BASE-.35, STONE, cap=False)
    m.box(E-.36, S+.36, -.3, .72, .72, BASE-.05, STONE, top=False, bottom=False)
    m.cap([(13.2, S), (E, S), (E, -1.55), (13.2, -1.55)], .09, "77716a")
    block = [(M, S), (E, S), (E, N), (M, N)]
    m.prism(block, BASE-.35, BASE, STONE, cap=False, bottom=True)
    m.prism(block, BASE, EAVE, BRICK, cap=False)
    # One-storey residential entrance bay beside the neighbour.
    bay = [(W, S), (M, S), (M, N), (W, N)]
    m.prism(bay, -.3, 5.15, STONE, cap="a39c91")
    m.box((W+M)/2, S+.14, 5.15, M-W, .28, .42, TRIM, bottom=False)
    return m.wall((M, S), (E, S)), m.wall((E, S), (E, N)), m.wall((M, N), (M, S))


def roof(m):
    q = .24
    s, e, w = S-q, E+q, M-q
    run = 3.7
    a, b = (w+run, 0, RIDGE), (e-run, 0, RIDGE)
    z = EAVE+.16
    m.quad((w, s, z), (e, s, z), b, a, ROOF)
    m.tri((e, s, z), (e, N, z), b, ROOF)
    m.quad((e, N, z), (FLAT, N, z), (FLAT, 0, RIDGE), b, ROOF)
    m.tri((w, 0, z), (w, s, z), a, ROOF)
    # The north-west quarter is a flat service roof cut into the slopes.
    m.quad((FLAT, 0, z), (w, 0, z), a, (FLAT, 0, RIDGE), RELIEF)
    m.tri((FLAT, N, z), (FLAT, 0, z), (FLAT, 0, RIDGE), RELIEF)
    m.cap([(w, 0), (FLAT, 0), (FLAT, N), (w, N)], z, "77756f")
    m.prism([(w, s), (e, s), (e, N), (w, N)], EAVE-.06, z, FASCIA, cap=False, bottom=True)
    # Stair bulkhead with a pale skylight, and the boiler chimney.
    m.box(-7.6, 1.55, z, 2.0, 2.3, 2.05, "8b8780", top="d8d5cb", bottom=False)
    m.box(-12.25, 3.1, z, .92, .92, 2.75, BRICK, top="e2ddd1", bottom=False)
    if m.detail:
        m.box(-12.25, 3.1, z+2.5, 1.08, 1.08, .2, TRIM)
        m.column(-12.25, 3.1, z+2.75, .2, .75, metal("a8adae"), 8)
        m.box(-7.6, 1.55, z+2.05, 1.2, 1.4, .16, glass("8ea3a8"), bottom=False)
        m.box(-7.6, .39, z+.1, .8, .05, 1.75, "5d6362")
        m.box((w+FLAT)/2, N-.08, z, FLAT-w, .16, .5, RELIEF, bottom=False)
        m.box(w+.08, N/2, z, .16, N, .5, RELIEF, bottom=False)
        m.beam(a, b, .06, "9cc4ae", 4)
        for x, y in [(-2.4, -1.5), (3.1, -1.8), (7.6, -1.45)]:
            m.column(x, y, 22.9, .07, .85, "9da59f", 6)


def sash(m, wall, s, z, w, row, on, corner):
    h = 1.95 if w > 1 else 1.45
    z += 1.95-h
    pane = window("66767d") if on else DARK
    if not m.detail:
        wall.panel(s, z, w, h, pane, .06)
        return
    wall.panel(s, z, w, h, FRAME, .03)
    wall.panel(s, z+.08, w-.16, h-.16, pane, .055)
    wall.panel(s, z+h*.49, w-.1, .075, FRAME, .08)
    wall.box(s, z-.13, w+.22, .2, .13, STONE if row == 0 else RELIEF, .05)
    if row == 0 and w > 1:
        wall.box(s, z+h+.03, w+.28, .12, .24, STONE, .05)
    if row in (1, 3) and corner:
        # Three small arches stand on pale impost blocks.
        step = (w+.16)/3
        for k in (-1, 0, 1):
            wall.arch(s+k*step, z+h+.1, step+.08, .42, RELIEF, .04, 6)
            wall.arch(s+k*step, z+h+.1, step-.14, .3, SHADE, .06, 6)
        for k in range(4):
            wall.box(s+(k-1.5)*step, z+h+.02, .15, .14, .12, TRIM, .06)


def awning(m, wall, s, w):
    top, low, d = 4.12, 3.3, 1.05
    a, b = s-w/2, s+w/2
    m.quad(wall.pt(a, low, d), wall.pt(b, low, d), wall.pt(b, top, .06), wall.pt(a, top, .06), AWNING)
    m.quad(wall.pt(a, low-.2, d), wall.pt(b, low-.2, d), wall.pt(b, low, d), wall.pt(a, low, d), AWNING)
    if m.detail:
        m.quad(wall.pt(a, top, .05), wall.pt(b, top, .05), wall.pt(b, low, d-.02), wall.pt(a, low, d-.02), "315987")
        m.tri(wall.pt(a, low, .06), wall.pt(a, low, d), wall.pt(a, top, .06), AWNING)
        m.tri(wall.pt(b, low, d), wall.pt(b, low, .06), wall.pt(b, top, .06), AWNING)


def shopfront(m, wall, s, w, n, lit):
    """Separate panes keep the displays from reading as one glowing strip."""
    if m.detail:
        wall.panel(s, .12, w, 4.1, FRAME, .03)
    step = w/n
    for i in range(n):
        c = s+(i+.5)*step-w/2
        wall.panel(c, .62, step-.12, 2.55, warm("78888b") if i in lit else DARK, .06)
        if m.detail:
            wall.panel(c, 3.3, step-.12, .78, DARK, .06)


def street(m, south, east):
    for i, (s, w) in enumerate(SHOPS):
        shopfront(m, south, s, w, 2 if i < 4 else 3, (i % 2,))
        awning(m, south, s, w)
    # Fifth Avenue display to the right of the recessed corner entrance.
    shopfront(m, east, 4.65, 4.55, 3, (0, 2))
    for s in (3.5, 5.8):
        awning(m, east, s, 2.15)
    inner = m.wall((13.2, S), (13.2, -1.55))
    shopfront(m, inner, 1.1, 1.9, 1, ())
    door = m.wall((13.2, -1.55), (E, -1.55))
    shopfront(m, door, 1.05, 1.8, 2, (0,))
    # Residential doorway: broad stone arch, fanlight and dark timber door.
    entry = m.wall((W, S), (M, S))
    entry.arch(1.245, 0, 1.98, 3.9, TRIM, .05, 12 if m.detail else 6)
    entry.arch(1.245, 0, 1.52, 3.6, "2e2b29", .08, 12 if m.detail else 6)
    entry.arch(1.245, 2.86, 1.32, .66, warm("a88a55"), .11, 12 if m.detail else 6)
    # Service door and small shop window next to it.
    south.panel(1.15, .05, 1.0, 2.45, "55504a", .06)
    south.panel(3.1, 1.0, 1.35, 2.3, DARK, .06)


def trim(m, south, east, rear):
    for wall, front in ((south, True), (east, True), (rear, False)):
        L = wall.length
        if front:
            # Dentiled belts above the shops and below the top floor.
            for z in (BASE-.2, BASE+4*FLOOR+.12):
                wall.box(L/2, z, L+.12, .24, .2, TRIM, .06)
                n = round(L/.42)
                for i in range(n):
                    wall.panel((i+.5)*L/n, z-.15, .2, .15, TRIM, .07)
            # Slightly projecting brick corners, each with a stone strap.
            for s in (.36, L-.36):
                wall.box(s, BASE, .72, .12, EAVE-BASE-.06, BRICK, .01, top=False)
                wall.box(s, BASE+4*FLOOR-.62, .34, .16, .66, STONE, .035)
                wall.box(s, EAVE-1.15, .62, .18, .5, STONE, .03)
            # Corbelled arcade below the eaves.
            a, b = .8, L-.8
            wall.box(L/2, EAVE-.42, b-a, .16, .36, RELIEF, .04)
            n = round((b-a)/.82)
            step = (b-a)/n
            for i in range(n):
                s = a+(i+.5)*step
                wall.arch(s, EAVE-1.0, step-.02, .6, RELIEF, .035, 5)
                wall.arch(s, EAVE-1.0, step-.24, .47, SHADE, .06, 5)
    # Blank sign fascias.
    south.box(22.95, 4.28, 4.0, .1, .52, "31373b", .05)
    east.box(4.65, 4.28, 4.5, .1, .52, "31373b", .05)
    # Two street escapes and the narrow one on the rear wall.
    floors = [BASE+.42+i*FLOOR for i in range(5)]
    escape(south, 7.35, 4.5, floors, 1.15, IRON)
    escape(south, 22.15, 4.5, floors, 1.15, IRON)
    escape(rear, 3.6, 3.4, floors[1:], 1.0, IRON)
    # Shallow iron balconies on Fifth Avenue.
    for s, w in EAST:
        z = BASE+.42
        east.box(s, z, w+.5, .5, .07, IRON, .27)
        for h in (.45, .85):
            m.rail([east.pt(s-w/2-.25, z+h, .05), east.pt(s-w/2-.25, z+h, .5),
                    east.pt(s+w/2+.25, z+h, .5), east.pt(s+w/2+.25, z+h, .05)], .025, IRON, 3)
        for i in range(11):
            x = s+(i/10-.5)*(w+.5)
            m.wire(east.pt(x, z, .5), east.pt(x, z+.85, .5), .018, IRON)
    # Terrace rail over the residential entrance.
    for h in (6.0, 6.45):
        m.beam((W+.05, S+.1, h), (M-.05, S+.1, h), .03, IRON, 4)
    for i in range(12):
        x = W+.05+i*(M-W-.1)/11
        m.wire((x, S+.1, 5.55), (x, S+.1, 6.45), .02, IRON)
    m.light(14.2, -2.7, 3.6, 5, "ffc47a")
    m.light((W+M)/2, S-.7, 3.4, 4, "ffbf74")
    for s, _ in SHOPS[::2]:
        m.light(*south.pt(s, 2.6, 1.2), 5, "ffc88a")
