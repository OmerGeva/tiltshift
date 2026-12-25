"""The 1977 Page Museum: a square mound of lawn under a floating steel roof."""
from math import cos, pi, sin
from art import ashlar, edges, glass, leaf, metal, pavers, warm, washed, water

PLACE = dict(name="Page Museum at La Brea Tar Pits", at=[-118.35542964, 34.06377923], angle=0,
             group="museum", view=[0, -5, 5, 18.95, 58, -27], detail=60,
             replace=[[[-28.1, -23.2], [28.1, -23.2], [28.1, 23.2], [-28.1, 23.2]],
                      [[8.9, 23.2], [18.3, 23.2], [18.3, 34.6], [8.9, 34.6]]],
             lot=dict(ground=[-48, -46, 48, 43], surface="lawn"))

LAWN = leaf("93b480")
CONCRETE = ashlar("d6d1c4")
DECK = pavers("cfcabd")
FRIEZE = "c8c0ae"
FRIEZE_EDGE = ashlar("ddd6c6")
STEEL = metal("4b4f50")
CHARCOAL = "5a5b59"
GLASS = glass("35444b")
FRAME = metal("85898a")
BRICK = pavers("bd8f7b")
SOIL = leaf("5c7446")
FERN = leaf("5f8748")
WHITE = "dedcd3"

TOP = 5.15          # podium
MODULE = 2.277      # roof frame, from the survey
LOW, HIGH = 8.42, 10.5
X, Y = 28.1, 23.2   # podium half sizes
AX, AY = 18.4, 13.75  # atrium half sizes
DRUM = 8.9
LAND = 2.1          # the landings beside the entrance walk
HIP = 16.8


def both(m, points, tint):
    """A convex face on the east wing, and its mirror on the west."""
    for ring in (points, [(-x, y, z) for x, y, z in reversed(points)]):
        for i in range(1, len(ring)-1):
            m.tri(ring[0], ring[i], ring[i+1], tint)


def berm(m):
    steps = [(0, TOP-.03), (12.2, 1.28), (15.2, .5), (19, .02)]
    for (d, z), (e, w) in zip(steps, steps[1:]):
        both(m, [(X+e, -Y-e, w), (X+e, Y+e, w), (X+d, Y+d, z), (X+d, -Y-d, z)], LAWN)
        m.quad((X+e, Y+e, w), (-X-e, Y+e, w), (-X-d, Y+d, z), (X+d, Y+d, z), LAWN)
    # The south slope turns inward and falls to a landing on each side.
    y = -Y-9.75
    both(m, [(7.7, y, LAND), (HIP, -Y, TOP-.03), (7.7, -Y, LAND)], LAWN)
    both(m, [(7.7, -Y, LAND), (HIP, -Y, TOP-.03), (HIP, -21.7, TOP-.03), (7.7, -21.7, LAND)], LAWN)
    both(m, [(7.7, y, LAND), (7.7, -Y-12.2, 1.28), (X+12.2, -Y-12.2, 1.28), (X, -Y, TOP-.03), (HIP, -Y, TOP-.03)], LAWN)
    for (d, z), (e, w) in zip(steps[1:], steps[2:]):
        both(m, [(7.7, -Y-e, w), (X+e, -Y-e, w), (X+d, -Y-d, z), (7.7, -Y-d, z)], LAWN)


