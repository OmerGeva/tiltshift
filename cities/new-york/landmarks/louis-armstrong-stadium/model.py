"""Louis Armstrong Stadium · Flushing Meadows, Queens. Shown with its roof open."""
from math import pi
from architecture import stand
from art import (
    along, ashlar, clear_glass, display, edges, glass, lit, metal, pavers, rectangle, seats, window,
)

# Local +Y follows the length of the court, 24 degrees west of true north.
PLACE = dict(
    name="Louis Armstrong Stadium", at=[-73.845393, 40.7509775], angle=24,
    group="attraction", order=60, view=[0, -2, 11, 17.35, 47, 12], detail=150,
    replace=[[0, 0, 108, 84]], clear=[[0, 0, 113, 91]], anchor=[0, 0, 36],
)

W, D = 55.8, 44.5          # Half of the surveyed footprint.
SOUTH, NORTH = -33.5, 43.9 # Planes of the two louvered walls.
MID = (SOUTH+NORTH)/2      # Center of the court.
DECK, SCREEN, EAVE = 6.5, 11.2, 27.6
OPEN = 24.2                # Half of the roof opening, east to west.

TERRA = [ashlar("b9694e"), ashlar("a95b43"), ashlar("c37a5d")]
BLADE = ["b8623f", "a95536", "c4704b"]
WHITE = metal("dfe3e1")
STEEL = metal("a9b1b2")
DARK = metal("4c5357")
STONE = "777570"
SLAB = "b9b6ac"
MEMBRANE = "eceee9"


def ring(x, y, k):
    """Clockwise seating edge with beveled corners, starting at the south-west."""
    return [(-x, MID-y+k), (-x, MID+y-k), (-x+k, MID+y), (x-k, MID+y),
            (x, MID+y-k), (x, MID-y+k), (x-k, MID-y), (-x+k, MID-y)]


def split(points, counts):
    """Divide the straight stands at their stair aisles."""
    out = []
    for i, (a, b) in enumerate(edges(points)):
        out += [along(a, b, j/counts[i]) for j in range(counts[i])]
    return out+out[:1]


def court(m):
    z = 1.15
    m.box(0, MID, -2.5, 23, 43, 2.5+z, "5f9a55", bottom=False)
    m.cap(rectangle(0, MID, 10.97, 23.77), z+.05, "3a68ac")
    white = "f3f5ef"
    def line(x, y, w, d):
        m.cap(rectangle(x, MID+y, w, d), z+.1, white)
    for s in (-1, 1):
        line(s*5.42, 0, .15, 23.77)
        line(0, s*11.81, 10.7, .15)
        line(s*4.12, 0, .12, 23.4)
        if m.detail:
            line(0, s*6.4, 8.1, .12)
    m.box(0, MID, z+.1, 12.8, .09, .95, "29323b", top=white, bottom=False)
    if m.detail:
        line(0, 3.2, .12, 6.3)
        line(0, -3.2, .12, 6.3)
        m.box(-7.6, MID, z, .75, .75, 2, "28456f")
        for y in (-3, 3):
            m.box(-8.6, MID+y, z, .7, 2.2, .55, "e8ebe5")


def bowl(m):
    blue, upper = "2a4770", "263f66"
    counts = [6, 1, 4, 1, 6, 1, 4, 1]
    front = split(ring(10.9, 21.2, 1.2), counts)
    back = split(ring(34, 35.6, 9), counts)
    stand(m, front, back, 2.3, 9.4, 20, blue, SLAB, base=1, aisle=1.3)
    for a, b in zip(front, front[1:]):
        m.wall(b, a).panel(m.wall(b, a).length/2, 1.15, m.wall(b, a).length, 1.12, "24477c", -.1)
    # The upper tier is deep beside the court and shallow behind each baseline.
    for s in (-1, 1):
        ys = [MID-s*33*(j/3-1) for j in range(7)]
        near = [(s*27.5, y) for y in ys]
        far = [(s*52.6, y) for y in ys]
        tier(m, near, far, 11, 22.6, 24, upper)
        # Sloping steel under the raised deck, visible from the open flank.
        m.quad((s*27.5, MID-33, 9.9), (s*27.5, MID+33, 9.9),
               (s*52.6, MID+33, 21.4), (s*52.6, MID-33, 21.4), "8d918f")
        # Raking steel meets the outer columns under the seats.
        for j in range(7 if m.detail else 0):
            y = MID+(j-3)*10.8
            m.beam((s*28, y, 9.6), (s*52.4, y, 20.8), .42, STEEL, 4)
            m.box(s*38, y, DECK, .7, .7, 7.6, STEEL, top=False, bottom=False)
        m.box(s*52.8, MID, 22.5, .2, 66, 1.1, STEEL)
        y0, y1 = MID+s*30.5, MID+s*34.4
        e = [(s*(-27.5+55*j/4), y0) for j in range(5)]
        f = [(s*(-27.5+55*j/4), y1) for j in range(5)]
        stand(m, e, f, 11, 13, 4, upper, SLAB, base=10, aisle=1.3)
        m.box(0, MID+s*36.4, 12.2, 105, 4, .5, SLAB)
        # Ribbon fascia around the upper tier.
        m.box(s*27.35, MID, 10, .2, 62, .9, display("2f5fa5"))


