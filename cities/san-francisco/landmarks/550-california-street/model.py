"""550 California Street. Original geometry in local metres. See source.json.

Zero is the California Street sidewalk, about 9.6 m above sea level. The
south front looks along -Y. Glass sits on an inner shell and every sill,
spandrel and pier stands in front of it, so window reveals are real.
"""
from zlib import crc32
from art import Wall, glass, metal, warm, window

# DataSF footprint, turned into this frame.
SURVEY = [[16.44, -26.71], [-18.63, -27.06], [-18.84, 25.79], [19.61, 25.96],
          [19.46, -12.11], [16.22, -12.07]]
PLACE = dict(name='550 California Street', at=[-122.403646, 37.7931132], angle=9.1,
             group='building', order=140, view=[0, -14, 27, 18.6, 50, 316],
             detail=54, replace=[SURVEY])

PLAN = [(-19.35, -27.6), (16.2, -27.6), (16.2, -11.9), (19.55, -11.9),
        (19.6, 25.4), (-18.85, 25.4), (-18.85, -12.9), (-19.35, -12.9)]
R = .36                                   # window reveal
SHELL = [(-19.35+R, -27.6+R), (16.2-R, -27.6+R), (16.2-R, -11.9+R), (19.55-R, -11.9+R),
         (19.6-R, 25.4-R), (-18.85+R, 25.4-R), (-18.85+R, -12.9), (-19.35+R, -12.9)]
BELT, FLOOR, ROOF = 13.6, 3.9, 52.57      # fourth floor, storey, main deck
# Stepped parapet and the four pilaster lines, as distance along the front.
STEPS = [(0, 6.95, 54.7), (6.95, 13.65, 55.7), (13.65, 21.75, 56.7),
         (21.75, 28.55, 55.7), (28.55, 35.55, 54.7)]
CORNER = 2.15

STONE = 'd2c8bb'
BASE = 'd8c9b7'
GRANITE = '8d8e90'
FLUTE = 'a9a49d'
TRIM = 'a48f86'
ROSE = 'b99f96'
PANE = glass('34434f')
FRAME = metal('4b5053')
BRONZE = metal('8a6b43')
ROOM = [window('ffd9a0'), window('f3e2c0'), window('ffcf8c')]


def occupied(face, floor, pane):
    n = crc32(f'{face}/{floor}/{pane}'.encode()) % 101
    return ROOM[n % 3] if n < 14 else None


def slab(w, a, b, z, top, tint, proud=0., lips=True):
    """The street face of a stone strip, its sill and its soffit."""
    m = w.model
    p, q = (lambda s, h: w.pt(s, h, proud)), (lambda s, h: w.pt(s, h, -R))
    m.quad(p(a, z), p(b, z), p(b, top), p(a, top), tint)
    if lips:
        m.quad(p(a, top), p(b, top), q(b, top), q(a, top), tint)
        m.quad(q(a, z), q(b, z), p(b, z), p(a, z), tint)


def pier(w, a, b, z, top, tint, proud=.07):
    """A vertical strip with returns, clear of the spandrels it crosses."""
    m = w.model
    for (s, d), (t, e) in (((a, -R), (a, proud)), ((a, proud), (b, proud)), ((b, proud), (b, -R))):
        m.quad(w.pt(s, z, d), w.pt(t, z, e), w.pt(t, top, e), w.pt(s, top, d), tint)
    m.quad(w.pt(a, top, proud), w.pt(b, top, proud), w.pt(b, top, -R), w.pt(a, top, -R), tint)


def panes(w, a, b, z, h, split, face, floor, first):
    """Occupied rooms at both scales, slim frames close up."""
    s = a
    for i, share in enumerate(split):
        width = (b-a)*share
        room = occupied(face, floor, first+i)
        if room:
            w.panel(s+width/2, z+.03, width-.12, h-.06, room, -R+.03)
        if w.model.detail and i:
            w.panel(s, z, .1, h, FRAME, -R+.06)
        s += width


