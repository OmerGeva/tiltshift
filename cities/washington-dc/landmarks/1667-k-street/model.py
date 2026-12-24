"""1667 K Street NW, a 1983 precast office block facing Farragut Square.

Local metres follow the District's 2023 roof outline. One ring of spandrel
per storey and separate piers between them share the same outer plane, so
every visible face has a single owner. Glass sits in deep shaded reveals.
"""
from art import glass, metal, window, warm

PLACE = dict(
    name='1667 K Street NW',
    at=[-77.0381763, 38.9030215],
    angle=0,
    group='landmark',
    detail=60,
    replace=[[0.3, 0, 4, 4]],
    view=[-2, -4, 18, 18.3, 58, 38],
)

W, E, NE, S, N, STEP = -12.1, 11.72, 12.64, -31.4, 30.88, 11.45
SLOTS = ((-21.63, -19.19), (18.72, 20.94))   # surveyed recesses on 17th Street
KS = 1.2                                     # half width of the K Street recess
NOTCH, REVEAL, ARCADE = 1.03, .7, 1.73

SOFFIT, PITCH, BAND, FLOORS = 7.7, 3.1, 1.24, 10
HEAD = SOFFIT+PITCH*FLOORS                   # 38.7
ROOF, PARAPET = 40.19, 40.9                  # lidar median, estimated coping

STONE, LEDGE, SHADE = "e3dccf", "d6cfc2", "a59f95"
GRANITE, PANE, SHOP = "2b2d30", glass("2c3e51"), glass("222b33")
MULLION = metal("30373e")
ROOMS = [warm("4b4a45"), window("3c4852"), warm("45464a")]


def plan(slot=NOTCH, portal=0):
    """Counterclockwise outline. The recesses may be cut to any depth."""
    west = []
    cuts = [(SLOTS[1], slot), ((-8.71, -.89), portal), (SLOTS[0], slot)]
    for (a, b), d in cuts:
        if d:
            west += [(W, b), (W+d, b), (W+d, a), (W, a)]
    south = [(-KS, S), (-KS, S+slot), (KS, S+slot), (KS, S)] if slot else []
    return [(W, S), *south, (E, S), (E, STEP), (NE, STEP), (NE, N), (W, N), *west]


