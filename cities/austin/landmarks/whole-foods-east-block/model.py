"""Whole Foods East Block · 501 Bowie Street, Austin, Texas."""
from math import atan2, cos, hypot, sin, tan
from art import (
    brick, circle, curtain, glass, lit, metal, pavers, rectangle, turf, washed, window,
)

PLACE = {'name': 'Whole Foods East Block',
 'at': [-97.7522204, 30.2700997],
 'angle': 0,
 'group': 'building',
 'view': [-6, -6, 8, 18.25, 42, -50],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-25, -16, 25.5]}

BRICK = brick("7f8487")
CEDAR = "b9683a"
BRONZE = metal("b8693f")
CONCRETE = "c3c1b9"
DARK = "3a3f43"
ROOF = "d3d4cf"

# Office floor levels. The brick bands straddle each slab.
FLOORS = [6.9, 11.2, 15.5, 19.8, 24.1]
# Parking decks above the street level lobby.
DECKS = [5.2, 8.4, 11.6, 14.8, 18.0, 21.2]

# Metres east and north of the anchor. Municipal corners, squared before rounding.
OFFICE = [(-32.6, -41.9), (15.6, -25.1), (20.4, -9.45), (-21.5, 9.0),
          (-57.0, -5.0), (-64.3, -1.9), (-73.9, -24.1)]
ROUND = [6.5, 5, 3, 1.2, .5, 2.6, 4]
# Walkable slab overhang on each edge: creek, east end, court (2), notch, Bowie, Fifth.
EAVES = [1.9, 2.0, .28, .28, .28, 2.5, 2.1]
GARAGE = [(13.5, 8.9), (38.9, -4.9), (45.0, 1.2), (50.2, 6.8), (55.7, 14.7),
          (59.0, 21.6), (67.9, 41.7), (31.7, 58.0), (23.7, 35.6), (13.5, 11.2)]
BENDS = [.4, 1.2, 3, 3, 3, 3, 2.6, 2.6, .4, .4]


def inset(ring, amounts):
    """Move every edge of a counterclockwise outline inward by its own distance."""
    if not isinstance(amounts, (list, tuple)):
        amounts = [amounts]*len(ring)
    lines = []
    for (a, b), d in zip(zip(ring, ring[1:]+ring[:1]), amounts):
        ux, uy = b[0]-a[0], b[1]-a[1]
        k = hypot(ux, uy)
        lines.append((a[0]-uy/k*d, a[1]+ux/k*d, ux/k, uy/k))
    out = []
    for i in range(len(ring)):
        x, y, u, v = lines[i-1]
        p, q, s, t = lines[i]
        k = ((p-x)*t-(q-y)*s)/(u*t-v*s)
        out.append((x+k*u, y+k*v))
    return out


