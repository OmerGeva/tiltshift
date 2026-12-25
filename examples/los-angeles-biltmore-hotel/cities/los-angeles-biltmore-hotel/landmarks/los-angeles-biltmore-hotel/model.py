"""The Biltmore Los Angeles, three brick towers over a stone base on Pershing Square.

The origin is the middle of the block. Olive Street is on the negative Y side,
5th Street on positive X and Grand Avenue on positive Y. Walls, courts and roof
levels follow the federal lidar. The office tower on the 5th and Grand corner is
a separate building and is left out.
"""
from math import hypot

from art import ashlar, brick, circle, clay, edges, glass, metal, rectangle, warm, washed

W, E, S, N = -48.55, 49.0, -48.8, 50.5          # brick walls
A0, A1, B0, B1 = -30.2, -8.95, 9.35, 30.65      # sides of the two front courts
BAR, BACK = -20.9, -4.7                         # front and back of the cross range
L0, L1, LN = -30.1, -8.8, 33.1                  # rear light court
PARTY, EAST_N = 9.5, 5.9                        # walls beside the office tower
FRONT = -50.0                                   # stone base on Olive Street

BASE = [(-48.8, FRONT), (49.3, FRONT), (49.3, EAST_N), (PARTY, EAST_N), (PARTY, 50.8), (-48.8, 50.8)]

PLACE = dict(
    name="The Biltmore Los Angeles", at=[-118.25379703, 34.04938452], angle=52.302,
    group="attraction", view=[0, -10, 22, 17.75, 58, -14], detail=95,
    replace=[BASE],
    lot=dict(ground=[(-49.0, -51), (50.3, -51), (50.3, 6.2), (9.8, 6.2), (9.8, 51.8), (-49.0, 51.8)],
             surface="plaza"),
)

BRICK = brick("8f5f4e")
STONE = ashlar("d3c8b4")
TRIM = ashlar("e2d8c5")
SHADE = ashlar("b5a994")
FRIEZE = ashlar("d9cebb")
LOZENGE = "c6b8a3"
SASH = "cfc9b8"
PANE = glass("46545b")
ROOM = warm("5b625f")
VOID = "2d2b2c"
COPPER = metal("2f4a41")
TILE = clay("9c6a54")
ROOF = "805044"
DECK = "7d5449"
TANK = "5c5a4c"
AWNING = "6d2338"
GREEN = "294a40"
IRON = metal("33363a")

SILL = 13.2                 # top of the stone base
STOREY = 3.23
FRIEZE_Z = 42.35
EAVE = 47.65
FLAT, REAR = 45.72, 46.58   # front and rear roof decks

OUTER = [(PARTY, N), (W, N), (W, S), (A0, S), (A0, BAR), (A1, BAR), (A1, S), (B0, S), (B0, BAR),
         (B1, BAR), (B1, S), (E, S), (E, EAST_N)]
INNER = [(E, EAST_N), (B1, EAST_N), (B1, BACK), (PARTY, BACK), (PARTY, N)]
COURT = [(L0, BACK), (L0, LN), (L1, LN), (L1, BACK)]     # clockwise, facing in


def offset(path, d):
    """Mitred parallel of an open right-angled path, d metres to its right."""
    out = []
    for i, p in enumerate(path):
        near = [q for q in (path[i-1:i+1] if i else None, path[i:i+2]) if q and len(q) == 2]
        x, y = p
        for a, b in near:
            k = hypot(b[0]-a[0], b[1]-a[1])
            nx, ny = (b[1]-a[1])/k, -(b[0]-a[0])/k
            x, y = x+nx*d, y+ny*d
        out.append((x, y))
    return out


def ribbon(m, path, profile, tints):
    """Sweep a short (out, z) profile along the path."""
    rows = [[(*p, z) for p in offset(path, d)] for d, z in profile]
    for lo, hi, tint in zip(rows, rows[1:], tints):
        for i in range(len(path)-1):
            m.quad(lo[i], lo[i+1], hi[i+1], hi[i], tint)


def occupied(face, bay, floor):
    return (face*7 + bay*11 + floor*5 + bay*floor*3 + bay*bay) % 23 < 4


def bay_line(length, step=3.45, edge=2.6):
    n = max(1, round((length-2*edge)/step)+1)
    return [edge+(length-2*edge)*i/(n-1) if n > 1 else length/2 for i in range(n)]


