"""MIT Media Lab, Building E14. Offset laboratory boxes behind aluminium pipe
screens, a drum on the roof and one long canopy with a curved west end.
Tiers were read from USGS 3DEP returns. Local ground is 2.6 m in that survey.
The origin sits on the regional roof outline so the party wall meets E15.
"""
from math import cos, sin, tau
from art import circle, edges, glass, lit, metal, rectangle, warm, window

PLACE = dict(name="MIT Media Lab", at=[-71.08729081, 42.36046872], angle=24.6,
             group="civic", order=60, view=[0, -2, 12, 17.95, 63, 17], detail=70,
             anchor=[0, 0, 33],
             # E15 and E14 share one survey block. Clip E14 and leave Wiesner.
             clear=[[0, 0, 58, 42]],
             buildingCut=[[(-37.5, -25), (32.5, -25), (32.5, 23.7), (-37.5, 23.7)]])

# metal() glows a little at night, so broad walls use plain paint.
PANEL = "a8b1b5"
PIER = "8a949a"
SCREEN = "8b959b"
PIPE = "78838a"
RAIL = metal("abb4b8")
JOINT = "5b666d"
SLAB = "c0c8ca"
ROOF = "c0c6c6"
DECK = "9ba2a3"
WHITE = "e8eae7"
PANE = glass("5f8794")
CLEAR = glass("7ea6ae")
ROOM = warm("7b9ba0")
VEIL = window("89949a")   # an occupied room seen through the pipes
AQUA = glass("4f8583")
ATRIUM = warm("4f8583")
STONE = "b7b4ac"
TOP = 22.4

CORE = [(-29, -21.8), (29.5, -21.8), (29.5, 20), (19, 20), (19, 23.9),
        (-25, 23.9), (-25, 20), (-29, 20)]
CANOPY = [(-23.1, 5.5), (-24.1, 1.5), (-25, -3.5), (-26.3, -7.5), (-27, -11),
          (-26.8, -14), (-25.9, -16.5), (-24.3, -18.5), (-21.5, -19.9),
          (-18, -20.9), (-12.5, -21.6), (11.2, -21.6), (11.2, -19.4),
          (8.6, -17.5), (8.5, 5.5)]


def occupied(face, floor, bay, share=5):
    """The same rooms are lit at both levels of detail."""
    return (face*37 + floor*53 + bay*29 + floor*bay*7) % 23 < share


def slope(x):
    return 29.2 - (x + 22.5)*.0825


def crest_of(ring, d=1.35):
    """Set the high edge back along the free west and south sides only."""
    out = [(ring[0][0]+d, ring[0][1])]
    for (a, b), (x, y), (c, e) in zip(ring, ring[1:11], ring[2:]):
        k = ((c-a)**2 + (e-b)**2)**.5
        out.append((x - (e-b)/k*d, y + (c-a)/k*d))
    return out + [(ring[11][0], ring[11][1]+d)] + ring[12:]


