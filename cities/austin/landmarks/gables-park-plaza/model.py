"""Gables Park Plaza · Austin, Texas."""
from math import atan2, cos, hypot, pi, sin
from art import ashlar, brick, circle, curved_glass, glass, metal, pavers, water, window

PLACE = {'name': 'Gables Park Plaza',
 'at': [-97.7547983, 30.268118],
 'angle': 0,
 'group': 'building',
 'view': [-3, -14, 12, 17.75, 52, 58],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-24, -50, 33]}

# Local metres from the municipal outline. Roof levels are lidar medians.
NORTH, WEST, SOUTH = (-25.1, 59.3), (-59, -37.1), (-26.3, -58.9)
START, EAST = (-18.4, -58.7), (73.2, -2.7)
GROUND, SECOND, POOL, ROOF, RIM = -1.2, 5.4, 22.93, 26.7, 27.45
TOWER, TOP, PARK = 28.7, 30.4, 19.76
RISE = (ROOF-SECOND)/6
INSET = 1.5
COURT = [(-31, -18), (-28.3, -13), (-22.9, 7), (-18.7, 9), (-5, -2), (12.5, -11.5),
         (12.3, -15.7), (5, -18), (-17, -32)]
INNER = [(56.5, 12.5), (51, 8.3), (55, .8), (36.7, -10), (33.3, -8.3), (26, -11.7),
         (16.7, -1.7), (5, 6.7), (-8.3, 15), (-19, 19), (-18.5, 27.5), (-21.7, 28.3),
         (-16, 48), (-9, 50), (-9, 56.6)]

STONE = ashlar("d2bd97")
BRICK = brick("a4583f")
STUCCO = "c9c0b0"
SLAB = "ddd5c5"
DARK = metal("3b3a3d")
RAIL = metal("4d5052")
PANE = glass("486170")
ROOM = window("e5bd84")
WHITE = "d2d0ca"


def occupied(face, bay, floor):
    """A sparse, repeatable set of rooms, identical at both scales."""
    n = (face*73+bay*179+floor*283+17)*2654435761 & 0xffffffff
    return (n ^ n >> 15) % 100 < 19


def panes(m, w, s, wide, face, bay, z=SECOND, floors=6, rise=RISE, out=.05, tall=1.95):
    """One vertical stack of windows. Distant dark panes merge."""
    if not m.detail:
        w.panel(s, z+.75, wide, rise*floors-1.35, PANE, out)
    for k in range(floors):
        on = occupied(face, bay, k)
        if m.detail:
            w.panel(s, z+k*rise+.75, wide, tall, ROOM if on else PANE, out)
        elif on:
            w.panel(s, z+k*rise+.75, wide, tall, ROOM, out+.06)


def block(w, s, z, top, wide, paint, over=0, cap=None):
    """A bay which starts at the recessed wall and meets the survey line."""
    deep = INSET+over+.12
    w.box(s, z, wide, deep, top-z, paint, over-deep/2, cap)


def tower(m, w, s, wide, face, bay, top=TOWER):
    block(w, s, GROUND, top, wide, STONE, .3)
    w.panel(s, .3, wide*.56, 4.35, PANE, .35)
    w.panel(s-wide*.08, SECOND+.3, wide*.5, ROOF-SECOND-.55, SLAB, .35)
    panes(m, w, s-wide*.08, wide*.4, face, bay, out=.41)
    if m.detail:
        for k in range(6):
            w.panel(s+wide*.34, SECOND+k*RISE+1.35, .62, .8, PANE, .36)


def brick_bay(m, w, s, wide, face, bay):
    block(w, s, SECOND, POOL, wide, BRICK)
    block(w, s, POOL, RIM, wide-.3, STUCCO)
    block(w, s, RIM, RIM+.35, wide+.5, DARK, .5)
    w.panel(s, SECOND+.45, wide*.6, POOL-SECOND-.8, STUCCO, .05)
    for k, side in enumerate((-1, 1)):
        panes(m, w, s+side*wide*.17, wide*.205, face, bay*2+k, out=.11)


