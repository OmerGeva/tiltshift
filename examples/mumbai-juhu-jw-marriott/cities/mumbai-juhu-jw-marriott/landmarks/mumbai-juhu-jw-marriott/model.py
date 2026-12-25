"""JW Marriott Mumbai Juhu. +Y faces the beach, -Y faces Juhu Tara Road."""
from math import hypot
from art import ashlar, clay, glass, leaf, pavers, warm, washed, water, edges

# Room block, counterclockwise. Two sea wings joined by a faceted centre.
TOWER = [(-44.8, 63), (-44.8, -6), (-36, -27.7), (36, -27.7), (52, -8), (52, 63),
         (30, 63), (30, -2), (20.5, -13.5), (-12.7, -13.5), (-22.2, -2), (-22.2, 63)]
BAYS = [14, 5, 14, 5, 14, 0, 14, 3, 6, 3, 14, 0]    # 0 is a mostly solid gable end
COURT = {6, 7, 8, 9, 10}

PLACE = dict(
    name="JW Marriott Mumbai Juhu", at=[72.8262, 19.1018], angle=100.35,
    group="attraction", view=[3, 6, 8, 18.15, 55, 128], detail=60,
    replace=[[(-44.8, 63), (-44.8, -6), (-40.6, -27.7), (-12, -27.7), (-12, -55.8),
              (22.4, -55.8), (22.4, -34.7), (33.6, -34.7), (41.6, -26), (52, -8), (52, 63),
              (30, 63), (30, -5.9), (-22.2, -5.9), (-22.2, 63)]],
    lot=dict(ground=[[-47, 74], [-47, -30], [-20, -44], [-20, -66], [30, -66], [30, -46], [43, -30], [54.2, -12], [54.2, 74]],
             driveway=dict(path=[[5, -44], [5, -65.8]], width=9, color="a99c8b")),
)

STONE = ashlar("dcc49c")
TRIM = "ead6b2"
SHADE = "c2a57b"
ROOF = "c9c0b0"
GLASS = glass("3b4a55")
TILE = clay("a2503c")
WOOD = "5c3b2b"
HEDGE = leaf("55793f")
BASE, STOREY, FLOORS = 9.4, 3.2, 5
TOP = BASE + STOREY * FLOORS
PARAPET = TOP + 1.2
DEPTH = .95


