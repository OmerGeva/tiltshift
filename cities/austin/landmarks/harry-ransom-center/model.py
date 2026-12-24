"""Harry Ransom Center · Austin, Texas."""
from art import glass, metal, rectangle, warm

PLACE = {'name': 'Harry Ransom Center',
 'at': [-97.74119823, 30.28434917],
 'angle': -4.78,
 'group': 'attraction',
 'order': 73,
 'view': [9, -16, 11.5, 18.85, 65, -42],
 'detail': 67,
 'replace': [[0.01, -0.01, 3, 3]],
 'anchor': [-0.51, -8.33, 36.22]}

# Half dimensions of the parapet and of the stone wall beneath it.
EAVE = (29.25, 32.25)
WALL = (27.45, 30.5)
SOFFIT, LEDGE, SLAB, CORNICE, ROOF, TOP = 7.9, 9.1, 12.15, 29.3, 31.02, 32.9
CORNER, SLOT = 1.75, .72

STONE = "ded5c2"
SHELL = "d8cdb7"
CONCRETE = "cdc3b0"
PALE = "ddd6c6"
JOINT = "b0a692"
SHADE = "3b4245"
FRAME = metal("3f4a4d")
STEEL = metal("a9b2b3")
DARK = glass("4a5a5e")
AMBER = warm("b9823f")


def ring(half, inset=0):
    return rectangle(0, 0, 2*(half[0]-inset), 2*(half[1]-inset))


def bays(length):
    """Centres and width of the four stone panels between the corner piers."""
    start = CORNER+SLOT
    width = (length-2*start-3*SLOT)/4
    return [start+width/2+i*(width+SLOT) for i in range(4)], width


def archive(m):
    """Blank stone storeys. Deep slots separate four panels on each side."""
    m.prism(ring(WALL, .95), SOFFIT, CORNICE, SHADE, cap=False, bottom=False)
    m.cap(ring(WALL)[::-1], SOFFIT, "b9ad97")
    for f in m.walls(ring(WALL)):
        centres, width = bays(f.length)
        for s in centres:
            f.box(s, SLAB, width, .95, CORNICE-SLAB, STONE, -.475, False)
            # Precast sun screen over shaded glass, then a projecting ledge.
            f.panel(s, LEDGE, width, SLAB-LEDGE, DARK, -.62)
            f.box(s, SOFFIT, width+.12, 1.5, LEDGE-SOFFIT, PALE, -.3)
            n = 12
            for i in range(n):
                u = s-width/2+.17+(width-.34)*i/(n-1)
                if m.detail:
                    f.box(u, LEDGE, .34, .92, SLAB-LEDGE, PALE, -.2, False)
                elif i % 2 == 0:
                    f.panel(u+.2, LEDGE, .82, SLAB-LEDGE, PALE, .1)
            if m.detail:
                f.box(s, SLAB-.02, width+.06, .2, .3, PALE, .06)
                for j in range(1, 4):
                    f.panel(s, SLAB+j*(CORNICE-SLAB)/4, width, .1, JOINT, .025)
        # Narrow back wall where the slots meet the ledge.
        f.box(f.length/2, SOFFIT, f.length-1, .5, LEDGE-SOFFIT-.25, CONCRETE, -.8)
    for x in (-1, 1):
        for y in (-1, 1):
            k = CORNER/2+.14
            m.box(x*(WALL[0]-k), y*(WALL[1]-k), SOFFIT, CORNER, CORNER,
                  CORNICE-SOFFIT, CONCRETE, top=False)


def cornice(m):
    """Overhanging precast eave in four lengths plus a block at each corner."""
    step = .55
    inner = ring(EAVE, .75)
    m.sides(ring(EAVE, step), CORNICE, ring(EAVE, step), TOP-.12, "a69c89")
    m.cap(ring(EAVE, step)[::-1], CORNICE, "b9ad97", [ring(WALL, .9)])
    for f in m.walls(ring(EAVE)):
        extra = EAVE[0]-WALL[0]
        centres, width = bays(f.length-2*extra)
        edge = centres[0]+extra-width/2
        for s in centres:
            f.box(s+extra, CORNICE, width+.18, step, TOP-CORNICE-.12, CONCRETE, -step/2)
            if m.detail:
                for j in range(1, 7):
                    f.panel(s+extra-width/2+j*width/7, CORNICE+.06, .07,
                            TOP-CORNICE-.25, JOINT, .025)
        w = edge-.62
        for s in (w/2, f.length-w/2):
            f.box(s, CORNICE-.22, w, step, TOP-CORNICE+.1, PALE, -step/2)
    m.cap(ring(EAVE, -.03), TOP, PALE, [inner])
    m.sides(ring(EAVE, -.03), TOP-.12, ring(EAVE, -.03), TOP, PALE)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), CONCRETE)
    m.cap(inner, ROOF, "b3a999")


def roof(m):
    """Low curbs, ducts and hoods in the positions recorded by lidar."""
    for x, y, w, d, top in [(-3.5, 22.55, 7.4, 3.8, 33.47), (-3.4, -22.65, 7.4, 3.5, 33.47),
                            (-10.2, 22.65, 4.3, 3.9, 32.26), (11.3, 9.25, 4.3, 3.9, 32.27),
                            (-20.5, -.05, 3.7, 4.3, 32.26)]:
        m.box(x, y, ROOF, w, d, top-ROOF, "aaa598", top="c5bfb1", bottom=False)
        if m.detail:
            m.box(x, y, top, w+.2, d+.2, .09, "d0cabd")
    duct = "aeb0a8"
    for x, y, w, d in [(10.6, -8.75, 7.2, 1.3), (17.8, -8.0, 7.2, 1.3),
                       (-9.8, -12.15, 1.6, 7.9), (-12.2, 15.55, 7.7, 1.4)]:
        m.box(x, y, ROOF+.75, w, d, 1.25, duct)
        if m.detail:
            for sign in (-1, 1):
                a, b = (sign*w*.36, 0) if w > d else (0, sign*d*.36)
                m.box(x+a, y+b, ROOF, .3, .3, .78, "7c827e", top=False, bottom=False)
    for x, y in [(8.7, -8.6), (19.5, -8.15), (-9.6, -9.8), (-14.2, 15.8)]:
        m.column(x, y, ROOF, .42, 4.1, duct, 8 if m.detail else 5)
    for x, y in [(16, 14.85), (-19.8, -20.95), (-19.8, 20.05)]:
        m.box(x, y, ROOF, 1.9, 1.3, 1.25, "bdbeb5", bottom=False)


