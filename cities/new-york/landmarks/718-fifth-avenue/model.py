"""718 Fifth Avenue. Fifth is local east, West 56th Street is local north.

The two street walls are pierced in front of a dark glazed core, so every
opening has a real stone reveal. South and west are party walls.
"""
from math import cos, pi, sin, tau
from art import glass, metal, warm, window

PLACE = dict(name="718 Fifth Avenue", at=[-73.97486145, 40.76233406],
             angle=-28.94, group="building", detail=105,
             replace=[[0, 0, 29, 6.8]], view=[4, 0, 10, 19.72, 47, -108])

X, Y = 15.92, 3.91
STONE = "d9d1c3"
REVEAL = "bdb3a3"
EDGE = "e8e1d4"
SHADOW = "a0978a"
IRON = metal("2b2a31")
BRONZE = metal("a77d4c")
PANE = glass("33414f")
NAVY = "2b395a"
STEEL = metal("aeb2b3")
DECK, TOP = 20.2, 21.2
LEDGE = 6.28
PITCH, HEAD = 3.44, 9.08
PROUD = .1
DEEP = -.55


def sweep(m, path, paint, top=None):
    """Mitre an (outset, height) profile round the two street fronts."""
    def corner(p):
        o, z = p
        return (X+o, -Y, z), (X+o, Y+o, z), (-X, Y+o, z)
    for p, q in zip(path, path[1:]):
        a, b = corner(p), corner(q)
        tint = top if top and p[1] == q[1] and q[0] < p[0] else paint
        for i in (0, 1):
            m.quad(a[i], a[i+1], b[i+1], b[i], tint)
    # Close both ends where the profile stops at a neighbour.
    for p, q in zip(path[1:], path[2:]):
        a, b, c = corner(path[0]), corner(p), corner(q)
        m.tri(a[0], b[0], c[0], paint)
        m.tri(a[2], c[2], b[2], paint)


def arch_points(s, spring, r, n):
    return [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]


def arcade(m, w, openings, start=0):
    """Ground-floor wall. Each opening is (centre, outer r, inner r)."""
    spring, top, n = 4.2, 6.02, 12 if m.detail else 8
    # Both fronts stand slightly proud and meet at the street corner.
    edge, finish = start, w.length if start else w.length+PROUD
    for s, r, inner in openings:
        w.panel((edge+s-r)/2, 0, s-r-edge, top, STONE, PROUD)
        edge = s+r
        arc, back = arch_points(s, spring, r, n), arch_points(s, spring, inner, n)
        for (a, z), (b, h) in zip(arc, arc[1:]):
            m.quad(w.pt(b, h, PROUD), w.pt(a, z, PROUD),
                   w.pt(a, top, PROUD), w.pt(b, top, PROUD), STONE)
        front = [(s+r, 0)]+arc+[(s-r, 0)]
        rear = [(s+inner, 0)]+back+[(s-inner, 0)]
        for a, b, c, d in zip(front, front[1:], rear[1:], rear):
            m.quad(w.pt(*a, PROUD), w.pt(*b, PROUD),
                   w.pt(*c, DEEP), w.pt(*d, DEEP), REVEAL)
        if m.detail:
            # A slim archivolt in the same stone, not a bright outline.
            rim = arch_points(s, spring, r+.17, n)
            for a, b, c, d in zip(arc, arc[1:], rim[1:], rim):
                m.quad(w.pt(*b, PROUD+.05), w.pt(*a, PROUD+.05),
                       w.pt(*d, PROUD+.05), w.pt(*c, PROUD+.05), EDGE)
    w.panel((edge+finish)/2, 0, finish-edge, top, STONE, PROUD)

    # Impost course runs from pier to pier and stops at every arch.
    ends = [start]+[v for s, r, _ in openings for v in (s-r, s+r)]+[finish]
    for a, b in zip(ends[::2], ends[1::2]):
        for z, h, out in [(3.86, .1, .06), (3.96, .24, .13)]:
            w.box((a+b)/2, z, b-a, .2+out, h, EDGE, PROUD+out/2-.1)
        w.panel((a+b)/2, 0, b-a, .34, "77716a", PROUD+.03)