def inset(ring, d):
    """Miter each corner of a counterclockwise ring inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        l1, l2 = hypot(x-a, y-b), hypot(c-x, e-y)
        ux, uy, vx, vy = (x-a)/l1, (y-b)/l1, (c-x)/l2, (e-y)/l2
        k = d / (1 + ux*vx + uy*vy)
        out.append((x - k*(uy+vy), y + k*(ux+vx)))
    return out


def occupied(side, floor, bay):
    return (side*37 + floor*53 + bay*29 + (bay*bay + 3*floor)*(side + 5)) % 17 < 5


def band(m, z, top, outer, inner, tint, under=True):
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, TRIM, holes=[inner[::-1]])
    if under and m.detail:
        for (a, b), (c, d) in zip(edges(outer), edges(inner)):
            m.quad((*a, z), (*c, z), (*d, z), (*b, z), SHADE)


def pier(m, wall, s, z, top, width, back, front, tint):
    a, b = s-width/2, s+width/2
    p = wall.pt
    m.quad(p(a, z, front), p(b, z, front), p(b, top, front), p(a, top, front), tint)
    m.quad(p(a, z, back), p(a, z, front), p(a, top, front), p(a, top, back), tint)
    m.quad(p(b, z, front), p(b, z, back), p(b, top, back), p(b, top, front), tint)


def balcony(m, wall, s, z, width):
    """Splayed solid balcony front, wider at the wall than at its face."""
    path = [wall.xy(s+width/2, -.02), wall.xy(s+width*.3, .72),
            wall.xy(s-width*.3, .72), wall.xy(s-width/2, -.02)]
    for a, b in zip(path, path[1:]):
        m.quad((*b, z), (*a, z), (*a, z+1.05), (*b, z+1.05), STONE)
    m.quad(*[(*q, z+1.05) for q in path], TRIM)
    m.quad(*[(*q, z) for q in path[::-1]], SHADE)


def rooms(m):
    core = inset(TOWER, DEPTH)
    m.prism(core, BASE, TOP+.35, GLASS, ROOF)
    band(m, 7.1, BASE+1, TOWER, core, STONE)
    for f in range(1, FLOORS):
        z = BASE + f*STOREY
        band(m, z-.2, z+1, TOWER, core, STONE)
    band(m, TOP-.35, PARAPET, TOWER, core, STONE)
    m.sides(core[::-1], TOP+.35, core[::-1], PARAPET, TRIM)

    walls = m.walls(TOWER)
    for k, (wall, n) in enumerate(zip(walls, BAYS)):
        if not n:
            # Gable: plain stone with one stack of windows.
            half = wall.length/2
            for s, w in ((half/2-1.4, half-2.8), (half*1.5+1.4, half-2.8)):
                m.quad(wall.pt(s-w/2, BASE+1, -.03), wall.pt(s+w/2, BASE+1, -.03),
                       wall.pt(s+w/2, TOP-.35, -.03), wall.pt(s-w/2, TOP-.35, -.03), STONE)
                e = s+w/2 if s < half else s-w/2
                q = [wall.pt(e, BASE+1, -.03), wall.pt(e, BASE+1, -DEPTH),
                     wall.pt(e, TOP-.35, -DEPTH), wall.pt(e, TOP-.35, -.03)]
                m.quad(*(q if s < half else q[::-1]), SHADE)
            pier(m, wall, half, BASE+1, TOP-.35, .5, -DEPTH, -.12, TRIM)
            for f in range(FLOORS):
                if occupied(k, f, 1):
                    wall.panel(half+1.5, BASE+f*STOREY+1.03, 2.2, 1.9, warm("e9b46f"), -DEPTH+.05)
            continue
        step = wall.length/n
        fin = 1.15 if n == 14 else .85
        for i in range(n+1):
            s = min(max(i*step, fin/2+.12), wall.length-fin/2-.12)
            pier(m, wall, s, BASE+1, TOP-.35, fin, -DEPTH, -.16, STONE)
        for i in range(n):
            s = (i+.5)*step
            for f in range(FLOORS):
                z = BASE + f*STOREY
                if occupied(k, f, i):
                    wall.panel(s, z+1.03, step-fin-.35, 1.86, warm("e9b46f"), -DEPTH+.05)
                if m.detail:
                    wall.panel(s, z+1.02, .09, 1.95, WOOD, -DEPTH+.09)
                    if k in COURT and n == 14:
                        balcony(m, wall, s, z-.06, step-.35)
            if m.detail:
                # Eased corners below the cornice give the scalloped roofline.
                h = TOP-.35
                a, b = s-step/2+fin/2, s+step/2-fin/2
                m.tri(wall.pt(a, h-.6, -.17), wall.pt(a+.75, h, -.17), wall.pt(a, h, -.17), STONE)
                m.tri(wall.pt(b, h-.6, -.17), wall.pt(b, h, -.17), wall.pt(b-.75, h, -.17), STONE)


def podium(m):
    """Two public storeys tucked below the room block."""
    base = inset(TOWER, 2.6)
    m.prism(base, 0, 7.2, GLASS, False)
    walls = m.walls(base)
    m.sides(inset(TOWER, 2.35), 3.7, inset(TOWER, 2.35), 4.7, STONE)
    m.sides(inset(TOWER, 2.4), 0, inset(TOWER, 2.4), .7, STONE)
    for k, (wall, n) in enumerate(zip(walls, BAYS)):
        if k == 2:
            continue
        n = n or 5
        step = wall.length/n
        for i in range(n+1):
            s = min(max(i*step, .7), wall.length-.7)
            pier(m, wall, s, 0, 7.15, 1.35, 0, .55, STONE)
        for i in range(n):
            for f in range(2):
                if occupied(k+3, f, i):
                    wall.panel((i+.5)*step, .8 + f*4, step-1.7, 2.7, warm("dca868"), .04)
        if m.detail and k in COURT and n == 14:
            outer = m.wall(*[(TOWER[k][0], TOWER[k][1]), TOWER[(k+1) % 12]])
            for i in range(1, n):
                m.box(*outer.xy(i*outer.length/n, -.6), 0, .75, .75, 7.12, TRIM, outer.angle, top=False, bottom=False)
    # Solid service base at the southeast corner of the mapped plan.
    m.prism([(-40.6, -27.7), (-12, -27.7), (-12, -24), (-36, -24), (-41.5, -12)], 0, 7, STONE, ROOF)


def lobby(m):
    """Tall glazed lobby under the terrace, facing the pool."""
    m.box(3.9, -9.8, 0, 51.6, 7.4, 7.2, GLASS, top=False, bottom=False)
    m.box(3.9, -9.6, 7.1, 52.1, 8, 2.3, STONE, top=ROOF)
    m.box(3.9, -5.72, 9.4, 52.1, .3, .75, TRIM, bottom=False)
    front = m.wall((29.7, -6.1), (-21.9, -6.1))
    for i in range(13):
        s = .7 + i*(front.length-1.4)/12
        pier(m, front, s, 0, 7.15, .95, 0, .4, TRIM)
    for i in range(12):
        s = .7 + (i+.5)*(front.length-1.4)/12
        if i in (2, 4, 5, 7, 9):
            front.panel(s, .5, 2.7, 5.3, warm("e2ad68"), .04)
        if m.detail:
            for d in (-.8, .8):
                front.panel(s+d, .2, .09, 6.8, TRIM, .09)
            front.panel(s, 5.85, 3.3, .14, TRIM, .1)


def arrival(m):
    """Lobby range, high portico and the lower planted porte-cochere."""
    m.box(5.2, -32, 0, 34.4, 8.6, 9.2, STONE, top=ROOF)
    m.box(5.2, -36.36, .3, 27, .12, 3.7, GLASS, bottom=False)
    m.box(5.2, -36.36, 5.5, 27, .12, 2.7, GLASS, bottom=False)
    face = m.wall((-8.3, -36.42), (18.7, -36.42))
    for i in (1, 3, 4, 6):
        face.panel(27*(i+.5)/8, .5, 2.5, 3.1, warm("e6b271"), .04)
        face.panel(27*(i+.5)/8, 5.6, 2.5, 2.2, warm("e6b271"), .04)
    # Stepped terraces on the north side.
    m.box(28, -30.4, 0, 11.2, 8.6, 7.4, STONE, top=ROOF)
    m.prism([(33.6, -30), (38.4, -26), (41.6, -26), (47.7, -11.9), (33.6, -11.9)], 0, 5.8, STONE, ROOF)
    m.box(28, -34.3, 7.4, 11, .7, .6, HEDGE, bottom=False)
    # Upper portico.
    m.box(5.2, -40.4, 4.5, 34.4, 8, .9, SHADE, top=pavers("bda685"))
    m.box(8.2, -39.9, 10.5, 28.4, 9.2, 1.7, STONE, top=ROOF)
    m.box(8.2, -39.9, 10.1, 27.2, 8, .4, TRIM, top=False)
    for x in (-4, 4.1, 12.2, 20.4):
        m.box(x, -43.3, 5.4, 1.4, 1.4, 4.75, TRIM, top=False, bottom=False)
    # Lower porte-cochere, its hedge and a blank fascia.
    m.box(5.2, -48.9, 4.5, 34.4, 13.8, 1.7, STONE, top=ROOF)
    m.box(5.2, -48.9, 4.1, 32.8, 12.4, .4, TRIM, top=False)
    m.box(5.2, -55.15, 6.2, 33.8, .9, .65, HEDGE, bottom=False)
    for x in (-11.4, 21.8):
        m.box(x, -49.2, 6.2, .9, 11, .65, HEDGE, bottom=False)
    m.box(-1, -53.9, 6.2, 19, .35, 1.75, washed(TRIM), bottom=False)
    for x in (-10, .1, 10, 20.4):
        for y in (-54, -46.2):
            m.box(x, y, 0, 1.25, 1.25, 4.15, TRIM, top=False, bottom=False)
            if m.detail:
                m.box(x, y, 0, 1.6, 1.6, .7, STONE, bottom=False)
                m.box(x, y, 3.6, 1.6, 1.6, .5, STONE, top=False)
    for x in (-5, 5, 15):
        m.light(x, -50, 3.9, 6, "ffc27d")
        if m.detail:
            m.column(x, -50, 3.75, .5, .35, warm("ffd396"), 8)
    stair(m, 25)
    # Plain flags. No emblem.
    for x, color in ((-10.8, "e7ded0"), (21.6, "6b4a42")):
        m.beam((x, -55, 6.2), (x, -55, 12.2), .09, "d8d5cc", 4)
        for a, b in (((x, -55, 10.7), (x+2, -55.25, 10.6)), ((x+2, -55.25, 10.6), (x, -55, 10.7))):
            m.quad(a, b, (*b[:2], b[2]+1.2), (*a[:2], a[2]+1.2), color)


def stair(m, x):
    """Rubble-walled flight from the drive to the upper portico."""
    m.box(x, -40.2, 0, 5, 7.6, 4.5, ashlar("b89d78"), top=SHADE, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(x, -44.25-i*.42, 0, 4.2, .42, 4.5-(i+1)*.45, TRIM, bottom=False)
        for side in (-2.35, 2.35):
            m.beam((x+side, -44, 5.1), (x+side, -48, .9), .16, STONE, 4)


def parasol(m, x, y):
    m.beam((x, y, .1), (x, y, 2.5), .05, WOOD, 4)
    m.column(x, y, 2.2, 1.45, .6, "e2ae3f", 8, upper=.05, cap=False)


def pavilion(m, x, y, size, eave, peak):
    h = size/2
    ring = [(x-h, y-h), (x+h, y-h), (x+h, y+h), (x-h, y+h)]
    tip = [(x+(a-x)*.05, y+(b-y)*.05) for a, b in ring]
    m.sides(ring, eave, tip, peak, TILE)
    m.cap(ring[::-1], eave, WOOD) if not m.detail else m.quad(*[(*p, eave) for p in ring[::-1]], WOOD)
    q = h*.72
    for dx, dy in ((-q, -q), (q, -q), (q, q), (-q, q)):
        m.box(x+dx, y+dy, .1, .28, .28, eave-.1, WOOD, top=False, bottom=False)
    if m.detail:
        m.box(x, y, .1, size*.86, size*.86, .3, TRIM, bottom=False)
        m.column(x, y, peak-.1, .16, .9, WOOD, 6, upper=.03)


def garden(m):
    deck = pavers("d6bd94")
    m.box(3.9, 33.5, 0, 57, 79, .06, deck, bottom=False)
    pool = [(-3, 4), (11, 4), (11, 20), (19, 25), (19, 45), (12, 50), (12, 66),
            (-6, 66), (-6, 48), (-12, 43), (-12, 27), (-3, 20)]
    m.cap(inset(pool, -.55), .09, TRIM)
    m.cap(pool, .12, water("2f93ad"))
    for x, y, w, d in ((-16.5, 14, 7, 17), (22.5, 12, 8, 15), (-16.5, 56, 7, 20), (22.5, 58, 10, 18)):
        m.box(x, y, 0, w, d, .13, leaf("6d8f4c"), bottom=False)
        if m.detail:
            m.box(x, y-d/2+.4, .1, w, .8, .8, HEDGE, bottom=False)
    pavilion(m, 23.6, 34, 7.6, 3, 6.9)
    pavilion(m, -17, 35, 7.6, 3, 6.9)
    pavilion(m, 16.5, 53.5, 5.6, 2.8, 6.4)
    pavilion(m, -14.5, 6.5, 4.2, 2.7, 6.6)
    # Small tiled kiosk standing on the lobby terrace.
    m.box(21, -8.5, 9.4, 1.9, 1.9, 2, WOOD, top=False, bottom=False)
    m.column(21, -8.5, 11.4, 2, 2.3, TILE, 4, upper=.08, phase=.785)
    for i, (x, y) in enumerate([(-18, 11), (-15, 19), (-18, 50), (-18, 65), (20.5, 8),
                                (25, 16), (20, 60), (24, 51), (-9, 70), (14, 70), (3, 71)]):
        m.tree(x, y, .1, 8.2 + i % 4, "palm")
    for x, y in ((-9, 16), (16, 16), (-9.5, 55), (15.5, 45)):
        m.light(x, y, 1.1, 5, "ffbd76", True)
    if m.detail:
        for y in (24, 30, 41, 47):
            for x in (-19.6, 27.3):
                parasol(m, x, y+1.5)
        for side, x in ((1, -20.3), (-1, 28)):
            for i in range(8):
                m.box(x, 22+i*3.1+(8 if side < 0 else 0)*.5, .3, 1.9, .7, .18, "376f9d")


def forecourt(m):
    drive = "a99c8b"
    m.box(5, -55.1, 0, 9, 21.6, .09, drive, bottom=False)
    m.box(5, -49.5, 0, 33, 11.5, .075, drive, bottom=False)
    m.box(-16.2, -48, 0, 7, 22, .05, leaf("6d8f4c"), bottom=False)
    m.box(26.4, -50, 0, 6.6, 20, .05, leaf("6d8f4c"), bottom=False)
    for i, (x, y) in enumerate([(-22, -36), (-16, -46), (-17, -60), (32, -39), (27, -50), (27, -62)]):
        m.tree(x, y, .05, 7.5 + i % 3, "palm")
    if m.detail:
        for x in (-2.2, 12.2):
            for y in (-59, -64):
                m.box(x, y, 0, 1.1, 1.1, 1.15, STONE, bottom=False)
                m.box(x, y, 1.15, .55, .55, .5, warm("ffcc88"), bottom=False)
                m.column(x, y, 1.65, .95, .55, WOOD, 4, upper=.05, phase=.785)


def roofscape(m):
    """Lift heads and cooling plant, sized by estimate."""
    z = TOP+.35
    for x, y, w, d, h in ((-33.5, 2, 9, 8, 3.3), (41, 2, 9, 8, 3.3), (4, -21, 12, 7, 3.6)):
        m.box(x, y, z, w, d, h, STONE, top=ROOF, bottom=False)
        if m.detail:
            m.box(x, y, z+h, w+.4, d+.4, .2, TRIM)
            m.box(x, y-d/2-.04, z, 1.1, .1, 2.1, WOOD, bottom=False)
    for x in (-33.5, 41):
        for y in (22, 27, 32, 48):
            m.box(x, y, z+.3, 4.2, 3, 1.7, "b5b8b5", bottom=False)
            if m.detail:
                m.column(x-1, y, z+2, .75, .25, "777f80", 10)
                m.column(x+1, y, z+2, .75, .25, "777f80", 10)
    if m.detail:
        for x in (-38.5, 46):
            m.box(x, 34, z+.25, .7, 48, .45, "a9aba6", bottom=False)
        for x in (-10, 18):
            m.box(x, -21, z, 5, 3.4, 1.6, "d9d5ca", bottom=False)


def build(m):
    podium(m)
    rooms(m)
    lobby(m)
    arrival(m)
    garden(m)
    forecourt(m)
    roofscape(m)
