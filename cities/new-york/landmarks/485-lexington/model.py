"""485 Lexington Avenue. A dark finned slab over three wrapped setbacks.

Local x runs away from Lexington Avenue and y runs from 46th to 47th Street.
"""
from math import cos, sin, tau
from art import glass, metal, warm, window

PLACE = dict(name="485 Lexington Avenue", at=[-73.97335, 40.7541],
             angle=-28.97, group="tower", detail=95,
             replace=[[-10, -8.1, 8, 8]],
             view=[-14, -8, 52, 17.75, 48, 41], anchor=[-16.5, -5, 117.7])

BODY = metal("3b3f45")
FIN = metal("5a5f67")
RIM = metal("a2a7a8")
GREY = metal("8b9192")
WHITE = "e3e2dc"
DECK = "b09a83"
DARK = "4b4b4c"
PANE = glass("7690a2")
SKY = [glass("a3b9c6"), glass("4f606c"), glass("8ea6b5")]
ROOMS = [warm("8a7355"), window("6d7470"), warm("76644f")]
# Centre and plan size of the four cooling units in the city equipment survey.
COOLING = [(-6.1, 7.8, 7.1, 5.5), (-17.8, 7.9, 7.1, 5.5),
           (-26.7, 7.9, 7.1, 5.5), (-29.4, -2.2, 3, 5.2)]
BASE, FLOOR, BAY = 6.4, 3.631, 60.6/42


def facade(m, a, b, low, top, face, side=0):
    """Side 0 centres the bays, 1 starts them at a and 2 ends them at b."""
    wall = m.wall(a, b)
    n = int(wall.length/BAY+.02)
    spare = wall.length-n*BAY
    lead = (spare/2, 0, spare)[side]
    m.quad(wall.pt(0, low), wall.pt(wall.length, low),
           wall.pt(wall.length, top), wall.pt(0, top), BODY)
    if n < 1:
        return
    start = max(low, BASE)
    for k in range(29):
        z = BASE+k*FLOOR+.95
        if z < low+.3 or z+1.98 > top-.4:
            continue
        wall.panel(lead+n*BAY/2, z, n*BAY-.1, 1.98, PANE, .04)
        # Offices are occupied in short runs, as they are after dark.
        j = 0
        while j < n:
            seed = ((k*733+j*191+face*379+k*j*17+41+j*j*7) ** 2) % 103
            run = min(n-j, 2+seed % 3)
            if seed < 17:
                step = 1 if m.detail else 2
                for i in range(j, j+run, step):
                    size = min(step, j+run-i)
                    wall.panel(lead+(i+size/2)*BAY, z+.05, size*BAY-.2, 1.88,
                               ROOMS[seed % 3], .08)
            elif m.detail and seed < 62:
                wall.panel(lead+(j+run/2)*BAY, z, run*BAY, 1.98,
                           SKY[seed % 3], .07)
            j += run
    for j in range(n+1):
        s = min(wall.length-.07, max(.07, lead+j*BAY))
        if m.detail:
            p, q = wall.xy(s-.07), wall.xy(s+.07)
            c, d = wall.xy(s-.07, .24), wall.xy(s+.07, .24)
            m.sides([p, c, d, q], start, [p, c, d, q], top, FIN)
        else:
            wall.panel(s, start, .14, top-start, FIN, .16)


def deck(m, x0, y0, x1, y1, z, paint=DECK):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), paint)


