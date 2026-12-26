"""Roy Thomson Hall. A leaning net of glass on a square concrete podium."""
from math import cos, pi, sin, tau
from art import (ashlar, circle, glass, lit, metal, pavers,
                 rectangle, warm)

HALF = 37.635            # surveyed podium roof, half its side
SKIRT, CROWN, CONE = 33.95, 22.8, 22.0   # surveyed radii
TOP = 33.5               # surveyed overall height
EAVE, SPRING, LIP = 8.3, 8.15, 30.5      # estimated levels
NORTH = 43.6             # estimated depth of the garden pergola

PLACE = dict(name="Roy Thomson Hall", at=[-79.38637021, 43.64661773], angle=17.35,
             group="attraction", view=[0, 0, 13, 18.05, 57, 128], detail=60,
             replace=[[-HALF, -HALF, HALF, HALF]],
             lot=dict(ground=[-38.7, -38.7, 38.7, 44.4], surface="plaza"))

CONCRETE = ashlar("bdb4a4")
PALE = ashlar("d2cabb")
SHADE = ashlar("958d80")
GRAVEL = ashlar("a69f93")
ROOF = ashlar("aaa294")
COPING = ashlar("d9d6cd")
STEEL = metal("a9aca9")
DARK = glass("26323b")
PANE = glass("43657f")
LOBBY = warm("8d8072")
SEAM = metal("a19c8e")

AROUND, ROWS = 84, 16    # triangular panes, two to a bay


def skirt(t):
    """Radius and height up the glass. It flares gently at the foot."""
    r = SKIRT+(24.9-SKIRT)*(1-(1-t)**1.55)
    return r, SPRING+(LIP-SPRING)*t


def node(i, j, out=0):
    r, z = skirt(j/ROWS)
    a = tau*(i+j/2)/AROUND
    return (r+out)*cos(a), (r+out)*sin(a), z+out*.45


def net(m):
    k = 1 if m.detail else 2
    for j in range(0, ROWS, k):
        for i in range(0, AROUND, k):
            # Rows of triangles share their corners with the steel net.
            a, b = node(i, j), node(i+k, j)
            c, d = node(i, j+k), node(i+k, j+k)
            m.tri(a, b, c, PANE)
            m.tri(b, d, c, PANE)
            bar = .075 if m.detail else .1
            u, v = node(i, j, .05), node(i, j+k, .05)
            w = node(i+k, j, .05)
            m.wire(u, v, bar, STEEL)
            m.wire(w, v, bar, STEEL)
            if j:
                m.wire(u, w, bar, STEEL)
    # A few lamps in the lobby galleries, on the same panes at both scales.
    for j in range(1, 8):
        for i in range(AROUND):
            if (i*37+j*61+i*j*11) % 29 < 2:
                p = [node(i, j, .03), node(i+1, j, .03), node(i, j+1, .03)]
                q = [sum(t)/3 for t in zip(*p)]
                m.tri(*[tuple(c+(x-c)*.84 for x, c in zip(t, q)) for t in p], LOBBY)


def crown(m):
    n = 72 if m.detail else 36
    m.lathe(0, 0, [(24.9, LIP), (25.15, LIP+.1), (25.15, LIP+.5), (CROWN+.6, 32.2), (CROWN, 32.2),
                   (CROWN-.1, 31.35), (CONE, 31.35)], PALE, n)
    m.lathe(0, 0, [(CONE, 31.35), (CONE, 31.75), (CONE*.5, 32.85), (0, TOP)], ROOF, n)
    if m.detail:
        for f, z in ((.985, 31.82), (.66, 32.53), (.34, 33.08)):
            ring = circle(0, 0, CONE*f, 48)
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.wire((*a, z), (*b, z), .05, SEAM)
        for i in range(16):
            a = tau*i/16
            m.wire((CONE*.985*cos(a), CONE*.985*sin(a), 31.82),
                   (CONE*.5*cos(a), CONE*.5*sin(a), 32.9), .04, SEAM)
        for i in range(28):        # joints in the precast mansard
            a = tau*i/28
            m.wire((25.2*cos(a), 25.2*sin(a), LIP+.5), (23.45*cos(a), 23.45*sin(a), 32.27), .035, SHADE)
    # Two window-cleaning cradles ride around the rim.
    for a in (pi*1.02, .25):
        x, y = 23.6*cos(a), 23.6*sin(a)
        m.box(x, y, 31.6, 1.5, 1.1, 1.15, STEEL, a)
        m.beam((x, y, 32.7), (25.9*cos(a), 25.9*sin(a), 33.1), .13, STEEL, 4)