def atrium(m, sign):
    """One glazed lobby corner, six panes high, set behind the colonnade."""
    x, y, w, d = sign*18.45, -21.75, 8.6, 8.6
    z, top, rows, cols = .06, SOFFIT, 6, 4
    plan = rectangle(x, y, w, d)
    m.prism(plan, z, top, glass("6b5a41"), cap=False)
    h = (top-z)/rows
    for k, f in enumerate(m.walls(plan)):
        if k == 2 or k == (3 if sign > 0 else 1):
            continue
        pitch = f.length/cols
        for r in range(rows):
            for c in range(cols):
                # Timber-lined upper lobby. Stair and etched panes stay darker.
                if (r*3+c*5+k) % 7 in (0, 2, 5) and r > 0:
                    f.panel(pitch*(c+.5), z+r*h, pitch, h, AMBER, .03)
        for c in range(cols+1):
            f.panel(min(max(c*pitch, .06), f.length-.06), z, .12, top-z, FRAME, .07)
        for r in range(rows+1 if m.detail else 0):
            f.panel(f.length/2, min(z+r*h, top-.1), f.length, .1, FRAME, .06)


def ground(m):
    """Covered walk on square piers, stone lobby wall and glazed mezzanine."""
    # Paving follows the terrain, flush with the lawns and existing paths.
    a, b = EAVE[0]-.4, EAVE[1]-.4
    with m.drape():
        for x, y, w, d in [(0, -(b+24)/2, 2*a, b-24), (0, (b+24)/2, 2*a, b-24),
                           (-(a+21)/2, 0, a-21, 48), ((a+21)/2, 0, a-21, 48)]:
            m.cap(rectangle(x, y, w, d), .13, "cdbfa9")
    # Piers follow the slots, with a beam under the raised storeys.
    for k, f in enumerate(m.walls(ring(WALL))):
        centres, width = bays(f.length)
        lines = [CORNER/2+.1]+[s+(width+SLOT)/2 for s in centres[:3]]
        for s in lines:
            f.box(s, -1.2, 1.35, 1.35, SOFFIT+1.2, PALE, -.85, False)
        f.box(f.length/2, SOFFIT-.75, f.length-1.6, .85, .8, CONCRETE, -.85)
    core = rectangle(0, .15, 43.6, 49.7)
    m.prism(core, -1.2, SOFFIT, SHELL, cap=False)
    for k, f in enumerate(m.walls(core)):
        # The two lobby corners own the south ends of the mezzanine.
        lo, hi = {0: (7.9, f.length-7.9), 1: (8.4, f.length), 2: (0, f.length),
                  3: (0, f.length-8.4)}[k]
        mid, span = (lo+hi)/2, hi-lo
        f.box(mid, 3.85, span, 1.1, .8, PALE, .5)
        f.panel(mid, 4.65, span, SOFFIT-4.65, DARK, .06)
        n = round(span/1.75)
        for j in range(n):
            if (j*j+3*j+5*k) % 11 in (1, 4):
                f.panel(lo+(j+.5)*span/n, 4.72, span/n-.12, SOFFIT-4.8, AMBER, .09)
        if m.detail:
            for j in range(n+1):
                f.panel(lo+j*span/n, 4.65, .1, SOFFIT-4.65, FRAME, .13)
            for j in range(1, round(span/5.6)):
                f.panel(lo+j*span/round(span/5.6), .15, .06, 3.7, JOINT, .03)
        if k == 2:
            f.panel(f.length*.73, .7, 4.2, 2.9, metal("7d8583"), .05)
    # Stainless entrance behind the middle pier. The sign band stays blank.
    f = m.wall((-21.8, -24.7), (21.8, -24.7))
    f.box(21.8, .1, 7.4, .9, 3.72, STEEL, .42)
    f.panel(21.8, .15, 6.5, 2.75, DARK, .9)
    f.panel(21.8, 1.0, 2.6, 1.85, AMBER, .93)
    if m.detail:
        for j in range(7):
            f.panel(18.55+j*6.5/6, .15, .1, 2.75, FRAME, .97)
        f.panel(21.8, 2.3, 6.5, .1, FRAME, .98)
    for sign in (-1, 1):
        atrium(m, sign)


def build(m):
    ground(m)
    archive(m)
    cornice(m)
    roof(m)
    for sign in (-1, 1):
        m.light(sign*18.5, -27.4, 1.2, 6.2, "ffc37c")
    m.light(0, -27.2, 1.2, 5, "ffe0b0")
    if m.detail:
        # Long backless concrete benches at the edge of the south terrace.
        with m.drape():
            for x in (-17.2, -12.4, 12.4, 17.2):
                m.box(x, -36.4, .32, 4.3, .72, .42, "c3b8a5")
                for s in (-1.4, 1.4):
                    m.box(x+s, -36.4, 0, .5, .5, .34, "a69c89", top=False, bottom=False)
