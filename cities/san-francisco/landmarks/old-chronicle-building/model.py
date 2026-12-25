"""Old Chronicle Building, 690 Market Street. Local metres. See source.json."""
from math import cos, pi, sin
from art import along, ashlar, brick, glass, metal, window

PLACE = dict(
    name="Old Chronicle Building", at=[-122.4032246, 37.7882649], angle=0,
    group="building", view=[1, -3, 46, 18.05, 58, 14], detail=62,
    replace=[[[-19.3, 14.5], [3.7, 18], [8.5, 18.8], [16, 11.7], [22.6, 5.4], [23.5, 2.1],
              [7.5, -15.6], [7.8, -16.1], [-1, -20], [-13.6, -21], [-17.3, -.7]]])

RED = brick("9f5444")
RED_TRIM = "934c3e"
TERRA = "aa6250"
STONE = ashlar("8f6d61")
STONE_TRIM = "a3847a"
SHOPWALL = "86685d"
GREEN = metal("3f5550")
CREAM = ashlar("cfbd99")
CREAM_TRIM = "dccdac"
REAR = "c6b592"
EAVE = metal("3b3f41")
ROOF = "c4beb1"
DECK = "a99f8e"
PLANT = metal("a9aca9")
FRAME = metal("4a4540")
SASH = metal("5d6468")
DARK = glass("3c4c55")
PANE = glass("5b7484")
SHOP = glass("313c42")
BASE = -3

# Street line, counterclockwise, then the rear walls that rise above neighbours.
NW, SW, S2, S3, E = (-18.5, 12.4), (-13.1, -21.1), (0, -19.4), (6.3, -16.9), (22.1, 0)
REAR_LOW = [E, (18.5, 3.6), (10.8, 11.3), (11.7, 12.4), (6.8, 17.1), (4.8, 18),
            (-1.9, 16.9), (-1.75, 15.2), NW]
JOG = along(NW, SW, 19.9/33.93)          # the tall annex meets the older building
STREET = [JOG, SW, S2, S3, E]
OLD_TOP, ANNEX_TOP = 48.7, 66.3

# Tower above, measured at the wall face. A is its Kearny face, B its Market face.
A0, A1, INNER, B0, B1 = (-18.1, 12.45), (-14.1, -10.5), (2.4, -8.1), (5.4, -11.25), (19.1, 2.9)
TOWER = [A0, A1, INNER, B0, B1, (17.2, 4.9), (18.1, 6.1), (15.6, 8.6), (14.5, 7.7),
         (10.8, 11.3), (11.6, 12.4), (6.8, 17.1), (4.75, 18), (-1.9, 16.9), (-1.75, 15.2)]
TOP, WEST_TOP, BAY_TOP = 96.5, 81.4, 85.2
WEST = [A1, (-13.05, -16.6), (-3.1, -15.1), (-2.5, -8.8)]
BAY = [(-2.5, -8.8), (-3.1, -15.1), (-2.6, -17.1), (5.9, -13.25), (5.1, -11.35), INNER]
SILL, STOREY = 50.2, 3.93

# Sill and head of the ordinary storeys in the red fronts.
LOWER = [(8.9, 11.5), (12.95, 15.2), (16.3, 18.8)]
ARCADE = [(20.1, 22.5), (23.7, 26.2), (27.4, 30)]
UPPER = [(39.7, 41.7), (43.4, 45.5)]


def lit_room(floor, bay, side):
    return (floor*37+bay*61+floor*bay*17+side*29) % 101 < 19


def group(m, wall, s, z, top, n, pitch, w, floor, bay, side, trim=RED_TRIM, dark=DARK, out=.05):
    """Several narrow sashes. Afar the dark ones merge and occupied ones stay."""
    whole = pitch*(n-1)+w
    if not m.detail:
        wall.panel(s, z, whole, top-z, dark, out)
    for i in range(n):
        t = s+(i-(n-1)/2)*pitch
        on = lit_room(floor, bay*4+i, side)
        if m.detail or on:
            wall.panel(t, z, w, top-z, window("6b767a") if on else dark, out if m.detail else out+.06)
        if m.detail:
            wall.panel(t, (z+top)/2-.05, w, .1, SASH, out+.04)
    if m.detail:
        wall.box(s, z-.24, whole+.4, .34, .24, trim, .1)
        wall.box(s, top, whole+.3, .24, .22, trim, .08)
        for i in range(n+1):
            t = s+(i-n/2)*pitch
            wall.panel(t, z, max(.12, pitch-w), top-z, trim, out+.08)