def coping(m, points, z):
    for a, b in zip(points, points[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z-.4, w.length+.1, .36, .5, RIM, -.08)


def storefront(m, a, b, bays, face, entry=None, dock=()):
    """White stone frame around dark shop windows."""
    wall = m.wall(a, b)
    step = wall.length/bays
    skip = (entry-.5, entry+.5) if entry is not None else None
    for j in range(bays+1):
        if skip and skip[0] < j-.5 < skip[1]:
            continue
        s = min(wall.length-.45, max(.45, j*step))
        wall.box(s, 0, .9, .3, 4.3, WHITE, .02)
    for j in range(bays):
        s = (j+.5)*step
        if j == entry:
            # Double height dark portal, with a warm lobby set behind it.
            for side in (-1, 1):
                wall.box(s+side*(step/2-.45), 0, .9, .75, BASE+.7, BODY, .2)
            wall.box(s, 5.9, step-1.8, .75, 1.2, BODY, .2)
            wall.panel(s, .1, step-1.8, 5.8, glass("272b30"), .05)
            wall.panel(s, .25, 3.6, 3.1, warm("a68662"), .09)
            if m.detail:
                for k in range(-2, 3):
                    wall.box(s+k*(step-2)/5, .1, .12, .2, 5.8, FIN, .12)
                wall.box(s, 3.45, step-1.8, .24, .18, FIN, .12)
                m.light(*wall.xy(s, 2.2), 3.6, 6, "ffd2a0", False)
            continue
        wall.box(s, 4.3, step, .3, BASE-4.3, WHITE, .02)
        shut = j in dock
        lit = not shut and (j*5+face*3) % 7 in (0, 3)
        wall.panel(s, .45, step-.95, 3.75,
                   GREY if shut else warm("97795a") if lit else glass("33424b"), .05)
        if m.detail:
            if shut:
                for k in range(1, 8):
                    wall.panel(s, .45+k*.45, step-1, .06, BODY, .08)
            else:
                for k in (-1, 0, 1):
                    wall.box(s+k*(step-.9)/4, .45, .08, .14, 3.75, FIN, .09)
                wall.panel(s, 3.45, step-.95, .1, FIN, .12)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .35, RIM, 14 if m.detail else 8, cap=DARK)
    if m.detail:
        for i in range(6):
            a = tau*i/6
            u, v = r*.85*cos(a), r*.85*sin(a)
            p, q = -.12*sin(a), .12*cos(a)
            m.quad((x+p, y+q, z+.4), (x-p, y-q, z+.4),
                   (x+u-p*2, y+v-q*2, z+.4), (x+u+p*2, y+v+q*2, z+.4), GREY)
        m.column(x, y, z+.35, .28, .14, RIM, 6)


def terrace(m, south):
    """Paved tenant terrace, with tables and low planters."""
    flip = 1 if south else -1
    edge = -30.05 if south else 20.2
    x1 = -9.8 if south else -13
    deck(m, x1-12, edge-1.95, x1, edge+1.95, 51.76, "c6c1b5")
    if m.detail:
        for i in range(4):
            m.box(x1-10.4+i*2.8, edge-1.45*flip, 51.76, 2, .6, .55, GREY,
                  top="5b704b", bottom=False)
            m.column(x1-9.6+i*2.5, edge+.45*flip, 52.45, .48, .07, DARK, 7)


