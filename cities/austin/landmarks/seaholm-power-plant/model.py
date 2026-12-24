"""Seaholm Power Plant · Austin, Texas.

Heights are metres above the yard north of the hall (141.65 m NAVD88).
Outlines, roof tiers, stacks, frames and the mast follow USGS returns.
Openings, pipework and lighting are simplified by eye.
"""
from math import cos, pi, sin

from art import clear_glass, glass, leaf, metal, washed, window

PLACE = {'name': 'Seaholm Power Plant',
 'at': [-97.75258299, 30.26659585],
 'angle': -18.19,
 'group': 'building',
 'order': 27,
 'view': [-6, 3, 10, 18.62, 60, 64],
 'detail': 67,
 'replace': [[-3.2, -5.28, 3, 3]],
 # Survey crowns here were read from the stacks and the steelwork.
 # The real courtyard trees are planted again in build().
 'clear': [[-3.5, 25.5, 80, 32]],
 'anchor': [-1, 30, 38]}

CONCRETE = "d2c5a9"
SCORE = "c1b495"
SMOOTH = "dbd0b7"
FLUTED = "b9ac92"
ROOF = "c9c6bc"
PALE = "dddad0"
WHITE = metal("e4e6e3")
STEEL = "e6e8e5"
SHADE = "aeb4b3"
DUCT = metal("b4babb")
DARK = glass("3d5157")
ROOM = window("5b5a4c")
SASH = "d9ddd8"
BASE = -6
PITCH = 4.88                 # four 4 ft wall panels
PORTALS = (-24.45, 21.35)
STACKS = ((-32.6, 34.75, 38.05, 1.9), (-17.2, 30.6, 38.05, 1.32), (-2, 30.73, 38.05, 1.34),
          (13.25, 30.78, 25.85, 1.32), (28.42, 30.7, 25.95, 1.32))


def opening(w, u, z, width, height, lit, rows, cols=4, out=.05, mullion=True):
    """Divided aluminium sash. One pane sheet per window at both scales."""
    w.panel(u, z, width, height, ROOM if lit else DARK, out)
    if mullion:
        w.panel(u, z, .22, height, SASH, out+.05)
    if w.model.detail:
        for i in range(1, rows):
            w.panel(u, z+height*i/rows-.03, width, .06, SASH, out+.03)
        for i in range(1, cols):
            if not mullion or i*2 != cols:
                w.panel(u-width/2+width*i/cols, z, .06, height, SASH, out+.03)


def scoring(w, z, top, out=.02):
    """Formwork joints that divide the cast walls into 4 ft squares."""
    if not w.model.detail:
        return
    for i in range(1, int((top-z)/1.22)+1):
        if top-i*1.22 > z:
            w.panel(w.length/2, top-i*1.22, w.length, .07, SCORE, out)
    n = round(w.length/1.22)
    for i in range(1, n):
        w.panel(w.length*i/n, z, .07, top-z, SCORE, out)


def parapet(m, x0, x1, y0, y1, z, top, sides):
    """Upstand and pale coping inside the wall line. sides uses n, s, e, w."""
    t = .36
    a, b = y0+t*('s' in sides), y1-t*('n' in sides)
    for key, x, y, w, d in (('s', (x0+x1)/2, y0+t/2, x1-x0, t), ('n', (x0+x1)/2, y1-t/2, x1-x0, t),
                            ('w', x0+t/2, (a+b)/2, t, b-a), ('e', x1-t/2, (a+b)/2, t, b-a)):
        if key in sides:
            m.box(x, y, z, w, d, top-z, CONCRETE, top=SMOOTH, bottom=False)


def block(m, x0, x1, y0, y1, roof, top, sides, cap=ROOF):
    m.box((x0+x1)/2, (y0+y1)/2, BASE, x1-x0, y1-y0, roof-BASE, CONCRETE, top=cap, bottom=False)
    if sides:
        parapet(m, x0, x1, y0, y1, roof, top, sides)


def drum(m, x0, x1, y, z, r, paint=STEEL):
    """A horizontal vessel along the building, with closed ends."""
    n = 10 if m.detail else 6
    ring = [(y+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n)) for i in range(n)]
    m.beam((x0, y, z), (x1, y, z), r, paint, n)
    for i in range(1, n-1):
        a, b, c = ring[0], ring[i], ring[i+1]
        m.tri((x1, *a), (x1, *b), (x1, *c), paint)
        m.tri((x0, *a), (x0, *c), (x0, *b), paint)


