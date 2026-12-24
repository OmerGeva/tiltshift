"""One Summer Street. A brick store of 1949 beside its low Washington Street wing.

Local X runs along Summer Street toward Chauncy and Y points at Summer Street.
Roof tiers, setbacks and the older rooftop boxes follow the city survey.
"""
from math import cos, sin, tau
from art import (ashlar, brick, glass, warm, lit, metal, standing_seam, circle, along,
                 edges, scale)
from details import roundel

SITE = [(-73.4, -42.1), (-49.1, -39.7), (-10.1, -37.6), (55.8, -34.6), (54.2, -20.3),
        (53, 28), (52.2, 38.5), (45, 45), (-44.7, 45.2), (-83.4, 43), (-83, 30)]
PLACE = dict(name="One Summer Street", at=[-71.0601377, 42.3545943], angle=-45.3,
             group="attraction", view=[14, 10, 15, 18.2, 50, -64], detail=95,
             anchor=[10, 5, 49], replace=[SITE])

BRICK = brick("b4745f")
BRICK2 = brick("a96a56")
STONE = "eadfc8"
ROOF = "74797b"
DARK = "4a4b4b"
ORANGE = ashlar("c08466")
PLATE = ashlar("8b837b")
STEEL = metal("d9dcda")
UNIT = metal("a6adaf")
WHITE = "bcc2c2"
LOUVRE = standing_seam("9aa3a8")
GLASS = glass("3d5665")
ROOM = warm("61747a")
SHOP = warm("6f6b5e")
SOFFIT = lit("ffd9a0")

# The survey's concave corner, from Chauncy Street round to Summer Street.
CORNER = [(48.8, 28.8), (48.5, 31.9), (47, 31.9), (44.7, 32.6), (43.2, 33.4),
          (41.4, 34.8), (40.2, 36.4), (39.2, 38.6), (38.5, 40.7)]
PODIUM = [(-13.3, -37.9), (55.4, -34.8), (53.9, -20.5), *CORNER, (-44.6, 42.1),
          (-45.4, 14), (-13, 13.5)]
SLAB = [(-13.2, -36), (49.3, -33.7), (43.7, 28.3), (43.2, 32.2), (41.8, 32.4),
        (40.8, 32.9), (40.2, 34), (39.4, 35.2), (-44.8, 35.3), (-45.4, 14), (-12.9, 13.5)]
DRUM = [(39.2, -16.3), (40.2, -15.5), (43.3, -7.5), (43.9, -4.2), (44.2, 11.1), (43.5, 12.8),
        (42.6, 14), (41.1, 15.2), (37.8, 15.9), (35.9, 15.2), (34, 13.6), (32.8, 11.3),
        (32.6, -10.1), (36, -16), (36.8, -16.5), (38.2, -16.7)]
# Centres of the four attic blocks, each above a tall framed window.
BAYS = (-39.2, -16.7, 5.8, 28.5)

# Rooftop boxes from the survey, as x, y, width, depth and top.
HIGH = [(29.4,-11.2,3.5,10.6,47.5),(29.7,1.1,3.6,10.6,47.8),(37.7,-5,3.9,8,48.6),
    (13.8,-25.3,6,2.9,46.7),(22.6,-17.5,7.1,2.1,46.7),(-8.8,-17.5,6,2,46.5),
    (-6.9,1.1,7,3,47.3),(-8.3,-4.6,4.1,2.5,47.5),(-1.4,4.3,2.4,3.6,47),(3.3,7.9,1.9,4,46.8),
    (-2.2,9.9,1.7,6.7,45.7),(12.3,-13.9,2.5,2.4,47.2),(12.4,-8.4,2.4,2.4,47.2),
    (3.2,-23.4,2.3,6.2,46),(-.7,-23.3,2.2,6.2,46),(8.3,-21.2,4.4,1.3,44.7)]
