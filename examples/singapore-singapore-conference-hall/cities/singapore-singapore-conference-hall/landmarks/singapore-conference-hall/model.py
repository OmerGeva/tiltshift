"""Singapore Conference Hall, the 1965 butterfly-roofed hall at 7 Shenton Way.

+X runs along the building toward Maxwell Road, -Y faces Shenton Way.
"""
from art import ceramic, glass, metal, pavers, warm

# Outer roof edge, then the hall's published 210 by 140 ft (64 by 43 m) body.
RX, RY = 38.2, 28.0
BX, BY = 32.0, 21.35
# The lower service block beyond the Union Street end of the roof.
BLOCK = [(-49.85, -14.8), (-31.6, -14.8), (-31.6, 18.8), (-49.85, 18.8)]

# Paving stays close to the walls, inside the kerbs of the drives around it.
GROUND = [(-50.6, -15.6), (-34, -15.6), (-34, -31.4), (34, -31.4), (34, -5.2), (39.2, -5.2),
          (39.2, 5.2), (34, 5.2), (34, 28.1), (-34, 28.1), (-34, 19.6), (-50.6, 19.6)]

PLACE = dict(name="Singapore Conference Hall", at=[103.84895581, 1.27611414], angle=-121.73,
             group="attraction", view=[-2, 0, 9, 18.85, 60, 112], detail=60,
             replace=[[(-49.85, -14.8), (-32, -14.8), (-32, -21.5), (32, -21.5), (32, -4.4), (38.6, -4.4),
                       (38.6, 4.4), (32, 4.4), (32, 21.5), (-32, 21.5), (-32, 18.8), (-49.85, 18.8)]],
             lot=dict(ground=GROUND, surface="plaza"))

CREAM = "e9dfc4"
PALE = "f0ecdf"
WHITE = "f2f1ec"
JOINT = "cfc4a8"
SOFFIT = "d8d2c3"
ROOF = ceramic("c3c1b9")
PLUM = "553a42"
RIB = "6f4c55"
PANE = glass("3d6f68")
DARK = glass("263a40")
FRAME = metal("dfe2d9")
SCREEN = "8a8482"
SLAT = "a8a29f"
FIN = "f0ede6"
OCHRE = "d98d3f"
STONE = pavers("aaa79f")
GREEN = "587a48"
LAMP = warm("938b78")
LAMP2 = warm("7f7f70")


def occupied(i, j, k):
    """The same few rooms glow at both detail levels."""
    return (i*7 + j*5 + k*3 + i*j) % 13 < 2


class Side:
    """One long elevation. X stays the building's own X on either front."""

    def __init__(self, m, back):
        y = BY if back else -BY
        self.m, self.back, self.sign = m, back, 1 if back else -1
        self.wall = m.wall((BX, y), (-BX, y)) if back else m.wall((-BX, y), (BX, y))

    def s(self, x):
        return BX-x if self.back else x+BX

    def panel(self, a, b, z, top, tint, out):
        self.wall.panel(self.s((a+b)/2), z, b-a, top-z, tint, out)

    def block(self, a, b, z, top, near, far, tint, cap=None):
        """A solid between two distances out from the hall's face."""
        self.m.box((a+b)/2, self.sign*(BY+(near+far)/2), z, b-a, far-near, top-z, tint, top=cap)

    def glazing(self, a, b, z, top, cols, rows, out, seed):
        self.panel(a, b, z, top, PANE, out)
        w, h = (b-a)/cols, (top-z)/rows
        for i in range(cols):
            for j in range(rows):
                if occupied(i, j, seed):
                    self.panel(a+i*w+.14, a+(i+1)*w-.14, z+j*h+.14, z+(j+1)*h-.14,
                               LAMP if (i+j) % 2 else LAMP2, out+.07)
        if self.m.detail:
            for i in range(cols+1):
                self.panel(a+i*w-.07, a+i*w+.07, z, top, FRAME, out+.14)
            for j in range(rows+1):
                self.panel(a, b, z+j*h-.06, z+j*h+.06, FRAME, out+.17)


