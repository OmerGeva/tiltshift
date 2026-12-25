"""The Wainwright office building on Terry Avenue North, Seattle."""
from math import cos, hypot, pi, sin

from art import brick, clear_glass, glass, metal, warm


# Metres from the survey point. Shift to a centered local frame.
def P(x, y):
    return (round(x - 3.8, 3), round(y - 6.0, 3))


SW, TIP, INNER = P(-13.5, -30.3), P(11.35, -33.45), P(11.9, -28.0)
EAST0, NE = P(20.9, -16.3), P(21.1, 42.6)
BOX0, NW = P(8.1, 42.65), P(-13.1, 43.2)
BODY = [SW, TIP, INNER, EAST0, NE, BOX0, NW]
CURVE = [INNER, P(13.5, -27.5), P(15.1, -27.0), P(16.6, -26.55), P(18.0, -26.1),
         P(19.2, -25.65), P(20.1, -25.1), P(20.7, -24.35), P(20.95, -23.4),
         P(20.9, -22.2), P(20.65, -20.9), P(20.38, -19.5), P(20.2, -18.0), P(20.15, -16.45)]
BAY = [P(8.1, 42.65), P(20.35, 42.6), P(20.35, 44.65), P(8.1, 44.8)]
PODIUM = [P(-13.1, 43.2), P(8.1, 42.65), P(8.1, 44.55), P(-12.3, 44.75)]

PLACE = dict(name="Amazon Wainwright", at=[-122.33751635, 47.6240789],
             group="attraction", angle=0, view=[1, -2, 11, 18.45, 58, -48], detail=70,
             replace=[[SW, TIP, INNER, *CURVE[4:9], EAST0, NE, P(20.35, 44.65),
                       P(-12.3, 44.75), NW]],
             lot=dict(surface="plaza",
                      ground=[P(-14.6, -31.3), P(12.4, -34.7), P(13.2, -29.7), P(20.6, -28.2),
                              P(22.3, -25.5), P(22.3, 45.8), P(-14.2, 45.8)]))

ROOF, BRICK_TOP, GLASS_TOP = 23.0, 24.0, 23.4
FLOORS = [6.35, 10.55, 14.75, 18.95]     # office floors, evenly divided
PITCH = 4.2

RED = brick("a8705c")
RED_DARK = brick("8f5b4a")
PALE = "c9c7c0"
PALE_EDGE = "dcdad3"
CHARCOAL = metal("474b50")
SILVER = metal("c3c9cd")
FRAME = "d6dadb"
MEMBRANE = "aeb2b1"
PAD = "7e8384"
SCREEN = metal("a5abad")
LOUVER = metal("70777c")
STONE = "b0aca4"
PANE = glass("4b6272")
PANE_B = glass("5a7280")
SHOP = glass("3c4a52")
BLIND = "a3aaa9"
SPANDREL = glass("73868f")
GLOW = [warm("8b8168"), warm("7f7a69")]


def occupied(side, floor, bay):
    """A few steady rooms per side, the same at both detail levels."""
    return (side*29 + floor*23 + bay*31 + floor*bay*17 + bay*bay*7) % 53 < 10


def pane_color(side, floor, bay):
    if occupied(side, floor, bay):
        return GLOW[(floor + bay) % 2]
    return PANE_B if (side + floor*2 + bay*3) % 5 == 0 else PANE


def offset(path, d):
    """Move an open counterclockwise path inward, with mitred corners."""
    out = []
    for i, (x, y) in enumerate(path):
        normals = []
        for a, b in ((i-1, i), (i, i+1)):
            if a >= 0 and b < len(path):
                dx, dy = path[b][0]-path[a][0], path[b][1]-path[a][1]
                n = hypot(dx, dy)
                normals.append((-dy/n, dx/n))
        nx, ny = (sum(v)/len(normals) for v in zip(*normals))
        k = d/max(nx*nx + ny*ny, .35)
        out.append((x+nx*k, y+ny*k))
    return out