def windows(m, w, k, bays, loggia=(), plain=False, first=0):
    """Nine floors of sashes under a round-headed top storey."""
    for i, s in enumerate(bays):
        if i in loggia:
            w.panel(s, SILL+.4, 1.75, 32.1, VOID, .05)
            for f in range(1, 10) if m.detail else ():
                w.panel(s, SILL+f*STOREY-.25, 1.75, .42, SHADE, .11)
            continue
        merged = plain and not m.detail
        if merged:
            w.panel(s, SILL+.7+first*STOREY, .85, (9-first)*STOREY-.6, PANE, .05)
        for f in range(first, 9):
            on = occupied(k, i, f)
            z = SILL+.72+f*STOREY
            if merged and not on:
                continue
            if m.detail and not plain:
                w.panel(s, z-.13, 1.5, 2.17, SASH, .05)
            w.panel(s, z, 1.24, 1.92, ROOM if on else PANE, .1)
            if m.detail and not plain:
                w.panel(s, z+.93, 1.24, .09, SASH, .13)
        on = occupied(k, i, 9)
        if m.detail:
            if not plain:
                w.arch(s, 42.92, 1.62, 2.95, TRIM, .06, 5)
            w.arch(s, 43.0, 1.2, 2.66, ROOM if on else PANE, .11, 5)
        else:
            w.arch(s, 43.0, 1.2, 2.66, ROOM if on else PANE, .1, 2)


def quoins(m, w, s, side):
    """Toothed stone corner. side is +1 when the wall runs away from it."""
    w.panel(s+side*.35, SILL, .7, FRIEZE_Z-SILL, TRIM, .07)
    if m.detail:
        for i in range(16):
            w.panel(s+side*.87, SILL+.35+i*1.82, .36, .91, TRIM, .07)


def rail(m, w, s, z, length, out, h=1.0, step=.75):
    if not m.detail:
        w.box(s, z, length, .28, h, TRIM, out)
        return
    w.box(s, z, length, .32, .18, TRIM, out)
    w.box(s, z+h-.2, length, .36, .2, TRIM, out)
    n = int(length/step)
    for i in range(n+1):
        big = i % 7 == 0
        w.panel(s-length/2+.12+(length-.24)*i/n, z+.18, .46 if big else .24, h-.38, TRIM, out+.1)


def prong(m, w, k):
    """Olive Street end of one tower: five bays, balconies and stone windows."""
    c = w.length/2
    bays = [c+t for t in (-5.85, -3.5, 0, 3.5, 5.85)]
    windows(m, w, k, bays)
    quoins(m, w, 0, 1)
    quoins(m, w, w.length, -1)
    # The long balcony crosses the fifth floor.
    z = SILL+4*STOREY+.1
    w.box(c, z, 14.6, 1.25, .36, TRIM, .62)
    rail(m, w, c, z+.36, 14.6, 1.08, .95, .6)
    if m.detail:
        for t in (-6.8, -4.7, -1.75, 1.75, 4.7, 6.8):
            w.box(c+t, z-.85, .4, .8, .85, SHADE, .4)
    for s in bays:
        if not m.detail:
            w.panel(s, 42.5, 1.75, .85, TRIM, .8)
        else:
            w.box(s, 42.5, 1.75, .8, .85, TRIM, .4)
            w.box(s, 42.1, 1.1, .5, .4, SHADE, .25)
            # Surround and pediment of the lowest guest-room floor.
            for t in (-.86, .86):
                w.box(s+t, SILL+.3, .26, .3, 2.75, TRIM, .15)
            a, b, t = (w.pt(s-1.12, 16.25, .3), w.pt(s+1.12, 16.25, .3), w.pt(s, 16.95, .3))
            m.tri(a, b, t, TRIM)
            w.box(s, 16.08, 2.24, .36, .18, TRIM, .18)
    if m.detail:
        for s in [c+t for t in (-7.7, -4.68, -1.75, 1.75, 4.68, 7.7)]:
            for z in (43.6, 45.2):
                m.quad(w.pt(s, z-.62, .06), w.pt(s+.36, z, .06), w.pt(s, z+.62, .06),
                       w.pt(s-.36, z, .06), LOZENGE)


