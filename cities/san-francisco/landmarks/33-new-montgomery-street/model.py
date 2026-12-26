"""33 New Montgomery Street. Local metres: +x runs along Stevenson Street away
from New Montgomery, +y runs toward Market Street. See source.json."""
from math import cos, pi, sin, tau
from zlib import crc32
from art import circle, edges, glass, metal, standing_seam, window

PLACE = dict(name="33 New Montgomery Street", at=[-122.4014525, 37.78866], angle=45,
             group="building", view=[-6, -5, 58, 18.25, 44, 2], detail=60,
             replace=[[(-20.5, -20.5), (9.8, -20.5), (9.8, 3), (15, 3), (15, 26),
                       (-3, 26), (-3, -4.5), (-20.5, -4.5)]])

STONE, TRIM, COPING = "d2c2b4", "dccfc2", "c4b0a1"
GRANITE, BELT = "86695f", "9a7d72"        # polished base
VAULT, ROOF, DECK = standing_seam("d9d1c9"), "dcd8d0", "b9b1a9"
DARK, FRAME = glass("3d4347"), metal("4b4743")
LIT = (window("7b6d59"), window("716759"), window("807461"))

STOREY, TOP, BASE = 3.99, 80.3, 8.48      # 18 office floors over a two-storey base
BREAKS = [BASE]+[round(TOP-STOREY*n, 2) for n in (9, 6, 5, 4, 3, 2, 1, 0)]
BAY, WIDE, TALL, SILL = 3.05, 2.05, 2.5, .8
W, E, EAST, S, BACK = -22.3, 9.95, 11.2, -22.0, -2.9
AXIS_X, AXIS_Y, MARKET = -5.55, -11.55, 6.2         # facade grids
A0, A1, SPRING, R = -16.68, -6.42, 81.3, 5.13       # arched bay and barrel vault
TX, TY, HALF, SHOULDER, TR = -5.52, -6.33, 5.12, 95.4, 4.15


