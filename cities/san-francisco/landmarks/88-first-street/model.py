"""88 First Street, the Brandenstein Building. Local metres. See source.json.

+X faces First Street, -Y faces Mission Street. The low block to the west
and the strip to the north are the neighbours inside the same survey outline.
"""
from art import glass, metal, warm, window

PLACE = {'name': '88 First Street',
 'at': [-122.39791593, 37.78976488],
 'angle': 45,
 'group': 'building',
 'order': 94,
 'view': [0, 0, 12.5, 19.3, 52, 232],
 'detail': 60,
 'replace': [[[-15.4, 9.85], [9.97, 10.07], [11.15, 10.13], [11.22, -8.83],
              [-9.3, -8.83], [-9.32, -7.7], [-15.6, -7.6]]]}

X, Y = 9.275, 8.425           # half widths of the six-storey block
ROOF, CREST = 24.9, 26.2
BASE, BELT, RISE = 5.55, 6.15, 3.57
REVEAL = .3

# Bays as (start, width) along each street wall, read left to right outside.
MISSION = [(.9, 3.1), (4.8, 3.6), (9.2, 3.6), (13.6, 3.5)]
FIRST = [(1.35, 2.5), (4.65, 3.7), (9.15, 3.7), (13.65, 2.3)]
# Occupied rooms: floor, bay, third of the bay, warm lamp.
ROOMS_MISSION = {(0, 1, 0, 1), (0, 1, 1, 1), (1, 3, 2, 0), (2, 0, 1, 1), (3, 2, 0, 0),
                 (3, 2, 1, 0), (4, 3, 0, 1)}
ROOMS_FIRST = {(0, 2, 2, 0), (1, 1, 0, 1), (1, 1, 1, 1), (2, 3, 1, 0), (3, 0, 0, 1),
               (4, 2, 1, 1)}

STUCCO, PIER, STONE = 'c9bead', 'd2c8b8', 'ddd5c7'
SASH = 'e3ddd0'
PANE, SHOP = glass('3f5058'), glass('35444b')
IRON = metal('8f8a81')
GREY = metal('a9aba8')


def street_wall(m, a, b, bays, rooms, start, stop):
    """One loft facade. start and stop keep flat bands clear of the corner."""
    w = m.wall(a, b)

    def solid(s0, s1, z0, z1, tint, back=REVEAL, out=0.):
        w.box((s0+s1)/2, z0, s1-s0, back+out, z1-z0, tint, (out-back)/2)

    # Piers between bays. The first and last take the building corners.
    marks = [start] + [t for s, n in bays for t in (s, s+n)] + [stop]
    piers = list(zip(marks[::2], marks[1::2]))
    for i, (s0, s1) in enumerate(piers):
        solid(s0, s1, -2, BASE, STONE)
        solid(s0, s1, BELT, 23.6, PIER)
        if m.detail and 0 < i < len(piers)-1:
            solid(s0-.1, s1+.1, 22.95, 23.12, STONE, out=.1)
            solid(s0-.14, s1+.14, 23.3, 23.6, STONE, out=.18)
            solid(s0-.06, s1+.06, BELT, BELT+.35, STONE, out=.06)
    # Spandrels sit behind the pier faces.
    for f in range(6):
        z0 = BELT if f == 0 else BELT+f*RISE-.42
        z1 = 23.6 if f == 5 else BELT+f*RISE+.92
        w.box((start+stop)/2, z0, stop-start-.02, .17, z1-z0, STUCCO, .085-REVEAL)
    solid(start, stop, 4.35, BASE, STONE)

    for b_, (s, n) in enumerate(bays):
        mid = s+n/2
        # Shopfront with a dark plinth and transom.
        w.panel(mid, .5, n, 3.85, SHOP, .05-REVEAL)
        w.panel(mid, -.6, n, 1.1, '77736b', .07-REVEAL)
        if m.detail:
            w.box(mid, 3.2, n, .12, .14, SASH, .1-REVEAL)
            for k in range(1, 3):
                w.box(s+n*k/3, .5, .09, .1, 3.85, SASH, .09-REVEAL)
        for f in range(5):
            z = BELT+f*RISE+.92
            w.panel(mid, z, n, 2.23, PANE, .04-REVEAL)
            for k in range(3):
                for heat in (0, 1):
                    if (f, b_, k, heat) in rooms:
                        w.panel(s+n*(k+.5)/3, z+.62, n/3-.16, 1.5,
                                warm('8d7c60') if heat else window('66757a'), .1-REVEAL)
            if m.detail:
                w.box(mid, z-.1, n, .3, .14, STONE, .12-REVEAL)
                w.panel(mid, z+.56, n, .08, SASH, .13-REVEAL)
                w.panel(mid, z+2.14, n, .09, SASH, .13-REVEAL)
                for k in range(3):
                    w.panel(s+n*(k+.5)/3, z+.04, .045, 2.1, SASH, .115-REVEAL)
                for k in range(4):
                    w.panel(s+.05+(n-.1)*k/3, z+.04, .1 if k in (0, 3) else .13, 2.1,
                            SASH, .14-REVEAL)
    return w


