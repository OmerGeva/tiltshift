"""Epic, a sail-shaped hotel and residential tower on the Miami River."""
from math import atan2, cos, hypot, sin
from art import glass, metal, pavers, warm, water


PODIUM = [(-41.5, -31), (-8.5, -32.5), (46, -27.5), (45.2, 4), (43.1, 28.1), (28, 28.6),
          (26.5, 32), (5, 32), (-16.5, 31.2), (-28.5, 31), (-36.5, 30), (-40.5, 27.3),
          (-44, 23), (-46.1, 18), (-46.5, 13), (-44.9, 4), (-43.5, -6), (-43.4, -14.5),
          (-41.5, -14.7)]
LOT = [(-43, -33), (-8.5, -34.4), (46.3, -28.7), (45.5, 4), (43.4, 29.3), (29, 30),
       (27.5, 33.3), (5, 33.3), (-29, 32.4), (-37, 31.4), (-41.5, 28.4), (-45.2, 23.8),
       (-47.5, 18.3), (-48, 13), (-46.3, 3.9), (-44.9, -6), (-44.8, -14.5)]

PLACE = dict(name="Epic", at=[-80.1894834, 25.77051389],
             group="building", view=[0, 0, 88, 17.4, 62, -46],
             detail=85, replace=[PODIUM], lot=dict(ground=LOT, surface="plaza"))

WHITE = "f0f1ee"
SOFT = "d9dedc"
ROOF = "c9ccc8"
SHADE = "8d979a"
PAVING = pavers("ddd8cc")
DARK = metal("4c575d")
STEEL = metal("d3d9da")
TOWER_GLASS = glass("5b7f86")
REAR_GLASS = glass("5b9995")
REAR_LINE = metal("a9cdc7")
PODIUM_GLASS = glass("3d7d92")
BLUE_RAIL = glass("79a5bb")
PALE_RAIL = "b9c9c6"
SCREEN = "8dc3b8"
POOL = water("2b86c4")
ROOMS = [warm("b5a17c"), warm("a99b84"), warm("c0a679")]

DECK = 47.6
TERRACE = 166.4
UPPER = 170.0
# 37 even residential slabs, then two taller penthouse floors.
SLABS = [51.948+2.976*i for i in range(37)]+[162.4, TERRACE]

ARC = [(-42.3, -25.5), (-34.8, -27.6), (-25.7, -26.6), (-17.3, -24.1), (-9, -21.2),
       (.2, -16.2), (6.4, -11.2), (11.8, -6.2), (17.7, 1.3), (22.7, 10.5),
       (25.8, 19.7), (27.5, 27.2), (27.1, 31.8)]
NORTH, WEST, ELBOW = (3.2, 31.8), (-36.8, -1.5), (-39.2, -5)
BAYS = 22
BLADE = 12.4          # bay position of the white vertical blade
AXIS = atan2(33.3, 40)  # the long rear wall