def rounded(ring, radii, n):
    """Fillet each corner. The vertex count depends only on n."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        la, lb = hypot(a[0]-x, a[1]-y), hypot(b[0]-x, b[1]-y)
        ax, ay, bx, by = (a[0]-x)/la, (a[1]-y)/la, (b[0]-x)/lb, (b[1]-y)/lb
        turn = atan2(ay*bx-ax*by, -(ax*bx+ay*by))
        cut = min(max(radii[i], .05)*abs(tan(turn/2)), la*.45, lb*.45)
        p, q = (x+ax*cut, y+ay*cut), (x+bx*cut, y+by*cut)
        for j in range(n+1):
            t = j/n
            out.append(tuple((1-t)**2*u+2*t*(1-t)*w+t*t*v
                             for u, w, v in zip(p, (x, y), q)))
    return out


def ledge(m, outer, inner, z, tint, down=False):
    """The strip between two matching outlines, facing up or down."""
    n = len(outer)
    for i in range(n):
        j = (i+1) % n
        face = [(*outer[i], z), (*outer[j], z), (*inner[j], z), (*inner[i], z)]
        m.quad(*(face[::-1] if down else face), tint)


def plate(level):
    """The slabs draw back slightly on Bowie, and the top floor at the creek."""
    pull = [0, 0, 0, 0, 0, .5*level, 0]
    if level >= 3:
        pull[0], pull[1] = .7, 2.6
    return inset(OFFICE, pull)


def office(m):
    n = 6 if m.detail else 3
    radii = [max(.05, r-1.3) for r in ROUND]
    # Street level is open, with parking and a ramp behind the round columns.
    core = inset(OFFICE, [6.5, 6, .4, .4, .4, 7, 8])
    m.prism(core, -4, 3.1, "a5a49d", cap=False)
    m.prism(core, 3.1, 6.1, DARK, cap=False)
    posts = inset(OFFICE, [2.3, 2.6, 2, 2, 2, 3, 2.5])
    for i, count in ((0, 6), (5, 3), (6, 5)):
        a, b = posts[i], posts[(i+1) % len(posts)]
        for j in range(count):
            t = (j+.35)/(count-.3)
            m.column(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, -4, .62, 10.1,
                     "d2d0c8", 12 if m.detail else 6, cap=False)
    for k, z in enumerate(FLOORS):
        top = k == len(FLOORS)-1
        ring = plate(min(k, 3))
        shell = rounded(ring, ROUND, n)
        low, high = z-.8, z+(.35 if not top else .3)
        m.sides(shell, low, shell, high, BRICK)
        wall = inset(plate(min(k, 3)), EAVES)
        room = rounded(wall, radii, n)
        if k and m.detail:
            under = rounded(inset(plate(min(k-1, 3)), EAVES), radii, n)
            ledge(m, shell, under, low, washed(CEDAR), True)
        if top:
            lip = rounded(inset(ring, .55), radii, n)
            ledge(m, shell, lip, high, metal("4b5154"))
            m.sides(lip[::-1], z-.25, lip[::-1], high, "8d9191")
            m.cap(lip, z-.25, ROOF)
            break
        ledge(m, shell, room, high, "8b8983")
        if k == 2:
            # The recessed fifth storey leaves a timber terrace on the creek side.
            back = rounded(inset(plate(3), EAVES), radii, n)
            ledge(m, room, back, FLOORS[3]-.82, CEDAR)
        storey(m, wall, room, high, FLOORS[k+1]-.8, k, n)


def storey(m, wall, room, low, high, floor, n):
    """Continuous glazing on three street faces, brick piers on the court."""
    h = high-low
    count = len(wall)
    for i in range(len(room)):
        a, b = room[i], room[(i+1) % len(room)]
        corner, bend = divmod(i, n+1)
        solid = corner in (2, 3, 4) and bend == n or corner in (3, 4, 5) and bend < n
        m.quad((*a, low), (*b, low), (*b, high), (*a, high),
               BRICK if solid else curtain("587482"))
        if not solid and m.detail:
            w = m.wall(a, b)
            w.panel(w.length/2, high-.2, w.length, .2, BRONZE, .05)
            if bend == n:
                bays = max(1, round(w.length/1.75))
                for j in range(bays+1):
                    w.panel(w.length*j/bays, low, .13, h, BRONZE, .06)
            elif bend % 2 == 0:
                w.panel(0, low, .13, h, BRONZE, .06)
    # Broad cedar fins on Bowie Street
    a, b = (room[5*(n+1)+n], room[6*(n+1)])
    w = m.wall(a, b)
    for j in range(8):
        s = 1.1+(w.length-1.8)*j/7
        w.box(s, low, .85, 1.05, h, CEDAR, .5, top=False)
    # Punched openings facing the court and the elevated drive
    for edge, bays in ((2, 13), (3, 11), (4, 2)):
        a, b = room[edge*(n+1)+n], room[(edge+1)*(n+1) % len(room)]
        w = m.wall(a, b)
        step = w.length/bays
        for j in range(bays):
            on = (j*5+floor*3+edge*2+j*floor) % 7 in (1, 4)
            pane = window("829097") if on else glass("40525d")
            if m.detail:
                w.panel(step*(j+.5), low+.25, step*.62+.3, h-.35, BRONZE, .05)
            w.panel(step*(j+.5), low+.4, step*.62, h-.65, pane, .09)
            if m.detail:
                w.panel(step*(j+.5), low+.4, .1, h-.65, BRONZE, .13)


def gallery(m):
    """Timber-framed display room and blank green end wall below the slab."""
    a, b = OFFICE[6], OFFICE[0]
    w = m.wall(a, b)
    s, width = 13.4, 15.5
    w.box(s, 1.7, width, 5.4, 4.35, CEDAR, -4.1)
    w.panel(s, 2.25, width-1.1, 3.25, curtain("71878a"), -1.33)
    if m.detail:
        for j in range(1, 10):
            w.panel(s-width/2+.55+(width-1.1)*j/10, 2.25, .1, 3.25, BRONZE, -1.28)
    e = m.wall(w.xy(s+width/2+.06, -1.4), w.xy(s+width/2+.06, -8.8))
    e.panel(3.7, 1.7, 7.4, 4.35, washed("2f7d6b"), .02)
    m.light(*w.xy(s+width/2+2.8, 0), 5.7, 5.5, "ffc58a")
    m.light(*w.xy(37, -2), 5.7, 6, "ffc58a")


def garage(m):
    n = 5 if m.detail else 3
    shell = rounded(GARAGE, BENDS, n)
    inner = rounded(inset(GARAGE, 1.7), BENDS, n)
    m.prism(rounded(inset(GARAGE, 1.1), BENDS, n), -4, DECKS[0], glass("44555c"), cap=False)
    m.sides(shell, -4, shell, .75, CONCRETE)
    ledge(m, shell, inner, .75, CONCRETE)
    # Dark parking bays behind the decks
    m.sides(inner, DECKS[0], inner, DECKS[-1], "34383a")
    edges = list(zip(shell, shell[1:]+shell[:1]))
    for k, z in enumerate(DECKS):
        low, high = z-.35, z+.95
        m.sides(shell, low, shell, high, "d3d0c6")
        if z != DECKS[-1]:
            ledge(m, shell, inner, high, "aaa8a0")
    lip = rounded(inset(GARAGE, .4), BENDS, n)
    m.sides(lip[::-1], DECKS[-1], lip[::-1], DECKS[-1]+.95, "bcbab2")
    ledge(m, shell, lip, DECKS[-1]+.95, "d9d6cc")
    m.cap(lip, DECKS[-1], "bdbdb7")
    # Copper-coloured frames wrap the creek, Sixth and the north half of the west side.
    for i, (a, b) in enumerate(edges):
        corner, bend = divmod(i, n+1)
        if not (2 <= corner <= 7 or corner == 1 and bend == n):
            continue
        w = m.wall(a, b)
        for k, z in enumerate(DECKS):
            if k % 2 == 0:
                w.panel(w.length/2, z-.42, w.length, .72, DARK, .16)
            else:
                w.panel(w.length/2, z-.42, w.length, .24, CEDAR, .16)
        w.panel(w.length/2, DECKS[-1]+.75, w.length, .28, CEDAR, .16)
        if bend == n:
            bays = max(1, round(w.length/(1.55 if m.detail else 4.6)))
            for j in range(bays):
                w.panel(w.length*(j+.5)/bays, DECKS[0]-.4, .17 if m.detail else .3,
                        DECKS[-1]+1.35-DECKS[0], CEDAR, .2)
    # A few interior fixtures, the same at both levels
    for i, (a, b) in enumerate(zip(inner, inner[1:]+inner[:1])):
        if i % (n+1) != n:
            continue
        w = m.wall(a, b)
        bays = max(1, round(w.length/5.5))
        for k, z in enumerate(DECKS[:-1]):
            for j in range(bays):
                if (j*3+k*2+i//(n+1)) % 4 == 0:
                    w.panel(w.length*(j+.5)/bays, z+2.15, 1.1, .16, lit("ffdca8"), .1)
    # Entry glazing for the fitness rooms on Sixth
    face = m.wall(shell[6*(n+1)+n], shell[7*(n+1)])
    for j in range(9):
        s = 2+(face.length-4)*(j+.5)/9
        face.panel(s, .85, 2.7, 3.7, window("8b9896") if j in (1, 4, 5) else glass("53656b"), -1)
    m.box(35, 12, DECKS[-1], 2.6, 2.0, 1.2, "bfc0ba", -.45, top=ROOF, bottom=False)
    m.box(48, 45.5, DECKS[-1], 2.6, 2.0, 1.2, "bfc0ba", -.42, top=ROOF, bottom=False)
    for x, y in ((29, 27), (35.5, 42.5), (44, 16), (53, 34)):
        m.column(x, y, DECKS[-1], .11, 3.6, metal("70787b"), 6)
        m.box(x, y, DECKS[-1]+3.6, 1.5, .4, .16, lit("ffe5bd"), 1.16, top=metal("70787b"))
    if m.detail:
        for a, b in (((21, 16), (39.5, 52.5)), ((33, 8), (52.5, 47)), ((26.5, 30), (55, 17.5))):
            u = m.wall(a, b)
            p, q, r, s = u.xy(0, .08), u.xy(u.length, .08), u.xy(u.length, -.08), u.xy(0, -.08)
            z = DECKS[-1]+.035
            m.quad((*p, z), (*q, z), (*r, z), (*s, z), "a3a39d")


def court(m):
    """Second-floor terrace beneath an arched white membrane."""
    ring = [(-5.7, 2.0), (20.2, -9.4), (16.8, -23.9), (25.7, -16.2), (30.9, -11.7),
            (38.8, -4.8), (13.5, 9.0), (13.5, 11.2), (8.5, 13.4), (1.3, 16.5)]
    m.prism(ring, -4, 6.75, CONCRETE, pavers("c9c3b5"))
    lobby = [(-1.2, 11.3), (11.0, 6.0), (13.4, 11.2), (1.3, 16.5)]
    m.prism(lobby, 6.75, 10.5, BRICK, "d8d8d2")
    # Local axes along and across the passage
    w = m.wall((-5.7, 2.0), (20.4, -9.45))
    a, b, near, far, z = 2.5, w.length, -.9, -9.1, 19.6
    n = 8 if m.detail else 4
    def arch(j):
        t = j/n
        return near+(far-near)*t, z+1.75*4*t*(1-t)
    for j in range(n):
        (u, p), (v, q) = arch(j), arch(j+1)
        face = [w.pt(a, p, u), w.pt(b, p, u), w.pt(b, q, v), w.pt(a, q, v)]
        m.quad(*face, "f3f2ec")
        m.quad(*face[::-1], "eeebe1")
    pipe = metal("e2e2dc")
    for out in (near, far):
        m.beam(w.pt(a-.3, z-.1, out), w.pt(b+.3, z-.1, out), .24, pipe, 6 if m.detail else 4)
    for s in (a+1, b-1):
        m.beam(w.pt(s, 6.75, far), w.pt(s, z, far), .2, pipe, 6 if m.detail else 4)
    if m.detail:
        for i in range(6):
            s = a+(b-a)*i/5
            m.rail([w.pt(s, arch(j)[1]+.09, arch(j)[0]) for j in range(n+1)], .11, pipe, 4)
        for r, h in ((4.2, .45), (3.1, .9), (2.0, 1.35)):
            m.column(*w.xy(17, -8.2), 6.75, r, h, "3d3f3f", 14, cap=CEDAR)
        rail = [(17.6, -22.8), (25.5, -16.0), (30.7, -11.5), (38.3, -5.0)]
        m.rail([(x, y, 7.85) for x, y in rail], .06, metal("9da3a4"), 4)
        for x, y in rail:
            m.beam((x, y, 6.75), (x, y, 7.85), .05, metal("9da3a4"), 4)
    for x, y, h in ((22.6, -14.6, 4.1), (27, -10.6, 4.6), (31.5, -7.2, 3.9)):
        m.box(x, y, 6.75, 2.5, 2.0, .7, "44494a", .7, top=turf("66874d"), bottom=False)
        m.tree(x, y, 7.4, h, "oak")
    m.light(*w.xy(9, -5), 7, 6, "ffcf9a")
    m.light(*w.xy(22, -5), 7, 6, "ffcf9a")


def bridge(m):
    """The older walkway across Bowie meets a one-storey brick entry."""
    entry = [(-62.5, -2.3), (-57.0, -4.7), (-39.9, 1.9), (-48.1, 5.3),
             (-49.5, 1.7), (-59.2, 5.2)]
    m.prism(entry, -4, 9.4, BRICK, ROOF)
    deck = [(-80.1, 8.0), (-59.3, 5.3), (-49.8, 2.5), (-48.4, 6.0), (-57.8, 8.8), (-78.6, 11.5)]
    m.prism(deck, 6.0, 6.75, CONCRETE, pavers("bdb9ae"), bottom=True)
    for x, y in ((-61.5, 7.4), (-50.5, 5.0)):
        m.column(x, y, -4, .5, 10.1, "d2d0c8", 8, cap=False)
    for a, b in ((deck[0], deck[1]), (deck[4], deck[5]), (deck[3], deck[4])):
        w = m.wall(a, b)
        w.box(w.length/2, 6.75, w.length, .16, 1.05, "a9aba8" if m.detail else CONCRETE, -.1)


def roof(m):
    """Low hatches and curbs, kept small like the nearly bare roof in the aerial."""
    z = FLOORS[-1]-.25
    m.box(-25.5, -14.8, z, 5.4, 3.6, 25.03-z, "cfd1cc", -.4, top="dcdcd6", bottom=False)
    m.box(-33.2, -11.4, z, 3.2, 2.4, .8, "c3c7c5", -.4, bottom=False)
    m.box(-14.5, -18.9, z, 3.2, 2.4, .8, "c3c7c5", -.4, bottom=False)
    if m.detail:
        for a, b in (((-60.5, -13), (-29.5, -.5)), ((-54, -29), (-9, -11)), ((-31, -36), (-14, 3))):
            w = m.wall(a, b)
            p, q, r, s = w.xy(0, .07), w.xy(w.length, .07), w.xy(w.length, -.07), w.xy(0, -.07)
            m.quad((*p, z+.035), (*q, z+.035), (*r, z+.035), (*s, z+.035), "bdbeb9")


def build(m):
    office(m)
    gallery(m)
    garage(m)
    court(m)
    bridge(m)
    roof(m)
