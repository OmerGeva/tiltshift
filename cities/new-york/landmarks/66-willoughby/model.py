"""A low red-brick shop and office infill with a patterned parapet.

Local +Y faces Willoughby Street. Taller neighbours cover both long sides and
half the rear, so only the street front and the roof carry detail.
"""
from art import brick, glass, metal, warm

PLACE = dict(name="66 Willoughby Street", at=[-73.9860427, 40.6920287], angle=-2.75,
             group="building", detail=62, view=[0, 5, 4.5, 20.3, 34, 145],
             anchor=[0, 7, 10.5], replace=[[0, 0, 3, 3]])

E, W, S, N = 5.72, -5.72, -9.04, 9.07   # just inside the party lines
ROOF, TOP = 8.01, 8.72                  # surveyed roof, estimated parapet
SILL, HEAD = 4.45, 6.45                 # upper window ribbon
BACK = -.2                              # glazing recess
RED = brick("a2604e")
COMMON = brick("94796c")                # plain rear and party walls
FRAME = metal("30343a")
STONE = "b9b2a5"

# Distance from the east party wall: start, end, occupied at night.
PANES = [(.85, 2.1, False), (2.1, 3.35, True), (3.35, 4.6, False),
         (5.0, 6.85, False), (6.85, 8.7, False), (8.7, 10.55, True)]


def span(w, a, b, z, top, tint, out=0.):
    w.panel((a+b)/2, z, b-a, top-z, tint, out)


def opening(m, w, a, b, z, top, tint):
    """Return the brick edges to the recessed glazing."""
    m.quad(w.pt(a, z, BACK), w.pt(a, z), w.pt(a, top), w.pt(a, top, BACK), tint)
    m.quad(w.pt(b, z), w.pt(b, z, BACK), w.pt(b, top, BACK), w.pt(b, top), tint)
    m.quad(w.pt(a, top), w.pt(b, top), w.pt(b, top, BACK), w.pt(a, top, BACK), tint)
    m.quad(w.pt(a, z, BACK), w.pt(b, z, BACK), w.pt(b, z), w.pt(a, z), STONE)


def upper(m, w):
    opening(m, w, .85, 10.55, SILL, HEAD, RED)
    for a, b, on in PANES:
        span(w, a, b, SILL, HEAD, (warm if on else glass)("dcb68c" if on else "53646e"), BACK)
    span(w, 4.6, 5.0, SILL, HEAD, FRAME, BACK)
    span(w, 4.6, 5.0, SILL, HEAD, FRAME, -.06)
    if m.detail:
        for a, b, _ in PANES:
            span(w, a, a+.09, SILL, HEAD, FRAME, -.13)
            span(w, b-.05, b, SILL, HEAD, FRAME, -.13)
            span(w, a, b, SILL+.5, SILL+.58, FRAME, -.12)    # low vent light
        span(w, .85, 10.55, HEAD-.09, HEAD, FRAME, -.11)
        span(w, .85, 10.55, SILL, SILL+.08, FRAME, -.11)
        w.box(5.7, SILL-.13, 9.9, .16, .13, STONE, .06)


def parapet(m, w):
    """Flush panel of crossed dark headers, framed by a soldier border."""
    a, b, z, top = .95, 10.45, 7.0, 7.98
    span(w, a, b, z, top, brick("8b5a4c"), .025)
    if m.detail:
        dark = "5f5557"
        for lo, hi in ((z, z+.07), (top-.07, top)):
            span(w, a, b, lo, hi, dark, .05)
        for lo in (a, b-.07):
            span(w, lo, lo+.07, z, top, dark, .05)
        n, rows = 25, 3
        dx, dz = (b-a-.14)/n, (top-z-.14)/rows
        for j in range(rows):
            for i in range(n):
                s, q = a+.07+dx*(i+.5), z+.07+dz*(j+.5)
                u, v = dx*.33, dz*.33
                m.quad(w.pt(s-u, q, .05), w.pt(s, q-v, .05),
                       w.pt(s+u, q, .05), w.pt(s, q+v, .05), dark)


