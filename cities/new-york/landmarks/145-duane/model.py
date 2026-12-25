"""145 Duane Street. A five-story Italianate store and loft of 1855-56.

Local +Y runs from Duane Street to the rear lot line, +X runs east.
Wall positions s run west to east across the street front.
"""
import numpy as np
import art
from art import brick, edges, glass, metal, warm

PLACE = dict(name="145 Duane Street", at=[-74.0079256, 40.7165973], angle=-31,
             group="building", view=[0, -7, 10, 20.35, 42, 44],
             anchor=[0, 0, 24], detail=46,
             replace=[[0, 0, 4, 12]])

W, E, S, N = -3.97, 3.92, -10.54, 10.52
DECK = 19.83                      # surveyed roof, 65.07 ft
BASE = 4.42                       # top of the storefront entablature
STONE = "e2dccf"                  # painted brownstone
TRIM = "f0eadd"
REVEAL = "bdb6a9"
SIDE = brick("a4867a")
REAR = brick("ab8c7d")
IRON = metal("33363c")
FRONT = "2d333f"                  # painted cast iron and joinery
FRONT_TRIM = "414958"
CORNICE = "493f3a"
SASH = "34353a"
PANES = [glass(c) for c in ("40505f", "4b5c69", "384957")]
BAYS = (1.66, 4.06, 6.44)     # west bay clears the neighbor's survey edge
ROWS = ((5.12, 2.3), (8.74, 2.2), (12.26, 2.08), (15.68, 1.95))
RISE = .2
SPAN = 1.12
LIT = {(0, 0), (2, 2), (3, 1)}    # story above the store, bay


def face(w, ring, tint, out=0., holes=()):
    """An upright polygon with openings, in wall coordinates."""
    paths = [ring, *holes]
    points = [p for path in paths for p in path]
    ends = np.cumsum([len(p) for p in paths], dtype=np.uint32)
    xyz = [w.pt(s, z, out) for s, z in points]
    for i, j, k in art.earcut.triangulate_float64(
            np.array(points, dtype=np.float64), ends).reshape(-1, 3):
        w.model.tri(xyz[i], xyz[j], xyz[k], tint)


def arched(s, z, h, span=SPAN, rise=RISE, n=6):
    """Counterclockwise outline of a segmental opening."""
    top = [(s+span/2-span*i/n, z+h+rise*(1-(1-2*i/n)**2)) for i in range(n+1)]
    return [(s-span/2, z), (s+span/2, z)] + top


def upper_front(m, w):
    holes = [arched(s, z, h) for z, h in ROWS for s in BAYS]
    face(w, [(0, BASE), (w.length, BASE), (w.length, DECK), (0, DECK)],
         STONE, holes=[h[::-1] for h in holes])
    for index, hole in enumerate(holes):
        row, bay = divmod(index, 3)
        z, h = ROWS[row]
        s = BAYS[bay]
        for a, b in edges(hole):
            m.quad(w.pt(*a), w.pt(*b), w.pt(*b, -.23), w.pt(*a, -.23), REVEAL)
        face(w, hole, SASH, -.23)
        pane = warm("76716a") if (row, bay) in LIT else PANES[(row*2+bay) % 3]
        face(w, arched(s, z+.09, h-.13, SPAN-.17, RISE-.02), pane, -.205)
        if bay == 2:                      # paired casements in the east bay
            w.panel(s, z+.05, .1, h+.1, SASH, -.185)
            if m.detail:
                w.panel(s, z+h*.7, SPAN-.12, .06, SASH, -.18)
        else:                             # double-hung sash
            w.panel(s, z+h*.51, SPAN-.12, .085, SASH, -.185)
        # Plain sill and a shallow curved label.
        w.box(s, z-.15, SPAN+.26, .24, .15, TRIM, .03)
        if m.detail:
            n = 6
            half = SPAN/2+.13
            curve = [(half*(2*i/n-1), RISE*(1-(2*i/n-1)**2)) for i in range(n+1)]
            for (a, u), (b, v) in zip(curve, curve[1:]):
                lo, hi = z+h+.05, z+h+.2
                m.quad(w.pt(s+a, lo+u, .1), w.pt(s+b, lo+v, .1),
                       w.pt(s+b, hi+v, .1), w.pt(s+a, hi+u, .1), TRIM)
                m.quad(w.pt(s+a, hi+u, .1), w.pt(s+b, hi+v, .1),
                       w.pt(s+b, hi+v, 0), w.pt(s+a, hi+u, 0), TRIM)
                m.quad(w.pt(s+a, lo+u, 0), w.pt(s+b, lo+v, 0),
                       w.pt(s+b, lo+v, .1), w.pt(s+a, lo+u, .1), REVEAL)

    # Square plates of the floor tie rods, in line at both edges.
    for z in (5.0, 6.75, 8.6, 10.3, 12.1, 13.75, 15.5, 17.35):
        for s in (.7, w.length-.36):
            r = .19
            face(w, [(s, z-r), (s+r, z), (s, z+r), (s-r, z)], IRON, .045)
            if m.detail:
                a, b, c = w.pt(s, z, .04), w.pt(s, z, .12), .075
                m.beam(a, b, c, metal("51545a"), 5)


