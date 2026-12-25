"""Kia Center, Orlando. An original model in the survey's own frame.

Local x and y are metres east and north of the pack origin, which falls under
the arena roof. Heights are written above the 33.0 m plaza datum and shifted
once at the end, because grade at the origin is 0.7 m lower than the plaza.
Outlines and tops come from USGS lidar. Bay rhythm and openings are estimates.
"""
from math import cos, sin, pi, hypot, radians, atan2
from art import (glass, metal, window, floodlit, along, edges, rectangle)

PLACE = dict(name="Kia Center", at=[-81.384, 28.539], angle=0, group="stadium",
             view=[30, 48, 17, 17.62, 64, 199], detail=90, replace=[],
             anchor=[12, 26, 47])

DATUM = .7
ROOF = 35.0
PANEL = metal("c9ced1")
JOINT = metal("a9b1b6")
LOUVER = metal("aab2b7")
SLAT = metal("7f8a91")
PRECAST = "d5cbbb"
PRECAST_JOINT = "bdb09d"
MEMBRANE = "e4e3dd"
DECK = "cfd0cc"
FRAME = metal("d3dadd")
MULLION = metal("9fb1b8")
GLASS = glass("3d6a80")
DARK = glass("263d4b")
TEAL = glass("5f9fa8")
RAILGLASS = glass("86aeb4")
LIT = window("6f8f98")
SCREEN = glass("1d2c44")
STEEL = metal("98a3a9")

# Main roof outline, counterclockwise from the southwest. The second value of
# each edge is its parapet height: 38.2 marks the precast stair towers.
OUTLINE = [((-46.3, -53.6), 35.9), ((70.2, -53.6), 35.9), ((70.2, -27), 35.9),
           ((76.9, -27), 35.9), ((76.9, 101.6), 35.9), ((38.8, 109.8), 35.9),
           ((-16.9, 109.8), 35.9), ((-48.7, 102), 35.9), ((-48.7, 76.2), 38.2),
           ((-61.3, 76.2), 38.2), ((-61.3, 57.5), 38.2), ((-54.6, 57.5), 35.9),
           ((-54.6, -20.6), 38.2), ((-58.1, -20.6), 38.2), ((-58.1, -49.4), 38.2),
           ((-46.3, -49.4), 35.9)]

# Rim of the domed roof: distance from (10.8, 26) every ten degrees.
RIM = [61.3, 62.2, 64.6, 68.2, 71.3, 72.5, 72.9, 74.1, 74.8, 74.8, 74.6, 73.7,
       73.2, 72.3, 70.8, 67.8, 63.7, 61.2, 60.2, 61.1, 63.6, 66.2, 69, 71.5,
       73, 74.3, 74.9, 75.2, 75.1, 74.4, 73.3, 72, 70, 67.3, 64.8, 62.4]

# The corner pavilion. A notch in its nose holds the mast and the mesh fin.
WING = [(76.9, 84.7), (80, 90), (85.8, 100), (89.4, 106.7), (90.7, 110.3),
        (89.9, 113.2), (85.1, 108.5), (82.9, 110.5), (87.3, 115.6),
        (85.8, 116.5), (82.5, 116.3), (80, 113.6), (73.3, 108), (68, 103.6),
        (76.9, 101.5)]
PODIUM = [(77, 84), (80.6, 90), (86.4, 99.8), (90, 106.4), (91.3, 110.3),
          (90.8, 113.9), (88.9, 116.4), (85.8, 117.1), (82.2, 116.8),
          (79.4, 114.2), (72.4, 108), (72.4, 101), (77, 101)]
FIN = (84.3, 109.8), (88.2, 114.7)


def chance(*key):
    """A fixed value from 0 to 1, shared by both detail levels."""
    n = 17
    for k in key:
        n = (n*1103 + int(k)*7919 + 12345) % 1000003
    return (n*48271 % 1000003)/1000003