FANNED = [(8,-13.8,4.6,2.6,47.2),(8.2,-8.4,4.5,2.6,47.2),(19.8,-24.5,4.3,2.4,44.9),
    (19.9,-21.6,4.4,2.4,44.9),(19.3,-13.2,2.6,4.3,45.6),(22.4,-13.3,2.5,4.3,45.6),
    (19.3,-6.2,4.3,2.2,45.6),(19.3,-3,4.5,2.2,45.6),(20,.7,4.2,2.3,45.6),(20.3,3.6,4.5,2.4,45),
    (10.5,-3.1,3.1,2.1,45.4),(10.4,.3,2.9,2.1,45.4),(14.6,4.5,2.9,2.2,46.4),
    (8.1,5,2.9,2.5,46.5),*[(x,10.2,2.4,4.5,44.5) for x in (8.5,11.5,14.6,17.8,21,24.1)],
    *[(x,-12.3,1.2,2.7,44.5) for x in (-10.3,-8,-5.8,-3.7,-1.6)],
    *[(x,-9,1.2,3.1,44.5) for x in (-10.2,-8.1,-5.8,-3.7,-1.5)],
    *[(x,11.6,1.3,3.6,45) for x in (-11.8,-10.1,-8.4,-6.9,-5.2)]]
MIDDLE = [(x,18.6,2.4,4.7,42.4) for x in (-40.5,-36.5,-32.6,-28.6,-24.6,-20.6)]+[
    (x,26.3,2.4,4.6,42.4) for x in (-40.1,-35.6,-32,-21.6,-16.9)]
LOW = [(x,y,2.6,4.7,28) for x,y in ((-62.8,-35.7),(-58.3,-36.1),(-53.8,-36.1),(-64.8,-29.7),
    (-60.4,-29.6),(-55.8,-29.9),(-51.5,-29.9))]+[(x,-21.4,1.4,4.1,26.6) for x in
    (-65.6,-63.7,-62.1,-60.5,-58.4)]+[(x,-36.6,1.3,3.3,26.9) for x in
    (-48.6,-46.5,-44.5,-42.5,-40.5)]+[(x,-12.1,1.3,3.4,26.6) for x in (-65.8,-64,-62.2)]+[
    (-54.4,-10,2.5,4.9,27.9),(-50.3,-10.8,2.8,9.1,27.7),(-15,-21.9,3.8,10.2,27.6),
    (-22,-28.3,5.4,3.7,26.5)]
FRONT = [(x,19.5,2.4,4.9,18.4) for x in (-73.8,-70,-66.2,-62.8,-59,-55.2,-51.5)]+[
    (-71.9,25.9,12,3.4,20.1),(-56.1,25.5,12.3,3.7,19.7),(-56,31.5,12.3,3.4,19.7),
    (-75.2,31.2,2.4,3.5,19.3),(-63.7,31,2.4,3.5,19.3)]


def lights_on(i, j=0, share=3):
    return (i*7+j*5+i*i*3) % 11 < share


def big_window(m, w, s, i):
    """The two-storey window in a pale classical frame."""
    out = .75
    w.box(s, 12.9, 6.2, out, 8.4, STONE, out/2)
    for j in range(2):
        z, h = ((13.7, 3.6), (18.3, 2.35))[j]
        for k in range(3):
            w.panel(s+(k-1)*1.25, z, 1.16, h, ROOM if lights_on(i+k, j) else GLASS, out+.04)
    if not m.detail:
        return
    for side in (-1, 1):
        w.box(s+side*2.52, 13.3, .62, .24, 7.6, "f4ebd8", out+.1)
        w.box(s+side*2.52, 20.65, .86, .34, .3, STONE, out+.14)
    w.box(s, 21, 6.4, 1.05, .5, STONE, out/2+.12)
    w.box(s, 21.5, 6.9, 1.35, .24, "f4ebd8", out/2+.16)
    w.box(s, 12.72, 6.5, 1.05, .26, "f4ebd8", out/2+.12)
    w.panel(s, 17.45, 3.6, .7, DARK, out+.05)
    for z in (14.9, 16.1, 19.5):
        w.box(s, z, 3.7, .08, .08, STONE, out+.09)


def oval(m, w, s, z, h=1.25, r=.92):
    n = 14 if m.detail else 8
    centre = w.pt(s, z, .09)
    rim = [w.pt(s+r*cos(tau*i/n), z+h*sin(tau*i/n), .09) for i in range(n)]
    for a, b in edges(rim):
        m.tri(centre, a, b, STONE)