def parapet(m, path, top, tint, cap, width=.4):
    inner = offset(path, width)
    for a, b, c, d in zip(path, path[1:], inner[1:], inner):
        m.quad((*a, ROOF), (*b, ROOF), (*b, top), (*a, top), tint)
        m.quad((*c, ROOF), (*d, ROOF), (*d, top), (*c, top), MEMBRANE)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), cap)


def window(m, wall, s, z, width, h, lites, color, vent=True):
    """White metal frame around tall panes, with an opening light at the foot."""
    if not m.detail:
        wall.panel(s, z, width, h, color, .07)
        return
    wall.panel(s, z, width, h, FRAME, .05)
    step = width/lites
    for i in range(lites):
        t = s-width/2+step*(i+.5)
        low = h*.3 if vent else 0
        if vent:
            wall.panel(t, z+.09, step-.13, low-.12, color, .09)
        wall.panel(t, z+low+.05, step-.13, h-low-.14, color, .09)
    wall.box(s, z-.13, width+.2, .22, .13, STONE, .1)


def brick_floor_bays(m, wall, side, bays):
    for f, z in enumerate(FLOORS):
        for b, (s, width, lites) in enumerate(bays):
            color = pane_color(side, f, b)
            # Middle bays pair a pane with a pale blind panel.
            if lites == 2 and not occupied(side, f, b):
                window(m, wall, s, z+.95, width, 2.55, 2, color, False)
                if m.detail:
                    wall.panel(s+width/4, z+1.05, width*.36, 2.33, BLIND, .12)
            else:
                window(m, wall, s, z+.95, width, 2.55, lites, color, lites > 1)
        if m.detail:
            wall.panel(wall.length/2, z-.12, wall.length-.1, .1, RED_DARK, .03)


def curtain_bay(m, wall, side, column):
    """One module of the silver-framed curtain wall, floors two to five."""
    u = wall.length/2
    for f, z in enumerate(FLOORS):
        lit = occupied(side, f, column)
        wall.panel(u, z+.12, wall.length-.1, 3.5, pane_color(side, f, column), .03)
        if m.detail:
            wall.panel(u, z+.12, wall.length-.1, .72, SPANDREL, .05)
            for h in (.84, 1.62, 2.92):
                wall.panel(u, z+h, wall.length, .07, FRAME, .07)
            if not lit and (column + f) % 4 == 1:
                wall.panel(u, z+2.99, wall.length-.1, .62, SPANDREL, .05)
    if m.detail:
        wall.panel(.045, FLOORS[0]-.2, .09, GLASS_TOP-FLOORS[0]+.1, FRAME, .09)


def split(a, b, n):
    return [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]


def glass_volume(m, path, side, base):
    """A hanging glass bay. `path` runs counterclockwise along its open sides."""
    for a, b in zip(path, path[1:]):
        m.quad((*a, base), (*b, base), (*b, ROOF), (*a, ROOF), SILVER)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        curtain_bay(m, m.wall(a, b), side, i)
    parapet(m, path, GLASS_TOP, SILVER, SILVER, .3)


def awning(m, wall, s, width):
    z, out = 3.1, 1.7
    a, b = wall.pt(s-width/2, z, .06), wall.pt(s+width/2, z, .06)
    c, d = wall.pt(s+width/2, z+.3, out), wall.pt(s-width/2, z+.3, out)
    m.quad(a, b, c, d, clear_glass("a9c4c4"))
    if m.detail:
        m.beam(d, c, .06, CHARCOAL, 4)
        for k in (-.5, 0, .5):
            t = s+k*(width-.15)
            m.beam(wall.pt(t, z-.03, .05), wall.pt(t, z+.27, out), .055, CHARCOAL, 4)
            m.beam(wall.pt(t, z+1.35, .05), wall.pt(t, z+.3, out-.25), .025, SILVER, 3)


