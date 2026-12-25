"""456 Montgomery Plaza. A 1980s tower over two preserved 1900s bank fronts.

Local metres, x along Sacramento Street, y toward it. See source.json.
"""
from art import glass, metal, warm, window

PLACE = dict(
    name='456 Montgomery Plaza', at=[-122.40264, 37.79358], angle=9.1,
    group='building', order=88, view=[-2, 2, 50, 17.7, 55, 90], detail=54,
    replace=[[[16.1, 14.33], [11.06, 14.21], [11.05, 18.33], [-12.44, 18.27], [-12.44, -8.87],
              [-10.33, -8.8], [-10.27, -13.57], [5.23, -13.79], [5.26, -23.08], [15.66, -23.08]]])

# Survey edges. The tower floats over the base on a recessed storey.
W, E, S, N = -12.45, 11.05, -8.9, 18.2
CORE = 15.75
BW, BN, BS = -14.95, 20.6, 7.4        # Corner bank
OS, ON = -13.6, -5.3                  # South bank front
SOFFIT, SILL, SHAFT, LOUVRE, TOP = 17.2, 20.2, 101, 107.7, 115.7
ROWS, FLOOR = 19, 4.25

PANEL = 'd9dbdb'
SPANDREL = 'c6c9cb'
JOINT = '8c939b'
SOFFIT_GREY = '6b7178'
STONE = 'c9c6bd'
STONE_LIGHT = 'd8d5cb'
STONE_SHADE = 'a9a79f'
ROOF = 'c4c7c7'
PANE = glass('2f3a45')
DARK = glass('242b32')
FRAME = metal('30353a')


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.prism(ring(x0, y0, x1, y1), z, top, paint, cap)


def pier(w, s, z, top, width, depth, paint, out=0):
    """Three visible faces of a pier. `out` is the wall it stands on."""
    m, a, b = w.model, s-width/2, s+width/2
    f = out+depth
    m.quad(w.pt(a, z, f), w.pt(b, z, f), w.pt(b, top, f), w.pt(a, top, f), paint)
    m.quad(w.pt(a, z, out), w.pt(a, z, f), w.pt(a, top, f), w.pt(a, top, out), paint)
    m.quad(w.pt(b, z, f), w.pt(b, z, out), w.pt(b, top, out), w.pt(b, top, f), paint)