def glazing(m, w, z, top, bays, rows, seed, margin=0, lights=.16, teal=.1):
    """Mullions on a dark pane, with the same occupied bays at each scale."""
    step, h = (w.length-2*margin)/bays, (top-z)/rows
    for i in range(bays):
        for j in range(rows):
            r = chance(seed, i, j)
            if r < lights:
                w.panel(margin+(i+.5)*step, z+(j+.09)*h, step*.93, h*.82, LIT, .05)
            elif m.detail and r > 1-teal:
                w.panel(margin+(i+.5)*step, z+(j+.09)*h, step*.93, h*.82, TEAL, .05)
    if m.detail:
        for i in range(bays+1):
            w.panel(margin+i*step, z, .17, top-z, MULLION, .11)
        for j in range(1, rows):
            w.panel(w.length/2, z+j*h-.06, w.length-2*margin, .13, MULLION, .09)


def slots(m, w, items, seed):
    """Long dark windows, each with a slim teal light above it."""
    for k, (s, z, width, tall) in enumerate(items):
        lit = chance(seed, k) < .24
        w.panel(s, z, width, tall, LIT if lit else DARK, .09)
        if width > 2.4:
            w.panel(s-width*.16, z+tall+1.15, width*.86, .5, TEAL, .09)


def cladding(m, w, base=8.6, louver=True, joints=True):
    """Precast plinth, metal panels and the louvered screen at the top."""
    c, n = w.length/2, w.length
    w.panel(c, -3, n, base+3, PRECAST, .04)
    if louver:
        w.panel(c, 30.1, n, 5.1, LOUVER, .05)
    if not m.detail:
        if louver:
            for z in (31.2, 33.2):
                w.panel(c, z, n, .55, SLAT, .1)
        return
    if louver:
        for j in range(6):
            w.panel(c, 30.45+j*.8, n, .26, SLAT, .1)
    if joints:
        for j in range(1, 8):
            w.panel(c, base+j*(30.1-base)/8, n, .09, JOINT, .06)
        k = max(1, round(n/6.4))
        for j in range(1, k):
            w.panel(j*n/k, base, .09, 30.1-base, JOINT, .06)
    w.panel(c, base-.1, n, .24, PRECAST_JOINT, .1)


def precast(m, w, z=-3, top=38.2):
    if m.detail:
        for j in range(1, 11):
            w.panel(w.length/2, j*3.45, w.length, .1, PRECAST_JOINT, .04)
        k = max(1, round(w.length/4.2))
        for j in range(1, k):
            w.panel(j*w.length/k, .1, .1, top-.1, PRECAST_JOINT, .04)


def shell(m):
    points = [p for p, _ in OUTLINE]
    count = len(points)

    def convex(i):
        a, b, c = points[i-1], points[i], points[(i+1) % count]
        return (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]) > 0

    for i, (p, top) in enumerate(OUTLINE):
        w = m.wall(p, points[(i+1) % count])
        tall = top > 37
        tint = PRECAST if tall else PANEL
        w.panel(w.length/2, -3, w.length, ROOF+3, tint, 0)
        thick = 1.3 if tall else .7
        end = w.length-(thick if convex((i+1) % count) else 0)
        w.box(end/2, ROOF, end, thick, top-ROOF, tint if tall else LOUVER, -thick/2)
        if tall:
            precast(m, w)
        else:
            cladding(m, w, base=9.6 if i in (4, 5, 6) else 8.6, louver=w.length > 7,
                     joints=w.length > 7)
    m.cap(points, ROOF, DECK)
    # Precast stair tower that rises beside the southeast setback.
    m.box(68.25, -32.5, -3, 6.5, 17, 41.2, PRECAST, bottom=False)
    for w in m.walls(rectangle(68.25, -32.5, 6.5, 17)):
        precast(m, w)