def storefront(m, wall, s, width, side, i, top=5.75):
    lit = (i*5 + side) % 4 == 1
    wall.panel(s, .5, width, 2.9, SHOP, .07)
    if lit:
        wall.panel(s-width/4, .6, width*.44, 2.6, GLOW[0], .1)
    wall.panel(s, 3.62, width, top-3.62, LOUVER, .07)
    if m.detail:
        n = max(2, round(width/1.6))
        for k in range(n+1):
            wall.panel(s-width/2+.05+(width-.1)*k/n, .5, .09, 2.9, FRAME, .13)
        wall.panel(s, 2.45, width, .08, FRAME, .13)
        wall.panel(s, 3.4, width, .22, SILVER, .13)
        for k in range(6):
            wall.panel(s, 3.8+k*.33, width-.1, .1, "5f666b", .1)
        wall.panel(s, 0, width, .5, STONE, .09)


def east(m):
    wall = m.wall(EAST0, NE)
    pitch, start = 9.12, 4.35
    bays = [(1.15, .95, 1)]
    for i in range(6):
        s = start+pitch*i+.35
        bays.append((s, 5.3, 3))
        if i < 5:
            bays.append((s+pitch/2, 1.9, 2))
    bays.append((wall.length-1.35, 1.0, 1))
    brick_floor_bays(m, wall, 0, bays)
    for i in range(6):
        s = start+pitch*i+.35
        storefront(m, wall, s, 7.3, 0, i)
        awning(m, wall, s, 7.0)
    if m.detail:
        wall.panel(wall.length/2, 5.95, wall.length-.1, .22, STONE, .06)
        for i in range(7):                       # brick control joints
            s = max(.3, start+pitch*(i-.5)+.35)
            if s < wall.length-.2:
                wall.panel(s, 6.2, .06, 17.5, RED_DARK, .025)
    for i in (1, 3, 5):
        m.light(*wall.xy(start+pitch*i, 1.3), 2.9, 5.5, "ffd6a0")


def north(m):
    # Brick wall framed in charcoal, above a one-story brick base.
    wall = m.wall(BOX0, NW)
    bays = [(1.0, .8, 1), (3.9, 1.9, 2), (9.7, 6.0, 4), (14.6, 1.9, 2), (18.2, 1.0, 1)]
    brick_floor_bays(m, wall, 1, bays)
    wall.box(wall.length-.45, 6.1, .9, .85, BRICK_TOP-6.1, CHARCOAL, .42)
    wall.box((wall.length-.9)/2, BRICK_TOP-.75, wall.length-.9, .85, .75, CHARCOAL, .42)

    m.prism(PODIUM, 0, 6.1, RED, cap=MEMBRANE)
    base = m.wall(PODIUM[2], PODIUM[3])
    for i in range(3):
        storefront(m, base, 3.7+6.5*i, 5.2, 1, i+1)
    base.panel(base.length/2, 5.85, base.length, .3, SILVER, .06)

    # Corner glass bay floating above a recessed shopfront.
    b = [BAY[1], BAY[2], BAY[3], BAY[0]]
    path = split(b[0], b[1], 1) + split(b[1], b[2], 8)[1:] + [b[3]]
    glass_volume(m, path, 2, 5.7)
    m.cap(BAY[::-1], 5.7, CHARCOAL)
    recess = m.wall(NE, BOX0)
    storefront(m, recess, 6.55, 10.6, 2, 3, 5.6)
    m.light(*recess.xy(6.5, 1.2), 3.3, 6, "ffdcae")


