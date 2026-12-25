"""48 Stockton Street, at O'Farrell. Local axes follow the block. See source.json."""
from math import cos, hypot, pi, sin, tau
from art import glass, metal, warm

PLACE = dict(name="48 Stockton Street", at=[-122.40611, 37.78647], angle=9.02,
             group="building", view=[-2, -4, 15, 19.35, 43, 137], detail=54,
             replace=[[(-13.9, -21.6), (10.0, -21.6), (10.0, -12.4), (13.7, -12.4), (13.7, -6.5),
                       (12.9, -6.5), (12.9, 13.6), (-13.9, 13.6)]])

W, N, E, S = -12.85, 11.95, 12.9, -22.5          # back plane of the street facades
PLAN = [(W, S), (10, S), (10, -13.3), (13.9, -13.3), (13.9, -6.5), (E, -6.5), (E, N), (W, N)]
STREET = [(E, N), (W, N), (W, S)]                # O'Farrell, the corner, Stockton
ROOF, CORNICE, PARAPET = 26.9, 26.65, 28.1

STONE = "ded9cc"
PALE = "e9e5da"
PANEL = "d0cabb"
GOLD = "ab8963"
SIDE = "c3bdb0"
WHITE = "cfcec8"
PLANT = metal("a5abab")
STEEL = metal("7c8586")
BLACK = metal("26292c")
DARK = glass("394b50")
SHOP = glass("29343a")
ROOM = warm("e5bd84")

# Rooms in use after dark, as facade, floor, bay, light. Shared by both versions.
ROOMS = {(0, 0, 1, 1), (0, 1, 3, 1), (0, 1, 3, 2), (0, 2, 0, 1), (0, 3, 2, 1), (0, 3, 2, 2),
         (1, 0, 0, 1), (1, 0, 3, 1), (1, 1, 1, 1), (1, 1, 1, 2), (1, 2, 4, 2), (1, 2, 2, 1),
         (1, 0, 4, 2), (1, 3, 0, 3), (1, 3, 3, 0), (1, 3, 3, 1)}
SHOPS = {(0, 0), (0, 3), (1, 1), (1, 4)}


def sweep(m, profile, tint, ends=True):
    """Carry one moulding round both street fronts with a mitred corner."""
    (e, n), (w, _), (_, s) = STREET

    def at(k, d, z):
        return ((e, n+d, z), (w-d, n+d, z), (w-d, s, z))[k]
    for (d, z), (f, y) in zip(profile, profile[1:]):
        for k in (0, 1):
            m.quad(at(k, d, z), at(k+1, d, z), at(k+1, f, y), at(k, f, y), tint)
    if ends:
        for k in (0, 2):
            for p, q in zip(profile[1:], profile[2:]):
                tri = [at(k, *profile[0]), at(k, *p), at(k, *q)]
                m.tri(*(tri if k else tri[::-1]), tint)


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def pier(m, wall, s, z, width, depth, h, tint):
    m.box(*wall.xy(s, depth/2), z, width, depth, h, tint, wall.angle, bottom=False)


def medallion(m, wall, s, z, r, tint, out):
    for i in range(8):
        a, b = tau*i/8, tau*(i+1)/8
        m.quad(wall.pt(s+r*cos(a), z+r*sin(a), out), wall.pt(s+r*cos(b), z+r*sin(b), out),
               wall.pt(s+r*.68*cos(b), z+r*.68*sin(b), out),
               wall.pt(s+r*.68*cos(a), z+r*.68*sin(a), out), tint)


def awning(m, wall, s, width):
    a, b = s-width/2, s+width/2
    m.quad(wall.pt(a, 3.05, 1.35), wall.pt(b, 3.05, 1.35), wall.pt(b, 4.65, .42), wall.pt(a, 4.65, .42), BLACK)
    m.quad(wall.pt(a, 2.75, 1.35), wall.pt(b, 2.75, 1.35), wall.pt(b, 3.05, 1.35), wall.pt(a, 3.05, 1.35), BLACK)
    m.tri(wall.pt(a, 3.05, .42), wall.pt(a, 3.05, 1.35), wall.pt(a, 4.65, .42), BLACK)
    m.tri(wall.pt(b, 3.05, 1.35), wall.pt(b, 3.05, .42), wall.pt(b, 4.65, .42), BLACK)