def ell(back, x_out, y_out):
    """An L along both streets, mitred at the corner."""
    return [(-X, -Y-y_out), (X+x_out, -Y-y_out), (X+x_out, Y), (X-back, Y),
            (X-back, -Y+back), (-X, -Y+back)]


def cornice(m):
    m.prism(ell(.3, .1, .1), 23.6, 24.02, STONE, bottom=True)
    m.prism(ell(.3, .3, .3), 24.02, 24.42, STONE, cap=False, bottom=True)
    m.prism(ell(.3, 1.08, 1.0), 24.42, 25.08, STONE, cap=metal('bdb6aa'), bottom=True)
    if m.detail:
        # Bracket blocks under the projecting shelf.
        n = 22
        for i in range(n):
            m.box(-X+.35+(2*X-.4)*i/(n-1), -Y-.56, 24.1, .32, .52, .315, PIER, top=False)
        n = 20
        for i in range(n):
            m.box(X+.58, -Y+.1+(2*Y-.35)*i/(n-1), 24.1, .56, .32, .315, PIER, top=False)


def fire_escape(m, w):
    s, n = MISSION[2]
    mid, half, depth = s+n/2, 1.75, 1.05
    levels = [BELT+f*RISE+.72 for f in range(5)]
    for f, z in enumerate(levels):
        w.box(mid, z, 2*half, depth, .09, IRON, depth/2+.02)
        rim = [w.pt(mid-half, z+.95, .04), w.pt(mid-half, z+.95, depth),
               w.pt(mid+half, z+.95, depth), w.pt(mid+half, z+.95, .04)]
        m.rail(rim, .035, IRON, 3)
        if m.detail:
            m.rail([(x, y, h-.45) for x, y, h in rim], .02, IRON, 3)
            for k in range(8):
                t = mid-half+2*half*k/7
                m.beam(w.pt(t, z, depth), w.pt(t, z+.95, depth), .022, IRON, 3)
            for t in (mid-half+.1, mid+half-.1):
                m.beam(w.pt(t, z-.85, .02), w.pt(t, z, depth-.1), .035, IRON, 3)
        if f < 4:
            flip = 1 if f % 2 else -1
            for d in ((.45, .9) if m.detail else (.7,)):
                m.beam(w.pt(mid+flip*1.35, z+.05, d), w.pt(mid-flip*1.0, levels[f+1], d),
                       .05, IRON, 3)
            if m.detail:
                for k in range(1, 11):
                    t = k/11
                    c = mid+flip*(1.35-2.35*t)
                    h = z+.05+(levels[f+1]-z-.05)*t
                    m.beam(w.pt(c, h, .45), w.pt(c, h, .9), .025, IRON, 3)
    # Gooseneck ladder over the cornice to the roof.
    for t in ((mid+1.0, mid+1.4) if m.detail else (mid+1.2,)):
        m.rail([w.pt(t, levels[-1], 1.12), w.pt(t, 26.7, 1.12), w.pt(t, 27.0, .6),
                w.pt(t, 26.7, -.5), w.pt(t, ROOF, -.6)], .035, IRON, 3)
    if m.detail:
        for k in range(15):
            z = levels[-1]+1.1+k*.4
            m.beam(w.pt(mid+1.0, z, 1.12), w.pt(mid+1.4, z, 1.12), .02, IRON, 3)


