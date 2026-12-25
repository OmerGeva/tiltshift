"""Nueces House · 2300 Nueces Street, Austin, Texas."""
from art import brick, glass, lit_stone, metal, pavers, warm, water
from details import shrub

PLACE = {'name': 'Nueces House',
 'at': [-97.7440301, 30.287231],
 'angle': -5,
 'group': 'building',
 'view': [3, -1, 11, 18.12, 54, -98],
 'detail': 58,
 'replace': [[0, 0, 4, 4]],
 'anchor': [1, 0, 30]}

# Heights above the street at the middle of the block.
BELT, SETBACK, ROOF, CROWN = 6.5, 19.1, 25.5, 26.7
FLOORS = [.15+3.17*i for i in range(8)]
W, E, S, N = -14.6, 19.8, -58.8, 57.2      # street walls
EU, SU, NU = 16.9, -54.9, 52.9             # walls of the top two floors
# South and north sides of each courtyard, with its projecting middle bay.
COURTS = [(-40.2, -28.7, -38, -30.9, 2.85), (-9.1, 7.8, -6.9, 5.5, 4.2),
          (27.4, 38.8, 29.7, 36.8, 2.8)]


def plan(east, south, north):
    ring = [(W, south), (east, south)]
    for a, b, c, d, x in COURTS:
        ring += [(east, a), (1.7, a), (.1, a+.8), (.1, c), (x, c),
                 (x, d), (.1, d), (.1, b-.8), (1.7, b), (east, b)]
    return ring+[(east, north), (W, north)]