def pier(m, w, s, i):
    """Between the tall windows: an oval, a sash window and a small vent."""
    oval(m, w, s, 20.6)
    w.panel(s, 14.1, 1.95, 4, STONE, .06)
    w.panel(s, 14.35, 1.5, 3.5, ROOM if lights_on(i, 2) else GLASS, .1)
    if m.detail:
        w.box(s, 13.95, 2.2, .3, .2, "f4ebd8", .12)
        w.box(s, 16.05, 1.55, .08, .1, STONE, .13)
        w.box(s, 14.35, .08, .07, 3.5, STONE, .13)
        w.panel(s, 10.6, 1.5, 1.1, STONE, .06)
        w.panel(s, 10.75, 1.2, .8, DARK, .1)


def street_front(m, w, count, start, end, seed=0):
    """Show windows in separate bays under the canopy."""
    pitch = (end-start)/count
    for i in range(count):
        s = start+pitch*(i+.5)
        on = lights_on(i+seed, 1, 5)
        w.panel(s, .75, pitch*.86, 4.3, SHOP if on else GLASS, .08)
        if m.detail:
            w.box(s-pitch/2, 0, pitch*.14, .3, 6.9, "57504a", .1)
            w.panel(s, 5.35, pitch*.86, 1.1, "6d6257", .08)
            w.box(s, .1, pitch*.86, .22, .6, "57504a", .08)


