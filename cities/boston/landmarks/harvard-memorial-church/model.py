"""The Memorial Church in Harvard Yard, Cambridge. X runs along the nave
towards the east end and Y towards Canaday Hall. The roof planes, tower
stages and terrace levels follow USGS laser returns. Bays and trim are drawn
by eye from public photographs.
"""
from math import pi, cos, sin
from art import rectangle, circle, brick, ashlar, shingle, metal, glass, warm, lit
from details import lamp

PLACE = dict(name="Memorial Church", at=[-71.11607228, 42.37490454], angle=-12.48,
             group="civic", order=60, view=[1, -8, 27, 18.65, 63, 32], detail=88,
             anchor=[1.8, -13.05, 71],
             replace=[[2, .5, 34, 14]],
             clear=[[3.4, .6, 64.6, 24], [1.8, -21, 29, 25]])

BRICK = brick("95604f")
SHADE = brick("7d4c40")
STONE = "c5baa8"           # the painted entablature and Doric columns
LIGHT = "d5cab8"
TYMPANUM = "b5ab99"
GRANITE = ashlar("b3b0a8")
TREAD = "c4c0b6"
SLATE = shingle("8d979a")
WHITE = "fffaf0"
TRIM = "f5efe2"
EAVE = "d8d2c5"
SASH = "f3ecdd"
DARK = glass("3d4a55")
ROOM = warm("6d5c49")
DOOR = "4f8189"
GOLD = metal("e9b84f")

TX, TY = 1.8, -13.05       # centre of the tower
FLOOR = 1.5                # south porch
WEST = .95                 # west porch


def window(w, s, z, width, h, on=False, trim=LIGHT, bars=(3, 5)):
    """Round-headed sash. The surround, pane and glazing bars are separate."""
    pane = ROOM if on else DARK
    n = 10 if w.model.detail else 4
    w.arch(s, z-.12, width+.44, h+.34, trim, .05, n)
    w.arch(s, z+.06, width, h-.06, pane, .1, n)
    if not w.model.detail:
        return
    w.box(s, z-.2, width+.62, .26, .2, trim, .1)
    cols, rows = bars
    for i in range(1, cols+1):
        x = (i/(cols+1)-.5)*width
        top = h-width/2+(max(0, (width/2)**2-x*x))**.5
        w.panel(s+x, z+.06, .065, top-.1, SASH, .14)
    for j in range(1, rows+1):
        w.panel(s, z+(h-width/2)*j/rows, width, .065, SASH, .145)


def square(w, s, z, width, h, on=False):
    w.panel(s, z-.12, width+.34, h+.26, LIGHT, .05)
    w.panel(s, z, width, h, ROOM if on else DARK, .1)
    if w.model.detail:
        w.panel(s, z, .06, h, SASH, .14)
        for j in (1, 2, 3):
            w.panel(s, z+h*j/4, width, .06, SASH, .145)


def door(w, s, z, width, h, trim=LIGHT):
    """Panelled leaves under a fanlight with a raised keystone."""
    n = 12 if w.model.detail else 5
    w.arch(s, z, width+1.05, h+.55, trim, .08, n)
    w.arch(s, z, width, h, ROOM, .14, n)
    leaf = h-width/2-.1
    w.panel(s, z, width, leaf, DOOR, .19)
    if w.model.detail:
        w.box(s, z+h-.06, .34, .3, .72, trim, .16)
        w.panel(s, z+leaf, width, .14, SASH, .22)
        w.panel(s, z, .05, leaf, "31555c", .22)
        for i in (-1, 1):
            for j in range(3):
                w.panel(s+i*width/4, z+.2+j*leaf*.32, width*.33, leaf*.25, "3f6d75", .215)
        for i in range(1, 6):
            a = pi*i/6
            w.model.beam(w.pt(s, z+h-width/2, .2),
                         w.pt(s+width*.48*cos(a), z+h-width/2+width*.48*sin(a), .2), .03, SASH, 4)


def column(m, x, y, z, top, r=.68):
    """Unfluted Doric shaft with a moulded base, echinus and square abacus."""
    n = 14 if m.detail else 7
    h = top-z
    if m.detail:
        m.box(x, y, z, 2.45*r, 2.45*r, .2, LIGHT)
        m.column(x, y, z+.2, r*1.17, .2, LIGHT, n, r*1.05)
        m.column(x, y, top-.68, r*.93, .12, LIGHT, n)
        m.column(x, y, top-.5, r*.86, .27, LIGHT, n, r*1.18)
    m.column(x, y, z, r, h-.2, STONE, n, r*.85)
    m.box(x, y, top-.23, 2.5*r, 2.5*r, .23, LIGHT)


