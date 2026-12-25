"""Icon Brickell Tower 1. Two joined slabs in stacked white frames.

+X east, +Y north, metres above the 1.1 m survey grade. The taller bar runs
northeast to the river mouth. The lower bar runs west behind the hotel deck.
"""
from zlib import crc32

from art import clear_glass, glass, metal, warm

# Corners run counterclockwise: west, south, east, north.
A, B, C, D = (-16.9, -17.7), (8.9, -28.7), (41.5, 13.75), (17.1, 25.65)
# West bar: southwest, southeast, then the northwest corner.
P, Q, S = (-44.6, -32.5), (4.0, -31.0), (-41.65, -6.7)
JOIN = (-7.55, -5.62)   # north face meets the taller bar
HEEL = (4.0, -26.6)     # east end meets the taller bar

PLACE = dict(
    name="Icon Brickell Tower 1",
    at=[-80.1886, 25.7691],
    angle=0,
    view=[-1, -3, 92, 17.45, 60, 222],
    replace=[[P, Q, HEEL, B, C, D, JOIN, S]],
    lot=dict(
        surface="plaza",
        ground=[(-45.9, -33.6), (4.9, -32.1), (9.5, -30.2), (43.0, 13.4),
                (42.3, 14.6), (16.8, 27.1), (-8.1, -4.6), (-42.6, -5.6)],
    ),
)

WHITE = "e9ebe8"
EDGE = "e0e4e2"
WALL = "c3c9ca"
SHADE = "8d979c"
ROOF = "c9cac5"
PANE = glass("34495a")
DEEP = glass("2a3b49")
RAIL = glass("8ea5af")
FINE = "a9b4b9"

BASE = 11.8
LEVELS = [14.5, 17.5, 20.4, 23.3, 26.3, 29.3, 32.3, 35.2, 38.1, 41.1, 44.2, 48.1,
          51.0, 54.0, 57.0, 60.0, 63.0, 66.1, 71.1, 73.8, 76.8, 79.7, 82.7, 85.9,
          90.8, 93.5, 96.5, 99.5, 102.5, 105.4, 108.3, 111.3, 114.2, 117.2, 120.2,
          123.2, 126.3, 131.2, 133.9, 137.0, 140.0, 143.0, 145.9, 148.8, 151.8,
          154.8, 157.8, 160.8, 164.0, 167.0, 169.9, 172.8, 175.8, 179.2]
EAST_ROOF, EAST_TOP = 183.2, 187.0
WEST_ROOF, WEST_TOP = 164.0, 170.3


def cross(p, u, q, v):
    d = u[0]*v[1]-u[1]*v[0]
    t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/d
    return p[0]+u[0]*t, p[1]+u[1]*t


