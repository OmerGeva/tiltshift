"""NSCI Dome (Sardar Vallabhbhai Patel Indoor Stadium), Worli.

A metal sail vault on a square plan. Four arched rims shelter tilted glass
petals over four similar wings. Lala Lajpatrai Marg is on the negative Y side.
"""
from math import cos, pi

from art import ashlar, glass, metal, warm

PLACE = dict(
    name="NSCI Dome", at=[72.81563529, 18.98648171], angle=-66.33,
    group="attraction", view=[0, 0, 9, 17.8, 58, 42], detail=110,
    replace=[[(-51.5, -60), (51.5, -60), (68.3, -50.3), (68.3, 50.3),
              (51.5, 60), (-51.5, 60), (-68.3, 50.3), (-68.3, -50.3)]],
    lot=dict(ground=[(-52, -61), (52, -61), (69.3, -51), (69.3, 51),
                     (52, 61), (-52, 61), (-69.3, 51), (-69.3, -51)], surface="plaza"),
)

ROOF = "c9bfae"
SEAM = "aba292"
RIM = metal("ddd8ce")
SOFFIT = "a9a59d"
WHITE = metal("dedcd6")
DECK = "b9b3a8"
STONE = ashlar("c3c4c1")
BLUE = glass("235f88")
DEEP = glass("1d4768")
TEAL = glass("3d9ba8")
DARK = glass("27333b")
LAMP = warm("3d9ba8")
ROOM = warm("235f88")
STEEL = metal("cfdadb")

# Half length and outer line of each wing, by outward normal.
SIDES = [((0, -1), 50.5, 59.5), ((1, 0), 49.5, 68), ((0, 1), 50.5, 59.5), ((-1, 0), 49.5, 68)]
GRADE, SILL, HEAD, CORNICE, EAVE = 0, 4.2, 11.4, 12.2, 13.5
HALF = 42                       # vault, corner to center line


def vault(u, v):
    return (HALF*u*(1+.17*(1-v*v)), HALF*v*(1+.17*(1-u*u)),
            26-2*(u*u+v*v)-7.5*u*u*v*v)


def roof(m):
    n = 20 if m.detail else 10
    g = [-1+2*i/n for i in range(n+1)]
    for a, b in zip(g, g[1:]):
        for c, d in zip(g, g[1:]):
            m.quad(vault(a, c), vault(b, c), vault(b, d), vault(a, d), ROOF)
    if m.detail:
        # Seams run toward the marg, following the curve of the vault.
        for i in range(1, 24):
            u = -1+i/12
            path = [vault(u, v) for v in g[::2]]
            for (x, y, z), (a, b, c) in zip(path, path[1:]):
                m.wire((x, y, z+.12), (a, b, c+.12), .045, SEAM)


def petal(m, at):
    """The deep pale rim, its soffit and the leaning glass below it."""
    n = 20 if m.detail else 10

    def line(t, inset, drop):
        _, o, z = vault(t, 1)
        return at(HALF*t, o-inset, max(z-drop, 12.2))

    def glazing(t, k):
        o = HALF*(1+.17*(1-t*t))
        head = max(vault(t, 1)[2]-1.5, 12.2)
        return at(HALF*t, o-3.4+2.2*k+.9*(1-t*t)*cos(pi*(k-.5)), 12.2+(head-12.2)*k)

    rows = 3 if m.detail else 1
    for i in range(n):
        a, b = -1+2*i/n, -1+2*(i+1)/n
        m.quad(line(a, 0, 1.5), line(b, 0, 1.5), line(b, 0, 0), line(a, 0, 0), RIM)
        m.quad(line(a, 1.4, 1.5), line(b, 1.4, 1.5), line(b, 0, 1.5), line(a, 0, 1.5), SOFFIT)
        for j in range(rows):
            p, q = j/rows, (j+1)/rows
            m.quad(glazing(a, p), glazing(b, p), glazing(b, q), glazing(a, q), DEEP)
        if m.detail and 0 < i:
            for j in range(rows):
                m.wire(glazing(a, j/rows), glazing(a, (j+1)/rows), .06, STEEL)
    if m.detail:
        for j in (1, 2):
            for i in range(1, n-1):
                m.wire(glazing(-1+2*i/n, j/3), glazing(-1+2*(i+1)/n, j/3), .05, STEEL)


