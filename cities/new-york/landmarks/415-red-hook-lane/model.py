"""The Lane. A glass front on Livingston Street with staggered brick behind."""
from math import hypot
from random import Random
from art import (ashlar, brick, edges, glass, leaf, metal, rectangle, warm, washed, window)


def lane(y, back=0):
    """East of the slanting Red Hook Lane frontage at a given depth."""
    return -18.59 + .3467*(y+11.8) + back


PITCH, BASE = 2.863, 9.15
LOW, HIGH = BASE+12*PITCH, BASE+19*PITCH

A, B, C, D = (lane(-12.2), -12.2), (7.7, -12.2), (7.7, -10.5), (14.55, -10.5)
P, Q, E = (14.55, 6.1), (11.45, 6.1), (11.45, 9.1)
F, G, H, J = (lane(9.1, 5.03), 9.1), (lane(7.2, 5.03), 7.2), (lane(7.2), 7.2), (lane(-10.5, 5.03), -10.5)

PLACE = dict(name="The Lane", at=[-73.98880, 40.69107], angle=-27.2, group="tower",
             view=[-2, -1, 36, 18.55, 60, 61], anchor=[2, -1, 77], detail=80,
             replace=[[0, 0, 12, 12]])

BRICK = brick("b5a594")
JOINT = "85786c"
DARK = metal("39434b")
FRAME = metal("2d363e")
SPANDREL = metal("626b70")
COPING = metal("828789")
PAVING = "cbc3b3"
PALE = "c4c7c4"
PANE = glass("68a0b2")
PANES = [PANE, glass("76adbc"), glass("5b91a6"), glass("85b8c3")]
LIT = [warm("5c8ba0"), window("6496ab"), warm("6b98a8")]


def inset(ring, gaps):
    """Move each edge inward by its own distance."""
    lines = []
    for (a, b), (c, d), gap in zip(ring, ring[1:]+ring[:1], gaps):
        n = hypot(c-a, d-b)
        u, v = (c-a)/n, (d-b)/n
        lines.append((a-v*gap, b+u*gap, u, v))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        p, q, r, s = lines[i-1]
        t = ((x-p)*v - (y-q)*u)/(r*v-s*u)
        out.append((p+r*t, q+s*t))
    return out


def terrace(m, ring, z, top, gaps, back=BRICK, floor=PAVING):
    """Floor, inside faces and coping. The outer shell belongs to the facade."""
    inner = inset(ring, gaps)
    m.cap(inner, z, floor)
    for (a, b), (c, d), gap in zip(edges(ring), edges(inner), gaps):
        if gap:
            m.quad((*d, z), (*c, z), (*c, top), (*d, top), back)
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)


def window_wall(m, a, b, first, last, seed, *, fins=True, top=None):
    """Two-storey dark frames. Bay widths shift from one pair to the next."""
    w = m.wall(a, b)
    end = BASE+last*PITCH
    w.panel(w.length/2, BASE+first*PITCH, w.length, (top or end)-BASE-first*PITCH, PANE, 0)
    for k in range(first, last, 2):
        pick = Random(seed*97+k)
        z = BASE+k*PITCH
        floors = min(2, last-k)
        cuts, x = [0], 0
        while w.length-x > 4.4:
            x += pick.choice([1.45, 2.2, 2.75, 3.1])
            cuts.append(x)
        if w.length-x > 3.2:
            cuts.append((x+w.length)/2)
        cuts.append(w.length)
        for i, (l, r) in enumerate(zip(cuts, cuts[1:])):
            mid, size = (l+r)/2, r-l
            for j in range(floors):
                on = pick.random() < .15
                tint = pick.choice(LIT) if on else pick.choice(PANES)
                if on or m.detail:
                    w.panel(mid, z+j*PITCH+.34, size-.16, PITCH-.5, tint, .035)
                if m.detail and size > 2:
                    # A narrow operable sash beside the fixed pane.
                    s = l+size*(.34 if (i+k) % 3 else .66)
                    w.panel(s, z+j*PITCH+.34, .07, PITCH-.5, DARK, .06)
            if i and m.detail:
                if fins:
                    w.box(l, z, .15, .28, floors*PITCH, DARK, .14)
                else:
                    w.panel(l, z, .12, floors*PITCH, DARK, .09)
        if m.detail:
            w.box(w.length/2, z, w.length, .34 if fins else .14, .36, DARK, .17 if fins else .07)
            if floors == 2:
                w.panel(w.length/2, z+PITCH, w.length, .3, DARK, .1)
        else:
            w.panel(w.length/2, z, w.length, .42, DARK, .1)