def masses(m):
    # Stone base with lower court floors. The front terraces stand a little higher.
    m.sides(BASE, 0, BASE, SILL, STONE)
    m.cap([(-48.8, FRONT), (49.3, FRONT), (49.3, S+.02), (-48.8, S+.02)], SILL, TRIM)
    for a, b in ((A0, A1), (B0, B1)):
        c, w = (a+b)/2, b-a
        m.quad((a, S, SILL), (b, S, SILL), (b, BAR, SILL), (a, BAR, SILL), DECK)
        m.box(c, (BAR-45.1)/2, SILL, w, BAR+45.1, 2.05, STONE, top=DECK, bottom=False)
    m.quad((L0, BACK, 10.2), (L1, BACK, 10.2), (L1, LN, 10.2), (L0, LN, 10.2), DECK)
    m.box((L0+L1)/2, 18.2, 10.2, 16.2, 17, 2.8, STONE, top=DECK, bottom=False)
    m.quad((PARTY, BACK, 10.2), (B1, BACK, 10.2), (B1, EAST_N, 10.2), (PARTY, EAST_N, 10.2), DECK)
    for path in (OUTER, INNER):
        for a, b in zip(path, path[1:]):
            low = 10.2 if path is INNER and b != (PARTY, N) and a != (E, EAST_N) else SILL
            m.quad((*a, low), (*b, low), (*b, FRIEZE_Z), (*a, FRIEZE_Z), BRICK)
            m.quad((*a, FRIEZE_Z), (*b, FRIEZE_Z), (*b, 46.75), (*a, 46.75),
                   FRIEZE if path is OUTER else BRICK)
    for a, b in zip(COURT, COURT[1:]+COURT[:1]):
        m.quad((*a, 10.2), (*b, 10.2), (*b, 47.2), (*a, 47.2), BRICK)
    # Decks. A step of under a metre separates the front and rear roofs.
    m.cap([(W, S), (A0, S), (A0, BAR), (A1, BAR), (A1, S), (B0, S), (B0, BAR), (B1, BAR), (B1, S),
           (E, S), (E, EAST_N), (B1, EAST_N), (B1, BACK), (W, BACK)], FLAT, ROOF)
    m.cap([(W, BACK), (L0, BACK), (L0, LN), (L1, LN), (L1, BACK), (PARTY, BACK), (PARTY, N), (W, N)],
          REAR, ROOF)
    for a, b in ((W, L0), (L1, PARTY)):
        m.quad((a, BACK, FLAT), (b, BACK, FLAT), (b, BACK, REAR), (a, BACK, REAR), TILE)
    # Deep copper eaves below a tiled coping, with a parapet behind.
    ribbon(m, OUTER, [(0, 46.55), (1.5, 46.95), (1.55, EAVE), (-.95, EAVE), (-.95, FLAT)],
           [COPPER, COPPER, TILE, BRICK])
    for p, q, r in ((OUTER[0], OUTER[1], 1), (OUTER[-2], OUTER[-1], -1)):
        end = p if r == 1 else q            # close the open ends of the eaves
        d = (0, 1) if r == 1 else (1, 0)
        ring = [(end[0]+d[0]*o, end[1]+d[1]*o, z) for o, z in
                ((0, 46.55), (1.5, 46.95), (1.55, EAVE), (-.95, EAVE), (-.95, FLAT))]
        for i in range(1, 4):
            tri = (ring[0], ring[i], ring[i+1])
            m.tri(*(tri if r == -1 else tri[::-1]), COPPER)
            m.tri(*(tri[::-1] if r == -1 else tri), COPPER)
    ribbon(m, INNER, [(0, 46.75), (0, 47.2), (-.4, 47.2), (-.4, FLAT)], [BRICK, TILE, BRICK])
    ribbon(m, COURT+COURT[:1], [(0, 47.2), (-.4, 47.2), (-.4, FLAT)], [TILE, BRICK])
    ribbon(m, OUTER, [(0, 42.0), (.32, 42.2), (.32, 42.45), (0, 42.5)] if m.detail else
           [(.1, 42.05), (.1, 42.45)], [TRIM]*3)