def build(m):
    # Street walls. The low wing continues along 46th to the neighboring tower.
    facade(m, (-44.5, 25.2), (-44.5, -35.4), 0, 40.8, 0)
    facade(m, (-44.5, -35.4), (37.6, -35.4), 0, 18.7, 1, 1)
    facade(m, (-44.5, -35.4), (-6.6, -35.4), 18.7, 40.8, 1, 1)
    facade(m, (5.4, 25.2), (-44.5, 25.2), 0, 19, 2, 2)
    facade(m, (-9.2, 25.2), (-44.5, 25.2), 19, 40.8, 2, 2)
    storefront(m, (-44.5, 25.2), (-44.5, -35.4), 7, 0, entry=3)
    storefront(m, (-44.5, -35.4), (37.6, -35.4), 10, 1, dock=(7, 8))
    storefront(m, (5.4, 25.2), (-44.5, 25.2), 6, 2, dock=(0,))

    # The setbacks wrap three sides. Their short east returns face the wings.
    for args in [
        ((-6.6, -35.4), (-6.6, -27.8), 18.7, 40.8, 3),
        ((-9.2, 17.9), (-9.2, 25.2), 19, 40.8, 3),
        ((5.4, 17.9), (5.4, 25.2), 7.4, 19, 3),
        ((-42, 22.4), (-42, -32.3), 40.4, 52.1, 0),
        ((-42, -32.3), (-9.4, -32.3), 40.4, 52.1, 1, 1),
        ((-12.6, 22.4), (-42, 22.4), 40.4, 52.1, 2, 2),
        ((-9.4, -32.3), (-9.4, -22.1), 40.4, 52.1, 3),
        ((-12.6, 12.1), (-12.6, 22.4), 40.4, 52.1, 3),
        ((-37.3, 18), (-37.3, -27.8), 51.7, 64.6, 0),
        ((-37.3, -27.8), (-12.2, -27.8), 51.7, 64.6, 1, 1),
        ((-14.9, 18), (-37.3, 18), 51.7, 64.6, 2, 2),
        ((-12.2, -27.8), (-12.2, -22.1), 51.7, 64.6, 3),
        ((-14.9, 12.1), (-14.9, 18), 51.7, 64.6, 3),
        # The rear wing and its lower shoulders surround the light courts.
        ((-6.6, -27.8), (22.9, -27.8), 18.3, 48.5, 1),
        ((22.9, -27.8), (22.9, -22.1), 18.3, 48.5, 3),
        ((22.9, -22.1), (22.9, -4.9), 18.3, 64.8, 3),
        ((-.6, -22.1), (22.9, -22.1), 48.1, 64.8, 1),
        ((22.9, -4.9), (5.4, -4.9), 17.6, 64.8, 2),
        ((5.4, -4.9), (5.4, 12.1), 17.6, 64.8, 3),
        ((5.4, 12.1), (5.4, 17.9), 17.6, 49.1, 3),
        ((5.4, 17.9), (-9.2, 17.9), 18.6, 49.1, 2),
        ((5.4, 12.1), (-.6, 12.1), 48.7, 64.8, 2),
        ((-12.2, -22.1), (-.6, -22.1), 48.1, 64.6, 1),
        ((-.6, 12.1), (-14.9, 12.1), 48.7, 64.6, 2),
        # Main slab
        ((-32.4, 12.1), (-32.4, -22.1), 64.2, 116.1, 4),
        ((-32.4, -22.1), (-.6, -22.1), 64.2, 116.1, 5),
        ((-.6, -22.1), (-.6, 12.1), 64.2, 116.1, 6),
        ((-.6, 12.1), (-32.4, 12.1), 64.2, 116.1, 7),
    ]:
        facade(m, *args)

    for args in [(-6.6, -35.4, 37.6, -27.8, 18.3), (22.9, -27.8, 37.6, -4.9, 18.3),
                 (-9.2, 17.9, 5.4, 25.2, 18.6), (-44.5, -35.4, -9.2, 25.2, 40.4),
                 (-9.2, -35.4, -6.6, -27.8, 40.4), (-9.4, -27.8, 22.9, -22.1, 48.1),
                 (-12.6, 12.1, 5.4, 17.9, 48.7), (-42, -32.3, -12.6, 22.4, 51.7),
                 (-12.6, -32.3, -9.4, -22.1, 51.7), (-37.3, -27.8, -14.9, 18, 64.2),
                 (-14.9, -27.8, -12.2, -22.1, 64.2), (-.6, -22.1, 22.9, -4.9, 64.4),
                 (-.6, -4.9, 5.4, 12.1, 64.4), (-32.4, -22.1, -.6, 12.1, 111.7)]:
        deck(m, *args)

    # Pale metal edges make the stepped plan clear from above.
    coping(m, [(-6.6, -27.8), (-6.6, -35.4), (-44.5, -35.4), (-44.5, 25.2),
               (-9.2, 25.2), (-9.2, 17.9)][::-1], 40.8)
    coping(m, [(-12.6, 12.1), (-12.6, 22.4), (-42, 22.4), (-42, -32.3),
               (-9.4, -32.3), (-9.4, -22.1)], 52.1)
    coping(m, [(-14.9, 12.1), (-14.9, 18), (-37.3, 18), (-37.3, -27.8),
               (-12.2, -27.8), (-12.2, -22.1)], 64.6)
    coping(m, [(-.6, -22.1), (22.9, -22.1), (22.9, -4.9), (5.4, -4.9),
               (5.4, 12.1), (-.6, 12.1)], 64.8)
    coping(m, [(-6.6, -27.8), (22.9, -27.8), (22.9, -22.1)], 48.5)
    coping(m, [(5.4, 12.1), (5.4, 17.9), (-9.2, 17.9)], 49.1)
    coping(m, [(-6.6, -35.4), (37.6, -35.4)], 18.7)
    coping(m, [(5.4, 17.9), (5.4, 25.2), (-9.2, 25.2)], 19)
    terrace(m, True)
    terrace(m, False)

    # A tall parapet hides most of the plant from the street.
    for x, y, w, d in [(-32.2, -5, .4, 34.2), (-.8, -5, .4, 34.2),
                       (-16.5, -21.9, 31, .4), (-16.5, 11.9, 31, .4)]:
        m.box(x, y, 111.7, w, d, 4.45, BODY, top=RIM, bottom=False)
    for a, b in [((-32.4, 12.1), (-32.4, -22.1)), ((-32.4, -22.1), (-.6, -22.1)),
                 ((-.6, -22.1), (-.6, 12.1)), ((-.6, 12.1), (-32.4, 12.1))]:
        w = m.wall(a, b)
        w.panel(w.length/2, 113.5, w.length*.75, 1.1, "191b1f", .06)
    roof(m)