def plan(z):
    """Outline just above height z. Terraces cut the street corners."""
    if z < BREAKS[1]:
        ring = [(W, S), (EAST, S), (EAST, -16.9), (E, -16.9)]
        west = [(W, BACK)]
    elif z < BREAKS[3]:
        ring = [(-19.45, S), (8.4, S), (8.4, -19.75), (EAST, -19.75), (EAST, -16.9), (E, -16.9)]
        west = [(W, BACK), (W, -19.75), (-19.45, -19.75)]
    else:
        ring = [(8.4, -19.75), (8.4, A0), (E, A0)]
        west = [(-19.45, BACK), (-19.45, A1), (W, A1), (W, A0), (-19.45, A0), (-19.45, -19.75)]
        if z < BREAKS[7]:
            ring = [(-16.9, S), (5.8, S), (5.8, -19.75)]+ring
            west.append((-16.9, -19.75))
    rows = (27.1, 24.0, 20.95, 17.3)
    n = sum(z >= b for b in BREAKS[2:8])            # floors of the Market cascade
    yo, ym, yc = rows[(n+1)//2 if n < 6 else 3], rows[n//2], rows[max(0, n-1)//2]
    north = [(E, 1.6), (16.5, 1.6), (16.5, yo), (14.8, yo), (14.8, ym), (11.7, ym), (11.7, yc),
             (8.2, yc), (8.2, yc-1), (4.2, yc-1), (4.2, yc), (.7, yc), (.7, ym),
             (-2.45, ym), (-2.45, yo), (-5.15, yo), (-5.15, BACK)]
    out = []
    for p in ring+north+west:
        if out and p == out[-1]:
            continue
        while len(out) > 1 and ((out[-2][0] == out[-1][0] == p[0]) or (out[-2][1] == out[-1][1] == p[1])):
            out.pop()
        out.append(p)
    return out


def exposed(a, b, above):
    """The stretch of an edge that has no wall standing on it."""
    k = 0 if a[1] == b[1] else 1                    # running axis
    sign = 1 if b[k] > a[k] else -1
    spans = [(0, abs(b[k]-a[k]))]
    for c, d in edges(above):
        if c[1-k] != a[1-k] or d[1-k] != a[1-k] or (d[k]-c[k])*sign <= 0:
            continue
        lo, hi = (c[k]-a[k])*sign, (d[k]-a[k])*sign
        spans = [s for p, q in spans for s in ((p, min(q, lo)), (max(p, hi), q)) if s[1]-s[0] > .05]
    return spans


def columns(wall):
    """Window centres on one shared grid per facade; one window on a short return."""
    if wall.length < 1.65:
        return []
    if wall.length < 4.6:
        return [wall.length/2]
    along_x = abs(wall.cs) > .5
    start = wall.a[0] if along_x else wall.a[1]
    sign = 1 if (wall.cs if along_x else wall.sn) > 0 else -1
    if along_x:
        axis = MARKET if wall.a[1] > 10 else AXIS_X
    else:
        axis = AXIS_Y if wall.a[0] < -6 or wall.a[1] < -2 and wall.a[0] < 12 else 8.8
    spots = [(axis+i*BAY-start)*sign for i in range(-9, 10)]
    return sorted(s for s in spots if WIDE/2+.3 < s < wall.length-WIDE/2-.3)


def screened(a, b):
    """Height below which a neighbour hides the wall."""
    if a[0] == b[0] and a[0] in (E, 16.5) or a[0] == b[0] == EAST or b[1] == a[1] == 1.6:
        return 27 if a[0] != EAST else 8
    if a[0] == b[0] == -5.15 or a[1] == b[1] == BACK:
        return 60
    return 0


def tint(wall, s, z):
    x, y = wall.xy(s)
    k = crc32(f"{x:.1f}/{y:.1f}/{z:.0f}".encode())
    return LIT[k//100 % 3] if k % 100 < 17 else DARK


def facade(m, wall, z0, z1, ground):
    floors = [z0+STOREY*i for i in range(round((z1-z0)/STOREY))]
    floors = [z for z in floors if z > ground]
    spots = columns(wall) if floors else []
    start = floors[0] if spots else z1
    if start > z0+.01:
        m.quad(wall.pt(0, z0), wall.pt(wall.length, z0), wall.pt(wall.length, start), wall.pt(0, start), STONE)
    if not spots:
        return
    # One dark pane sheet sits behind the stone grid. Lit rooms are single panels.
    wide = min(WIDE, wall.length-.7)
    q, d, face = wall.pt, (-.32 if m.detail else 0), (0 if m.detail else .07)
    if not m.detail and len(spots)*len(floors) <= len(spots)+len(floors)+2:
        m.quad(q(0, start), q(wall.length, start), q(wall.length, z1), q(0, z1), STONE)
        for z in floors:                            # separate panes cost less here
            for s in spots:
                wall.panel(s, z+SILL, wide, TALL if z < BREAKS[7]-1 else 1.85, tint(wall, s, z), .06)
        return
    m.quad(q(0, start, d), q(wall.length, start, d), q(wall.length, z1, d), q(0, z1, d), DARK)
    cuts = [0]+[s+e for s in spots for e in (-wide/2, wide/2)]+[wall.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        m.quad(q(a, start, face), q(b, start, face), q(b, z1, face), q(a, z1, face), STONE)
        if m.detail:                                # full-height reveals
            if a:
                m.quad(q(a, start, d), q(a, start, 0), q(a, z1, 0), q(a, z1, d), COPING)
            if b < wall.length:
                m.quad(q(b, start, 0), q(b, start, d), q(b, z1, d), q(b, z1, 0), COPING)
    low, lo, hi = start, cuts[1], cuts[-2]
    for z in floors+[z1]:
        sill = z+SILL if z < z1 else z1
        head = sill+(TALL if z < BREAKS[7]-1 else 1.85)
        m.quad(q(lo, low, face), q(hi, low, face), q(hi, sill, face), q(lo, sill, face), STONE)
        if z == z1:
            break
        if m.detail:
            m.quad(q(lo, sill, 0), q(hi, sill, 0), q(hi, sill, d), q(lo, sill, d), TRIM)
        for s in spots:
            shade = tint(wall, s, z)
            if shade is not DARK:
                wall.panel(s, sill, wide, head-sill, shade, d+.03)
        low = head


def parapet(m, wall, a, b, z, h=.85, back=.35):
    q = wall.pt
    m.quad(q(a, z), q(b, z), q(b, z+h), q(a, z+h), STONE)
    m.quad(q(a, z+h), q(b, z+h), q(b, z+h, -back), q(a, z+h, -back), TRIM)
    if m.detail:
        m.quad(q(b, z, -back), q(a, z, -back), q(a, z+h, -back), q(b, z+h, -back), STONE)


def shaft(m):
    for z0, z1 in zip(BREAKS, BREAKS[1:]):
        ring = plan(z0+.5)
        above = plan(z1+.5) if z1 < TOP else []
        m.cap(ring, z1, DECK if z1 < TOP else ROOF)
        ends = {}
        for a, b in edges(ring):
            wall = m.wall(a, b)
            facade(m, wall, z0, z1, screened(a, b))
            for lo, hi in exposed(a, b, above):
                if z1 == TOP and a[0] == b[0] and a[0] in (W, E):
                    if a[0] == W:
                        continue                    # the arched bay rises here
                    parapet(m, wall, A1-a[1], hi, z1)
                    continue
                parapet(m, wall, lo, hi, z1)
                for p in ([a] if lo == 0 else [])+([b] if hi == wall.length else []):
                    ends[p] = ends.get(p, 0)+1
        # Projecting corner stones finish each outer terrace corner.
        n = len(ring)
        for i, (x, y) in enumerate(ring):
            (px, py), (nx, ny) = ring[i-1], ring[(i+1) % n]
            if ends.get((x, y)) != 2 or x in (4.2, 8.2) or (x-px)*(ny-y)-(y-py)*(nx-x) <= 0:
                continue
            ix = sign(px-x) or sign(nx-x)
            iy = sign(py-y) or sign(ny-y)
            m.box(x+ix*.3, y+iy*.3, z1+.4, 1.25, 1.25, .55, TRIM)


def sign(v):
    return (v > 0)-(v < 0)


def base(m):
    ring = plan(1)
    m.sides(ring, -2.5, ring, BASE, GRANITE)
    # Street openings: position, width, sidewalk height.
    fronts = [((W, BACK), (W, S), [(2.75, 3.9), (8.65, 6.2), (15.35, 5.4)], .25),
              ((W, S), (EAST, S), [(3.6+6.55*i, 5.2) for i in range(5)], -.5),
              ((16.5, 27.1), (8.2, 27.1), [(4.15, 6.3)], 1.1),
              ((8.2, 26.1), (4.2, 26.1), [(2, 3.2)], 1.1),
              ((4.2, 27.1), (-5.15, 27.1), [(4.67, 7.2)], 1.1)]
    for a, b, spots, floor in fronts:
        wall = m.wall(a, b)
        for i, (s, w) in enumerate(spots):
            entry = i == 1 and a == (W, BACK) or w == 3.2
            shop = window("8a7860") if entry or crc32(f"{a}{i}".encode()) % 3 == 0 else DARK
            wall.panel(s, floor, w, 4.1-floor, shop, .06)
            wall.panel(s, 5.2, w, 2.6, DARK, .06)
            if m.detail:
                for k in range(1, 3):
                    wall.box(s-w/2+w*k/3, floor, .12, .12, 4.1-floor, FRAME, .1)
                    wall.box(s-w/2+w*k/3, 5.2, .12, .12, 2.6, FRAME, .1)
                wall.box(s, 4.1, w+.5, .35, 1.1, BELT, .15)      # blank sign band
                for e in (-1, 1):
                    wall.box(s+e*(w/2+.2), floor, .4, .35, 7.85-floor, BELT, .15)
        if spots[0][1] == 3.9 or a == (W, S):
            m.light(*wall.pt(wall.length/2, 3.6, 1.6), 6, "ffc98d")
        # Two belt courses with plain round bosses frame the third floor.
        for z in (BASE-.35, BASE+STOREY-.25):
            if m.detail:
                wall.box(wall.length/2, z, wall.length, .3, .75, BELT, .12)
                for s in columns(wall):
                    disc = [wall.pt(s+BAY/2+.24*cos(tau*k/8), z+.37+.24*sin(tau*k/8), .3) for k in range(8)]
                    if s+BAY/2 < wall.length-.3:
                        for k in range(1, 7):
                            m.tri(disc[0], disc[k], disc[k+1], GRANITE)
            else:
                wall.panel(wall.length/2, z, wall.length, .75, BELT, .1)


def arc(r, n, z=SPRING, c=AXIS_Y):
    return [(c+r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]


def ring_face(m, x, out, outer, inner, paint):
    """An arch band on an end wall. out is +1 or -1 along x."""
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        v = [(x, *a), (x, *b), (x, *d), (x, *c)]
        m.quad(*(v if out > 0 else v[::-1]), paint)


def vault(m):
    n = 20 if m.detail else 12
    curve = arc(R, n)
    for (y0, z0), (y1, z1) in zip(curve, curve[1:]):
        m.quad((W+.35, y0, z0), (E-.35, y0, z0), (E-.35, y1, z1), (W+.35, y1, z1), VAULT)
    m.quad((W, A0, TOP), (E, A0, TOP), (E, A0, SPRING), (W, A0, SPRING), STONE)
    m.quad((E, A1, TOP), (W, A1, TOP), (W, A1, SPRING), (E, A1, SPRING), STONE)
    for x, out in ((W, -1), (E, 1)):
        wall = [(x, A0, TOP), (x, A1, TOP), (x, A1, SPRING), (x, A0, SPRING)]
        m.quad(*(wall if out > 0 else wall[::-1]), STONE)
        centre = [(AXIS_Y, SPRING)]*(n+1)
        rim = arc(R+.14, n)
        ring_face(m, x, out, rim, centre, STONE)
        for (a, b) in zip(rim, rim[1:]):            # stone return over the vault
            v = [(x, *a), (x-out*.6, *a), (x-out*.6, *b), (x, *b)]
            m.quad(*(v[::-1] if out > 0 else v), TRIM)
        # Fan window, broken by the small arch above the centre bay.
        fan, low = 10, SPRING-.55
        glassy = lambda i: LIT[1] if i in (3, 7) else DARK
        o, k = arc(3.95, fan), arc(1.85, fan)
        for i in range(fan):
            ring_face(m, x+out*.05, out, o[i:i+2], k[i:i+2], glassy(i))
        for e in (-1, 1):
            y0, y1 = sorted((AXIS_Y+e*1.85, AXIS_Y+e*3.95))
            v = [(x+out*.05, y0, low), (x+out*.05, y1, low), (x+out*.05, y1, SPRING), (x+out*.05, y0, SPRING)]
            m.quad(*(v if out > 0 else v[::-1]), DARK)
        ring_face(m, x+out*.06, out, arc(1.0, fan), [(AXIS_Y, SPRING)]*(fan+1), DARK)
        if m.detail:
            ring_face(m, x+out*.22, out, arc(1.85, fan), arc(1.2, fan), TRIM)
            for i in range(fan+1):
                a = pi*i/fan
                m.beam((x+out*.08, AXIS_Y+1.85*cos(a), SPRING+1.85*sin(a)),
                       (x+out*.08, AXIS_Y+3.95*cos(a), SPRING+3.95*sin(a)), .055, FRAME, 3)
        # Slim pilasters run up either side of the centre windows.
        for e in (-1, 1):
            foot = BASE+STOREY+.5 if out < 0 else 28.5
            m.box(x+out*.1, AXIS_Y+e*1.52, foot, .24, .5, SPRING-foot, TRIM, top=False, bottom=False)


def clock(m, wall):
    n = 24 if m.detail else 16
    c, z = HALF, SHOULDER
    def at(a, r, out):
        return wall.pt(c+r*sin(a), z+r*cos(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad(at(b, 3.3, .06), at(a, 3.3, .06), at(a, 2.25, .06), at(b, 2.25, .06), "b08478")
        m.tri(at(0, 0, .06), at(b, 2.25, .06), at(a, 2.25, .06), "d9cdbd")
    for t, r in ((tau*(10+9/60)/12, 1.5), (tau*9/60, 2.6)):
        m.beam(at(t, -.4, .14), at(t, r, .14), .1, "3f3a38", 4)
    if m.detail:
        for i in range(12):
            m.beam(at(tau*i/12, 2.3, .08), at(tau*i/12, 3.25, .08), .05, "6d524b", 3)


def tower(m):
    lo, hi = -HALF, HALF
    ring = [(TX+x, TY+y) for x, y in ((lo, lo), (hi, lo), (hi, hi), (lo, hi))]
    m.prism(ring, TOP, SHOULDER, TRIM, cap=DECK)
    n = 14 if m.detail else 10
    arch = [(TR*cos(pi*i/n), SHOULDER+TR*sin(pi*i/n)) for i in range(n+1)]
    for a, b in edges(ring):                        # crossing vaults behind four round gables
        wall = m.wall(a, b)
        for (s, z), (t, w) in zip(arch, arch[1:]):
            m.tri(wall.pt(HALF, SHOULDER), wall.pt(HALF+s, z), wall.pt(HALF+t, w), TRIM)
            m.quad(wall.pt(HALF+s, z, 0), wall.pt(HALF+s, z, -HALF),
                   wall.pt(HALF+t, w, -HALF), wall.pt(HALF+t, w, 0), VAULT)
        clock(m, wall)
        if m.detail:                                # panel joints
            for z in (87.6, 89.6, 91.6):
                wall.panel(HALF, z, 2*HALF, .06, COPING, .03)
    for x in (lo, hi):
        for y in (lo, hi):
            m.box(TX+x*.93, TY+y*.93, SHOULDER-.75, 1.75, 1.75, .85, COPING)
    m.column(TX, TY, SHOULDER+TR-.1, .46, 116.0-SHOULDER-TR+.1, metal("c9c5be"), 8 if m.detail else 5, upper=.07)


def rooftop(m):
    m.box(1.4, -.6, TOP, 3.2, 4.6, 2.7, DECK, bottom=False)
    m.box(-5.4, .1, TOP, 9.4, 2.3, 1.2, DECK, bottom=False)
    m.box(2.6, 8.2, TOP, 3.4, 4.2, 1.7, metal("b7a9a2"), bottom=False)
    if m.detail:
        m.box(-2.2, 9.6, TOP, 1.6, 1.6, 1.3, metal("a59b94"), bottom=False)
        m.box(9.4, 11.5, TOP, 1.2, 1.2, .6, DECK, bottom=False)
        # Low plant in the slot beside the vault.
        for x in (-15.5, -13.2, -10.9, 1.8, 4.1):
            m.box(x, -18.1, TOP, 1.5, 1.3, 1.1, metal("7b7875"), bottom=False)
        for x in (-16.4, -14, 5.2, 7.6):
            m.box(x, -4.9, TOP, 1.5, 1.3, 1.1, metal("7b7875"), bottom=False)


def build(m):
    base(m)
    shaft(m)
    vault(m)
    tower(m)
    rooftop(m)