def tier(m, front, back, z, top, rows, color):
    """Raised seats without a solid rear wall, so both flanks stay open."""
    for i, (a, b, p, q) in enumerate(zip(front, front[1:], back, back[1:])):
        m.quad((*a, z-1), (*b, z-1), (*b, z), (*a, z), SLAB)
        if not m.detail:
            m.quad((*a, z), (*b, z), (*q, top), (*p, top), seats(color))
            continue
        cut = .06
        for c, d, u, v in ((a, along(a, b, cut), p, along(p, q, cut)),
                           (along(b, a, cut), b, along(q, p, cut), q)):
            m.quad((*c, z+.05), (*d, z+.05), (*v, top+.05), (*u, top+.05), SLAB)
        a, b, p, q = along(a, b, cut), along(b, a, cut), along(p, q, cut), along(q, p, cut)
        for j in range(rows):
            h, t = z+(top-z)*j/rows, z+(top-z)*(j+1)/rows
            c, d = along(a, p, j/rows), along(b, q, j/rows)
            u, v = along(a, p, (j+1)/rows), along(b, q, (j+1)/rows)
            m.quad((*c, h), (*d, h), (*d, t), (*c, t), seats(color))
            m.quad((*c, t), (*d, t), (*v, t), (*u, t), seats(color))
    for a, b in ((front[0], back[0]), (front[-1], back[-1])):
        m.quad((*a, z-1), (*b, top-1.2), (*b, top), (*a, z), SLAB)


def louvers(m, y, out):
    """Overlapping clay blades. Steep views from below can see between them."""
    rows, bays = 26, 36
    pitch = (EAVE-SCREEN)/rows
    if m.detail:
        for j in range(rows):
            z = SCREEN+j*pitch
            if j == 7:
                continue
            for i in range(9):
                a, b = -W+i*W*2/9, -W+(i+1)*W*2/9
                tint = BLADE[(i*5+j*7+i*j) % 3]
                top = min(z+pitch*1.42, SCREEN+7*pitch if j < 7 else EAVE)
                m.quad((a, y+out*.3, z), (b, y+out*.3, z), (b, y, top), (a, y, top), tint)
        for i in range(bays+1):
            x = -W+.12+(2*W-.24)*i/bays
            # The first mullion stops at the roof of the corner volume.
            foot = 19.6 if out < 0 and i == 0 else SCREEN
            m.box(x, y+out*.36, foot, .13, .1, EAVE-foot, WHITE, top=False, bottom=False)
    else:
        for a, b, tint in ((SCREEN, SCREEN+7*pitch, BLADE[1]), (SCREEN+8*pitch, EAVE, BLADE[0])):
            m.quad((-W, y+out*.2, a), (W, y+out*.2, a), (W, y+out*.2, b), (-W, y+out*.2, b), tint)
    for z in (SCREEN-.2, SCREEN+7.2*pitch):
        m.box(0, y+out*.2, z, 2*W-.4, .55, .3, WHITE)
    # The main roof beam bridges the opening above both screens.
    m.box(0, y, EAVE, 2*W+.8, 1.7, 1.9, WHITE)
    inner = y-out*1.5
    for i in range(7):
        x = (i-3)*17.9
        m.box(x, inner, 0, .75, .75, EAVE, STEEL, top=False, bottom=False)
        if m.detail and i < 6:
            for s in (-1, 1):
                m.beam((x+8.95+s*8.6, inner, EAVE-.2), (x+8.95, inner, EAVE-2.7), .17, STEEL, 4)
    m.box(0, inner, EAVE-2.9, 2*W-2, .35, .35, STEEL)
    # Amber uplights behind the clay.
    for i in range(8):
        m.light((i-3.5)*13.6, y+out*.8, 16.4, 7.5, "e87b38")


