"""Georgetown's White-Gravenor Hall: a gabled centre, great window and stone wings."""
from math import cos, sin, pi
from art import (rectangle, ashlar, brick, glass, warm, washed, shingle, metal)

# +X follows the south front. Survey corners below are in this rotated frame.
PLACE = dict(
    name='Georgetown University · White-Gravenor Hall',
    at=[-77.07229, 38.90897],
    angle=1.77,
    group='landmark',
    order=57,
    detail=58,
    replace=[[0, 0, 24, 12]],
    view=[0, -4, 10.5, 18.75, 57, 24],
)

rock = ashlar("a69b89")
lime = washed("d9c9a8")
coping = "cdbfa2"  # the same stone, without facade lighting at night
red = brick("96604c")
slate = shingle("6c7072")
flat = "8c8983"
copper = metal("7fa394")
steel = metal("a9b0b0")
dark = glass("36424c")
room = warm("4a4a46")
oak = "7b4a2c"

MID = -.75          # centre line of the entrance
EAVE, DECK = 16., 19.84


def pane(*key):
    """The same scattered rooms are occupied near and far."""
    n = sum((k+3)*p for k, p in zip(key, (37, 61, 23)))
    return room if n % 11 in (2, 7) else dark


def lights(w, s, z, width, h, paint, n=2, out=.05):
    """A stone surround, leaded glass, mullions and one transom."""
    w.panel(s, z-.2, width+.3, h+.38, lime, out)
    if n == 4 and paint is room:
        # Only half of a wide group is occupied, so it never reads as a bright block.
        w.panel(s-width/4, z, width/2, h, room, out+.05)
        w.panel(s+width/4, z, width/2, h, dark, out+.05)
    else:
        w.panel(s, z, width, h, paint, out+.05)
    if w.model.detail:
        for i in range(1, n):
            w.panel(s+width*(i/n-.5), z, .13, h, lime, out+.09)
        w.panel(s, z+h*.62, width, .11, lime, out+.09)
        w.box(s, z-.3, width+.5, .3, .16, lime, out+.1)


def pointed(w, s, z, width, spring, rise, tint, out, n=9):
    """A depressed Gothic arch, broad at the haunch and pointed at the crown."""
    n = n if w.model.detail else 5
    half = width/2
    side = [(half*cos(pi/2*i/n), spring+rise*(.86*sin(pi/2*i/n)+.14*i/n)) for i in range(n+1)]
    path = [(s+u, z+v) for u, v in side]+[(s-u, z+v) for u, v in side[-2::-1]]
    w.panel(s, z, width, spring, tint, out)
    hub = w.pt(s, z+spring, out)
    for a, b in zip(path, path[1:]):
        w.model.tri(hub, w.pt(*a, out), w.pt(*b, out), tint)


def parapet(m, ring, z, h=.62, thick=.36, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length, thick, h-.16, rock, -thick/2)
            w.box(w.length/2, z+h-.16, w.length+.1, thick+.16, .16, coping, -thick/2)


def gable(m, x0, x1, y0, y1, z, peak, north=True):
    """A slate roof with its ridge running north, between coped stone gables."""
    c = (x0+x1)/2
    m.quad((x0, y1, z), (x0, y0, z), (c, y0, peak), (c, y1, peak), slate)
    m.quad((x1, y0, z), (x1, y1, z), (c, y1, peak), (c, y0, peak), slate)
    m.tri((x0, y0, z), (x1, y0, z), (c, y0, peak), rock)
    if north:
        m.tri((x1, y1, z), (x0, y1, z), (c, y1, peak), rock)
    for y in (y0+.12, y1-.12)[:2 if north else 1]:
        for x in (x0, x1):
            m.beam((x, y, z+.12), (c, y, peak+.2), .24, lime, 4)


def pinnacle(m, x, y, z, h, r=.3):
    m.box(x, y, z, r*1.7, r*1.7, h*.42, lime)
    m.column(x, y, z+h*.42, r*1.25, h*.58, lime, 4, .03, phase=pi/4)