def cornice(m, w):
    L = w.length
    w.box(L/2, 18.93, L, .2, .1, CORNICE, .05)
    w.box(L/2, 19.03, L, .13, .55, "574b44", .025)
    w.box(L/2, 19.56, L, .78, .17, CORNICE, .24)
    w.box(L/2, 19.73, L, 1.0, .33, "54483f", .2)
    if m.detail:
        w.box(L/2, 20.0, L, .1, .09, "65584e", .72)
        for i in range(15):
            s = .2+(L-.4)*i/14
            big = i in (0, 14)
            w.box(s, 19.03 if big else 19.14, .22 if big else .17,
                  .5, .53 if big else .42, CORNICE, .33)
    else:
        for s in (.2, L-.2):
            w.box(s, 19.03, .22, .5, .53, CORNICE, .33)


def storefront(m, w):
    L = w.length
    piers = (.21, 2.71, 5.2, L-.21)
    half = .2
    for s in piers:
        w.box(s, 0, .4, .5, 3.52, FRONT, -.17)
        if m.detail:
            w.box(s, 0, .48, .1, .42, FRONT, .1)
            w.box(s, 3.32, .47, .08, .14, FRONT_TRIM, .1)
            for x in (-.11, .11):
                w.panel(s+x, .62, .03, 2.5, FRONT_TRIM, .092)
    w.box(L/2, 3.52, L, .52, .72, FRONT, -.16)
    w.box(L/2, 4.24, L, .6, .18, FRONT_TRIM, -.12)
    if m.detail:
        w.box(L/2, 3.68, L-.12, .05, .06, FRONT_TRIM, .11)

    # West bay, the broad show window above a paneled bulkhead.
    a, b = piers[0]+half, piers[1]-half
    c, d = (a+b)/2, b-a
    w.panel(c, 0, d, 3.52, FRONT, -.12)
    w.panel(c, .98, d-.2, 2.38, warm("6d6457"), -.1)
    if m.detail:
        w.panel(c, .25, d-.4, .46, FRONT_TRIM, -.105)
        w.panel(c, .29, d-.48, .38, FRONT, -.095)
        w.box(c, .88, d, .16, .09, FRONT_TRIM, -.06)
        for i in range(7):               # low planting just inside
            s = a+.24+(d-.48)*i/6
            w.box(s, 1.0, .27, .03, .24+.07*(i % 3), "4c6847", -.075)

    # Middle bay, paired doors in a shallow recess with a pale transom.
    a, b = piers[1]+half, piers[2]-half
    c, d = (a+b)/2, b-a
    deep = -.95
    w.panel(c, 0, d, 3.52, FRONT, deep)
    for s, sign in ((a, 1), (b, -1)):
        p, q = (0, deep) if sign < 0 else (deep, 0)
        m.quad(w.pt(s, 0, q), w.pt(s, 0, p), w.pt(s, 3.52, p), w.pt(s, 3.52, q), FRONT)
    m.quad(w.pt(a, 3.52, deep), w.pt(b, 3.52, deep),
           w.pt(b, 3.52, 0), w.pt(a, 3.52, 0), FRONT)
    w.box(c, 0, d, 1.15, .15, "99968e", -.4)
    w.panel(c, 2.6, d-.2, .74, warm("8f8b80"), deep+.03)
    for s in (c-d*.23, c+d*.23):
        w.panel(s, .52, d*.36, 1.86, PANES[1], deep+.03)
        if m.detail:
            w.panel(s, 1.28, d*.37, .05, metal("a5a7a9"), deep+.05)
    if m.detail:
        w.panel(c, .15, .035, 2.4, "181b21", deep+.04)
        for sign in (-1, 1):
            w.box(c+sign*.09, 1.0, .035, .06, .55, metal("b9bcbe"), deep+.09)
            m.beam(w.pt(c+sign*.52, 3.52, -.5), w.pt(c+sign*.52, 3.3, -.5),
                   .075, metal("34363a"), 7)
    m.light(*w.pt(c, 3.24, -.2), 3.4, "ffd09a")

    # East bay, estimated: a side light and the door to the lofts.
    a, b = piers[2]+half, piers[3]-half
    c, d = (a+b)/2, b-a
    w.panel(c, 0, d, 3.52, FRONT, -.12)
    w.panel(a+.52, .98, .84, 2.38, PANES[0], -.1)
    w.panel(b-.58, .2, .96, 2.26, FRONT_TRIM, -.1)
    w.panel(b-.58, 1.05, .66, 1.2, PANES[2], -.08)
    w.panel(b-.58, 2.62, .96, .74, PANES[1], -.1)
    w.box(b-.58, 0, 1.06, .35, .15, "99968e", 0)
    if m.detail:
        w.panel(a+.52, .25, .64, .46, FRONT_TRIM, -.1)
        w.box(b-.95, 1.05, .04, .05, .3, metal("b9bcbe"), -.05)


