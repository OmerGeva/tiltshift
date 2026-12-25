"""Beaver Stadium, as surveyed on 28 March 2019.

Local +Y runs up the field toward the north-west end and +X toward the
suite side. Zero is the playing surface. Radii, tier breaks and heights are
fitted to the USGS returns. Bays, frames and glazing are drawn by eye.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import (along, ashlar, display, glass, lit, metal, rectangle,
                 seats, turf, warm, window)

PLACE = dict(name="Beaver Stadium", at=[-77.85612523, 40.81220902], angle=44.81,
             group="attraction", view=[2, 0, 12, 17.12, 49, 78], detail=110,
             anchor=[0, 0, 62], replace=[], clear=[[0, -2, 222, 276]])

ALUMINUM = "d3d6d6"
BENCH = "c3c1b9"
NAVY = "2f4675"
STEEL = metal("b4bbc0")
WHITE = "e4e5e2"
TAN = "d0bd9c"
SHADE = "6d6e6d"
STONE = ashlar("cbb78f")
ROOF = "4a4e53"
PANE = glass("34485a")


def polar(*items):
    return [(r*cos(radians(a)), r*sin(radians(a))) for a, r in items]


def lerp(a, b, t):
    return [along(p, q, t) for p, q in zip(a, b)]


def heights(z, n):
    return list(z) if isinstance(z, (list, tuple)) else [z]*n


def deck(m, near, far, za, zb, tint, below=None):
    """A raked or flat strip. Both edges run counterclockwise in plan."""
    za, zb = heights(za, len(near)), heights(zb, len(near))
    for i in range(len(near)-1):
        a, b = (*near[i], za[i]), (*near[i+1], za[i+1])
        c, d = (*far[i], zb[i]), (*far[i+1], zb[i+1])
        m.quad(b, a, c, d, tint)
        if below:
            m.quad(*[(x, y, z-1.1) for x, y, z in (a, b, d, c)], below)


def screen(m, path, z, top, tint, inward=False):
    """A curved wall over a counterclockwise path."""
    z, top = heights(z, len(path)), heights(top, len(path))
    for i in range(len(path)-1):
        j, k = (i+1, i) if inward else (i, i+1)
        m.quad((*path[j], z[j]), (*path[k], z[k]), (*path[k], top[k]), (*path[j], top[j]), tint)


def stand(m, near, far, za, zb, tint):
    """One true rake at both scales. The seat paint draws the bench rows."""
    deck(m, near, far, za, zb, seats(tint))


def on(near, far, za, zb, i, u, t):
    """Point on a stand. i+u runs along the row and t up the rake."""
    za, zb = heights(za, len(near)), heights(zb, len(near))
    p = along(along(near[i], near[i+1], u), along(far[i], far[i+1], u), t)
    a, b = za[i]+(za[i+1]-za[i])*u, zb[i]+(zb[i+1]-zb[i])*u
    return (*p, a+(b-a)*t)


def patch(m, face, i, u, w, s, t, tint, up=.26):
    """A flat patch on a stand, w metres wide."""
    near, far, za, zb = face
    k = w/2/max(1, hypot(near[i+1][0]-near[i][0], near[i+1][1]-near[i][1]))
    def p(v, h):
        x, y, z = on(near, far, za, zb, i, v, h)
        return x, y, z+up
    m.quad(p(u+k, s), p(u-k, s), p(u-k, t), p(u+k, t), tint)


def lampbank(m, x, y, z, w, h, angle, columns, r=22):
    """A blank floodlight rack. The bulbs face local -Y before turning."""
    m.box(x, y, z, w, .7, h, "7b858b", angle)
    nx, ny = sin(angle), -cos(angle)
    c, d = cos(angle), sin(angle)
    face = m.wall((x-w/2*c+nx*.35, y-w/2*d+ny*.35), (x+w/2*c+nx*.35, y+w/2*d+ny*.35))
    for i in range(columns):
        face.panel((i+.5)*w/columns, z+h*.2, w/columns*.66, h*.6, lit("fff4d8"), .06)
    m.light(x+nx, y+ny, z+h/2, r, "fff2d2", True)


def mast(m, x, y, z, top):
    """Freestanding two-legged corner light mast."""
    a = atan2(y, x)-pi/2
    c, s = cos(a), sin(a)
    for k in (-.8, .8):
        m.box(x+k*c, y+k*s, z, .42, .5, top-z, WHITE, a)
    if m.detail:
        for j in range(int((top-z-5)/5)):
            m.box(x, y, z+2.5+j*5, 1.3, .3, .3, WHITE, a)
    for j in range(3):
        lampbank(m, x, y, top-4.6+j*1.6, 4.6, 1.2, a, 4, 18 if j == 1 else 6)


def pennant(m, x, y, z, top):
    m.column(x, y, z, .13, top-z, WHITE, 5)
    for a, b in (((x, y), (x+2.7, y+.8)), ((x+2.7, y+.8), (x, y))):
        m.quad((*a, top-1.9), (*b, top-1.9), (*b, top-.2), (*a, top-.2), NAVY)


def gridiron(m, field):
    z = .34
    m.cap(field, z, turf("517f42"))
    for j in range(10):
        m.cap(rectangle(0, -1.9+(j-4.5)*9.144, 48.77, 9.144), z+.05,
              turf("5b8d49" if j % 2 else "528342"))
    line = "f2f2e8"
    for s in (-1, 1):
        m.cap(rectangle(0, -1.9+s*50.292, 48.77, 9.144), z+.05, turf("41703a"))
        m.cap(rectangle(s*24.9, -1.9, 1, 111.6), z+.1, line)
        m.cap(rectangle(0, -1.9+s*55.3, 48.8, 1), z+.1, line)
        y = -1.9+s*56.4
        m.column(0, y, z, .22, 3.05, "e8c33e", 6)
        m.beam((-2.82, y-s*1.5, 3.4), (2.82, y-s*1.5, 3.4), .13, "e8c33e", 4)
        m.beam((0, y, 3.3), (0, y-s*1.5, 3.4), .13, "e8c33e", 4)
        for k in (-2.82, 2.82):
            m.beam((k, y-s*1.5, 3.4), (k, y-s*1.5, 12.5), .11, "e8c33e", 4)
    for j in range(-10, 11):
        m.cap(rectangle(0, -1.9+j*4.572, 48.8, .3), z+.1, line)
    if m.detail:
        for j in range(-48, 49, 2):
            if j % 5:
                for s in (-3.05, 3.05):
                    m.cap(rectangle(s, -1.9+j*.9144, .7, .16), z+.1, line)


def lower_bowl(m):
    """Continuous bench bowl from the field wall to the main concourse."""
    half = [((30.5, -50), (68, -50)), ((34, -25), (70, -25)), ((35, 0), (70.6, 0)),
            ((34, 25), (70, 25)), ((30.5, 50), (68, 50)), ((29.5, 58), (65.5, 65)),
            ((26.5, 65), (53, 92)), ((14, 66), (30, 107))]
    south = [((14, -66), (30, -103)), ((27, -65.5), (48, -93)), ((29.5, -58), (65, -68))]
    right = south+half
    ring = right+[((-a, b), (-c, d)) for (a, b), (c, d) in right[::-1]]
    near, far = [p for p, q in ring], [q for p, q in ring]
    near.append(near[0]); far.append(far[0])
    gridiron(m, near[:-1])
    screen(m, near, .1, 1.0, STONE, True)
    # The returns dip below a straight rake, most of all at the north end.
    mid = lerp(near, far, .5)
    dip = [5.7 if y > 75 else 6.4 for x, y in mid]
    stand(m, near, mid, 1.0, dip, BENCH)
    stand(m, mid, far, dip, 13.4, BENCH)
    screen(m, far, -6, 13.7, SHADE)
    lower, upper = (near, mid, 1.0, dip), (mid, far, dip, 13.4)
    for i in range(len(near)-1):
        if m.detail:
            long = hypot(far[i+1][0]-far[i][0], far[i+1][1]-far[i][1])
            for k in range(round(long/9)):
                for face in (lower, upper):
                    patch(m, face, i, (k+.5)/round(long/9), .8, 0, 1, "a19f97", .09)
        # Dark mouths of the field level stairs.
        if i != len(near)-2 and i % 2 == 0:
            patch(m, lower, i, .5, 2.1, .16, .4, "3c4143")
    i = len(near)-2
    patch(m, lower, i, .5, 6.6, 0, .48, "2d3236", .3)
    for x in (-3.8, 3.8):
        m.box(x, -70.6, .3, .9, 9.6, 5.1, STONE)
    m.box(0, -75.4, 4.2, 8.5, .8, 1.6, STONE)
    for s in (-1, 1):
        for y in (-9.6, -3.2, 3.2, 9.6):
            x = s*51.5
            m.quad(*[(x+s*u, y+v, 6.4+7*max(u-1.4, 0)/17.8-5.4*max(1.4-u, 0)/17.6+.4) for u, v in
                     ((-2.6, s*2.6), (-2.6, -s*2.6), (2.6, -s*2.6), (2.6, s*2.6))], seats(NAVY))


def side_stand(m, s):
    """Upper sideline deck on its open steel frame."""
    if s > 0:
        near = [(69.6, -66), (73, -38), (74, 0), (73, 35), (70, 63.5)]
        far = [(99, -71.5), (100.6, -38), (101.6, 0), (100.6, 35), (96.6, 66)]
        zb = [25, 25.4, 25.6, 25.4, 24.6]
    else:
        near = [(-70, 63), (-73, 35), (-74, 0), (-73, -38), (-69.5, -65.5)]
        far = [(-94, 66), (-98, 35), (-99.6, 0), (-98, -38), (-93, -70)]
        zb = [23.8, 24.5, 24.8, 24.5, 23.8]
    stand(m, near, far, 14.1, zb, ALUMINUM)
    deck(m, [(p[0]-s*4, p[1]) for p in near], near, 13.75, 13.75, "b5b0a5")
    screen(m, near, 13.7, 14.1, TAN, True)
    deck(m, far, near, [z-1.4 for z in zb], 12.6, "8d9294")
    screen(m, far, [z-1.4 for z in zb], [z+1 for z in zb], WHITE)
    for i, flip in ((0, False), (-1, True)):
        p = [(*near[i], 12.6), (*far[i], zb[i]-1.4), (*far[i], zb[i]+1), (*near[i], 15.2)]
        m.quad(*(p[::-1] if flip else p), WHITE)
    face = near, far, 14.1, zb
    for i, u in enumerate((.55, .5, .55, .5) if s > 0 else (.55, .55, .55, .4)):
        patch(m, face, i, u, 2.4, .1, .28, "3c4143")
    if m.detail:
        for i in range(4):
            for k in range(3):
                patch(m, face, i, (k+.5)/3, .85, 0, 1, "a9adac", .09)
    # Raker frames under the overhang.
    n = 9 if m.detail else 6
    for k in range(n):
        q = k/(n-1)*4
        i = min(int(q), 3)
        a, b = along(near[i], near[i+1], q-i), along(far[i], far[i+1], q-i)
        top = zb[i]+(zb[i+1]-zb[i])*(q-i)-1.5
        foot = along(a, b, .8)
        m.box(*foot, -1.8, .75, .75, 1.8+13+(top-12.6)*.8-.6, STEEL, bottom=False, top=False)
        if m.detail:
            m.beam((*along(a, b, .1), 1), (*b, top), .3, STEEL, 4)
            m.beam((*along(a, b, .12), 13), (*foot, 6.6), .22, STEEL, 4)
    mid = lerp(near, far, .82)
    deck(m, near, mid, 6.8, 6.8, "aaa89f", "85867f")
    screen(m, mid, 5.7, 7.9, TAN)


def suites(m):
    """Three glazed suite floors riding above the east stand."""
    plan = [(98.4, -62), (121, -62), (124.2, -45), (125, -15), (125, 15), (124, 45), (121.4, 58),
            (97.6, 58), (100.2, 30), (100.8, 0), (100.2, -32)]
    shell = metal("d6dadb")
    m.prism(plan, 27, 44, shell, cap=ROOF)
    m.cap(plan[::-1], 27, "81878a")
    for ring in ([(98.4, -74), (118, -74), (121, -62), (98.4, -62)],
                 [(97.6, 58), (121.4, 58), (117.8, 71), (96.6, 71)]):
        m.prism(ring, 27, 39.8, shell, cap="b7b9b8")
        m.cap(ring[::-1], 27, "81878a")
        # Open terraces at each end of the suite floors.
        w = m.wall(*(ring[:2] if ring[0][1] < 0 else ring[2:]))
        for z in (28.6, 33.5):
            w.panel(w.length/2, z, w.length-1.6, 3.3, "4c5559", .06)
            if m.detail:
                w.panel(w.length/2, z, w.length-1.6, 1, metal("b9c4ca"), .12)
    front = [(96.6, 71), (97.6, 58), (100.2, 30), (100.8, 0), (100.2, -32), (98.4, -62), (98.4, -74)]
    for i, (a, b) in enumerate(zip(front, front[1:])):
        w = m.wall(a, b)
        bays = max(2, round(w.length/4))
        for f, z in enumerate((28.2, 32, 35.8)):
            w.panel(w.length/2, z, w.length-.7, 2.7, PANE, .07)
            for k in range(bays):
                x = (k+.5)*w.length/bays
                if (k*7+i*5+f*3) % 11 in (0, 4):
                    w.panel(x, z+.25, w.length/bays*.72, 2.1, window("6b6250"), .13)
                elif m.detail and k:
                    w.panel(k*w.length/bays, z, .22, 2.7, shell, .15)
    # Translucent wind screens and tall steel frame facing the street.
    back = [(121, -62), (124.2, -45), (125, -15), (125, 15), (124, 45), (121.4, 58)]
    for i, (a, b) in enumerate(zip(back, back[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 29.5, w.length-.8, 11.5, glass("93a4ad") if i % 2 else metal("c0c8cb"), .07)
        if m.detail:
            for k in range(1, round(w.length/6)):
                w.panel(k*w.length/round(w.length/6), 29.5, .16, 11.5, "e1e5e5", .12)
        n = max(1, round(w.length/10))
        for k in range(n):
            x, y = w.xy(w.length*(k+.5)/n, -1.2)
            m.box(x, y, -2.4, .8, .8, 29.4, STEEL, bottom=False, top=False)
            if m.detail:
                m.beam((x-13, y, 5), (x, y, 27), .38, STEEL, 4)
            if m.detail:
                m.beam((x-13, y, 14), (x, y, 14), .28, STEEL, 4)
                m.beam((x-13, y, 22), (x, y, 22), .28, STEEL, 4)
    m.prism([(103.5, -56), (107, -56), (108.5, 0), (106.5, 50), (103, 50)], 4, 27, "7c8385", cap=False)
    # Pale stair towers, each a little above the flat roof.
    for y, top in ((-61.6, 47.7), (54.4, 48.4)):
        m.box(118.2, y, -2.6, 11.4, 10.4, top+2.6, "dcd8cd", bottom=False, top="8d9090")
        side = -1 if y < 0 else 1
        m.box(124, y-side*3, 5.5, .5, 3.6, 38, glass("5387a8"))
        m.box(116.5, y+side*5.2, 5.5, 7, .5, 38, glass("5387a8"))
        if m.detail:
            for j in range(1, 9, 2):
                m.box(124.05, y-side*3, 5.5+j*4.2, .55, 3.7, .2, WHITE)
                m.box(116.5, y+side*5.25, 5.5+j*4.2, 7.1, .55, .2, WHITE)
    m.column(116, -59, 47.7, .12, 4.1, STEEL, 4)
    m.box(118, -57.5, 47.7, 4, 2.2, 1.2, "a3a8a9")
    for y in (-51, 47.3):
        for x in (103.9, 107.6, 111.3):
            m.box(x, y, 44, 2.3, 10.8, 3.2, "c5cccb", bottom=False)
            if m.detail:
                for k in (-2.7, 2.7):
                    m.column(x, y+k, 47.2, .85, .12, "777f80", 6)
    m.box(103.6, 0, 44, 1.5, 66, .7, "7a7e80", bottom=False)
    m.box(110.5, -3.5, -2.4, 14, 125, 7.8, STONE, bottom=False, top="b3ab9b")
    for y, w in ((-56, 10), (-18, 7), (18, 7), (45, 10)):
        m.box(117.7, y, -2.2, .5, w, 5, glass("41586a"))
        m.box(119, y, 3, 3.6, w+1.6, .55, TAN)
        m.box(118.02, y+w*.22, -1.2, .12, w*.24, 2.2, warm("6d6048"))


def press_box(m):
    """The original west press box, wings and its two roof light towers."""
    m.box(-102.4, -2.2, 25, 7.4, 77.5, 9.9, metal("dcdfdf"), top="a9adad")
    m.box(-102.4, -2.2, 34.9, 7.8, 78, .45, WHITE, bottom=False)
    w = m.wall((-98.7, 36.5), (-98.7, -41))
    wing = 17.5
    for k, x in enumerate((wing/2, w.length-wing/2)):
        w.box(x, 25, wing, 1.4, 9.9, metal("dcdfdf"), .5)
        for j, z in enumerate((28.4, 31.5)):
            w.panel(x, z, wing-1, 2.8, PANE, 1.27)
            w.panel(x-3+j*5-k*2, z+.3, 2.3, 2.2, window("70654f"), 1.34)
        if m.detail:
            for j in range(1, 6):
                w.panel(x-wing/2+j*wing/6, 28.4, .25, 5.9, WHITE, 1.4)
    for f, z in enumerate((26.6, 29.2, 32)):
        w.panel(w.length/2, z, w.length-2*wing-1, 1.5, PANE, .07)
        for j in range(12):
            x = wing+(j+.5)*(w.length-2*wing)/12
            if (j*5+f*4) % 9 in (1, 6):
                w.panel(x, z+.15, 2.4, 1.2, window("70654f"), .13)
            elif m.detail:
                w.panel(x, z, .3, 1.5, WHITE, .13)
    for y in (-35, -24, -13, -2, 9, 20, 31):
        m.beam((-110.8, y, -.8), (-106.2, y, 33.5), .42, STEEL, 4)
        if m.detail:
            m.beam((-109, y, 13), (-94, y, 22), .25, STEEL, 4)
            if y < 31:
                for z in (14.3,):
                    x = -110.8+4.6*z/33.5
                    m.beam((x, y, z), (x, y+11, z), .22, STEEL, 4)
    for y in (-8, 19.6):
        m.box(-107.6, y, -.8, 4, 4, 36, "c9c9c3", bottom=False, top="8d9090")
    m.box(-102.8, -2, 35.3, 4, 9, 2, "a3a8a9", bottom=False)
    for y in (-29.8, 25):
        for k in (-2.6, 2.6):
            m.box(-100.7, y+k, 35.3, .5, .5, 11, STEEL, bottom=False)
            m.beam((-104.8, y+k, 35.3), (-100.7, y+k, 41), .18, STEEL, 4)
        for z in (35.5, 39.2):
            m.beam((-100.7, y-2.6, z), (-100.7, y+2.6, z+3.6), .15, STEEL, 3)
            if m.detail:
                m.beam((-100.7, y+2.6, z), (-100.7, y-2.6, z+3.6), .15, STEEL, 3)
        for j in range(3):
            lampbank(m, -100.2, y, 42.9+j*1.4, 11, 1.2, pi/2, 8, 30 if j == 1 else 5)
    # Low service roof and the limestone gate wall beside the west lots.
    m.box(-103, -52, -.8, 10, 26, 4.7, STONE, bottom=False, top=ROOF)
    gate = [(-107.5, 67), (-111.5, 45), (-114.4, 18), (-114.8, 0), (-114.2, -22), (-111.8, -48), (-107, -72)]
    stand_edge = [(-88, -70), (-92, -38), (-92, 0), (-92, 35), (-88, 65)]
    with m.drape():
        m.cap(gate+stand_edge, .07, "bdb8ac")
    for a, b in zip(gate, gate[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, -.9, w.length, 1.3, 5.9, STONE, 0, TAN)
        for k in range(2):
            x = w.length*(k+.5)/2
            w.panel(x, -.5, 6, 3.6, "465055", .7)
            w.panel(x, 3.4, 6.6, .5, NAVY, .75)


def board(m, x, y, z, top, w, d, sign, rods):
    """Unlettered video board. sign points from the board to the field."""
    m.box(x, y, z, w, d, top-z, "363c43", top="555b60")
    if sign < 0:
        face = m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
    else:
        face = m.wall((x+w/2, y+d/2), (x-w/2, y+d/2))
    face.panel(w/2, z+2.3, w*.74, top-z-3.5, display("47688f"), .1)
    for s in (-1, 1):
        face.panel(w/2+s*w*.437, z+2.3, w*.085, top-z-3.5, NAVY, .1)
    for k in (-.47, 0, .47):
        m.column(x+k*w, y, top, .1, rods-top, STEEL, 4)
    if m.detail:
        for k in range(5):
            m.box(x+(k-2)*w/5, y, top, 1.3, 1.3, .55, "7b8287", bottom=False)


def south_deck(m):
    """Club tier and steep navy upper deck, closed by a suite level."""
    club = [(-56.5, -80.6), *polar((240, 99), (246, 99.5), (258, 97.2), (270, 95), (282, 97.2),
                                   (294, 99.5), (300, 99)), (56.5, -80.6)]
    rear = [(-62.5, -85.2), *polar((240, 109), (246, 110), (258, 107.3), (270, 105.5), (282, 107.3),
                                   (294, 110), (300, 109)), (62.5, -85.2)]
    back = [(-82.5, -100.2), *polar((240, 134), (246, 135), (258, 132), (270, 130.5), (282, 132),
                                    (294, 135), (300, 134)), (82.5, -100.2)]
    zb = [44.4, 44.7, 44.9, 45, 45, 45, 44.9, 44.7, 44.4]
    stand(m, club, rear, 17.2, 20.9, NAVY)
    screen(m, club, 14.6, 17.2, TAN, True)
    stand(m, rear, back, 30, zb, NAVY)
    screen(m, rear, 28.4, 30.9, TAN, True)
    deck(m, rear, club, 14.6, 14.6, "8d8f8c")
    inner = lerp(rear, back, .12)
    screen(m, inner, 20.9, 29.6, PANE, True)
    deck(m, rear, inner, 20.9, 20.9, "aaa89f")
    for i in range(8):
        w = m.wall(inner[i+1], inner[i])
        n = max(2, round(w.length/3.6))
        for k in range(n):
            for f, z in enumerate((21.8, 25.2)):
                if (k*5+i*3+f*4) % 9 in (0, 5):
                    w.panel(w.length*(k+.5)/n, z, w.length/n*.7, 2.1, window("70654f"), .08)
        if m.detail:
            w.panel(w.length/2, 24.4, w.length, .45, WHITE, .1)
    # Underside, stiffened by exposed rakers.
    deck(m, back, rear, [z-1.8 for z in zb], 28.4, "9da2a2")
    screen(m, back, [z-1.8 for z in zb], [z+1.1 for z in zb], metal("626d78"))
    screen(m, back, [z-1.8 for z in zb], [z+1.1 for z in zb], metal("626d78"), True)
    for i, flip in ((0, False), (-1, True)):
        for p in ([(*rear[i], 28.4), (*back[i], zb[i]-1.8), (*back[i], zb[i]+1.1), (*rear[i], 31.2)],
                  [(*club[i], 14.6), (*rear[i], 14.6), (*rear[i], 22), (*club[i], 18.2)]):
            m.quad(*(p[::-1] if flip else p), WHITE)
    for face, count, a, b, tint in (((club, rear, 17.2, 20.9), 1, .45, .95, "3c4143"),
                                    ((rear, back, 30, zb), 1, .16, .36, "b7a98c")):
        for i in range(8):
            patch(m, face, i, .5, 2.3, a, b, tint)
            if m.detail:
                for u in (.02, .35, .68):
                    patch(m, face, i, u, .75, 0, 1, "8d9ab2", .09)
    # Solid club core with tan concourse balconies wrapping around the street.
    core = lerp(rear, back, .42)
    walk = lerp(rear, back, .62)
    screen(m, core, 5, 36, glass("56666f"))
    screen(m, core, -1.6, 5.2, STONE)
    for z in (13.3, 21):
        deck(m, core, walk, z, z, "b1aa9c", "8f8d86")
        screen(m, walk, z-1.1, z+1.5, TAN)
    n = 11 if m.detail else 9
    for k in range(n):
        q = k/(n-1)*8
        i = min(int(q), 7)
        a, b = along(core[i], core[i+1], q-i), along(back[i], back[i+1], q-i)
        c = along(walk[i], walk[i+1], q-i)
        m.beam((*a, -1), (*along(a, b, .62), 38.6), .42, STEEL, 4)
        if m.detail:
            m.beam((*a, 22), (*b, 43), .34, STEEL, 4)
            m.box(*c, -1.8, .6, .6, 22, STEEL, bottom=False, top=False)
    for x in (-38.5, -51, -62, -73, 38, 47.5, 67, 77):
        i = min(range(9), key=lambda k: abs(back[k][0]-x))
        j = min(max(i+(1 if back[i][0] < x else -1), 0), 8)
        t = (x-back[i][0])/(back[j][0]-back[i][0])
        x, y = along(back[i], back[j], t)
        m.column(x, y+.3, 44, .1, 2.1, WHITE, 4)
    board(m, .5, -128.4, 44, 59.2, 49.4, 6.4, 1, 61.8)
    for x in (-20, -7, 8, 21):
        m.beam((x, -121, 31), (x, -130, 45), .45, STEEL, 4)
    pennant(m, -32.6, -130.4, 44, 53.5)
    pennant(m, 33.2, -129.8, 44, 54.4)
    for x in (-82.6, 82.4):
        m.column(x, -100.7, 44, .16, 6.2 if x < 0 else 2.2, STEEL, 5)
    # Ramp block at the west end and the narrower elevator stair to the east.
    ramp = [(-91.5, -109.5), (-71.5, -128), (-52, -139), (-48.4, -127.6), (-66, -115.4), (-80.5, -101.2)]
    m.prism([along(p, (-70, -120), .16) for p in ramp], -.8, 31, SHADE, cap=False)
    for z in (6.4, 12.9, 19.4, 25.9, 30.4):
        m.prism(ramp, z-1, z+1.6, TAN, cap="b3ab9b")
        if m.detail:
            m.cap(ramp[::-1], z-1, "8f8d86")
    for p in ramp[:4]:
        m.box(*along(p, (-70, -120), .06), -1, 1.1, 1.1, 31, WHITE, bottom=False, top=False)
    m.prism(rectangle(83.5, -107.5, 15, 8, radians(-45)), -1.6, 37, SHADE, cap="8d9090")
    m.box(79.2, -103.2, -1.6, 4.4, 9, 41.4, "d9d5ca", radians(-45), bottom=False)
    for z in (6.4, 12.9, 19.4, 25.9, 32.4):
        m.box(84, -108, z-1, 15.5, 9, 2.4, TAN, radians(-45))


def north_deck(m):
    """Single upper horseshoe over the student end, wrapped by street ramps."""
    a = [(45, 73), *polar((60, 86), (66, 89), (78, 93), (90, 92), (102, 93), (114, 89), (120, 86)), (-46, 70)]
    c = [(69, 90.5), *polar((60, 117), (66, 120), (78, 122.4), (90, 120), (102, 122), (114, 120.4), (120, 118)),
         (-72.5, 85)]
    zc = [36, 35.6, 35.4, 35.2, 35, 35.2, 35.6, 35.8, 36]
    b, d = lerp(a, c, .25), lerp(a, c, .3)
    stand(m, a, b, 18.8, 21.3, ALUMINUM)
    deck(m, b, d, 21.3, 21.3, "a4a29b")
    screen(m, d, 21.3, 23.8, "b7b8b4", True)
    stand(m, d, c, 23.8, zc, ALUMINUM)
    screen(m, a, 16.4, 19.7, "3b4a68", True)
    deck(m, c, a, [z-1.6 for z in zc], 16.4, "969b9c")
    screen(m, c, [z-1.6 for z in zc], [z+1.1 for z in zc], TAN)
    screen(m, c, zc, [z+1.1 for z in zc], TAN, True)
    for i, flip in ((0, False), (-1, True)):
        p = [(*a[i], 16.4), (*c[i], zc[i]-1.6), (*c[i], zc[i]+1.1), (*a[i], 19.7)]
        m.quad(*(p[::-1] if flip else p), WHITE)
    for i in range(8):
        patch(m, (d, c, 23.8, zc), i, .5, 2.3, .1, .28, "3c4143")
        if m.detail:
            for u in (.02, .35, .68):
                patch(m, (d, c, 23.8, zc), i, u, .8, 0, 1, "a9adac", .09)
    board(m, -3.5, 122.8, 35.6, 50.8, 50, 6.4, -1, 52.9)
    # White steel legs carry the board clear of the deck.
    for x in (-18, 11):
        for u in (-3, 3):
            m.box(x+u, 127, -5.8, .75, .75, 46, WHITE, bottom=False, top=False)
            m.beam((x+u, 133, 14), (x+u, 126, 37), .36, WHITE, 4)
        if m.detail:
            for j in range(5):
                z = 13+j*4.8
                m.beam((x-3, 127, z), (x+3, 127, z+4.8), .2, WHITE, 4)
                m.beam((x+3, 127, z), (x-3, 127, z+4.8), .2, WHITE, 4)
    angles = (52, 60, 66, 72, 78, 84, 90, 96, 102, 108, 114, 120, 126, 131)
    radius = (131, 135, 137, 138, 139.5, 139, 138.5, 139, 140, 139.5, 137.5, 134, 131, 127)
    level = [20, 20, 19.5, 18, 17, 15.3, 13.8, 14, 16, 17, 18.4, 19.4, 20, 20]
    outer = polar(*zip(angles, radius))
    inner = polar(*zip(angles, [r-10.5 for r in radius]))
    core = polar(*zip(angles, [r-17 for r in radius]))
    screen(m, core, -6.5, 15, "77797a")
    for drop in (0, 6.4, 12.8):
        z = [q-drop for q in level]
        deck(m, inner, outer, z, z, "bcae97", "938f86")
        screen(m, outer, [q-1.1 for q in z], [q+1.1 for q in z], TAN if drop == 0 else WHITE)
        if m.detail:
            screen(m, outer, z, [q+1.1 for q in z], TAN, True)
    screen(m, inner, -6.5, .8, STONE)
    for i, p in enumerate(outer):
        if m.detail or i % 2 == 0:
            m.box(*along(p, (0, 0), .006), -7, .7, .7, level[i]+6, WHITE, bottom=False, top=False)
            rim = polar((angles[i], 118))[0]
            if 56 < angles[i] < 126:
                m.box(*rim, level[i]-1, .65, .65, 34-level[i]-1.5, WHITE, bottom=False, top=False)
                if m.detail:
                    m.beam((*rim, 20), (*polar((angles[i], 97))[0], 19), .3, WHITE, 4)
                    m.beam((*polar((angles[i], 125))[0], level[i]), (*rim, 33), .3, WHITE, 4)
    # Long grey concession roofs sit on the outer concourse.
    for spans in ((57, 68, 80), (100, 112, 124)):
        for s, t in zip(spans, spans[1:]):
            q = polar((s+.5, 121), (s+.5, 128), (t-.5, 128), (t-.5, 121))
            m.prism(q, 14, 23.4, metal("767e84"), cap="5c646b")


def corners(m):
    """Open concourse plazas and gates between the four grandstands."""
    for ring, wall in (([(65.5, 65), (81.5, 66.5), (77.5, 79), (69, 90.5), (51, 88)], 17),
                       ([(-65.5, 65), (-51, 88), (-72, 86), (-79, 77), (-83, 66.5)], 17),
                       ([(65, -68), (50, -90), (63, -86), (82, -97), (84.5, -86), (84.5, -72)], 0),
                       ([(-65, -68), (-84.5, -72), (-84.5, -86), (-82, -97), (-63, -86), (-50, -90)], 0)):
        m.prism(ring, 12.3, 13.72, TAN, cap="bdb19b")
        m.cap(ring[::-1], 12.3, "85847e")
        if wall:
            k = 1 if ring[0][0] > 0 else 2
            for p, q in ((ring[k], ring[k+1]), (ring[k+1], ring[k+2])):
                w = m.wall(p, q)
                w.box(w.length/2, 13.7, w.length, 4.2, 3.2, "bfc2bf", -2.2, "9da2a2")
        for p in ring:
            if hypot(*p) > 104:
                m.box(*along(p, (0, 0), .02), -3.5, 1, 1, 16, WHITE, bottom=False, top=False)
    for x, y, z, top in ((82.4, -83.8, -1.5, 38.5), (-82.5, -84.5, -.5, 38.5),
                         (72.6, 66.6, 13.7, 33.1), (-69.6, 72, 13.7, 33.1)):
        mast(m, x, y, z, top)


def build(m):
    lower_bowl(m)
    for s in (-1, 1):
        side_stand(m, s)
    suites(m)
    press_box(m)
    south_deck(m)
    north_deck(m)
    corners(m)