def truss(m, a, b, z0, z1, panels):
    """Two chords, with diagonals up close."""
    m.beam((*a, z1), (*b, z1), .16, STEEL, 4)
    m.beam((*a, z0), (*b, z0), .13, STEEL, 4)
    if m.detail:
        p = [(a[0]+(b[0]-a[0])*i/panels, a[1]+(b[1]-a[1])*i/panels) for i in range(panels+1)]
        for i in range(panels):
            q = (z0, z1) if i % 2 else (z1, z0)
            m.beam((*p[i], q[0]), (*p[i+1], q[1]), .08, STEEL, 4)


def hall(m):
    x0, x1, y0, y1 = -42.8, 40.1, -20.9, 1.6
    eave, ridge, top, mid = 14.85, 15.65, 16.55, -9.65
    m.sides([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], BASE,
            [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], eave, CONCRETE)
    # A very shallow gable, hidden from the street by the parapet.
    m.quad((x0, y0, eave), (x1, y0, eave), (x1, mid, ridge), (x0, mid, ridge), "bab8b1")
    m.quad((x0, mid, ridge), (x1, mid, ridge), (x1, y1, eave), (x0, y1, eave), "b4b2ac")
    parapet(m, x0, x1, y0, y1, eave, top, 'nsew')
    south, east, north, west = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    scoring(south, 11.03, 16.55)
    scoring(east, -.6, 16.55)
    scoring(north, 11.03, 16.55)
    scoring(west, .28, 16.55)
    for w, code in ((south, 3), (north, 5)):
        for i in range(16):
            u = w.length/2+(i-7.5)*PITCH
            x = w.xy(u)[0]
            if code == 5 and -2 < x < 10.5:
                continue        # lift penthouse
            if m.detail:
                w.panel(u, 11.45, 2.9, 2.4, SMOOTH, .03)
            opening(w, u, 11.65, 2.45, 2, (i*code+i//3) % 7 in (1, 4), 4)
    # Tall framed group over the low laboratory wing on the east.
    c = east.length/2
    east.panel(c, 6.5, 17.2, 7.55, SMOOTH, .04)
    for i in range(5):
        u = c+(i-2)*3.3
        for j, z in enumerate((6.85, 10.75)):
            opening(east, u, z, 2.5, 2.95, (i*3+j*2) % 5 == 1, 6, out=.08)
    # The west end is blank concrete. Plain plates stand in for the sign.
    for u, z, width in ((-5.6, 12.75, 5), (-.9, 12.85, 1.9), (5, 12.75, 7.6), (-3.8, 10.55, 6.4), (4.1, 10.55, 5.7)):
        west.box(c+u, z, width, .16, 1.22 if width > 2 else .95, washed("a03a36"), .12)
    for u, z, lit in ((-7.7, 3.05, 0), (7.7, 3.95, 1)):
        opening(west, c+u, .3, 4.9, z, lit, 3, 5, mullion=False)
    for u in (-1.9, 1.9):
        opening(west, c+u, .3, 2.4, 3.05, u < 0, 2, 2, mullion=False)
    west.box(c, 3.75, 8.6, 2.1, .3, metal("59605f"), 1.05)


def offices(m):
    x0, x1, y0, y1 = -42.65, 39.5, -29.95, -20.9
    block(m, x0, x1, y0, y1, 10.16, 11.03, 'sew', PALE)
    s = m.wall((x0, y0), (x1, y0))
    s.box(s.length/2, BASE, s.length+.24, .24, .95-BASE, SMOOTH, .06)
    scoring(s, .95, 11.03)
    xs = [PORTALS[0]-5.83-PITCH*i for i in range(3)]
    xs += [PORTALS[0]+5.83+PITCH*i for i in range(8)]
    xs += [PORTALS[1]+5.83+PITCH*i for i in range(3)]
    for i, x in enumerate(sorted(xs)):
        u = x-x0
        opening(s, u, .97, 2.5, 3, i in (1, 4, 5, 9, 12), 7)
        opening(s, u, 5.8, 2.5, 2.6, i in (2, 6, 8, 13), 6)
        s.panel(u, 4.02, 2.5, 1.62, FLUTED, .04)
        s.box(u, 5.62, 2.62, .24, .17, SMOOTH, .1)
        if m.detail:
            for k in range(7):
                s.panel(u+(k-3)*.36, 4.05, .1, 1.55, "8f846e", .06)
            s.panel(u, 8.5, 2.5, 1.6, "c5b799", .03)
    for x in PORTALS:
        u = x-x0
        # Stepped concrete surround with a deep reveal and glass-block light.
        for side in (-1, 1):
            s.box(u+side*2.35, BASE, 1.95, .95, 9.5-BASE, CONCRETE, .3, SMOOTH)
        s.box(u, 8.2, 2.75, .95, 1.3, CONCRETE, .3, SMOOTH)
        s.box(u, BASE, 2.75, 1.5, .62-BASE, SMOOTH, .75)
        s.panel(u, 4.55, 2.75, 3.65, washed("a9c0b7"), .06)
        opening(s, u, .65, 2, 2.6, 1, 3, 2, .07, False)
        s.box(u, 3.3, 5.3, 1.6, .28, STEEL, 1.35)
        if m.detail:
            for k in range(1, 9):
                s.panel(u-1.375+2.75*k/9, 4.55, .05, 3.65, "7d958f", .09)
            for k in range(1, 10):
                s.panel(u, 4.55+3.65*k/10, 2.75, .05, "7d958f", .09)
            for k in range(3):
                s.box(u, BASE, 3.2, .45, .42-.4*k-BASE, SMOOTH, 1.7+.42*k)
    e, w = m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))
    scoring(e, -.6, 11.03)
    scoring(w, .28, 11.03)
    for z, h, rows, on in ((.97, 3, 7, 1), (5.8, 2.6, 6, 0)):
        opening(e, 4.5, z, 5.1, h, on, rows, 6, mullion=False)
    if m.detail:
        for k in (-.3, .3):
            w.box(4.3+k, 2.8, .07, .07, 9.3, "8d8d85", .22)
        for k in range(18):
            w.box(4.3, 3+k*.5, .6, .05, .05, "8d8d85", .22)
    # Sloped glass over the basement light wells.
    for a, b in ((-1.2, 14.2), (27, 37.4)):
        m.quad((a, -32.9, .12), (b, -32.9, .12), (b, y0-.2, .82), (a, y0-.2, .82), clear_glass("93b5ae"))
        m.box((a+b)/2, -33, BASE, b-a, .22, .14-BASE, SMOOTH, bottom=False)
        if m.detail:
            n = round((b-a)/1.3)
            for k in range(n+1):
                x = a+(b-a)*k/n
                m.beam((x, -32.9, .15), (x, y0-.2, .85), .05, SASH, 4)


