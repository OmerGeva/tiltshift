"""BFI IMAX, Waterloo, London. A blank drum behind a frameless glass cylinder.

Local zero is road level around the traffic island. The foyer and walks lie
below it, out of sight behind the planted bank, and are not modelled.
"""
from math import cos, sin, tau
from art import circle, clear_glass, glass, leaf, lit, metal, standing_seam, washed

TUBES = 40                 # published count, one every nine degrees
GLASS_R = 22.05            # just inside the 22.26 m circle fitted to the OS shape
DRUM_R = 19.16             # published 120.4 m wrap / 2 pi
DECK = 2.6                 # estimate
WRAP = (2.9, 17.3)         # published height of 14.4 m on an estimated base
EAVES = 20.2               # estimate
CROWN = 22.7               # estimate
ROWS = [DECK + 2.6*i for i in range(7)] + [EAVES]

PLACE = dict(name="BFI IMAX", at=[-0.11364823, 51.50483434], angle=0,
             group="attraction", view=[0, 0, 9.5, 18.35, 60, 24], detail=52,
             replace=[circle(0, 0, 22.26, 40)],
             lot=dict(ground=circle(0, 0, 26.7, 40), surface="plaza"))

PANE = clear_glass("a9cdd0")
JOINT = metal("6f8587")
STEEL = metal("87959a")
DARK = metal("3f494e")
BLANK = washed("a4b3b7")
UPPER = glass("3d4a51")
BLIND = washed("96a4a8")
RIM = metal("cbd2d3")
EDGE = metal("a7bfc1")
ROOF = standing_seam("8b949a")
GUTTER = "4c555b"
CONCRETE = "aaa69b"
UPLIGHT = lit("c3ecff")


def at(a, r, z):
    return r*cos(a), r*sin(a), z


def band(m, r, z, top, tint, n, upper=None):
    m.column(0, 0, z, r, top-z, tint, n, upper, cap=False)


def ledge(m, outer, inner, z, tint, n):
    """A flat ring seen from above."""
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad(at(a, inner, z), at(a, outer, z), at(b, outer, z), at(b, inner, z), tint)