def upper(m, w, count, margin, floodlit=False):
    """Four storeys of openings, tall on the second floor."""
    pitch = (w.length-2*margin)/count
    centres = [margin+(i+.5)*pitch for i in range(count)]
    half = .56
    ends = [0]+[v for s in centres for v in (s-half, s+half)]+[w.length]
    for a, b in zip(ends[::2], ends[1::2]):
        w.panel((a+b)/2, LEDGE, b-a, DECK-LEDGE, STONE, 0)
    for i, s in enumerate(centres):
        base = LEDGE
        for j in range(4):
            head = HEAD+j*PITCH
            sill = LEDGE+.02 if j == 0 else head-2.12
            w.panel(s, base, 2*half, sill-base, STONE, 0)
            base = head
            for k in (-1, 1):
                a, b = (w.pt(s+k*half, sill, d) for d in (-.3, 0))
                c, d = (w.pt(s+k*half, head, d) for d in (0, -.3))
                m.quad(*((a, b, c, d) if k > 0 else (b, a, d, c)), REVEAL)
            m.quad(w.pt(s-half, sill, 0), w.pt(s+half, sill, 0),
                   w.pt(s+half, sill, -.3), w.pt(s-half, sill, -.3), EDGE)
            if (i*7+j*3+i*j+count) % 11 < 3:
                w.panel(s, sill, 2*half, head-sill, window("a39173"), -.27)
            awning(m, w, s, head)
            if m.detail:
                w.panel(s, sill, .055, head-sill, IRON, -.24)
                for k in (-1, 1):
                    w.panel(s+k*(half-.035), sill, .07, head-sill, IRON, -.24)
                if j == 0:
                    balcony(m, w, s, sill)
                else:
                    w.box(s, sill-.1, 1.24, .14, .1, EDGE, .05)
        w.panel(s, base, 2*half, DECK-base, STONE, 0)


def awning(m, w, s, head):
    """A plain sloping sheet on two open arms. No side cheeks or valance."""
    a, b, low = .67, .82, head-1.24
    top = [w.pt(s+k*a, head+.06, .05) for k in (-1, 1)]
    foot = [w.pt(s+k*a, low, b) for k in (-1, 1)]
    m.quad(foot[0], foot[1], top[1], top[0], NAVY)
    if m.detail:
        for k in (-1, 1):
            m.beam(w.pt(s+k*a, low, .02), w.pt(s+k*a, low, b), .022, IRON, 3)


def balcony(m, w, s, z):
    a, out = .62, .16
    for h in (.12, .96):
        w.box(s, z+h, 2*a, .045, .045, IRON, out)
    for k in (-1, 1):
        w.box(s+k*a, z, .045, .045, 1.02, IRON, out)
        m.beam(w.pt(s-k*a, z+.14, out), w.pt(s+k*a, z+.96, out), .015, IRON, 3)


def glazing(m, w, s, r, glow=0):
    """Bronze-dark frame just in front of the glass at the back of a reveal."""
    if glow:
        w.panel(s, .55, glow, 1.9, warm("deb788"), DEEP+.05)
    w.panel(s, 0, 2*r, .4, IRON, DEEP+.07)
    w.panel(s, 3.62, 2*r, .11, IRON, DEEP+.07)
    if m.detail:
        for k in (-1, 1):
            w.panel(s+k*(r-.06), .4, .12, 3.8, IRON, DEEP+.07)
        outer, inside = arch_points(s, 4.2, r, 12), arch_points(s, 4.2, r-.12, 12)
        for a, b, c, d in zip(outer, outer[1:], inside[1:], inside):
            m.quad(w.pt(*a, DEEP+.07), w.pt(*b, DEEP+.07),
                   w.pt(*c, DEEP+.07), w.pt(*d, DEEP+.07), IRON)