def entablature(m, ring, z, h, out=.12, sides=(0, 1, 2, 3), glyphs=True):
    """Architrave, triglyph frieze and cornice blocks along the given sides."""
    for i, w in enumerate(m.walls(ring)):
        if i not in sides:
            continue
        w.box(w.length/2, z, w.length+out*2, .3, h, STONE, out-.15)
        if not m.detail:
            continue
        w.box(w.length/2, z+h*.42, w.length+out*2, .1, .1, LIGHT, out+.04)
        n = max(1, round(w.length/1.55))
        if glyphs:
            for j in range(n):
                s = w.length*(j+.5)/n
                for k in (-.19, 0, .19):
                    w.panel(s+k, z+h*.5, .12, h*.42, LIGHT, out+.05)
        for j in range(n*2):
            w.box(w.length*(j+.5)/(n*2), z+h-.12, .42, .42, .13, LIGHT, out+.2)


def gable(m, x0, x1, y0, y1, eave, ridge, ends=(True, True), lip=.28):
    """Low slate roof along X. Its open ends are finished as pediments."""
    c = (y0+y1)/2
    a, b, d, e = (x0, y0, eave), (x1, y0, eave), (x1, y1, eave), (x0, y1, eave)
    p, q = (x0, c, ridge), (x1, c, ridge)
    m.quad(a, b, q, p, SLATE)
    m.quad(d, e, p, q, SLATE)
    m.box((x0+x1)/2, c, eave-lip, x1-x0, y1-y0, lip-.02, EAVE)
    for k, x, s in ((0, x0, 1), (1, x1, -1)):
        if not ends[k]:
            continue
        inner = x+s*.55
        t = [(inner, y0+.7, eave), (inner, y1-.7, eave), (inner, c, ridge-.35)]
        m.tri(*(t[::-1] if s > 0 else t), TYMPANUM)
        for y in (y0, y1):
            u, v = (x, y, eave), (x, c, ridge)
            low, high = (x, y, eave-.02), (x, c, ridge-.45)
            face = (u, v, high, low) if (y == y0) == (s < 0) else (low, high, v, u)
            m.quad(*face, LIGHT)
            m.quad((x, y, eave-.02), (x, c, ridge-.45), (inner, c, ridge-.45), (inner, y, eave-.02), STONE)
            m.quad((inner, y, eave-.02), (inner, c, ridge-.45), (x, c, ridge-.45), (x, y, eave-.02), STONE)


def nave(m):
    body = [(-20.8, -10.8), (24.6, -10.8), (24.6, 12), (-20.8, 12)]
    m.prism(body, -1.8, 10.7, BRICK, cap=False)
    m.box(1.9, .6, -1.8, 45.7, 23.1, 3.0, GRANITE)
    entablature(m, body, 10.55, 1.4, glyphs=False)
    gable(m, -21.4, 25.2, -11.4, 12.6, 12.2, 18.7)
    walls = m.walls(body)
    south, north = walls[0], walls[2]
    lights = {(0, 1), (0, 4), (2, 2), (2, 6)}
    for i, x in enumerate((-18.35, -13.75, -9.15, 12.75, 17.25, 21.75)):
        window(south, x+20.8, 2.75, 2.1, 4.75, (0, i) in lights)
    for i in range(8):
        window(north, north.length*(i+.5)/8, 2.75, 2.1, 4.75, (2, i) in lights)
    if m.detail:
        for w in (south, north):
            w.box(w.length/2, 9.7, w.length, .1, .16, SHADE, .05)
    # The louvred roof hatch on the north slope
    m.box(-11.9, 9, 13.4, 1.9, 1.9, 1.75, "a9b0ae", top="c6cbc8")