def dome(m):
    rim = [(r*cos(radians(10*i)), r*sin(radians(10*i))) for i, r in enumerate(RIM)]

    def ring(k):
        return [(10.8+x*k, 26+y*k) for x, y in rim]

    # Clerestory step, a shallow gutter, then the measured crown profile.
    m.prism(ring(1), ROOF, 38.5, "d9dad6", cap=False)
    levels = [(1, 38.5), (.985, 38.3), (.87, 39.25), (.75, 40.1), (.5, 41.95),
              (.25, 42.9), (.1, 43.2)]
    for (k, z), (q, top) in zip(levels, levels[1:]):
        m.sides(ring(k), z, ring(q), top, MEMBRANE)
    m.cap(ring(.1), 43.2, MEMBRANE)
    if m.detail:
        # Standing battens follow the slope without catching strong shadows.
        for i in range(0, 36, 2):
            for (k, z), (q, top) in zip(levels[1:-1], levels[2:]):
                a, b = ring(k)[i], ring(q)[i]
                m.wire((*a, z+.07), (*b, top+.07), .07, "c5c7c3")


def rooftop(m):
    # Largest enclosure and its short antenna, southeast of the dome.
    angle = atan2(-9.4, 6)
    m.box(48.2, -40, ROOF, 11.2, 5.6, 6.4, metal("aeb6ba"), angle)
    m.box(50, -37.4, 41.4, .22, .22, 2.24, STEEL)
    if m.detail:
        for w in m.walls(rectangle(48.2, -40, 11.2, 5.6, angle)):
            for j in range(6):
                w.panel(w.length/2, 37.4+j*.65, w.length, .2, SLAT, .06)
    units = [(-37.5, 98.5), (62.8, 98.3), (-39.3, 89.5), (61.3, 89.3), (68.2, 81),
             (-52.5, 69), (-49.6, 72.4), (73, 60.5), (-43, -28.5), (-41.5, -42),
             (-49.5, -44), (-35.5, -47.5), (-21.5, -48), (39, -47.5), (62.5, -33),
             (63.4, -45.5), (71, 70.6)]
    for i, (x, y) in enumerate(units):
        h = 1+.5*chance(3, i)
        m.box(x, y, ROOF, 2.7, 2.1, h, "b9bfc1", bottom=False)
        if m.detail:
            m.column(x, y, ROOF+h, .72, .16, "68747a", 8)


def facades(m):
    pts = [p for p, _ in OUTLINE]
    wall = lambda i: m.wall(pts[i], pts[(i+1) % len(pts)])
    # East, above the freeway. Openings grow longer toward the entry corner.
    east = wall(3)
    items = []
    for row, z in enumerate((11.4, 17.4, 23.4)):
        s, k = 32.5+row*1.7, 0
        while s < 119:
            width = 1.7+(s-30)*.073*(.55+.9*chance(5, row, k))
            if s+width < 123 and chance(6, row, k) > .13:
                items.append((s+width/2, z+(1.35 if k % 2 else 0), width, 1.15))
            s += width+3.3+2.6*chance(7, row, k)
            k += 1
    slots(m, east, items, 8)
    # The large outdoor display is a dark, blank surface.
    east.box(14.6, 9.5, 12.9, .7, 18.9, STEEL, .35)
    east.panel(14.6, 9.85, 12.2, 18.2, SCREEN, .75)
    for s in (39, 47, 82, 90, 98, 106):
        east.panel(s, .1, 5.6, 4.4, DARK, .12)
        if m.detail:
            for j in range(1, 4):
                east.panel(s-2.8+j*1.4, .1, .12, 4.4, MULLION, .16)
    # North wall behind the terrace, and its smaller western counterpart.
    slots(m, wall(4), [(10, 18.4, 9, 1.5), (18.6, 21.9, 3.6, .8),
                       (8.5, 14.4, 5.8, 1.3)], 11)
    slots(m, wall(6), [(8.5, 23.4, 9.2, 1.4), (11.5, 17.6, 6.4, 1.4),
                       (22.5, 20.4, 3.2, 1.1)], 12)
    # Scattered square windows by the northwest forecourt.
    slots(m, wall(7), [(4, 24, 1.8, 1.4), (13, 22.2, 1.8, 1.4), (21.4, 21, 1.8, 1.4),
                       (3, 19.5, 1.8, 1.4), (11.8, 18, 1.8, 1.4), (19, 16.7, 1.8, 1.4),
                       (7, 12.5, 1.8, 1.4), (15.6, 11.5, 1.8, 1.4)], 13)
    slots(m, wall(11), [(9, 24.3, 1.8, 1.4), (20, 20.6, 1.8, 1.4), (31, 25.1, 1.8, 1.4),
                        (43, 21.3, 5.2, 1.3), (57, 24.2, 1.8, 1.4), (68, 20.1, 1.8, 1.4)], 14)
    slots(m, wall(0), [(24, 23.2, 5.4, 1.3), (47, 17.8, 1.8, 1.4), (61, 23.2, 1.8, 1.4),
                       (83, 18.4, 5.4, 1.3), (99, 23.2, 1.8, 1.4)], 15)
    west = wall(7)
    west.panel(13, .1, 19, 5.2, DARK, .12)
    west.box(13, 5.5, 20.5, 2.2, .4, STEEL, 1.1)
    if m.detail:
        for j in range(9):
            west.panel(4.2+j*2.2, .1, .14, 5.2, MULLION, .18)


