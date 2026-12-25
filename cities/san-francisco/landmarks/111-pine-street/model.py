"""111 Pine Street. Local metres, +X towards Front Street, +Y towards Pine Street.

A 1960s slab of precast window frames between dark full-height columns, on a
purple granite base with alternating arches. See source.json.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, warm, window

# Survey footprint, simplified to its corners.
SITE = [(-20.0, -13.65), (21.4, -13.84), (21.35, 13.75), (-19.72, 14.05),
        (-19.74, 12.24), (-21.4, 12.24), (-21.72, -6.64), (-19.95, -6.65)]
PLACE = dict(name="111 Pine Street", at=[-122.3989113, 37.7921526], angle=9.1,
             group="building", view=[2, 0, 36, 18.9, 38, 218], detail=54, replace=[SITE])

W, E, S, N = -20.95, 21.15, -14.35, 13.3          # precast faces, from laser returns
BASE = 5.9                                        # underside of the precast
FLOORS, PITCH = 17, 3.655
SLOPE, SILL, HEAD = 7.05, 8.0, 9.75               # first storey, repeated every PITCH
ATTIC, LINTEL, TOP, ROOF = 70.0, 76.35, 77.35, 76.25
NEIGHBOR = 5                                      # first west storey clear of 195 Pine
IN, SET = .4, .12                                 # window and column recess
COLUMN = .66

CONCRETE = "b0aea5"
SKIRT = "b7b5ab"
RIM = "c9c6b9"
SILLS = "9a988f"
DARK = metal("38332f")
GRANITE = ashlar("62585b")
CAPITAL = "8a7675"
SIGN = "39423c"                          # blank panel, no lettering
GREEN = "2f5443"
PANES = ("43525a", "4a5a62", "3b4a53")
PLANT = metal("a9aca9")


def occupied(face, floor, i):
    """The same scattered rooms at both levels of detail."""
    k = (face*7919 + floor*3571 + (i//2)*1297 + floor*(i//2)*613) % 101
    return k < 17 and (i*31 + floor*17 + face*5) % 7 > 1


def pane(face, floor, i):
    tint = PANES[(floor*2 + i + face) % 3]
    return window(tint) if occupied(face, floor, i) else glass(tint)


def fronts(m):
    """Face number, wall, bay count, first storey for each bay."""
    return ((1, m.wall((E, N), (W, N)), 7, [0]*7),
            (2, m.wall((E, S), (E, N)), 4, [0]*4),
            (3, m.wall((W, N), (W, S)), 4, [NEIGHBOR]*3 + [0]))


def tilt(m, w, a, b, low, high, depth, paint):
    """A sill sloping back from the face to the glass."""
    m.quad(w.pt(a, low), w.pt(b, low), w.pt(b, high, -depth), w.pt(a, high, -depth), paint)


def reveal(m, w, s, low, high, depth, side, paint):
    """One side of a recess. side is +1 when it looks along the wall."""
    p, q = (0, -depth) if side > 0 else (-depth, 0)
    m.quad(w.pt(s, low, p), w.pt(s, low, q), w.pt(s, high, q), w.pt(s, high, p), paint)


def close_bay(m, w, face, bay, a, b, first):
    """One bay of deep precast frames, four windows wide."""
    step, half = (b-a)/4, .15
    base = BASE if first == 0 else SLOPE + first*PITCH - 1
    low = SLOPE + first*PITCH
    w.panel((a+b)/2, base, b-a, low-base, SKIRT, 0)
    for s, side in ((a, -1), (b, 1)):
        reveal(m, w, s, base, LINTEL, SET, side, RIM)
    for f in range(first, FLOORS):
        z = f*PITCH
        last = f == FLOORS-1
        low, sill, head = SLOPE+z, SILL+z, HEAD+z
        above = ATTIC if last else low+PITCH
        # Spandrel, with a pale lip under the sill and over the window.
        w.panel((a+b)/2, head+.12, b-a, above-head-.24, CONCRETE, 0)
        w.panel((a+b)/2, head, b-a, .12, RIM, 0)
        w.panel((a+b)/2, above-.12, b-a, .12, RIM, 0)
        tilt(m, w, a, b, low, sill, IN-.03, SILLS)
        for i in range(4):
            s = a + step*(i+.5)
            w.panel(s, sill, step-2*half, head-sill, pane(face, f, bay*4+i), -IN)
            reveal(m, w, s-step/2+half, low, head, IN, 1, RIM)
            reveal(m, w, s+step/2-half, low, head, IN, -1, RIM)
        for i in range(5):
            u, v = max(a, a+step*i-half), min(b, a+step*i+half)
            w.panel((u+v)/2, low, v-u, head-low, RIM, 0)
            if 0 < i < 4:
                w.panel(a+step*i, low, .05, head-low, "78766f", .015)


def far_bay(m, w, face, bay, a, b, first):
    """The same bay as flat tones, with each window still its own panel."""
    step = (b-a)/4
    base = BASE if first == 0 else SLOPE + first*PITCH - 1
    w.panel((a+b)/2, base, b-a, LINTEL-base, "b3b0a6", 0)
    for f in range(first, FLOORS):
        for i in range(4):
            w.panel(a+step*(i+.5), SILL+f*PITCH-.1, step-.34, HEAD-SILL+.1,
                    pane(face, f, bay*4+i), .05)


def attic(m, w, a, b):
    """Tall blades in front of the plant floor louvers."""
    step = (b-a)/4
    if not m.detail:
        for i in range(4):
            w.panel(a+step*(i+.5), ATTIC+.7, step-.34, LINTEL-ATTIC-.7, metal("4a4844"), .05)
        return
    w.panel((a+b)/2, ATTIC, b-a, LINTEL-ATTIC, metal("3c3a37"), -.8)
    tilt(m, w, a, b, ATTIC, ATTIC+1.1, .78, SILLS)
    for i in range(5):
        u, v = max(a, a+step*i-.12), min(b, a+step*i+.12)
        w.panel((u+v)/2, ATTIC, v-u, LINTEL-ATTIC, RIM, 0)
        if i:
            reveal(m, w, u, ATTIC, LINTEL, .8, -1, CONCRETE)
        if i < 4:
            reveal(m, w, v, ATTIC, LINTEL, .8, 1, CONCRETE)


def tower(m):
    for face, w, count, firsts in fronts(m):
        step = (w.length-COLUMN)/count
        for i in range(count+1):
            # Corner columns stop at the recessed line of the next front.
            s = COLUMN/2 + step*i
            u = SET if i == 0 else s-COLUMN/2
            v = w.length-SET if i == count else s+COLUMN/2
            low = BASE if face < 3 or i >= count-1 else SLOPE+NEIGHBOR*PITCH-1
            w.panel((u+v)/2, low, v-u, LINTEL-low, DARK, -SET)
        for i, first in enumerate(firsts):
            a, b = COLUMN+step*i, step*(i+1)
            (close_bay if m.detail else far_bay)(m, w, face, i, a, b, first)
            attic(m, w, a, b)
    # Party walls. One Front Street and 195 Pine cover nearly all of them.
    south = m.wall((W, S), (E, S))
    south.panel(south.length/2, -1, south.length, LINTEL+1, CONCRETE, 0)
    west = m.wall((W, N), (W, S))
    split = COLUMN + (west.length-COLUMN)*.75
    west.panel(split/2, -1, split, SLOPE+NEIGHBOR*PITCH, CONCRETE, -SET)
    west.panel((split+west.length)/2, -1, west.length-split, BASE+1, CONCRETE, 0)
    # Dark metal edge, roof deck and parapet.
    o = .06
    outer = [(W-o, S), (E+o, S), (E+o, N+o), (W-o, N+o)]
    inner = [(W+.85, S+.6), (E-.75, S+.6), (E-.75, N-.75), (W+.85, N-.75)]
    m.sides(outer, LINTEL, outer, TOP, DARK)
    m.cap(outer, TOP, metal("7b7a77"), [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "918f8a")
    m.cap(inner, ROOF, "96979a")


def canopy(m, w, s):
    """Green barrel awning over the bank entrance. Blank on every side."""
    r, reach, spring = 2.25, 3.3, 2.95
    n = 10 if m.detail else 5
    arc = [(s-r*cos(pi*i/n), spring+.35+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z, reach), w.pt(b, t, reach), w.pt(b, t, .1), w.pt(a, z, .1), GREEN)
        m.tri(w.pt(s, spring+.35, reach), w.pt(b, t, reach), w.pt(a, z, reach), GREEN)
    w.box(s, spring, 2*r, reach-.1, .35, "28473a", .1+(reach-.1)/2)
    for d in (-r+.12, r-.12):
        w.box(s+d, 0, .1, .1, spring, metal("55524c"), reach-.15)


def base(m):
    n, e = m.wall((E, N), (W, N)), m.wall((E, S), (E, N))
    o = .1
    ring = [(E+o, S), (E+o, N+o), (W, N+o)]
    for a, b in zip(ring, ring[1:]):
        m.quad((*a, -1), (*b, -1), (*b, BASE), (*a, BASE), GRANITE)
    lip = [(E+.3, S), (E+.3, N+.3), (W, N+.3), (W, N-SET), (E-SET, N-SET), (E-SET, S)]
    m.prism(lip, BASE-.22, BASE, "948684", bottom=True)
    # 'a' arch, 'r' square opening, 'c' canopy, 'd' the arched office door.
    for w, kinds in ((n, "acrdrra"), (e, "arra")):
        step = (w.length-COLUMN)/len(kinds)
        for i, kind in enumerate(kinds):
            s = COLUMN/2 + step*(i+.5)
            wide = 2.7 if kind == "d" else 3.7
            shop = warm("d9a763") if (i, w is n) in ((1, True), (3, True)) else glass("38434a")
            if kind == "d":
                w.panel(s, .05, wide, 3.35, glass("333d43"), o+.04)
                w.panel(s, .05, 1.7, 2.6, shop, o+.08)
                w.arch(s, 3.4, wide, wide/2, glass("46545c"), o+.04, 10 if m.detail else 5)
            else:
                w.panel(s, .05, wide, 3.1, glass("38434a"), o+.04)
                if kind == "c":
                    w.panel(s, .05, 2.0, 2.6, shop, o+.08)
                else:
                    w.panel(s, .05, wide, .6, "5b3f33", o+.08)
                    w.box(s, 3.12, wide, .24, .46, SIGN, o+.12)
                if kind == "a":
                    w.arch(s, 3.58, 3.5, 1.75, glass("4c5b63"), o+.04, 12 if m.detail else 5)
                elif kind == "r":
                    w.panel(s, 3.58, 2.7, 1.25, glass("4c5b63"), o+.04)
            if m.detail and kind != "d":
                for d in (-wide/6, wide/6):
                    w.panel(s+d, .65, .1, 2.47, metal("6b5647"), o+.1)
            if kind == "c":
                canopy(m, w, s)
        for i in range(len(kinds)+1):
            s = COLUMN/2 + step*i
            half = .95
            u, v = max(-.1 if w is n else 0, s-half), min(w.length+(.1 if w is e else 0), s+half)
            w.box((u+v)/2, 3.1, v-u, .3, .5, CAPITAL, o+.15)
    if m.detail:
        step = (n.length-COLUMN)/7
        for i in (1.5, 3.5):
            m.light(*n.xy(COLUMN/2+step*i, 1.8), .3, 3.4, "ffc58c")


def slab(m, a, b, c, d, z, top, paint, cap=None):
    """Roof block between two corners, without a hidden underside."""
    m.box((a+c)/2, (b+d)/2, z, c-a, d-b, top-z, paint, top=cap, bottom=False)


def rooftop(m):
    wall, cap = "a4a29c", "b6b5b0"
    # Central machine room, with an open screened well across its south side.
    ring = [(-9.05, -12.25), (9.55, -12.25), (9.55, -9.0), (4.55, -9.0),
            (4.55, -6.0), (-4.1, -6.0), (-4.1, -9.0), (-9.05, -9.0)]
    m.sides(ring, ROOF, ring, 80.6, wall)
    well = [(-8.6, -11.8), (9.1, -11.8), (9.1, -10.5), (-8.6, -10.5)]
    m.cap(ring, 80.6, cap, [well])
    m.sides(well[::-1], 78.7, well[::-1], 80.6, "85847f")
    m.cap(well, 78.7, "6c6d6c")
    slab(m, 3.25, -4.2, 5.05, -.3, ROOF, 80.25, wall, cap)
    slab(m, 3.85, -6.0, 4.55, -4.2, ROOF, 80.25, wall, cap)
    # Three long cooling units on the west side.
    for south, north in ((-1.75, .75), (-6.75, -4.15), (-11.7, -9.1)):
        slab(m, -17.75, south, -11.6, north, ROOF, 79.95, PLANT, "c3c5c1")
        slab(m, -11.6, south, -10.25, north, ROOF, 77.2, metal("868a89"))
        if m.detail:
            mid = (south+north)/2
            for x in (-16.4, -14.7, -13.0):
                m.column(x, mid, 79.95, .62, .08, metal("555b5d"), 12)
            for t in (77.4, 78.5):
                m.box(-14.67, mid, t, 6.2, north-south+.05, .1, "8b8f8d", top=False, bottom=False)
    slab(m, -18.95, -9.9, -17.95, 10.2, ROOF, 77.15, metal("9da2a1"))
    # Framed roof opening near Pine Street and two low pads to the east.
    slab(m, -2.15, 7.65, 2.5, 11.35, ROOF, 77.3, "a19f9a", "a19f9a")
    m.cap([(-1.85, 7.95), (2.2, 7.95), (2.2, 11.05), (-1.85, 11.05)], 77.33, "3e4347")
    for south, north in ((-4.2, -.8), (6.1, 9.5)):
        slab(m, 15.0, south, 18.3, north, ROOF, 76.83, "aeb0b1")
    for a, b, c, d in ((-3.95, -.9, -1.25, .4), (-5.45, -3.0, -2.9, -1.65),
                       (-2.25, -3.0, .5, -1.65), (-4.05, -4.95, .55, -3.75)):
        slab(m, a, b, c, d, ROOF, 78.27, metal("8f9594"), "a3a8a6")
    if m.detail:
        slab(m, -7.5, -9.0, -6.5, .2, ROOF, 77.5, metal("979c9a"))
        slab(m, -18.0, .9, -15.6, 1.9, ROOF, 77.2, metal("9da2a1"))
        for x, y in ((-6.3, .3), (-7.0, -1.2), (-7.6, -3.2)):
            m.column(x, y, ROOF, .3, 2.6, metal("a7abaa"), 8)
        for x, y in ((9.2, -3.0), (9.2, -4.7)):
            m.column(x, y, ROOF, .5, .7, metal("8d9291"), 10)
        m.column(12.9, 11.1, ROOF, .22, 2.2, metal("9b9f9e"), 7)


def build(m):
    base(m)
    tower(m)
    rooftop(m)