def roof(m):
    def top(y): return 21.4+.6*abs(y)/RY
    def under(y): return 17.2+.6*abs(y)/RY
    def deck(y): return 18.5+2.8*abs(y)/RY
    e = .55
    for sx in (-1, 1):
        for y0, y1 in ((-RY, 0), (0, RY)):
            a, b = (y0, y1) if sx > 0 else (y1, y0)
            x, xi = sx*RX, sx*(RX-e)
            m.quad((x, a, under(a)), (x, b, under(b)), (x, b, top(b)), (x, a, top(a)), PALE)
            m.quad((x, a, top(a)), (x, b, top(b)), (xi, b, top(b)), (xi, a, top(a)), WHITE)
            m.quad((xi, b, deck(b)), (xi, a, deck(a)), (xi, a, top(a)), (xi, b, top(b)), JOINT)
    for sy in (-1, 1):
        x0, x1 = (-RX, RX) if sy < 0 else (RX, -RX)
        y, yi = sy*RY, sy*(RY-e)
        m.quad((x0, y, 17.8), (x1, y, 17.8), (x1, y, 22), (x0, y, 22), PALE)
        m.quad((x0, y, 22), (x1, y, 22), (x1, yi, 22), (x0, yi, 22), WHITE)
        m.quad((x1, yi, deck(yi)), (x0, yi, deck(yi)), (x0, yi, 22), (x1, yi, 22), JOINT)
        # Two planes drain to the valley. Below, the soffit follows more gently.
        m.quad((x0, yi, deck(yi)), (x1, yi, deck(yi)), (x1, 0, 18.5), (x0, 0, 18.5), ROOF)
        m.quad((x0, 0, 17.2), (x1, 0, 17.2), (x1, y, 17.8), (x0, y, 17.8), SOFFIT)
        if m.detail:
            for i in range(1, 10):
                x = -RX+i*2*RX/10
                p, q = (-.07, .07) if sy < 0 else (.07, -.07)
                m.quad((x+p, yi, deck(yi)+.05), (x+q, yi, deck(yi)+.05),
                       (x+q, sy*.5, deck(.5)+.05), (x+p, sy*.5, deck(.5)+.05), JOINT)
    m.box(0, 0, 18.5, 58, .9, .14, metal("8c908d"), bottom=False)
    if m.detail:
        for sx in (-1, 1):
            wall = m.wall((RX, -RY), (RX, RY)) if sx > 0 else m.wall((-RX, RY), (-RX, -RY))
            for i in range(1, 16):
                s = i*2*RY/16
                if abs(s-RY) > 5:
                    y = s-RY
                    wall.panel(s, under(y)+.12, .07, 4, JOINT, .05)


def screens(m):
    """Louvred sunscreens hung just outside both long edges."""
    for back in (False, True):
        side = Side(m, back)
        out = RY-BY
        side.block(-33.2, 33.2, 15.1, 22.15, out+.12, out+.3, SCREEN)
        for i in range(17):
            x = -33.2+i*66.4/16
            if m.detail or i % 2 == 0:
                side.panel(x-.11, x+.11, 14.85, 22.25, FIN, out+.62)
        if m.detail:
            for j in range(14):
                z = 15.3+j*.49
                side.panel(-33.2, 33.2, z, z+.2, SLAT, out+.4)
            for i in range(48):
                x = -33.2+(i+.5)*66.4/48
                side.panel(x-.06, x+.06, 14.95, 22.2, FIN, out+.5)
            for x in (-33.2, 33.2):
                side.block(x-.08, x+.08, 14.9, 22.2, out+.1, out+.65, FIN)


def picture_box(side):
    """The splayed glass box above the drop-off, left blank."""
    m, a, b, z, top, out = side.m, -21.5, -1.5, 6.1, 14.5, 5.9
    side.block(a, b, z, top, -2.6, out-1.2, "dcdad3")
    outer = [(a, z), (b, z), (b, top), (a, top)]
    inner = [(a+1.7, z+1.35), (b-1.7, z+1.35), (b-1.7, top-1.35), (a+1.7, top-1.35)]
    if side.back:
        outer, inner = [[(-23-x, h) for x, h in r] for r in (outer, inner)]
    def at(p, d): return side.wall.pt(side.s(p[0]), p[1], d)
    for i in range(4):
        j = (i+1) % 4
        m.quad(at(outer[i], out), at(outer[j], out), at(inner[j], out-.9), at(inner[i], out-.9), WHITE)
        m.quad(at(outer[i], out-1.2), at(outer[j], out-1.2), at(outer[j], out), at(outer[i], out), WHITE)
    side.panel(a+1.7, b-1.7, z+1.35, top-1.35, DARK, out-.9)
    for i in (1, 4, 5):
        x = a+1.7+i*16.6/7
        side.panel(x+.3, x+1.7, z+1.7, z+3.9, LAMP2, out-.82)
    if m.detail:
        for i in range(1, 7):
            x = a+1.7+i*16.6/7
            side.panel(x-.05, x+.05, z+1.35, top-1.35, FRAME, out-.76)
        for i in range(8):
            x = a+1.4+i*17.2/7
            side.block(x-.12, x+.12, z-.18, z+.02, .2, out-.5, "8c8b87")