def lobby(m):
    """The projecting glass hall above the Church Street doors."""
    ring = [(-23.6, 104), (47, 104), (47, 116.7), (-23.6, 116.7)]
    m.prism(ring, -3, 27.3, GLASS, "c4c9c8")
    e, n, w = m.wall(ring[1], ring[2]), m.wall(ring[2], ring[3]), m.wall(ring[3], ring[0])
    # Doors, tall concourse bays, then the wide panes of the upper wall.
    glazing(m, n, 12.4, 26.6, 13, 9, 21)
    glazing(m, n, 5.2, 11.7, 26, 2, 22, lights=.24, teal=0)
    glazing(m, w, .1, 26.6, 4, 15, 23, lights=.1)
    glazing(m, e, 9.6, 26.6, 4, 10, 24, lights=.1)
    for z, h in ((11.7, .62), (26.6, .72)):
        n.box(n.length/2, z, n.length+.3, .7, h, FRAME, .3)
    for side in (e, w):
        side.panel(side.length/2, 26.6, side.length, .72, FRAME, .12)
        side.panel(side.length-.22 if side is e else .22, .1, .44, 26.5, FRAME, .13)
    # Entry canopy: slim columns, a louvered soffit and pairs of doors.
    n.box(n.length/2, 4.65, n.length-4, 3.5, .42, FRAME, 1.75)
    for j in range(11):
        s = 5+j*(n.length-10)/10
        x, y = n.xy(s, 3.05)
        m.box(x, y, -1, .28, .28, 5.65, STEEL)
        if j < 10:
            c = s+(n.length-10)/20
            n.panel(c, .05, 4.9, 2.7, LIT if chance(26, j) < .4 else DARK, .1)
            n.box(s, .05, 1.0, .3, 4.6, PRECAST, .16)
            if m.detail:
                for k in range(5):
                    n.panel(c-2.45+k*1.225, .05, .1, 4.5, FRAME, .15)
                n.panel(c, 2.75, 4.9, .12, FRAME, .16)
    for s in (12, 35, 58):
        m.light(*n.xy(s, 2.2), 3.9, 9, "ffd49b")