def dark_bay(m, w, s, wide, face, bay):
    block(w, s, SECOND, TOWER, wide, DARK, .15)
    panes(m, w, s, wide*.4, face, bay*2, out=.21)


def balconies(m, w, s, wide, face, bay, floors=6):
    """Shadowed porches between bays with projecting concrete floors."""
    panes(m, w, s, wide*.68, face, bay*2+1, floors=floors, out=.06-INSET, tall=2.3)
    for k in range(floors+1):
        z = SECOND+k*RISE
        if not m.detail and k % 2:
            continue
        w.box(s, z-.13, wide, INSET+.5, .26, SLAB, .25-INSET/2)
        if m.detail and k < floors:
            for dz in (.35, .68, 1.02):
                w.panel(s, z+dz, wide, .07, RAIL, .43)


def run(m, w, plan, face, first=0):
    """Fit a sequence of bay widths between the two ends of one frontage."""
    total = sum(width for _, width in plan)
    s = first
    for i, (kind, width) in enumerate(plan):
        width *= (w.length-first)/total
        c = s+width/2
        if kind == "tower":
            tower(m, w, c, width, face, i)
        elif kind == "brick":
            brick_bay(m, w, c, width, face, i)
        elif kind == "dark":
            dark_bay(m, w, c, width, face, i)
        else:
            balconies(m, w, c, width, face, i)
        if kind != "tower":
            # Retail glazing stays in separate bays, with only a few lit.
            w.panel(c, .2, width-.9, 4.15, ROOM if (i*5+face) % 7 == 0 else PANE, .06)
            if m.detail:
                w.panel(c, 3.05, width-.9, .13, RAIL, .1)
                w.panel(c, .2, .14, 4.15, RAIL, .1)
                if kind == "brick":
                    w.box(c, 3.3, width*.7, 1.3, .16, DARK, .68)
                    m.light(*w.xy(c, 1.2), 3, 5, "ffc27d")
        s += width


def parapet(m, points, z, top, paint=WHITE, thick=.35):
    for a, b in zip(points, points[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, thick, top-z, paint, -thick/2)


def inner_faces(m, points, z, floors, face, base=None):
    """Plain stucco elevations around the court and parking deck."""
    for i, (a, b) in enumerate(zip(points, points[1:])):
        w = m.wall(a, b)
        if base and w.length > 1:
            w.panel(w.length/2, z, w.length, base, STONE, .03)
        if w.length < 6.5:
            continue
        n = round(w.length/5.2)
        for j in range(n):
            panes(m, w, w.length*(j+.5)/n, 2.1, face+i, j, z, floors, RISE, .08)


def mechanical_row(m, a, b, count):
    """Rows of condensers which are clear in the overhead photograph."""
    angle = atan2(b[1]-a[1], b[0]-a[0])
    for i in range(count):
        t = (i+.5)/count
        x, y = a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])
        if m.detail:
            for d in (-.95, .95):
                m.box(x-d*sin(angle), y+d*cos(angle), ROOF, 2.9, 1.15, 1.05,
                      metal("a7aaa8"), angle, bottom=False)
        elif not i % 2:
            m.box(x, y, ROOF, 4.2, 2.6, 1.05, metal("a7aaa8"), angle, bottom=False)