def long_side(m, back):
    side = Side(m, back)
    seed = 4 if back else 0
    # Blank tower and slim glazed stair at the Union Street end.
    side.block(-32, -27, 0, 17.6, -3, 0, CREAM)
    side.glazing(-26.2, -21.6, .5, 16.4, 4, 10, -2.2, seed+1)
    # Double-height foyer behind the drop-off, and the entrance hall beside it.
    side.glazing(-21.6, -1.4, .3, 5.9, 12, 4, -2.2, seed+2)
    side.glazing(-1.4, 7.2, .3, 16.6, 6, 9, -2.2, seed+3)
    side.panel(-21.6, -1.4, 14.6, 16.9, DARK, -2.2)
    picture_box(side)
    for x in (-20, -11.5, -3):
        side.block(x-.45, x+.45, 0, 6.1, 3.3, 4.2, CREAM)
    # The broad cream pier with its narrow ochre return.
    side.block(7.2, 15.6, 0, 17.5, -3, 1.6, CREAM)
    side.block(15.6, 16.8, 0, 17.5, -3, .9, OCHRE)
    # The hall itself: plum ribbed cladding between tall free columns.
    side.block(16.8, 32, 7.2, 15.6, -3, -1.1, PLUM)
    side.panel(16.8, 32, 15.6, 17.4, DARK, -2.3)
    side.glazing(16.8, 31.4, 1, 6.5, 10, 4, -2.2, seed+5)
    side.panel(16.8, 32, 0, 1, CREAM, -2.1)
    for x in (-26.7, 19.4, 25.4, 31.5):
        side.block(x-.5, x+.5, 0, 17.6, -.3, .7, PALE)
    if m.detail:
        for i in range(31):
            x = 17+i*.49
            side.panel(x-.1, x+.1, 7.2, 15.6, RIB, -1.02)
        for a, b, out in ((-32, -27.3, .05), (7.2, 15.6, 1.65)):
            for z in (3.5, 7, 10.5, 14):
                side.panel(a, b, z-.05, z+.05, JOINT, out)
    if back:
        terrace(side)
    else:
        # Entrance canopy. Its fascia and the hanging pier carry no lettering.
        side.block(-4.2, 7.2, 3.9, 5.1, -2, 4.4, WHITE)
        side.block(1.9, 3.2, 5.1, 16.8, -2, -1.3, WHITE)
        for x in (-3.4, 2.4):
            side.block(x-.4, x+.4, 0, 3.9, 3.2, 4, PALE)
        for x in (-1, 1.5, 4):
            side.panel(x, x+1.6, .4, 3.1, LAMP, -2)
        for x, h in ((11, 6.5), (20.5, 7.5), (29, 7)):
            m.tree(x, -30, 0, h, "palm")
        m.light(1, -BY-2, 2.5, 7, "ffd59a")
        m.light(-11.5, -BY-2.5, 3, 9, "ffd59a")
        if m.detail:
            for a, b in ((8, 15), (17.5, 31)):
                m.box((a+b)/2, -29.8, 0, b-a, 1.5, .9, GREEN, bottom=False)


def terrace(side):
    """Raised terrace and the broad outside stair on the seaward front."""
    m = side.m
    side.block(-1.5, 31, 3.7, 4.3, -2.1, 1.9, CREAM)
    for x in (1, 13, 19.4, 25.4):
        side.block(x-.3, x+.3, 0, 3.7, 1.1, 1.7, PALE)
    a, b = 2.5, 10.5
    n = 16 if m.detail else 5
    for i in range(n):
        near = 1.9+i*4.7/n
        side.block(a, b, 0, 4.3*(1-(i+.5)/n), near, near+4.7/n, "ddd3b8")
    for x in (a, b):
        y0, y1 = side.sign*(BY+1.9), side.sign*(BY+6.6)
        for z, r in ((.95, .16), (.42, .1)) if m.detail else ((.8, .2),):
            m.beam((x, y0, 4.3+z), (x, y1, .15+z), r, PALE, 4)
    for x0, x1 in ((-1.5, a), (b, 31)):
        side.block(x0, x1, 5.05, 5.3, 1.6, 1.85, PALE)
        if m.detail:
            side.block(x0, x1, 4.62, 4.75, 1.65, 1.8, PALE)
            k = max(2, round((x1-x0)/1.9))
            for i in range(k+1):
                x = x0+.1+(x1-x0-.2)*i/k
                side.block(x-.1, x+.1, 4.3, 5.05, 1.62, 1.82, PALE)