def inset(ring, d):
    """Move every wall of a counterclockwise plan inward by one distance."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = x-a[0], y-a[1]
        p, q = b[0]-x, b[1]-y
        k, j = (u*u+v*v)**.5, (p*p+q*q)**.5
        n1, n2 = (-v/k, u/k), (-q/j, p/j)
        s = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*s, y+(n1[1]+n2[1])*s))
    return out


def occupied(face, floor, bay):
    """A fixed scatter of lit rooms, shared by both levels of detail."""
    return (face*37+floor*floor*11+bay*23+face*bay*7+floor*bay*5) % 17 < 3


BUFF = brick("cbb596")
RED = brick("b47a63")
STUCCO = "9d6353"
PALE = "d3ccbf"
STONE = lit_stone("e6dac2")
WHITE = "ebe9e1"
DARK = glass("40505b")
ROOM = warm("66645c")


def opening(m, w, s, z, width, h, light, out=.07):
    """White double-hung units with a centre mullion and meeting rail."""
    if m.detail:
        w.panel(s, z-.09, width+.2, h+.18, WHITE, out)
    w.panel(s, z, width, h, ROOM if light else DARK, out+.04)
    if m.detail:
        w.panel(s, z, .1, h, WHITE, out+.07)
        w.panel(s, z+h*.5, width, .08, WHITE, out+.07)


def bays(w):
    """Bay centres. Courtyard side walls stay blank beside the street."""
    side = abs(w.sn) < .1 and w.length < 22
    if side:
        # South walls of the wings run toward the street, north walls away.
        lo, hi = (1.6, w.length-4.2) if w.cs > 0 else (4.2, w.length-1.6)
    else:
        lo, hi = .9, w.length-.9
    n = max(1, round((hi-lo)/3.75))
    return [lo+(hi-lo)*(j+.5)/n for j in range(n)]


def windows(m, ring, floors, face0):
    for k, w in enumerate(m.walls(ring)):
        if w.length < 2.6:
            continue
        porch = abs(w.a[0]-4.2)+abs(w.b[0]-4.2) < .01
        lobby = w.a == (E, -28.7)
        for j, s in enumerate(bays(w)):
            # The covered porch and lobby glazing replace these ground floor rooms.
            skip = floors[0] == 0 and (porch or lobby and 8.6 < s < 18.2)
            wide = 2.2 if j % 3 == 1 and w.length > 9 else 1.75
            if m.detail and floors[0] == 0:
                # Red brick joins the openings of the lower two floors.
                base = 3.45 if skip else .5
                w.panel(s, base, wide+.75, 6.22-base, RED, .035)
            for i in floors:
                if skip and i == 0:
                    continue
                light = occupied(face0+k, i, j)
                opening(m, w, s, FLOORS[i]+.82, wide, 1.72, light)


def roofscape(m):
    """Rows of small condensers in the groups found in the survey returns."""
    case, fan = metal("aeb3b1"), "4d5456"
    groups = [(-11.6, 42.2, 4, 3), (-7.4, 40.4, 2, 2), (5.6, 43, 2, 4), (12.6, 43.2, 3, 3),
              (-1.8, 30.6, 2, 3), (-2.2, 24.4, 3, 2), (4.8, 18.4, 2, 4), (12.6, 13.2, 2, 4),
              (-8, 9.4, 4, 2), (-8.4, -12, 3, 3), (12.4, -15, 3, 3), (4.6, -21.4, 3, 3),
              (-8, -25.6, 4, 3), (-7, -36.4, 2, 2), (-10.2, -44, 4, 3), (4.4, -46, 2, 4),
              (12, -45.8, 3, 3)]
    for x, y, nx, ny in groups:
        if not m.detail:
            m.box(x, y, ROOF, nx*1.35-.4, ny*1.5-.5, .75, case, top=fan, bottom=False)
            continue
        for i in range(nx):
            for j in range(ny):
                m.box(x+(i-(nx-1)/2)*1.35, y+(j-(ny-1)/2)*1.5, ROOF, .85, .85, .88,
                      case, top=fan, bottom=False)
    # Four ventilation housings and the elevator overrun.
    for x, y in ((-5.2, 19.4), (-5.2, -15.2), (-8, -47.3), (-8.4, 44.4)):
        m.box(x, y, ROOF, 2.1, 2.3, 1.55, "b9b7b0", top="cfcec8", bottom=False)
    m.box(-9.4, 3.5, ROOF, 8.4, 5.6, 2.6, "c9c1b2", top="d6d4cd", bottom=False)
    if m.detail:
        w = m.wall((-13.6, .7), (-5.2, .7))
        w.panel(6.7, ROOF, 1, 2.1, "777b79", .05)


def courtyard(m, k):
    a, b = COURTS[k][:2]
    y = (a+b)/2
    # Paving steps up gently with the street toward the north.
    top = (.12, .45, .62)[k]
    m.box((.1+E)/2, y, -1.6, E-.1, b-a-.02, top+1.6, pavers("c3b398"), bottom=False)
    # Stone garden wall, then a railing and gate line along the walk.
    for u, v in ((a, y-1.2), (y+1.2, b)):
        m.box(E-.3, (u+v)/2, top, .45, v-u, .75, STONE, bottom=False)
    if m.detail:
        n = round((b-a)/.55)
        for i in range(n+1):
            m.wire((E-.3, a+(b-a)*i/n, top), (E-.3, a+(b-a)*i/n, 2), .022, "30363a")
        for z in (1.05, 1.98):
            m.wire((E-.3, a, z), (E-.3, b, z), .035, "30363a")
    if k == 1:
        # Clipped corners and a curved east edge around the pool.
        pool = [(6.2, -5.6), (12.8, -5.6), (13.7, -3), (15, -1), (15, 1.2),
                (13.8, 2.8), (12.8, 4.8), (6.2, 4.8)]
        m.prism(pool, top, top+.12, STONE, cap=False)
        m.cap(pool, top+.12, "dccfb6", [inset(pool, .4)[::-1]])
        m.cap(inset(pool, .4), top+.09, water("48b9c9"))
        m.light(10, -.4, 1.2, 7, "8fdfe8")
        if m.detail:
            for i in range(6):
                for v in (-7.6, 6.5):
                    m.box(6.8+i*1.75, v, top+.25, .65, 1.7, .12, "e8e6df")
    else:
        lawn = [(6, y-3.6), (14, y-3.6), (16.2, y-1.8), (16.8, y), (16.2, y+1.8),
                (14, y+3.6), (6, y+3.6)]
        m.prism(lawn, top, top+.08, "6f9a4c")
        m.light(3.9, y, 2.2, 2.6, "ffcf94")
        if k == 2:
            # A dark sun shade spans four posts over the seating.
            p = [(6.6, y-3, 3.6), (12.8, y-3, 4.5), (12.8, y+3, 3.6), (6.6, y+3, 4.5)]
            m.quad(*p, "74787a")
            m.quad(*p[::-1], "55595b")
            if m.detail:
                for u, v, z in p:
                    m.column(u, v, top, .09, z-top, "2f3335", 6)
        if m.detail:
            for i in range(3):
                shrub(m, 5.2, y-3+3*i, top, .6)
        m.tree(16.6, y-3.9, top, 6.5, "oak")


def build(m):
    low, high = plan(E, S, N), plan(EU, SU, NU)
    m.prism(low, -2.6, BELT, BUFF, cap=False)
    m.prism(low, BELT, SETBACK, STUCCO, cap=False)
    m.prism(high, SETBACK, CROWN, PALE, cap=False)
    inner = inset(high, .4)
    coping = "ece9e0"
    m.cap(high, CROWN, coping, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], CROWN, "d5d2ca")
    m.cap(inner, ROOF, "c6c7c4")

    # Terraces over the sixth floor follow the north, east and south streets.
    deck = "bfc0bc"
    ends = [S]+[y for c in COURTS for y in c[:2]]+[N]
    wings = list(zip(ends[::2], ends[1::2]))
    m.quad((W, S, SETBACK), (E, S, SETBACK), (E, SU, SETBACK), (W, SU, SETBACK), deck)
    m.quad((W, NU, SETBACK), (E, NU, SETBACK), (E, N, SETBACK), (W, N, SETBACK), deck)
    for a, b in wings:
        a, b = max(a, SU), min(b, NU)
        m.quad((EU, a, SETBACK), (E, a, SETBACK), (E, b, SETBACK), (EU, b, SETBACK), deck)
    for y in (S+.18, N-.18):
        m.box((W+E)/2, y, SETBACK-.5, E-W+.3, .5, 1.05, "b17462", top=coping)
    for a, b in wings:
        m.box(E-.1, (a+b)/2, SETBACK-.5, .5, b-a, 1.05, "b17462", top=coping)

    # Shallow brick corner piers mark the entrance to each courtyard.
    for y in (40.8, 25.4, -26.7, -42.2):
        m.box(E+.3, y, -2.6, .64, 3.9, BELT+2.6, BUFF, bottom=False)
        m.box(E+.3, y, BELT, .64, 3.9, SETBACK+.75-BELT, RED, top=coping, bottom=False)
        w = m.wall((E+.62, y-1.95), (E+.62, y+1.95))
        for i in range(6):
            opening(m, w, 1.95, FLOORS[i]+.82, 2.2, 1.72, occupied(41, i, int(y+50)))

    # Pale stone courses above the brick and below the roof.
    for k, w in enumerate(m.walls(low)):
        w.panel(w.length/2, BELT-.22, w.length, .5, STONE, .13)
        if m.detail:
            w.panel(w.length/2, -.55, w.length, .62, STONE, .06)
    for w in m.walls(high):
        w.panel(w.length/2, CROWN-.42, w.length, .42, coping, .1)

    windows(m, low, range(6), 0)
    windows(m, high, range(6, 8), 53)
    roofscape(m)
    for k in range(3):
        courtyard(m, k)

    # The covered porch under the middle bay faces the pool.
    porch = m.wall((4.2, -6.9), (4.2, 5.5))
    porch.panel(porch.length/2, .12, porch.length-1.4, 2.95, glass("3d4645"), .13)
    for s in (.5, porch.length/2, porch.length-.5):
        porch.box(s, .12, .95, .5, 3.2, BUFF, .22)
    porch.box(porch.length/2, 3.12, porch.length, .5, .3, STONE, .22)
    m.light(5.2, -.7, 2.6, 5, "ffcb8c")

    # Street entrance to the lobby in the wing south of the pool.
    door = m.wall((E, -28.7), (E, -9.1))
    door.panel(13.4, .1, 7.2, 2.95, glass("43535a"), .16)
    door.box(13.4, 3.15, 8, 1.5, .24, "33383a", .72)
    m.light(E+1, -15.3, 2.7, 5, "ffcb8c")
    if m.detail:
        for i in range(5):
            door.panel(9.8+1.8*i, .1, .1, 2.95, "30363a", .2)
    # Service openings are suggested on the alley side.
    alley = m.wall((W, N), (W, S))
    for s in (31, 74):
        alley.panel(s, -.55, 6, 3.4, "4b4f50", .16)
        alley.panel(s, 2.85, 6.6, .32, STONE, .18)