def garage(m):
    outer = [(53, 18), (51.6, 16.4), (44, 23.3), (24.5, 38.4), (5.1, 50.1), (-9, 56.6)]
    ring = INNER[::-1]+outer[:-1]
    concrete = "b9b4a9"
    for a, b in zip([INNER[0]]+outer, outer):
        w = m.wall(a, b)
        z = 20.85
        w.panel(w.length/2, GROUND, w.length, z-GROUND, concrete, 0)
        m.wall(b, a).panel(w.length/2, 16, w.length, z-16, concrete, -.28)
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, z, -.28), w.pt(0, z, -.28), WHITE)
        if w.length > 6:
            n = max(1, round(w.length/7.5)) if m.detail else 1
            for j in range(n):
                for k in range(4):
                    w.panel(w.length*(j+.5)/n, 6.7+k*3.35, w.length/n-.7, 1.45, "34383b", .05)
    # The north parking aisle slopes away from the flat roof deck.
    near, far = [(-2, 32), (16, 19.85), (34, 7.7)], [(5.1, 50.1), (24.5, 38.4), (44, 23.3)]
    level = [PARK, 18.3, 16.85]
    deck = pavers("b5ac9c")
    m.cap(INNER[::-1]+outer[:3]+near[::-1]+far[:1], PARK, deck)
    for i in range(2):
        a, b, c, d = near[i], near[i+1], far[i+1], far[i]
        m.quad((*a, level[i]), (*b, level[i+1]), (*c, level[i+1]), (*d, level[i]), deck)
        m.quad((*b, level[i+1]), (*a, level[i]), (*a, PARK), (*b, PARK), concrete)
    m.quad((*far[2], 16.85), (*near[2], 16.85), (*near[2], PARK), (*far[2], PARK), concrete)
    w = m.wall(near[2], near[0])
    w.box(w.length/2, PARK, w.length, .3, .95, concrete, -.15)
    m.prism([(42.5, 15), (49, 9), (53.3, 15), (46.7, 20)], 16.8, 23.1, STUCCO, WHITE)
    if m.detail:
        # Pale stalls on the ramp and the facing row of the level deck.
        for i in range(27):
            t = (i+.5)/27
            def point(q):
                a = tuple(near[0][n]+t*(near[2][n]-near[0][n]) for n in (0, 1))
                k = min(1, int(t*2))
                u = t*2-k
                b = tuple(far[k][n]+u*(far[k+1][n]-far[k][n]) for n in (0, 1))
                return tuple(a[n]+q*(b[n]-a[n]) for n in (0, 1))
            for u, v in ((.03, .28), (.71, .96)):
                a, b = point(u), point(v)
                stripe(m, a, b, PARK-2.91*t+.09)
        w = m.wall((0, 29.4), (31, 8.4))
        for i in range(15):
            stripe(m, w.xy(i*2.5), w.xy(i*2.5, 4.9), PARK+.07)
    for x, y in ((-8, 36), (14, 11), (38, -1)):
        m.light(x, y, PARK+3, 9, "ffdba8")


def stripe(m, a, b, z):
    w = m.wall(a, b)
    m.quad(w.pt(0, z, .08), w.pt(w.length, z, .08), w.pt(w.length, z, -.08),
           w.pt(0, z, -.08), "e4e0d5")


def rounded_corner(m):
    """The stacked bow window facing the roundabout."""
    x, y, r = -22.4, -53.6, 6.35
    n = 32 if m.detail else 20
    m.column(x, y, GROUND, r, ROOF-GROUND, curved_glass("416271"), n, cap=False)
    for k in range(7):
        z = SECOND+k*RISE
        m.column(x, y, z-.2, r+(.75 if k == 6 else .42), .42 if k < 6 else .75, SLAB, n)
    # Individual rooms only, rather than an illuminated ring at each storey.
    for k, i in ((0, 26), (2, 28), (3, 24), (5, 27)):
        a, b = (circle(x, y, r+.07, 32)[j % 32] for j in (i, i+1))
        m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, SECOND+k*RISE+.55, 1.15, 2.4, ROOM)
    if m.detail:
        for i in range(20, 33):
            a = 2*pi*i/32
            m.box(x+(r+.05)*cos(a), y+(r+.05)*sin(a), 0, .16, .16, ROOF, RAIL, a, False, False)
        for k in range(6):
            m.column(x, y, SECOND+k*RISE+2.35, r+.08, .1, RAIL, n, cap=False)