def maxwell_end(m):
    """White floating boxes either side of the stair core."""
    x = BX
    for sy in (-1, 1):
        m.box(x-1, sy*12.7, 7.2, 4.4, 15.8, 8.6, WHITE)
        wall = m.wall((x+1.2, sy*12.7-7.9), (x+1.2, sy*12.7+7.9))
        # Corner windows near both ends of each upper storey.
        for t, k in ((1.2, 0), (14.6, 1)):
            for j, z in enumerate((8.7, 12.4)):
                on = (k+j*2+(sy > 0)) % 4 == 1
                wall.panel(t, z, 2, 2.6, LAMP2 if on else PANE, .06)
                if m.detail:
                    wall.panel(t, z, .09, 2.6, FRAME, .12)
                    wall.panel(t, z+1.3, 2, .09, FRAME, .14)
        lower = m.wall((x-1.4, sy*12.2-8), (x-1.4, sy*12.2+8))
        lower.panel(8, 0, 16, 4.9, "c9cbc8", .05)
        lower.panel(8, 4.9, 16, 2.1, PANE, .08)
        for i in range(10):
            if i in (2, 7) and sy < 0 or i == 5 and sy > 0:
                lower.panel(.8+i*1.6, 5.15, 1.25, 1.6, LAMP, .14)
            if m.detail:
                lower.panel(i*1.6+.05, 4.9, .1, 2.1, FRAME, .17)
        lower.panel(8, 15.8, 16, 1.4, DARK, .08)
        for y in (6.6, 19.6):
            m.box(x+.2, sy*y, 15.8, .7, .7, 1.7, PALE)


def cores(m):
    # Both stair cores pass up through the valley of the roof.
    m.box(34.9, 0, 0, 7.4, 4.8, 27.2, WHITE)
    m.box(33.4, 0, 0, 6.4, 8.8, 26.4, PALE)
    end = m.wall((36.6, -4.4), (36.6, 4.4))
    for s in (1, 7.8):
        end.panel(s, .4, .9, 16.6, DARK, .06)
        for j, z in enumerate((2.6, 6.8, 11, 14.6)):
            if (j+int(s)) % 4 == 1:
                end.panel(s, z, .7, 1.3, LAMP, .12)
    end.panel(7.8, 22.6, .9, 3.4, DARK, .06)
    m.box(-34, 0, 14, 7.6, 9.6, 12.2, CREAM)
    m.box(-29.8, .8, 18, 4.2, 6.4, 6.8, PALE)
    for x, y, z, h in ((32.2, -2.8, 26.4, 3.2), (33.2, 3.2, 26.4, 2.4), (-35.6, 2.6, 26.2, 2)):
        m.beam((x, y, z), (x, y, z+h), .09, metal("a9aaa7"), 4)
        if m.detail:
            m.box(x, y, z+h*.55, .5, .2, .9, WHITE)
    if m.detail:
        face = m.wall((38.6, -2.4), (38.6, 2.4))
        for z in (4, 8, 12, 16, 20, 24):
            face.panel(2.4, z, 4.8, .07, JOINT, .05)
        for y in (-2, 0, 2):
            m.box(-34, y, 26.2, 1.5, 1.2, .8, metal("b8bbb8"), bottom=False)


def service_block(m):
    # The ground storey steps back beneath the plain upper storeys.
    m.box(-40.3, 2, 0, 17.6, 31.4, 3.1, "a9a797", top=False, bottom=False)
    m.prism(BLOCK, 3.1, 15.3, CREAM, "cfcabb", bottom=True)
    for wall in m.walls(BLOCK)[::2]:
        wall.panel(8.6, 13.1, 12, .7, DARK, .06)
    face = m.wall(BLOCK[3], BLOCK[0])
    for j, z in enumerate((4.7, 7.4, 10.1, 12.8)):
        for i in range(10):
            on = (i*3+j*7) % 17 in (1, 9)
            face.panel(2.1+i*3.27, z, 1, 1.1, LAMP if on else DARK, .06)
    for ring_wall in m.walls(BLOCK):
        ring_wall.box(ring_wall.length/2, 15.3, ring_wall.length, .4, .6, PALE, -.2)
    if m.detail:
        for wall in (m.walls(BLOCK)[0], m.walls(BLOCK)[2], face):
            for z in (7.25, 9.95):
                wall.panel(wall.length/2, z-.7, wall.length, .07, JOINT, .045)
        for x, y in ((-44, -6), (-44, 4), (-42, 12)):
            m.box(x, y, 15.3, 3, 2.2, 1.3, metal("b4b8b6"), bottom=False)


def build(m):
    m.box(0, 0, .02, 66, 55.6, .06, STONE, bottom=False)
    # The recessed body behind the layered elevations.
    m.box(-.7, 0, 0, 62.4, 38.2, 17.4, "b9b09b", top=False, bottom=False)
    service_block(m)
    for back in (False, True):
        long_side(m, back)
    maxwell_end(m)
    roof(m)
    screens(m)
    cores(m)
