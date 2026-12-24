"""177 Huntington Avenue, the concrete slab tower beside the reflecting pool.

Local +X runs northeast along Huntington Avenue and +Y faces the plaza.
Outline from the city's survey. Floor edges and roof levels from USGS lidar.
"""
from math import hypot, tau, sin, cos
from art import glass, window, warm, lit, metal, circle, rectangle

PLACE = dict(name="177 Huntington Avenue", at=[-71.0827872, 42.3449386], angle=48.51,
             group="tower", order=61, view=[0, 0, 52, 18.0, 61, 101], detail=57,
             replace=[[0, 0, 38, 15]])

STONE = "d0c6b4"
SHADE = "bdb29f"
EDGE = "d8cebd"
SEAM = "b7ac9a"
COFFER = "8d8475"
ROOF = "dcdcd6"
CURB = "c3c2bb"
PIT = "71736f"
STEEL = metal("a4aaa8")
DARK = glass("2f4f50")
BLIND = glass("6f9a94")
ROOM = window("c4b692")
BRONZE = metal("4a4540")

FLOOR = 3.52
FIRST = 8.77            # top of the lowest floor edge
SLABS = 23
HEAD, BEAM, SLIT = 90.2, 92.3, 94.6
DECK, TOP = 106.95, 108.2
BACK = 2.55             # glass line behind the outer concrete face
GRID = 32.1
BAYS = 11
STEP = GRID/BAYS

SE = [(-24.1, -10.3), (18.6, -10.3)]
NW = [(23.7, 10.1), (-20.5, 10.1)]
NE_END = [(18.6, -.6), (20.1, -.6), (20.1, -2.8), (23.65, -2.8), (27.2, -.45), (28.2, 3.5), (27.4, 7.2)]
SW_END = [(-20.7, 5.4), (-21.9, 4.1), (-24.8, 3.25), (-23.2, 2.05), (-23.2, -.1),
          (-24.8, -.1), (-27.5, -2.5), (-27.7, -6.6)]
RING = SE + NE_END + NW + SW_END


def notch(m, ends, start, end):
    """Points of one long face, stepping back to the glass line."""
    w = m.wall(*ends)
    return [ends[0], w.xy(start), w.xy(start, -BACK), w.xy(end, -BACK), w.xy(end), ends[1]]


