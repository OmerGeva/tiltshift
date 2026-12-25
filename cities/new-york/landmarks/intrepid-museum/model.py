"""Pier 86. Local X points along the pier towards Manhattan."""
from math import cos, sin
from art import glass, lit, metal

PLACE = dict(name="Intrepid Museum", at=[-74.00155, 40.76415], angle=-29,
             group="attraction", view=[-15, -43, 9, 17.06, 50, 186],
             anchor=[-41, -83, 46], detail=115, clear=[[9, -26, 274, 43]])

STEEL = metal("8999a4")
PALE = metal("c1cbd0")
INK = "263747"
PANE = glass("25495e")
WHITE = "f4f2e7"


def aircraft(m, x, y, heading, size, paint, concorde=False):
    c, s = cos(heading)*size, sin(heading)*size
    z = 6 if concorde else 21.2

    def point(u, v, h=0):
        return (x+c*u-s*v, y+s*u+c*v, z+h*size)

    def tube(u, v, r, end, color, offset=0, h=0):
        m.beam(point(u, offset, h), point(v, offset, h), r*size, color,
               10 if concorde else 6, end*size)

    radius = .45 if concorde else .88
    tube(-8, -5, .08, radius, paint)
    tube(-5, 4, radius, radius, paint)
    tube(4, 8, radius, .03, paint)
    tube(3, 5, radius*.56, .04, PANE, h=radius*.83)
    wing = [(-5, 0), (-5.6, -3.4), (-4, -3.2), (4, 0),
            (-4, 3.2), (-5.6, 3.4)] if concorde else [
                (-3, 0), (-4, -5.5), (-2, -5.5), (3, 0), (-2, 5.5), (-4, 5.5)]
    m.prism([point(*v)[:2] for v in wing], z-.22, z+.05, paint, bottom=True)
    m.quad(point(-7, 0), point(-4, 0), point(-6, 0, 2.35),
           point(-7, 0, 2.35), paint)
    for sign in (-1, 1):
        if concorde:
            tube(-5.4, -1.3, .33, .33, INK, 1.55*sign, -.31)
            if m.detail:
                for j in range(-16, 15):
                    m.box(x+j, y+sign*1.72, z+.26, .4, .14, .33, PANE)
        else:
            m.tri(point(-7, 0), point(-7.4, sign*2.6), point(-4, 0), paint)
        if m.detail or concorde:
            foot = point(-2, sign*.84)
            m.column(*foot[:2], 1 if concorde else 19, .16, z-(1 if concorde else 19), INK, 5)
    if concorde:
        m.column(x+16, y, 1, .21, 4, INK, 6)


def island(m):
    m.box(8, -84, 19, 36, 9, 8, STEEL)
    m.box(0, -84, 27, 12, 8, 10, PALE)
    m.box(0, -84, 37, 12.5, 8.4, 1.3, INK)
    for z, width in [(27, 18), (31, 16), (35, 11)]:
        m.box(16, -84, z, width, 11, 2, PALE)
        m.box(16, -84, z+2, width+1, 12, 1.55, PANE)
        m.box(16, -84, z+3.55, width+2, 13, .45, STEEL)
        for i in range(-4, 5):
            if (i+z)%4 == 0:
                m.box(16+i, -90.08, z+2.2, .84, .18, 1, lit("ffe0a0"))
    for x, base, height in [(13, 39, 17), (-5, 38, 10)]:
        m.column(x, -84, base, .84, height, INK, 7, .23)
        for h, w in [(height*.35, 14), (height*.72, 9)]:
            m.box(x, -84, base+h, w, .65, .48, INK)
            if m.detail:
                for sign in (-1, 1):
                    end = x+sign*w/2
                    m.beam((x, -84, base+h-3), (end, -84, base+h), .16, INK)
                    m.column(end, -84, base+h, .1, 2.6, STEEL, 4)
        m.box(x, -84, base+height-2, 5, 1, 1.6, STEEL, -.4)
        m.light(x, -84, base+height, 3, "ff5030", True)
    m.beam((10, -87, 43), (10, -89, 43), .5, PALE, 12, 2.25)
    m.light(11, -93, 29, 23, "72acff")


