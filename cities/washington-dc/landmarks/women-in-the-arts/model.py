"""Former Masonic temple. Limestone arcade, brick pilasters and a deep white
entablature wrapped around two rounded corners on 13th Street."""
from math import atan2, cos, hypot, pi, sin, tan

from art import ashlar, brick, glass, metal, standing_seam, warm
from architecture import mechanical

PLACE = dict(
    name='National Museum of Women in the Arts',
    at=[-77.02916217, 38.900041],
    angle=0,
    group='museum',
    order=34,
    detail=62,
    replace=[[-0.46, 3.95, 4, 4]],
    view=[-4.5, 3.2, 14.5, 18.95, 50, 118],
)

# Elevations above the sidewalk. The deck is the surveyed median roof.
STRING, SHAFT, FRIEZE, CORNICE, ATTIC, EAVE, DECK = 10.3, 12.3, 23.8, 27.2, 29.8, 31.1, 31.49

limestone = ashlar("d9cdb9")
smooth = "ddd2bf"
joint = "b3a692"
tan_brick = brick("b69a7a")
pier = brick("c0a585")
groove = "8c755c"
white = "ebe7dc"
shade = "c9c5ba"
dark = glass("33434d")
lamp = warm("3f4a50")
bronze = "3f5a50"
red = standing_seam("9c473f")

WEST, SOUTH = -23.05, -10.5
NE = (13.93, 21.1)
U = (.912, .410)      # New York Avenue, west to east


def shell(d=0, n=4):
    """Offset the street walls by d. The party walls to the east stay put."""
    south = SOUTH-d
    west = WEST-d
    ne = (NE[0]-U[1]*d, NE[1]+U[0]*d)
    nw = (west, ne[1]+(west-ne[0])*U[1]/U[0])
    ring = []
    turn = atan2(U[0], U[1])
    for (x, y), radius, start, sweep in (((west, south), 1.7, pi, pi/2),
                                         (nw, 2.6, pi-turn, turn)):
        r = max(.05, radius+d)
        cx = x+r
        cy = y+r if y < 0 else y-r*tan(sweep/2)
        ring += [(cx+r*cos(start+sweep*i/n), cy+r*sin(start+sweep*i/n)) for i in range(n+1)]
        if y < 0:
            ring += [(20.6, south), (20.35, 6.9), ne]
    return ring


def streets(m, d, n):
    """Exterior walls, without the two party walls."""
    walls = m.walls(shell(d, n))
    return walls[:n+1]+walls[n+3:]


def diamonds(w, s, z, width, h, out):
    """Pierced screen between the pilaster caps."""
    w.panel(s, z, width, h, white, out)
    if not w.model.detail:
        return
    n = 4
    a, b = (width-.3)/n, (h-.3)/2
    for i in range(n):
        for j in range(2):
            x, y = s-width/2+.15+a*(i+.5), z+.15+b*(j+.5)
            w.model.quad(w.pt(x, y-b*.4, out+.04), w.pt(x+a*.4, y, out+.04),
                         w.pt(x, y+b*.4, out+.04), w.pt(x-a*.4, y, out+.04), "77736b")


def balusters(w, s, width, out):
    w.panel(s, 11.0, width, 1.05, "8f8474", out)
    if w.model.detail:
        n = round(width/.42)
        for i in range(n):
            w.panel(s+width*((i+.5)/n-.5), 11.0, .2, 1.05, smooth, out+.05)


def pair(w, s, z, width, h, lit, out):
    """A tall sash with a pale cross bar."""
    w.panel(s, z, width, h, lamp if lit else dark, out)
    if w.model.detail:
        w.panel(s, z, .08, h, "59605f", out+.03)
        w.panel(s, z+h*.62, width, .08, "59605f", out+.03)


def attic(w, s, width=2.5):
    w.panel(s, CORNICE+.1, width, 1.35, white, .07)
    w.panel(s, CORNICE+.45, width*.62, .5, dark, .11)