def inset(ring, d):
    """Offset an axis-aligned outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (a, b), (u, v) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(a-u) < 1e-9:
                px = x-d if v > b else x+d
            else:
                py = y+d if u > a else y-d
        out.append((px, py))
    return out


def band(m, ring, z, top, under=REVEAL, over=REVEAL):
    m.sides(ring, z, ring, top, STONE)
    m.cap(ring, top, LEDGE, [inset(ring, over)[::-1]])
    if m.detail or under > REVEAL:
        hole = inset(ring, under)
        for i in range(len(ring)):
            j = (i+1) % len(ring)
            m.quad((*ring[j], z), (*ring[i], z), (*hole[i], z), (*hole[j], z), SHADE)


def pier(w, a, b, z, top, left, right, paint):
    """Front face and the two reveals, zero depth where another wall meets."""
    w.panel((a+b)/2, z, b-a, top-z, paint, 0)
    m = w.model
    if left:
        m.quad(w.pt(a, z, -left), w.pt(a, z), w.pt(a, top), w.pt(a, top, -left), paint)
    if right:
        m.quad(w.pt(b, z), w.pt(b, z, -right), w.pt(b, top, -right), w.pt(b, top), paint)


def facades(m):
    """Walls with their piers (start, end, reveal depths) and window bays."""
    deep = REVEAL+NOTCH
    south, west = m.wall((W, S), (E, S)), m.wall((W, N), (W, S))
    north, east = m.wall((NE, N), (W, N)), m.wall((NE, STEP), (NE, N))
    blind = m.wall((E, S), (E, STEP))
    r = REVEAL
    k = -W
    L = E-W
    sp = [(0, 1.5, 0, r), (k-KS-1.35, k-KS, r, deep), (k+KS, k+KS+1.35, deep, r), (L-1.5, L, r, 0)]
    a1, a0 = N-SLOTS[1][1], N-SLOTS[1][0]
    b1, b0 = N-SLOTS[0][1], N-SLOTS[0][0]
    wp = [(0, 1.5, 0, r), (a1-1.35, a1, r, deep), (a0, a0+1.35, deep, r)]
    first, last = a0+1.35, b1-1.35
    step = (last-first+1.3)/4
    wp += [(first+step*i-1.3, first+step*i, r, r) for i in (1, 2, 3)]
    wp += [(b1-1.35, b1, r, deep), (b0, b0+1.35, deep, r), (N-S-1.5, N-S, r, 0)]
    nl = NE-W
    np = [(0, 1.5, 0, r), (8.3, 9.5, r, r), (15.8, 17.0, r, r), (nl-1.5, nl, r, 0)]
    el = N-STEP
    ep = [(0, 1.3, 0, r), (6.5, 7.6, r, r), (12.4, 13.5, r, r), (el-1.5, el, r, 0)]
    return [(south, sp), (west, wp), (north, np), (east, ep), (blind, [(0, blind.length, 0, 0)])]


def build(m):
    walls = facades(m)
    ring, portal = plan(), plan(portal=REVEAL-.02)

    # Shaded glazing behind the frame. The top floor steps back to a loggia.
    core = inset(ring, REVEAL)
    m.sides(core, SOFFIT, core, HEAD-PITCH+BAND, PANE)
    west, wp = walls[1]
    lo, hi = N-wp[6][0], N-wp[2][1]
    back = W+3.0
    top = []
    for p in core:
        top.append(p)
        if abs(p[0]-(W+REVEAL)) < 1e-6 and abs(p[1]-(SLOTS[1][0]-REVEAL)) < 1e-6:
            top += [(W+REVEAL, hi), (back, hi), (back, lo), (W+REVEAL, lo)]
    z = HEAD-PITCH+BAND
    m.sides(top, z, top, HEAD, PANE)
    x0 = W+REVEAL
    m.quad((x0, lo, z), (back, lo, z), (back, hi, z), (x0, hi, z), LEDGE)
    m.quad((x0, hi, HEAD), (back, hi, HEAD), (back, lo, HEAD), (x0, lo, HEAD), SHADE)

    # Two storeys of dark glass and granite recessed behind the arcade.
    m.sides(inset(ring, ARCADE), -2.4, inset(ring, ARCADE), SOFFIT, SHOP)

    for j in range(FLOORS):
        z = SOFFIT+PITCH*j
        band(m, ring if j else portal, z, z+BAND, REVEAL if j else ARCADE)
    band(m, ring, HEAD, HEAD+.85)

    # Upper parapet with the characteristic open notch above each slot.
    crown = plan(2.05)
    m.sides(crown, HEAD+.85, crown, PARAPET, STONE)
    lip = inset(crown, .36)
    m.cap(crown, PARAPET, "c9c6be", [lip[::-1]])
    m.sides(lip[::-1], ROOF, lip[::-1], PARAPET, LEDGE)
    for a, b in SLOTS:
        m.quad(*[(x, y, HEAD+.86) for x, y in ((W+NOTCH, a), (W+2.05, a), (W+2.05, b), (W+NOTCH, b))], LEDGE)
    m.quad(*[(x, y, HEAD+.86) for x, y in ((-KS, S+NOTCH), (KS, S+NOTCH), (KS, S+2.05), (-KS, S+2.05))], LEDGE)

    for f, (w, piers) in enumerate(walls):
        for a, b, left, right in piers:
            for j in range(FLOORS):
                z = SOFFIT+PITCH*j
                pier(w, a, b, z+BAND, z+PITCH, left, right, STONE)
            l, r = [d+1.03 if d else 0 for d in (left, right)]
            pier(w, a, b, -2.4, 3.1, l, r, GRANITE if f < 4 else STONE)
            pier(w, a, b, 3.1, SOFFIT, l, r, STONE)
        for k, (p, q) in enumerate(zip(piers, piers[1:])):
            slot = p[3] > REVEAL
            a, b = p[1], q[0]
            depth = p[3]
            n = 1 if slot else 5 if f < 3 else 4
            pane = (b-a)/n
            for j in range(FLOORS):
                z = SOFFIT+PITCH*j+BAND
                h = PITCH-BAND
                loggia = f == 1 and 2 <= k <= 5 and j == FLOORS-1
                out = -3.0 if loggia else -depth
                # Rooms are occupied in pairs of panes, the same at any scale.
                seed = (j*j*7+j*13+k*k*11+k*5+f*17+j*k*3) % 19
                if seed in (2, 7, 11, 16) and not slot and not loggia:
                    i = (j*3+k*2+f) % (n-1)
                    w.panel(a+pane*(i+1), z+.06, pane*2-.12, h-.12, ROOMS[(j+k+f) % 3], out+.03)
                if not m.detail or slot:
                    continue
                for i in range(1, n):
                    w.panel(a+pane*i, z, .085, h, MULLION, out+.06)
                # Canted end panes beside the outer corners.
                if not loggia and f < 2 and k in (0, len(piers)-2):
                    c = a if k == 0 else b
                    s = 1 if k == 0 else -1
                    ends = [(c, -.3), (c+s*.82, -REVEAL+.02)]
                    (s0, o0), (s1, o1) = ends[::s]
                    m.quad(w.pt(s0, z, o0), w.pt(s1, z, o1), w.pt(s1, z+h, o1), w.pt(s0, z+h, o0), glass("527087"))

            # Street level. A few shops stay open behind dark metal frames.
            out = -depth-1.03
            if slot:
                continue
            entry = f == 1 and k == 4
            for i in range(n):
                s = a+pane*(i+.5)
                if f < 2 and (entry and i in (1, 2, 3) or not entry and (i*3+k*2+f) % 5 in (0, 2)):
                    w.panel(s, .35, pane-.2, 2.75, ROOMS[0 if entry else 1], out+.04)
                if m.detail and i:
                    w.panel(a+pane*i, 0, .1, SOFFIT, MULLION, out+.07)
            w.panel((a+b)/2, 3.45, b-a, .8, GRANITE, out+.09)

    # Black two-storey entrance portal on 17th Street.
    a, b = N+.89, N+8.71
    west.panel((a+b)/2, SOFFIT, b-a, BAND, GRANITE, -REVEAL+.05)
    if m.detail:
        west.box((a+b)/2, 3.5, b-a, .9, .2, metal("555b60"), -ARCADE+.2)

    # Planted roof with pale paths, a terrace and a long plant room.
    m.cap(lip, ROOF, "7f8566")
    path, z = "c8c6bd", ROOF+.05

    def flat(x, y, u, v, h, paint):
        m.quad((x, y, h), (u, y, h), (u, v, h), (x, v, h), paint)
    flat(-9.3, -6.5, -8.6, 28.2, z, path)
    flat(-8.6, 27.5, 9.4, 28.2, z, path)
    flat(8.7, 13.7, 9.4, 27.5, z, path)
    flat(-8.6, 20.0, 8.7, 20.6, z, path)
    flat(6.3, -19, 9.4, 13.7, z, "b7b4aa")
    flat(-9.3, -28, 1.0, -22.2, z, "dedbd2")
    flat(-9.3, -22.2, -5.7, -6.5, z, "cfccc3")

    wall, deck = "b8b1a5", "8f9293"
    x, u, y, mid, v, t = -5.7, 6.2, -18.9, 12.3, 18.4, 45.2
    m.prism([(x, y), (u, y), (u, mid), (x, mid)], ROOF, t, wall, deck)
    # Cooling equipment stands in an open well at the north end.
    yard = [(x, mid), (u, mid), (u, v), (x, v)]
    well = [(x+.3, mid), (u-.3, mid), (u-.3, v-.3), (x+.3, v-.3)]
    for i in (1, 2, 3):
        a, b = yard[i], yard[(i+1) % 4]
        c, d = well[i], well[(i+1) % 4]
        m.quad((*a, ROOF), (*b, ROOF), (*b, t), (*a, t), wall)
        m.quad((*d, ROOF+.8), (*c, ROOF+.8), (*c, t), (*d, t), "8d8a82")
        m.quad((*a, t), (*b, t), (*d, t), (*c, t), "d0ccc2")
    flat(x+.3, mid, u-.3, v-.3, ROOF+.8, "55595b")
    m.box(-1.5, 15.2, ROOF+.8, 6.6, 4.4, 3.0, "8d9597", bottom=False)
    m.box(-2.2, -20.55, ROOF, 7.0, 3.3, 2.9, "44494e", bottom=False)
    m.box(8.4, -23.0, ROOF, 2.4, 4.4, 2.3, "c3c6c4", bottom=False)

    if not m.detail:
        return
    for cx in (-3.1, .1):
        m.column(cx, 15.2, ROOF+3.8, 1.35, .35, "3c4449", 14, cap="272d31")
        for i in range(2):
            m.box(cx, 15.2, ROOF+4.17, 2.4, .26, .05, metal("c1c7c8"), .6+i*1.571, bottom=False)
    for i in range(11):
        m.box(7.5, -14.5+i*2.45, z, 1.0, 1.15, 1.15 if i % 3 else 1.5, "a5abab", bottom=False)
        m.column(7.5, -14.5+i*2.45, z+(1.16 if i % 3 else 1.51), .38, .05, "3b4246", 8)
    m.rail([(5.9, 7.2, ROOF+.4), (11.2, 7.2, ROOF+.4)], .09, "c8b872", 4)
    m.column(-1.8, -10.3, t, .42, .8, metal("a9adad"), 8)
    m.column(1.6, 19.4, ROOF, .4, 1.5, metal("c5c8c6"), 8)
    m.column(1.9, -20.7, ROOF, .4, 1.3, metal("c5c8c6"), 8)
    # Hedges in planters and a few tables on the terrace.
    for i in range(8):
        m.box(-9.0, -27.2+i*2.45, z, .62, 1.3, .95, "566a43", bottom=False)
    for i in range(6):
        m.box(-7.2+i*1.42, -27.65, z, 1.05, .62, .95, "566a43", bottom=False)
    for cx in (-4.9, -2.4):
        for cy in (-25.4, -23.4):
            m.box(cx, cy, z, 1.25, .8, .72, "a3a19b", bottom=False)