def facade(m, side, wall, bays):
    end, gap = 1.45, .8
    unit = (wall.length-2*end-gap*(len(bays)-1))/sum(1.24 if n == 4 else 1 for n in bays)
    s = end
    for b, lights in enumerate(bays):
        width = unit*(1.24 if lights == 4 else 1)
        mid = s+width/2
        # Double-height shopfront. The office door is the bay farthest east.
        wall.panel(mid, -.6, width, 7.45, SHOP, .05)
        if m.detail:
            wall.panel(mid, 4.65, width, .55, BLACK, .12)
            for i in range(1, lights):
                wall.panel(mid-width/2+width*i/lights, 5.2, .09, 1.65, BLACK, .12)
        door = side == 0 and b == 0
        cover = width*(1.02 if lights == 4 or b in (0, len(bays)-1) else .76)
        if not door:
            awning(m, wall, mid, cover)
        if (side, b) in SHOPS:
            wall.panel(mid, .55, width*.46, 1.9, ROOM, .13)
        # Three office floors with a transom, then the arcade.
        shares = [.2, .3, .3, .2] if lights == 4 else [.24, .52, .24]
        for f, z in enumerate((8.55, 13.35, 18.0)):
            h = 3.4
            wall.panel(mid, z, width, h, DARK, .05)
            x = s
            for i, share in enumerate(shares):
                w = share*width
                if (side, f, b, i) in ROOMS:
                    wall.panel(x+w/2, z+.1, w-.25, h-.2, ROOM, .1)
                if i:
                    wall.panel(x, z, .2, h, PALE, .16)
                x += w
            wall.panel(mid, z+2.05, width, .16, PALE, .15)
            if m.detail:
                wall.box(mid, z-.2, width, .24, .2, PALE, .12)
            if f < 2 and m.detail:
                wall.panel(mid, z+h+.28, width-.3, .82, PANEL, .06)
                for i in range(lights-1):
                    medallion(m, wall, mid+(i-(lights-2)/2)*width*.32, z+h+.69, .31, PALE, .12)
        wall.panel(mid, 21.72, width, .42, GOLD, .13)
        arches = lights+1
        step = width/arches
        for i in range(arches):
            x = s+step*(i+.5)
            tint = ROOM if (side, 3, b, i) in ROOMS else DARK
            if m.detail:
                wall.arch(x, 22.6, step*.7, 2.15, tint, .06, 6)
            else:
                wall.panel(x, 22.6, step*.7, 2.0, tint, .06)
        if m.detail:
            # Interlaced ribs rise from every mullion into the cove.
            def cove(t):
                return .13+1.05*t**2.2, 24.35+1.6*t
            for i in range(arches+1):
                foot = s+step*i
                for way in (-1, 1):
                    path = []
                    for j in range(4):
                        t = j/3
                        x = foot+way*step*.5*sin(t*pi/2)
                        d, z = cove(t)
                        path.append(wall.pt(x, z, d))
                    if s-.01 <= foot+way*step*.5 <= s+width+.01:
                        m.rail(path, .045, GOLD, 3)
            for i in (0, 1):
                medallion(m, wall, s+width*i, 26.36, .19, GOLD, 1.63)
        s += width
        if b < len(bays)-1:
            pier(m, wall, s+gap/2, -1, gap, .48, 8.2, STONE)
            pier(m, wall, s+gap/2, 7.8, gap*.82, .3, 14.8, STONE)
            wall.panel(s+gap/2, 22.6, gap*.4, 1.6, GOLD, .06)
            s += gap
    for x, outer in ((end/2, side == 1), (wall.length-end/2, side == 0)):
        # Carry the corner piers across the mitre.
        shift = .15 if x > end else -.15
        for depth, z, h in ((.55, -1, 8.2), (.32, 7.8, 14.8)):
            w = end + (depth if outer else 0)
            pier(m, wall, x+(depth/2 if x > end else -depth/2)*outer, z, w, depth, h, STONE)
        pier(m, wall, x-shift, 20.55, .52, .72, 1.5, GOLD if m.detail else STONE)