def wing(m, at, half, line, side):
    def skin(s, z, lift=0):
        # The glass leans outward toward the eave.
        return at(s, line-3.8+2.4*(z-SILL)/(HEAD-SILL)+lift, z)

    def panel(a, b, z, h, tint, lift):
        m.quad(skin(a, z, lift), skin(b, z, lift), skin(b, z+h, lift), skin(a, z+h, lift), tint)

    def slab(a, b, o0, o1, z, h, tint):
        """A bar along the wall, open only where another face hides it."""
        p = [(a, o1), (b, o1), (b, o0), (a, o0)]
        for (s, o), (t, q) in zip(p, p[1:]+p[:1]):
            m.quad(at(s, o, z), at(t, q, z), at(t, q, z+h), at(s, o, z+h), tint)
        m.quad(*[at(s, o, z+h) for s, o in p], tint)
        m.quad(*[at(s, o, z) for s, o in p[::-1]], tint)

    for hand in (-1, 1):
        a, b = (12, half) if hand > 0 else (-half, -12)
        m.quad(at(a, line-5, 0), at(b, line-5, 0), at(b, line-5, 3.6), at(a, line-5, 3.6), DARK)
        slab(a, b, line-5.2, line-3.4, 3.6, .6, WHITE)
        panel(a, b, SILL, HEAD-SILL, BLUE, 0)
        slab(a, b, line-5, line-1, HEAD, CORNICE-HEAD, WHITE)
        # The roof edge floats on short posts and ends just past the wing.
        e, f = (13.5, half+.5) if hand > 0 else (-half-.5, -13.5)
        slab(e, f, line-2.6, line, EAVE, .55, RIM)
        for i in range(7 if m.detail else 4):
            s = hand*(17+(half-18)*i/(6 if m.detail else 3))
            slab(s-.25, s+.25, line-2, line-1.5, CORNICE, EAVE-CORNICE, WHITE)
        # Return walls close the outer end of the overhanging glass.
        s = hand*half
        ring = [at(s, line-9, SILL), skin(s, SILL), skin(s, HEAD), at(s, line-9, HEAD)]
        m.quad(*(ring if hand < 0 else ring[::-1]), BLUE)
        bays = 12
        width = (half-17)/bays
        for i in range(bays):
            for j in range(2):
                if (i*7+j*5+side*3+(hand > 0)*4) % 11 < 2:
                    s = hand*(17+(i+.5)*width)
                    panel(s-width*.38, s+width*.38, SILL+.7+3.6*j, 2.1, ROOM, .06)
        if m.detail:
            for i in range(bays+1):
                s = hand*(17+i*width)
                m.wire(skin(s, SILL, .05), skin(s, HEAD, .05), .045, STEEL)
        for z in ((7.5, 9.7) if m.detail else (9.7,)):
            panel(a, b, z, .16, WHITE, .1)

        # Battered stone pier beside the entrance.
        x0, x1, y0, y1 = 11.2, 17, 8.8, 14.6
        foot = [(x0, line-.4), (x1, line-.4), (x1, line-7), (x0, line-7)]
        head = [(y0, line-1.6), (y1, line-1.6), (y1, line-7), (y0, line-7)]
        if hand < 0:
            foot = [(-s, o) for s, o in foot][::-1]
            head = [(-s, o) for s, o in head][::-1]
        for i in range(4):
            j = (i+1) % 4
            m.quad(at(*foot[i], 0), at(*foot[j], 0), at(*head[j], 14.1), at(*head[i], 14.1), STONE)
        m.quad(*[at(*p, 14.1) for p in head], STONE)
        if m.detail:
            for z in (4.4, 7.6, 10.8):
                k = z/14.1
                p = hand*(x0+(y0-x0)*k+1.2)
                slab(p-2.1, p+2.1, line-1.6, line+.1-1.2*k, z, .28, STEEL)

    # Teal entrance bay with a rolled glass head.
    bay = 7.7
    out = line+.4
    profile = [(out, 0), (out, 10.6), (out-.6, 12.1), (out-2.2, 13), (out-7, 13.4)]
    m.quad(at(-11.2, line-3, 0), at(11.2, line-3, 0), at(11.2, line-3, 13), at(-11.2, line-3, 13), DEEP)
    for (o, z), (p, q) in zip(profile, profile[1:]):
        m.quad(at(-bay, o, z), at(bay, o, z), at(bay, p, q), at(-bay, p, q), TEAL)
    for hand in (-1, 1):
        s = hand*bay
        hub = at(s, out-7, 0)
        for p, q in zip(profile, profile[1:]):
            t = (at(s, *p), at(s, *q), hub)
            m.tri(*(t if hand < 0 else t[::-1]), TEAL)
    for i in range(6):
        for j in range(4):
            if (i*5+j*7+side*2) % 9 < 3 and (j or i in (0, 5)):
                s = -bay+(i+.5)*2*bay/6
                m.quad(*[at(s+x, out+.06, 2.65*j+z) for x, z in ((-1.1, .3), (1.1, .3), (1.1, 2.35), (-1.1, 2.35))], LAMP)
    if m.detail:
        for i in range(7):
            s = -bay+i*2*bay/6
            for (o, z), (p, q) in zip(profile[:4], profile[1:4]):
                m.wire(at(s, o+.09, z), at(s, p+.09, q), .075, STEEL)
        for z in (2.65, 5.3, 7.95, 10.6):
            m.wire(at(-bay, out+.09, z), at(bay, out+.09, z), .075, STEEL)
    m.quad(at(-3.6, out+.1, 0), at(3.6, out+.1, 0), at(3.6, out+.1, 3.7), at(-3.6, out+.1, 3.7), DARK)
    slab(-4.4, 4.4, out+.1, out+2.5, 4.5, 1.1, RIM)
    for s in (-3.9, 3.9):
        slab(s-.25, s+.25, out+1.8, out+2.3, 0, 4.5, STEEL)


def build(m):
    # Shared lower roof, cut on the diagonal at each corner.
    body = [(-50.5, -54.5), (50.5, -54.5), (63, -49.5), (63, 49.5),
            (50.5, 54.5), (-50.5, 54.5), (-63, 49.5), (-63, -49.5)]
    m.prism(body, 0, CORNICE, WHITE, DECK)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*51, y*45.5, CORNICE, 13, 10, .9, WHITE, bottom=False)
    if m.detail:
        # Panel joints on the plain corner walls.
        for i in (1, 3, 5, 7):
            w = m.wall(body[i], body[(i+1) % 8])
            for z in (3.6, 7.8):
                m.wire(w.pt(0, z, .05), w.pt(w.length, z, .05), .05, SOFFIT)
    roof(m)
    for side, ((nx, ny), half, line) in enumerate(SIDES):
        def at(s, o, z, nx=nx, ny=ny):
            return (nx*o-ny*s, ny*o+nx*s, z)
        petal(m, at)
        wing(m, at, half, line, side)