def entrance(m, w, s, r):
    w.arch(s, 3.05, 2*r, 1.15+r, warm("d8b584"), DEEP+.04, 12)
    for z, h in [(0, .4), (2.72, .13), (3.5, .13)]:
        w.panel(s, z, 2*r, h, IRON, DEEP+.1)
    w.panel(s, 3.05, 2*r, .45, PANE, DEEP+.07)
    if m.detail:
        for k in (-1, -.52, 0, .52, 1):
            w.panel(s+k*(r-.07), .4, .13, 3.1, IRON, DEEP+.1)
            for z in range(7):
                w.panel(s+k*(r-.07), .52+z*.31, .075, .075, BRONZE, DEEP+.13)
        for k in (-1, 1):
            # Low scrolls above the transom, simplified to two arcs.
            curl = [w.pt(s+k*(.42+.42*cos(pi*i/6)), 3.66+.3*sin(pi*i/6), DEEP+.12)
                    for i in range(7)]
            m.rail(curl, .025, BRONZE, 3)
        # Keystone rises to the ledge.
        top, foot = [], []
        for o in (PROUD, PROUD+.2):
            foot += [w.pt(s-.17, 5.42, o), w.pt(s+.17, 5.42, o)]
            top += [w.pt(s-.25, 6.02, o), w.pt(s+.25, 6.02, o)]
        m.quad(foot[2], foot[3], top[3], top[2], EDGE)
        m.quad(foot[3], foot[1], top[1], top[3], EDGE)
        m.quad(foot[0], foot[2], top[2], top[0], EDGE)
        m.quad(foot[0], foot[1], foot[3], foot[2], SHADOW)


def showcase(m, w, s):
    w.panel(s, .78, 1.34, 2.44, REVEAL, PROUD+.015)
    w.panel(s, .84, 1.06, 2.2, BRONZE, PROUD+.035)
    w.panel(s, .92, .9, 2.04, PANE, PROUD+.055)
    w.panel(s, 1.35, .6, 1.4, warm("ebc796"), PROUD+.075)
    if m.detail:
        w.panel(s, .92, .9, .43, "b9b2a4", PROUD+.08)
        # Round recess in the frieze, shaded on its upper half.
        for i in range(20):
            def rim(k, r=.36):
                return w.pt(s+r*cos(tau*k/20), 5.13+r*sin(tau*k/20), PROUD+.02)
            m.tri(w.pt(s, 5.13, PROUD+.02), rim(i), rim(i+1),
                  SHADOW if i < 10 else REVEAL)


def lantern(m, w, s):
    m.light(*w.pt(s, 2.1, .55), 3.2, "ffc384")
    if m.detail:
        w.box(s, .54, .08, .12, 1.35, IRON, .22)
        w.box(s, 1.86, .23, .25, .43, warm("ffd19a"), .31)
        w.box(s, 2.29, .31, .31, .11, IRON, .31)


def roof(m):
    m.quad((-X, -Y, DECK), (X, -Y, DECK), (X, Y, DECK), (-X, Y, DECK), "5f6164")
    # Low kerbs only on the two party walls.
    m.box(0, -Y+.1, DECK, 2*X-1.4, .2, .28, REVEAL, bottom=False)
    m.box(-X+.1, .1, DECK, .2, 2*Y-.6, .28, REVEAL, bottom=False)
    # Long western penthouse, 3 m above the deck, set back from 56th Street.
    house = [(-14.6, -3.65), (-1.7, -3.65), (-1.7, .4), (-7, .4),
             (-7, 1.1), (-14.6, 1.1)]
    m.prism(house, DECK, 23.25, "a9a398", cap="85847f")
    if m.detail:
        m.edge(house, 23.29, .07, "c4beb2", 4)
    m.box(-9.4, -2.9, 23.25, 3.2, 1.3, 1.5, STEEL, bottom=False)
    if m.detail:
        north = m.wall((-7, 1.1), (-14.6, 1.1))
        north.panel(1.4, DECK+.05, .95, 2.05, IRON)
        for i in range(3):
            north.panel(3.5+i*1.35, DECK+1.5, .95, .8, "6e6e6b")
    # Raised cooling cabinets, with louvred sides.
    for a in (1.05, 3.65):
        m.box(a, -2.35, DECK+.75, 2.3, 2.1, 2.55, STEEL, top="c5c8c7")
        if m.detail:
            m.box(a, -2.35, DECK+3.3, 1.5, 1.5, .1, "50555a", bottom=False)
            for wall in (m.wall((a+1.15, -1.3), (a-1.15, -1.3)),
                         m.wall((a+1.15, -3.4), (a+1.15, -1.3))):
                for k in range(3):
                    wall.panel(wall.length/2, DECK+1.05+k*.72, wall.length-.4,
                               .46, "656b70")
    if m.detail:
        for a in (-.05, 2.35, 4.75):
            for b in (-3.3, -1.4):
                m.box(a, b, DECK, .14, .14, .75, "8d9190", bottom=False)
    # Open steel frame and low ducts behind the Fifth Avenue parapet.
    m.box(6.6, -2.9, DECK, 1.2, 1.3, 1.5, "b9bab6", bottom=False)
    m.box(10.6, -2.3, DECK+.3, 4.6, .7, .7, STEEL)
    if m.detail:
        for a in (8, 10.5, 13):
            for b in (-3.4, -1.6):
                m.box(a, b, DECK, .12, .12, 2.2, "b5b8b6", bottom=False)
            m.box(a, -2.5, DECK+2.2, .12, 1.92, .14, "c6c8c5")
        for b in (-3.4, -1.6):
            m.box(10.5, b, DECK+2.06, 4.9, .12, .14, "c6c8c5")
        m.box(9.2, -2.9, DECK, 1, .8, 1.2, "a5a8a6", bottom=False)
        m.box(12, -2.9, DECK, .9, .7, .95, "b9bab6", bottom=False)