def moulding(m, path, z, h, out, tint, back=0):
    """A mitred course on an open path of outer walls."""
    lines = [m.wall(a, b) for a, b in zip(path, path[1:])]
    def offset(d):
        ring = [lines[0].xy(0, d)]
        for p, q in zip(lines, lines[1:]):
            nx, ny = p.sn+q.sn, -p.cs-q.cs
            k = 2*d/(nx*nx+ny*ny)
            ring.append((q.a[0]+nx*k, q.a[1]+ny*k))
        return ring+[lines[-1].xy(lines[-1].length, d)]
    a, b = offset(out), offset(back)
    for i in range(len(path)-1):
        m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], z+h), (*a[i], z+h), tint)
        m.quad((*a[i], z+h), (*a[i+1], z+h), (*b[i+1], z+h), (*b[i], z+h), tint)
        m.quad((*b[i], z), (*b[i+1], z), (*a[i+1], z), (*a[i], z), tint)
    m.quad((*b[0], z), (*a[0], z), (*a[0], z+h), (*b[0], z+h), tint)
    m.quad((*a[-1], z), (*b[-1], z), (*b[-1], z+h), (*a[-1], z+h), tint)


def eave(m, path, z, out=.98):
    """The tower's dark flat sunshades, held off the wall on pale brackets."""
    moulding(m, path, z, .2, out, EAVE)
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        wall = m.wall(a, b)
        n = max(2, round(wall.length/2.8))
        for i in range(n):
            wall.box((i+.5)*wall.length/n, z-.32, .16, out*.85, .3, CREAM_TRIM, out*.43, False)


def arch_bay(m, wall, s, w, bay, side):
    """Three storeys of paired sashes gathered under one round arch."""
    for f, (z, top) in enumerate(ARCADE):
        group(m, wall, s, z, top, 2, w*.46, w*.38, 4+f, bay, side)
    r, z = w*.45, 31.1
    glow = lit_room(7, bay*4, side)
    wall.arch(s, z, 2*r, r+.25, window("6b767a") if glow else DARK, .06, 10 if m.detail else 6)
    if not m.detail:
        return
    n = 10
    for j in range(n):
        t, u = pi*j/n, pi*(j+1)/n
        c = z+.25
        inner = [wall.pt(s+r*cos(q), c+r*sin(q), .2) for q in (t, u)]
        outer = [wall.pt(s+(r+.42)*cos(q), c+(r+.42)*sin(q), .2) for q in (t, u)]
        m.quad(inner[0], outer[0], outer[1], inner[1], TERRA)
    for t in (-.55, 0, .55):
        wall.panel(s+t*r, z, .1, r*(.82 if t else .98)+.25, SASH, .1)
    for t in (-1, 1):
        x, y = wall.xy(s+t*(r+.22), .1)
        m.column(x, y, 19.8, .17, 10.9, TERRA, 6, None, False)
        wall.box(s+t*(r+.22), 30.6, .55, .4, .5, GREEN, .12)


def old_front(m, wall, bays, w, side, triple=None):
    """The 1890 fronts, all windows aligned under the great arches."""
    for i, s in enumerate(bays):
        for f, (z, top) in enumerate(LOWER):
            group(m, wall, s, z, top, 2, w*.46, w*.36, 1+f, i, side,
                  STONE_TRIM if f == 0 else RED_TRIM)
        arch_bay(m, wall, s, w, i, side)
        group(m, wall, s, 35.4, 37.9, 2, w*.45, w*.39, 8, i, side, TERRA)
        for f, (z, top) in enumerate(UPPER):
            group(m, wall, s, z, top, 3, w*.31, w*.23, 9+f, i, side)


def annex_front(m, wall):
    """Three triple-window bays, repeated up to the dark cornice and attic."""
    floors = LOWER+ARCADE+[(31.4, 33.8), (35.4, 37.9)]+UPPER
    floors += [(47.3, 49.4), (51.1, 53.2), (54.9, 57), (58.6, 60.7), (63, 65)]
    for i, s in enumerate((4, 10, 16)):
        for f, (z, top) in enumerate(floors):
            group(m, wall, s, z, top, 3, 1.5, 1.02, 1+f, i, 0, STONE_TRIM if f == 0 else RED_TRIM)
    if m.detail:
        for s in (1.1, 7, 13, 18.9):
            wall.box(s, 47, .6, .3, 14.6, RED_TRIM, .1, False)