def punched(m, a, b, first, last, columns, seed, *, start=.0, stop=None, top=None, skip=0):
    """Tall paired openings, alternately drawn together and apart."""
    w = m.wall(a, b)
    stop = w.length if stop is None else stop
    w.panel(w.length/2, BASE+first*PITCH, w.length,
            (top or BASE+last*PITCH)-BASE-first*PITCH, BRICK, 0)
    step = (stop-start)/columns
    size = min(1.85, step*.5)
    groups, k = [], first
    if (last-first) % 2:
        groups, k = [(first, 1)], first+1
    groups += [(n, 2) for n in range(k, last, 2)]
    for row, (k, floors) in enumerate(groups):
        pick = Random(seed*131+k)
        z = BASE+k*PITCH
        for i in range(columns):
            pane = [pick.random() < .19 for _ in range(floors)]
            tints = [pick.choice(LIT) for _ in range(floors)]
            if k < skip:
                continue
            shift = (.3 if (i+row) % 2 else -.3) if columns > 1 else 0
            s = start+(i+.5)*step+shift
            w.panel(s, z+.42, size+.16, floors*PITCH-.72, FRAME, .045)
            for j in range(floors):
                b0 = z+.5+j*PITCH
                if m.detail or pane[j]:
                    w.panel(s, b0, size, PITCH-.88, tints[j] if pane[j] else PANES[(i+j+row) % 4], .085)
                if m.detail:
                    w.panel(s+(.14 if (i+row) % 2 else -.14)*size, b0, .075, PITCH-.88, FRAME, .115)
                    if j:
                        w.panel(s, b0-.72, size, .56, SPANDREL, .085)
            if m.detail:
                # Reveal the brick thickness at the jambs and head.
                for side in (-1, 1):
                    w.box(s+side*(size/2+.08), z+.42, .07, .15, floors*PITCH-.72, FRAME, .075)
                w.box(s, z+floors*PITCH-.37, size+.23, .17, .07, FRAME, .085)
        if m.detail:
            for j in range(floors):
                w.panel(w.length/2, z+j*PITCH, w.length, .045, JOINT, .025)


def glass_return(m, a, b, first, last, near, top, seed):
    """The glazed front wraps around the west corner before meeting brick."""
    w = m.wall(a, b)
    s = w.length-near/2
    w.panel(s, BASE+first*PITCH, near, top-BASE-first*PITCH, PANE, .13)
    w.box(w.length-near, BASE+first*PITCH, .16, .2, top-BASE-first*PITCH, DARK, .1)
    pick = Random(seed)
    for k in range(first, last):
        z = BASE+k*PITCH
        on = pick.random() < .15
        if on or m.detail:
            w.panel(s, z+.34, near-.24, PITCH-.5, LIT[k % 3] if on else PANES[k % 4], .16)
        if m.detail:
            w.panel(s, z, near, .32, DARK, .19)
            w.panel(s-near*.16, z+.32, .07, PITCH-.32, DARK, .185)