def rear(m):
    # North gallery, with the shorter west return beside boiler 9.
    block(m, -42.75, -38.9, 1.6, 8.4, 10.2, 11.03, 'nw', PALE)
    block(m, -38.9, 34.1, 1.6, 9.8, 10.25, 11.03, 'ne', PALE)
    # Low laboratory wing at the east door.
    block(m, 40.1, 44.85, -13, .5, 5.35, 5.9, 'nes', PALE)
    e = m.wall((44.85, -13), (44.85, .5))
    for i in range(4):
        opening(e, 2.1+i*3.1, 1.2, 2.2, 2.2, i == 2, 4)
    # Lift penthouse and vessels on the gallery roof.
    m.box(1.9, 2.55, 10.25, 4.2, 1.9, 6.6, CONCRETE, top=PALE, bottom=False)
    m.box(6.7, 2.7, 10.25, 5, 2.1, 2.8, SHADE, top=PALE, bottom=False)
    for a, b in ((-32.6, -26.4), (-19.5, -14), (-10.2, -4.8), (12.4, 19.6), (25, 31.6)):
        drum(m, a, b, 3.7, 11.4, .8)
        m.beam((b-.6, 3.7, 11.4), (b-.6, 7.6, 11.4), .3, DUCT, 6)
        if m.detail:
            for x in (a+1, b-1):
                m.box(x, 3.7, 10.25, .4, 1.5, .5, SHADE, bottom=False)
    for x, y, w, d, h in ((-31.3, -25.6, 2.5, 2.7, 1.4), (-20.6, -22.7, 1.4, 2, 1.3), (-6.2, -23.7, .9, .9, .7)):
        m.box(x, y, 10.16, w, d, h, SHADE, top=PALE, bottom=False)
    # Glazed openings where the boilers met the hall.
    n = m.wall((34.1, 9.8), (-25.2, 9.8))
    for x, width, on in ((-17, 6.2, 1), (-9.3, 3, 0), (-1.5, 5.6, 1), (5.7, 3, 0), (21.4, 3.2, 1)):
        opening(n, 34.1-x, .4, width, 5.6, on, 5, 5, mullion=False)