def shops(m, wall, bays, w):
    for i, s in enumerate(bays):
        wall.panel(s, .6 if wall.a != NW else 1.4, w, 5.4 if wall.a != NW else 4.6, SHOP, .06)
        if i % 3 == 1:
            wall.panel(s-w*.24, 3.1, w*.4, 2, window("6a6c66"), .12)
        if m.detail:
            wall.panel(s, 5.1, w, .16, FRAME, .16)
            for t in (-.5, 0, .5):
                wall.box(s+t*w, .4, .13, .2, 5.7, FRAME, .1, False)
            wall.box(s, 6.05, w+.5, .3, .3, STONE_TRIM, .1)


def oriel(m, wall):
    """A polygonal window bay on a tapering stone corbel over the entrance."""
    def ring(k):
        pts = [(1.0, 0), (1.85, .9), (4.95, .9), (5.8, 0)]
        return [wall.xy(3.4+(s-3.4)*k, .02+d*k) for s, d in pts]
    full, foot = ring(1), ring(.35)
    for i in range(3):
        m.quad((*foot[i], 9.6), (*foot[i+1], 9.6), (*full[i+1], 12.2), (*full[i], 12.2), STONE_TRIM)
        m.quad((*full[i], 12.2), (*full[i+1], 12.2), (*full[i+1], 38.5), (*full[i], 38.5), RED)
    m.cap(full[::-1] if m.wall(full[0], full[1]).cs < 0 else full, 38.5, RED_TRIM)
    floors = LOWER[1:]+ARCADE+[(31.2, 33.2), (35.5, 37.7)]
    for i in range(3):
        face = m.wall(full[i], full[i+1])
        for f, (z, top) in enumerate(floors):
            if i == 1:
                group(m, face, face.length/2, z, top, 2, 1.45, 1.05, 2+f, 0, 5, TERRA)
            else:
                group(m, face, face.length/2, z, top, 1, 1, .72, 2+f, i, 6, TERRA)
        if m.detail:
            for z in (12.2, 19.2, 22.75, 26.5, 30.3, 34.2, 38.2):
                face.box(face.length/2, z, face.length+.12, .3, .5, TERRA, .06)
    if m.detail:
        for p in full[1:3]:
            m.column(*p, 12.7, .16, 21.5, TERRA, 6, None, False)


def tower_windows(m, wall, spots, side, floors=range(12), rear=False):
    """spots holds centre, width and number of sashes for each window."""
    for f in floors:
        z = SILL+STOREY*f
        for i, (s, w, n) in enumerate(spots):
            if not m.detail:
                wall.panel(s, z, w, 2.25, PANE, .1 if rear else .05)
            for j in range(n):
                t = s+(j+.5-n/2)*w/n
                on = lit_room(f+11, i*4+j, side)
                if m.detail or on:
                    wall.panel(t, z, w/n-.1, 2.25, window("6f7f88") if on else PANE,
                               .12 if rear and m.detail else .06 if m.detail else .16)
            if m.detail and not rear:
                wall.panel(s, z, w+.16, 2.33, SASH, .03)
                wall.box(s, z-.2, w+.3, .24, .18, CREAM_TRIM, .06)


def fins(m, wall, spots, z, top):
    if m.detail:
        for s in spots:
            for t in (-.22, .22):
                wall.box(s+t, z, .16, .26, top-z, CREAM_TRIM, .08, False)


def evenly(length, n, w, k=2, margin=.4):
    return [(margin+(length-2*margin)*(i+.5)/n, w, k) for i in range(n)]