def front(m, w):
    """Five bays between twin-strip pilasters, over a three-storey base."""
    even, broad = (.25,)*4, (.4, .2, .4)
    bays = [(CORNER, 6.4, even), (7.5, 13.1, broad), (14.2, 21.2, (.3, .2, .2, .3)),
            (22.3, 28.0, broad), (29.1, 35.55-CORNER, even)]
    end = w.length
    for f in range(9):
        z = BELT+f*FLOOR
        slab(w, 0, end, z-1.12 if f else BELT-.95, z+(.95 if f < 8 else .6), STONE)
    # Two upper floors read as one tall panel in each bay.
    z = BELT+8*FLOOR
    slab(w, 0, end, z+2.75, z+4.35, 'c3beb6', -.12)
    for i, (a, b, split) in enumerate(bays):
        for f in range(8):
            panes(w, a, b, BELT+f*FLOOR+.95, 1.83, split, 1, f, i*5)
        for f, sill, h in ((8, .6, 2.15), (9, .45, 2.2)):
            panes(w, a, b, BELT+f*FLOOR+sill, h, split, 1, f, i*5)
        if i in (0, 4):
            for j in (1, 2, 3):
                s = a+(b-a)*j/4
                pier(w, s-.24, s+.24, z+.6, z+6.55, STONE, -.02)
        elif i in (1, 3):
            for j in (.38, .62):
                s = a+(b-a)*j
                pier(w, s-.17, s+.17, z+.6, z+6.55, STONE, -.02)
        if m.detail:
            w.box((a+b)/2, z+.28, b-a+.2, .3, .3, TRIM, .15)
    for a, b, top in STEPS:
        w.box((a+b)/2, z+6.55, b-a, .5, top-z-6.55, STONE, -.25)
        w.panel((a+b)/2, 52.6, b-a-1.3, top-53.35, ROSE, .04)
        if m.detail:
            w.box((a+b)/2, top-.36, b-a-.02, .16, .36, STONE, .08)
    for s, top in ((6.95, 55.8), (13.65, 56.8), (21.75, 56.8), (28.55, 55.8)):
        if m.detail:
            for d in (-.33, .33):
                pier(w, s+d-.2, s+d+.2, BELT+.9, top, FLUTE, .36)
            pier(w, s-.13, s+.13, BELT+.9, top-.25, GRANITE, .14)
        else:
            pier(w, s-.53, s+.53, BELT+.9, top, FLUTE, .33)
    base(m, w)


def base(m, w):
    """Shops, two floors of broad openings and the bronze entrance screen."""
    end = w.length
    cuts = [(1.9, 6.1, 1.9), (7.8, 13.0, 1.4), (22.5, 27.8, -.2), (29.3, 34.0, -.6)]
    # Horizontal stone, broken by the full-height entrance.
    for a, b in ((0, 14.1), (21.3, end)):
        for z, top in ((4.7, 6.35), (8.75, 10.2), (12.1, 12.65)):
            slab(w, a, b, z, top, BASE, .1)
    edges = [0, 1.9, 6.1, 7.8, 13.0, 14.1, 21.3, 22.5, 27.8, 29.3, 34.0, end]
    for a, b in zip(edges[::2], edges[1::2]):
        pier(w, a, b, -3, 12.65, BASE, .16)
    for i, (a, b, sill) in enumerate(cuts):
        slab(w, a, b, -3, sill, BASE, .1)
        if i in (1, 2):
            mid = (a+b)/2
            pier(w, mid-.8, mid+.8, 10.2, 12.1, BASE, .06)
            w.panel(mid, 11.25, .55, .6, FRAME, .1)
        shop = warm('f2cf98') if i in (0, 2) else None
        if shop:
            w.panel(a+(b-a)*.28, sill+.35, (b-a)*.42, 2.0, shop, -R+.03)
        panes(w, a, b, 6.35, 2.4, (.34, .33, .33), 2, 1, i*4)
        panes(w, a, b, 10.2, 1.9, (.25, .25, .25, .25) if i in (0, 3) else (.35, .3, .35), 2, 3, i*4+1)
        if m.detail:
            for t in (1/3, 2/3):
                w.panel(a+(b-a)*t, sill, .1, 4.7-sill, FRAME, -R+.06)
            w.box((a+b)/2, 4.45, b-a+.15, .5, .28, FRAME, .3)
    for s in (6.95, 13.55, 21.9, 28.55):
        w.box(s, 5.0, .34, .3, 2.7, '34373a', .32)       # tall dark wall lanterns
        if m.detail:
            w.panel(s, 5.25, .12, 2.2, warm('ffd49a'), .49)
            w.box(s, 9.0, .2, .12, 1.6, FRAME, .22)
    # A plain staggered lattice stands in for the bronze screen.
    a, b = 14.1, 21.3
    slab(w, a, b, -3, .35, 'a9a29a', .05)
    w.panel((a+b)/2, .4, 3.0, 2.6, warm('ffdca6'), -R+.03)
    if m.detail:
        w.box((a+b)/2, 3.3, b-a, .22, .26, BRONZE, .0)
        for i in range(9):
            s = a+.35+i*(b-a-.7)/8
            w.panel(s, 3.5, .13, 9.1, BRONZE, .02)
            if i < 8:
                step = (b-a-.7)/8
                for j in range(5):
                    w.panel(s+step/2, 4.2+j*1.75+(i*3 % 4)*.42, step, .13, BRONZE, .035)
        for s in (a+2.1, a+3.6, a+5.1):
            w.panel(s, .35, .1, 2.95, metal('c6c4bd'), -R+.07)
    else:
        for i in range(5):
            w.panel(a+.35+i*(b-a-.7)/4, 3.4, .22, 9.2, BRONZE, .02)
        for j in range(3):
            w.panel((a+b)/2, 4.6+j*3.1, b-a, .2, BRONZE, .03)
    # The projecting belt that caps the base.
    w.box(end/2, 12.65, end+.7, .35+R, .95, TRIM, (.35-R)/2)