def base(m):
    """Two high retail floors sit under the overhanging apartments."""
    y0, y1 = -11.25, 7.2
    ring = [(lane(y0, .95), y0), (7.35, y0), (7.35, -9.75), (14.55, -9.75), (14.55, 6.1),
            (11.45, 6.1), (11.45, y1), (lane(y1, .95), y1)]
    m.prism(ring, -1.5, BASE, glass("36525e"), cap=False)
    walls = m.walls(ring)
    walls[3].panel(walls[3].length/2, -1.5, walls[3].length, BASE+1.5, BRICK, .03)
    for i in (0, 2, 7):
        w = walls[i]
        n = max(3, round(w.length/1.75))
        step = w.length/n
        for j in range(n):
            x = (j+.5)*step
            if (j*5+i*2) % 9 in (1, 5):
                w.panel(x, .55, step-.2, 3.5, warm("5b7f8c"), .05)
            if (j*7+i) % 11 == 3:
                w.panel(x, 5.2, step-.2, 3.1, warm("577b89"), .05)
            if m.detail and j:
                w.panel(j*step, .2, .11, BASE-.2, DARK, .1)
        w.panel(w.length/2, 4.35, w.length, .55, DARK, .12)
        w.panel(w.length/2, -1.5, w.length, 1.85, metal("4b5051"), .11)
    # Soffit and pale concrete supports, visible below both street faces.
    m.cap([A, B, C, D, P, Q, E, F, G, H][::-1], BASE, "9b9b94")
    for x in (-15.8, -9.5, -3.2, 3.1):
        m.box(x, -11.75, -1.5, .62, .62, BASE+1.5, ashlar("bcb8ad"), top=False, bottom=False)
    m.box(14.1, -10.13, -1.5, .62, .55, BASE+1.5, ashlar("bcb8ad"), top=False, bottom=False)
    for y in (-6.2, -.4, 5.4):
        m.box(lane(y, .5), y, -1.5, .62, .62, BASE+1.5, ashlar("bcb8ad"), top=False, bottom=False)

    # Lower rear part, continuing the lane as far as the brick loft next door.
    rear = [(lane(7.2), 7.2), (11.4, 7.2), (11.4, 17.25), (lane(17.25), 17.25)]
    for w in m.walls(rear):
        w.panel(w.length/2, -1.5, w.length, 11.3, BRICK, 0)
    terrace(m, rear, 9, 9.8, [.28]*4, floor="b7b5ab")
    w = m.wall(rear[3], rear[0])
    for j in range(3):
        x = (j+.5)*w.length/3
        w.panel(x, .3, 2.45, 3.65, FRAME, .05)
        w.panel(x, 5.25, 2.45, 2.75, FRAME, .05)
        w.panel(x, .42, 2.2, 3.4, warm("5b7f8c") if j == 1 else PANES[j], .085)
        w.panel(x, 5.38, 2.2, 2.5, PANES[j+1], .085)
        if m.detail:
            for z, h in ((.42, 3.4), (5.38, 2.5)):
                w.panel(x, z, .08, h, FRAME, .11)