def trellis(m, w, low, high, deep, z, posts=3, inward=0):
    """Open steel shade over the terrace, simplified without losing its line."""
    c, length = (low+high)/2, high-low
    slats = 28 if m.detail else 10
    for i in range(slats):
        s = low+length*(i+.5)/slats
        w.box(s, z, .16 if m.detail else .3, deep, .22, RAIL, -inward-deep/2)
    rows = 7 if m.detail else 3
    for j in range(rows):
        w.box(c, z+.2, length, .16 if m.detail else .3, .2, RAIL, -inward-deep*(j+.5)/rows)
    for j in range(posts):
        s = low+length*(j+.5)/posts
        w.box(s, POOL, .42, .42, z-POOL, STONE, -inward-deep*.6)


def terrace(m, w):
    """South frontage, open roof garden and paired stone towers."""
    low, high = 14.2, 32
    a, b = w.xy(low, -INSET), w.xy(high, -INSET)
    m.prism([a, b, COURT[-1], COURT[0], (-40.5, -27.5)], SECOND, POOL, STUCCO, pavers("d6c8ae"))
    inner_faces(m, [COURT[-1], COURT[0]], SECOND, 5, 30, 3.4)
    for s, wide in ((low+.9, 1.8), ((low+high)/2, 2.2), (high-.9, 1.8)):
        block(w, s, SECOND, POOL, wide, BRICK)
    for j, s in enumerate((low+4.8, high-4.8)):
        balconies(m, w, s, 6, 3, j+8, 5)
    for j in range(4):
        s = low+(high-low)*(j+.5)/4
        w.panel(s, .2, 3.6, 4.25, ROOM if j == 2 else PANE, .06)
    w.panel((low+high)/2, POOL+.05, high-low, 1.05, glass("8aa7ad"), .3)
    trellis(m, w, low-.2, high+.2, 4.8, 26.34, inward=-.6)
    # The second, smaller shade follows the courtyard edge.
    trellis(m, m.wall(COURT[-1], COURT[0]), 2, 17, 3, 25.9, 2)
    turn = w.angle
    m.box(-34, -39, POOL, 9.6, 6.4, .16, "ece3d0", turn, bottom=False)
    m.box(-34, -39, POOL+.16, 8.2, 5, .06, water("4bb5cb"), turn, bottom=False)
    m.light(-34, -39, POOL+1, 8, "78d9e8")
    for s, out in ((17, -4), (30, -4), (16.5, -15), (29, -13)):
        w.box(s, POOL, 3.4, 1.1, .7, "6d5140", out, "6e8c4e")
    if m.detail:
        for s in range(18, 29, 2):
            w.box(s, POOL+.25, .8, 1.9, .28, "51483f", -6.2)
        for s, out in ((16, -9), (30.8, -8)):
            m.light(*w.xy(s, out), POOL+2.4, 5, "ffc685")
    # Glazed west corner, then the stone shafts that hold the shade structure.
    block(w, 3.5, SECOND, ROOF, 7, PANE, 0)
    for k in range(7):
        w.box(3.35, SECOND+k*RISE-.18, 7.5, INSET+.8, .36, SLAB, .4-INSET/2)
    if m.detail:
        for s in (.1, 1.8, 3.5, 5.2, 6.9):
            w.panel(s, SECOND, .15, ROOF-SECOND, RAIL, .05)
    for k in (1, 4):
        w.panel(4.35, SECOND+k*RISE+.6, 1.5, 2.3, ROOM, .06)
    w.panel(3.5, .2, 5.7, 4.25, PANE, .06)
    tower(m, w, 10.6, 7.2, 3, 3)
    tower(m, w, 35.2, 6.4, 3, 7)
    # Return walls and raised stair heads are the measured roof high points.
    for s, wide in ((10.6, 6.6), (35.2, 5.6)):
        w.box(s, ROOF, wide, 6.2, TOWER-ROOF, STONE, -4.4, WHITE)
        w.box(s, TOWER, wide-1.2, 4.1, TOP-TOWER, STONE, -5.2, WHITE)
    w.panel(34.8, 27.05, 3.6, 2, "292d33", .5)  # Deliberately blank sign panel.
    w.box(12.5, POOL, 2.2, 2.2, TOWER-POOL, DARK, -15.8)