def ribbon(m, w, face, bays, top, base_z=-3, margin=.7, tint=STONE):
    """Plain side elevations: strip windows between flush piers."""
    end = w.length
    for f in range(-2, 10):
        z = BELT+f*FLOOR
        slab(w, 0, end, base_z if f == -2 else z-1.12, z+.95, tint)
    slab(w, 0, end, BELT+10*FLOOR-1.12, ROOF, tint, 0, False)
    w.box(end/2, ROOF, end, .45, top-ROOF, tint, -.225)
    step = (end-2*margin)/bays
    count = max(2, round(step/2))
    for i in range(bays+1):
        s = margin+i*step
        a, b = max(0, s-.45), min(end, s+.45)
        if i == 0: a = 0
        if i == bays: b = end
        pier(w, a, b, base_z, ROOF, tint, .05)
    for i in range(bays):
        a, b = margin+i*step+.45, margin+(i+1)*step-.45
        for f in range(-2, 10):
            panes(w, a, b, BELT+f*FLOOR+.95, 1.83, (1/count,)*count, face, f+3, i*count)


def west_front(m, w):
    """The return bay beside the California Street corner."""
    end = w.length
    a, b = .9, end-CORNER
    split = (.38, .24, .38)
    for f in range(9):
        z = BELT+f*FLOOR
        slab(w, 0, end, z-1.12 if f else BELT-.95, z+(.95 if f < 8 else .6), STONE)
    z = BELT+8*FLOOR
    slab(w, 0, end, z+2.75, z+4.35, 'c3beb6', -.12)
    for f in range(10):
        sill, h = (.95, 1.83) if f < 8 else ((.6, 2.15) if f == 8 else (.45, 2.2))
        panes(w, a, b, BELT+f*FLOOR+sill, h, split, 3, f, 0)
    pier(w, 0, a, -3, z+6.55, STONE, .05)
    for t in (.38, .62):
        s = a+(b-a)*t
        pier(w, s-.3, s+.3, z+.6, z+6.55, STONE, -.02)
    w.box(end/2, z+6.55, end, .5, 54.7-z-6.55, STONE, -.25)
    w.panel(end/2, 52.6, end-1.3, 1.35, ROSE, .04)
    # Base: two office floors over a shop window and the garage door.
    for lo, hi in ((-3, 1.5), (4.7, 6.35), (8.75, 10.2), (12.1, 12.65)):
        slab(w, 0, end, lo, hi, BASE, .1)
    for lo, hi in ((0, 1.2), (6.0, 7.2), (12.4, end)):
        pier(w, lo, hi, -3, 12.65, BASE, .16)
    panes(w, 1.2, 6.0, 6.35, 2.4, (.5, .5), 4, 1, 0)
    panes(w, 7.2, 12.4, 6.35, 2.4, (.5, .5), 4, 1, 3)
    panes(w, 1.2, 6.0, 10.2, 1.9, (.5, .5), 4, 2, 0)
    panes(w, 7.2, 12.4, 10.2, 1.9, (.5, .5), 4, 2, 3)
    w.box(end/2, 12.65, end, .35+R, .95, TRIM, (.35-R)/2)
    if m.detail:
        w.box((a+b)/2, z+.28, b-a+.2, .3, .3, TRIM, .15)