def dormer(m, x, y, z, width, face, peak, back):
    """A stone wall dormer. Its slate roof dies into the main slope."""
    a, b = x-width/2, x+width/2
    m.quad((a, y, z), (b, y, z), (b, y, face), (a, y, face), rock)
    m.tri((a, y, face), (b, y, face), (x, y, peak), rock)
    for u, order in ((a, 1), (b, -1)):
        side = [(u, back, z), (u, y, z), (u, y, face), (u, back, face)][::order]
        m.quad(*side, rock)
        top = [(u, back, face), (u, y, face), (x, y, peak), (x, back, peak)][::order]
        m.quad(*top, slate)
        m.beam((u, y+.06, face+.06), (x, y+.06, peak+.1), .13, lime, 4)


def wing(m, sign):
    """One symmetrical range of the front, from the centre to an end pavilion."""
    def ends(a, b):
        return (a, b) if a < b else (b, a)
    inner = 4.92 if sign > 0 else -6.41
    outer = 21.43 if sign > 0 else -23.15
    x0, x1 = ends(inner, outer)
    front, back = -12.0, -8.7
    # Main wall, with the middle four bays standing a little forward.
    m.quad((x0, front, -3), (x1, front, -3), (x1, front, EAVE), (x0, front, EAVE), rock)
    m.quad((x0, front, EAVE), (x1, front, EAVE), (x1, back, DECK), (x0, back, DECK), slate)
    a, b = (8.63, 18.81) if sign > 0 else (-20.38, -10.25)
    face = -12.4
    m.box((a+b)/2, (face+front)/2, -3, b-a, front-face, EAVE+3, rock, top=lime, bottom=False)
    m.box((x0+x1)/2, back+.05, DECK-.06, x1-x0, .3, .24, copper)
    w = m.wall((a, face), (b, face))
    m.box((a+b)/2, face-.08, EAVE-.18, b-a+.1, .42, .24, lime)
    rows = ((2.9, 3.0), (7.5, 3.2), (12.0, 3.3))
    span = b-a
    for j, (z, h) in enumerate(rows):
        for k, (t, width, n) in enumerate(((.148, 2.1, 4), (.377, 1.15, 2), (.623, 1.15, 2), (.852, 2.1, 4))):
            lights(w, span*t, z, width, h, pane(j, k, sign+1), n)
    # End bays rise through the eaves as gabled dormers.
    for k, (u, v) in enumerate(((x0, a), (b, x1))):
        c, width = (u+v)/2, v-u
        s = m.wall((u, front), (v, front))
        for j, (z, h) in enumerate(rows):
            lights(s, width/2, z, 1.4, h, pane(j, k+5, sign+1))
        dormer(m, c, front-.02, EAVE, 2.35, 18.35, 19.75, back-.05)
        d = m.wall((c-1.17, front-.02), (c+1.17, front-.02))
        lights(d, 1.17, EAVE+.55, 1.2, 1.65, pane(4, k, sign+1))
    # Copper-framed studio light in the slate slope. The west one has a rust-red top.
    c = (a+b)/2
    m.box(c, -10.35, 16.9, 3.15, 1.8, 1.75, copper, top=copper if sign > 0 else "9a5344", bottom=False)
    s = m.wall((c-1.57, -11.25), (c+1.57, -11.25))
    s.panel(1.57, 17.1, 2.8, 1.3, dark, .05)
    if m.detail:
        for i in range(1, 6):
            s.panel(.17+2.8*i/6, 17.1, .09, 1.3, copper, .08)
        m.box((a+b)/2, face-.05, -.35, b-a+.12, .3, .5, lime)
        m.box((a+b)/2+.02, face-.1, 0, .17, .17, EAVE-.1, metal("66534a"), top=False, bottom=False)