def boiler_yard(m):
    """White steel left standing over the open boiler bays."""
    bays = (-25, -20.4, -12.9, -5.2, 1.9, 9.9, 17.6, 25.2, 33.4, 35.2)
    for y in (15.9, 19.9):
        for x in bays:
            m.box(x, y, BASE, .38, .38, 12.3-BASE, STEEL, bottom=False)
        truss(m, (-25, y), (35.2, y), 11, 12.3, 30)
    for x in bays:
        m.beam((x, 9.8, 9.95), (x, 15.9, 9.95), .16, STEEL, 4)
        m.beam((x, 15.9, 12.3), (x, 19.9, 12.3), .16, STEEL, 4)
        if m.detail:
            m.beam((x, 15.9, 2.2), (x, 19.9, 6.4), .09, STEEL, 4)
            m.beam((x, 19.9, 2.2), (x, 15.9, 6.4), .09, STEEL, 4)
            m.beam((x, 15.9, 6.6), (x, 19.9, 6.6), .12, STEEL, 4)
    for y in (12.6, 14.6):
        m.beam((-25, y, 10), (35.2, y, 10), .14, STEEL, 4)
    # Service decks between the bays.
    for a, b in ((-12.9, -5.2), (1.9, 9.9), (17.6, 25.2)):
        m.box((a+b)/2, 17.9, 8.55, b-a, 4, .16, SHADE)
        if m.detail:
            m.box((a+b)/2, 13.1, 4.5, b-a, 5.4, .16, SHADE)
            for z in (9.2, 9.7):
                m.beam((a, 19.8, z), (b, 19.8, z), .04, STEEL, 4)
    # Boilers 5 and 6 keep their pale casings.
    for a, b, tail in ((10.3, 17.2, 19.6), (25.6, 33, 22.5)):
        m.box((a+b)/2, 12.95, BASE, b-a, 6.1, 9.85-BASE, "d2d5d1", top=PALE, bottom=False)
        m.box((a+b)/2, (16.3+tail)/2, BASE, b-a-.6, tail-16.3, (10.6 if tail > 20 else 10.4)-BASE,
              "d2d5d1", top=PALE, bottom=False)
        if m.detail:
            for z in (2.6, 5.1, 7.6):
                m.box((a+b)/2, 12.95, z, b-a+.12, 6.2, .12, SHADE, top=False, bottom=False)
    # Upper steam drums and the looped feed pipes below them.
    for x in (-15.9, -1, 14.4, 29.8):
        drum(m, x-3.2, x+3.2, 17.4, 13.35, .85)
        m.box(x, 17.4, 12.3, 5, .5, .3, SHADE, bottom=False)
        if m.detail:
            for d in (-2.4, 2.4):
                m.rail([(x+d, 17.4, 12.6), (x+d, 20.6, 11.6), (x+d, 20.9, 7.5), (x+d, 19.9, 6.9)], .16, WHITE, 6)