def scoreboard(m, y, face):
    m.box(0, y, 14.8, 15.6, .8, 9.2, "28343d")
    w = m.wall((-7.3, y+face*.42), (7.3, y+face*.42)) if face < 0 else m.wall((7.3, y+face*.42), (-7.3, y+face*.42))
    w.panel(7.3, 15.4, 14.6, 7.9, display("3e76ae"), .08)


def roof(m):
    depth = NORTH-SOUTH
    for s in (-1, 1):
        cx, span = s*(W+OPEN)/2, W-OPEN
        # Fixed canopy, pale above and corrugated steel below.
        m.box(cx, MID, EAVE+.6, span, depth, 1.3, metal("bfc4c3"), top=MEMBRANE)
        edge = s*(OPEN+.4)
        # A 14 ft truss spans the 240 ft canopy, with a lighting catwalk.
        low, high = 25.2, 29.4
        for z in (low, high):
            m.box(edge, MID, z-.25, .5, depth-2, .5, WHITE)
        n = 14
        for j in range(n if m.detail else 0):
            a = MID-36.6+j*73.2/n
            b = a+73.2/n
            z0, z1 = (low, high) if j % 2 else (high, low)
            m.beam((edge, a, z0), (edge, b, z1), .19, WHITE, 4)
        m.box(edge+s*1.7, MID, low-.5, 2.2, depth-4, .25, STEEL)
        for j in range(8):
            y = MID+(j-3.5)*8.8
            if m.detail:
                m.box(edge-s*.4, y, low+.4, .3, 2.7, .75, lit("fff3d2"))
                m.box(cx, y, EAVE-.15, span-2, .4, .75, STEEL, top=False)
            if j % 2:
                m.light(edge-s*.5, y, low+.3, 15, "ffefcf")
        panel(m, s)
        # Open flanks: columns, raking frames and the top rail.
        x = s*(W-.35)
        m.box(x, MID, EAVE-.2, .8, depth, 1.1, WHITE)
        for j in range(8):
            y = SOUTH+.5+j*(depth-1)/7
            foot = 19.6 if s < 0 and y < -D+22 else DECK
            m.box(x, y, foot, .7, .7, EAVE-foot, STEEL, top=False, bottom=False)
            if m.detail and j < 7 and j % 3 == 0:
                m.beam((x, y, EAVE-.3), (x, y+(depth-1)/7, 16.5), .24, STEEL, 4)
        if m.detail:
            m.box(x, MID, EAVE+2.9, .09, depth, .09, WHITE)


def panel(m, s):
    """One fabric-covered moving half, parked over the fixed canopy.
    Arched trusses run north to south, with soft valleys between them."""
    n = 10 if m.detail else 4
    # Offset from the opening, crown height above the rails, end height.
    ribs = ([(0, 4.5, 1.7), (.45, 4.6, 1.75), (4.6, 3.5, 1.2), (8.8, 4.3, 1.6), (13, 3.1, 1.1),
             (17.4, 3.7, 1.35), (21.6, 2.4, .9), (25.8, 1.7, .7)]
            if m.detail else [(0, 4.5, 1.7), (8.8, 4.1, 1.5), (17.4, 3.4, 1.25), (25.8, 1.7, .7)])
    half, base = 38.2, 30
    def point(rib, j):
        u = -1+2*j/n
        x, crown, end = rib
        return (s*(OPEN+.8+x), MID+u*half, base+end+(crown-end)*(1-u*u))
    for a, b in zip(ribs, ribs[1:]):
        for j in range(n):
            m.quad(point(a, j), point(b, j), point(b, j+1), point(a, j+1), MEMBRANE)
        for j in (0, n):
            p, q = point(a, j), point(b, j)
            m.quad((*p[:2], base-.5), (*q[:2], base-.5), q, p, "dfe2de")
    j = ribs[-1]
    x = point(j, 0)[0]
    for i in range(n):
        p, q = point(j, i), point(j, i+1)
        m.quad((x, p[1], base-.5), (x, q[1], base-.5), q, p, "dfe2de")
    # The meeting edge stays unclad, exposing its arched truss.
    x = s*(OPEN+.8)
    m.box(x, MID, base-.3, .45, half*2, .45, WHITE)
    for i in range(n):
        p, q = point(ribs[0], i), point(ribs[0], i+1)
        m.beam(p, q, .24, WHITE, 4)
        if m.detail:
            m.beam((x, p[1], base), p, .13, WHITE, 4)
            low, high = ((x, p[1], base), q) if i < n/2 else ((x, q[1], base), p)
            m.beam(low, high, .13, WHITE, 4)


