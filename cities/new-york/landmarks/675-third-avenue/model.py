"""675 Third Avenue, bronze curtain wall slab. Local west faces the avenue."""
from art import glass, metal, warm, window

PLACE = dict(name="675 Third Avenue", at=[-73.9738736, 40.7510427],
             angle=-28.9, group="tower", detail=80, replace=[[0, 0, 6, 6]],
             view=[2, -10, 62, 18.15, 52, 46], anchor=[3.8, -9.8, 115])

GROUND, STOREY = 8.2, 3.454
WING, SHOULDER, ROOF = 21.9, 67.1, 110.7
X0, X1, S, N, N2 = -4.8, 12.5, -29.7, 10.2, 19.4
W0, WS = -11.7, -22.3
BRONZE = metal("716653")
FIN = metal("92846a")
DARK = metal("38342d")
CROWN = metal("5f5646")
SILL = metal("9b8d72")
STONE = "a8a398"
SHADE = glass("34414b")
PANES = [glass(c) for c in ("4c5e6c", "2b3841", "5c6d78")]
ROOMS = [window("8a8878"), warm("80745f"), window("75828a")]


def fin(m, wall, s, low, high, half, out):
    """A folded column cover, two faces meeting at a sharp nose."""
    a, b, c = wall.xy(s-half, .03), wall.xy(s, out), wall.xy(s+half, .03)
    m.quad((*a, low), (*b, low), (*b, high), (*a, high), FIN)
    m.quad((*b, low), (*c, low), (*c, high), (*b, high), FIN)
    m.tri((*a, high), (*b, high), (*c, high), FIN)