def screen(m, wall, z, face, tiers=2, height=8.1):
    """Double-height panels of horizontal pipes. Panels are 1.22 m wide."""
    n = round(wall.length/1.22)
    w = wall.length/n
    for t in range(tiers):
        base = z + t*(height+.2)
        for floor in range(2):
            for bay in range(n//2):
                if occupied(face, t*2+floor, bay, 6):
                    wall.panel((2*bay+1)*w, base+.75+floor*4.05, w*1.86, 2.35, VEIL, .09)
        if not m.detail:
            continue
        for i in range(n+1):
            strong = i % 4 == 0
            wall.panel(min(max(i*w, .06), wall.length-.06), base, .12 if strong else .045,
                       height, RAIL if strong else JOINT, .24)
        for j in range(1, 15):
            wall.panel(wall.length/2, base+j*height/15, wall.length, .17, PIPE, .17)
    for t in range(tiers+1):
        wall.box(wall.length/2, z+t*(height+.2)-.2, wall.length, .3, .2, RAIL, .1)


def curtainwall(m, wall, z, top, face, bays, floors, share=8, pane=CLEAR, s0=0, s1=None):
    """Dark glass with separate lit rooms and slim aluminium mullions."""
    s1 = wall.length if s1 is None else s1
    w, h = (s1-s0)/bays, (top-z)/floors
    wall.panel((s0+s1)/2, z, s1-s0, top-z, pane, .04)
    for f in range(floors):
        for b in range(bays):
            if occupied(face, f, b, share):
                wall.panel(s0+(b+.5)*w, z+f*h+.3, w*.9, h-.6, ROOM, .12)
    if m.detail:
        for b in range(bays+1):
            wall.panel(min(max(s0+b*w, s0+.05), s1-.05), z, .12, top-z, SLAB, .24)
        for f in range(floors+1):
            wall.box((s0+s1)/2, min(z+f*h, top-.16), s1-s0, .16, .16, SLAB, .08)


def lower(m):
    # Lobby set back under the southwest box, then the main block above it.
    m.prism([(-24.5, -17.6), (-9.5, -17.6), (-9.5, -21.8), (29.5, -21.8), (29.5, 20),
             (19, 20), (19, 23.9), (-25, 23.9), (-25, 20), (-29, 20), (-29, -5.4),
             (-24.5, -5.4)], 0, 5, PANEL, cap=False)
    m.prism(CORE, 5, TOP, PANEL, cap=ROOF, bottom=True)
    m.box(-19.75, -13.75, 5, 20.5, 16.5, 16.7, SCREEN, top=DECK)
    m.box(-30, 6.25, 4, 2, 23.5, 16.6, SCREEN, top=DECK)
    m.box(20.75, -13, 0, 20.5, 21, 20.5, PIER, top=DECK)
    # Parapet line and the slim roof edge over the west and east bays.
    for a, b in ((( -29, 20), (-29, -5.5)), ((11, -21.8), (29.5, -21.8)),
                 ((29.5, -21.8), (29.5, -4))):
        w = m.wall(a, b)
        w.box(w.length/2, TOP-.35, w.length, 1.5, .4, SLAB, .5)
    # Glass lobby and its round columns.
    curtainwall(m, m.wall((-24.5, -17.6), (-9.5, -17.6)), 1.2, 4.9, 1, 10, 1, 10)
    curtainwall(m, m.wall((-24.5, -5.4), (-24.5, -17.6)), 1.2, 4.9, 2, 8, 1, 9)
    for x, y in ((-28, -20), (-19, -20), (-28, -11.5)):
        m.column(x, y, 1.1, .45, 3.95, WHITE, 14 if m.detail else 6, cap=False)


def screens(m):
    south = m.wall((-30, -22), (-9.5, -22))
    west = m.wall((-30, -5.5), (-30, -22))
    screen(m, south, 5.2, 3)
    screen(m, west, 5.2, 4)
    screen(m, m.wall((-31, 18), (-31, -5.5)), 4.1, 5)
    # Pale full-height glazing beside the grey pier.
    glazed = m.wall((-9.5, -21.8), (6.5, -21.8))
    curtainwall(m, glazed, 1.2, TOP-.1, 6, 11, 5, 9)
    m.box(8.55, -21.95, 0, 4.1, .9, TOP+.1, PIER)
    # Five stair landings, then the southeast laboratory.
    front = m.wall((10.5, -23.5), (31, -23.5))
    for f in range(5):
        for b in range(2):
            tint = ROOM if occupied(7, f, b, 9) else PANE
            front.panel(1.9+b*2.35, 1.1+f*3.95, 2.1, 2.75, tint, .05)
    side = m.wall((31, -23.5), (31, -2.5))
    curtainwall(m, front, .8, 11.8, 8, 10, 3, 8, s0=6.6)
    curtainwall(m, side, .8, 11.8, 9, 14, 3, 6)
    screen(m, m.wall(front.xy(6.6), front.b), 12.2, 10, 1)
    screen(m, side, 12.2, 11, 1)
    # Office strips between the southeast box and the courtyard.
    east = m.wall((29.5, -2.5), (29.5, 20))
    for f in range(5):
        z = 1.2+f*4.25
        east.panel(east.length/2, z, east.length-1.6, 2.35, PANE, .05)
        for b in range(9):
            if occupied(12, f, b, 6):
                east.panel(1.9+b*2.33, z+.1, 2.1, 2.15, ROOM, .08)
        if m.detail:
            for b in range(10):
                east.panel(.85+b*2.31, z, .1, 2.35, SLAB, .2)
    for wall, face, bays in ((m.wall((29.5, 20), (19, 20)), 13, 4),
                             (m.wall((-25, 20), (-29, 20)), 14, 2)):
        for f in range(5):
            for b in range(bays):
                tint = ROOM if occupied(face, f, b, 5) else PANE
                wall.panel(wall.length*(b+.5)/bays, 1.2+f*4.25,
                           wall.length/bays-.35, 2.35, tint, .05)


def canopy(m):
    """A sloping slab whose edge drops about a metre around a thin lip."""
    rim, crest = CANOPY, crest_of(CANOPY)
    hub = (-8, -8)
    for (a, b), (c, d) in zip(edges(rim), edges(crest)):
        low, high = slope(a[0])-1.15, slope(b[0])-1.15
        m.quad((*a, low-.3), (*b, high-.3), (*b, high), (*a, low), SLAB)
        m.quad((*a, low), (*b, high), (*d, slope(d[0])), (*c, slope(c[0])), SLAB)
        m.tri((*c, slope(c[0])), (*d, slope(d[0])), (*hub, slope(hub[0])), ROOF)
        m.tri((*b, high-.3), (*a, low-.3), (*hub, slope(hub[0])-1.45), WHITE)


def crown(m):
    # The upper gallery stops short of the canopy to leave a corner terrace.
    room = [(-19.4, 5.4), (-19.4, -8), (-16.5, -13.5), (-9.5, -21), (8.4, -21), (8.4, 5.4)]
    for (a, b) in edges(room):
        za, zb = slope(a[0])-1.35, slope(b[0])-1.35
        m.quad((*a, TOP), (*b, TOP), (*b, zb), (*a, za), CLEAR)
    for i, (a, b) in enumerate(list(edges(room))[:4]):
        w = m.wall(a, b)
        n = max(2, round(w.length/1.6))
        for k in range(n):
            s = w.length*(k+.5)/n
            tall = slope(w.xy(s)[0])-1.45-TOP
            if occupied(15+i, 1, k, 8):
                w.panel(s, TOP+.3, w.length/n*.9, tall-.7, ROOM, .05)
            if m.detail:
                w.panel(max(.06, s-w.length/n/2), TOP, .12, tall, SLAB, .2)
        if m.detail:
            w.panel(w.length/2, TOP+2.7, w.length, .12, SLAB, .2)
    canopy(m)
    m.column(-22.7, -14.6, TOP, .32, slope(-22.7)-1.35-TOP, WHITE, 12 if m.detail else 6, cap=False)
    if m.detail:
        # Glass guard and small recessed lamps over the terrace.
        for a, b in (((-29.4, -5.6), (-29.4, -21.4)), ((-29.4, -21.4), (-13, -21.4))):
            m.rail([(*a, TOP+.75), (*b, TOP+.75)], .045, RAIL, 4)
            w = m.wall(a, b)
            for k in range(9):
                m.beam((*w.xy(w.length*k/8), TOP-.7), (*w.xy(w.length*k/8), TOP+.75), .03, RAIL, 3)
        for x, y in ((-24, -6), (-24.2, -10.5), (-22.2, -8.2), (-22, -17), (-19.4, -14.8), (-17.8, -18.4)):
            z = slope(x)-1.62
            ring = circle(x, y, .3, 8)
            m.prism(ring, z, z+.3, lit("ffd59a"), cap=False, bottom=True)

    # Raised atrium roof, a single slope with an L of glass.
    def lift(x): return 29.6+(x+10.5)*.13
    ring = [(-10.5, -14.7), (6.5, -14.7), (6.5, 5.5), (-10.5, 5.5)]
    for a, b in edges(ring):
        m.quad((*a, 26.4), (*b, 26.4), (*b, lift(b[0])), (*a, lift(a[0])), SLAB)
    m.quad(*[(x, y, lift(x)) for x, y in ring], ROOF)

    def pane(x0, y0, x1, y1, tint, up):
        m.quad(*[(x, y, lift(x)+up) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], tint)
    pane(-9.4, -2.5, 4.6, 3.6, AQUA, .07)
    pane(-9.4, -12.4, -.7, -2.5, AQUA, .07)
    for i, j in ((1, 1), (5, 0), (3, 3), (1, 5), (4, 6)):
        x, y = -9.4+i*1.74, 3.6-(j+1)*2
        pane(x+.12, y+.12, x+1.62, y+1.88, ATRIUM, .1)
    if m.detail:
        for i in range(9):
            x = -9.4+i*1.75
            pane(x-.05, -12.4 if i < 6 else -2.5, x+.05, 3.6, SLAB, .14)
        for j in range(9):
            y = 3.6-j*2
            pane(-9.4, y-.05, 4.6 if y >= -2.5 else -.7, y+.05, SLAB, .14)

    # The lecture drum and the tall flat box joined to it.
    n = 48 if m.detail else 20
    m.column(17.25, -10.75, TOP, 8.75, 5.9, PANEL, n, cap=ROOF)
    m.box(18.75, 6.75, TOP, 21.5, 21.5, 7.25, PANEL, top=ROOF, bottom=False)
    if m.detail:
        for i in range(n):
            a = tau*(i+.5)/n
            if sin(a) < .7:
                x, y = 17.25+8.78*cos(a), -10.75+8.78*sin(a)
                m.beam((x, y, TOP), (x, y, TOP+5.9), .1, PIER, 4)
        m.edge(circle(17.25, -10.75, 8.72, n), TOP+5.92, .11, SLAB, 4)
        for a, b in (((29.5, -4), (29.5, 17.5)), ((29.5, 17.5), (8, 17.5))):
            w = m.wall(a, b)
            for i in range(1, 9):
                w.panel(w.length*i/9, TOP+.1, .12, 7, PIER, .16)
            w.box(w.length/2, TOP+7.05, w.length, .2, .25, SLAB, .04)

    # Link, corridor roof and the screened plant along the party wall.
    m.box(15, 20.7, TOP, 8, 6.4, 4.1, PANEL, top=ROOF, bottom=False)
    m.box(-8.5, 8.25, TOP, 33, 5.5, 4.1, PANEL, top=ROOF, bottom=False)
    m.box(2, 17.45, TOP, 18, 12.9, 9.3, PANEL, top=ROOF, bottom=False)
    m.quad((-25, 11, 26.5), (-7, 11, 26.5), (-7, 23.9, 26.5), (-25, 23.9, 26.5), DECK)
    for x, y, w, d in ((-16, 11.45, 18, .9), (-16, 23.45, 18, .9), (-24.55, 17.45, .9, 11.1)):
        m.box(x, y, TOP, w, d, 9.8, PANEL, top=SLAB, bottom=False)
    for x, y, w, d in ((2, 11.3, 18, .6), (2, 23.6, 18, .6), (10.7, 17.45, .6, 11.7), (-6.7, 17.45, .6, 11.7)):
        m.box(x, y, 31.7, w, d, .5, SLAB, bottom=False)
    for x, y, w, d, h in ((-20.5, 20.3, 5.4, 3, 1.7), (-13.4, 20.6, 5.2, 2.6, 1.6),
                          (-18, 14.6, 4, 1.7, 1.2), (-9.8, 15.7, 2.1, 4.4, 2.1)):
        m.box(x, y, 26.5, w, d, h, "8d989d", top="7c878c", bottom=False)
    if m.detail:
        for x in (1.1, 3.4, 5.7):
            m.box(x, 18.3, 31.7, 1.5, 1.7, .55, SLAB, top=PANE, bottom=False)
        for w in (m.wall((-25, 23.9), (-25, 11)), m.wall((-25, 11), (11, 11)), m.wall((11, 23.9), (-25, 23.9))):
            k = round(w.length/2.4)
            for i in range(1, k):
                w.panel(w.length*i/k, 26.6, .12, 5, PIER, .16)
        for x, y in ((-19.3, 21), (-12.3, 21), (-14.8, 21)):
            m.column(x, y, 28.1, .8, .35, "59656b", 10)


def site(m):
    # Raised planting along Amherst Street and steps at the open corner.
    m.box(-9.25, -23.9, 0, 31.5, 4.2, 1.1, STONE, top="5d7448", bottom=False)
    m.box(-19.75, -13.75, 0, 20.5, 16.5, 1.15, STONE, bottom=False)
    for i in range(7):
        m.box(-27.5, -22.1-i*.36, 0, 5, .36, 1.05-i*.15, STONE, bottom=False)
    # E15's exposed end where the shared survey block was clipped.
    m.box(-5, 23.9, 0, 49.4, .4, 15.2, "d5d8d6", bottom=False)
    if m.detail:
        for x in (-29.7, -25.2):
            m.rail([(x, -24.5, 1), (x, -22, 2)], .035, RAIL, 4)
        for x in (-22, -14, 2):
            m.light(x, -19.6, 4.7, 6, "ffcf91")


def build(m):
    lower(m)
    screens(m)
    crown(m)
    site(m)