def arch(w, s, z, width, h, tint, n=10):
    k = n if w.model.detail else 5
    w.arch(s, z-.3, width+1.0, h+.8, smooth, .07, k)
    w.arch(s, z, width, h, tint, .12, k)
    if w.model.detail:
        w.box(s, z+h-.05, .5, .3, .85, white, .14)


def bay(w, s, step, lit):
    """Two floors of galleries above one lunette, repeated along each street."""
    m = w.model
    clear = step-1.4
    w.panel(s, SHAFT, 1.95, 8.2, white, .07)
    pair(w, s, 12.75, 1.15, 2.6, lit == 1, .11)
    pair(w, s, 17.1, 1.15, 2.6, lit == 2, .11)
    if m.detail:
        w.panel(s, 15.85, 1.0, .62, shade, .11)
        w.box(s, 19.85, .42, .22, .62, white, .16)
        w.panel(s, 20.95, clear, .24, shade, .12)
    diamonds(w, s, 21.2, clear, 2.3, .09)
    balusters(w, s, clear, .14)
    arch(w, s, 5.65, 2.55, 2.2, lamp if lit == 3 else dark)
    if m.detail:
        for x in (-.62, 0, .62):
            w.panel(s+x, 5.65, .09, 1.7 if x else 2.1, smooth, .16)
    attic(w, s)


def door(w, s, width, h, paint=bronze):
    w.box(s, 0, width+1.1, .4, h+.75, smooth, .2)
    w.panel(s, .25, width, h, paint, .43)


def pilaster(w, s):
    w.box(s, STRING+.35, 1.55, .5, SHAFT-STRING-.35, smooth, .22)
    w.box(s, SHAFT, 1.2, .4, FRIEZE-SHAFT-.75, pier, .2)
    w.box(s, FRIEZE-.75, 1.45, .55, .75, smooth, .26)


def frontage(w, start, step, count, lights):
    for i in range(count+1):
        pilaster(w, start+i*step)
    for i in range(count):
        bay(w, start+(i+.5)*step, step, lights.get(i, 0))