def bank(m, n):
    band(m, 26.55, 0, .9, CONCRETE, n)
    ledge(m, 26.55, 26.2, .9, CONCRETE, n)
    greens = [leaf(c) for c in ("5c8048", "628750", "567a44")]
    profile = [(26.2, .9), (25.1, 1.75), (23.8, 2.3), (22.2, 2.45)] if m.detail else \
              [(26.2, .9), (24.5, 2.05), (22.2, 2.45)]

    def point(j, i):
        r, z = profile[j]
        i %= n
        # A little unevenness in the climbers, fixed at both edges.
        if m.detail and 0 < j < len(profile)-1:
            z += .19*sin(i*2.4+j) + .11*sin(i*5.3)
            r += .2*sin(i*1.7+j*2)
        return at(tau*i/n, r, z)
    for j in range(len(profile)-1):
        for i in range(n):
            m.quad(point(j, i), point(j, i+1), point(j+1, i+1), point(j+1, i),
                   greens[0])
    if m.detail:
        # Uneven clumps break up the slope and hang over the parapet.
        for i in range(126):
            a = tau*i/126 + .017*sin(i*7.1)
            r = (25.2, 24.3, 23.35)[i % 3] + .22*sin(i*3.7)
            z = (1.55, 2.0, 2.2)[i % 3]
            x, y, _ = at(a, r, 0)
            m.ellipsoid(x, y, z, 1.0+.15*sin(i*1.9), 1.75+.3*sin(i*2.3), .4+.08*sin(i*4.1),
                        greens[(i*i+i//4) % 3], 6, 4, a)


def drum(m, n):
    band(m, 22.26, 2.2, DECK, DARK, n)
    ledge(m, 22.26, DRUM_R, DECK, DARK, n)
    band(m, DRUM_R, DECK, WRAP[0], DARK, n)
    band(m, DRUM_R, *WRAP, BLANK, n)
    band(m, DRUM_R+.12, WRAP[1], WRAP[1]+.22, RIM, n)
    band(m, DRUM_R-.1, WRAP[1]+.22, EAVES, UPPER, n)
    # Plain blinds between the brackets, where the real drum carries a sign.
    for i in range(TUBES):
        a = tau*(i+.5)/TUBES
        w = .94/DRUM_R
        p = [at(a+s*w, DRUM_R+.06, z) for s, z in ((-1, 17.75), (1, 17.75), (1, 19.75), (-1, 19.75))]
        m.quad(*p, BLIND)


def roof(m, n):
    band(m, 19.75, EAVES-.1, EAVES+.45, RIM, n)
    ledge(m, 19.75, 19.2, EAVES+.45, RIM, n)
    ledge(m, 19.2, 18.5, EAVES+.4, GUTTER, n)
    profile = [(18.5, 20.6), (10.2, 21.72), (1.5, 22.55)]
    m.lathe(0, 0, profile, ROOF, n)
    m.column(0, 0, 22.45, 1.5, CROWN-22.45, RIM, 16 if m.detail else 8)


def screen(m):
    """Eighty panes round, seven high, on tubes hung from the eaves."""
    n = TUBES*2 if m.detail else TUBES
    band(m, GLASS_R, DECK, EAVES, PANE, n)
    # A slim solid edge keeps the top of the clear cylinder legible on the map.
    band(m, GLASS_R+.05, EAVES-.02, EAVES+.14, EDGE, n)
    ledge(m, GLASS_R+.05, GLASS_R-.12, EAVES+.14, EDGE, n)
    band(m, GLASS_R-.12, EAVES+.14, EAVES-.02, EDGE, n)
    ring = circle(0, 0, GLASS_R+.03, n)
    for z in ROWS[:-1] if m.detail else ROWS[:1]:
        for i in range(n):
            m.wire((*ring[i], z), (*ring[(i+1) % n], z), .024, JOINT)
    if m.detail:
        for x, y in ring:
            m.wire((x, y, DECK), (x, y, EAVES), .024, JOINT)
    for i in range(TUBES):
        a = tau*i/TUBES
        m.beam(at(a, 21.3, DECK), at(a, 21.3, EAVES-.15), .15, STEEL, 6 if m.detail else 3)
        # Gallows bracket: a level arm and a raking strut from the drum.
        m.beam(at(a, 19.5, EAVES-.12), at(a, 21.75, EAVES-.12), .13, STEEL, 4 if m.detail else 3)
        x, y, _ = at(a, 21.3, 0)
        m.box(x, y, DECK, .34, .34, .3, UPLIGHT, a, bottom=False)
        if m.detail:
            m.beam(at(a, DRUM_R, 17.7), at(a, 21.2, EAVES-.3), .14, STEEL, 4)
            for z in ROWS[1:-1]:
                for s in (-1, 1):
                    m.wire(at(a, 21.3, z-.18), at(a+s*tau/160, GLASS_R-.03, z), .035, STEEL)
            # Unlit projector housings on arms, halfway up the wall.
            m.wire(at(a, 21.2, 10.1), at(a, 20.2, 9.6), .05, DARK)
            x, y, _ = at(a, 20.05, 0)
            m.box(x, y, 9.4, .3, .8, .26, DARK, a)
    if m.detail:
        # Small hoods on the roof edge, one over every other tube.
        for i in range(0, TUBES, 2):
            a = tau*i/TUBES
            x, y, _ = at(a, 20.35, 0)
            m.box(x, y, EAVES+.1, .8, .95, .24, RIM, a)


def gantry(m):
    """The travelling maintenance ladder. Its parked position is arbitrary."""
    a = tau*52/360
    ca, sa = cos(a), sin(a)

    def p(r, t, z):
        return r*ca-t*sa, r*sa+t*ca, z
    top = 21.75
    size = .07 if m.detail else .1
    sides = 4 if m.detail else 3
    for t in (-.55, .55):
        for r in (22.75, 23.75):
            m.beam(p(r, t, DECK-.2), p(r, t, top), size, DARK, sides)
        for z in (top, top-.9):
            m.beam(p(23.75, t, z), p(18.7, t, z), size, DARK, sides)
        m.beam(p(18.7, t, 20.6), p(18.7, t, top), size, DARK, sides)
        steps = 12 if m.detail else 4
        h = (top-DECK)/steps
        for i in range(steps):
            z = DECK+i*h
            lo, hi = (22.75, 23.75) if i % 2 else (23.75, 22.75)
            m.beam(p(lo, t, z), p(hi, t, z+h), size*.6, DARK, 3)
        if m.detail:
            for i in range(4):
                r = 18.7+i
                m.beam(p(r, t, top-.9*(i % 2)), p(r+1, t, top-.9*((i+1) % 2)), size*.6, DARK, 3)
    if m.detail:
        for i in range(25):
            z = DECK+i*(top-DECK)/24
            m.beam(p(23.75, -.55, z), p(23.75, .55, z), .035, DARK, 3)
        for r in (18.7, 20.4, 22.1):
            m.beam(p(r, -.55, top), p(r, .55, top), .05, DARK, 3)
        x, y, _ = p(23.25, 0, 0)
        m.box(x, y, DECK-.25, 1.3, 1.5, .4, STEEL, a)


def build(m):
    n = TUBES*2 if m.detail else TUBES
    bank(m, n)
    drum(m, n)
    roof(m, n)
    screen(m)
    gantry(m)
    for i in range(0, TUBES, 2):
        m.light(*at(tau*i/TUBES, 20.6, DECK+.6), 3.1, "7fb4d0")