def shops(m, w):
    # East unit: a door to the offices, then a shop beneath a red awning.
    opening(m, w, .35, 5.2, .08, 3.15, FRAME)
    span(w, .35, 1.5, .08, 3.15, FRAME, BACK)
    span(w, 1.5, 3.9, .55, 3.15, warm("e9c48c"), BACK)
    span(w, 1.5, 3.9, .08, .55, FRAME, BACK)
    span(w, 3.9, 5.2, .08, 3.15, glass("42525b"), BACK)
    p = [(.3, 3.75, .03), (5.25, 3.75, .03), (5.25, 3.0, 1.05), (.3, 3.0, 1.05)]
    red = "a83a34"
    a, b, c, d = [w.pt(*q) for q in p]
    m.quad(d, c, b, a, red)
    e, f = w.pt(.3, 2.72, 1.05), w.pt(5.25, 2.72, 1.05)
    m.quad(e, f, c, d, "95302c")
    for s, near, far, low in ((.3, a, d, e), (5.25, b, c, f)):
        base = w.pt(s, 2.72, .03)
        if s < 1:
            m.quad(base, low, far, near, red)
        else:
            m.quad(low, base, near, far, red)
    m.quad(w.pt(.3, 2.72, .03), w.pt(5.25, 2.72, .03), f, e, "762a28")

    # West unit: broad window, recessed door and a blank projecting fascia.
    opening(m, w, 5.6, 10.65, .08, 2.95, FRAME)
    span(w, 5.6, 6.95, .08, 2.95, glass("42525b"), BACK)
    span(w, 6.95, 10.65, .5, 2.95, warm("f0c98f"), BACK)
    span(w, 6.95, 10.65, .08, .5, FRAME, BACK)
    w.box(8.48, 3.36, 5.85, .3, .96, metal("363a40"), .16)
    if m.detail:
        for s in (.42, 1.5, 3.9, 5.13, 5.67, 6.95, 10.58):
            top = 3.15 if s < 5.4 else 2.95
            span(w, s-.06, s+.06, .08, top, FRAME, -.1)
        span(w, .56, 1.3, .3, 2.25, glass("4b5b63"), -.16)
        span(w, 3.9, 5.2, 2.3, 2.4, FRAME, -.12)
        span(w, 5.6, 6.95, 2.3, 2.4, FRAME, -.12)
        for s in (4.12, 5.84):
            span(w, s, s+.05, .95, 1.3, metal("c3c7c8"), -.08)
        span(w, 8.79, 8.85, .5, 2.95, FRAME, -.13)


def front(m):
    w = m.wall((E, N), (W, N))
    L = w.length
    # Brick is cut around each opening; every visible patch has one owner.
    span(w, 0, .35, -1.4, 3.15, RED)
    span(w, 5.2, 5.6, -1.4, 3.15, RED)
    span(w, 10.65, L, -1.4, 3.15, RED)
    span(w, 5.6, 10.65, 2.95, 3.15, RED)
    span(w, .35, 5.2, -1.4, .08, STONE)
    span(w, 5.6, 10.65, -1.4, .08, STONE)
    span(w, 0, L, 3.15, SILL, RED)
    span(w, 0, .85, SILL, HEAD, RED)
    span(w, 10.55, L, SILL, HEAD, RED)
    span(w, 0, L, HEAD, TOP, RED)
    shops(m, w)
    upper(m, w)
    parapet(m, w)


def roof(m):
    pale = "b9b9b3"
    m.quad((W, S, ROOF), (E, S, ROOF), (E, N-.32, ROOF), (W, N-.32, ROOF), pale)
    # Parapet back and coping. The front face belongs to front().
    m.quad((W, N-.32, ROOF), (E, N-.32, ROOF), (E, N-.32, TOP), (W, N-.32, TOP), "a08073")
    m.box(0, N-.15, TOP, E-W, .44, .09, STONE)
    # Kitchen exhaust, condensers and the white rear housing.
    grey, dark = metal("aeb4b5"), "5b6266"
    m.box(-2.2, -2.6, ROOF+.18, 1.35, 1.1, .85, grey)
    m.box(1.0, -5.1, ROOF, 1.0, 1.15, 1.25, "8a5b46", angle=.35)
    m.box(2.6, -7.3, ROOF+.15, 2.3, 1.5, 1.0, "e3e4e0", angle=.3)
    if not m.detail:
        return
    m.beam((.55, -5.6, ROOF+.75), (-.7, -7.0, ROOF+.5), .24, metal("93857a"), 6)
    m.column(1.0, -5.1, ROOF+1.25, .34, .5, metal("8d8f8c"), 10, cap=dark)
    m.column(-2.2, -2.6, ROOF+1.03, .4, .08, dark, 12)
    for x in (2.05, 3.1):
        m.column(x, -7.3+(x-2.6)*.31, ROOF+1.15, .36, .08, dark, 12)
    m.box(-4.0, -3.0, ROOF, .6, .75, .4, "c3c2bb")                # small hatch
    m.box(3.45, -.9, ROOF, .75, .55, .45, dark, top="8d9495")       # low vent
    m.box(4.55, 5.0, ROOF, .8, 1.7, .22, "a2796a")                 # patched curb
    m.column(-2.3, -5.6, ROOF, .15, .8, grey, 8)
    m.column(3.2, 7.4, ROOF, .13, .6, grey, 8)
    m.column(.15, 2.9, ROOF, .12, .5, grey, 8)
    # Membrane laps run between the party walls. A few are visibly patched.
    for y in (7.2, 5.6, 4.0, 2.4, .7, -1.0):
        m.box(0, y, ROOF, E-W-.3, .1, .025, "c0beb5", bottom=False)
    for x, y, width in ((1.2, 6.4, 3.0), (1.0, 4.8, 2.6), (-2.1, .0, 4.4)):
        m.box(x, y, ROOF, width, .13, .035, "918f88", bottom=False)


def build(m):
    corners = [(W, N), (W, S), (E, S), (E, N)]
    for a, b in zip(corners, corners[1:]):
        m.quad((*a, -1.4), (*b, -1.4), (*b, ROOF), (*a, ROOF), COMMON)
    # Close the short parapet returns above the roof.
    m.quad((W, N, ROOF), (W, N-.32, ROOF), (W, N-.32, TOP), (W, N, TOP), RED)
    m.quad((E, N-.32, ROOF), (E, N, ROOF), (E, N, TOP), (E, N-.32, TOP), RED)
    front(m)
    roof(m)