def podium(m):
    m.box(0, 0, 0, 70.6, 70.6, 3.75, CONCRETE, top=False, bottom=False)
    m.box(0, 0, 3.75, 72.9, 72.9, 1.15, PALE, bottom=True)
    m.box(0, 0, 4.9, 68.2, 68.2, 1.8, DARK, top=False, bottom=False)
    slab = rectangle(0, 0, 2*HALF, 2*HALF)
    m.prism(slab, 6.7, EAVE, PALE, cap=False, bottom=True)
    inner = rectangle(0, 0, 71.6, 71.6)     # surveyed inner edge of the parapet
    m.cap(slab, EAVE, PALE, [inner[::-1]])
    m.cap(inner, 8.02, GRAVEL)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, 8.02), (*a, 8.02), (*a, EAVE), (*b, EAVE), COPING)
    band = rectangle(0, 0, 70.4, 70.4)
    m.cap(inner, 8.06, COPING, [band[::-1]])
    m.lathe(0, 0, [(34.25, 8.02), (34.25, 8.32), (33.8, 8.32)], COPING, 72 if m.detail else 46)

    upper = m.walls(rectangle(0, 0, 68.2, 68.2))
    lower = m.walls(rectangle(0, 0, 70.6, 70.6))
    for f, (up, low) in enumerate(zip(upper, lower)):   # south, east, north, west
        for i in range(11):
            s = (i+.5)*up.length/11
            t = (i+.5)*low.length/11
            solid = f == 0 and i in (7, 8)
            if solid:
                up.panel(s, 4.9, 6.2, 1.8, CONCRETE, .06)
            elif (i*5+f*7+i*f) % 5 < 2:
                up.panel(s-1.45, 5.0, 2.6, 1.6, LOBBY, .05)
                if m.detail:
                    up.panel(s+1.45, 5.0, 2.6, 1.6, LOBBY, .05)
            if f in (0, 2) and not solid and i < 10:
                low.panel(t, .3, 5.6, 3.15, DARK, .04)
                if (i*3+f) % 7 < 2:
                    low.panel(t-1.4, .45, 2.5, 2.8, LOBBY, .08)
            if m.detail:
                for u in (-1.45, 1.45):
                    up.panel(s+u, 4.9, .09, 1.8, STEEL, .09)
                if f in (0, 2) and not solid and i < 10:
                    for u in (-2.8, 0, 2.8):
                        low.panel(t+u, .3, .09, 3.15, STEEL, .11)
                elif f in (1, 3):
                    low.panel(t+3.2, .15, .08, 3.6, SHADE, .02)
                # Open slots in the gallery balustrade.
                ledge = m.wall(*[(x*72.9/70.6, y*72.9/70.6) for x, y in (low.a, low.b)])
                ledge.panel((i+.5)*ledge.length/11, 4.42, 4.9, .2, DARK, .03)
        for i in range(12):
            s = i*up.length/11
            if m.detail or i % 2 == 0:
                up.box(min(max(s, .6), up.length-.6), 4.9, 1.0, 1.0, 1.8, CONCRETE, .3, top=False)
        for q in (.2, .5, .8):
            m.light(*up.xy(up.length*q, 3.6), 1.9, 4.2, "ffc98c")

    south = lower[0]
    # Blank display panel, without any lettering.
    m.box(south.xy(51.4)[0], -36.75, 1.5, 11.6, .34, 4.5, metal("343a40"))
    # Barrel canopy at the drive entrance.
    x, r = -10.5, 1.15
    arc = [(-38.0-1.6*cos(pi*i/6), 2.85+r*sin(pi*i/6)) for i in range(4 if not m.detail else 7)]
    if not m.detail:
        arc = [(-39.6, 2.85), (-39.0, 3.75), (-37.0, 3.75), (-36.4, 2.85)]
    for (y, z), (v, w) in zip(arc, arc[1:]):
        m.quad((x-5, y, z), (x+5, y, z), (x+5, v, w), (x-5, v, w), COPING)
        for e in (-5, 5):
            tri = [(x+e, -38, 2.85), (x+e, y, z), (x+e, v, w)]
            m.tri(*(tri if e < 0 else tri[::-1]), STEEL)
            m.tri(*(tri if e > 0 else tri[::-1]), STEEL)
    m.quad((x-5, -36.4, 2.85), (x+5, -36.4, 2.85), (x+5, -39.6, 2.85), (x-5, -39.6, 2.85), lit("e8c79c"))
    m.light(x, -38.4, 2.2, 5.5, "ffd29c")


def garden_frames(m):
    """White steel frames shade the garden terrace on the King Street side."""
    xs = [-25+6.2*i for i in range(7)]
    for x in xs:
        m.box(x, NORTH-.2, 0, .24, .24, 3.35, COPING, top=False, bottom=False)
        m.box(x, (NORTH+36.4)/2, 3.35, .5, NORTH-36.4, .22, COPING)
    for y in ((NORTH-.2, 41.4, 39.2) if m.detail else (NORTH-.2,)):
        m.box((xs[0]+xs[-1])/2, y, 3.4, xs[-1]-xs[0], .16, .16, COPING)


def build(m):
    m.cap([(-38.6, -38.6), (38.6, -38.6), (38.6, 44.3), (-38.6, 44.3)], .04, pavers("b9b2a5"))
    podium(m)
    net(m)
    crown(m)
    garden_frames(m)
    if m.detail:
        for x, y in ((31, -13), (32.5, -14.5)):
            m.column(x, y, 8.02, .5, .55, COPING, 8, .3)
        m.box(27, 29, 8.02, 1.1, 1.1, .35, COPING)