def offices(m, a, b, majors, rows, top, seed, start=lambda s: 0, base=GROUND):
    """Paired windows between folded covers. Rows count from the second floor."""
    wall = m.wall(a, b)
    length, count = wall.length, majors*2
    step = length/count
    lows = [start((i+.5)*step) for i in range(count)]
    for row in range(min(lows), rows):
        z = GROUND + row*STOREY
        open_bays = [i for i in range(count) if lows[i] <= row]
        left, right = open_bays[0]*step, (open_bays[-1]+1)*step
        wall.panel((left+right)/2, z+.92, right-left, 2.14, SHADE, .05)
        if m.detail:
            wall.panel((left+right)/2, z+.8, right-left, .12, SILL, .1)
            wall.panel((left+right)/2, z+3.06, right-left, .09, DARK, .1)
        for i in open_bays:
            s = (i+.5)*step
            key = ((i//2+3)*(row+5)*37 + seed*61 + row*row*17 + i*23) % 101
            if key < 14:
                wall.panel(s, z+.97, step-.5, 2.04, ROOMS[key % 3], .09)
            elif m.detail and key < 52:
                wall.panel(s, z+.97, step-.5, 2.04, PANES[key % 3], .09)
            elif m.detail and key < 62:
                wall.panel(s, z+1.95, step-.5, 1.06, "a7a397", .09)
    head = GROUND + rows*STOREY
    for i in range(count+1):
        row = min(lows[max(0, i-1)], lows[min(count-1, i)])
        low = max(base, GROUND + row*STOREY)
        if i % 2:
            fin(m, wall, i*step, low, min(head+.25, top), .17, .24)
        else:
            s = min(length-.27, max(.27, i*step))
            fin(m, wall, s, low, top, .27, .42)
    if top-head > 2:
        wall.panel(length/2, head+.12, length, top-head-.5, CROWN, .05)
        if m.detail:
            for z in (head+.12, top-.42):
                wall.panel(length/2, z, length, .14, SILL, .1)
    return wall


def parapet(m, x0, y0, x1, y1, z, height, tint=BRONZE, thick=.36, skip=""):
    """An upstand inside the facade line, z to z+height."""
    t = thick
    for side, x, y, w, d in (("s", (x0+x1)/2, y0+t/2, x1-x0, t),
                             ("n", (x0+x1)/2, y1-t/2, x1-x0, t),
                             ("w", x0+t/2, (y0+y1)/2, t, y1-y0-2*t),
                             ("e", x1-t/2, (y0+y1)/2, t, y1-y0-2*t)):
        if side not in skip:
            m.box(x, y, z, w, d, height, tint, top=SILL, bottom=False)


def street(m):
    ring = [(W0, WS), (X0, WS), (X0, S), (X1, S), (X1, 25.9), (-13, 25.9),
            (-13, N2), (W0, N2)]
    m.prism(ring, 0, GROUND, DARK, cap=False)
    # +1 at an outer corner, -1 where the plaza cuts into the block.
    turn = [1, -1, 1, 1, 1, 1, 1, -1]
    bays = {0: 2, 1: 2, 2: 5, 4: 7, 5: 2, 7: 12}
    for k, wall in enumerate(m.walls(ring)):
        if k not in bays:
            continue
        n, length = bays[k], wall.length
        step = length/n
        for i in range(n):
            s = (i+.5)*step
            lobby = k == 2 and i == 4
            bright = lobby or (i*5+k*3) % 4 == 0
            wall.panel(s, .45, step-.95, 5.2,
                       warm("a08d6c") if bright else glass("53636a"), .06)
            if m.detail:
                wall.panel(s, 3.3, step-.95, .1, FIN, .12)
                wall.panel(s, .45, .09, 5.2, FIN, .12)
                for z in (6.05, 6.35, 6.65):
                    wall.panel(s, z, step-.95, .1, BRONZE, .1)
        for i in range(n+1):
            s = min(length-.36, max(.36, i*step))
            wall.box(s, 0, .72, .62, 7.15, BRONZE, .16, top=False)
        # The deep fascia flares outward beneath the curtain wall, with
        # mitred joints at both the outer and the inside corners.
        def edge(z, out):
            return (wall.pt(-turn[k]*out, z, out),
                    wall.pt(length+turn[(k+1) % len(ring)]*out, z, out))
        (a, b), (d, c), (f, e) = edge(7.1, .5), edge(GROUND, .3), edge(GROUND, 0)
        h, g = edge(7.1, 0)
        m.quad(a, b, c, d, BRONZE)
        m.quad(d, c, e, f, FIN)
        m.quad(h, g, b, a, DARK)
    # East 42nd Street entrance and its flat canopy.
    m.box(10.8, S-1.55, 4.35, 4.6, 2.5, .3, DARK, top=BRONZE)
    if m.detail:
        for x in (9.75, 10.8, 11.85):
            m.box(x, S-.2, .1, .11, .16, 3.3, FIN)
        m.light(10.8, S-1.7, 4.2, 6, "ffd29a", False)
        # Stone planters and benches in the small corner plaza.
        for x, y, w, d in ((-10.6, -26.2, 1.1, 5), (-7.4, -28.8, 3.2, 1)):
            m.box(x, y, 0, w, d, .62, STONE, bottom=False)
            m.box(x, y, .62, w-.25, d-.25, .4, "5d7450", bottom=False)


def rooftop(m):
    deck, well = ROOF-1.5, ROOF-3
    parapet(m, X0, S, X1, N, well, ROOF-well)
    m.cap([(X0, -17.7), (X1, -17.7), (X1, N), (X0, N)], deck, "8b8e8d")
    m.cap([(X0, S), (X1, S), (X1, -17.7), (X0, -17.7)], well, "5c5d59")
    m.box(-1.2, -17.75, well, 6.3, .3, ROOF-well-.5, BRONZE, bottom=False)
    # Pale membrane west and north of the gravel-topped lift housing.
    for x, y, w, d in ((-1.85, -7.2, 4.1, 17.4), (6.7, 6.7, 9.6, 5)):
        m.box(x, y, deck, w, d, .1, "e4e3dc", bottom=False)
    m.box(7.05, -8.3, well, 10.3, 18.8, 114.5-well, "6d6559",
          top="75655a", bottom=False)
    if m.detail:
        parapet(m, 1.9, -17.7, 12.2, 1.1, 114.5, .16, thick=.22)
        m.box(4.2, 2.1, deck, 4, 1.7, 1.9, glass("92a7ae"), bottom=False)
        for x, y in ((3.5, 0), (5.5, 0), (7.5, 0), (9.5, 0), (4, -15.6), (7, -15.8)):
            m.box(x, y, 114.5, .8, .45, .7, "6d7071", bottom=False)
    m.wire((9.6, -13.5, 114.5), (9.6, -13.5, 118.2), .05, "777872")
    # Timber water tank on a dunnage frame.
    m.box(-1.9, 6, deck, 3, 3, 1.25, DARK, bottom=False)
    m.column(-1.9, 6, deck+1.25, 2.05, 3.5, "85705a", 16, cap=False)
    m.column(-1.9, 6, deck+4.75, 2.2, .7, "b59d7f", 16, upper=0)
    if m.detail:
        for z in (1.8, 2.7, 3.6):
            m.column(-1.9, 6, deck+z, 2.09, .07, "4f4a43", 16, cap=False)
    # Three-cell cooling tower, positioned from the municipal survey.
    x, y = 3.4, -23.9
    m.box(x, y, well+.5, 11, 6.6, 2.9, metal("a5aaa7"), top="c4c7c1")
    for i in (-1, 0, 1):
        m.column(x+i*3.5, y, well+3.4, 1.55, .36, "b8bcb8", 16, cap="343c40")
        if m.detail:
            m.column(x+i*3.5, y, well+3.77, .36, .07, "c4c7c1", 8)
            for j in range(3):
                m.box(x+i*3.5, y, well+3.77, 2.7, .2, .04, "8d9391",
                      angle=j*1.0472, bottom=False)
    if m.detail:
        for side in (-1, 1):
            for j in range(5):
                m.box(x, y+side*3.33, well+.95+j*.45, 10.4, .08, .12, "747b79")
        m.beam((9.6, -21.2, well+.8), (9.6, -26.6, well+.8), .3, "c5c8c3", 8)


def build(m):
    street(m)
    # Opaque metal walls behind the glass, one box for each survey tier.
    m.prism([(W0, WS), (X0, WS), (X0, N2), (W0, N2)], GROUND, WING, BRONZE,
            cap=False)
    m.prism([(X0, N), (X1, N), (X1, N2), (X0, N2)], GROUND, SHOULDER, BRONZE,
            cap=False)
    m.prism([(X0, S), (X1, S), (X1, N), (X0, N)], GROUND, ROOF, BRONZE,
            cap=False)

    offices(m, (X0, S), (X1, S), 5, 28, ROOF, 1)
    offices(m, (X1, S), (X1, -17.7), 4, 28, ROOF, 2)
    offices(m, (X1, 1.1), (X1, N), 3, 28, ROOF, 3)
    offices(m, (X1, N), (X0, N), 5, 28, ROOF, 4, lambda s: 17, SHOULDER)
    offices(m, (X0, N), (X0, S), 12, 28, ROOF, 5,
            lambda s: 0 if s > 32.9 else 4)
    offices(m, (X1, N), (X1, N2), 3, 17, SHOULDER, 6)
    offices(m, (X1, N2), (X0, N2), 5, 17, SHOULDER, 7)
    offices(m, (X0, N2), (X0, N), 3, 17, SHOULDER, 8, lambda s: 4)
    offices(m, (W0, WS), (X0, WS), 2, 4, WING, 9)
    offices(m, (W0, N2), (W0, WS), 12, 4, WING, 10)
    offices(m, (X0, N2), (W0, N2), 2, 4, WING, 11)
    # Plain metal at the lift core, jointed only in the close model.
    core = m.wall((X1, -17.7), (X1, 1.1))
    core.panel(core.length/2, GROUND, core.length, ROOF-GROUND, CROWN, .05)
    if m.detail:
        for i in range(1, 6):
            core.panel(i*core.length/6, GROUND, .08, ROOF-GROUND, DARK, .09)
    # Ribbed covers turn both avenue corners of the slab.
    for x, y, low in ((X0, S, GROUND), (X0, N, WING), (X1, S, GROUND)):
        m.column(x, y, low, .48, ROOF-low+.08, FIN, 8, phase=.3927)
    for x, y, high in ((W0, WS, WING), (W0, N2, WING), (X0, N2, SHOULDER)):
        m.column(x, y, GROUND if x == W0 else WING, .34,
                 high-(GROUND if x == W0 else WING), FIN, 8, phase=.3927)

    # Low roofs: retail strip, avenue wing and the planted north shoulder.
    m.cap([(-13, N2), (X1, N2), (X1, 25.9), (-13, 25.9)], GROUND+.02, "7c7a72")
    parapet(m, -13, N2, X1, 25.9, GROUND, .55, skip="s")
    m.box(-7.8, 22.6, GROUND+.02, 8, 4.4, .16, "6e5d4c", bottom=False)
    m.cap([(W0, WS), (X0, WS), (X0, N2), (W0, N2)], WING, "77797a")
    m.box(-7.7, -5.6, WING, 4.3, 25, .3, "9a9c9a", bottom=False)
    m.cap([(X0, N), (X1, N), (X1, N2), (X0, N2)], SHOULDER, "7f7d74")
    parapet(m, X0, N, X1, N2, SHOULDER, .8, skip="s")
    m.box(9.7, 14.6, SHOULDER, 4, 7.4, .28, "65704a", bottom=False)
    m.box(1.4, 14.6, SHOULDER, 10.6, 7, .12, "a3a69f", bottom=False)
    if m.detail:
        path = [(X0, WS+.25), (W0+.25, WS+.25), (W0+.25, N2-.25), (X0, N2-.25)]
        for z in (.5, 1):
            m.rail([(*p, WING+z) for p in path], .035, DARK, 4)
        for i in range(17):
            m.box(W0+.25, WS+.25+i*41.2/16, WING, .06, .06, 1, DARK, bottom=False)
        m.box(-8, -17, WING, 1.7, 1.7, .9, "a9aca7", bottom=False)
    rooftop(m)