def rooftop(m):
    pale, white = 'cbc6bb', 'dedbd2'
    # Street parapets stand behind the cornice, lower party walls on the rest.
    m.prism([(-X, -Y+.3), (X-.3, -Y+.3), (X-.3, Y), (X-.75, Y), (X-.75, -Y+.75), (-X, -Y+.75)],
            ROOF, CREST, pale)
    m.box(-X+.18, (-Y+.75+1.2)/2, ROOF, .36, Y-.75+1.2, .85, pale, bottom=False)
    m.box((-6.7+X-.75)/2, Y-.18, ROOF, X-.75+6.7, .36, .85, pale, bottom=False)
    # Raised white roof along the west wall.
    m.box((-X-6.7)/2, (1.2+Y)/2, ROOF, X-6.7, Y-1.2, 1.2, white, bottom=False)
    m.box(-7.8, -3.2, ROOF, 2.2, 8.75, .08, white, bottom=False)
    # Stair and lift house, with a low ridge parallel to the north wall.
    x0, x1 = -.8, 5.3
    section = [(3.7, ROOF), (3.7, 27.15), (6.9, 28.3), (8.0, 27.6), (8.0, ROOF)]
    for (y, z), (v, h) in zip(section, section[1:]):
        m.quad((x1, y, z), (x1, v, h), (x0, v, h), (x0, y, z),
               'b4b2aa' if 27 < z and 27 < h else pale)
    for x in (x0, x1):
        face = [(x, *p) for p in section]
        if x == x0:
            face.reverse()
        for i in range(1, len(face)-1):
            m.tri(face[0], face[i], face[i+1], pale)
    # Equipment enclosure set diagonally to the street grid.
    m.box(6.2, -3.05, ROOF, 2.7, .85, 3.45, GREY, 1.09, bottom=False)
    m.box(-8.1, -3.6, ROOF, 1.0, 2.7, 2.3, GREY, bottom=False)
    m.box(-2.2, 1.55, ROOF, 1.8, .9, 2.55, GREY, bottom=False)
    m.box(-1.0, -2.75, ROOF, 1.7, 1.1, 1.1, GREY, bottom=False)
    m.box(6.9, 6.55, ROOF, 1.6, .9, 2.3, GREY, bottom=False)
    # Panel antennas on the stair house and along the Mission parapet.
    for x in (4.65, 5.1, 5.65):
        m.box(x, 8.15, 27.1, .28, .18, 2.4, 'e2e0da')
    for x in (.3, 1.6, 2.9, 4.2):
        m.box(x, -7.57, 25.0, .3, .16, 1.6, 'e2e0da')
    if m.detail:
        m.box(-3.2, 7.0, ROOF, 4.4, 2.0, .3, white, bottom=False)
        m.wall((x0, 3.7), (x1, 3.7)).panel(1.1, ROOF+.05, .95, 2.0, '7b7a74', .04)
        for x, y in ((-4.8, -4.4), (3.0, -5.2), (-3.9, -1.8), (5.0, .6)):
            m.column(x, y, ROOF, .2, .8, GREY, 8)
        for x, y in ((-1.4, -2.75), (-.6, -2.75)):
            m.column(x, y, ROOF+1.1, .3, .12, '5f6464', 10)
        m.box(-.2, 1.55, ROOF+.25, 2.3, .4, .4, GREY)
        m.box(2.6, -2.2, ROOF+.2, 5.6, .3, .3, GREY)


def neighbours(m):
    """Plain low masses that keep the street wall closed."""
    x0, wall = -16.6, 'd8d3c8'
    mid = (x0-X)/2
    w_ = -X-x0
    m.prism([(x0, -Y), (-X, -Y), (-X, 9.9), (x0, 9.9)], -2, 9.65, wall, cap='a7a39b')
    m.box(mid, -Y+.17, 9.65, w_, .34, .8, wall, bottom=False)
    m.box(x0+.15, .9, 9.65, .3, 18, .6, wall, bottom=False)
    w = m.wall((x0, -Y), (-X, -Y))
    w.box(w_/2, 9.75, w_-.02, .35, .3, STONE, .175)
    w.box(w_/2, 4.45, w_-.02, .9, .2, '6e6a63', .45)
    w.panel(w_/2, .5, w_-1.2, 3.6, SHOP)
    for i in range(3):
        s = w_*(i+.5)/3
        if m.detail:
            w.arch(s, 5.8, 1.15, 2.6, PANE)
            w.box(s, 5.62, 1.4, .16, .16, STONE, .08)
            w.panel(s, 5.8, .07, 2.5, SASH, .08)
        else:
            w.panel(s, 5.8, 1.15, 2.5, PANE)
    # The next First Street roof reaches this wall.
    m.box((9.4-X)/2, (Y+9.95)/2+.01, -2, 9.4+X, 9.95-Y, 15.45, 'b9a48f', top='a7a39b', bottom=False)


def build(m):
    core = [(-X, -Y+REVEAL), (X-REVEAL, -Y+REVEAL), (X-REVEAL, Y), (-X, Y)]
    m.prism(core, -2, ROOF, STUCCO, cap='98918a')
    south = street_wall(m, (-X, -Y), (X, -Y), MISSION, ROOMS_MISSION, 0, 2*X)
    street_wall(m, (X, -Y), (X, Y), FIRST, ROOMS_FIRST, REVEAL, 2*Y)
    m.prism(ell(.3, .28, .28), BASE, BELT, STONE, bottom=True)
    cornice(m)
    fire_escape(m, south)
    rooftop(m)
    neighbours(m)
    # A shop and the office entrance after dark.
    south.panel(11.0, 1.0, 1.05, 1.9, warm('9a8461'), .12-REVEAL)
    m.wall((X, -Y), (X, Y)).panel(14.8, .55, .68, 2.5, warm('9a8461'), .12-REVEAL)
