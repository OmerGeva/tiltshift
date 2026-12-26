"""Newfoundland, Canary Wharf. A silver diagrid around an eight-sided plan.

T counts diagrid bays counterclockwise around the plan, 0 to 14. Nodes sit on
whole bays at even levels and on half bays at odd levels.
"""
from math import hypot
from art import clear_glass, edges, glass, metal, pavers, warm, window

PLACE = dict(name="Newfoundland", at=[-0.0250541, 51.5042395], angle=0,
             group="building", view=[-2, 4, 106, 16.85, 57, 62], detail=48,
             anchor=[0, 0, 220],
             replace=[[(-10.6, 52), (-17.8, 38.6), (-18.8, 33.6), (-16.5, 18.6), (-10.1, 17.5),
                       (-8.3, 16.5), (-13, 8), (-14.8, -2.7), (-11.1, -28.2), (.8, -30.3),
                       (5.3, -21.8), (10.8, -22.8), (12, -15.8), (8.9, -15.3), (13.1, -7.6),
                       (14.8, 2.5), (11, 28.2), (-2.9, 30.7), (-2, 35.7), (-4.2, 50.7)]],
             lot=dict(surface="plaza", ground=[
                 (-10.9, 52.6), (-3.8, 51.1), (-1.5, 35.7), (-2.3, 31.1), (11.4, 28.6), (15.3,
                 2.5), (13.6, -7.8), (9.7, -14.9), (12.6, -15.4), (11.2, -23.4), (5.6, -22.4),
                 (1.1, -30.9), (-11.5, -28.6), (-15.3, -2.7), (-13.5, 8.2), (-9.0, 16.3), (-10.3,
                 17.0), (-16.9, 18.2), (-19.3, 33.6), (-18.3, 38.8)]))

TOP = 219.7
BASE, CROWN = 15.0, 205.7
BANDS = 14                       # four storeys each, 56 apartment floors
STEP = (CROWN-BASE)/BANDS
FLOOR = STEP/4
KNOT = [0, 2.5, 3.5, 6, 7, 9.5, 10.5, 13, 14]
HALF = [(.8, -30.3), (13, -7.8), (14.8, 2.6), (11.05, 28.2)]
PLAN = HALF+[(-x, -y) for x, y in HALF]

STEEL = metal("bfc5c8")
TRIM = metal("a9b0b4")
DARK = glass("2f3c46")
# Closer tones keep the thin far lattice from flickering.
FAR_STEEL, FAR_DARK = metal("a7b1b7"), glass("536471")
PANES = [glass("8ba3b1"), glass("9db1bb"), glass("7c96a7"), glass("a9b8bd")]
ROOM = window("a9a595")
LOBBY = warm("8f9083")
TEAL = glass("5d8587")
SCREEN = metal("848c91")
RIB = metal("9ca3a7")
WHITE = "e2e4e1"


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward by d metres."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (a, b), (p, q) = ring[i-1], ring[(i+1) % n]
        k, h = hypot(x-a, y-b), hypot(p-x, q-y)
        u, v = -(y-b)/k-(q-y)/h, (x-a)/k+(p-x)/h
        s = 2*d/(u*u+v*v)
        out.append((x+u*s, y+v*s))
    return out


def at(ring, t):
    t %= 14
    for i in range(8):
        if t <= KNOT[i+1]:
            f = (t-KNOT[i])/(KNOT[i+1]-KNOT[i])
            a, b = ring[i], ring[(i+1) % 8]
            return a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f


def pane(m, ring, a, b, z, top, tint):
    """A flat pane between two bay positions, folded where it meets a corner."""
    cuts = [a]+[k+s for s in (-14, 0, 14) for k in KNOT[:-1] if a+1e-6 < k+s < b-1e-6]+[b]
    for u, v in zip(cuts, cuts[1:]):
        p, q = at(ring, u), at(ring, v)
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def band(m, outer, inner, z, h, tint, under=True):
    """A closed ring with an inner face, for beams that stand clear of the wall."""
    m.sides(outer, z, outer, z+h, tint)
    m.sides(inner[::-1], z, inner[::-1], z+h, tint)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), tint)
        if under:
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), tint)


FRAME = inset(PLAN, .5)
SKIN = inset(PLAN, 1.05)
WALL = inset(PLAN, 1.3)
LIT = inset(PLAN, .98)


