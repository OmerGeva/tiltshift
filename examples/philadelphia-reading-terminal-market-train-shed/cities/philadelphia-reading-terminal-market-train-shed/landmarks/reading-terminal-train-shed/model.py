"""Reading Terminal's 1893 train shed, above the market between 12th Street and the alley.

+Y runs up the shed to Arch Street, +X east. The headhouse, its low concourse
and the Arch Street bridge are separate buildings and stay on the map. Filbert
Street passes through the bay at TUNNEL. Roof heights follow the 2015 lidar.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, warm

HALF = 41.4                        # cornice edge
END = 78.25                        # end planes, north and south
FACE = 40.7                        # side walls
PITCH = 15.3                       # one truss bay
EDGE = [-76.5+PITCH*i for i in range(11)]
TUNNEL = (EDGE[3], EDGE[4])        # Filbert Street
PIER = 1.3                         # half width of a pilaster
SOUTH, NORTH = (TUNNEL[0]+.7, TUNNEL[1]-.7)

PLACE = dict(
    name="Reading Terminal Train Shed", at=[-75.1590553, 39.9530877], angle=-9.43,
    group="attraction", view=[-4, 14, 9, 17.75, 58, 142], detail=70,
    replace=[[-HALF, -END, HALF, END]],
    lot=dict(ground=[-42.2, -79, 42.2, 79], surface="plaza"),
)

PAINT = "b3988b"                   # rosy tan painted metal
PANEL = "a58a7e"
LIGHT = "c1a89b"
BUFF = brick("b9a68a")
RED = brick("a28069")
GRANITE = ashlar("aaa49b")
WHITE = "e6e8e7"
SEAM = "bfc4c5"
GRAY = metal("76828a")
RIM = metal("8b969c")
DARK = "3b4046"
PATINA = "8fa898"
CAP = metal("5d5c62")
STEEL = "33373d"
PANE = glass("4a5b69")
ROOM = warm("4a5b69")
MILK = glass("c0c8cb")             # translucent lunette
GLOW = warm("c0c8cb")
AWNING = "2f5f50"
MAROON = "74343a"

# Median lidar height across the arch, averaged over the two sides.
ARCH = [(0, 34.0), (3.4, 33.5), (8.5, 32.5), (13, 31.3), (18, 29.7), (22.4, 28.1),
        (26, 26.6), (30, 24.6), (34, 22.1), (38, 18.8), (39.2, 17.7), (HALF, 16.95)]
SOUTH_VENT = (-62.6, -4.2)
NORTH_VENT = (20, 62.9)


def arch(x):
    x = abs(x)
    for (a, p), (b, q) in zip(ARCH, ARCH[1:]):
        if x <= b:
            return p+(q-p)*(x-a)/(b-a)
    return ARCH[-1][1]


def inner(x):
    """Underside of the deep metal rim at each open end."""
    x = abs(x)
    return arch(min(x*1.045, HALF))-2.6-.012*x


def slab(m, profile, y0, y1, paint):
    """An extruded roof strip. Profile runs west to east."""
    for (a, p), (b, q) in zip(profile, profile[1:]):
        m.quad((a, y0, p), (b, y0, q), (b, y1, q), (a, y1, p), paint)


def raised(m, profile, y0, y1, side, paint=WHITE, low=None):
    """A roof monitor with vertical sides that meet the arch below."""
    slab(m, profile, y0, y1, paint)
    base = low or arch
    (a, p), (b, q) = profile[0], profile[-1]
    m.quad((a, y1, base(a)), (a, y0, base(a)), (a, y0, p), (a, y1, p), side)
    m.quad((b, y0, base(b)), (b, y1, base(b)), (b, y1, q), (b, y0, q), side)
    for (a, p), (b, q) in zip(profile, profile[1:]):
        m.quad((a, y0, base(a)), (b, y0, base(b)), (b, y0, q), (a, y0, p), side)
        m.quad((b, y1, base(b)), (a, y1, base(a)), (a, y1, p), (b, y1, q), side)


def roof(m):
    pts = [(-x, z) for x, z in ARCH[::-1]]+ARCH[1:]
    slab(m, pts, -END, END, WHITE)
    cap = [(-3.4, 37.25), (0, 37.8), (3.4, 37.25)]
    raised(m, [(-3.4, 35.1), (0, 35.5), (3.4, 35.1)], SOUTH_VENT[1], NORTH_VENT[0], SEAM)
    for (y0, y1), pane, seed in ((SOUTH_VENT, PANE, 0), (NORTH_VENT, WHITE, 1)):
        raised(m, cap, y0, y1, GRAY)
        for s in (-1, 1):
            # Glazed shoulders in the south, covered ones in the north.
            strip = sorted([(s*3.4, 35.3), (s*8.4, 33.5)])
            raised(m, strip, y0, y1, GRAY, pane)
            low = sorted([(s*12.2, 31.6), (s*22.4, 29.75)])
            raised(m, low, y0, y1, SEAM)
            if m.detail:
                n = 14 if seed == 0 else 0
                for i in range(1, n):
                    y = y0+(y1-y0)*i/n
                    m.beam((s*3.45, y, 35.33), (s*8.4, y, 33.55), .07, STEEL, 3)
                if n:
                    m.beam((s*5.9, y0, 34.45), (s*5.9, y1, 34.45), .07, STEEL, 3)
    # An expansion curb crosses the south end.
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if m.detail:
            m.beam((a, -63.9, p+.1), (b, -63.9, q+.1), .22, SEAM, 4)
    if m.detail:
        for x in (10.5, 25.5, 29.5, 33.5, 37):
            for s in (-1, 1):
                z = arch(x)+.05
                m.beam((s*x, -END, z), (s*x, END, z), .09, SEAM, 3)
    # Exhaust stacks, paired across the ridge.
    for s in (-1, 1):
        for x, y in ((32.8, 53.8), (30.6, 38.2), (32.8, 23)):
            z = arch(x)
            m.column(s*x, y, z-.4, .42, 3, RIM, 8 if m.detail else 4)
            if m.detail:
                m.column(s*x, y, z+2.6, .75, .45, RIM, 8, .3)
    if m.detail:                              # twin vents near the north ridge
        for x in (-1.8, .2):
            m.column(x, 74.2, 33.8, .35, .9, RIM, 8)
    # Louvered equipment over the south eaves.
    for x, y, d in ((-38, -38.4, 11.3), (-38, -53.2, 11), (38.2, -54.5, 7.5)):
        n = round(d/2.8)
        for i in range(n):
            m.box(x, y+(i+.5)*d/n-d/2, 17.4, 3.8, d/n-.45, 6.2, "d3d6d4")


def rows(n, a, b): return [a+(b-a)*i/n for i in range(n+1)]


def lunette(m, sign, sill, busy):
    """Translucent end wall behind the deep arched rim."""
    y, back = sign*END, sign*(END-1.6)

    def face(a, b, c, d, paint):
        m.quad(*((a, b, c, d) if sign < 0 else (b, a, d, c)), paint)

    xs = [-HALF, -39.2, -36, -32, -27, -21, -14, -7, 0, 7, 14, 21, 27, 32, 36, 39.2, HALF]
    for a, b in zip(xs, xs[1:]):
        p, q = [inner(x) if abs(x) < 36.5 else 0 for x in (a, b)]
        if abs(a) > 36.5 or abs(b) > 36.5:
            # The rim meets the masonry at each springing.
            p = q = 9 if sign > 0 else sill
        face((a, y, p), (b, y, q), (b, y, arch(b)), (a, y, arch(a)), GRAY)
        if abs(a) < 36.5 and abs(b) < 36.5:
            face((a, back, p), (b, back, q), (b, y, q), (a, y, p), RIM)
            if m.detail:
                m.beam((a, y+sign*.08, p+.2), (b, y+sign*.08, q+.2), .2, RIM, 4)
        if m.detail:
            m.beam((a, y+sign*.05, arch(a)-.12), (b, y+sign*.05, arch(b)-.12), .2, RIM, 4)
    # Pale panes stand between dark posts. Only a few back onto lit rooms.
    posts = [-32, -24, -16, -8, 0, 8, 16, 24, 32]
    rise = [sill+1, sill+5, sill+9, 40]
    for i, (a, b) in enumerate(zip(posts, posts[1:])):
        for j, (z0, z1) in enumerate(zip(rise, rise[1:])):
            paint = GLOW if (i*3+j*5+busy) % 7 == 0 else MILK
            for u, v in ((a, (a+b)/2), ((a+b)/2, b)):
                p, q = min(z1, inner(u)), min(z1, inner(v))
                if max(p, q) <= z0:
                    continue
                face((u, back, z0), (v, back, z0), (v, back, max(z0, q)), (u, back, max(z0, p)), paint)
    for x in posts:
        if inner(x) > sill+1.2:
            m.box(x, back+sign*.12, sill+.9, .26, .2, inner(x)-sill-.9, STEEL, bottom=False)
    if m.detail:
        for z in rise[1:-1]:
            w = max(x for x in range(0, 37) if inner(x) > z)
            m.box(0, back+sign*.1, z, 2*w, .16, .16, STEEL)
        for a, b in zip(posts, posts[1:]):
            for k in range(1, 4):
                x = a+(b-a)*k/4
                if inner(x) > sill+1.4:
                    m.box(x, back+sign*.05, sill+1, .09, .1, inner(x)-sill-1, RIM, top=False, bottom=False)
    m.box(0, sign*(END-.75), sill-.1, 74, 1.5, 1.15, RIM)


def window(m, w, s, bay, side):
    z, h, width = 9, 5, 11.6
    w.panel(s, z-.2, width+.4, h+.4, STEEL, .04)
    for g in range(3):                        # three wide groups of sash
        c = s+(g-1)*3.88
        w.panel(c, z, 3.62, h, PANE, .07)
        # Occupied rooms keep the same place at every distance.
        if (bay*5+g*3+side) % 8 == 0:
            w.panel(c+.9, z+1.3, 1.7, 2.4, ROOM, .1)
        if m.detail:
            for i in (1, 2, 3):
                w.panel(c-1.81+3.62*i/4, z, .1, h, STEEL, .13)
    if m.detail:
        for i in (1, 2, 3):
            w.panel(s, z+h*i/4-.05, width, .1, STEEL, .14)


def upper(m, w, side):
    """The painted metal storey. It carries on over Filbert Street."""
    n = w.length
    w.panel(n/2, 6.2, n, 10.8, PAINT, 0)
    w.box(n/2, 6.5, n, .55, .45, PAINT, .25)
    w.box(n/2, 7.35, n, 1, .3, LIGHT, .45)
    if m.detail:
        w.box(n/2, 8.62, n, .35, .2, LIGHT, .15)
        w.box(n/2, 15.95, n, .5, .3, LIGHT, .2)
    w.box(n/2, 16.55, n, .85, .4, LIGHT, .3)
    for i, y in enumerate(EDGE):
        s = END-y if side == 0 else y+END
        if 2 < s < n-2:
            w.box(s, 7.65, 2*PIER, .4, 8.4, PAINT, .15)
            if m.detail:
                w.panel(s, 9.5, 1.5, 4.4, PANEL, .38)
                w.panel(s, 14.5, 1.5, 1, PANEL, .38)
    for i in range(10):
        y = (EDGE[i]+EDGE[i+1])/2
        s = END-y if side == 0 else y+END
        if TUNNEL[0] < y < TUNNEL[1]:
            # Solid panels sit directly above the street portal.
            for k in range(4):
                w.panel(s+(k-1.5)*3.05, 9.3, 2.4, 4.4, PANEL, .06)
        else:
            window(m, w, s, i, side)
        if not m.detail:
            continue
        for k in range(6):
            w.panel(s+(k-2.5)*2, 7.8, 1.45, .7, PANEL, .05)
        for k in range(7):
            w.box(s+(k-3)*2, 6.95, .3, .7, .42, LIGHT, .4)
        for k in range(3):
            c = s+(k-1)*3.88
            w.box(c, 14.65, .6, .12, .75, LIGHT, .06)
            for t in (-.75, .75):
                w.box(c+t, 14.6, .16, .12, .85, LIGHT, .06)
        for k in range(12):
            w.box(s+(k-5.5)*1.25, 16.25, .45, .6, .3, PAINT, .3)


def storefronts(m, w, side):
    """Buff brick, granite piers and market openings at the pavement."""
    for i in range(10):
        lo, hi = EDGE[i], EDGE[i+1]
        y = (lo+hi)/2
        if TUNNEL[0] < y < TUNNEL[1]:
            continue
        s = END-y if side == 0 else y+END
        granite = i == 4                      # beside Filbert Street
        for t in (-1, 1):
            c = s+3.35*t
            if granite and (t > 0) == (side == 0):
                w.box(c+.6*t, 0, 7.4, .5, 6.2, GRANITE, .15)
                if side == 0:                 # the market board, left blank
                    w.box(c+.5*t, 2.7, 6, .35, 3, "e4e2dc", .55)
                    w.panel(c+.5*t, 2.95, 5.5, 2.5, "26305c", .75)
                continue
            if side and i % 3 != 1:           # quieter alley side
                w.panel(c, 2.9, 3.2, 2.2, PANE, .06)
                continue
            w.panel(c, .3, 4.9, 5.2, STEEL, .05)
            if not m.detail:
                w.panel(c, .5, 4.5, 4.8, PANE, .08)
            else:
                w.panel(c, .5, 4.5, 2.7, PANE, .08)
                w.panel(c, 4.3, 4.5, 1, PANE, .08)
            if (i*2+(t > 0)) % 3 == 0:
                w.panel(c-1.1, .6, 2, 2.4, ROOM, .11)
            if side == 0 and i < 9:           # sloping awnings without lettering
                a, b, d, e = w.pt(c-2.6, 3.2, 1.35), w.pt(c+2.6, 3.2, 1.35), w.pt(c+2.6, 4.9, .1), w.pt(c-2.6, 4.9, .1)
                m.quad(a, b, d, e, AWNING)
                if m.detail:
                    m.quad(e, d, b, a, AWNING)
                    m.tri(w.pt(c-2.6, 3.2, .1), a, e, AWNING)
                    m.tri(b, w.pt(c+2.6, 3.2, .1), d, AWNING)
            if m.detail:
                for k in range(-1, 2):
                    w.panel(c+k*1.12, .4, .1, 5, STEEL, .13)
        if m.detail:
            w.box(s, 0, 1.5, .3, 6.1, BUFF, .1)
    for i, y in enumerate(EDGE):
        s = END-y if side == 0 else y+END
        if 2 < s < w.length-2 and i not in (3, 4):
            if not m.detail:
                w.panel(s, 0, 2*PIER, 1.1, GRANITE, .06)
                w.panel(s, 5.6, 2*PIER, .6, GRANITE, .06)
                continue
            w.box(s, 0, 2*PIER, .5, 1.1, GRANITE, .12)
            w.box(s, 1.1, 2*PIER, .42, 4.5, BUFF, .1)
            w.box(s, 5.6, 2*PIER, .55, .6, GRANITE, .12)


def body(m):
    for lo, hi in ((-END+.3, SOUTH), (NORTH, END-.3)):
        ring = [(-FACE, lo), (FACE, lo), (FACE, hi), (-FACE, hi)]
        for k, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
            m.quad((*a, 0), (*b, 0), (*b, 6.3), (*a, 6.3), BUFF)
    # The street passage: steel ceiling, then red-framed shopfronts to the north.
    m.quad((-FACE, NORTH, 6.2), (FACE, NORTH, 6.2), (FACE, SOUTH, 6.2), (-FACE, SOUTH, 6.2), DARK)
    walls = (m.wall((-FACE, NORTH), (FACE, NORTH)), m.wall((FACE, SOUTH), (-FACE, SOUTH)))
    for q, w in enumerate(walls):
        for s in (1.2, w.length-1.2):
            w.box(s, 0, 2.4, .5, 6.2, GRANITE, .1)
        for k in range(8):
            c = 7+k*9.6
            if q == 0:
                w.panel(c, .2, 7.6, 5.4, MAROON, .05)
                w.panel(c, 1.1, 7, 4, ROOM if k % 3 == 0 else PANE, .08)
                if m.detail:
                    for j in range(1, 6):
                        w.panel(c-3.5+j*7/6, 1, .14, 4.2, MAROON, .12)
                    w.panel(c, 3.6, 7, .14, MAROON, .12)
            elif m.detail:
                w.panel(c, .2, 5, 3.6, PANEL, .05)
    if m.detail:
        for k in range(9):
            m.box(-36+k*9, (SOUTH+NORTH)/2, 5.75, .3, NORTH-SOUTH, .45, STEEL, top=False)
        for x in (-30, -10, 10, 30):
            m.light(x, (SOUTH+NORTH)/2, 5.5, 6, "ffc890")
    west = m.wall((-FACE, END), (-FACE, -END))
    east = m.wall((FACE, -END), (FACE, END))
    for side, w in enumerate((west, east)):
        upper(m, w, side)
        storefronts(m, w, side)


def arch_street(m):
    """Buff brick with round openings, under a dark recessed wall."""
    y = END-.3
    w = m.wall((38.4, y), (-38.4, y))
    w.panel(38.4, 0, 76.8, 7.4, BUFF, .02)
    w.panel(38.4, 7.4, 76.8, 1.6, RED, .02)
    w.box(38.4, 5.75, 76.8, .3, .25, GRANITE, .1)
    w.box(38.4, 8.95, 76.8, 1.6, .2, GRANITE, -.55)
    m.quad((38.4, END-1.4, 9), (-38.4, END-1.4, 9), (-38.4, END-1.4, 16), (38.4, END-1.4, 16), DARK)
    for i in range(13):
        s = 38.4+(i-6)*5.6
        n = 8 if m.detail else 3
        if m.detail:
            w.arch(s, .1, 3.9, 5.1, RED, .05, n)
        w.arch(s, .1, 3, 4.6, PANE, .08, n)
        if not m.detail:                      # the shade in each arch head
            w.panel(s, 3, 2.7, 1, AWNING, .12)
        if i in (1, 5, 9, 12):
            w.panel(s, .4, 1.6, 2.1, ROOM, .12)
        if m.detail:
            w.panel(s, 6.3, 1.8, 1.3, STEEL, .06)
            w.arch(s, 2.7, 3.1, 2, AWNING, .3, n)
            w.box(s, 6.1, 2.2, .2, .18, GRANITE, .1)
            w.panel(s, .1, .14, 2.6, STEEL, .14)
    if m.detail:
        for x in range(-32, 33, 8):
            m.box(x, END-1.3, 9.1, .14, .14, 6.4, STEEL, top=False, bottom=False)


def tower(m, x, y, sign):
    """Square corner pier with its metal cap."""
    m.box(x, y, 0, 3.3, 3.3, 6.2, GRANITE, bottom=False)
    m.box(x, y, 6.2, 3.1, 3.1, 10.4, PAINT, bottom=False)
    for z, d, h in ((6.5, 3.8, .4), (7.35, 4.1, .3), (16.35, 3.9, .5)):
        m.box(x, y, z, d, d, h, LIGHT)
    m.prism([(x-1.65, y-1.65), (x+1.65, y-1.65), (x+1.65, y+1.65), (x-1.65, y+1.65)], 16.85, 18.75, CAP,
            cap=False, roof=[(x-1.5, y-1.5), (x+1.5, y-1.5), (x+1.5, y+1.5), (x-1.5, y+1.5)])
    m.box(x, y, 18.6, 3.4, 3.4, .25, CAP)
    m.column(x, y, 18.85, 2.2, .3, PATINA, 4, 0, phase=.7854)
    if m.detail:
        for a, b in (((x-1.55, y+1.55), (x-1.55, y-1.55)), ((x+1.55, y+1.55), (x-1.55, y+1.55)),
                     ((x-1.55, y-1.55), (x+1.55, y-1.55)), ((x+1.55, y-1.55), (x+1.55, y+1.55))):
            w = m.wall(a, b)
            w.panel(1.55, 9.2, 1.9, 5.4, PANEL, .05)
            w.panel(1.55, 9.5, 1.5, 4.8, LIGHT, .08)
            w.panel(1.55, 15, 1.9, 1, PANEL, .05)
    if sign:
        # The curved market marquee keeps its frame and stays blank.
        n = 8 if m.detail else 4
        pts = [(x+3*cos(pi*(.42+.66*i/n)), y+3*sin(pi*(.42+.66*i/n))) for i in range(n+1)]
        for a, b in zip(pts, pts[1:]):
            m.quad((*b, 4.2), (*a, 4.2), (*a, 5), (*b, 5), "e4e2dc")
            if m.detail:
                m.quad((*a, 4.2), (*b, 4.2), (*b, 5), (*a, 5), "cfccc4")
        m.cap(pts+[(x, y)], 5, "d8d5cd")
        if m.detail:
            for z in (6, 7.2):
                m.rail([(*p, z) for p in pts], .05, "e4e2dc", 3)
            for p in pts[1::3]:
                m.beam((*p, 5), (*p, 7.2), .05, "e4e2dc", 3)


def build(m):
    roof(m)
    body(m)
    arch_street(m)
    lunette(m, 1, 15.5, 0)
    lunette(m, -1, 16.8, 3)
    m.quad((-HALF, -END, 0), (HALF, -END, 0), (HALF, -END, 16.9), (-HALF, -END, 16.9), BUFF)
    tower(m, -39.75, 76.75, True)
    tower(m, 39.75, 76.75, False)
    tower(m, -39.75, -76.75, False)