def inset(ring, depths):
    """Move every side of a convex ring inward by its own depth."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        lines.append(((a[0]-dy/n*depths[i], a[1]+dx/n*depths[i]), (dx, dy)))
    return [cross(*lines[i-1], *lines[i]) for i in range(len(ring))]


def ledge(w, a, b, z, h, back, front, tint, ends=False):
    """A horizontal strip. The hidden rear is left out."""
    m = w.model
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, z+h, front), w.pt(a, z+h, front), tint)
    if m.detail:
        m.quad(w.pt(a, z+h, front), w.pt(b, z+h, front), w.pt(b, z+h, back), w.pt(a, z+h, back), tint)
        m.quad(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, front), w.pt(a, z, front), tint)
    if ends:
        m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, z+h, front), w.pt(a, z+h, back), tint)
        m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, z+h, back), w.pt(b, z+h, front), tint)


def post(w, s, z, top, width, back, front, tint):
    m = w.model
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z, front), w.pt(b, z, front), w.pt(b, top, front), w.pt(a, top, front), tint)
    m.quad(w.pt(a, z, back), w.pt(a, z, front), w.pt(a, top, front), w.pt(a, top, back), tint)
    m.quad(w.pt(b, z, front), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, front), tint)


def spans(lo, hi):
    zs = [BASE]+LEVELS
    return [(i, a, b) for i, (a, b) in enumerate(zip(zs, zs[1:])) if a > lo-.1 and b < hi+.1]


def rooms(w, key, bays, lo, hi, out, gap):
    """Scattered occupied rooms, identical at both levels of detail."""
    for i, z, top in spans(lo, hi):
        for j, (a, b) in enumerate(zip(bays, bays[1:])):
            n = max(1, round((b-a)/4.4))
            size = (b-a-.9)/n
            for k in range(n):
                r = crc32(f"{key}/{i}/{j}/{k}".encode())
                if r % 100 >= 24:
                    continue
                width = size*(.42 if r >> 8 & 1 else .68)
                shift = ((r >> 10 & 3)-1.5)*size*.08
                tint = ("4b5964", "50616c", "5b625f")[(r >> 12) % 3]
                w.panel(a+.45+size*(k+.5)+shift, z+.38, width,
                        min(top-z, 3.1)-gap, warm(tint), out)


def frame(w, tiers, bays, wide=.62):
    """White tier frames at the outer line, separated by recessed floors."""
    for lo, hi in tiers:
        ledge(w, 0, w.length, lo-.3, .75, -1.7, 0, WHITE)
        ledge(w, 0, w.length, hi-.4, .75, -1.7, 0, WHITE)
        for s in bays[1:-1]:
            post(w, s, lo+.45, hi-.4, wide, -1.9, -.02, WHITE)


def balconies(w, key, bays, tiers, top, bow=0.):
    """Deep balcony slabs with glass rails between full-height fins."""
    m = w.model
    lo = tiers[0][0]
    for i, z, _ in spans(lo, top):
        band = not any(a-.1 <= z < b-.1 for a, b in tiers)
        if band or z <= lo+.1:
            continue
        starts = any(abs(z-a) < .1 for a, _ in tiers)
        if starts:
            continue
        if not m.detail:
            ledge(w, .3, w.length-.3, z-.2, .62, -1.8, -.28, EDGE)
            continue
        for a, b in zip(bays, bays[1:]):
            a, b = a+.3, b-.3
            if bow and b-a > 7:
                cuts = [(a, -.62), (a+(b-a)*.3, -.62+bow), (a+(b-a)*.7, -.62+bow), (b, -.62)]
            else:
                cuts = [(a, -.3), (b, -.3)]
            for (s, o), (t, q) in zip(cuts, cuts[1:]):
                m.quad(w.pt(s, z-.2, o), w.pt(t, z-.2, q), w.pt(t, z+.12, q), w.pt(s, z+.12, o), EDGE)
                m.quad(w.pt(s, z+.12, o), w.pt(t, z+.12, q), w.pt(t, z+1.05, q), w.pt(s, z+1.05, o), RAIL)
                m.quad(w.pt(s, z-.2, -1.8), w.pt(t, z-.2, -1.8), w.pt(t, z-.2, q), w.pt(s, z-.2, o), SHADE)
                m.quad(w.pt(s, z+.12, o), w.pt(t, z+.12, q), w.pt(t, z+.12, -1.8), w.pt(s, z+.12, -1.8), EDGE)
    if m.detail:
        for a, b in zip(bays, bays[1:]):
            n = max(2, round((b-a)/2.2))
            for k in range(1, n):
                for p, q in tiers:
                    w.panel(a+(b-a)*k/n, p+.4, .2 if k % 2 else .55, q-p-.8, FINE if k % 2 else WALL, -1.74)
    rooms(w, key, bays, lo, top, -1.69, .75)


def curtainwall(w, key, bays, tiers, top, phase=0):
    """Flush glazing with a fine grid and staggered white crossbars."""
    m = w.model
    lo = tiers[0][0]
    rooms(w, key, bays, lo, top, -.27, .7)
    for j, (a, b) in enumerate(zip(bays, bays[1:])):
        for i, z, _ in spans(lo, top):
            if not any(p+.1 < z < q-.1 for p, q in tiers):
                continue
            major = (i+j*2+phase) % 4 == 0
            if major:
                ledge(w, a+.2, b-.2, z-.17, .34, -.3, -.08, WHITE)
            elif m.detail:
                w.panel((a+b)/2, z-.09, b-a-.4, .18, FINE, -.2)
        if m.detail:
            n = round((b-a)/1.45)
            for k in range(1, n):
                for p, q in tiers:
                    w.panel(a+(b-a)*k/n, p+.4, .12 if k % 3 else .24, q-p-.8, FINE, -.17)


def crown(w, bays, roof, top, solid, deep):
    """Open top storey, with glass screens and a wide flat rim above."""
    m = w.model
    for s in bays[1:-1]:
        post(w, s, roof+.35, top-.7, .62, -1.9, -.02, WHITE)
    back = -deep-.03
    for a, b in zip(bays, bays[1:]):
        s, width = (a+b)/2, b-a-.62
        w.panel(s, solid, width, top-.75-solid, clear_glass("9fb9c4"), back+.1)
        n = max(2, round(width/(1.7 if m.detail else 4.5)))
        for k in range(1, n):
            w.panel(a+(b-a)*k/n, roof+.4, .2, top-1.1-roof, WHITE, back+.18)
        w.panel(s, (roof+top)/2-.12, width, .24, WHITE, back+.19)


def rim(m, outer, inner, top):
    m.cap(outer, top, WHITE, [inner[::-1]])
    m.sides(outer, top-.75, outer, top, WHITE)
    m.sides(inner[::-1], top-.75, inner[::-1], top, WHITE)
    under = [(outer[i], outer[(i+1) % len(outer)], inner[(i+1) % len(outer)], inner[i])
             for i in range(len(outer))]
    for a, b, c, d in under:
        z = top-.75
        m.quad((*b, z), (*a, z), (*d, z), (*c, z), WHITE)


def corner(m, p, u, v, tiers, top):
    """Square corner fin that stops at each recessed floor."""
    n = (u[0]**2+u[1]**2)**.5
    k = (v[0]**2+v[1]**2)**.5
    u = u[0]/n*.7, u[1]/n*.7
    v = v[0]/k*.7, v[1]/k*.7
    ring = [p, (p[0]+u[0], p[1]+u[1]), (p[0]+u[0]+v[0], p[1]+u[1]+v[1]), (p[0]+v[0], p[1]+v[1])]
    for i, (lo, hi) in enumerate(tiers):
        m.sides(ring, lo+.45, ring, top-.7 if i == len(tiers)-1 else hi-.4, WHITE)


def east_bar(m):
    ring = [A, B, C, D]
    tiers = [(BASE, 66.1), (71.1, 126.3), (131.2, 179.2)]
    deep = [.35, 1.8, .35, 1.8]
    core = inset(ring, deep)
    slim = inset(ring, [1.4, 2.1, 1.4, 2.1])
    for lo, hi in tiers:
        m.prism(core, lo, hi, PANE, cap=False)
    for lo, hi in ((66.1, 71.1), (126.3, 131.2)):
        m.prism(slim, lo, hi, DEEP, cap=False)
        for w in m.walls(slim):
            w.panel(w.length/2, lo+2.2, w.length, .5, WALL, .06)
            if m.detail:
                w.row(max(4, round(w.length/3)), lo+.4, 4.2, .3, WALL, 0, .09)
        m.cap(ring, lo+.35, WHITE)
        m.cap(ring[::-1], hi-.3, SHADE)
    m.prism(core, 179.2, EAST_ROOF, DEEP, cap=False)

    southwest, southeast, northeast, northwest = m.walls(ring)
    long = [0, 8.4, 21.7, 35.2, southeast.length]
    ends = [0, 10.1, northeast.length]
    river = [0, 13.3, 21.8, 30.7, 39.9, northwest.length]
    neck = [0, 11.4, 20.5, southwest.length]
    frame(southeast, tiers, long)
    balconies(southeast, "se", long, tiers, 179.2, .5)
    frame(northeast, tiers, ends, .5)
    curtainwall(northeast, "ne", ends, tiers, 179.2)
    # The west bar hides the rest of this face below its own crown.
    frame(northwest, tiers, river)
    balconies(northwest, "nw", river, tiers, 179.2)
    upper = [(164.0, 179.2)]
    ledge(southwest, 0, southwest.length, 178.8, .75, -.4, 0, WHITE)
    for s in neck[1:-1]:
        post(southwest, s, 164, 178.8, .5, -.4, -.02, WHITE)
    curtainwall(southwest, "sw", neck, upper, 179.2)
    # The short heel left open beside the west bar.
    heel = m.wall((4.6, -26.86), B)
    for i, z, _ in spans(BASE, 164):
        if z > 12:
            heel.panel(heel.length/2, z-.15, heel.length, .3, EDGE, -.05)
    # A lit stair climbs beside the first broad bay in the night photograph.
    for i, z, top in spans(BASE, 179.2):
        northwest.panel(24.2, z+.3, 1.5, min(top-z, 3)-.75, warm("5c6152"), -.1)

    for p, q, r in ((A, B, D), (B, C, A), (C, D, B), (D, A, C)):
        corner(m, p, (q[0]-p[0], q[1]-p[1]), (r[0]-p[0], r[1]-p[1]), tiers, EAST_TOP)
    for w, bays, d in ((southwest, neck, .35), (southeast, long, 1.8),
                       (northeast, ends, .35), (northwest, river, 1.8)):
        crown(w, bays, 179.2, EAST_TOP, EAST_ROOF, d)
    rim(m, ring, inset(ring, [2.4]*4), EAST_TOP)

    # Main roof, then the equipment levels read from the 2023 survey.
    m.cap(core, EAST_ROOF, ROOF)
    m.prism([(-4.4, -7.1), (2.4, -12.1), (13.1, 1.4), (6.6, 7.1)], EAST_ROOF, 186.45, WALL, cap=ROOF)
    pit = [(-10.5, -16.4), (-3.4, -20.4), (.9, -14.6), (-5.1, -9.6)]
    m.prism(pit, EAST_ROOF, 185.9, "b4b1a8", cap="a9a69d")
    for x, y in ((-7.4, -15.9), (-3.4, -17.6), (-4.9, -12.3), (-1.4, -14.7)):
        m.column(x, y, 185.9, 1.55, .45, "bdb9af", 12 if m.detail else 6, cap="4c5558")
    for x, y in ((1.2, -3.2), (3.4, -2.2), (6.9, -1.2), (.9, -5.4)):
        m.box(x, y, 186.45, .8, .8, 2.6, SHADE, .93)
    m.box(4.7, -20.6, EAST_ROOF, 7.6, 2.4, 1.5, EDGE, -.42)
    m.beam((7.4, 8.1, 184.6), (16.0, 2.6, 184.6), 1.3, metal("c8ccca"), 6)
    if m.detail:
        m.rail([(14.2, 6.2, 184.4), (19, 2.8, 184.4), (18, -1.9, 184.4), (12.8, -6, 184.4)],
               .75, metal("c8ccca"), 6)
        m.cap([(-1.6, -20.9), (6.6, -24.7), (10, -20), (2.5, -14.6)], EAST_ROOF+.06, "7b8486")
        for w in (m.wall((34.9, 13.4), (26.4, 2.6)), m.wall((24.3, 2.4), (19.1, -7.0)),
                  m.wall((18.6, 22), (13.4, 13.6))):
            w.box(w.length/2, EAST_ROOF, w.length, 2.6, .12, "5d676b")
            w.row(6, EAST_ROOF+.12, .8, 1.1, SHADE, .5, 0)


def west_bar(m):
    tiers = [(BASE, 85.9), (90.8, 164.0)]
    ring = [P, Q, (4, -16), (-2.5, -5.46), S]
    core = inset(ring, [1.8, .5, 0, 1.8, .35])
    slim = inset(ring, [2.1, 1.2, 0, 2.1, 1.4])
    for lo, hi in tiers:
        m.prism(core, lo, hi, PANE, cap=False)
    m.prism(slim, 85.9, 90.8, DEEP, cap=False)
    m.cap(ring, 86.25, WHITE)
    m.cap(ring[::-1], 90.5, SHADE)
    south, north, west = m.wall(P, Q), m.wall(JOIN, S), m.wall(S, P)
    deck = [0, 9.4, 19.4, 29.4, 39.4, south.length]
    river = [0, 3.0, 8.5, 17.1, 25.7, north.length]
    ends = [0, 15.4, west.length]
    for w in (m.wall(slim[0], slim[1]), m.wall(slim[4], slim[0]), m.wall(slim[3], slim[4])):
        w.panel(w.length/2, 88.1, w.length, .5, WALL, .06)
        if m.detail:
            w.row(round(w.length/3), 86.3, 4.2, .3, WALL, 0, .09)
    frame(south, tiers, deck)
    balconies(south, "ws", deck, tiers, 164.0)
    frame(north, tiers, river)
    balconies(north, "wn", river, tiers, 164.0)
    frame(west, tiers, ends, .5)
    curtainwall(west, "ww", ends, tiers, 164.0, 1)
    end = m.wall(Q, HEEL)
    for lo, hi in tiers:
        end.panel(end.length/2, lo, 1.5, hi-lo, WALL, -.4)
    for i, z, _ in spans(BASE, 164):
        end.panel(end.length/2, z-.15, end.length, .32, EDGE, -.35)
    for lo, hi in tiers:
        for z in (lo-.3, hi-.4):
            ledge(end, 0, end.length, z, .75, -.5, 0, WHITE)
    corner(m, P, (Q[0]-P[0], Q[1]-P[1]), (S[0]-P[0], S[1]-P[1]), tiers, WEST_TOP)
    corner(m, S, (P[0]-S[0], P[1]-S[1]), (JOIN[0]-S[0], JOIN[1]-S[1]), tiers, WEST_TOP)
    corner(m, Q, (0, 1), (-1, -.03), tiers, WEST_TOP)
    for w, bays, d in ((south, deck, 1.8), (north, river, 1.8), (west, ends, .35)):
        crown(w, bays, WEST_ROOF, WEST_TOP, WEST_ROOF+.4, d)
    # The rim stops inside the taller bar.
    rim(m, ring, inset(ring, [2.8, 2.4, 2.4, 2.8, 2.8]), WEST_TOP)
    m.cap(core, WEST_ROOF, ROOF)
    m.box(-26.95, -24.5, WEST_ROOF, 8.9, 11.8, 7.9, WALL, .034, ROOF)
    m.box(-30, -15.3, WEST_ROOF, 4, 6.6, 5.7, EDGE, .034)
    m.box(-28.5, -12, WEST_ROOF, 9, 2.6, 4, WALL, .034)
    m.box(-14.6, -19.6, WEST_ROOF, 15, 1.9, 2.2, EDGE, -.05)


def base(m):
    """Two glazed storeys above the pavement, open under the river end."""
    east = inset([A, B, C, D], [.8]*4)
    west = inset([P, Q, (4, -16), (-2.5, -5.46), S], [.8, .8, 0, .8, .8])
    m.prism(east, 5.0, BASE, WALL, cap=False)
    m.cap(east[::-1], 5.0, SHADE)
    m.prism(west, 0, BASE, WALL, cap=False)
    # Shaded lobby set back from the river end, behind white piers.
    m.prism(inset([A, B, C, D], [1, 2.6, 8.5, 2.6]), 0, 5, glass("42535c"), cap=False)
    m.cap([A, B, C, D][::-1], BASE-.3, SHADE)
    m.cap([P, Q, (4, -16), (-2.5, -5.46), S][::-1], BASE-.3, SHADE)
    _, southeast, northeast, northwest = m.walls(east)
    for w, marks in ((northeast, (1, 9, 17.2, northeast.length-1)),
                     (southeast, (11, 21, 31, 41)), (northwest, (10, 20, 30))):
        for s in marks:
            w.box(s, 0, 1, 1, 5, EDGE, -.6)
    northeast.panel(northeast.length/2, 5.3, northeast.length-.6, 6.1, PANE, .04)
    for w, a, b in ((northwest, 0, 9.5), (southeast, southeast.length-9.5, southeast.length)):
        w.panel((a+b)/2, 5.3, b-a-.6, 6.1, PANE, .04)
    for s, width in ((15.5, 5), (24.5, 2.6), (32.5, 5)):
        for z in (5.7, 8.8):
            northwest.panel(s, z, width, 2.3, PANE, .04)
    north = m.wall(west[3], west[4])
    for s in (14, 23, 32):
        for z in (5.7, 8.8):
            north.panel(s, z, 5, 2.3, PANE, .04)
        north.panel(s, .3, 5.4, 3.9, glass("42535c"), .04)
    # Tall entrance glazing tucked into the angle between the two bars.
    northwest.panel(36.8, .3, 3.2, 10.8, warm("a89a4a"), .05)
    street = m.wall(west[4], west[0])
    for z in (.4, 5.7, 8.8):
        street.panel(street.length/2, z, street.length-3, 2.4 if z > 1 else 4, PANE, .04)
    if m.detail:
        for w in (northeast, street):
            w.row(9, 5.3, 6.1, .22, WHITE, 0, .08)
            w.panel(w.length/2, 8.3, w.length-.6, .3, WHITE, .1)
    for s in (5, 14, 22):
        northeast.model.light(*northeast.xy(s, -3), 3.6, 7, "ffd3a0")


def build(m):
    base(m)
    west_bar(m)
    east_bar(m)