def occupied(face, floor, bay):
    """A few suites stay on. Neighbouring bays share a room now and then."""
    k = (face*7919 + floor*3571 + (bay//2)*1237 + (floor*bay)*89) % 97
    return k < 13 or (k < 21 and bay % 2)


def shaft(m, face, w, bays):
    """Fluted panels. Windows sit deep between continuous piers."""
    deep, corner = .32, .5
    step = (w.length-2*corner)/bays
    for i in range(bays+1):
        s = corner+i*step
        if i == 0:
            s, width = (corner+step*.25)/2, corner+step*.25
        elif i == bays:
            s, width = w.length-(corner+step*.25)/2, corner+step*.25
        else:
            width = step*.5
        pier(w, s, SILL, SHAFT, width, deep, PANEL, -deep)
        if m.detail and 0 < i < bays:
            w.panel(s, SILL, .13, SHAFT-SILL, 'b9bec2', .02)
    for floor in range(ROWS):
        z = SILL+.15+floor*FLOOR
        for bay in range(bays):
            s = corner+(bay+.5)*step
            on = occupied(face, floor, bay)
            paint = window('4a4f55' if (floor+bay) % 3 else '555a5e') if on else PANE
            w.panel(s, z, step*.48, 2.5, paint, -deep+.04)
            if m.detail:
                w.panel(s, z+2.5, step*.5, .1, JOINT, -deep+.05)


def crown(m, w, openings):
    """Deep mechanical openings, one to every two window bays."""
    step = w.length/openings
    for i in range(openings+1):
        width = .62 if 0 < i < openings else .55
        s = min(max(i*step, width/2), w.length-width/2)
        pier(w, s, SHAFT+.9, LOUVRE, width, 1.3, PANEL, -1.3)
        if m.detail and 0 < i < openings:
            w.panel(s, LOUVRE, .09, TOP-LOUVRE, JOINT, .02)
    for i in range(openings):
        a, b = i*step+.31, (i+1)*step-.31
        # A pale sloping panel fills the upper half of each opening.
        m.quad(w.pt(a, LOUVRE-3.3, -1.2), w.pt(b, LOUVRE-3.3, -1.2),
               w.pt(b, LOUVRE, -.45), w.pt(a, LOUVRE, -.45), '9ea5ab')


def tower(m):
    outer, inner = ring(W, S, E, N), ring(W+.32, S+.32, E-.32, N-.32)
    back = ring(W+1.3, S+1.3, E-1.3, N-1.3)
    neck = ring(W+1.6, S+.4, E+.5, N-1.6)
    # Recessed storey, and the dark bevel under the overhang.
    m.sides(neck, 11, neck, SOFFIT, DARK)
    m.sides(ring(W+1.2, S+.35, E, N-1.2), SOFFIT-.75, outer, SOFFIT, SOFFIT_GREY)
    m.quad(*[(*p, SOFFIT-.75) for p in ring(W+1.2, S+.35, E, N-1.2)[::-1]], SOFFIT_GREY)
    for a, b, n in ((neck[3], neck[0], 7), (neck[2], neck[3], 6)):
        w = m.wall(a, b)
        for i in range(n+1):
            pier(w, min(max(i*w.length/n, .45), w.length-.45), 11, SOFFIT-.75, .9, .3, STONE_SHADE)
    # Shaft between two solid bands.
    m.sides(outer, SOFFIT, outer, SILL, PANEL)
    m.cap(outer, SILL, PANEL)
    m.sides(inner, SILL, inner, SHAFT, SPANDREL)
    m.quad(*[(*p, SHAFT) for p in outer[::-1]], SPANDREL)
    m.sides(outer, SHAFT, outer, SHAFT+.9, PANEL)
    m.cap(outer, SHAFT+.9, JOINT)
    m.sides(back, SHAFT+.9, back, LOUVRE, '555d65')
    m.quad(*[(*p, LOUVRE) for p in outer[::-1]], SPANDREL)
    m.sides(outer, LOUVRE, outer, TOP, PANEL)
    walls = m.walls(outer)
    # The core covers the east side and the east end of the south side.
    shaft(m, 0, m.wall((W, S), (5.3, S)), 9)
    shaft(m, 2, walls[2], 12)
    shaft(m, 3, walls[3], 14)
    crown(m, m.wall((W, S), (5.3, S)), 5)
    crown(m, walls[2], 6)
    crown(m, walls[3], 7)
    blank = m.wall((5.3, S), (E, S))
    blank.panel(blank.length/2, SHAFT, blank.length, LOUVRE-SHAFT, PANEL, 0)
    # North-east return, beside the core.
    short = m.wall((E, 14.3), (E, N))
    shaft(m, 1, short, 2)
    crown(m, short, 1)
    if m.detail:
        for w, n in ((walls[2], 6), (walls[3], 7)):
            for i in range(1, n):
                w.panel(i*w.length/n, SOFFIT, .08, SILL-SOFFIT, JOINT, .02)
            w.panel(w.length/2, 111.7, w.length, .08, JOINT, .02)


def core(m):
    """Lift and stair core on the inner lot line. Joints are illustrative."""
    m.sides(ring(E-.4, S-.02, CORE, 14.3), 11, ring(E-.4, S-.02, CORE, 14.3), 114.6, SPANDREL)
    block(m, 5.3, -16.4, CORE, S+.2, 19.9, 101.6, SPANDREL, ROOF)
    block(m, 5.3, -23.02, CORE, S+.2, -.6, 19.9, STONE_SHADE, ROOF)
    parapet(m, 5.3, -23.02, CORE, -16.4, 19.9, .9, .35, STONE_SHADE)
    parapet(m, 5.3, -16.4, CORE, S, 101.6, .9, .35, SPANDREL)
    if m.detail:
        faces = [m.wall((CORE, S), (CORE, 14.3)), m.wall((CORE, -16.4), (CORE, S)),
                 m.wall((5.3, -16.4), (CORE, -16.4)), m.wall((5.3, S), (5.3, -16.4))]
        for w, z in zip(faces, (114.6, 101.6, 101.6, 101.6)):
            for i in range(1, 11):
                w.panel(w.length/2, 20+i*8.5-.3, w.length, .1, JOINT, .02)
            n = max(1, round(w.length/3.9))
            for i in range(1, n):
                w.panel(i*w.length/n, 20.8, .1, z-21, JOINT, .025)


def parapet(m, x0, y0, x1, y1, z, h, t, paint):
    outer, inner = ring(x0, y0, x1, y1), ring(x0+t, y0+t, x1-t, y1-t)
    m.sides(outer, z, outer, z+h, paint)
    m.sides(inner[::-1], z, inner[::-1], z+h, paint)
    m.cap(outer, z+h, paint, [inner[::-1]])


def roof(m):
    inner = ring(W+1.9, S+1.6, E-1.4, N-1.9)
    outer = ring(W, S, E, N)
    m.cap(inner, 114.3, ROOF)
    m.sides(inner[::-1], 114.3, inner[::-1], TOP, SPANDREL)
    m.cap(outer, TOP, 'd3d6d8', [inner[::-1]])
    # Lower core roof with its own thin curb.
    m.cap(ring(E, S, CORE, 14.3), 113.6, ROOF)
    lip = ring(E+.02, S, CORE, 14.3)
    hole = ring(E+.5, S+.4, CORE-.4, 13.9)
    m.sides(hole[::-1], 113.6, hole[::-1], 114.6, SPANDREL)
    m.cap(lip, 114.6, PANEL, [hole[::-1]])
    # U-shaped screen and separate units, located from laser returns.
    plant = 'b7bbbc'
    block(m, -9.9, -.2, -6.4, 9.1, 114.3, 115.8, plant)
    block(m, -6.4, 6.5, -3, 9.1, 114.3, 115.8, plant)
    block(m, -6.4, -.2, -3, 2.3, 114.3, 115.7, plant)
    for x0, y0, x1, y1, h in ((-1.6, 6.7, .9, 9.4, 1.5), (-2.3, -.2, .4, 2.5, 1.5),
                              (4.9, 6.6, 8.2, 9.1, 1.4), (5.8, 1.7, 9, 5.4, 1.6),
                              (4.9, -.8, 8.2, 1.3, 1.4), (6.2, -6.8, 9, -5, 1.6),
                              (7.9, 9.6, 9.4, 14, 2.9)):
        block(m, x0, y0, x1, y1, 114.3, 114.3+h, 'cfd2d2')
        if m.detail and h < 2:
            m.column((x0+x1)/2, (y0+y1)/2, 114.3+h, .75, .22, metal('798187'), 12)
    block(m, 13, 9.8, 15, 12.6, 113.6, 114.9, plant)
    if m.detail:
        for y in (3.5, 5.3):
            m.box(-4.6, y, 114.3, 2.2, .5, .5, metal('9da3a6'))


def balustrade(m, w, z, h, bays, lo=0, hi=None):
    """Stone rail with solid dies. Turned balusters only show close up."""
    hi = w.length if hi is None else hi
    span = (hi-lo)/bays
    mid = (lo+hi)/2
    w.box(mid, z+h-.24, hi-lo, .5, .24, STONE_LIGHT, -.25)
    w.box(mid, z, hi-lo, .5, .2, STONE_LIGHT, -.25)
    if not m.detail:
        w.panel(mid, z+.2, hi-lo, h-.44, STONE_SHADE, -.2)
    for i in range(bays+1):
        s = min(max(lo+i*span, lo+.36), hi-.36)
        w.box(s, z, .72, .56, h, STONE_LIGHT, -.24)
    if m.detail:
        for i in range(bays):
            n = max(3, int((span-.8)/.42))
            for j in range(n):
                s = lo+i*span+.4+(span-.8)*(j+.5)/n
                m.column(*w.xy(s, -.25), z+.2, .12, h-.44, STONE, 5, .08, cap=False)


def order(m, x, y, z, top, r, leafy=False):
    """A plain column. The leafy capital is suggested by two flared rings."""
    n = 14 if m.detail else 8
    m.box(x, y, z, r*2.7, r*2.7, .22, STONE_LIGHT)
    if m.detail:
        m.column(x, y, z+.22, r*1.25, .2, STONE_LIGHT, n, r*1.05)
    cap = .85 if leafy else .3
    m.column(x, y, z+.22, r, top-cap-z-.22, STONE_LIGHT, n, r*.85, cap=False)
    if leafy and m.detail:
        m.column(x, y, top-cap, r*.95, .38, STONE, 10, r*1.2)
        m.column(x, y, top-cap+.38, r*.95, .32, STONE, 10, r*1.35)
    else:
        m.column(x, y, top-cap, r*.9, cap-.15, STONE, n, r*1.3)
    m.box(x, y, top-.15, r*2.7, r*2.7, .15, STONE_LIGHT)


def rustic(m, w, s, width, z, top, depth, out):
    pier(w, s, z, top, width, depth, STONE, out)
    if m.detail:
        for i in range(1, int((top-z)/.85)):
            w.panel(s, z+i*.85, width, .06, STONE_SHADE, out+depth+.012)


def corner_bank(m):
    """Former Italian American Bank. Doric front and a rusticated side."""
    inset = .9
    m.sides(ring(BW+inset, BS, CORE, BN-inset), -.6, ring(BW+inset, BS, CORE, BN-inset), 9.3, DARK)
    # Entablature is one ring around the outer face, open to the roof behind.
    outer = ring(BW, BS, CORE, BN)
    m.sides(outer, 9.3, outer, 10.9, STONE)
    m.quad(*[(*p, 9.3) for p in outer[::-1]], STONE_SHADE)
    m.cap(outer, 10.9, ROOF)
    north, west = m.wall((CORE, BN), (BW, BN)), m.wall((BW, BN), (BW, BS))
    for w in (north, west):
        w.box(w.length/2, 10.55, w.length+.5, .5, .36, STONE_LIGHT, .05)
        if m.detail:
            w.box(w.length/2, 10.36, w.length+.1, .22, .2, STONE_SHADE, .08)
            w.panel(w.length/2, 9.72, w.length, .08, STONE_SHADE, .02)
            for i in range(int(w.length/.8)):
                w.box(.4+i*.8, 9.42, .32, .12, .16, STONE_LIGHT, .04)
    balustrade(m, north, 10.95, 1.45, 8)
    balustrade(m, west, 10.95, 1.45, 3)
    # Sacramento Street: eight tall bays with bronze transoms.
    bays, end = 8, 1.1
    step = (north.length-2*end)/bays
    north.box(north.length/2, -.6, north.length, inset, 1.5, STONE, -inset/2)
    for i in range(bays+1):
        rustic(m, north, end/2+.2 if i == 0 else (north.length-end/2-.2 if i == bays else end+i*step),
               1.5 if i in (0, bays) else 1.25, .9, 9.3, inset, -inset)
    for i in range(bays):
        s, width = end+(i+.5)*step, step-1.3
        north.panel(s, .95, width-.25, 4.4, warm('5d574c') if i in (2, 5) else PANE, -inset+.06)
        north.panel(s, 6.5, width-.25, 2.6, warm('5d574c') if i == 5 else PANE, -inset+.06)
        north.box(s, 5.4, width, .22, 1.05, FRAME, -inset+.14)
        if m.detail:
            north.box(s, 6.5, .12, .14, 2.7, FRAME, -inset+.12)
            north.box(s, 7.75, width, .1, .1, FRAME, -inset+.12)
            for t in (-.5, .5):
                north.box(s+t*(width-.1), .95, .1, .14, 8.3, FRAME, -inset+.12)
    # Montgomery Street: a heavy corner, pilaster, two columns and an anta.
    rustic(m, west, .95, 1.9, -.6, 9.3, inset, -inset)
    pier(west, 2.55, -.6, 9.3, 1.1, inset-.12, STONE_LIGHT, -inset)
    rustic(m, west, west.length-.85, 1.7, -.6, 9.3, inset, -inset)
    for s in (5.35, 8.55):
        x, y = west.xy(s, -.66)
        m.box(x, y, -.6, 1.3, 1.5, 1.75, STONE)
        order(m, x, y, 1.15, 9.3, .5)
    for i, (s, width) in enumerate(((4.05, 1.9), (6.95, 2.5), (10.15, 2.2))):
        west.panel(s, .3, width-.3, 4.4, warm('5d574c') if i == 1 else PANE, -inset+.05)
        west.panel(s, 6, width-.3, 2.8, PANE, -inset+.05)
        west.box(s, 4.8, width, .2, 1.05, FRAME, -inset+.1)


def south_bank(m):
    """Former Borel bank. A narrow Corinthian front, now the main entrance."""
    front, inset = -15.05, 1.35
    m.sides(ring(front+inset, OS, -11, ON), -.6, ring(front+inset, OS, -11, ON), 7.3, STONE_SHADE)
    outer = ring(front, OS, -11, ON)
    m.sides(outer, 7.3, outer, 8.6, STONE)
    m.quad(*[(*p, 7.3) for p in outer[::-1]], STONE_SHADE)
    m.cap(outer, 8.6, ROOF)
    # Quiet link behind the front, under the tower's south edge.
    block(m, -11, OS, 5.3, S+.5, -.6, 14.3, STONE_SHADE, ROOF)
    block(m, -11, S+.5, 5.3, ON, -.6, 11, STONE_SHADE)
    w = m.wall((front, ON), (front, OS))
    for s in (.8, w.length-.8):
        pier(w, s, -.6, 7.3, 1.6, inset, STONE, -inset)
        if m.detail:
            w.box(s, 6.6, 1.5, .16, .5, STONE_LIGHT, .06)
    w.box(w.length/2, 8.25, w.length, .55, .38, STONE_LIGHT, .08)
    if m.detail:
        for i in range(12):
            w.box(.4+i*(w.length-.8)/11, 8.02, .26, .28, .2, STONE_LIGHT, .1)
    balustrade(m, w, 8.62, 1.05, 3)
    for s in (2.55, w.length-2.55):
        x, y = w.xy(s, -.55)
        m.box(x, y, -.6, 1.1, 1.1, 1.4, STONE)
        order(m, x, y, .8, 7.3, .4, True)
    w.panel(w.length/2, .05, 2.2, 3.4, warm('5d574c'), -inset+.05)
    w.panel(w.length/2, 4.1, 2.2, 2.4, PANE, -inset+.05)
    w.box(w.length/2, 3.5, 2.6, .3, .45, STONE_LIGHT, -inset+.15)
    if m.detail:
        for s in (-1.1, 0, 1.1):
            w.box(w.length/2+s, .05, .1, .12, 6.4, FRAME, -inset+.1)


def court(m):
    """Open entry between the banks, with a glazed gallery bridging it."""
    back = -8.9
    block(m, back, ON, CORE, BS, -.6, 11, STONE_SHADE, ROOF)
    m.quad(*[(*p, .06) for p in ring(BW+.1, ON, back, BS)], 'a7a49c')
    w = m.wall((back, BS), (back, ON))
    n = 5
    for i in range(n):
        s = (i+.5)*w.length/n
        w.panel(s, .1, w.length/n-.3, 4, warm('5d574c') if i in (1, 3) else PANE, .05)
        w.panel(s, 4.3, w.length/n-.3, 4.1, PANE, .05)
    # Gallery floor, dark glass front and curved glass roof back to the neck.
    x = -13.55
    block(m, x, ON, back, BS, 8.7, 9.6, SOFFIT_GREY, False)
    m.quad(*[(*p, 8.7) for p in ring(x, ON, back, BS)[::-1]], SOFFIT_GREY)
    g = m.wall((x, BS), (x, ON))
    m.sides(ring(x, ON, back, BS), 9.6, ring(x, ON, back, BS), 12.3, PANE)
    count = 6
    for i in range(count+1):
        s = min(max(i*g.length/count, .08), g.length-.08)
        g.box(s, 9.6, .14, .14, 2.7, metal('a5adb0'), .05)
    for z in (10.55, 12.25):
        g.box(g.length/2, z, g.length, .14, .12, metal('a5adb0'), .06)
    # The same glass roof runs behind the balustrade of the corner bank.
    profile = [(0, 12.3), (.22, 13), (.8, 13.6), (2.7, 14)] if m.detail else [(0, 12.3), (.8, 13.6), (2.7, 14)]
    pale = glass('91aaa9')
    for (a, z), (b, top) in zip(profile, profile[1:]):
        m.quad((x+a, 19.2-a, z), (x+a, ON, z), (x+b, ON, top), (x+b, 19.2-b, top), pale)
        m.quad((11, 19.2-a, z), (x+a, 19.2-a, z), (x+b, 19.2-b, top), (11, 19.2-b, top), pale)
    m.quad((x, 19.2, 10.9), (x, BS, 10.9), (x, BS, 12.3), (x, 19.2, 12.3), PANE)
    m.quad((11, 19.2, 10.9), (x, 19.2, 10.9), (x, 19.2, 12.3), (11, 19.2, 12.3), PANE)
    end = [(11, 19.2-a, z) for a, z in profile]
    foot = (11, 16.5, 10.9)
    m.tri(foot, (11, 19.2, 10.9), end[0], PANE)
    for a, b in zip(end, end[1:]):
        m.tri(foot, a, b, PANE)
    if m.detail:
        rib = metal('c5cfce')
        for i in range(17):
            y = ON+.1+i*(19-ON)/16
            for (a, z), (b, top) in zip(profile[:3], profile[1:3]):
                if y < 19.2-b:
                    m.beam((x+a, y, z+.03), (x+b, y, top+.03), .05, rib, 4)
        for i in range(16):
            u = x+.9+i*(11-x-1)/15
            for (a, z), (b, top) in zip(profile[:3], profile[1:3]):
                m.beam((u, 19.2-a, z+.03), (u, 19.2-b, top+.03), .05, rib, 4)


def build(m):
    corner_bank(m)
    south_bank(m)
    court(m)
    tower(m)
    core(m)
    roof(m)