def terrace(m):
    """Covered ticket forecourt with an open deck and two slatted pavilions."""
    deck = [(47, 106), (72.6, 102.4), (72.6, 108.2), (80.4, 115.4), (47, 115.4)]
    m.prism(deck, 9.6, 12, metal("8ba7ae"), "b3a48f", bottom=True)
    front = m.wall((80.4, 115.4), (47, 115.4))
    front.box(front.length/2, 12, front.length, .16, 2.1, RAILGLASS, -.08)
    front.panel(front.length/2, 9.6, front.length, .3, FRAME, .06)
    front.panel(front.length/2, 11.75, front.length, .2, FRAME, .06)
    if m.detail:
        for j in range(1, 17):
            front.panel(j*front.length/17, 9.7, .12, 4.4, MULLION, .08)
    for x in (51.5, 59.5, 67.5, 75.5):
        m.column(x, 113.6, -1, .55, 10.6, STEEL, 10 if m.detail else 6, cap=False)
    for x, y in ((56, 110.7), (66.8, 110.3)):
        for a in range(4):
            t = pi*a/2
            m.box(x+2.7*cos(t), y+2.7*sin(t), 12, .24, .24, 3.6, "6d4b3d", bottom=False)
        m.box(x, y, 15.6, 5, 5, .22, "7b4d3f", pi/4)
        if m.detail:
            for j in range(-3, 4):
                m.box(x+j*.5, y+j*.5, 15.82, .15, 5, .2, "96604c", pi/4)
    # Ticket windows in the sheltered precast wall.
    back = m.wall((76.9, 101.6), (47, 108.03))
    for j in range(9):
        back.panel(7+j*2.45, 1, 1.5, 1.9, LIT if chance(31, j) < .5 else DARK, .16)
    m.light(58, 111, 8.9, 10, "ffd9a6")
    m.light(69, 110, 8.9, 10, "ffd9a6")