def boiler_nine(m):
    # Two-storey plinth and its lower west annex.
    m.box(-32.05, 18.45, BASE, 13.7, 20.3, 6.62-BASE, SMOOTH, top=PALE, bottom=False)
    m.box(-41.4, 21.1, BASE, 5, 13.9, 4.6-BASE, SMOOTH, top=PALE, bottom=False)
    m.box(-23.3, 21.6, BASE, 3.8, 3.2, 7-BASE, SMOOTH, top=PALE, bottom=False)
    n = m.wall((-25.2, 28.6), (-38.9, 28.6))
    for i in range(4):
        opening(n, 1.9+i*3.3, .4, 2.7, 3.2, i in (0, 2), 2, 3, mullion=False)
    w = m.wall((-43.9, 28.05), (-43.9, 14.15))
    for i in range(3):
        opening(w, 2.7+i*4.2, 1.2, 1.7, 1.5, i == 1, 3, 2, mullion=False)
    # Hanging boiler structure: tall south frame, lower north frame.
    xs, floor = (-38.5, -32.3, -25.9), 6.62
    for x in xs:
        for y, top in ((8.9, 22.15), (14.6, 22.15), (20.6, 22.15), (27.8, 18.25)):
            foot = 10.25 if y < 9 else floor
            m.box(x, y, foot, .46, .46, top-foot, STEEL, bottom=False)
        for z in (10.3, 14.1, 18.2, 22.05):
            m.beam((x, 8.9, z), (x, 20.6, z), .19, STEEL, 4)
        for z in (10.3, 18.15):
            m.beam((x, 20.6, z), (x, 27.8, z), .17, STEEL, 4)
    for y, levels in ((8.9, (14.1, 18.2, 22.05)), (14.6, (22.05,)), (20.6, (10.3, 14.1, 18.2, 22.05)), (27.8, (10.3, 18.15))):
        for z in levels:
            m.beam((xs[0], y, z), (xs[2], y, z), .19, STEEL, 4)
    # Large braces stay in the overview because they read as open steel.
    for x in (xs[0], xs[2]):
        for a, b, z0, z1 in ((8.9, 14.6, 14.1, 18.2), (20.6, 14.6, 14.1, 18.2), (14.6, 8.9, 18.2, 22), (14.6, 20.6, 18.2, 22), (20.6, 27.8, 10.3, 18.1)):
            m.beam((x, a, z0), (x, b, z1), .13, STEEL, 4)
    for a, b in ((xs[0], xs[1]), (xs[2], xs[1])):
        m.beam((a, 8.9, 18.2), (b, 8.9, 22), .13, STEEL, 4)
        m.beam((a, 27.8, 10.3), (b, 27.8, 18.1), .13, STEEL, 4)
    # Decks, retained casing and new plant.
    m.box(-32.2, 14.75, 14.0, 12.4, 11.5, .18, SHADE)
    m.box(-32.8, 15.2, 16.4, 6.8, 10.2, 3.55, "cfd3d0", top=PALE)
    m.box(-32.3, 23.6, 10.4, 5.6, 5.8, 5, "cfd3d0", top=PALE)
    m.box(-36.9, 14.6, 14.18, 1.7, 7.5, 1.8, SHADE, top=PALE, bottom=False)
    drum(m, -33, -27.4, 14.5, 22.55, .38)
    m.beam((-27.4, 13.2, 23.95), (-27.4, 18, 23.95), .42, WHITE, 8)
    m.beam((-27.4, 15.6, 22.1), (-27.4, 15.6, 23.95), .2, STEEL, 4)
    # Steam main turning into the turbine hall.
    m.rail([(-38.9, 9.5, 12.2), (-38.9, 8.4, 14.7), (-38.9, 3.6, 14.8), (-38.9, 2.4, 13.6), (-38.9, 1.7, 13.4)], .32, WHITE, 8 if m.detail else 5)
    for x, y in ((-36.4, 11), (-34.6, 17.5), (-29.6, 11.6), (-28, 18.4)):
        m.beam((x, y, 6.62), (x, y, 14.1), .42, DUCT, 8 if m.detail else 5)
    if m.detail:
        m.box(-32.2, 14.75, 10.3, 12.4, 11.5, .14, SHADE)
        for z in (15.1, 11.3):
            for a, b in (((-38.7, 8.8), (-38.7, 20.7)), ((-38.7, 20.8), (-25.8, 20.8)), ((-25.7, 20.7), (-25.7, 8.8))):
                m.beam((*a, z), (*b, z), .05, STEEL, 4)
        for i in range(10):
            m.box(-36.24, 10.6+i, 16.45, .1, .16, 3.4, SHADE, bottom=False)