def corner_drum(m):
    x, y, r, n = 42.8, 35.2, 2.55, 20
    m.column(x, y, 9.1, 1.9, .8, STONE, n, r+.12, cap=False)
    m.column(x, y, 9.9, r+.12, .7, STONE, n)
    ring = circle(x, y, r, n)
    for j, (z, h) in enumerate(((10.6, 2.8), (14.2, 3.5), (18.5, 2.4))):
        for i, (a, b) in enumerate(edges(ring)):
            tint = ROOM if lights_on(i//2, j, 5) else GLASS
            m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
            if m.detail:
                m.beam((*a, z), (*a, z+h), .06, STONE, 4)
        if m.detail:
            for k in range(1, 4):
                m.edge(ring, z+h*k/4, .035, STONE, 4)
        m.column(x, y, z+h, r+.12, .8, STONE, n)
    m.column(x, y, 21.7, r+.42, .32, "f4ebd8", n)


def canopy(m):
    outer = [(52.4, 28.2), (50.8, 37.1), (49.3, 39.8), (46.7, 42.1), (44, 43), (41.2, 43.3),
             (-44.5, 44.5)]
    # A shallow estimated ledge carries the line along Chauncy Street.
    m.prism([(55.2, -20.3), *outer, (-44.6, 42.1), *CORNER[::-1], (53.9, -20.5)],
            7.35, 8.2, STONE, cap=ROOF, bottom=True)
    if m.detail:
        path = outer
        for a, b in zip(path, path[1:]):
            m.wall(a, b).box(m.wall(a, b).length/2, 7.55, m.wall(a, b).length, .08, .22,
                             metal("7f7f7b"), .05)
        for i in range(19):
            x = -42+i*4.45
            m.box(x, 42.9-.012*x, 7.27, 1.1, .3, .07, SOFFIT)
            if i % 3 == 0:
                m.light(x, 43.4, 6.8, 6.5, "ffcf8d")
        for x, y in ((45, 38.6), (47.6, 36), (50, 32)):
            m.box(x, y, 7.27, .7, .7, .07, SOFFIT)
        m.light(46.5, 38, 6.8, 9, "ffd59b")


def store(m):
    m.prism(PODIUM, -.8, 23.8, BRICK, cap=ROOF)
    # The upper wall on Chauncy Street stands another storey higher.
    m.prism([(48.1, -21.1), (53.9, -20.5), (48.8, 28.8), (43.1, 28.2)], 23.8, 30.2, BRICK, cap=ROOF)
    m.prism([(47.9, -19.5), (52.7, -19), (47.8, 27.1), (43.2, 26.6)], 30.2, 31.5, ROOF)
    summer = m.wall(CORNER[-1], (-44.6, 42.1))
    chauncy = m.wall((53.9, -20.5), CORNER[0])
    south = m.wall((-13.3, -37.9), (55.4, -34.8))
    for w in m.walls(PODIUM[1:-2]):
        top = 30.2 if abs(w.length-chauncy.length) < .1 else 23.8
        w.box(w.length/2, top, w.length+.1, .5, .42, STONE, -.08)
    for i, x in enumerate(BAYS):
        big_window(m, summer, 38.5-x, i*3)
        # Attic blocks step back above the parapet.
        m.box(x, 38, 23.8, 11.9, 4.9, 3, BRICK2, top=ROOF)
        front = m.wall((x+5.95, 40.45), (x-5.95, 40.45))
        front.box(5.95, 26.6, 12, .4, .3, STONE)
        if m.detail:
            front.panel(5.95, 24.8, 2.7, 1.05, DARK)
    for i, x in enumerate((-31.8, -24.2, -9.2, -1.7, 13.3, 21, 35)):
        pier(m, summer, 38.5-x, i)
    for i, s in enumerate((7.5, 26.5, 44)):
        big_window(m, chauncy, s, i*4+1)
    for i, s in enumerate((13.8, 20.2, 32.4, 38.2)):
        pier(m, chauncy, s, i+3)
    for w in (summer, chauncy):
        # The belt course passes behind the tall window frames.
        w.box(w.length/2, 12.35, w.length, .22, .35, STONE, .05)
    if m.detail:
        for i in range(9):
            chauncy.panel(4.5+i*5.1, 26, 1.7, 2, STONE, .06)
            chauncy.panel(4.5+i*5.1, 26.15, 1.35, 1.7, ROOM if lights_on(i, 4, 2) else GLASS, .1)
        for i in range(5):
            south.panel(8+i*13, .2, 5.5, 4.2, "6f7472")
            south.panel(8+i*13, 5.4, 5.5, .5, STONE)
    street_front(m, summer, 18 if m.detail else 9, 1, summer.length-1)
    street_front(m, chauncy, 10 if m.detail else 5, 1, chauncy.length-1, 4)
    # Doors fill the concave corner beneath the drum.
    for i, (a, b) in enumerate(zip(CORNER, CORNER[1:])):
        w = m.wall(a, b)
        if i == 0:
            w.box(w.length/2, 12.35, w.length, .22, .35, STONE, .05)
        w.panel(w.length/2, -.4, w.length, 7.8, "57504a", .05)
        w.panel(w.length/2, .3, w.length*.86, 5.4, SHOP if i % 2 else GLASS, .1)
    canopy(m)
    corner_drum(m)


def slab(m):
    m.prism(SLAB, 23.8, 38.3, BRICK, cap=ROOF)
    north = m.wall((39.4, 35.2), (-44.8, 35.3))
    east = m.wall((49.3, -33.7), (43.7, 28.3))
    south = m.wall((-13.2, -36), (49.3, -33.7))
    west = m.wall((-12.9, 13.5), (-13.2, -36))
    # Broad brick panels alternate with recesses, as in the survey outline.
    for x in (-31.9, -16.9, -1.7, 13.3, 28.4):
        north.box(39.4-x, 23.8, 7.5, .6, 11.2, BRICK2, .3, top=STONE)
    for i in range(4):
        east.box(8.2+i*15.2, 23.8, 7.5, .5, 11.2, BRICK2, .25, top=STONE)
        south.box(8+i*15.4, 23.8, 7.5, .4, 11.2, BRICK2, .2, top=STONE)
    for k, w in enumerate((north, east, south, west)):
        w.box(w.length/2, 34.95, w.length, .3, .32, STONE, .06)
        w.box(w.length/2, 38.1, w.length+.2, .5, .55, STONE, -.05)
        n = round(w.length/3.75)
        if m.detail:
            for i in range(n):
                s = w.length*(i+.5)/n
                w.panel(s, 35.55, 2.5, 2.05, ROOM if lights_on(i, k, 2) else DARK, .05)
                if k < 2:
                    w.box(s, 35.55, .12, .1, 2.05, STONE, .08)
        else:
            w.panel(w.length/2, 35.55, w.length-1.5, 2.05, DARK, .05)
            for i in range(n):
                if lights_on(i, k, 2):
                    w.panel(w.length*(i+.5)/n, 35.55, 2.5, 2.05, ROOM, .1)


def unit(m, x, y, w, d, base, top, fans=False, tint=UNIT):
    m.box(x, y, base, w, d, top-base, tint, bottom=False)
    if fans and m.detail:
        n = max(1, round(max(w, d)/1.7))
        for i in range(n):
            t = (i+.5)/n-.5
            u, v = (t*w, 0) if w > d else (0, t*d)
            m.cap(circle(x+u, y+v, min(w, d)*.32, 8), top+.05, DARK)


def upper_roof(m):
    m.prism([(32.8, 12.6), (-12.7, 13.4), (-13.1, -30.4), (18, -28.4), (23.8, -26.9),
             (24, -18.1), (32.6, -18.2)], 38.3, 42.5, LOUVRE, cap=ROOF)
    m.prism([(-5.6, 13.5), (-5.2, 28.5), (-45, 29.8), (-45.3, 14.1)], 38.3, 40.1, STONE, cap=ROOF)
    m.prism(DRUM, 38.3, 45.7, LOUVRE, cap=ROOF)
    for box in HIGH:
        unit(m, *box[:4], 45.7 if box[0] == 37.7 else 42.5, box[4], tint=WHITE)
    for box in FANNED:
        unit(m, *box[:4], 42.5, box[4], True)
    for i, box in enumerate(MIDDLE):
        unit(m, *box[:4], 40.1, box[4], True, WHITE if i % 3 else UNIT)
    # The pale enclosures added since the survey, arranged by eye.
    for i in range(5):
        for j in range(2):
            if (i, j) == (4, 0):
                continue
            x, y = .5+i*8.2, 18.3+j*7.6
            m.box(x, y, 38.3, 7.4, 6.5, 3.1, WHITE, bottom=False)
            if m.detail:
                for k in (-1, 1):
                    m.box(x+k*1.8, y, 41.4, .12, 6.2, .1, "b9bebc", bottom=False)
    unit(m, -28, 32.4, 27, 1.9, 38.3, 40.6, True)
    if m.detail:
        m.rail([(x, y, 46.15) for x, y in scale(DRUM, .93, 2.7, -.05)], .24, STEEL, 5, True)
        m.rail([(-12, -29, 43), (-12, 12.4, 43), (31.8, 11.7, 43), (31.8, -9, 43)], .22, STEEL, 5)
        for a, b in edges([(-44, 30.6), (-44, 34.5), (38.6, 34.4), (38.6, 32)][:3]):
            m.beam((*a, 39.3), (*b, 39.3), .05, STEEL, 4)


def frame(m):
    """The raised steel grid over the low roof. Its size is an estimate."""
    z = 28.7
    xs = [-43, -36, -29, -22, -16]
    ys = [-15, -8.5, -2, 4.5, 11]
    for x in xs:
        m.box(x, -2, z, .36, 26.4, .5, STEEL)
    for y in ys:
        m.box(-29.5, y, z+.04, 27.4, .32, .42, STEEL)
    for x in xs[::2]:
        for y in ys[::2]:
            m.box(x, y, 23.8, .34, .34, 5, STEEL, bottom=False)
    if m.detail:
        for i, (x, x2) in enumerate(zip(xs, xs[1:])):
            for j, (y, y2) in enumerate(zip(ys, ys[1:])):
                a, b = ((x, y), (x2, y2)) if (i+j) % 2 else ((x2, y), (x, y2))
                m.beam((*a, z+.3), (*b, z+.3), .11, STEEL, 4)
        for x in (-40, -33, -26):
            unit(m, x, -7, 2.4, 5, 23.8, 26.6, True)


def plate(m, a, b, low, za, zb, tint, thick=.45):
    """A flat facade screen with a sloping top edge."""
    w = m.wall(a, b)
    n = w.length
    f = [w.pt(0, low), w.pt(n, low), w.pt(n, zb), w.pt(0, za)]
    r = [w.pt(0, low, -thick), w.pt(n, low, -thick), w.pt(n, zb, -thick), w.pt(0, za, -thick)]
    m.quad(*f, tint)
    m.quad(*r[::-1], tint)
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        m.quad(f[j], f[i], r[i], r[j], tint)


def washington(m):
    """The later low wing: warm stone screens, glass slots and a tall corner sail."""
    m.prism([(-72.6, -41.9), (-49.1, -39.4), (-13.3, -37.9), (-12.9, 13.5), (-45.4, 14),
             (-79.9, 15.3)], -.8, 20.1, BRICK2, cap=ROOF)
    m.prism([(-70.4, -41.5), (-49.1, -39.1), (-13.3, -37.6), (-12.9, 13.5), (-45.4, 14),
             (-77.4, 15.1)], 20.1, 23.8, BRICK2, cap=ROOF)
    # The block toward Summer Street has a chamfered, glazed ground floor.
    m.prism([(-79.9, 15.3), (-45.4, 14), (-44.6, 41.6), (-69, 40.6), (-80.8, 29.5)],
            -.8, 7, "5b5550", cap=False)
    m.prism([(-79.9, 15.3), (-45.4, 14), (-44.6, 41.6), (-69, 40.9), (-82.2, 40.5), (-81.6, 30)],
            7, 15.9, "77706a", cap=ROOF, bottom=True)
    street = m.wall((-82.1, 30), (-72.6, -41.9))
    summer = m.wall((-44.6, 41.8), (-69, 41))
    n = street.length
    # Washington Street: four panels parted by narrow dark glass slots.
    street.panel(n/2, 6.6, n-1, 13.2, GLASS, .05)
    for i in range(4):
        s = 9.5+i*17.6
        street.box(s, 6.6, 15.6, .9, 13.5, ORANGE, .4)
        if m.detail:
            for k in (-3.9, 3.9):
                street.box(s+k, 12, .22, .35, 4.2, STEEL, 1)
                m.light(*street.xy(s+k, 1.5), 12, 4, "ffd9a6")
    for i in range(2):
        s = 6.6+i*12.6
        summer.box(s, 6.6, 11.3, .9, 12.3, ORANGE, .4)
        if m.detail:
            summer.box(s, 11.5, .22, .35, 4.2, STEEL, 1)
            m.light(*summer.xy(s, 1.5), 11.5, 4, "ffd9a6")
    summer.panel(summer.length/2, 6.6, summer.length, 12, GLASS, .05)
    street_front(m, street, 16 if m.detail else 8, 3, n-2, 2)
    street_front(m, summer, 6 if m.detail else 3, .5, summer.length-.5, 5)
    entry = m.wall((-69, 40.6), (-80.8, 29.5))
    for i in range(6):
        entry.panel(entry.length*(i+.5)/6, .3, 2.3, 5.4, SHOP if i in (1, 2, 4) else GLASS, .06)
    m.prism([(-82.9, 28.5), (-80.6, 28.5), (-67.5, 40.2), (-67.6, 42.2), (-83, 41.2)],
            6.4, 7.1, "a9a39b", bottom=True)
    # The two metal planes meet at a raised prow above the entrance.
    plate(m, (-69.6, 41.7), (-82.7, 40.9), 7.1, 19.4, 23.6, PLATE)
    plate(m, (-82.7, 40.9), (-82.1, 31.2), 7.1, 23.6, 20.4, PLATE)
    m.column(-81.5, 39.5, 0, .42, 6.4, "a9a39b", 12)
    if m.detail:
        for x, y in ((-79, 38), (-75, 39.2), (-80.8, 33.8)):
            m.box(x, y, 6.32, .7, .7, .08, SOFFIT)
        m.light(-78, 37, 6, 9, "ffd59b")
    for box in FRONT:
        unit(m, *box[:4], 15.9, box[4], box[3] > 4, WHITE if box[2] > 10 else UNIT)
    # Louvred screens keep the wing's plant out of view from the street.
    for a, b in (((-77.4, 15.1), (-72.6, -27.4)), ((-45.4, 14.3), (-77.4, 15.1))):
        w = m.wall(a, b)
        w.box(w.length/2, 23.8, w.length, .4, 3.6, LOUVRE, -.3)
    m.box(-69, -.6, 23.8, 11.8, 14, 3.5, DARK, .02, bottom=False)
    m.box(-52, 1.4, 23.8, 13, 12, 6.7, BRICK2, .02, top=ROOF, bottom=False)
    m.box(-56.6, 1.4, 30.5, 4.6, 12, 2.4, UNIT, .02, bottom=False)
    for box in LOW:
        unit(m, *box[:4], 23.8, box[4], True)
    frame(m)


def build(m):
    store(m)
    slab(m)
    upper_roof(m)
    washington(m)