def centre(m):
    x0, x1, y0, y1 = -6.41, 4.92, -12.75, 8.81
    z = 22.35
    m.sides(rectangle(MID, (y0+y1)/2, x1-x0, y1-y0), -4, rectangle(MID, (y0+y1)/2, x1-x0, y1-y0), z, rock)
    gable(m, x0, x1, y0, y1, z, 26.55)
    w = m.wall((x0, y0), (x1, y0))
    c = w.length/2
    # Three receding orders frame the great window.
    for width, rise, tint, out in ((8.0, 3.0, lime, .06), (7.3, 2.7, washed("bda987"), .11), (6.65, 2.4, lime, .16)):
        pointed(w, c, 8.3, width, 9.3, rise, tint, out)
    pointed(w, c, 8.5, 6.25, 9.1, 2.2, dark, .21, 8)
    for s in (-1, 1):
        w.box(c+s*1.42, 8.5, .42, .34, 10.4, lime, .3)
    rows = (8.7, 11.35, 14.0, 16.65)
    for j, z0 in enumerate(rows):
        for k, (s, width) in enumerate(((-2.35, 1.35), (0, 2.35), (2.35, 1.35))):
            h = 1.62 if j < 3 else 1.5
            if (j*2+k) % 5 in (1, 3):
                w.panel(c+s, z0, width, h, room, .25)
            if j < 3:
                w.panel(c+s, z0+h, width+.1, 1.02, lime, .28)
                if m.detail:
                    # Blank tracery panels between the floors, with no heraldry.
                    count = 2 if k != 1 else 3
                    for i in range(count):
                        w.panel(c+s+width*((i+.5)/count-.5), z0+h+.2, width/count*.6, .62, "a8946f", .31)
    if m.detail:
        for s in (-2.8, -2.35, -1.9, -.72, -.24, .24, .72, 1.9, 2.35, 2.8):
            top = 18.6 if abs(s) > 2.6 else 19.0 if abs(s) > 1.8 else 19.45
            w.panel(c+s, 8.5, .09, top-8.5, lime, .33)
        w.panel(c, 18.1, 6.1, .13, lime, .34)
        for s in (-.96, -.48, 0, .48, .96):
            w.arch(c+s, 18.4, .33, .78, "8a7a60", .345, 4)
        for s in (-1, 1):
            w.panel(c+s*3.95, 20.2, .24, 1.35, "3c3b38", .06)
    w.box(c, 22.0, w.length+.1, .4, .4, lime, .06)
    w.panel(c, 21.75, w.length-1.4, .25, lime, .1)
    # A blank medallion and the simple cross at the peak.
    if m.detail:
        ring = [(w.pt(c+.5*cos(2*pi*i/10), 24.1+.55*sin(2*pi*i/10), .06)) for i in range(10)]
        for i in range(1, 9):
            m.tri(ring[0], ring[i], ring[i+1], lime)
    m.box(MID, y0+.15, 26.6, .17, .17, 1.75, lime)
    m.box(MID, y0+.15, 27.55, .95, .17, .17, lime)
    # Stepped stone piers carry pale upper shafts and pinnacles.
    for s in (-1, 1):
        u = c+s*4.95
        for depth, width, a, b in ((1.25, 1.75, -1.5, 7.2), (.95, 1.6, 7.2, 11.6)):
            w.box(u, a, width, depth, b-a, rock, depth/2, top=lime)
        w.box(u-s*.12, 11.6, 1.0, .72, 5.6, lime, .36)
        w.box(u-s*.05, 17.2, .72, .5, 4.9, lime, .25)
        pinnacle(m, *w.xy(u-s*.12, .56), 17.2, 1.7, .24)
        pinnacle(m, *w.xy(u-s*.05, .28), 22.1, 2.1, .3)
        if m.detail:
            w.box(u, 7.1, 1.95, 1.4, .2, lime, .7)
            w.box(u, -.05, 1.95, 1.45, .45, lime, .72)
            pinnacle(m, *w.xy(u-s*.12, .8), 11.6, 1.8, .2)
            w.panel(u-s*.2, 2.8, .65, 1.8, dark, 1.3)
    # Pale entrance porch below the window.
    out = 1.55
    w.box(c, -.5, 6.3, out, 7.75, lime, out/2)
    p = m.wall(w.xy(c-3.15, out), w.xy(c+3.15, out))
    for width, rise, tint, d in ((4.9, 2.1, washed("bba785"), .05), (4.45, 1.9, lime, .1),
                                 (4.05, 1.7, "3a332c", .15)):
        pointed(p, 3.15, .75, width, 3.15, rise, tint, d, 8)
    for s in (-1, 1):
        p.panel(3.15+s*.98, .8, 1.75, 2.35, oak, .2)
        p.panel(3.15+s*.98, 3.4, 1.65, .85, room, .2)
        p.box(3.15+s*2.85, -.5, .72, .55, 6.4, lime, .27)
        pinnacle(m, *p.xy(3.15+s*2.85, .27), 5.9, 3.0, .27)
    if m.detail:
        for s in (-1.75, -1.17, -.58, 0, .58, 1.17, 1.75):
            p.panel(3.15+s, 3.3, .09, 2.35-.55*abs(s), lime, .24)
        p.panel(3.15, 3.18, 3.95, .16, lime, .25)
        for i in range(5):
            p.panel(3.15+(i-2)*.98, 6.55, .72, .5, "a8946f", .05)
        p.box(3.15, 6.3, 5.3, .2, .12, lime, .06)
        p.box(3.15, 7.22, 5.3, .3, .17, lime, .02)
    m.light(*p.xy(3.15, 1.6), 3.3, 6.2, "ffc27a")
    # Four small slate vents, and the roof shaft on the west slope.
    if m.detail:
        for s, y in ((-1, 2.1), (1, 2.6), (1, -5.0)):
            x = MID+s*3.4
            top, inner = 25.05, MID+s*1.95
            edge = MID+s*4.1
            base = 26.55-4.2*4.1/5.665
            tip = (edge, y, top)
            for a, b in (((edge, y-s*.85, base), tip), (tip, (edge, y+s*.85, base))):
                m.tri(a, b, (inner, y, top), slate)
            m.tri((edge, y+s*.85, base), tip, (edge, y-s*.85, base), "50483f")
    m.box(-5.1, -5.9, 22.5, 2.1, 2.1, 1.75, rock, top="4b5355", bottom=False)
    # The rear gable has an estimated, simpler window arrangement.
    n = m.wall((x1, y1), (x0, y1))
    for j, z0 in enumerate((9.6, 13.2, 17.0)):
        for k in range(3):
            lights(n, n.length*(k+.5)/3, z0, 1.9, 2.2, pane(j, k, 7), 3)