def southeast(m):
    glass_volume(m, CURVE, 3, 5.35)
    m.cap(CURVE[::-1], 5.35, SILVER)
    # Recessed lobby under the curve.
    lobby = m.wall(INNER, EAST0)
    storefront(m, lobby, lobby.length/2+1.2, 10.6, 3, 6, 5.2)
    if m.detail:
        door = lobby.length/2+1.2
        lobby.panel(door, .15, 2.1, 2.3, SILVER, .15)
        for k in (-.5, .5):
            lobby.panel(door+k, .25, .82, 2.05, SHOP, .18)
    for x, y in (P(18.45, -23.8), P(14.5, -25.7)):
        m.column(x, y, 0, .42, 5.35, "bcb9b2", 12 if m.detail else 6, cap=False)
    m.light(*P(17.2, -23.7), 4.6, 7.5, "ffdeb0")

    # Fan-shaped entrance canopy, all blank glass and steel ribs.
    outer = [P(12.1, -29.6), P(14.4, -29.2), P(16.6, -28.6), P(18.6, -27.75),
             P(20.3, -26.6), P(21.5, -25.1), P(22.2, -23.3), P(22.4, -21.3)]
    inner = [CURVE[i] for i in (0, 1, 3, 4, 5, 7, 8, 10)]
    for a, b, c, d in zip(outer, outer[1:], inner[1:], inner):
        m.quad((*a, 4.75), (*b, 4.75), (*c, 4.95), (*d, 4.95), clear_glass("a9c4c4"))
        if m.detail:
            m.beam((*a, 4.7), (*b, 4.7), .07, CHARCOAL, 4)
    if m.detail:
        for a, b in zip(outer, inner):
            m.beam((*b, 4.9), (*a, 4.7), .07, CHARCOAL, 4)


def south(m):
    # The full-height charcoal blade closes the south wall at its east end.
    wall = m.wall(SW, TIP)
    bays = [(1.5, 1.0, 1), (6.3, 5.3, 3), (10.9, 1.9, 2), (15.4, 5.3, 3), (20.0, 1.9, 2), (22.7, .95, 1)]
    brick_floor_bays(m, wall, 4, bays)
    for i, s in enumerate((6.3, 15.4)):
        storefront(m, wall, s, 6.4, 4, i+2)
    wall.box((wall.length-.45)/2, BRICK_TOP-.75, wall.length-.45, .7, .75, CHARCOAL, .34)
    side = m.wall(TIP, INNER)
    side.box(.4, 0, .8, .9, BRICK_TOP, CHARCOAL, .45)
    side.box((side.length+.8)/2, BRICK_TOP-.75, side.length-.8, .9, .75, CHARCOAL, .45)
    for f, z in enumerate(FLOORS):
        window(m, side, 2.35, z+.35, 1.7, 3.3, 1, pane_color(5, f, 0), True)
    side.panel(2.35, .2, 1.7, 4.8, SHOP, .07)


def west(m):
    # Pale alley side: broad windows alternating with narrow ones.
    wall = m.wall(NW, SW)
    m.quad(wall.pt(0, 0, .03), wall.pt(wall.length, 0, .03),
           wall.pt(wall.length, ROOF, .03), wall.pt(0, ROOF, .03), PALE)
    pitch = wall.length/9
    for f, z in enumerate(FLOORS):
        for b in range(9):
            s = pitch*(b+.5)
            window(m, wall, s-1.0, z+.95, 4.6, 2.5, 3, pane_color(6, f, b*2), True)
            window(m, wall, s+2.75, z+.95, 1.2, 2.5, 1, pane_color(6, f, b*2+1), False)
        if m.detail:
            wall.panel(wall.length/2, z-.1, wall.length, .16, PALE_EDGE, .06)
    for b in range(10):
        if m.detail:
            wall.box(min(max(pitch*b, .25), wall.length-.25), 0, .5, .3, ROOF+.95, PALE_EDGE, .15)
    for b in range(1, 9, 2):
        wall.panel(pitch*(b+.5), 1.2, 4.8, 2.6, LOUVER, .08)