def fire_escape(m, w):
    """Four landings stepped by straight flights, in front of two bays."""
    depth = .98
    lo, wide, top = BAYS[1]-.78, BAYS[2]+.68, BAYS[1]+1.18
    levels = [z-.36 for z, _ in ROWS]
    r = .026
    for i, z in enumerate(levels):
        hi = top if i == 3 else wide
        if m.detail:
            # Open slats rather than a solid tray.
            for j in range(6):
                w.box((lo+hi)/2, z, hi-lo, .085, .045, IRON, .12+j*.168)
            for s in (lo, hi):
                w.box(s, z-.03, .06, depth, .08, IRON, .06+depth/2)
        else:
            w.box((lo+hi)/2, z, hi-lo, depth, .05, IRON, .06+depth/2)
        for s in (lo+.08, hi-.08):
            m.beam(w.pt(s, z-.62, 0), w.pt(s, z-.01, depth*.85), .033, IRON, 4)
        for h in (.48, .92) if m.detail else (.92,):
            path = [w.pt(lo, z+h, 0), w.pt(lo, z+h, depth),
                    w.pt(hi, z+h, depth), w.pt(hi, z+h, 0)]
            m.rail(path, r, IRON, 4)
        n = round((hi-lo)/.19) if m.detail else 3
        for j in range(n+1):
            s = lo+(hi-lo)*j/n
            m.wire(w.pt(s, z, depth), w.pt(s, z+.92, depth), .013, IRON)
        if m.detail:
            for s in (lo, hi):
                for d in (.25, .5, .75):
                    m.wire(w.pt(s, z, d), w.pt(s, z+.92, d), .013, IRON)
        if i == 0:
            continue
        # From the landing beside the middle window down to the east.
        under = levels[i-1]+.05
        a, b = lo+.62, wide-.42
        for d in (.4, .88):
            m.beam(w.pt(a, z, d), w.pt(b, under, d), .04, IRON, 4)
            if m.detail:
                m.beam(w.pt(a, z+.72, d), w.pt(b, under+.72, d), .018, IRON, 4)
        if m.detail:
            for j in range(1, 13):
                t = j/13
                w.box(a+(b-a)*t, z+(under-z)*t, .2, .46, .03, IRON, .64)
    # Drop ladder held against the front, clear of the sidewalk.
    z = levels[0]
    for s in (wide-.52, wide-.16):
        m.beam(w.pt(s, z+.75, depth+.05), w.pt(s, 3.0, depth+.05), .022, IRON, 4)
    if m.detail:
        for j in range(8):
            h = 3.12+j*.27
            m.beam(w.pt(wide-.52, h, depth+.05), w.pt(wide-.16, h, depth+.05),
                   .014, IRON, 4)