def turret(m, x, y, z, top):
    """A slender stone vent turret with paired louvres."""
    m.box(x, y, z, 1.65, 3.0, top-z, rock, top="59615f", bottom=False)
    m.box(x, y, top-.02, 1.9, 3.25, .2, coping)
    for i, w in enumerate(m.walls(rectangle(x, y, 1.65, 3.0))):
        count = 3 if i % 2 else 1
        for k in range(count):
            w.arch(w.length*(k+.5)/count, top-2.05, .5, 1.6, "3d4643", .05, 4 if m.detail else 2)


def oriel(m, w, s, seed, door=True):
    """The tall tracery bay and small arched door on each end pavilion."""
    w.box(s, 5.3, 2.4, .5, .5, lime, .25)
    w.panel(s, 5.8, 2.15, 10.6, lime, .1)
    for j, z in enumerate((6.2, 9.95, 13.7)):
        w.panel(s, z, 1.62, 2.35, pane(j, seed, 4), .16)
        if m.detail:
            w.panel(s, z, .13, 2.35, lime, .2)
            w.panel(s, z+1.45, 1.62, .1, lime, .2)
            if j < 2:
                for k in (-.45, .45):
                    w.panel(s+k, z+2.62, .55, .85, "a8946f", .13)
    if door:
        w.box(s, -.5, 3.7, .8, 5.1, rock, .4, top=lime)
        a, b = w.xy(s-1.85, .8), w.xy(s+1.85, .8)
        p = m.wall(a, b)
        pointed(p, 1.85, .1, 2.5, 2.0, 1.35, lime, .05)
        pointed(p, 1.85, .1, 1.95, 1.9, 1.1, oak, .1)
        m.light(*p.xy(1.85, .9), 2.6, 3.6, "ffc27a")


def west_tower(m):
    ring = [(-29.57, -13.24), (-28.81, -14.1), (-23.95, -14.1), (-23.15, -13.35),
            (-23.15, .08), (-28.81, .08), (-29.57, -.66)]
    top = 20.5
    m.prism(ring, -4, top, rock, flat)
    parapet(m, ring, top, .8)
    walls = m.walls(ring)
    for w in walls:
        w.box(w.length/2, 17.6, w.length+.06, .22, .24, lime, .04)
        if m.detail:
            w.box(w.length/2, 5.0, w.length+.06, .22, .22, lime, .04)
            w.box(w.length/2, -.3, w.length+.16, .32, .5, lime, .06)
    oriel(m, walls[1], walls[1].length/2, 1)
    side = walls[6]
    for j, z in enumerate((2.6, 7.5, 12.0)):
        for k in range(3):
            lights(side, side.length*(k+.5)/3, z, 1.75, 3, pane(j, k, 9))
    # Glazed panel set into the tower's flat roof.
    m.box(-26.3, -8.2, top, 5.2, 2.3, .35, glass("6f8390"), bottom=False)
    if m.detail:
        for i in range(1, 7):
            m.box(-28.9+i*5.2/7, -8.2, top+.35, .1, 2.3, .06, steel, bottom=False)
    turret(m, -23.75, -3.2, 19.8, 23.7)