def build(m):
    west, south, street = m.wall(NORTH, WEST), m.wall(WEST, SOUTH), m.wall(START, EAST)
    court = COURT
    tail = [EAST, (69.4, 3.6), (61.2, 13.3)]+INNER+[(-15.9, 56.1)]
    base = [START]+tail+[NORTH, WEST, south.xy(14.2)]+[(-40.5, -27.5)]+court+[
        south.xy(32), SOUTH]
    m.prism(base, GROUND, SECOND, STONE, SLAB)
    # The offset west and south walls meet at a true corner.
    d = cos(west.angle)*sin(south.angle)-sin(west.angle)*cos(south.angle)
    p, q = west.xy(0, -INSET), south.xy(0, -INSET)
    t = ((q[0]-p[0])*sin(south.angle)-(q[1]-p[1])*cos(south.angle))/d
    corner = west.xy(t, -INSET)
    body = [street.xy(0, -INSET), street.xy(street.length, -INSET)]+tail[1:]+[
        west.xy(0, -INSET), corner, south.xy(14.2, -INSET), (-40.5, -27.5)]+court+[
        south.xy(32, -INSET), south.xy(south.length, -INSET)]
    m.prism(body, SECOND, ROOF, STUCCO, WHITE)
    parapet(m, body[:-1], ROOF, RIM)
    # Recessed ground range below the open terrace.
    m.prism([south.xy(14.2), south.xy(32), court[-1], court[0], (-40.5, -27.5)],
            GROUND, SECOND, STONE, SLAB)
    run(m, street, [("porch", 4.4), ("tower", 8.4), ("porch", 4.8), ("brick", 8.4),
                    ("porch", 5), ("dark", 5.6), ("porch", 5), ("brick", 8.4),
                    ("tower", 5.6), ("porch", 4.2), ("brick", 7.6), ("porch", 4.2),
                    ("brick", 7.6), ("porch", 4.2), ("brick", 7.6), ("porch", 4.4),
                    ("tower", 7)], 1)
    run(m, west, [("tower", 7), ("porch", 4.4), ("brick", 8), ("porch", 4.4),
                  ("brick", 8), ("porch", 4.4), ("dark", 5.6), ("porch", 4.4),
                  ("brick", 8), ("tower", 5.6), ("porch", 4.4), ("brick", 8),
                  ("porch", 4.4), ("brick", 8), ("porch", 4.4), ("tower", 6.6)], 2)
    inner_faces(m, INNER, PARK, 2, 10)
    inner_faces(m, court, SECOND, 6, 20)
    inner_faces(m, [EAST, (69.4, 3.6), (61.2, 13.3)], SECOND, 6, 27)
    garage(m)
    terrace(m, south)
    rounded_corner(m)
    # Northeast stair and the condenser rows on each residential wing.
    m.prism([(60, 3), (64.5, 5.5), (59.5, 12.6), (56.4, 10.7)], ROOF, 29.5, STUCCO, WHITE)
    mechanical_row(m, (-27, 47), (-43, -8), 11)
    mechanical_row(m, (-13, 11), (18, -9), 7)
    mechanical_row(m, (-13, -43), (57, -2), 14)
    for x, y in ((28, -21), (-15.5, -39)):
        m.box(x, y, ROOF, 4.6, 3.2, 1.85, metal("8f9493"), street.angle)
    # Regular trees in the paved residential court.
    m.cap(court, .22, pavers("b6b0a2"))
    for i, (x, y) in enumerate(((-18, -1), (-13, -5), (-20, -8), (-10, -11), (-4, -11),
                                (-15, -13), (-22, -16), (-8, -17), (-17, -20), (0, -14))):
        m.tree(x, y, .22, 7.2+i % 3*.7, "bald cypress")
    for x, y in ((-20, -13), (-7, -14)):
        m.light(x, y, 3, 8, "ffd098")