def build(m):
    # Lower building. Each zone of wall is a single surface.
    for a, b in zip([NW]+STREET, STREET):
        for z, top, tint in ((BASE, 7.7, SHOPWALL), (7.7, 12, STONE), (12, OLD_TOP, RED)):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    for a, b in zip(REAR_LOW, REAR_LOW[1:]):
        m.quad((*a, BASE), (*b, BASE), (*b, OLD_TOP), (*a, OLD_TOP), REAR)
    m.cap([NW, SW, S2, S3]+REAR_LOW[:-1], OLD_TOP-.25, DECK)

    kearny, annex = m.wall(JOG, SW), m.wall(NW, JOG)
    south, entry, market = m.wall(SW, S2), m.wall(S2, S3), m.wall(S3, E)
    annex_front(m, annex)
    old_front(m, south, (4, 9.15), 4, 1)
    old_front(m, market, (3.95, 9.05, 14.3, 19.4), 4, 2)
    old_front(m, kearny, (7.1,), 4.6, 3)
    for k, s in enumerate((2.4, 11.8)):      # narrow lights beside the Kearny arch
        for f, (z, top) in enumerate(LOWER+ARCADE+[(31.3, 33.3), (35.4, 37.9)]+UPPER):
            group(m, kearny, s, z, top, 1, 1.2, 1, 1+f, k, 7)
    for f, (z, top) in enumerate(UPPER):
        group(m, entry, 3.4, z, top, 3, 1.35, .98, 9+f, 0, 4)
    group(m, entry, 3.4, *LOWER[0], 2, 4.2, 1, 1, 0, 4, STONE_TRIM)
    oriel(m, entry)

    shops(m, annex, (4, 10, 16), 4.7)
    shops(m, kearny, (3, 9.6), 4.6)
    shops(m, south, (4, 9.4), 4)
    shops(m, market, (3.95, 9.05, 14.3, 19.4), 4)
    entry.arch(3.4, .3, 3.5, 5, SHOP, .08, 12 if m.detail else 6)
    entry.panel(3.4, 1, 1.5, 2.4, window("8a7a63"), .14)
    if m.detail:
        for j in range(9):                   # rough voussoirs of the entrance arch
            t = pi*(j+.5)/9
            u, v = 2.15*cos(t), 3.55+2.15*sin(t)
            entry.box(3.4+u, v-.3, .62, .4, .6, STONE_TRIM, .14)
        for s in (.9, 5.9):
            entry.box(s, 0, .8, .4, 3.5, STONE_TRIM, .12)

    whole = [NW]+STREET[1:]
    moulding(m, whole, 7.55, .5, .35, STONE_TRIM)
    if m.detail:
        moulding(m, whole, 11.9, .35, .2, STONE_TRIM)
        moulding(m, whole, 19.25, .3, .2, TERRA)
        moulding(m, STREET, 30.75, .22, .13, TERRA)
        moulding(m, STREET, 46.9, .5, .3, GREEN)
    moulding(m, STREET, 47.4, OLD_TOP-47.4, .72, GREEN, -.3)

    # The later Kearny Street annex stands above the old cornice.
    ia, ib = annex.xy(0, -1.4), annex.xy(annex.length, -1.4)
    m.quad((*NW, OLD_TOP), (*JOG, OLD_TOP), (*JOG, ANNEX_TOP), (*NW, ANNEX_TOP), RED)
    m.quad((*JOG, OLD_TOP), (*ib, OLD_TOP), (*ib, ANNEX_TOP), (*JOG, ANNEX_TOP), RED)
    m.quad((*ia, OLD_TOP), (*NW, OLD_TOP), (*NW, ANNEX_TOP), (*ia, ANNEX_TOP), RED)
    m.quad((*NW, ANNEX_TOP), (*JOG, ANNEX_TOP), (*ib, ANNEX_TOP), (*ia, ANNEX_TOP), RED_TRIM)
    moulding(m, [NW, JOG], 61.25, .5, 1.05, EAVE)
    moulding(m, [NW, JOG], 65.75, .55, .4, RED_TRIM)
    if m.detail:
        for i in range(20):
            annex.box(.5+i, 60.95, .22, .7, .3, RED_TRIM, .4, False)

    # Cream tower and its two stepped southern bays.
    z = OLD_TOP-.3
    m.prism(TOWER, z, TOP, CREAM, cap=ROOF)
    for ring, top in ((WEST, WEST_TOP), (BAY, BAY_TOP)):
        for a, b in list(zip(ring, ring[1:])):
            if (a, b) != (BAY[0], BAY[1]) or ring is WEST:
                m.quad((*a, z), (*b, z), (*b, top), (*a, top), CREAM)
        m.cap(ring, top, DECK)
    m.quad((*BAY[0], WEST_TOP), (*BAY[1], WEST_TOP), (*BAY[1], BAY_TOP), (*BAY[0], BAY_TOP), CREAM)

    wa, wm = m.wall(A0, A1), m.wall(B0, B1)
    ws, wo, wk = m.wall(WEST[1], WEST[2]), m.wall(BAY[2], BAY[3]), m.wall(A1, WEST[1])
    pairs = evenly(wa.length, 8, 1.75)
    tower_windows(m, wa, pairs, 8, range(4, 12))
    tower_windows(m, wa, pairs[7:], 8, range(4))
    tower_windows(m, wm, evenly(wm.length, 7, 1.75), 9)
    tower_windows(m, ws, [(2.45, 4.5, 4), (7.5, 1.9, 2)], 10, range(8))
    tower_windows(m, wk, [(1.4, 1.3, 1), (4.7, 2.6, 2)], 11, range(8))
    tower_windows(m, wo, [(2.7, 2.2, 2), (6.9, 2.2, 2)], 12, range(9))
    high = m.wall(A1, INNER)
    tower_windows(m, high, [(2.45, 4.5, 4), (7.5, 1.9, 2), (12, 2.4, 2)], 13, range(9, 12))
    north = m.wall(TOWER[-1], A0)
    tower_windows(m, north, evenly(north.length, 5, 1.75), 14, range(-4, 12), True)
    for i, n in ((13, 0), (12, 2), (10, 2), (8, 2), (6, 1), (4, 0)):
        if n:
            wall = m.wall(TOWER[i], TOWER[i+1])
            tower_windows(m, wall, evenly(wall.length, n, 1.7), 15+i, range(0 if i == 6 else -4, 12), True)
    fins(m, wm, [2.8*k+.05 for k in (1, 3, 5)]+[19.2], z, TOP-.3)
    fins(m, wo, (.55, 4.8, 8.7), z, BAY_TOP-.3)
    fins(m, ws, (5.65,), z, WEST_TOP-.3)
    fins(m, wa, (5.9, 11.6, 17.4), ANNEX_TOP, TOP-.3)

    west_line = [A1, WEST[1], WEST[2]]
    bay_line = [BAY[1], BAY[2], BAY[3], BAY[4]]
    for level in (61.4, 69.6, WEST_TOP-.15):
        eave(m, west_line, level)
    for level in (69.6, WEST_TOP-.15, BAY_TOP-.15):
        eave(m, bay_line, level, .92)
    eave(m, [TOWER[-1], A0, A1, INNER, B0, B1], TOP-.15, 1.3)
    if m.detail:                             # terrace balustrades
        for line, top in ((west_line, WEST_TOP), (bay_line, BAY_TOP)):
            m.rail([(*p, top+1.05) for p in line], .05, SASH, 4)
            for a, b in zip(line, line[1:]):
                n = max(1, round(m.wall(a, b).length/2))
                for i in range(n+1):
                    m.beam((*along(a, b, i/n), top), (*along(a, b, i/n), top+1.05), .04, SASH, 4)

    # Open-topped mechanical screen, lift house and roof plant, placed by survey.
    core = [(-5, 8.4), (-3, -4.9), (1.6, -4), (8.5, 3.5), (2.9, 9.4)]
    well = [(-4.05, 4.9), (-2.65, -4.45), (1.4, -3.6), (7.9, 3.5), (6.3, 5.1)]
    m.sides(core, TOP, core, 100.6, CREAM_TRIM)
    m.cap(core, 100.6, CREAM_TRIM, [well[::-1]])
    m.sides(well[::-1], 98.3, well[::-1], 100.6, CREAM_TRIM)
    m.cap(well, 98.3, DECK)
    m.prism([(6.3, 7.4), (9, 3), (12.8, 6.6), (9.6, 10)], TOP, 100.4, CREAM_TRIM, ROOF)
    m.box(4, 15, TOP, 3.4, 1.5, 3.1, PLANT, .15, bottom=False)
    m.box(-.8, 1.2, 98.3, 2.6, 3.4, 1.7, PLANT, .15, bottom=False)
    m.box(3.4, 2.6, 98.3, 2.4, 2.4, 1.4, PLANT, .75, bottom=False)
    m.box(-9.4, 2.3, TOP, 3.4, 1.4, 1.3, PLANT, -.5, bottom=False)
    if m.detail:
        for x, y in ((-1.3, .4), (-.6, 2), (3.4, 2.6)):
            m.column(x, y, 100 if x < 0 else 99.7, .5, .25, FRAME, 10)
        for x, y in ((-3, 11.6), (-6.5, 11), (10, -.5), (-8, -5.5)):
            m.box(x, y, TOP, 1.2, .9, .9, PLANT, .15, bottom=False)