def roof(m):
    deck, wall, cap = 'a49f96', metal('9a9790'), 'b1aca3'
    m.cap(SHELL, ROOF, deck)
    # The two joined plant enclosures, at their laser-measured heights.
    m.prism([(-5, -13.3), (2.6, -13.3), (2.6, -6), (9.4, -6), (9.4, 3.4), (4.5, 3.4),
             (4.5, 10.75), (-5, 10.75)], ROOF, 57.57, wall, 'a8a39a')
    m.prism([(-16.7, -20.9), (-4.6, -20.9), (-4.6, 10.8), (-16.7, 10.8)], ROOF, 58.6, wall, cap)
    # Screens either side of the cooling plant.
    m.box(-1.45, 14.5, ROOF, 4.5, 7.2, 5.13, 'c9c6be', top=cap, bottom=False)
    m.box(12.45, 15, ROOF, 2.7, 5.2, 5.33, metal('66747c'), top='4d5a61', bottom=False)
    m.box(-2.25, 23.75, ROOF, 5.3, 2.5, 2.83, STONE, top=cap, bottom=False)
    m.box(-1.8, -25.8, ROOF, 7.4, 2.5, 3.9, metal('b3b0a8'), top='8f8d87', bottom=False)
    plant = metal('7f988f')
    for x, y, w, d, h in ((3.6, 13.6, 3, 3.6, 2.9), (7.4, 13.2, 3.2, 2.8, 2.3), (6.6, 17.4, 5.2, 2.2, 1.9)):
        m.box(x, y, ROOF, w, d, h, plant, bottom=False)
        if m.detail:
            m.column(x, y, ROOF+h, min(w, d)*.36, .3, '56666a', 10)
    if m.detail:
        for x in (1.9, 5.5, 9.1):                        # open steel over the well
            m.box(x, 15.2, 56.0, .16, 7.6, .2, plant, bottom=False)
        for y in (12.2, 18.4):
            m.box(5.5, y, 56.22, 9.4, .16, .2, plant, bottom=False)
        for j in range(1, 6):
            m.box(-1.8, -24.52, ROOF+j*.6, 7.0, .08, .2, '77766f')
        for x, y, r in ((-5.9, 0, .5), (5.2, .3, .55), (5.2, -2.4, .55), (2.2, 5.7, .6), (-.9, .4, .4)):
            z = 58.6 if x < -4.6 else 57.57
            m.column(x, y, z, r, .7, 'c9ccca', 9)
        for x, y in ((8.5, -9.5), (12.5, -20), (6.5, -18)):
            m.box(x, y, ROOF, 1.5, 1.2, .8, 'cfcfca', bottom=False)


def links(m):
    """Enclosed crossings to 635 Sacramento Street, stopping at its wall."""
    skin = metal('98a0a3')
    for z, top in ((12.2, 20.2), (28.2, 32.25)):
        m.box(-9.45, 28.45, z, 2.7, 6.1, top-z, skin, top='aaa69e')
        n = round((top-z)/4)
        for side, x in enumerate((-10.8, -8.1)):
            w = Wall(m, (x, 31.4), (x, 25.5)) if x < -9 else Wall(m, (x, 25.5), (x, 31.4))
            for f in range(n):
                w.panel(w.length/2, z+f*4+1.1, w.length-.7, 1.7, PANE, .03)
                if (f+side+n) % 3 == 0:
                    w.panel(w.length*.3, z+f*4+1.15, 1.4, 1.6, ROOM[0], .06)
    m.box(18.9, 28.45, 21.6, 1.2, 6.1, 2.8, skin, top='aaa69e')


def build(m):
    m.sides(SHELL, -3, SHELL, ROOF, PANE)
    walls = [Wall(m, a, b) for a, b in zip(PLAN, PLAN[1:]+PLAN[:1])]
    front(m, walls[0])
    ribbon(m, walls[1], 5, 3, 54.7, margin=2.3)
    slab(walls[2], .03, walls[2].length, -3, 53.7, STONE)
    ribbon(m, walls[3], 6, 6, 53.7)
    ribbon(m, walls[4], 7, 6, 53.7)
    ribbon(m, walls[5], 8, 6, 53.7)
    slab(walls[6], 0, walls[6].length, -3, 53.7, STONE)
    west_front(m, walls[7])
    # Rough grey granite wraps both street corners between belt and attic.
    top = BELT+8*FLOOR+.35
    pier(walls[0], -.1, CORNER, BELT, top, GRANITE, .1)
    pier(walls[7], walls[7].length-CORNER, walls[7].length+.1, BELT, top, GRANITE, .1)
    pier(walls[0], walls[0].length-CORNER, walls[0].length+.1, BELT, top, GRANITE, .1)
    pier(walls[1], -.1, CORNER, BELT, top, GRANITE, .1)
    attic = top+6.2
    pier(walls[0], -.05, CORNER, top, attic, STONE, .05)
    pier(walls[7], walls[7].length-CORNER, walls[7].length+.05, top, attic, STONE, .05)
    pier(walls[0], walls[0].length-CORNER, walls[0].length+.05, top, attic, STONE, .05)
    # The low doorway in the gap beside the neighbour to the east.
    m.box(17.5, -24.7, -3, 2.45, 5.4, 8.0, metal('3e464b'), top='8c8983', bottom=False)
    w = Wall(m, (16.3, -27.4), (18.7, -27.4))
    w.panel(1.2, -.9, 1.7, 2.6, warm('e8cfa2'), .05)
    slab(w, .0, 2.4, 3.9, 5.0, BASE, .2, False)
    roof(m)
    links(m)