def west(m):
    c = .65
    for y in (-5.35, 6.65):
        m.box(-23.6, y, -1.8, 5.8, 2.9, 12.2, BRICK, top=False, bottom=False)
    m.box(-22.1, c, -1.8, 2.8, 9.2, 12.2, BRICK, top=False, bottom=False)
    m.box(-25.4, c, -1.8, 9.2, 15.9, 1.8+WEST, GRANITE, top=TREAD)
    for i in range(3):
        m.box(-30.2-.33*i, c, -1.8, .4, 15.9, 2.52-i*.23, GRANITE, top=TREAD)
    front = [(-28.45, -6.65), (-20.9, -6.65), (-20.9, 7.95), (-28.45, 7.95)]
    entablature(m, front, 10.2, 1.75, sides=(0, 2, 3))
    m.box(-24.7, c, 10.2, 7.3, 14.4, .15, EAVE)
    gable(m, -28.9, -21.2, -7.4, 8.7, 12.25, 16.7, (True, False))
    for y in (-6.7, -2.25, 2.25, 6.7):
        column(m, -27.75, c+y*.97, WEST, 10.2, .66)
    w = m.wall((-23.5, 5.25), (-23.5, -3.95))
    door(w, 4.6, WEST, 1.95, 3.7)
    for i in (-1, 1):
        door(w, 4.6+i*3.25, WEST, 1.3, 3.15)
        window(w, 4.6+i*3.25, 6.35, 1.15, 2.3, i > 0, bars=(2, 3))
    for y in (-4.6, 5.9):
        m.light(-26, y, 5.4, 6.5, "ffc27d")
    if m.detail:
        for y in (-2.0, 3.3):
            m.beam((-25.3, y, 10.2), (-25.3, y, 9.1), .03, "3b4246", 4)
            m.column(-25.3, y, 8.45, .2, .65, lit("ffd894"), 6, .26)


def east(m):
    body = [(24.5, -8.8), (35.1, -8.8), (35.1, 9.6), (24.5, 9.6)]
    m.prism(body, -1.8, 11, BRICK, cap=False)
    m.box(29.85, .4, -1.8, 10.75, 18.7, 2.6, GRANITE)
    entablature(m, body, 10.8, 1.35, sides=(0, 1, 2), glyphs=False)
    gable(m, 25.2, 35.7, -9.4, 10.2, 12.4, 17.5, (False, True))
    walls = m.walls(body)
    for k in (0, 2):
        w = walls[k]
        for i, s in enumerate((3.4, 7.7)):
            on = (k, i) == (0, 1)
            square(w, s if k == 0 else w.length-s, 7.2, 1.25, 2.1, on)
            if not (k == 0 and i == 0):
                square(w, s if k == 0 else w.length-s, 2.5, 1.25, 2.6)
    # A plain side door and its small stoop
    w = walls[0]
    w.box(3.4, -1.6, 2.6, 2.6, 2.6, GRANITE, .65)
    w.panel(3.4, 1, 1.85, 3.1, LIGHT, .06)
    w.panel(3.4, 1, 1.3, 2.7, DOOR, .11)
    w = walls[1]
    for i in range(4):
        s = w.length*(i+.5)/4
        square(w, s, 2.5, 1.3, 2.7, i == 2)
        square(w, s, 7.2, 1.3, 2.1, i == 0)