def podium(m):
    outline = [(-X, -Y), (-HIP, -Y), (-HIP, -19.2), (-9.1, -19.2), (-7, -21.5), (-4.9, -23.3), (-3, -24.2),
               (3, -24.2), (4.9, -23.3), (7, -21.5), (9.1, -19.2), (HIP, -19.2), (HIP, -Y), (X, -Y), (X, Y), (-X, Y)]
    n = 18 if m.detail else 10
    arc = [(DRUM*cos(pi*i/n), -AY+DRUM*sin(pi*i/n)) for i in range(n+1)]
    void = [(AX, -AY), (AX, AY), (-AX, AY), (-AX, -AY)] + arc[::-1]
    m.cap(outline, TOP, DECK, [void])
    # A pale slab edge reads around the lawn.
    for a, b in edges(outline):
        w = m.wall(a, b)
        w.panel(w.length/2, TOP-.62, w.length, .62, CONCRETE, 0)
    # The hidden lower storey shows only where the mound opens to the south.
    front = outline[2:12]
    for i, (a, b) in enumerate(zip(front, front[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, 0, w.length, TOP-.62, CHARCOAL, 0)
        w.box(s, TOP, w.length+.2, .24, 1.02, CHARCOAL if 0 < i < 8 else CONCRETE, -.14)
        if m.detail:
            w.box(s, TOP+1.02, w.length+.1, .34, .1, FRAME, -.14)
        if 1 < i < 7:
            # Entrance glazing below a blank fascia.
            k = 4 if i == 4 else 1
            for j in range(k):
                t = w.length*(j+.5)/k
                w.panel(t, .12, w.length/k-.16, 2.85, warm("b8a78c") if j in (1, 2) else GLASS, .05)
            w.box(s, 3.1, w.length+.08, .3, 1.1, metal("77756f"), .02)
    # Atrium walls look into the garden.
    for i, (a, b) in enumerate(zip(void, void[1:]+void[:1])):
        w = m.wall(a, b)
        drum, s = i > 3, w.length/2
        w.panel(s, 3.85, w.length, TOP-3.85, CONCRETE, 0)
        w.panel(s, 0, w.length, .55, CONCRETE, 0)
        w.panel(s, .55, w.length, 3.3, GLASS, -.04)
        if drum:
            if (i*7) % 5 == 0:
                w.panel(s, .7, w.length*.84, 2.9, warm("9d927e"), .02)
            if m.detail:
                w.box(0, .55, .09, .12, 3.3, STEEL, .02)
        elif w.length > 10:
            bays = round(w.length/MODULE)
            for j in range(bays):
                t = w.length*(j+.5)/bays
                if (i*5+j*3) % 8 == 0:
                    w.panel(t, .8, 1.5, 2.6, warm("8f8472"), .02)
                if m.detail:
                    w.box(w.length*j/bays, .55, .12, .16, 3.3, FRAME, .03)
        w.box(s, TOP, w.length, .42, .55, CONCRETE, -.24)
        if m.detail:
            w.panel(s, TOP+.55, w.length, .42, glass("8fa5a2"), -.24)


def garden(m):
    m.cap([(-AX, -AY), (AX, -AY), (AX, AY), (-AX, AY)], .04, SOIL)
    pond = [(-14.5, -10.5), (-9.6, -11.5), (-7.2, -5.6), (0, -3.2), (7.2, -5.6), (10.2, -10.2), (13.2, -4.8),
            (8.2, .6), (1, 1.6), (-6, 1.9), (-13, -2.2)]
    m.cap(pond, .09, water("395553"))
    for x, y, h in ((-13, 9.8, 7.7), (-14.2, 3.4, 6.6), (1.2, 8.2, 7.3), (14.6, -10, 7.4), (15.5, 1.4, 6.5), (9, 9.6, 5.2), (-6.7, 6.4, 5.6)):
        m.tree(x, y, .04, h)
    if m.detail:
        for x, y, r in ((-16, -8, 1.6), (-9.5, 11, 1.8), (-3, 4.6, 1.4), (4.8, 4.8, 1.7), (11.8, 5, 1.6), (15.8, -4.6, 1.5), (5.2, 11.4, 1.6)):
            m.ellipsoid(x, y, .4, r, r*.8, .95, FERN, 7, 4)
        m.box(-3.4, 11.4, .04, 28, 1.5, .08, DECK, bottom=False)
    for x, y in ((-10, 1), (10, 2)):
        m.light(x, y, 1.6, 6.5, "ffd39a")


def roof(m):
    """Offset steel grids: 20 by 16 above, 19 by 15 below."""
    xs = [(i-9.5)*MODULE for i in range(20)]
    ys = [(i-7.5)*MODULE for i in range(16)]
    us = [(i-9)*MODULE for i in range(19)]
    vs = [(i-7)*MODULE for i in range(15)]
    wide = .13 if m.detail else .16
    for z, along, across, x1, y1 in ((HIGH, xs, ys, 23.1, 18.55), (LOW, us, vs, us[-1], vs[-1])):
        for x in along:
            m.box(x, 0, z-.075, wide, 2*y1, .15, STEEL, bottom=m.detail)
        for y in across:
            m.box(0, y, z-.075, 2*x1, wide, .15, STEEL, bottom=m.detail)
    for i, x in enumerate(us):
        for j, y in enumerate(vs):
            rim = i in (0, 18) or j in (0, 14)
            if not m.detail and not rim:
                continue
            for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                m.wire((x, y, LOW), (x+dx*MODULE/2, y+dy*MODULE/2, HIGH), .05, STEEL)
    # Blank panels stand in for the sculpted frieze.
    outer = [(-23.45, -18.9), (23.45, -18.9), (23.45, 18.9), (-23.45, 18.9)]
    base = [(x*.992, y*.99) for x, y in outer]
    inner = [(x*.984, y*.98) for x, y in outer]
    m.prism(base, 8.28, 11.06, FRIEZE, cap=False, roof=outer)
    for (a, b), (c, d), (e, f) in zip(edges(outer), edges(inner), edges(base)):
        m.quad((*a, 11.2), (*b, 11.2), (*d, 11.2), (*c, 11.2), FRIEZE_EDGE)
        m.quad((*a, 11.06), (*b, 11.06), (*b, 11.2), (*a, 11.2), FRIEZE_EDGE)
        m.quad((*d, 8.28), (*c, 8.28), (*c, 11.2), (*d, 11.2), FRIEZE)
        m.quad((*c, 8.28), (*d, 8.28), (*f, 8.28), (*e, 8.28), CONCRETE)
        if m.detail:
            w = m.wall(a, b)
            bays = round(w.length/(MODULE*2))
            for j in range(1, bays):
                s = w.length*j/bays
                lean = .19
                m.quad(w.pt(s-.035, 8.3, .02-lean), w.pt(s+.035, 8.3, .02-lean),
                       w.pt(s+.035, 11.05, .02), w.pt(s-.035, 11.05, .02), "a49d8d")
    piers = [(i*MODULE, s*7*MODULE) for i in (-9, -6, -3, 0, 3, 6, 9) for s in (-1, 1)]
    piers += [(s*9*MODULE, j*MODULE) for j in (-4, 0, 4) for s in (-1, 1)]
    for x, y in piers:
        m.column(x, y, TOP, .56, 2.45, CONCRETE, 8 if m.detail else 4, .43, phase=pi/8 if m.detail else pi/4)
        m.box(x, y, TOP+2.45, .22, .22, LOW-TOP-2.45, STEEL, top=False, bottom=False)


def approach(m):
    m.box(0, -33.6, .02, 9.2, 21, .06, BRICK, bottom=False)
    m.box(0, -43.1, .025, 18, 5.4, .06, CONCRETE, bottom=False)
    if m.detail:
        for y in (-39, -35, -31, -27):
            m.box(0, y, .08, 9.1, .3, .03, CONCRETE, bottom=False)
        for x in (-1.55, 1.55):
            m.box(x, -33, .08, .22, 18, .03, CONCRETE, bottom=False)
    for s in (-1, 1):
        # Side walls, landing and two flights up to the podium.
        m.box(s*4.8, -28.1, 0, .34, 9.8, 3.05, CHARCOAL, bottom=False)
        m.box(s*6.3, -26.2, 0, 2.8, 13.6, LAND+.03, CONCRETE, bottom=False)
        wall = [(-40.9, 0), (-33, 0), (-33, 3.05), (-40.9, .95)]
        for x, flip in ((s*4.63, s > 0), (s*4.97, s < 0)):
            q = [(x, y, z) for y, z in wall]
            m.quad(*(q[::-1] if flip else q), CHARCOAL)
        q = [(s*4.63, -40.9, .95), (s*4.97, -40.9, .95), (s*4.97, -33, 3.05), (s*4.63, -33, 3.05)]
        m.quad(*(q if s > 0 else q[::-1]), FRAME)
        n = 13 if m.detail else 5
        for i in range(n):
            y0 = -40.9+7.9*i/n
            m.box(s*6.3, (y0-33)/2, LAND*i/n, 2.6, -33-y0, LAND/n+.02, CONCRETE, bottom=False)
        n = 18 if m.detail else 6
        for i in range(n):
            x0 = 7.7+(HIP-7.7)*i/n
            m.box(s*(x0+HIP)/2, -20.5, LAND+(TOP-LAND)*i/n, HIP-x0, 2.4, (TOP-LAND)/n, CONCRETE, bottom=False)
        if m.detail:
            for y in (-21.65,):
                m.wire((s*7.7, y, LAND+1), (s*HIP, y, TOP+1), .035, FRAME)
                for k in range(5):
                    t = k/4
                    m.wire((s*(7.7+9.1*t), y, LAND+3.05*t), (s*(7.7+9.1*t), y, LAND+1+3.05*t), .035, FRAME)
            m.wire((s*7.5, -40.9, 1), (s*7.5, -33, LAND+1), .035, FRAME)
            m.wire((s*7.5, -33, LAND+1), (s*7.5, -22, LAND+1), .035, FRAME)
            for y in (-40.9, -37, -33, -29.3, -25.6, -22):
                z = LAND*min(1, (y+40.9)/7.9)
                m.wire((s*7.5, y, z), (s*7.5, y, z+1), .035, FRAME)
        # Empty plinths. The sculptures and lettering are left out.
        m.box(s*14.4, -39.6, 0, 2.3, 1.35, 1.75, CHARCOAL, bottom=False)
        m.box(s*14.4, -39.6, 1.75, 3, 1.95, .22, CONCRETE)
        m.light(s*3.6, -30, 2, 5, "ffcf94")
    m.light(0, -24.8, 2.2, 6.5, "ffd6a0")


def service(m):
    """The walled plant yard on the north slope."""
    ring = [(8.9, 22.9), (18.3, 22.9), (18.3, 32.1), (16.4, 34.6), (10.8, 34.6), (8.9, 32.1)]
    m.prism(ring, 0, TOP-.1, WHITE, cap=DECK)
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        if i:
            w.box(w.length/2, TOP-.1, w.length, .32, 1.7, WHITE, -.16)
    m.box(13.6, 32.8, TOP-.1, 4.4, 2.5, 3.1, WHITE, top=CONCRETE, bottom=False)
    m.box(15.2, 25, TOP-.1, 2.5, 2, 2.7, metal("b3b6b2"), bottom=False)
    m.box(11.3, 27.8, TOP-.1, 2, 3.2, 1.5, metal("a5aaa7"), bottom=False)
    if m.detail:
        m.column(15.2, 25, TOP+2.6, .7, .18, STEEL, 10)
        m.box(15.6, 29.2, TOP-.1, 2.6, 1.8, 1.15, metal("8c9290"), bottom=False)
    m.box(13.7, 34.66, .1, 3.2, .1, 2.8, metal("70777a"), bottom=False)
    m.box(13.7, 37, .02, 3.8, 4.7, .05, CONCRETE, bottom=False)
    for x in (11.5, 15.9):
        m.box(x, 36.9, 0, .35, 4.6, 2.2, WHITE, bottom=False)


def lamps(m):
    spots = [(x, Y-.45) for x in (-25.2, -16.1, -7, 2.1)]
    spots += [(s*(X-.45), y) for y in (-19, -9.9, -.8, 8.3, 17.4) for s in (-1, 1)]
    for x, y in spots:
        m.box(x, y, TOP, .5, .5, .8, CONCRETE, bottom=False)
        m.box(x, y, TOP+.8, .11, .11, 2.6, STEEL, top=False, bottom=False)
        m.box(x, y, TOP+3.4, .42, .42, .42, washed("e9dfc8"))
        m.light(x, y, TOP+3.4, 4.2, "ffdba8")


def build(m):
    berm(m)
    podium(m)
    garden(m)
    roof(m)
    approach(m)
    service(m)
    lamps(m)