def bar(m, a, b, r=.6):
    if m.detail:
        m.beam(a, b, r, STEEL, 4)
        return
    # The far model keeps each member as one flat strip of the same width.
    (x, y, z), (p, q, w) = a, b
    k = hypot(p-x, q-y)
    if k < .01:
        m.beam(a, b, r, STEEL, 4)
        return
    u, v = (p-x)/k*r*1.05, (q-y)/k*r*1.05
    face = [(x-u, y-v, z), (x+u, y+v, z), (p+u, q+v, w), (p-u, q-v, w)]
    # Wind outward for both leaning directions.
    out = x*(face[1][1]-face[0][1])-y*(face[1][0]-face[0][0])
    m.quad(*(face if out > 0 else [face[1], face[0], face[3], face[2]]), FAR_STEEL)


def lattice(m):
    levels = [BASE+STEP*i for i in range(BANDS+1)]+[TOP-1.2]
    for i, (z, top) in enumerate(zip(levels, levels[1:])):
        for k in range(14):
            t = k+.5*(i % 2)
            for d in (-.5, .5):
                bar(m, (*at(FRAME, t), z), (*at(FRAME, t+d), top))
    # Posts and wide V legs come down on eight feet.
    for k in range(14):
        half = k % 7
        foot = (*at(FRAME, k), 0)
        head = (*at(FRAME, k), BASE)
        if half in (0, 2, 4, 6):
            m.beam(foot, head, .72, STEEL, 4)
            if m.detail:
                m.box(*foot[:2], 0, 1.9, 1.9, .5, "8e9390", bottom=False)
        else:
            for d in (-.78, .78):
                m.beam(head, (*at(FRAME, k+d), 0), .72, STEEL, 4)
    # Narrow end faces are framed by full-height corner columns.
    for t in (0, 6, 7, 13):
        m.beam((*at(FRAME, t), BASE), (*at(FRAME, t), TOP-.6), .55, STEEL, 4)


def lamp(floor, k, side):
    """The same rooms are occupied at both levels of detail."""
    return (floor*37+k*53+floor*k*11+side*29) % 100 < 15


def facade(m):
    m.prism(WALL, BASE, CROWN, DARK if m.detail else FAR_DARK, cap=False)
    wide = [.33, .205, .075, 0]
    for f in range(BANDS*4):
        i, s = divmod(f, 4)
        z = BASE+f*FLOOR
        for k in range(14):
            for side in (0, 1):
                w = wide[s] if side == 0 else wide[3-s]
                if not w:
                    continue
                t = k+.5*((i+side+1) % 2)
                if m.detail:
                    tint = PANES[(f*5+k*3+side*2+f*k) % 4]
                    pane(m, SKIN, t-w, t+w, z+.42, z+FLOOR-.12, tint)
                if w > .2 and lamp(f, k, side):
                    a = t+(-w+.03 if (f+k) % 2 else .02)
                    pane(m, LIT, a, a+w*.62, z+.6, z+FLOOR-.3, ROOM)
    if not m.detail:
        # One bright glass diamond per lattice cell replaces its stepped panes.
        for r in range(BANDS+1):
            z = BASE+r*STEP
            low, high = max(BASE, z-STEP*.8), min(CROWN, z+STEP*.8)
            for k in range(14):
                t = k+.5*((r+1) % 2)
                c = at(SKIN, t)
                a, b = at(SKIN, t-.38), at(SKIN, t+.38)
                tint = PANES[(r*3+k*5) % 4]
                m.tri((*c, low), (*b, z), (*c, high), tint)
                m.tri((*c, high), (*a, z), (*c, low), tint)
    # Slab edges. The node floors carry the heavier ties.
    for f in range(1, BANDS*4):
        node = f % 4 == 0
        if m.detail:
            h = .5 if node else .28
            ring = inset(PLAN, .72 if node else .9)
            m.sides(ring, BASE+f*FLOOR-h/2, ring, BASE+f*FLOOR+h/2, STEEL if node else TRIM)


def base(m):
    hall = inset(PLAN, 3.4)
    m.prism(hall, 0, BASE-.7, TEAL, cap=False)
    m.cap(inset(PLAN, .3)[::-1], BASE-.7, "c9ccca")
    edge = inset(PLAN, .1)
    m.sides(edge, BASE-.7, edge, BASE+.75, STEEL)
    m.cap(edge, BASE+.75, TRIM)
    for z in (4.9, 9.8):
        ring = inset(PLAN, 3.1)
        m.sides(ring, z-.25, ring, z+.25, WHITE)
        if m.detail:
            m.cap(ring, z+.25, WHITE)
            m.cap(ring[::-1], z-.25, WHITE)
    glow = inset(PLAN, 3.32)
    for k in range(28):
        for j, z in enumerate((.4, 5.4, 10.3)):
            if (k*5+j*7) % 9 < 2:
                pane(m, glow, k/2+.08, k/2+.4, z, z+3.4, LOBBY)
        if m.detail:
            x, y = at(glow, k/2)
            m.box(x, y, 0, .16, .16, BASE-.7, TRIM, top=False, bottom=False)