def east_pavilion(m):
    x0, x1, y0, y1 = 21.43, 28.38, -13.03, -4.42
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, -4, ring, 20.65, rock)
    gable(m, x0, x1, y0, y1, 20.65, 24.15)
    w = m.wall(*ring[:2])
    c = w.length/2
    oriel(m, w, c, 3)
    w.box(c, 20.45, w.length+.1, .35, .28, lime, .05)
    w.box(c, 17.6, w.length+.06, .22, .24, lime, .04)
    pinnacle(m, (x0+x1)/2, y0+.12, 24.2, 1.25, .2)
    if m.detail:
        w.panel(c, 21.5, .7, .8, lime, .05)
        w.box(c, -.3, w.length+.16, .32, .5, lime, .06)
    for s in (.35, w.length-.35):
        w.box(s, -2, .9, .6, 9.5, rock, .3, top=lime)
        w.box(s, 7.5, .75, .36, 7.6, rock, .18, top=lime)
    e = m.wall(*ring[1:3])
    for j, z in enumerate((2.6, 7.5, 12.0, 16.6)):
        for k in range(2):
            lights(e, e.length*(k+.5)/2, z, 1.75, 2.9 if j < 3 else 1.9, pane(j, k, 3))
    # Flat-topped service tower behind the gable.
    plan = [(22.9, -4.42), (28.95, -4.42), (28.95, 2.6), (22.9, 2.6)]
    m.prism(plan, -4, 21.45, rock, flat)
    parapet(m, plan, 21.45)
    e = m.walls(plan)[1]
    for j, z in enumerate((3.4, 8.2, 13.0, 17.4)):
        lights(e, e.length*.5, z, 1.7, 2.3, pane(j, 1, 6))
    turret(m, 22.6, -2.6, 19.8, 23.7)


def rear(m):
    west = [(-28.05, -8.7), (-6.41, -8.7), (-6.41, 12.85), (-20.06, 12.85),
            (-20.06, 15.85), (-28.18, 15.85), (-28.18, 0)]
    east = [(4.92, -8.7), (28.3, -8.7), (28.3, 2.5), (26.14, 2.5), (26.14, 7.66), (4.92, 7.66)]
    m.prism(west, -4, DECK, rock, flat)
    m.prism(east, -4, DECK, rock, flat)
    parapet(m, west, DECK, skip=(0, 1, 6))
    parapet(m, east, DECK, skip=(0, 1, 5))
    # The west roof edge shows above the annex, north of the central gable.
    m.box(-6.59, 10.83, DECK, .36, 4.04, .46, rock, top=False, bottom=False)
    m.box(-6.59, 10.83, DECK+.46, .52, 4.04, .16, coping)
    # Lower corner and the brick service annex.
    low = [(26.14, 2.5), (28.95, 2.5), (28.95, 7.66), (26.14, 7.66)]
    m.prism(low, -4, 13.4, rock, flat)
    parapet(m, low, 13.4, skip=(0, 3))
    annex = [(-7.07, 8.81), (2.03, 8.81), (2.03, 15.21), (-7.07, 15.21)]
    m.prism(annex, -4, 7.8, red, "6f6d69")
    parapet(m, annex, 7.8, skip=(0,))
    ww, ew = m.walls(west), m.walls(east)
    faces = (ww[2], ww[5], ew[4])
    # Window counts at the rear are estimates in the rhythm of the south front.
    for i, w in enumerate(faces):
        n = round(w.length/3.6)
        for j, z in enumerate((2.6, 7.2, 11.6, 15.9)):
            for k in range(n):
                s = w.length*(k+.5)/n
                # The annex covers the lower part of the bay beside the centre.
                if i == 0 and w.xy(s)[0] > -8.3 and z < 9:
                    continue
                lights(w, s, z, 2.1, 2.7 if j < 3 else 2.2, pane(j, k, i), 3)
    n = ww[4]
    for j, z in enumerate((2.6, 7.2, 11.6, 15.9)):
        for k in range(2):
            lights(n, n.length*(k+.5)/2, z, 1.9, 2.6 if j < 3 else 2.2, pane(j, k, 8))
    door = m.walls(annex)[2]
    door.panel(3.0, 0, 3.0, 3.3, "59615f", .06)
    door.panel(6.8, 0, 1.2, 2.3, "4d4a45", .06)
    roof(m)