def inset(ring, d):
    """Miter a parapet inward, limited at the sharp southwest blade."""
    out = []
    for i, (x, y) in enumerate(ring):
        n = []
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            k = hypot(bx-ax, by-ay)
            n.append(((ay-by)/k, (bx-ax)/k))
        s = max(.5, 1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((x+d*(n[0][0]+n[1][0])/s, y+d*(n[0][1]+n[1][1])/s))
    return out


def occupied(i, j, side):
    """A repeatable scatter with a few rooms joined, shared by both levels."""
    k = ((i//2)*37 + j*61 + side*23 + (i//2)*j*17) % 101
    return k < 22 and (i+j*3+side) % 5 != 0


def screen(m, ends, start, end, side):
    """Deep egg-crate sunshades in front of a continuous glass wall."""
    w = m.wall(*ends)
    mid = (start+end)/2
    plaza = side == 1
    w.panel(mid, .02, end-start, HEAD-.02, DARK, .03-BACK)
    # Loggia: solid beam below an open slot, both within the frame.
    w.box(mid, HEAD, end-start, 2.25, BEAM-HEAD, EDGE, -1.35)
    w.panel(mid, BEAM, end-start, SLIT-BEAM, "5b564d", .03-BACK)
    run = GRID+1.15
    for j in range(SLABS):
        top = FIRST+j*FLOOR
        w.box(start+run/2, top-.82, run, 1.9, .82, EDGE, -1.6)
    for i in range(BAYS+1):
        s = start+.21+(GRID-.42)*i/BAYS
        w.box(s, 0 if plaza else 3, .42, 1.82, HEAD-(0 if plaza else 3), STONE, -1.6)
    # Slim pier that closes the open corner of the screen.
    w.box(end-.45, 0, .5, .75, HEAD, STONE, -.5)

    for j in range(SLABS):
        z = FIRST+j*FLOOR+.03
        h = FLOOR-.9 if j < SLABS-1 else HEAD-z-.05
        for i in range(BAYS):
            s = start+STEP*(i+.5)
            if occupied(i, j, side):
                w.panel(s, z+.5, STEP-.52, h-.85, ROOM, .06-BACK)
            elif m.detail and (i*5+j*7+side*3) % 11 < 4:
                part = (.42, .6, .85)[(i+j*2) % 3]
                w.panel(s, z+.1, STEP-.5, h*part, BLIND, .06-BACK)
            if m.detail:
                # Coffers in the underside of the next floor.
                b = z+FLOOR-.86 if j < SLABS-1 else HEAD-.02
                for q in (-.62, .62):
                    m.quad(w.pt(s+q-.45, b, -2.2), w.pt(s+q+.45, b, -2.2),
                           w.pt(s+q+.45, b, -1.15), w.pt(s+q-.45, b, -1.15), COFFER)
    if m.detail:
        for j in range(SLABS):
            w.panel(mid, FIRST+j*FLOOR+.03, end-start, .3, SHADE, .08-BACK)

    if plaza:
        w.box(start+GRID/2, 3.05, GRID, .3, .35, BRONZE, -2.3)
        # Lintel over the recessed corner doorway.
        a = start+GRID-STEP+.1
        w.box((a+end)/2, 4.9, end-a, 2.15, 1.35, EDGE, -1.15)
        w.panel((a+end)/2, .1, end-a-1.3, 2.75, warm("5a5144"), .07-BACK)
        for i in (2, 5, 6):
            w.panel(start+STEP*(i+.5), 3.5, STEP-.55, 3.9, warm("4f6a66"), .06-BACK)
    else:
        # The avenue side stands on a blank concrete wall with a ledge.
        w.box(start+GRID/2, -1.2, GRID, 2, 4.42, STONE, -1.5)
        for i in (3, 7, 8):
            w.panel(start+STEP*(i+.5), 3.5, STEP-.55, 4, warm("4f6a66"), .06-BACK)


def seams(m, w, z0, z1, lines=()):
    """Cast panel joints line up with the floors."""
    if w.length < 1:
        return
    n = 0
    z = FIRST-FLOOR
    while z < z1-.4:
        if z > z0+.4:
            w.panel(w.length/2, z-.04, w.length, .08, SEAM, .025)
        z += FLOOR
    for s in lines:
        w.panel(s, z0, .08, z1-z0, SEAM, .025)


def crown(m):
    inner = inset(RING, .42)
    well = rectangle(-1.1, -.5, 8.1, 16.6)
    m.sides(RING, SLIT, RING, TOP, STONE)
    for i in range(len(RING)):
        j = (i+1) % len(RING)
        a, b, c, d = RING[i], RING[j], inner[j], inner[i]
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), EDGE)
        m.quad((*c, DECK), (*d, DECK), (*d, TOP), (*c, TOP), SHADE)
    m.cap(inner, DECK, ROOF, [well[::-1]])
    # Cooling plant below the roof, with its two fan cells rising inside.
    m.sides(well[::-1], 101.6, well[::-1], DECK, SHADE)
    m.cap(well, 101.6, PIT)
    m.box(-1.1, -.6, 101.6, 5.4, 10.8, 3.6, "8c8f8a")
    n = 20 if m.detail else 10
    for y in (-3.1, 1.9):
        m.column(-1.1, y, 105.2, 2.28, 2.35, "9a9c96", n, cap="484d4c")
        if m.detail:
            m.edge(circle(-1.1, y, 2.25, n), 107.58, .1, STEEL, 4)
            m.column(-1.1, y, 107.55, .42, .2, STEEL, 8)
            for k in range(10):
                a = tau*k/10
                m.beam((-1.1, y, 107.66), (-1.1+2.2*cos(a), y+2.2*sin(a), 107.66), .06, STEEL, 3)
    # Raised roof beams that divide the deck.
    for x, y, a, b in ((-7.5, 4.4, 3, 9.8), (5.9, -.1, 3.6, 18.6), (-20, -6.2, 3.4, 7),
                       (18.9, 5, 1.6, 8.8)):
        m.box(x, y, DECK, a, b, .8, ROOF, top="e6e6e1", bottom=False)
    # Open steel frames over the light wells.
    for x, y, a, b in ((13, 5.2, 6.6, 3.2), (-14.2, 5.2, 6.6, 3.2), (-8.6, -5.6, 5.4, 3.2)):
        m.box(x, y, DECK, a, b, .12, PIT, bottom=False)
        if m.detail:
            for s in (-.8, .8):
                m.beam((x-a/2, y+s, DECK+.5), (x+a/2, y+s, DECK+.5), .08, STEEL, 4)
            for k in range(9):
                u, v = x-a/2+a*k/9, x-a/2+a*(k+1)/9
                q = .8 if k % 2 else -.8
                m.beam((u, y-q, DECK+.5), (v, y+q, DECK+.5), .055, STEEL, 3)
    # Equipment cabinet and slim post, the highest returns in the survey.
    m.box(-11, 7.7, DECK, 2.2, 1.6, 1.5, CURB, bottom=False)
    m.box(-11, 5.75, DECK, 1.1, .8, 3.28, CURB, bottom=False)
    m.column(-1.25, 8.75, DECK, .09, 3.25, STEEL, 5)
    if m.detail:
        m.box(13, -3.6, DECK, 6, .7, .42, CURB, bottom=False)
        m.box(-13.2, -1.2, DECK, 5, .6, .4, CURB, bottom=False)
        m.box(20.6, .2, DECK, 1.5, 1, .9, CURB, bottom=False)


def build(m):
    east = (7.5, 41.45)
    west = (7.7, 42.4)
    a, b = notch(m, SE, *east), notch(m, NW, *west)
    low = list(SW_END)
    low[3], low[4] = (-24, 2.65), (-24, -.1)
    body = a + NE_END + b + low
    m.sides(body, -1.2, body, SLIT, STONE)
    for p in (a, b):                       # underside of the blank upper wall
        m.quad(*[(*q, SLIT) for q in (p[1], p[2], p[3], p[4])], SHADE)
    m.cap([(-24.02, 2.67), (-24.02, -.1), (-23.2, -.1), (-23.2, 2.05)], SLIT, EDGE)
    screen(m, SE, *east, 0)
    screen(m, NW, *west, 1)
    crown(m)

    # Southwest slot: one office window per floor behind the concrete blade.
    slot = m.wall((-24, 2.65), (-24, -.1))
    c = slot.length/2
    slot.panel(c, .1, 2.3, 7.7, DARK)
    for j in range(SLABS):
        z = FIRST+j*FLOOR
        slot.panel(c, z+.2, 2.3, 2.35, ROOM if j in (3, 9, 10, 17) else DARK, .04)
        if m.detail:
            slot.box(c, z-.1, 2.4, .3, .3, EDGE, .12)
    slot.box(c, 90.4, 2.6, .8, 1.5, EDGE, .3)

    # Northeast slot: the full-height lighting cove beside the avenue entrance.
    m.quad((18.72, -.63, 4.4), (19.12, -.63, 4.4), (19.12, -.63, 106), (18.72, -.63, 106),
           lit("ffc067"))
    end = m.wall((18.6, -10.3), (18.6, -.6))
    end.panel(9.58, 8.4, .2, 97.6, lit("ffc067"), .04)
    end.arch(6.1, 3.7, 5.6, 4.1, warm("8a6d45"), .05, 12 if m.detail else 6)
    end.panel(6.1, .1, 5.2, 2.9, warm("5a5144"), .05)
    end.box(6.3, 3.05, 6.6, 3, .62, BRONZE, 1.5)       # blank canopy fascia
    m.light(*end.xy(6.2, 2), 2.7, 6, "ffc27a")
    m.light(19.3, -1.5, 9, 5, "ffb75c")
    if m.detail:
        for q in (3.55, 4.4, 5.25, 6.1, 6.95, 7.8, 8.65):
            end.panel(q, .1, .09, 2.9, BRONZE, .09)
        for q in (4.7, 6.1, 7.5):
            end.panel(q, 3.7, .1, 3.1 if q != 6.1 else 4, BRONZE, .09)
        # Joints on blank ends, frame margins and the upper wall.
        ends = NE_END + NW[:1]
        for p, q in zip(ends[3:], ends[4:]):
            seams(m, m.wall(p, q), 0, TOP)
        seams(m, end, 8.2, TOP, (4.85,))
        tail = NW[1:] + SW_END + SE[:1]
        for i, (p, q) in enumerate(zip(tail, tail[1:])):
            if i not in (3, 4, 5):
                seams(m, m.wall(p, q), 0, TOP)
        for face, (s, e) in ((SE, east), (NW, west)):
            w = m.wall(*face)
            seams(m, m.wall(w.a, w.xy(s)), 0, SLIT)
            seams(m, w, SLIT, TOP, [s+STEP*2*k for k in range(6)])