def build(m):
    n = 4 if m.detail else 2
    base = shell(0, n)
    last = len(base)-1

    # Limestone floors. The upper shaft has a deep porch on 13th Street.
    m.prism(shell(.22, n), -3, 4.5, smooth)
    m.prism(base, 4.5, SHAFT, limestone, smooth)
    front = m.wall(base[last], base[0])
    c = front.length/2
    niche = [front.xy(c-3.1), front.xy(c-3.1, -1.7), front.xy(c+3.1, -1.7), front.xy(c+3.1)]
    m.prism(base+niche, SHAFT, FRIEZE, tan_brick, cap=False)

    # Paving at the foot of the walls, just under the surveyed sidewalk.
    with m.drape():
        inner, outer = shell(.1, n), shell(1.6, n)
        for i in [*range(n+1), *range(n+3, last+1)]:
            j = (i+1) % len(inner)
            m.quad((*inner[i], .12), (*outer[i], .12), (*outer[j], .12), (*inner[j], .12), "e3dcd1")

    # String course, architrave, frieze, cornice and the brick attic.
    m.prism(shell(.42, n), STRING-.55, STRING, smooth)
    m.prism(shell(.12, n), STRING, STRING+.4, smooth)
    m.prism(shell(.16, n), FRIEZE, CORNICE-.85, white, bottom=True)
    m.prism(shell(1.35, n), CORNICE-.55, CORNICE, white, bottom=True)
    m.prism(shell(.6, n), CORNICE-.85, CORNICE-.55, shade, cap=False)
    m.prism(base, CORNICE, 28.9, tan_brick, cap=False)
    m.prism(shell(.2, n), 28.9, ATTIC, white, bottom=True)
    m.prism(shell(-.75, n), ATTIC, EAVE-.3, smooth, cap=False)
    m.prism(shell(-.25, n), EAVE-.3, EAVE, smooth, bottom=True)

    # Red metal slopes rise behind the crest to a pale membrane deck.
    outer, inner = shell(-.45, n), shell(-3.4, n)
    for i, (a, b) in enumerate(zip(outer, outer[1:]+outer[:1])):
        p, q = inner[i], inner[(i+1) % len(inner)]
        if n < i <= n+2:
            continue
        m.tri((*a, EAVE), (*b, EAVE), (*q, 32.1), red)
        if hypot(p[0]-q[0], p[1]-q[1]) > .2:
            m.tri((*a, EAVE), (*q, 32.1), (*p, 32.1), red)
    m.cap(inner, DECK, "d5d5cf")
    for i, (a, b) in enumerate(zip(inner, inner[1:]+inner[:1])):
        if hypot(a[0]-b[0], a[1]-b[1]) > .2 and not n < i <= n+2:
            m.quad((*b, DECK), (*a, DECK), (*a, 32.1), (*b, 32.1), shade)
    # The party walls close the shell up to a low parapet.
    for a, b in ((n+1, n+2), (n+2, n+3)):
        w = m.wall(base[a], base[b])
        w.box(w.length/2, ATTIC, w.length, .35, 32.1-ATTIC, smooth, -.18)

    # Rooftop access and plant, simplified from the overhead view.
    m.box(-17.0, 1.2, DECK, 4.6, 3.2, 3.6, red, top="a5504a")
    mechanical(m, 14.8, 4.6, DECK, 4.6, 5.6, 1.9, "aeb1ae")
    m.box(18.3, -3.6, DECK, 3.6, 4.6, 1.7, "c4c3bc")
    if m.detail:
        for x, y in ((-8, -3.5), (-1, 1.5), (3.5, -4.2), (7, 7.5)):
            m.box(x, y, DECK, 1.5, 1.1, .7, "a9acaa")

    walls = m.walls(base)
    south, north = walls[n], walls[n+3]
    south_step = (south.length-7.8)/7
    north_step = (north.length-8.9)/6
    frontage(south, 5.8, south_step, 7, {1: 3, 2: 1, 4: 3, 5: 2})
    frontage(north, 2.8, north_step, 6, {0: 3, 2: 2, 3: 3, 5: 1})

    # Narrow stair windows by the avenue corner.
    stair = north.length-2.8
    for z in (13.3, 17.1, 21.0):
        north.panel(stair, z, .55, 1.7, dark, .1)
    north.panel(stair, 6.0, .75, 2.1, dark, .1)
    attic(north, stair, 1.7)

    # Two giant columns stand in the 13th Street porch.
    back = m.wall(niche[1], niche[2])
    s = back.length/2
    back.panel(s, SHAFT, back.length, FRIEZE-SHAFT, smooth, .03)
    back.box(s, 20.85, back.length, .4, .35, white, .2)
    diamonds(back, s, 21.3, 3.0, 2.2, .1)
    pair(back, s, 12.8, 1.5, 2.8, False, .12)
    pair(back, s, 17.0, 1.5, 2.8, True, .12)
    balusters(front, c, 2.9, .14)
    for x in (-2.2, 2.2):
        px, py = front.xy(c+x, -.55)
        k = 12 if m.detail else 6
        m.column(px, py, SHAFT, .8, 10.7, smooth, k, .68, cap=False)
        if m.detail:
            m.column(px, py, SHAFT, 1.0, .4, smooth, k)
            m.column(px, py, 22.85, .7, .4, smooth, k, .98)
        front.box(c+x, 23.2, 2.0, 1.9, .6, smooth, -.55)
    attic(front, c, 3.2)

    # Main arched doorway with its pair of bronze lamp standards.
    front.arch(c, 0, 5.0, 8.7, smooth, .27, 12 if m.detail else 6)
    front.arch(c, .3, 3.5, 7.5, "35443f", .32, 12 if m.detail else 6)
    front.panel(c, .3, 2.0, 3.5, lamp, .37)
    if m.detail:
        front.panel(c, 4.1, 3.0, .35, bronze, .38)
        m.tri(front.pt(c-1.6, 4.5, .4), front.pt(c+1.6, 4.5, .4), front.pt(c, 5.3, .4), bronze)
        front.box(c, 7.75, .8, .5, 1.75, white, .36)
        front.box(c, 0, 4.4, 1.0, .3, smooth, .7)
    for x in (-3.6, 3.6):
        px, py = front.xy(c+x, 1.15)
        front.box(c+x, 0, 1.5, 1.4, .8, smooth, 1.15)
        m.column(px, py, .8, .32, 2.1, bronze, 6, .2)
        m.light(px, py, 3.25, 2.4, "ffd6a0", True)

    # Street doors, and the present museum entrance beneath a flat canopy.
    door(south, 5.8+south_step*.5, 1.5, 3.1)
    door(south, 5.8+south_step*6.5, 2.2, 3.1)
    door(north, 2.8+north_step*5.5, 1.5, 3.1)
    entry = 2.8+north_step*.5
    door(north, entry, 2.8, 3.0, lamp)
    north.box(entry, 3.45, 5.2, 2.6, .4, metal("40524b"), 1.5)
    m.light(*north.xy(entry, 1.7), 3.2, 3.2, "ffcf98")

    # Kasser wing, tucked between the temple and its taller neighbor.
    wing = [NE, (20.35, 6.9), (20.57, 7.77), (27.15, 10.63), (20.95, 24.24)]
    m.prism(wing, -3, 22.6, tan_brick, "8d918f")
    w = m.wall(wing[4], wing[0])
    s = w.length/2
    w.box(s, -3, w.length-.1, .3, STRING+3, smooth, .1)
    w.box(s, 22.2, w.length, .7, 1.1, smooth, .1)
    w.box(s, 18.6, w.length-.1, .3, .4, smooth, .1)
    w.panel(s, 11.2, 2.4, 6.9, dark, .08)
    w.arch(s, .3, 2.6, 7.2, dark, .3, 8)
    if m.detail:
        for z in (13.4, 15.6):
            w.panel(s, z, 2.4, .12, smooth, .12)
        w.panel(s, 19.6, 2.8, 1.7, smooth, .06)
        w.panel(s, 4.2, 2.6, .35, smooth, .34)
    turn = atan2(U[1], U[0])
    for i in range(2):
        x, y = 20.2+1.3*i, 17.6-3.1*i
        m.box(x, y, 22.6, 6.2, 2.5, 1.6, "8c9591", turn)
        if m.detail:
            for j in (-2, 0, 2):
                m.column(x+j*U[0], y+j*U[1], 24.2, .75, .12, "4f5c5b", 8)

    if not m.detail:
        return

    # Rusticated courses: cut stone below, brick quoins at the corners above.
    for w in streets(m, 0, n):
        for z in (5.3, 6.15, 7.0, 7.85, 8.7):
            w.panel(w.length/2, z, w.length, .13, joint, .035)
        w.panel(w.length/2, 9.35, w.length, .32, joint, .05)
    spans = [(x, x.length/2, x.length) for x in walls[:n]+walls[n+4:last]]
    side = c-3.1
    spans += [(front, side/2, side), (front, front.length-side/2, side),
              (south, 2.5, 5.0), (north, north.length-2.65, 5.3), (north, 1.0, 2.0)]
    for w, s, width in spans:
        for i in range(1, 14):
            w.panel(s, SHAFT+.82*i, width, .15, groove, .04)

    for w in streets(m, .16, n):
        w.panel(w.length/2, 24.45, w.length, .14, shade, .035)

    # Triglyph rhythm, brackets, clerestory lights and the crest.
    for w in (south, front, north):
        count = round(w.length/2.1)
        for i in range(count):
            s = w.length*(i+.5)/count
            w.panel(s, 24.85, .95, .95, "d5d1c6", .2)
            w.box(s+w.length/count/2 if i < count-1 else w.length-.4,
                  CORNICE-.85, .75, .75, .3, white, .95)
    for ring, count in ((-.75, 0), (-.25, 1)):
        edge = m.walls(shell(ring, n))
        for w in (edge[n], edge[n+3], edge[last]):
            if count:
                k = round(w.length/1.5)
                for i in range(k):
                    w.box(w.length*(i+.5)/k, EAVE, .26, .26, .2, smooth, -.15)
            else:
                k = round(w.length/4.9)
                for i in range(k):
                    for x in (-.75, .75):
                        w.panel(w.length*(i+.5)/k+x, 29.95, 1.1, .7, dark, .05)