def stacks(m):
    for i, (x, y, h, r) in enumerate(STACKS):
        n = 20 if m.detail else 12
        m.column(x, y, BASE, r+.75, .75-BASE, SMOOTH, 8, phase=pi/8)
        m.column(x, y, .75, r, h-1.05, WHITE, n, cap=False)
        m.column(x, y, h-.3, r+.15, .3, STEEL, n, cap="474d4e")
        if m.detail:
            for k in range(1, int(h/3.1)):
                m.column(x, y, k*3.1, r+.025, .08, SHADE, n, cap=False)
        # Small colour washes reproduce the present courtyard lighting.
        m.light(x, y+r+.8, 3.5, 8, ("6f9dff", "ffe9d2", "ff7a72", "ffe9d2", "6f9dff")[i])
        if not i:
            continue
        # Tapered breeching drops to the induced-draft fan.
        a, b, e, f = (y-1.05, 6.6), (24.9, 2.6), (24.9, 1), (y-1.05, 3.1)
        for side in (-1, 1):
            q = [(x+side*.85, *p) for p in (a, b, e, f)]
            m.quad(*(q if side < 0 else q[::-1]), WHITE)
        for p, q in ((a, b), (b, e), (e, f)):
            m.quad((x-.85, *q), (x+.85, *q), (x+.85, *p), (x-.85, *p), WHITE)
        m.box(x, 24.5, BASE, 5, 1.6, .5-BASE, SMOOTH, bottom=False)
        drum(m, x-2.5, x+2.5, 24.5, 1.55, 1)


def mast(m):
    """The guyed microwave tower on the hall roof, with two whip aerials."""
    x, y, z, top = -12.3, -9.9, 15.6, 39.7
    grey, r = "8f9797", .42
    if m.detail:
        legs = [(x+r*cos(2*pi*i/3), y+r*sin(2*pi*i/3)) for i in range(3)]
        for a, b in zip(legs, legs[1:]+legs[:1]):
            m.beam((*a, z-.3), (*a, top), .07, grey, 4)
            for k in range(16):
                q = z+(top-z)*k/16
                m.beam((*(a if k % 2 else b), q), (*(b if k % 2 else a), q+(top-z)/16), .035, grey, 3)
    else:
        m.beam((x, y, z-.3), (x, y, top), .27, grey, 4)
    m.beam((x, y-1.45, 39.2), (x, y+1.45, 39.2), .1, grey, 4)
    m.beam((x, y, top), (x, y, 41.4), .06, grey, 4)
    for d in (-1.4, 1.4):
        m.beam((x, y+d, 38.7), (x, y+d, 43.45), .06, grey, 4)
    for a, b in ((-25, -20.4), (-25, 1), (4, -9.6)):
        m.wire((x, y, 38), (a, b, 15), .025, grey)
    if m.detail:
        m.light(x, y, 39.9, 1.2, "ff5a4c", True)


def grounds(m):
    # Raised west terrace. Its street front stands clear of the hall.
    x0, x1 = -47.4, -42.8
    m.box((x0+x1)/2, -9.0, BASE, x1-x0, 41.8, .28-BASE, SMOOTH, top="cfcbc0", bottom=False)
    for y, d in ((-23.75, 12.3), (5.35, 13.1)):
        m.box(x0+.55, y, .28, 1.1, d, .95, SMOOTH, top=leaf("75915c"), bottom=False)
    m.box(x0+.15, -9.4, .28, .3, 16.4, .95, SMOOTH, bottom=False)
    # Columnar cypresses along the promenade, at surveyed crowns.
    for x, h in ((-37.2, 3), (-32.1, 5.2), (-16.7, 2.9), (-11.7, 5.8), (-7.1, 12), (-1.3, 3.2),
                 (3.6, 3.2), (8.2, 2.9), (13.9, 2.9), (28.9, 2.9), (33.9, 2.9)):
        r = .55 if h < 9 else .85
        m.lathe(x, -34.1, [(r*.7, -1.3), (r, h*.3), (r*.72, h*.7), (.05, h)], leaf("4d6f4c"), 7 if m.detail else 5)
    # Courtyard and grove trees at surveyed crowns, clear of the stacks.
    for x, y, h in ((-23.3, 30.4, 6.6), (-23.4, 38.8, 6.2), (-22.6, 34.9, 6), (-16.9, 38.9, 5.2), (-16.6, 34.7, 5.1),
                    (-11.3, 30.6, 5.1), (-11.2, 34.7, 5.6), (-10.1, 40.2, 4.9), (-5.6, 28.6, 6), (2.3, 28.9, 7),
                    (10, 29.2, 6.6), (17.3, 28.9, 6.7), (24.9, 29.2, 6.8), (32.4, 29.6, 6.6)):
        m.tree(x, y, 0, h, "oak")


def build(m):
    hall(m)
    offices(m)
    rear(m)
    boiler_yard(m)
    boiler_nine(m)
    stacks(m)
    mast(m)
    grounds(m)