def smooth(points, n):
    """n equal steps along a Catmull-Rom curve."""
    p = [points[0], *points, points[-1]]
    fine = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(12):
            t = i/12
            fine.append(tuple(.5*(2*v+(w-u)*t+(2*u-5*v+4*w-x)*t*t+(3*v-u-3*w+x)*t**3)
                              for u, v, w, x in zip(a, b, c, d)))
    fine.append(points[-1])
    run = [0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    out, j = [], 0
    for i in range(n+1):
        s = run[-1]*i/n
        while j < len(run)-2 and run[j+1] < s:
            j += 1
        k = (s-run[j])/(run[j+1]-run[j])
        out.append(tuple(u+(v-u)*k for u, v in zip(fine[j], fine[j+1])))
    return out


def offset(path, d):
    """Move an open path to its right, the outer side of the river front."""
    out = []
    for i, (x, y) in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = d/hypot(b[0]-a[0], b[1]-a[1])
        out.append((x+(b[1]-a[1])*k, y-(b[0]-a[0])*k))
    return out


def ribbon(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def shelf(m, inner, outer, z, tint, under=False):
    for a, b, c, d in zip(inner, outer, outer[1:], inner[1:]):
        p = [(*v, z) for v in ((a, d, c, b) if under else (a, b, c, d))]
        m.quad(*p, tint)


def deep(floor, bay):
    """The wide balconies step in toward the blade as the tower rises."""
    k = floor/(len(SLABS)-1)
    return bay < 2.5+(BLADE-3)*k or bay > 21-(21-BLADE)*k


def occupied(floor, bay):
    return (floor*7+bay*11+floor*bay*3+(floor//4)*5) % 29 < 4


def river_front(m):
    n = BAYS if m.detail else BAYS//2
    step = BAYS//n
    curve = smooth(ARC, n)
    wall = offset(curve, -1.9 if m.detail else -.6)
    wide, slim = offset(curve, .35), offset(curve, -.25)
    ribbon(m, wall, DECK, TERRACE, TOWER_GLASS)
    # Every floor has the same topology. The rim eases between two depths.
    for f, z in enumerate(SLABS):
        edge = [(wide if deep(f, i*step) else slim)[i] for i in range(n+1)]
        ribbon(m, edge, z-.54, z, WHITE)
        # A pale band stands in for the glass railing far away.
        for i in range(n):
            tint = BLUE_RAIL if deep(f, (i+.5)*step) else PALE_RAIL
            ribbon(m, edge[i:i+2], z, z+1.05, tint)
        if m.detail:
            shelf(m, wall, edge, z, SOFT)
            shelf(m, wall, edge, z-.54, SHADE, True)
    # Same occupied rooms at both scales, one bay wide.
    fine = smooth(ARC, BAYS)
    front = offset(fine, -1.84 if m.detail else -.54)
    levels = [DECK]+SLABS
    for f, (z, top) in enumerate(zip(levels, levels[1:])):
        for b in range(BAYS):
            if occupied(f, b):
                face = m.wall(front[b], front[b+1])
                shift = .9*((f+b) % 3-1)
                face.panel(face.length/2+shift, z+.2, 1.9, top-z-.85, ROOMS[(f+b) % 3], 0)
    if m.detail:
        for b in range(1, BAYS):
            if b % 2 == (1 if b < BLADE else 0):
                for side in (1, -1):
                    for f, (z, top) in enumerate(zip(SLABS, SLABS[1:])):
                        c = (wide if deep(f, b) else slim)[b]
                        ribbon(m, [wall[b], c][::side], z, top-.54, SCREEN)


def rear(m):
    """Flush blue-green curtain wall, facing downtown and the pool deck."""
    tip, end = ARC[0], ARC[-1]
    faces = [(end, NORTH, TERRACE), (NORTH, WEST, UPPER), (WEST, ELBOW, TERRACE), (ELBOW, tip, TERRACE)]
    for a, b, top in faces:
        face = m.wall(a, b)
        s = face.length/2
        face.panel(s, DECK, face.length, top-DECK, REAR_GLASS, 0)
        if face.length < 6:
            continue
        rooms = round(face.length/4.4)
        for f, (z, t) in enumerate(zip([DECK]+SLABS, SLABS)):
            for b in range(rooms):
                if (f*5+b*13+f*b+(f//3)*7+round(top)) % 31 < 3:
                    face.panel((b+.5)*face.length/rooms, z+.25, 2.1, t-z-.9, ROOMS[(f+b) % 3], .05)
        for f, z in enumerate(SLABS):
            if m.detail or f % 2:
                face.panel(s, z-.3, face.length, .3 if m.detail else .4, REAR_LINE, .07)
        if m.detail:
            for i in range(1, round(face.length/6.5)):
                face.panel(i*face.length/round(face.length/6.5), DECK, .16, top-DECK, REAR_LINE, .1)
    for x, y in (NORTH, WEST):
        m.box(x, y, DECK, .75, .75, UPPER+1.1-DECK, WHITE, AXIS, bottom=False)
    # The round corner balconies close the river end of the west wall.
    if m.detail:
        for z in SLABS[:-1]:
            m.column(-40.3, -21.6, z-.35, 1.7, .35, WHITE, 8)


def blades(m):
    """A white blade divides the river front and continues over the roof."""
    m.box(6.2, -10.9, DECK, 3.6, 1.15, 170.4-DECK, WHITE, atan2(-.761, .649), bottom=False)
    m.box(-17.3, 14.9, DECK, .9, .9, 175-DECK, WHITE, AXIS, bottom=False)
    u, v = (.649, -.761), (.761, .649)
    profile = [(-1, 174), (0, 174.9), (4, 177.2), (10, 178.8), (15, 180.1), (17.5, 180.4), (20.3, 179), (23, 174.6)]

    def at(t, side, z):
        return (-16.8+u[0]*t+v[0]*side, 14.3+u[1]*t+v[1]*side, z)
    for (t, z), (r, top) in zip(profile, profile[1:]):
        m.quad(at(t, -1.1, z), at(r, -1.1, top), at(r, 1.1, top), at(t, 1.1, z), WHITE)
        m.quad(at(t, -1.1, TERRACE), at(r, -1.1, TERRACE), at(r, -1.1, top), at(t, -1.1, z), WHITE)
        m.quad(at(r, 1.1, TERRACE), at(t, 1.1, TERRACE), at(t, 1.1, z), at(r, 1.1, top), WHITE)
    for t, z, a in ((-1, 174, 1), (23, 174.6, -1)):
        m.quad(at(t, 1.1*a, TERRACE), at(t, -1.1*a, TERRACE), at(t, -1.1*a, z), at(t, 1.1*a, z), WHITE)
    m.column(-4.9, -.4, 179.8, .16, 6.9, STEEL, 5, .07)


def roof(m):
    n = BAYS if m.detail else BAYS//2
    m.cap(offset(smooth(ARC, n), -.25)+[NORTH, WEST, ELBOW], TERRACE, PAVING)
    upper = [WEST, (-32.3, -8.7), (-31.8, -13), (-36.1, -15.3), (-34, -20.3), (-22.3, -18.7),
             (-11.5, -14.9), (.2, -8.7), (7.7, -1.2), (13.1, 8), (17.7, 18), (19.7, 25),
             (18.5, 27.6), (14.7, 27.6), (13.1, 24.8), (7.7, 25.5), NORTH]
    # Lens-shaped plant well with a screen that climbs to the fin.
    north = [(12.3, 23.8), (.2, 22.2), (-9, 18), (-16.6, 11.6)]
    west = [(-16.6, 11.6), (-25.3, 3), (-29.8, -5.3), (-31.2, -12.2)]
    south = [(-31.2, -12.2), (-25.7, -12), (-17.3, -9.5), (-9, -5.3), (-2.3, -1.2)]
    east = [(-2.3, -1.2), (3.5, 5), (7.7, 11.3), (11, 18), (12.3, 23.8)]
    well = north[:-1]+west[:-1]+south[:-1]+east[:-1]
    ribbon(m, upper, TERRACE, UPPER, WHITE)
    m.cap(upper, UPPER, ROOF, [well[::-1]])
    m.sides(upper, UPPER, upper, UPPER+1.1, WHITE)
    m.sides(upper[::-1], UPPER, upper[::-1], UPPER+1.1, SOFT)
    m.cap(well, TERRACE+.12, SHADE)
    for path, tint in ((north, SCREEN), (west, SCREEN), (south, WHITE), (east, WHITE)):
        rise = [173.6+2.2*(i/(len(path)-1)) for i in range(len(path))]
        if path in (north, south):
            tops = rise
        else:
            tops = rise[::-1]
        for a, b, p, q in zip(path, path[1:], tops, tops[1:]):
            low, high = (*a, UPPER), (*b, UPPER)
            m.quad(low, high, (*b, q), (*a, p), SOFT)
            m.quad(high, low, (*a, p), (*b, q), tint)
            m.quad((*b, TERRACE), (*a, TERRACE), low, high, SHADE)
            m.quad((*a, TERRACE), (*b, TERRACE), high, low, SHADE)
    # Two four-fan cooling towers and the lift overruns.
    for x, y in ((-5.3, 13.4), (-17.8, 2.6)):
        m.box(x, y, TERRACE, 7.6, 7.6, 173.2-TERRACE, "bdb7a7", AXIS, bottom=False)
        if m.detail:
            for a in (-1.85, 1.85):
                for b in (-1.85, 1.85):
                    p = x+a*cos(AXIS)-b*sin(AXIS), y+a*sin(AXIS)+b*cos(AXIS)
                    m.column(*p, 173.2, 1.5, .4, "d5cfbf", 10, cap=DARK)
        else:
            m.box(x, y, 173.2, 5.8, 5.8, .3, DARK, AXIS, bottom=False)
    m.box(-.3, 6.3, TERRACE, 8.5, 6, 175.2-TERRACE, SOFT, AXIS, bottom=False)
    m.box(-12.3, -3.7, TERRACE, 10, 6, 174.7-TERRACE, SOFT, .5, bottom=False)
    # Terrace tubs, planting and party walls.
    m.column(-37.9, -20.9, TERRACE, 2.7, 1.4, WHITE, 12)
    m.column(23.6, 29.2, TERRACE, 1.9, 1.4, WHITE, 10)
    if m.detail:
        m.column(-37.9, -20.9, TERRACE+1.4, 1.3, .08, POOL, 10)
        m.column(23.6, 29.2, TERRACE+1.4, 1.2, .08, POOL, 10)
        path = smooth(ARC, BAYS)
        inside, rim = offset(path, -4.6), offset(path, -1)
        for i in (4, 7, 10, 14, 17, 19):
            face = m.wall(inside[i], rim[i])
            m.box(*face.xy(face.length/2), TERRACE, face.length, .25, 2, WHITE, face.angle, bottom=False)
        for i in (5, 9, 13, 15):
            face = m.wall(rim[i], rim[i+1])
            m.box(*face.xy(face.length/2, -.7), TERRACE, 3.4, .9, .9, "6c8b58", face.angle, bottom=False)


def podium(m):
    # Tall recessed lobby behind the riverside colonnade.
    base = [(-39.5, -26), (-8.5, -27.3), (43.5, -22.8)]+PODIUM[3:-1]+[(-40, -14.7)]
    m.prism(PODIUM, 0, .14, PAVING)
    walls = m.walls(base)
    for i, face in enumerate(walls):
        front = i < 2
        face.panel(face.length/2, .14, face.length, 10.5, glass("35525c") if front else "cfd3d0", 0)
        if front:
            n = round(face.length/4.6)
            for b in range(n):
                s = (b+.5)*face.length/n
                if (b*5+i*2) % 7 < 3:
                    face.panel(s, .7, 2.5, 3.4, ROOMS[b % 3], .06)
                if m.detail:
                    face.panel(b*face.length/n+.1, .14, .22, 10.5, WHITE, .1)
            if m.detail:
                face.panel(face.length/2, 5.1, face.length, .25, WHITE, .13)
        elif face.length > 6:
            n = max(2, round(face.length/5.6))
            for b in range(n):
                tint = ROOMS[b % 3] if (b*3+i) % 8 == 1 else glass("506a70")
                face.panel((b+.5)*face.length/n, .8, 3.7, 4.2, tint, .07)
                if m.detail:
                    face.panel((b+.5)*face.length/n, 6.3, 3.7, 3.2, SHADE, .07)
    for k in range(12):
        t = k/11*87.5
        face = m.wall(PODIUM[0], PODIUM[1])
        if t > face.length-.1:
            t -= face.length
            face = m.wall(PODIUM[1], PODIUM[2])
        x, y = face.xy(max(.9, min(t, face.length-.9)), -1.1)
        m.column(x, y, .14, .62, 10.4, WHITE, 8 if m.detail else 5, cap=False)
    soffit = [(x, y, 10.47) for x, y in (PODIUM[0], PODIUM[1], PODIUM[2], base[2], base[1], base[0])]
    m.quad(soffit[5], soffit[4], soffit[1], soffit[0], SOFT)
    m.quad(soffit[4], soffit[3], soffit[2], soffit[1], SOFT)
    m.sides(PODIUM, 10.47, PODIUM, DECK, PODIUM_GLASS)
    major = [10.95, 16.95, 22.95, 28.85, 34.75, 40.75, DECK]
    for i, face in enumerate(m.walls(PODIUM)):
        L = face.length
        for z in major:
            if L > 6 and m.detail:
                face.box(L/2, z-.42, L+.5, 1.1, .42, WHITE, .15)
            else:
                face.panel(L/2, z-.42, L+.3, .42, WHITE, .5 if L > 6 else .3)
        n = max(1, round(L/4.4))
        for level, z in enumerate(major[:-1]):
            top = major[level+1]
            mid = z+3
            if m.detail:
                face.panel(L/2, z, L, 1, BLUE_RAIL, .62 if L > 6 else .32)
                face.panel(L/2, mid-.24, L, .24, WHITE, .12)
            for b in range(n):
                s = (b+.5)*L/n
                for half, low in enumerate((z, mid)):
                    if (b*7+level*5+half*3+i*11+b*level) % 19 < 3:
                        face.panel(s, low+(1.06 if not half else .2), min(2.5, L/n*.8), 1.45 if not half else 2.1, ROOMS[(b+level) % 3], .08)
                # Short staggered balconies hang halfway between the long slabs.
                if m.detail and i < 2 and (b+level) % 3 == 1 and 0 < b < n-1:
                    face.box(s, mid-.3, 5.4, 1.5, .3, WHITE, .75)
                    face.panel(s, mid, 5.4, .95, BLUE_RAIL, 1.5)
        if m.detail and L > 6:
            for b in range(1, n):
                face.panel(b*L/n, 10.95, .14, DECK-11.3, REAR_LINE, .1)


def deck(m):
    m.cap(PODIUM, DECK+.01, PAVING)
    for i, face in enumerate(m.walls(PODIUM)):
        L = face.length
        face.panel(L/2, DECK, L, 1.15, BLUE_RAIL, .1)
        if m.detail:
            m.wall(face.b, face.a).panel(L/2, DECK, L, 1.15, PALE_RAIL, -.06)
    for x, y in ((-31.5, 13.5), (-24.7, 18.8), (-17.6, 24)):
        m.box(x, y, DECK, 5.2, 8.3, .3, POOL, AXIS, bottom=False)
        if m.detail:
            m.box(x, y, DECK, 6, 9.1, .2, WHITE, AXIS, bottom=False)
            for s in (-3.1, -1, 1.1, 3.2):
                a = 3.55
                m.box(x+a*cos(AXIS)-s*sin(AXIS), y+a*sin(AXIS)+s*cos(AXIS), DECK, .7, 1.8, .4, WHITE, AXIS, bottom=False)
    m.box(-36.4, 6.6, DECK, 2.8, 4.8, .5, POOL, bottom=False)
    # West cabanas, the curved arbour and the eastern pavilion.
    m.box(-41.7, 4, 50.9, 4.2, 13, .3, SOFT)
    m.box(41.4, 2, DECK, 5.8, 23.5, 3.6, SOFT, -.03, top=ROOF, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(-41.7, -1.9+i*1.08, 51.2, 4.4, .25, .22, WHITE, bottom=False)
        for x in (-43.5, -39.9):
            for y in (-2, 4, 10):
                m.box(x, y, DECK, .3, .3, 3.3, WHITE, bottom=False)
        for s in range(5):
            m.box(38.4, -7+s*4.6, DECK+.3, .1, 3, 2.7, TOWER_GLASS, -.03, bottom=False)
        face = m.wall(PODIUM[1], PODIUM[2])
        for i in range(9):
            x, y = face.xy(3+i*3.1, -2.6)
            m.box(x, y, DECK, 1.9, 1.9, .5, "f3efe5", face.angle, bottom=False)
            if i % 2:
                m.column(x, y, DECK+2.5, 1.6, .5, "3568a4" if i < 5 else "ece9df", 4, .1)
    for x, y, h in ((8.5, -26.3, 7), (16.5, -26, 7.3), (25.3, -25.6, 7), (34.3, -24, 7.6),
                    (-42, 20, 6.8), (-41.5, 14.4, 6.5), (-33, 27, 7), (-27.5, 27.4, 6.6)):
        m.tree(x, y, DECK, h, "palm")
        if m.detail:
            m.column(x, y, DECK, 1, .45, WHITE, 8, cap="5c7a4a")
    for x, y in ((-20, -29.5), (20, -27.6), (-33, 20)):
        m.light(x, y, DECK+.8, 8, "ffd9a0")


def build(m):
    podium(m)
    deck(m)
    river_front(m)
    rear(m)
    blades(m)
    roof(m)