def crown(m):
    outer, inner = inset(PLAN, 1.7), inset(PLAN, 2.1)
    band(m, outer, inner, CROWN, 11.4, SCREEN, False)
    tie = inset(PLAN, .35)
    m.sides(tie, CROWN-.6, tie, CROWN+.7, STEEL)
    m.cap(tie, CROWN+.7, TRIM)
    band(m, inset(PLAN, .02), inset(PLAN, 1.25), TOP-1.4, 1.4, STEEL)
    if m.detail:
        for i, w in enumerate(m.walls(outer)):
            n = max(4, round(w.length/1.75))
            for j in range(n):
                w.panel(w.length*(j+.5)/n, CROWN+.75, .3, 10.5, RIB, .08)
            for z in (CROWN+4.2, CROWN+7.8):
                w.panel(w.length/2, z, w.length, .16, TRIM, .11)
    deck = 212.5
    m.cap(inner, deck, "a3a8a7")
    # Estimated roof plant, solar panels and window-cleaning cradle, below the rim.
    a = -.174
    def spot(x, y):
        return x*.985-y*a, x*a+y*.985
    for y, w, d, h, tint in ((-15, 11, 8, 2.6, "bcc1c0"), (0, 8, 12, 3.6, "cdd0cd"),
                             (13.5, 11, 6, 2.4, "b2b8b8")):
        m.box(*spot(0, y), deck, w, d, h, tint, a, bottom=False)
    for y in (18.6, 21):
        m.box(*spot(0, y), deck+.5, 12, 1.7, .15, glass("2c4058"), a)
    m.box(*spot(0, -21.5), deck, 2.6, 2.6, 3.6, "777f83", a, bottom=False)
    m.beam((*spot(0, -21.5), deck+4.1), (*spot(3.5, -9), deck+4.9), .38, TRIM, 4)
    if m.detail:
        for y in (-17, -13):
            for x in (-3, 0, 3):
                m.column(*spot(x, y), deck+2.6, 1.05, .5, "6d7679", 8)
        for y in (-3, 3):
            m.box(*spot(0, y), deck+3.6, 5, 3, .6, "8d9596", a, bottom=False)


def annex(m):
    """Linked low building. Its outline is surveyed and its levels are estimates."""
    ring = [(-9.1, 17.6), (-3.8, 31), (-2, 35.7), (-4.2, 50.7), (-10.6, 52),
            (-17.8, 38.6), (-18.8, 33.6), (-16.5, 18.6), (-10.1, 17.6)]
    c = (-10.6, 34.4)
    def shrink(k):
        return [(c[0]+(x-c[0])*k, c[1]+(y-c[1])*k) for x, y in ring]
    room, upper = shrink(.93), shrink(.66)
    # The upper floor joins the tower between one pair of V legs.
    m.box(-5.4, 21.2, 4.7, 5.8, 4, 4.5, TEAL, -.492, top=WHITE)
    m.prism(room, 0, 9.6, TEAL, cap=False)
    for z, h in ((4.5, .55), (9.1, .6)):
        m.prism(ring, z, z+h, WHITE, pavers("c4bfb2") if z > 5 else WHITE, bottom=True)
    m.prism(upper, 9.7, 13.1, TEAL, cap=False)
    m.prism(shrink(.74), 13.1, 13.6, WHITE, bottom=True)
    for i, w in enumerate(m.walls(room)):
        n = max(1, round(w.length/2.6))
        for j in range(n):
            s = w.length*(j+.5)/n
            for level, z in enumerate((.4, 5.3)):
                if (i*5+j*3+level*4) % 7 == 0:
                    w.panel(s, z, w.length/n*.72, 3.2, LOBBY, .05)
                elif m.detail and (i+j+level) % 4 == 1:
                    w.panel(s, z, w.length/n*.8, 3.5, "a7acab", .05)
            if m.detail:
                w.panel(w.length*j/n, .1, .14, 9, TRIM, .09)
    if m.detail:
        for w in m.walls(ring):
            w.panel(w.length/2, 9.7, w.length, 1.05, clear_glass("a6c8c8"), -.25)
        m.box(-10.6, 34, 13.6, 4, 5, .9, "b4b9b7", .15, bottom=False)


def porch(m):
    """Small street-level projection in the surveyed outline. Height estimated."""
    ring = [(5.6, -21.4), (10.8, -22.8), (12, -15.8), (9.2, -15)]
    m.prism(ring, 0, 3.7, TEAL, cap=False)
    m.prism(ring, 3.7, 4.2, WHITE, TRIM)


def build(m):
    base(m)
    facade(m)
    lattice(m)
    crown(m)
    annex(m)
    porch(m)