def guest_floors(m):
    for k, (a, b) in enumerate(zip(OUTER, OUTER[1:])):
        w = m.wall(a, b)
        if a[1] == S and b[1] == S:
            prong(m, w, k)
        elif a[1] == BAR and b[1] == BAR:
            c = w.length/2
            windows(m, w, k, [c+t for t in (-8.4, -6.2, -1.1, 1.1, 6.2, 8.4)])
        else:
            bays = bay_line(w.length)
            south_first = b[1] > a[1]
            n = len(bays)
            log = 2 if south_first else n-3
            if a[1] == N:
                log = -1
            extra = {n//2+3} if n > 20 else set()
            windows(m, w, k, bays, {log}|extra, plain=a[0] == b[0] == W and not m.detail)   # narrow alley
            if b[1] == S:
                quoins(m, w, w.length, -1)
            if a[1] == S:
                quoins(m, w, 0, 1)
            if a[1] == N and b[1] == N:        # Grand Avenue
                quoins(m, w, 0, 1)
                quoins(m, w, w.length, -1)
            if a[0] == E and b[0] == E:        # stone-edged bay near the office tower
                quoins(m, w, w.length-17, 1)
                quoins(m, w, w.length, -1)
                z = SILL+2*STOREY+.1
                w.box(w.length-8.5, z, 7.6, 1.1, .35, TRIM, .55)
                rail(m, w, w.length-8.5, z+.35, 7.6, .95, .95, .6)
        if m.detail:                           # brackets below the copper eaves
            n = round(w.length/2.3)
            for i in range(n):
                s = w.length*(i+.5)/n
                a0, b0 = w.pt(s-.17, 46.05, .07), w.pt(s+.17, 46.05, .07)
                a1, b1 = w.pt(s-.17, 46.72, 1.25), w.pt(s+.17, 46.72, 1.25)
                m.quad(a0, b0, b1, a1, COPPER)
    for j, (a, b) in enumerate(zip(COURT, COURT[1:]+COURT[:1])):
        w = m.wall(a, b)
        windows(m, w, 20+j, bay_line(w.length, 4.1, 3), plain=True)
    for j, (a, b) in enumerate(((INNER[1], INNER[2]), (INNER[2], INNER[3]), (INNER[3], (PARTY, EAST_N)))):
        w = m.wall(a, b)
        windows(m, w, 30+j, bay_line(w.length, 4.1, 3), plain=True)


def pilaster(m, w, s, top=11.3):
    if not m.detail:
        w.panel(s, 0, .9, top, TRIM, .3)
    else:
        w.box(s, 0, .8, .42, top, TRIM, .2)
        w.box(s, 0, 1.0, .56, .9, SHADE, .28)
        w.box(s, top-1.15, 1.02, .6, .95, TRIM, .3)
        w.box(s, top-1.45, .9, .5, .14, SHADE, .26)


def portal(m, w, s, width, h, awning=None, lamp=False):
    """Tall arch in the stone base, with a blank awning or an open porch."""
    n = 10 if m.detail else 3
    w.arch(s, .1, width+.7, h+.4, TRIM, .07, n)
    w.arch(s, .12, width, h, VOID, .12, n)
    if awning:
        w.arch(s, 5.0, width, h-4.95, awning, .32, n)
        w.panel(s, 4.7, width, .5, awning, .5)
    for t in (-.27, .27):
        w.panel(s+t*width, .35, width*.42, 3.7, ROOM if lamp or t > 0 else PANE, .2)
    if m.detail:
        w.panel(s, 4.15, width, .16, IRON, .24)


def shops(m, w, s0, s1, n, awning=None, seed=0, rise=8.6):
    step = (s1-s0)/n
    for i in range(n):
        s = s0+step*(i+.5)
        if m.detail:
            w.panel(s, .5, step-1.7, rise, VOID, .06)
        w.panel(s, .75, step-2.1, 3.5, ROOM if (i*3+seed) % 4 == 1 else PANE, .12)
        if awning:
            a, b = w.pt(s-step/2+.95, 4.4, 1.0), w.pt(s+step/2-.95, 4.4, 1.0)
            c, d = w.pt(s+step/2-.95, 6.0, .12), w.pt(s-step/2+.95, 6.0, .12)
            m.quad(a, b, c, d, awning)
        w.panel(s, 6.2, step-2.1, 2.6, PANE, .12)
        if m.detail:
            for t in (-1/6, 1/6):
                w.panel(s+t*(step-2.1), .75, .1, 8.05, IRON, .15)
    for i in range(n+1):
        pilaster(m, w, s0+step*i)


def stone_base(m):
    front = m.wall((-48.8, FRONT), (49.3, FRONT))
    at = lambda x: x+48.8
    for j, (a, b) in enumerate(((W, A0), (A1, B0), (B1, E))):
        c = at((a+b)/2)
        for t in (-5.1, 0, 5.1):
            portal(m, front, c+t, 3.35, 9.3, None if j == 1 else AWNING, lamp=j == 1)
        for t in (-8.2, -7.1, -3.05, -2.05, 2.05, 3.05, 7.1, 8.2):
            pilaster(m, front, c+t)
        if j == 1:
            for t in (-7.65, -2.55, 2.55, 7.65):      # free-standing porch columns
                x, y = front.xy(c+t, .55)
                m.column(x, y, 0, .4, 9.2, TRIM, 10 if m.detail else 5)
            m.light(*front.xy(c, 1.2), 3.2, 8, "ffc987")
        else:
            m.light(*front.xy(c, 1.2), 3.4, 6, "ffc987")
    for j, (a, b) in enumerate(((A0, A1), (B0, B1))):
        shops(m, front, at(a)+.6, at(b)-.6, 4, GREEN, j)
        rail(m, front, at((a+b)/2), SILL+.02, b-a, -.3, 1.1)
    fifth = m.wall((49.3, FRONT), (49.3, EAST_N))
    fifth.panel(4.6, .3, 1.5, 3.3, VOID, .08)
    if m.detail:
        fifth.box(4.6, 3.7, 2.4, .4, .3, TRIM, .2)
    shops(m, fifth, 9.2, 54.6, 9, None, 2)
    # Canopy at the side door.
    fifth.box(37, 4.35, 6.5, 2.0, .35, IRON, 1.05)
    grand = m.wall((PARTY, 50.8), (-48.8, 50.8))
    shops(m, grand, .8, 21.6, 4, None, 1)
    for t in (-4.7, 0, 4.7):
        portal(m, grand, 29.15+t, 3.3, 8.6, None, True)
    shops(m, grand, 36.7, 57.5, 4, None, 3)
    grand.box(29.15, 4.5, 15.2, 2.0, .4, IRON, 1.05)
    m.light(*grand.xy(29.15, 1.4), 3.4, 8, "ffc987")
    alley = m.wall((-48.8, 50.8), (-48.8, FRONT))
    for i in range(12):
        alley.panel(5+i*8.25, 6.4, 2.0, 2.8, ROOM if i in (2, 7) else PANE, .06)
    path = [(PARTY, 50.8), (-48.8, 50.8), (-48.8, FRONT), (49.3, FRONT), (49.3, EAST_N)]
    ribbon(m, path, [(0, 11.75), (.2, 11.9), (.2, 12.3), (.62, 12.6), (.66, 13.05), (-.3, SILL+.02)]
           if m.detail else [(.02, 12.0), (.6, 12.55), (.6, 13.05), (-.3, SILL+.02)],
           [TRIM, SHADE, TRIM, TRIM, TRIM])
    if m.detail:
        for a, b in list(zip(path, path[1:])):
            w = m.wall(a, b)
            n = round(w.length/1.05)
            for i in range(n):
                w.panel(w.length*(i+.5)/n, 12.02, .5, .26, STONE, .24)


def tank(m, x, y, z, r, h):
    m.column(x, y, z, r, h, TANK, 12 if m.detail else 5, cap=False)
    m.column(x, y, z+h, r*1.06, .55, "6e6b5a", 12 if m.detail else 5, upper=0)


def hip(m, x, y, z0, eaves, top, w, d):
    m.box(x, y, z0, w, d, eaves-z0, BRICK, top=False, bottom=False)
    a = rectangle(x, y, w+.9, d+.9)
    k = min(w, d)*.46
    m.prism(a, eaves, top, TILE, cap=TILE, roof=rectangle(x, y, w-2*k, d-2*k))


def roof(m):
    z = REAR
    # Two tiled penthouses on the middle range and the long plant rooms on the west.
    hip(m, .6, 14.3, z, 52.1, 53.9, 17.6, 8.6)
    hip(m, -6.0, 37.0, z, 52.0, 53.4, 6.2, 7.6)
    m.box(7.1, 29.2, z, 5.0, 16.4, 49.97-z, BRICK, top=ROOF, bottom=False)
    m.box(2.2, 37.6, z, 5.4, 4.6, 50.0-z, BRICK, top=ROOF, bottom=False)
    tank(m, 2.3, 37.7, 50.0, 1.9, 1.7)
    m.box(-36.7, 21.5, z, 13.0, 16.8, 52.3-z, BRICK, top=ROOF, bottom=False)
    m.box(-37.5, 18, 52.3, 5.2, 4.6, .8, metal("8a8f90"), bottom=False)
    m.box(-36.7, .3, FLAT, 13.0, 14.4, 52.2-FLAT, BRICK, top=ROOF, bottom=False)
    m.box(-39.6, -1.0, 52.2, 6.4, 6.0, 1.95, metal("8b8478"), bottom=False)
    if m.detail:
        for t in (-1.5, 1.5):
            m.column(-39.6+t, -1.0, 54.15, 1.15, .22, IRON, 12)
    m.box(-36.8, 35.3, z, 12.9, 5.6, 50.1-z, BRICK, top=ROOF, bottom=False)
    for x in (-40.3, -33.0):
        tank(m, x, 35.3, 50.1, 2.2, 1.85)
    m.box(-27, 39.2, z, 14, 2.8, 48.6-z, BRICK, top=ROOF, bottom=False)
    # Elevator core with its raised landing deck. The pad is left without a number.
    m.box(.5, -13.6, FLAT, 19.6, 16.4, 52.4-FLAT, BRICK, top=ROOF, bottom=False)
    m.box(1.6, -13.4, 53.62, 14.2, 11.8, .34, "d6d2c4")
    if m.detail:
        for x in (-4.8, 1.6, 8.0):
            for y in (-18.6, -8.2):
                m.box(x, y, 52.4, .35, .35, 1.22, IRON, top=False, bottom=False)
        m.edge(rectangle(1.6, -13.4, 16.6, 14.0), 53.6, .1, IRON, 4)
        for (p, q), (s, r) in zip(edges(circle(1.6, -13.4, 3.1)), edges(circle(1.6, -13.4, 2.75))):
            m.quad((*p, 54.0), (*q, 54.0), (*r, 54.0), (*s, 54.0), "91434a")
    # Round tanks in pairs over the front stairs.
    for x, y, w, d, spots in (
            (-44.5, -17.2, 6.0, 8.8, ((0, 2.1), (0, -2.1))),
            (-34.3, -17.6, 6.0, 10.4, ((0, 2.7), (0, -2.4))),
            (-28.6, -14.9, 5.6, 5.8, ((0, 0),)),
            (32.0, -15.2, 9.6, 5.0, ((-2.2, 0), (2.3, 0))),
            (45.0, -17.8, 5.6, 7.4, ((0, 1.7), (0, -1.7)))):
        m.box(x, y, FLAT, w, d, 49.4-FLAT, BRICK, top=ROOF, bottom=False)
        for u, v in spots:
            tank(m, x+u, y+v, 49.4, 1.85, 1.45)
    for x in (-37.0, 2.8, 42.4):              # stair hatches near Olive Street
        m.box(x, -41.5, FLAT, 3.1, 4.9, 2.65, BRICK, top=ROOF, bottom=False)
    if m.detail:
        for x, y, h in ((-41, -33, 1.1), (-3.6, -35, 1.0), (4.5, -29, .8), (36.5, -36, 1.0), (43.5, -27, .9),
                        (38, -4, 1.0)):
            m.box(x, y, FLAT, 1.6, 1.3, h, metal("8d8a83"), bottom=False)


def terraces(m):
    for a, b, tint in ((A0, A1, ("a8343c", "e9e4d8", "31446e")), (B0, B1, ("2f6b78",)*3)):
        x = (a+b)/2
        foot, tip = (x, -49.4, SILL+.4), (x, -53.6, 20.0)
        m.beam(foot, tip, .09, metal("c9c6bd"), 5 if m.detail else 3)
        # Plain cloth hanging from the leaning pole.
        n = len(set(tint))
        rows = ("a8343c", "e9e4d8", "a8343c", "e9e4d8", "a8343c") if n > 1 else (tint[0],)
        def p(u, v):
            q = [s+(t-s)*(.97-.45*u) for s, t in zip(foot, tip)]
            return q[0]+2.6*v*.35, q[1], q[2]-2.3*v
        for i, c in enumerate(rows):
            u0, u1 = i/len(rows), (i+1)/len(rows)
            q = p(u0, 0), p(u0, 1), p(u1, 1), p(u1, 0)
            m.quad(*q, washed(c))
            m.quad(*q[::-1], washed(c))
        if n > 1:
            q = [(X+.03, y, z) for X, y, z in (p(0, 0), p(0, .45), p(.5, .45), p(.5, 0))]
            m.quad(*q, washed(tint[2]))
            q = [(X-.06, y, z) for X, y, z in q]
            m.quad(*q[::-1], washed(tint[2]))
        for i, h in enumerate((2.6, 3.4, 2.4, 3.1, 2.7)):
            m.tree(a+2.6+i*(b-a-5.2)/4, -47.2, SILL, h)


def build(m):
    masses(m)
    guest_floors(m)
    stone_base(m)
    roof(m)
    terraces(m)