def porch(m):
    """South portico facing Tercentenary Theatre and its long granite steps."""
    m.prism([(-5.2, -17.4), (8.8, -17.4), (8.8, -10.5), (-5.2, -10.5)], -1.8, 10.3, BRICK, cap=False)
    m.box(TX, -19.8, -1.8, 17.2, 5.9, 1.8+FLOOR, GRANITE, top=TREAD)
    for i in range(3):
        m.box(TX, -20-.18*(i+1), -1.8, 17.2+.72*(i+1), 5.9+.36*(i+1), 3.3-.19*(i+1), GRANITE, top=TREAD)
    # Terrace, its cheek walls and the flight down to the lawn
    m.box(TX, -24.5, -2, 28, 14, 2.76, GRANITE, top=TREAD)
    for i in range(8):
        m.box(TX, -31.7-i*.36, -2, 23.6, .4, 2.6-i*.16, GRANITE, top=TREAD)
    for s in (-1, 1):
        m.box(TX+s*12.4, -32.6, -2, 1.1, 2.4, 2.9, GRANITE, top=TREAD)
    ring = [(-6, -22), (9.6, -22), (9.6, -11), (-6, -11)]
    entablature(m, ring, 10, 1.85, sides=(0, 1, 3))
    m.box(TX, -16.6, 10, 15.3, 10.6, .15, EAVE)
    e, r, half = 12.08, 16.6, 8.35
    m.box(TX, -16.9, e-.28, 2*half, 11, .26, EAVE)
    for s in (-1, 1):
        a, b = (TX+s*half, -22.4, e), (TX+s*half, -11.3, e)
        c, d = (TX, -3.2, r), (TX, -22.4, r)
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), SLATE)
        lo, hi = (TX+s*half, -22.4, e-.02), (TX, -22.4, r-.47)
        face = (lo, a, d, hi) if s < 0 else (hi, d, a, lo)
        m.quad(*(face[::-1]), LIGHT)
        lo2, hi2 = (TX+s*half, -21.75, e-.02), (TX, -21.75, r-.47)
        m.quad(lo, hi, hi2, lo2, STONE)
        m.quad(lo2, hi2, hi, lo, STONE)
    m.tri((TX-half+.7, -21.8, e), (TX+half-.7, -21.8, e), (TX, -21.8, r-.36), TYMPANUM)
    for i in (-6.95, -2.32, 2.32, 6.95):
        column(m, TX+i, -21.35, FLOOR, 10)
    w = m.wall((-5.2, -17.4), (8.8, -17.4))
    door(w, 7, FLOOR, 2.15, 4.45)
    for s in (-4.35, 4.35):
        window(w, 7+s, 2.45, 1.45, 3.1, s < 0)
    w.box(7, 7.35, 2.5, .16, 1.25, LIGHT, .06)     # blank dedication tablet
    for a, b in (((-5.2, -10.8), (-5.2, -17.4)), ((8.8, -17.4), (8.8, -10.8))):
        window(m.wall(a, b), 3.3, 2.75, 1.6, 4.1)
    for s in (-1, 1):
        m.light(TX+s*2.3, -19.2, 5.2, 7, "ffc27d")
        if m.detail:
            x = TX+s*2.32
            m.beam((x, -17.4, 5.7), (x, -18, 5.7), .035, "3b4246", 4)
            m.column(x, -18, 4.95, .17, .68, lit("ffd894"), 6, .23)
            m.beam((TX+s*.95, -31.2, 1.65), (TX+s*.95, -34.2, .45), .035, "3b4246", 4)
            for y, z in ((-31.2, .7), (-34.2, -.5)):
                m.beam((TX+s*.95, y, z), (TX+s*.95, y, z+.95), .035, "3b4246", 4)


def urn(m, x, y, z, s=1):
    m.box(x, y, z, .5*s, .5*s, .4*s, WHITE)
    m.lathe(x, y, [(.1*s, z+.4*s), (.27*s, z+.75*s), (.2*s, z+1.02*s), (.07*s, z+1.12*s), (0, z+1.42*s)],
            WHITE, 7 if m.detail else 4)


def cornice(m, z, width, step, blocks):
    """Three stepped mouldings. The modillions sit under the widest one."""
    m.box(TX, TY, z, width, width, step, TRIM)
    m.box(TX, TY, z+step, width+.5, width+.5, step*.8, EAVE)
    m.box(TX, TY, z+step*1.8, width+.95, width+.95, step*.8, WHITE)
    if m.detail:
        for w in m.walls(rectangle(TX, TY, width, width)):
            for i in range(blocks):
                w.box(w.length*(i+.5)/blocks, z+step*1.25, .2, .36, step*.55, TRIM, .27)