def rear(m, w):
    """Unseen from the street. Plain punched openings are an estimate."""
    for row, (z, h) in enumerate(((1.0, 2.1), *ROWS)):
        for bay in range(3):
            s = w.length*(bay+.5)/3
            on = (row, bay) in {(2, 1), (4, 0)}
            w.panel(s, z, 1.12, h, SASH, .03)
            w.panel(s, z+.08, .96, h-.16, warm("76716a") if on else PANES[(row+bay) % 3], .05)
            if m.detail:
                w.panel(s, z+h*.5, 1.0, .07, SASH, .07)
                w.box(s, z-.13, 1.34, .16, .13, REVEAL, .05)
                w.panel(s, z+h, 1.34, .2, REVEAL, .04)


def roof(m):
    pale = "c2bfb7"
    m.cap([(W, S), (E, S), (E, N), (W, N)], DECK, pale)
    # Low coping at the party walls and the rear.
    for x in (W+.13, E-.13):
        m.box(x, (S+N)/2+.2, DECK, .26, N-S-.4, .23, "aaa59b", bottom=False)
    m.box((W+E)/2, N-.13, DECK, E-W-.52, .26, .23, "aaa59b", bottom=False)

    # Stair bulkhead behind the cornice on the east side.
    x, y = 2.35, -7.75
    m.box(x, y, DECK, 1.95, 2.75, 2.3, "b9b1a4", bottom=False)
    m.box(x, y, DECK+2.3, 2.1, 2.9, .12, pale)
    m.box(x-.995, y+.45, DECK+.12, .04, .82, 1.9, metal("60656a"), bottom=False)

    # Two dark skylights and a smaller hatch by the west wall.
    for x, y, a, b in ((.75, -3.0, 1.2, 1.7), (.8, 2.7, 1.05, 2.1), (-2.75, -.9, .8, 1.0)):
        m.box(x, y, DECK, a, b, .32, metal("8d9293"), bottom=False)
        m.box(x, y, DECK+.32, a-.14, b-.14, .05, glass("4b5b62"), bottom=False)
        if m.detail and b > 1.2:
            m.box(x, y, DECK+.37, .05, b-.14, .03, metal("8d9293"), bottom=False)
            for t in (-.25, .25):
                m.box(x, y+t*b, DECK+.37, a-.14, .05, .03, metal("8d9293"), bottom=False)

    # Rear equipment frame, with cooling units on its east side.
    for y in (7.6, 8.4, 9.2, 10.0):
        m.box(-.1, y, DECK+.4, 7.2, .14, .18, metal("a9a69d"))
    for x in (-3.4, 0, 3.2):
        if m.detail:
            for y in (7.6, 10.0):
                m.box(x, y, DECK, .14, .14, .4, metal("8c8a83"), bottom=False)
    for x, y, a, b, h in ((2.3, 8.7, 1.5, 1.3, 1.05), (.35, 8.8, 1.0, 1.0, .85)):
        z = DECK+.58
        m.box(x, y, z, a, b, h, metal("c5c7c4"))
        m.column(x, y, z+h, .37, .06, metal("555b5e"), 12 if m.detail else 6)
        if m.detail:
            for j in range(4):
                m.box(x, y, z+.16+j*.17, a+.03, b+.03, .04, metal("8b9091"),
                      top=False, bottom=False)
    # A few plain pipes seen as small marks on the membrane.
    for x, y, h in ((-3.1, -5.4, .7), (-1.7, 5.1, .55)):
        m.column(x, y, DECK, .1, h, metal("888c8c"), 6)


def build(m):
    front = m.wall((W, S), (E, S))
    back = m.wall((E, N), (W, N))
    for a, b, tint in (((E, S), (E, N), SIDE), ((E, N), (W, N), REAR),
                       ((W, N), (W, S), SIDE)):
        m.quad((*a, 0), (*b, 0), (*b, DECK), (*a, DECK), tint)
    upper_front(m, front)
    cornice(m, front)
    storefront(m, front)
    fire_escape(m, front)
    rear(m, back)
    roof(m)