def roof(m):
    m.cap(PLAN, ROOF, WHITE)
    # Lift penthouse and stair heads, positioned from the laser returns.
    block(m, 6.1, -4.6, E, 5.0, ROOF-.4, 28.9, SIDE, WHITE)
    m.prism([(7.3, -9.2), (9.8, -12.1), (9.8, -13.3), (13.9, -13.3), (13.9, -6.5),
             (E, -6.5), (E, -4.6), (7.3, -4.6)], ROOF-.4, 30.5, SIDE, WHITE)
    block(m, 7.0, S+.3, 9.1, -13.5, ROOF, 29.05, SIDE, WHITE)
    # Dark low roof at the northeast corner.
    block(m, 8.3, 5.7, E-.3, 11.0, ROOF-.1, 27.02, STEEL)
    # Low kerb on the south party wall.
    block(m, W+.65, S, 10, S+.3, ROOF-.2, 27.45, STONE)
    # Screened equipment well. Six units in two rows.
    x0, y0, x1, y1, top = -5.7, -10.4, 5.1, 7.4, 28.65
    for a, b, c, d in ((x0, y0, x1, y0+.16), (x0, y1-.16, x1, y1),
                       (x0, y0+.16, x0+.16, y1-.16), (x1-.16, y0+.16, x1, y1-.16)):
        block(m, a, b, c, d, ROOF, top, PLANT)
    for i, x in enumerate((-2.7, 2.2)):
        for j, y in enumerate((-7.1, -1.6, 3.9)):
            m.box(x, y, ROOF+.25, 2.7, 3.2, 1.35, WHITE, top=PLANT, bottom=False)
            if m.detail:
                for k in (-.75, .75):
                    m.column(x, y+k, ROOF+1.6, .56, .12, STEEL, 10)
                m.box(x+1.65, y, ROOF+.2, .5, 2.3, .55, PLANT, bottom=False)
    if m.detail:
        m.box(-.25, -1.5, ROOF+.15, .65, 15.5, .6, PLANT, bottom=False)
        for y in range(-9, 7, 2):
            m.box(x0-.06, y, ROOF, .1, .1, 1.7, STEEL, bottom=False)
        block(m, 8.6, -2.6, 11.4, 2.6, 28.9, 29.2, STEEL)


def build(m):
    m.sides(PLAN, -3, PLAN, ROOF, STONE)
    walls = m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
    facade(m, 0, walls[0], [3, 3, 3, 4])
    facade(m, 1, walls[1], [4, 3, 3, 3, 4])
    # Belt above the shops, sill of the arcade, and the coved main cornice.
    sweep(m, [(0, 6.85), (.5, 6.95), (.55, 7.45), (1.0, 7.65), (1.0, 7.9), (0, 8.1)], PALE)
    sweep(m, [(0, 21.45), (.4, 21.55), (.4, 21.7), (0, 21.72)], PALE)
    sweep(m, [(0, 22.16), (.42, 22.25), (.42, 22.45), (0, 22.55)], PALE)
    sweep(m, [(0, 24.75), (.18, 24.95), (.55, 25.45), (1.18, 25.95), (1.6, 26.05),
              (1.6, CORNICE), (.5, CORNICE), (.5, PARAPET), (-.65, PARAPET), (-.65, ROOF)], PALE)
    roof(m)
    # The blade sign that remains on the corner, left blank.
    a = 3*pi/4
    m.box(-14.0, 13.1, 8.3, 1.55, .5, 10.6, BLACK, a)
    if m.detail:
        for z in (9.6, 17.4):
            m.beam((-13.1, 12.2, z), (-13.6, 12.7, z), .07, STEEL, 4)