def pavilion(m):
    """Rounded shop base, a raised glass prow, mesh fin and tapering mast."""
    m.prism(PODIUM, -3, 12.4, GLASS, "a9afad")
    nose = range(3, 10)
    for i, (a, b) in enumerate(edges(PODIUM)):
        if i in (10, 11, 12):
            continue
        w = m.wall(a, b)
        # Translucent deck guard, and a blank curved display below it.
        w.box(w.length/2, 12.4, w.length, .14, 1.7, RAILGLASS, -.07)
        w.panel(w.length/2, 12.2, w.length, .24, FRAME, .07)
        if i in nose:
            p, q = w.pt(0, 7.9, .32), w.pt(w.length, 7.9, .32)
            m.quad(p, q, (*q[:2], 11.4), (*p[:2], 11.4), SCREEN)
            m.quad((*p[:2], 11.4), (*q[:2], 11.4), w.pt(w.length, 11.4), w.pt(0, 11.4), FRAME)
            m.quad(w.pt(0, 7.9), w.pt(w.length, 7.9), q, p, FRAME)
        bays = max(1, round(w.length/2.1))
        glazing(m, w, .2, 7.7, bays, 3, 40+i, lights=.22, teal=0)
    door = m.wall(PODIUM[7], PODIUM[8])
    door.panel(door.length/2, .05, 3.1, 3.1, LIT, .16)
    door.box(door.length/2, 3.2, 3.7, 1, .3, FRAME, .5)
    m.light(84, 118, 4, 7, "ffd49b")

    # Prow. Its open lower deck is dark; the upper lounge is glazed.
    floor, middle, roof, guard = 17.3, 21.6, 28, 30.2
    m.prism(WING, floor, middle, "4b575d", cap=False, bottom=True)
    m.prism(WING, middle, roof, GLASS, "aeb3b1")
    for i, (a, b) in enumerate(edges(WING)):
        if i in (13, 14):
            continue
        w = m.wall(a, b)
        w.box(w.length/2, roof, w.length, .14, guard-roof, RAILGLASS, -.07)
        for z, h in ((floor-.1, .4), (middle-.2, 1), (roof-.65, .75)):
            w.panel(w.length/2, z, w.length, h, TEAL if h > .5 else FRAME, .07)
        if i in (5, 6, 7):
            continue
        bays = max(1, round(w.length/1.65))
        glazing(m, w, middle+.8, roof-.65, bays, 1, 60+i, lights=.23, teal=0)
        if m.detail:
            for j in range(bays+1):
                w.panel(min(w.length-.05, max(.05, j*w.length/bays)), floor, .13,
                        guard-floor, MULLION, .13)
            w.panel(w.length/2, guard-.14, w.length, .14, FRAME, .09)
    for x, y in ((87.6, 107.2), (84.3, 101), (80.5, 94.3), (83.2, 114.6), (77.5, 110), (79.8, 104)):
        m.column(x, y, 12.4, .55, floor-12.4, STEEL, 10 if m.detail else 6, cap=False)
    # Half-round penthouse behind the notch.
    pod = [(84+3.8*cos(t), 109.5+3.8*sin(t)) for t in
           (radians(137+22.25*i) for i in range(9))]
    m.prism(pod, roof, 31.2, glass("8fa9ac"), "b9bfbd")

    # Mesh fin, a narrow lens whose curved top climbs toward the mast.
    (x, y), (u, v) = FIN
    length = hypot(u-x, v-y)
    dx, dy = (u-x)/length, (v-y)/length
    steps = 8
    mesh = floodlit("8d7a42")
    across = lambda t: 1.25*sin(pi*(.12+.88*(1-t)))**.7 if t < 1 else .12
    crest = lambda t: 37+3.9*t**.85
    sides = [[(x+dx*length*t+s*dy*across(t), y+dy*length*t-s*dx*across(t), crest(t))
              for t in (i/steps for i in range(steps+1))] for s in (1, -1)]
    right, left = sides
    for i in range(steps):
        a, b, c, d = right[i], right[i+1], left[i], left[i+1]
        m.quad((*a[:2], 12.4), (*b[:2], 12.4), b, a, mesh)
        m.quad((*d[:2], 12.4), (*c[:2], 12.4), c, d, mesh)
        m.quad(a, b, d, c, metal("aeb0a8"))
    m.quad((*left[0][:2], 12.4), (*right[0][:2], 12.4), right[0], left[0], mesh)
    if m.detail:
        for side in sides:
            for i in range(steps):
                m.beam(side[i], side[i+1], .1, STEEL, 4)
            for z in range(16, 37, 4):
                m.rail([(*p[:2], z) for p in side], .08, STEEL, 4)
            for z in range(16, 36, 4):
                m.wire((*side[1][:2], z), (*side[-2][:2], z+4), .06, STEEL)
    # Blade mast. Its surveyed tip is the highest point of the building.
    turn = atan2(dy, dx)
    m.prism(rectangle(88.35, 115.05, .55, 1.5, turn), 12.4, 54.73, metal("75828a"),
            roof=rectangle(88.4, 115.3, .16, .3, turn))
    if m.detail:
        for z in range(18, 40, 5):
            m.beam((*FIN[1], z), (88.35, 115.05, z), .12, STEEL, 4)
    m.light(86, 112, 13.4, 9, "ffcf86")