def carrier(m):
    # Flared bow and rounded transom, with a wider hangar above the boot stripe.
    stations = [(-139, 7), (-130, 13), (-90, 16), (69, 16),
                (104, 12), (125, 6), (137, .6)]

    def hull(scale, flare):
        return [(x*scale, -69+sign*w*flare) for sign in (-1, 1)
                for x, w in (stations if sign < 0 else stations[::-1])]

    m.prism(hull(.93, .84), -5, 2, INK, False, hull(.95, .94))
    m.prism(hull(.95, .94), 2, 17, STEEL, False, hull(1, 1.12))
    deck = [(-141, -85), (-82, -86), (-78, -91), (61, -91),
            (66, -87), (118, -87), (138, -78), (138, -58),
            (125, -53), (76, -50), (38, -41), (3, -41),
            (-83, -51), (-141, -51)]
    m.prism(deck, 17, 19, PALE, "586574", bottom=True)
    for y in (-79, -56):
        m.box(87, y, 19.04, 93, .56, .09, WHITE)
    for x in range(-57, 135, 12):
        m.box(x, -68, 19.04, 6, .65, .09, "f6c24f")
    for y in (-64, -49):
        m.box(-14, y, 19.04, 106, .55, .09, WHITE, .111)
    for x in range(-120, 121, 24):
        m.light(x, -87 if abs(x)<80 else -84, 19.5, 9, "9bdcff", True)
    if m.detail:
        for x in range(-108, 108, 4):
            m.box(x, -86.9 if -90<=x<=69 else -82, 13, 1.4, .45, 1, INK)
        for x in range(-70, 66, 13):
            m.box(x, -88, 15.5, 10, 5, 1.5, "657784")
            m.beam((x, -85, 11), (x, -90, 16), .53, STEEL)
        for x in range(87, 124, 3):
            m.box(x, -72, 19.06, 1.3, 5, .08, WHITE)
    island(m)
    # Gabled Space Shuttle Pavilion and smaller annex.
    for x, w, depth, height in [(-104, 70, 32, 17), (-47, 36, 18, 9)]:
        y = -68 if x < -70 else -76
        m.box(x, y, 19, w, depth, height, "d1d6d9", top=False)
        for sign in (-1, 1):
            a, b = x-w/2, x+w/2
            e, h = y+sign*depth/2, 19+height
            m.quad((a, e, h), (b, e, h), (b, y, h+4), (a, y, h+4), WHITE)
            end = x+sign*w/2
            m.tri((end, e, h), (end, y, h), (end, y, h+4), WHITE)
            if m.detail:
                for j in range(1, int(w/5)):
                    m.box(a+j*5, e, 19, .27, .4, height, PALE)
        m.box(b+.15, y, 19, .3, 10, 6, PANE)
        m.light(x, y-depth/2-3, 25, 24, "96beff")
    colors = ["bccad1", "6995ad", "e7e3d7", "859276", "d4d9db"]
    for i in range(10):
        aircraft(m, -59+i*13, -54 if i<4 else (-53 if i>7 else -51), -1.12, .88, colors[i%5])
    for i in range(5):
        aircraft(m, 48+15*i, -79, 1.23, 1, colors[-i])
    aircraft(m, 118, -60, .13, 1.62, "222d39")


def build(m):
    # The pack's south quay returns at x=82. Bring the bow just clear of it.
    carrier(m)
    def berth(p):
        return (p[0]-56, *p[1:])

    m.faces = [(berth(a), berth(b), berth(c), color) for a, b, c, color in m.faces]
    m.lights = [berth(light) for light in m.lights]

    # Pier promenade over the pack's existing shore. Keep BIN 1089010.
    m.box(16, -26, -.5, 282, 40, 1.5, "bdb8ae")
    aircraft(m, -91, -26, 0, 3.86, WHITE, True)
    for x in (-57, -18):
        m.box(x, -36, 1, 10, 10, 17, STEEL)
        m.box(x, -36, 18, 12, 12, 1, PALE)
        m.box(x, -45, 13, 7, 9, 4, PANE)
        m.box(x, -45, 17, 8, 9, .65, PALE)
        m.box(x, -30.9, 5, 6, .24, 11, PANE)
        m.light(x, -28, 7, 15, "ffd998")
    for x in range(-117, 145, 22):
        m.column(x, -10, 1, .2, 5, INK, 5)
        m.light(x, -10, 6, 14, "ffcb87", True)
    for x in (-114, -90, -68):
        m.light(x, -32, 7, 19, "b9dcff")
    # Entrance hall, projecting canopy and roof lantern.
    m.box(108, -27, 1, 44, 26, 9, PANE)
    m.box(108, -27, 10, 47, 29, 1, PALE)
    m.box(107, -27, 11, 35, 10, 2, "768893")
    if m.detail:
        for i in range(8):
            m.box(93+i*4, -27, 13, .28, 10, .32, PALE)
        for i in range(12):
            m.box(86+i*3.9, -13.8, 1, .5, .5, 9, PALE)
    m.box(137, -27, 6, 16, 17, .7, WHITE)
    for y in (-34, -20):
        m.column(143, y, 1, .32, 5, STEEL)
        m.light(134, y, 5, 16, "ffcf90")
    for i in range(11):
        x = 88+4*i
        if i%4 == 1:
            m.box(x, -40.1, 3, 3, .21, 4, lit("ffd797"))
        if m.detail:
            m.box(x-2, -40.2, 1, .4, .45, 9, PALE)
    # Growler, with twin bow hangars, sail and periscopes.
    for start, end, r, upper in [(3, 24, .24, 4.4), (24, 86, 4.4, 4.4),
                                  (86, 96, 4.4, 2.9), (96, 100, 2.9, .1)]:
        m.beam((start, 5, 0), (end, 5, 0), r, INK, 12, upper)
    m.box(53, 5, 3, 72, 4, 1.35, "485862")
    m.box(48, 5, 4.35, 11, 3, 6, INK)
    for y in (3, 7):
        m.beam((63, y, 4), (85, y, 4), 1.84, "485660", 8, 1.64)
        m.beam((85, y, 4), (88, y, 4), 1.64, INK, 8, .05)
    for x in (46, 48, 51):
        m.column(x, 5, 10.35, .15, 4+x%3, PALE, 5)
    for x in (34, 82):
        m.quad((x-1.5, -7, 1.1), (x+1.5, -7, 1.1),
               (x+1.5, 4, 4.45), (x-1.5, 4, 4.45), PALE)
        m.light(x, 1, 7, 12, "ffc888")