def rooftop(m):
    # Long penthouse with a slight metal rim.
    x0, y0 = P(.1, -28.7)
    x1, y1 = P(9.05, 6.75)
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, ROOF, w, d, 4.55, SCREEN, top=MEMBRANE, bottom=False)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    for a, b in zip(ring, ring[1:]):
        lip = m.wall(a, b)
        lip.box(lip.length/2, ROOF+4.35, lip.length, .22, .45, SILVER, .02)
    if m.detail:
        for face in m.walls(ring[:-1]):
            n = max(3, round(face.length/2.4))
            for i in range(1, n):
                face.panel(face.length*i/n, ROOF+.1, .07, 4.2, "8d9496", .03)
        for y in (-20.5, -4.0):
            m.column(*P(5.5, y), ROOF+4.55, .3, .22, LOUVER, 8)

    # Stair and exhaust housing to the northwest.
    x, y = P(-6.95, 21.9)
    m.box(x, y, ROOF, 5.1, 3.2, 3.45, SCREEN, top=MEMBRANE, bottom=False)
    if m.detail:
        m.box(x, y, ROOF+3.45, 5.25, 3.35, .12, SILVER, bottom=False)
        m.wall((x+2.55, y-1.6), (x+2.55, y+1.6)).panel(1.6, ROOF+.1, 1.0, 2.1, CHARCOAL)

    # Two fan units on a frame immediately north of the penthouse.
    for y in (10.15, 13.45):
        x, yy = P(5.75, y)
        m.box(x, yy, ROOF+.55, 2.85, 2.6, 3.3, LOUVER, top=SILVER)
        m.column(x, yy, ROOF+3.85, 1.02, .3, CHARCOAL, 14 if m.detail else 6)
        if m.detail:
            for k in range(3):
                a = k*pi/3
                m.beam((x-.95*cos(a), yy-.95*sin(a), ROOF+4.17),
                       (x+.95*cos(a), yy+.95*sin(a), ROOF+4.17), .035, SILVER, 3)
            for sx in (-1.2, 1.2):
                m.box(x+sx, yy, ROOF, .16, 2.4, .55, CHARCOAL, bottom=False)
    x, y = P(3.2, 11.8)
    m.box(x, y, ROOF, 1.5, 6.6, 1.95, SCREEN, bottom=False)
    if m.detail:
        for k in (-2.2, -.7, .8, 2.3):
            m.beam((x+.4, y+k, ROOF+1.6), (x+1.9, y+k, ROOF+1.6), .13, SILVER, 6)
    # Low duct on the southwest side.
    m.box(*P(-3.0, -23.0), ROOF, 5.0, 1.5, 1.9, SILVER, bottom=False)
    m.box(*P(-1.0, -21.0), ROOF, 1.5, 2.5, 2.1, SILVER, bottom=False)

    # Service walkway pads, placed by eye around the equipment.
    for x, y, w, d in ((-3.6, -5.0, .75, 41), (12.2, -7.0, .75, 45), (4.7, 15.85, 15.7, .75),
                       (4.7, 19.8, .75, 7.1)):
        m.box(*P(x, y), ROOF, w, d, .06, PAD, bottom=False)
    a, b = P(4.7, 23.2), P(-11.0, 39.0)
    n = hypot(b[0]-a[0], b[1]-a[1])
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, ROOF, n, .75, .06, PAD, -pi/4-.004, bottom=False)


def build(m):
    m.prism(BODY, 0, ROOF, RED, cap=False)
    deck = [SW, TIP, *CURVE, EAST0, NE, *BAY[1:], BOX0, NW]
    m.cap(deck, ROOF, MEMBRANE)
    parapet(m, [P(20.1, -16.42), EAST0, NE, BOX0, NW], BRICK_TOP, RED, SILVER)
    parapet(m, [NW, SW], BRICK_TOP, PALE, PALE_EDGE)
    parapet(m, [SW, TIP, INNER], BRICK_TOP, RED, CHARCOAL)
    east(m)
    north(m)
    southeast(m)
    south(m)
    west(m)
    rooftop(m)