def podium(m):
    """South terrace, shops and two terracotta corner volumes."""
    front = -D
    # A narrow brick apron meets the public promenade at the gates.
    with m.drape():
        m.cap(rectangle(0, front-3.4, 2*W, 10), .12, pavers("b98a76"))
    # Concourse slabs leave a clear well around the seating bowl.
    m.cap(rectangle(0, 0, 2*W, 2*D), DECK, "c5bfb3", [ring(33.9, 35.5, 9)])
    # Ground-floor envelope on the three quieter sides.
    path = [(W, front+11), (W, D), (-W, D), (-W, front+22)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, -2.8, w.length, 2.8+DECK, STONE, 0)
        w.panel(w.length/2, DECK-.9, w.length, .9, TERRA[1], .12)
        if m.detail:
            for j in range(int(w.length/11)):
                c = 6+j*11
                w.panel(c, 0, 4.2, 3.6, metal("535a5c") if j % 3 else window("d7a969") if j == 3 else glass("40545c"), .1)
            for z in (DECK+.55, DECK+1.1):
                m.beam(w.pt(0, z), w.pt(w.length, z), .045, WHITE, 3)
    # Recessed shopfronts beneath a continuous terracotta band.
    w = m.wall((-38, front+1.3), (40, front+1.3))
    for a, b in ((0, 2.5), (13.5, 64.5), (75.5, 78)):
        w.panel((a+b)/2, -2.8, b-a, 7.5, STONE, 0)
    band = m.wall((-38, front), (40, front))
    band.box(39, 4.6, 78, 1.4, 2.5, TERRA[0], out=-.7)
    band.panel(39, 7.12, 78, .95, clear_glass("a9c4c4"), -.1)
    # Gate openings at both ends, with stairs climbing to the concourse.
    for c in (8, 70):
        # The flight climbs back into the building toward the concourse.
        w.panel(c, -2.8, 11, 7.4, "383431", -8.5)
        for x in (c-5.5, c+5.5):
            m.quad(w.pt(x, -2.8), w.pt(x, -2.8, -8.5), w.pt(x, 4.7, -8.5), w.pt(x, 4.7), STONE)
        n = 11 if m.detail else 3
        for j in range(n):
            w.box(c, -2.8, 10.9, 7.2/n, 2.8+.35+3.9*j/n, "aaa69c", out=-.4-7.2*j/n)
        if m.detail:
            for x in (c-1.8, c+1.8):
                m.beam(w.pt(x, 1.2, -.4), w.pt(x, 5, -7.2), .06, WHITE, 4)
            w.panel(c, 4.1, 7, .22, lit("ffd79a"), -.3)
        m.light(*w.xy(c, 2), 3.6, 8, "ffc27a")
    for j in range(12):
        c = 17.7+j*4.05
        w.panel(c, .35, 3.75, 4.1, window("dcb37a") if j in (1, 2, 6, 9) else glass("40545c"), .1)
        if m.detail:
            w.box(c+2.02, 0, .16, .3, 4.6, DARK, out=.1)
            if j % 3 == 1:
                m.light(*w.xy(c, 1.6), 2.6, 6, "ffc98d")
    corner(m)
    # South-east volume, reached by an outside stair from the terrace.
    clay(m, rectangle(48, front+5.4, 15.6, 10.8), -2.8, 19.6)
    w = m.wall((40.2, front), (W, front))
    w.panel(7.8, 0, 12.5, 4.2, glass("40545c"), .1)
    if m.detail:
        for j in range(12):
            h = (j+1)*.36
            m.box(29.8+j*.83, front+8, DECK, .83, 3.6, h, "b7b2a7", bottom=False)
        for y in (6.1, 9.9):
            m.beam((29.4, front+y, DECK+1), (39.6, front+y, DECK+5.3), .07, WHITE, 4)
        # Four plain umbrellas on the terrace.
        for j in range(4):
            x = -6+j*7
            m.column(x, front+5.2, DECK, .09, 3, DARK, 5, cap=False)
            m.column(x, front+5.2, DECK+2.7, 3.3, 1, "eeece2", 4, 0, cap=False, phase=pi/4)
            m.cap(rectangle(x, front+5.2, 4.66, 4.66), DECK+2.66, "cfcdc4")
    # North egress stair within the small survey projection.
    m.box(-23.8, D+3.2, -2.8, 13.6, 6.4, 2.8+DECK, STONE, bottom=False, top=SLAB)
    if m.detail:
        for x in (-30.2, -17.4):
            m.beam((x, D+.2, DECK+1), (x, D+6.3, DECK+1), .06, WHITE, 4)
        m.beam((-30.2, D+6.3, DECK+1), (-17.4, D+6.3, DECK+1), .06, WHITE, 4)