def service(m):
    """Low western halls, southern loading canopy and the garage footbridge."""
    ring = [(-80, -4.4), (-54.6, -4.4), (-54.6, 62.5), (-80, 62.5)]
    m.prism(ring, -3, 12.9, PRECAST, "d3d3cd")
    for i, w in enumerate(m.walls(ring)):
        if i == 1:
            continue
        w.box(w.length/2, 12.9, w.length, .5, .75, PRECAST, -.25)
        bays = round(w.length/7.4)
        for j in range(bays):
            s = (j+.5)*w.length/bays
            w.panel(s, 5.6, 4.6, 2.2, LIT if chance(70+i, j) < .2 else DARK, .06)
            if m.detail:
                w.panel(s, 6.65, 4.6, .1, MULLION, .1)
                w.panel((j+1)*w.length/bays-.06, .1, .12, 12.6, PRECAST_JOINT, .04)
    ring = [(-78.7, -52.2), (-58.1, -52.2), (-58.1, -4.4), (-78.7, -4.4)]
    m.prism(ring, -3, 7, PRECAST, "c9cac5")
    for i, w in enumerate(m.walls(ring)):
        if i in (1, 2):
            continue
        w.box(w.length/2, 7, w.length, .4, 1, PRECAST, -.2)
        for j in range(round(w.length/6)):
            w.panel(3+j*6, .2, 3.9, 4, SLAT, .06)
    m.box(-56.6, -12.5, 7, 4, 16.2, 6, PANEL)
    # Dock canopy and its enclosed eastern end.
    m.box(8, -55.45, 6.4, 94, 3.9, .85, STEEL)
    m.box(51, -57.3, -3, 8, 7.4, 10.7, PRECAST, bottom=False)
    south = m.wall((-46.3, -53.6), (70.2, -53.6))
    for j in range(12):
        south.panel(13+j*6.6, -.6, 4.5, 5.2, SLAT if j % 4 else DARK, .1)
    for x in range(-34, 46, 13):
        m.box(x, -56.9, -2, .35, .35, 8.4, STEEL)
    # Enclosed bridge, ending at the face of the separate parking garage.
    m.box(-42.3, -74, 12.2, 6.6, 40.8, 4.1, PANEL, top=MEMBRANE)
    for x, side in ((-45.6, -1), (-39, 1)):
        ends = ((x, -94.4), (x, -53.6)) if side > 0 else ((x, -53.6), (x, -94.4))
        w = m.wall(*ends)
        w.panel(w.length/2, 13.4, w.length-1, 1.8, DARK, .05)
        if m.detail:
            for j in range(1, 14):
                w.panel(j*w.length/14, 13.4, .12, 1.8, FRAME, .09)


def paving(m):
    """Forecourt between the entry doors and the Church Street curb."""
    walk, band = "c9c5bb", "a7a8a5"
    with m.drape():
        m.cap([(-50, 101.7), (-16.9, 109.8), (-23.6, 109.8), (-23.6, 116.7), (47, 116.7),
               (47, 108), (77, 101.6), (77, 84), (92.5, 104), (92.5, 119.5), (-62, 119.5),
               (-62, 101.7)], .2, walk)
        if m.detail:
            for i in range(13):
                m.box(-18+i*6.6, 118.1, .2, 2.1, 2.5, .06, band, bottom=False)


def planting(m):
    """Frontage palms and young trees at crowns found in the same survey."""
    palms = [(-33.8, 120.1, 11.3), (-25.9, 122.6, 10), (-18.4, 122.5, 10.3), (-9.9, 122.2, 10.6),
             (-1.5, 121.8, 10.5), (22.3, 122.4, 11.2), (30, 122.7, 11.2), (37.7, 122.7, 11.2),
             (45.9, 122.7, 11.4), (55, 122, 10.8), (97.1, 112.5, 11.1), (97.2, 106, 10.7),
             (95.7, 101, 10), (93.5, 95.6, 11.1), (90.1, 90.5, 11), (87.6, 86.4, 10.6),
             (85.3, 82.2, 10.8), (81.3, 77.5, 11)]
    trees = [(-61.8, 88.1, 10.4), (-63.8, 93.3, 10), (-60.7, 96.4, 9.8), (-62.2, 100.5, 8.9),
             (-57.4, 98.5, 7.5), (-56.8, 82.9, 8.2), (-54.3, 101.5, 8.1)]
    with m.drape():
        for x, y, h in palms:
            m.tree(x, y, 0, h, "date palm")
        for x, y, h in trees:
            m.tree(x, y, 0, h, "oak")


def build(m):
    shell(m)
    dome(m)
    rooftop(m)
    facades(m)
    lobby(m)
    terrace(m)
    pavilion(m)
    service(m)
    # Move everything drawn so far from the plaza datum to grade at the origin.
    up = lambda p: (p[0], p[1], p[2]+DATUM)
    m.faces = [(up(a), up(b), up(c), tint) for a, b, c, tint in m.faces]
    m.wires = [(up(a), up(b), r, tint) for a, b, r, tint in m.wires]
    m.lights = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.lights]
    paving(m)
    planting(m)