def build(m):
    front, side = m.wall((X, -Y), (X, Y)), m.wall((X, Y), (-X, Y))

    # Glazed core, set back behind each street wall.
    for z, top, d in [(0, 6.02, DEEP), (LEDGE, DECK, -.3)]:
        for w in (front, side):
            m.quad(w.pt(0, z, d), w.pt(w.length, z, d),
                   w.pt(w.length, top, d), w.pt(0, top, d), PANE)
    for w in (m.wall((-X, Y), (-X, -Y)), m.wall((-X, -Y), (X, -Y))):
        w.panel(w.length/2, 0, w.length, DECK, REVEAL, 0)

    # 56th Street. One wide arch sits between the first two windows. Eight
    # narrower arches then follow windows three to ten.
    margin, bays = .45, 10
    pitch = (side.length-2*margin)/bays
    small = [margin+(i+.5)*pitch for i in range(2, bays)]
    arcade(m, front, [(Y, 1.42, .98)])
    arcade(m, side, [(margin+pitch, 1.42, 1.05)]+[(s, 1.05, .98) for s in small], -PROUD)
    entrance(m, front, Y, .98)
    glazing(m, side, margin+pitch, 1.05)
    for i, s in enumerate(small):
        glazing(m, side, s, .98, {1: .9, 4: .9, 7: 1.2}.get(i, 0))
    for k in (-1, 1):
        showcase(m, front, Y+k*2.6)
        lantern(m, front, Y+k*1.66)

    upper(m, front, 3, .55)
    upper(m, side, bays, margin)

    # Belt course above the shop, with the narrow warm cove under its lip.
    sweep(m, [(0, 5.86), (.2, 5.86), (.2, 5.98), (.46, 6.06), (.46, 6.2),
              (.4, LEDGE), (-.02, LEDGE)], EDGE)
    for w in (front, side):
        w.panel(w.length/2, 5.79, w.length, .06, warm("e9b880"), PROUD+.04)
    # The broad crowning cornice, on the street fronts only.
    sweep(m, [(-.68, DECK), (0, 20.02), (.1, 20.02), (.1, 20.2), (.2, 20.3),
              (.28, 20.56), (.52, 20.76), (.58, 20.8), (.58, 21.06),
              (.52, TOP), (-.68, TOP), (-.68, DECK)], EDGE, "eeeae0")
    roof(m)

    # Bare flagpoles at the ledge and small evergreens in octagonal tubs.
    if m.detail:
        for k in (-1, 1):
            s = Y+k*3.42
            m.beam(front.pt(s, 7, .05), front.pt(s, 9.6, 1.85), .045, IRON, 5)
            m.column(*front.xy(s, .13), 6.8, .13, .42, IRON, 6)
    tubs = [front.xy(Y+k*3.5, 1.55) for k in (-1, 1)]
    tubs += [side.xy(s, 1.66) for s in (small[1], small[3], small[5], small[7])]
    for x, y in tubs:
        m.column(x, y, 0, .62, .82, "33343a", 8, upper=.7, cap="4c4238", phase=pi/8)
        m.tree(x, y, .8, 2.5, "cypress")