def tower(m):
    shaft = rectangle(TX, TY, 8, 8)
    m.prism(shaft, 10, 27.6, BRICK, cap=False)
    for i, w in enumerate(m.walls(shaft)):
        window(w, 4, 22.0, 1.95, 4.1, i in (0, 3), TRIM)
        if m.detail:
            w.box(4, 20.55, 8.08, .1, .22, SHADE, .04)
    cornice(m, 27.35, 8.2, .5, 13)
    # Panelled pedestal with a corner obelisk at each side
    m.box(TX, TY, 28.7, 7.3, 7.3, 1.75, WHITE)
    m.box(TX, TY, 30.4, 7.6, 7.6, .35, TRIM)
    m.box(TX, TY, 30.75, 6.1, 6.1, 1.6, WHITE)
    m.box(TX, TY, 32.3, 6.35, 6.35, .3, TRIM)
    for x, y in rectangle(TX, TY, 7.75, 7.75):
        m.box(x, y, 28.65, .95, .95, 1.45, WHITE)
        m.box(x, y, 30.1, 1.1, 1.1, .18, TRIM)
        m.prism(rectangle(x, y, .68, .68), 30.28, 34.2, WHITE, roof=rectangle(x, y, .1, .1))
    if m.detail:
        for w in m.walls(rectangle(TX, TY, 7.3, 7.3)):
            for i in range(17):
                w.box(1.05+i*.325, 28.95, .13, .16, 1.2, TRIM, .06)
    # Closed stage: a round-headed light between paired pilasters
    stage = rectangle(TX, TY, 5.3, 5.3)
    m.prism(stage, 32.6, 37.35, WHITE, cap=False)
    for i, w in enumerate(m.walls(stage)):
        window(w, 2.65, 33.1, 1.3, 3.15, i in (0, 1), TRIM, (2, 5))
        for s in (.32, 1.25, 4.05, 4.98):
            w.box(s, 32.65, .42, .2, 4.4, TRIM, .09)
            if m.detail:
                w.box(s, 36.75, .54, .28, .3, WHITE, .12)
    cornice(m, 37.05, 5.45, .44, 9)
    for x, y in rectangle(TX, TY, 5.3, 5.3):
        urn(m, x, y, 38.2)
    # Open lantern. Each face is a real arch, so the sky shows through
    m.box(TX, TY, 38.15, 4.3, 4.3, .75, WHITE)
    half, pier, spring, top = 1.8, .92, 41.35, 43.1
    for x, y in rectangle(TX, TY, 2*half-pier, 2*half-pier):
        m.box(x, y, 38.9, pier, pier, top-38.9, WHITE)
        if m.detail:
            m.box(x, y, spring-.16, pier+.14, pier+.14, .18, TRIM)
    r = half-pier
    n = 8 if m.detail else 4
    for w in m.walls(rectangle(TX, TY, 2*half, 2*half)):
        for d, flip in ((0, False), (-pier*.6, True)):
            for i in range(n):
                a, b = pi*i/n, pi*(i+1)/n
                f = [w.pt(half+r*cos(b), spring+r*sin(b), d), w.pt(half+r*cos(a), spring+r*sin(a), d),
                     w.pt(half+r*cos(a), top, d), w.pt(half+r*cos(b), top, d)]
                m.quad(*(f[::-1] if flip else f), WHITE)
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.quad(w.pt(half+r*cos(a), spring+r*sin(a), 0), w.pt(half+r*cos(b), spring+r*sin(b), 0),
                   w.pt(half+r*cos(b), spring+r*sin(b), -pier*.6),
                   w.pt(half+r*cos(a), spring+r*sin(a), -pier*.6), TRIM)
        if m.detail:
            w.box(half, 38.95, 2*r, .16, .75, TRIM, -.2)
            w.box(half, spring+r-.08, .24, .16, .42, TRIM, .06)
    if m.detail:
        m.lathe(TX, TY, [(.62, 40), (.5, 40.25), (.36, 40.9), (.1, 41.15)], metal("7a6a4c"), 10)
        m.beam((TX, TY, 41.1), (TX, TY, 43.1), .06, "5b5348", 4)
    cornice(m, 43, 3.7, .4, 7)
    for x, y in rectangle(TX, TY, 3.65, 3.65):
        urn(m, x, y, 44.05, .8)
    # Octagonal needle, gilded ball and vane
    m.column(TX, TY, 44, 1.62, .75, TRIM, 8, phase=pi/8)
    m.column(TX, TY, 44.75, 1.42, 17.75, WHITE, 8, .13, phase=pi/8)
    m.ellipsoid(TX, TY, 62.85, .32, .32, .36, GOLD, 8, 5)
    m.column(TX, TY, 63, .075, 7.1, metal("4a4b46"), 5, .045)
    m.ellipsoid(TX, TY, 66.3, .21, .21, .24, GOLD, 7, 4)
    m.box(TX+.05, TY, 69.3, 1.5, .06, .13, GOLD)
    m.box(TX-.52, TY, 69.12, .42, .07, .5, GOLD)
    m.tri((TX+.6, TY-.04, 69.05), (TX+1, TY-.04, 69.36), (TX+.6, TY-.04, 69.7), GOLD)
    m.tri((TX+.6, TY+.04, 69.7), (TX+1, TY+.04, 69.36), (TX+.6, TY+.04, 69.05), GOLD)
    # Soft floodlights on all four faces at each stage
    for z, off, reach in ((30, 5.2, 5.5), (34.8, 4.3, 5), (41, 3.4, 4.6), (47, 3.6, 5)):
        for x, y in ((0, -off), (-off, 0), (0, off), (off, 0)):
            m.light(TX+x, TY+y, z, reach, "ffdcaa")


def build(m):
    nave(m)
    west(m)
    east(m)
    porch(m)
    tower(m)
    if m.detail:
        for x in (-9.8, 13.4):
            lamp(m, x, -30.2, .76, 3.4)