def roof(m):
    """Raised slate monitor, fans, ducts, hatches and walkway pads."""
    x0, x1, y0, y1, z = -24.4, -11.7, -1.2, 9.0, DECK
    ridge = .9
    m.quad((x0, y0, z+1.5), (x1, y0, z+1.5), (x1, ridge, z+2.5), (x0, ridge, z+2.5), slate)
    m.quad((x1, y1, z+.75), (x0, y1, z+.75), (x0, ridge, z+2.5), (x1, ridge, z+2.5), shingle("777b79"))
    m.quad((x0, y0, z), (x1, y0, z), (x1, y0, z+1.5), (x0, y0, z+1.5), steel)
    m.quad((x1, y1, z), (x0, y1, z), (x0, y1, z+.75), (x1, y1, z+.75), copper)
    for x, order in ((x0, -1), (x1, 1)):
        p = [(x, y0, z), (x, y1, z), (x, y1, z+.75), (x, ridge, z+2.5), (x, y0, z+1.5)][::order]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], rock)
    # Capped stack on the parapet beside the annex.
    m.box(-9.4, 11.4, z, 1.2, 1.8, 1.3, rock, top=coping, bottom=False)
    if not m.detail:
        for x, y, w, d in ((9.0, -6.0, 5, 1.6), (15.5, -5.7, 5.4, 1.9)):
            m.box(x, y, z, w, d, .5, "42474a", bottom=False)
        return
    for x, y, w, d in ((9.0, -6.0, 5, 1.6), (15.5, -5.7, 5.4, 1.9)):
        m.box(x, y, z+.15, w, d, .45, "42474a")
    # Exhaust fans with short horizontal ducts.
    for x, y, length in ((9.6, 3.0, 3.6), (18.4, 4.3, 3.6), (8.9, .5, 3.1), (12.6, -2.3, 0),
                         (-8.6, -4.5, 0), (-9.6, 5.1, 2.4), (-24.9, 8.9, 0), (-22.3, 10.4, 0),
                         (18.7, -5.2, 0), (-26.2, 4.9, 2.2)):
        m.column(x, y, z, .42, .9, steel, 8)
        m.column(x, y, z+.9, .6, .28, steel, 8, .35)
        if length:
            m.beam((x-length/2, y, z+.55), (x+length/2, y, z+.55), .23, steel, 6)
    m.box(20.4, 1.7, z, 1.7, 1.5, .4, "e2e5e0", bottom=False)
    m.box(4.92+.95, 4.4, z, 1.7, 1.3, 1.1, red, bottom=False)
    for x, y, w, d in ((14.0, 1.0, 15.5, .9), (-17.0, -6.2, 11.5, .9)):
        m.box(x, y, z+.03, w, d, .05, "a7a298", bottom=False)
    for x, y in ((-5.9, 14.0), (.8, 13.9), (.9, 12.4)):
        m.column(x, y, 7.8, .78, .55, steel, 10, .7, cap="d6d9d4")


def terrace(m):
    """Entrance landing, terrace edge and the broad steps to the lawn path."""
    m.box(MID, -15.52, -1.4, 7.6, 5.66, 2.12, "c9c0ae", bottom=False)
    for i in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        m.box(MID, -18.35-.38*(i+.5)*4/n, -1.4, 7.6, .38*4/n, 1.4+.72*(1-(i+1)/(n+1)), coping, bottom=False)
    for s in (-1, 1):
        m.box(MID+s*4.05, -16.05, -1.4, .5, 6.7, 2.45, rock, top=coping, bottom=False)


def build(m):
    rear(m)
    wing(m, -1)
    wing(m, 1)
    centre(m)
    west_tower(m)
    east_pavilion(m)
    terrace(m)