def roof(m):
    z = 111.7
    m.box(-13.6, -.6, z, 14.6, 9.6, 3, GREY, top=DARK, bottom=False)
    m.box(-10.9, -7.9, z, 4.2, 6.2, 5.5, GREY, top=DARK, bottom=False)
    m.box(-15.5, 2.1, z+3, 6.2, 3.8, 3, GREY, top=DARK, bottom=False)
    m.column(-18.8, -8.6, z, 2.6, 3.6, GREY, 18 if m.detail else 10, cap=False)
    m.column(-18.8, -8.6, z+3.6, 2.75, .8, RIM, 18 if m.detail else 10, upper=0)
    for x, y, w, d in COOLING:
        m.box(x, y, z+.8, w, d, 3.1, RIM, top=GREY)
        for u in ((-w/4, w/4) if w > 5 else (0,)):
            fan(m, x+u, y, z+3.9, 1.45 if w > 5 else 1.15)
        if m.detail:
            m.box(x, y-d/2-.02, z+1.4, w-.6, .06, 1.7, DARK)
    if m.detail:
        for x, y, w, h in [(-27.8, -4.3, 1.4, 1.1), (-27.5, -7.5, 1.4, 1.1),
                           (-25.8, -11.2, 4.2, 1), (-10.5, -16.4, 4.2, 1),
                           (-5, -10.5, 1.4, 1.1), (-5, -13.2, 1.4, 1.1)]:
            m.box(x, y, z, w, 1, h, GREY, top=RIM, bottom=False)
        for dy in (0, .9, 1.8):
            m.beam((-27, 1.2+dy, z+1.5), (-21.2, 1.2+dy, z+1.5), .16, RIM, 5)

    # The separate rear cooling well, and the low rooflight in the south court.
    for x, y, w, d in [(9.9, -9.25, .4, 7.7), (16.1, -9.25, .4, 7.7),
                       (13, -12.9, 5.8, .4), (13, -5.6, 5.8, .4)]:
        m.box(x, y, 64.4, w, d, 6.3, GREY, top=RIM, bottom=False)
    fan(m, 13, -8.4, 67.4, 2)
    m.column(13, -8.4, 64.4, 2, 3, GREY, 12, cap=False)
    m.box(26.9, -13.3, 18.3, 8.1, 14.6, 2.8, GREY, top=glass("66767d"), bottom=False)