def clay(m, plan, z, top, cap="aaa9a1"):
    """Terracotta cladding with a few broad, irregular tonal courses."""
    m.prism(plan, z, top, TERRA[1], cap)
    if not m.detail:
        return
    for k, w in enumerate(m.walls(plan)):
        for j in range(13):
            y = .5+j*1.46
            if y < z:
                continue
            if y+.72 > top:
                break
            left = (j*3+k) % 5*w.length/7
            wide = w.length*(.24+(j*2+k) % 3*.09)
            w.panel(left+wide/2, y, wide, .72, TERRA[(j+k) % 2*2], .04)


def corner(m):
    """South-west volume with a two-storey glazed corner cut beneath it."""
    front, inner, back = -D, -45.2, -D+22
    # A solid eastern pier and rear wing carry the upper box.
    clay(m, [(inner, front), (-38, front), (-38, front+11), (inner, front+11)], -2.8, 11.4)
    clay(m, [(-W, front+9), (inner, front+9), (inner, back), (-W, back)], -2.8, 11.4)
    clay(m, [(-W, front), (-38, front), (-38, SOUTH-.6), (inner, SOUTH-.6),
             (inner, back), (-W, back)], 11.4, 19.6)
    m.cap([(-W, front), (inner, front), (inner, front+9), (-W, front+9)], 11.38, "76503f")
    recess = [(-W+1.1, front+9), (-W+1.1, front+1.1), (inner, front+1.1)]
    m.box(-W+.8, front+.8, -2.8, .7, .7, 14.1, DARK, bottom=False)
    for k, (a, b) in enumerate(zip(recess, recess[1:])):
        w = m.wall(a, b)
        count = 4
        for f, (z, h) in enumerate(((-.5, 5.2), (6.9, 4.4))):
            for j in range(count):
                paint = window("d9ae72") if (j+f*2+k) % 4 == 0 else glass("435963")
                w.panel(w.length*(j+.5)/count, z, w.length/count-.14, h, paint)
    m.cap(rectangle((-W+inner)/2, front+4.5, inner+W, 9), 6.55, SLAB)
    # Blank screens: one ribbon at the balcony and one large south display.
    for a, b in (((-W, front+9), (-W, front)), ((-W, front), (inner, front))):
        w = m.wall(a, b)
        w.panel(w.length/2, 4.9, w.length, 1.6, display("3a74b4"), .1)
        w.panel(w.length/2, 6.7, w.length, .9, clear_glass("a9c4c4"), .05)
    w = m.wall((-W, front), (-38, front))
    w.box(6.6, 12.1, 9.2, .3, 5.6, "29343b", out=.12)
    w.panel(6.6, 12.35, 8.7, 5.1, display("4480b8"), .33)


def build(m):
    court(m)
    bowl(m)
    podium(m)
    louvers(m, SOUTH, -1)
    louvers(m, NORTH, 1)
    scoreboard(m, SOUTH+2.6, 1)
    scoreboard(m, NORTH-2.6, -1)
    roof(m)