def roof(m):
    terrace(m, [A, B, C, J, G, H], LOW, 44.85, [.3, .3, 0, 0, .3, .3])
    terrace(m, [J, D, P, Q, E, F], HIGH, 65.1, [.16, .28, .28, .28, .28, .28])
    if m.detail:
        # Loungers in a row, a shaded table group and low planting.
        for x in (-6.8, -5.4, -3.4, -1.1, .4):
            m.box(x, -8.35, HIGH, .7, 1.75, .38, "76685a", bottom=False)
            m.box(x, -7.55, HIGH+.38, .7, .18, .48, "93836f", bottom=False)
        for x, y in ((-10.7, -7.1), (-9.6, -4.4), (-8.9, -1.7)):
            m.box(x, y, HIGH, 2.1, .85, .7, "796a59", bottom=False)
            m.box(x, y+1.05, HIGH, 1.9, .4, .43, "9b8d79", bottom=False)
        for x, y in ((8.8, -7.7), (11.3, -7.6)):
            m.column(x, y, HIGH, .75, .72, "776b5e", 8)
            for a, b in ((-1.15, 0), (1.15, 0), (0, 1.1)):
                m.box(x+a, y+b, HIGH, .48, .48, .5, "a09482", bottom=False)
        for x, y, a, b in ((4.1, -5.35, 8.4, .62), (-4.1, -4.7, 1.2, 1.2),
                           (-8.1, 2.1, 1.0, 1.0), (-6.5, 6.8, 1.2, 1.2)):
            m.box(x, y, HIGH, a, b, .5, "8b8172", bottom=False)
            m.box(x, y, HIGH+.5, a*.93, b*.85, .65, leaf("55704b"), bottom=False)

    # Open plant court with a cross wall and a flush pale rim.
    ring = [(lane(-4.6, 15.6), -4.6), (14.3, -4.6), (14.3, 4.6), (lane(4.6, 15.6), 4.6)]
    inner = inset(ring, [.3]*4)
    top = 74.62
    m.sides(ring, HIGH, ring, top, "939c9f")
    m.cap(ring, top, PALE, [inner[::-1]])
    m.sides(inner[::-1], 71.3, inner[::-1], top, "7c8588")
    m.cap(inner, 71.3, "777d7e")
    m.box(7.55, 0, 71.3, .35, 8.58, top-71.31, PALE, bottom=False)
    m.box(11.05, .75, 71.3, 4.6, 4.7, 4.85, metal("a9b0b0"), bottom=False)
    if m.detail:
        for w in m.walls(ring):
            for j in range(1, round(w.length/1.5)):
                w.panel(j*w.length/round(w.length/1.5), HIGH, .06, top-HIGH, "788387", .03)
        for y in (-.4, 1.9):
            m.column(11.05, y, 76.15, .98, .3, "566066", 14, cap="394147")
            m.column(11.05, y, 76.45, .24, .1, PALE, 8)
        for z in (72.4, 73.5, 74.8):
            for w in m.walls(rectangle(11.05, .75, 4.6, 4.7)):
                w.panel(w.length/2, z, w.length, .4, "6f7a7f", .035)
        m.box(3.2, -1.95, 71.3, 3.6, 1.7, 1.95, metal("aab0ad"), bottom=False)
        m.box(5.6, 1.75, 71.3, 1.75, 2.15, 2.4, metal("8f999b"), bottom=False)
        m.column(3.4, 1.8, 71.3, .45, 1.5, PALE, 10)
        m.column(3.2, -1.95, 73.25, .55, .22, "566066", 10)


def build(m):
    base(m)
    # Lower apartments and the projecting Livingston Street box.
    window_wall(m, A, B, 0, 12, 1, top=44.85)
    m.wall(B, C).panel(.85, BASE, 1.7, 44.85-BASE, FRAME, 0)
    window_wall(m, C, D, 0, 12, 2, fins=False)
    lane_length = hypot(H[0]-A[0], H[1]-A[1])
    punched(m, H, A, 0, 12, 5, 3, start=.2, stop=lane_length-2.7, top=44.85)
    glass_return(m, H, A, 0, 12, 2.5, 44.85, 31)
    punched(m, G, H, 0, 12, 1, 4, top=44.85)
    # Upper apartments recede from both streets.
    upper = hypot(F[0]-J[0], F[1]-J[1])
    window_wall(m, J, D, 12, 19, 5, fins=False, top=65.1)
    punched(m, F, J, 12, 19, 5, 6, start=.2, stop=upper-2.2, top=65.1)
    glass_return(m, F, J, 12, 19, 2.0, 65.1, 32)
    m.wall(F, G).panel(hypot(F[0]-G[0], 1.9)/2, BASE, hypot(F[0]-G[0], 1.9), LOW-BASE, BRICK, 0)
    # Rear and party walls. Their window layout is illustrative.
    punched(m, E, F, 0, 19, 5, 7, top=65.1)
    punched(m, D, P, 0, 19, 3, 8, top=65.1, skip=3)
    for a, b in ((P, Q), (Q, E)):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, 65.1-BASE, BRICK, 0)
    roof(m)
