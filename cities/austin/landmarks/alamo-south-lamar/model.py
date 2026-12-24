"""Alamo Drafthouse South Lamar · Austin, Texas.

The cinema shares one block with a parking garage and the apartment bars that
wrap it. Heights are metres above the plaza datum, 162.6 m NAVD88.
"""
from art import ashlar, brick, glass, lit, metal, warm, washed

PLACE = {'name': 'Alamo Drafthouse South Lamar',
 'at': [-97.76355973, 30.25615553],
 'angle': -29,
 'group': 'attraction',
 'order': 54,
 'view': [17, 1, 3, 18.32, 47, -47],
 'detail': 67,
 'replace': [[0.72, 8.33, 3, 3]],
 'anchor': [29, -2, 17],
 'clear': [[33.2, -2, 13.54, 61]]}

WHITE = "d3d0c8"        # membrane roofs
STUCCO = "d6d1c6"
GREY = "918f8c"
TAUPE = brick("ada194")
BLOCK = ashlar("817d78")
IRON = metal("3b4043")
PANE = glass("40555f")
ROOM = warm("5b6768")
OCHRE = "dfb94c"
TIMBER = washed("c99f5d")
REDS = [washed(c) for c in ("bd2636", "a52032", "cc2f3d", "bd2636", "b02234", "dd424a")]


def occupied(i, floor, side):
    """The same scattered rooms are lit at both detail levels."""
    return (i*7+floor*5+side*3+i*floor) % 9 in (0, 4)


def rim(m, ring, z, h=.45, tint=IRON):
    """Raised edge around a flat roof."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .3, h, tint, -.15)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def windows(m, w, floors, bays, side, *, wide=1.7, high=1.75, panel=None, slots=None, skip=()):
    """Alternating window widths, with colour panels or dark recessed joints."""
    bay = w.length/bays
    for f, z in enumerate(floors):
        for i in range(bays):
            if (i, f) in skip:
                continue
            s = bay*(i+.5)+(.35 if (i+f) % 2 else -.35)
            across = wide if (i+2*f) % 3 else wide*.55
            w.panel(s, z, across, high, ROOM if occupied(i, f, side) else PANE, .07)
            if m.detail:
                w.box(s, z-.1, across+.18, .12, .1, IRON, .06)
                if across > 1.2:
                    w.panel(s+across*.17, z, .07, high, IRON, .1)
            if panel and (i+f) % 2 == 0:
                w.panel(s+across/2+.55, z, .9, high, panel, .05)
    if slots and m.detail:
        for i in range(1, bays):
            w.panel(bay*i, slots[0], .2, slots[1]-slots[0], IRON, .04)


def balcony(m, w, s, z, tint, width=3.5, deep=1.6):
    """Perforated metal tray hung from the brick."""
    if not m.detail:
        w.box(s, z, width, deep, 1.25, tint, deep/2)
        return
    w.box(s, z, width, deep, .14, IRON, deep/2)
    w.box(s, z+.02, width, .07, 1.25, tint, deep)
    for side in (-1, 1):
        w.box(s+side*(width/2-.035), z+.02, .07, deep, 1.25, tint, deep/2)


def ribbed(m, w, a, b, z, top, seed=0):
    """Vertical red sheet in several shades, joined by narrow dark battens."""
    n = max(1, round((b-a)/(.62 if m.detail else 1.86)))
    step = (b-a)/n
    for i in range(n):
        k = i if m.detail else 3*i+1
        w.panel(a+step*(i+.5), z, step, top-z, REDS[(k*5+k//3+seed) % 6], .16)
        if m.detail:
            w.box(a+step*i+.03, z, .07, .1, top-z, "55121e", .2)


def garage(m):
    """Open top deck with a ramp falling north along its west side."""
    ring = [(-28.4, -16.8), (8.6, -16.8), (8.6, 28.5), (28.5, 28.5), (28.5, 67.2), (-28.4, 67.2)]
    concrete, deck, wall = "aaa69c", "c3bdac", "b4afa3"
    x0, x1, y0, y1, z, low = -27.9, -12, -2, 41, 11.1, 8.6
    m.prism(ring, -4, z, concrete, cap=False)
    m.cap(ring, z, deck, holes=[rect(x0, y0, x1, y1)])
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, low), (x0, y1, low), "b9b3a3")
    m.tri((x0, y0, z), (x0, y1, low), (x0, y1, z), wall)
    m.tri((x1, y0, z), (x1, y1, z), (x1, y1, low), wall)
    m.quad((x0, y1, low), (x1, y1, low), (x1, y1, z), (x0, y1, z), wall)
    m.box(x1+.12, (y0+y1)/2, z, .22, y1-y0, .95, wall)
    m.box((x0+x1)/2, y1+.12, z, x1-x0, .22, .95, wall)
    rim(m, ring, z, .95, wall)
    # Two stair heads, and a dark shade in the northwest corner.
    m.box(-27.1, -17.4, 10.4, 3.6, 3.1, 2.2, STUCCO, top=WHITE)
    m.box(22, 65, z, 5.4, 3.6, 1.7, STUCCO, top=WHITE)
    m.box(-25.6, 58.6, z+1.1, 4.6, 6.6, .16, "5b6264")
    if m.detail:
        # Stall lines, one faint pair of rows per aisle.
        paint = "d4c479"
        for x, a, b in [(-9.2, 0, 40), (4.6, 7, 40)]:
            for j in range(int((b-a)/2.75)+1):
                m.box(x, a+2.75*j, z+.02, 4.7, .13, .03, paint, bottom=False)
        for y in (46, 63.7):
            for j in range(13):
                m.box(-17.5+2.75*j, y, z+.02, .13, 4.7, .03, paint, bottom=False)
        for j in range(13):
            y = 2.5+2.75*j
            h = z-(z-low)*(y-y0)/(y1-y0)
            for x in (-25.3, -14.6):
                m.box(x, y, h+.03, 4.7, .13, .03, paint, bottom=False)
    for x, y in [(-9.6, 56), (-9.6, -4), (8, 47)]:
        m.column(x, y, z, .09, 4.6, IRON, 6)
        m.box(x, y, z+4.55, .9, .35, .14, IRON)
        m.light(x, y, z+4.3, 8, "ffd9a0", True)


def apartments(m):
    # West: a low grey piece, then a taller pale bar. Southwest: the free bar.
    for ring, top, base, tint in [
            (rect(-38.1, -20.4, -28.4, 3.4), 7.3, -3, GREY),
            (rect(-38.1, 3.4, -28.4, 62.6), 10.6, -4, STUCCO),
            (rect(-32.4, -78, -19.7, -18.9), 10.7, -2, STUCCO),
            (rect(-38.4, 67.2, 38.7, 77.7), 7.3, -5.5, brick("98928b"))]:
        m.prism(ring, base, top, tint, cap=WHITE)
        rim(m, ring, top)
    low = m.wall((-38.1, 3.4), (-38.1, -20.4))
    windows(m, low, (1.0, 4.3), 7, 0, panel=OCHRE)
    west = m.wall((-38.1, 62.6), (-38.1, 3.4))
    windows(m, west, (.2, 3.9, 7.4), 16, 1, panel=GREY)
    west.box(west.length/2, -4, west.length, .2, 3.2, BLOCK, .1)
    for i in (2, 5, 8, 11, 14):
        west.box(west.length*(i+.5)/16, 6.6+(-3.6 if i % 2 else 0), 2.6, 1.3, 1.1, IRON, .65)
    for wall, side in [(m.wall((-32.4, -18.9), (-32.4, -78)), 2), (m.wall((-19.7, -78), (-19.7, -18.9)), 3)]:
        windows(m, wall, (1.5, 4.9, 8.0), 15, side, panel=GREY)
        wall.box(wall.length/2, -2, wall.length, .2, 3.1, BLOCK, .1)
    end = m.wall((-32.4, -78), (-19.7, -78))
    windows(m, end, (1.5, 4.9, 8.0), 3, 4, panel=GREY)
    # Treadwell side: two brick storeys on a white base, with lime balconies.
    north = m.wall((38.7, 77.7), (-38.4, 77.7))
    ends = [m.wall((38.7, 67.2), (38.7, 77.7)), m.wall((-38.4, 77.7), (-38.4, 67.2))]
    for w in [north]+ends:
        w.box(w.length/2, -5.5, w.length+.3, .3, 6, "dcd7cc", .15)
        w.box(w.length/2, .5, w.length+.4, .4, .2, IRON, .2)
    windows(m, north, (1.6, 4.7), 20, 5, slots=(.7, 7.3))
    for w, side in zip(ends, (6, 7)):
        windows(m, w, (1.6, 4.7), 2, side, slots=(.7, 7.3))
    for i in range(20):
        s = north.length*(i+.5)/20
        north.panel(s, -1.7, 1.9, 1.98, ROOM if occupied(i, 2, 5) else PANE, .45)
    for i, f in [(1, 1), (4, 0), (6, 1), (9, 0), (12, 1), (12, 0), (15, 1), (18, 1), (18, 0)]:
        balcony(m, north, north.length*(i+.5)/20, .75+3.1*f, "a5b93c", 3.3, 1.5)
    if m.detail:
        # Small condensers run along the centre of each roof.
        rows = [(-33.2, y, 10.6) for y in (57, 50, 47, 38, 35, 21, 11)] + \
               [(-33.2, y, 7.3) for y in (-2, -15)] + \
               [(-26, y, 10.7) for y in (-26, -38, -48, -57, -65, -73)] + \
               [(33.4, y, 10.6) for y in (59, 43, 38, 24)]
        for x, y, z in rows:
            for k in (-1.1, 0, 1.1):
                m.box(x, y+k, z, .75, .75, .7, "8e9290", top="6a7072")
        for x in (-30, -24, -15, -10, -2, 7, 15, 21.5, 28, 33):
            for k in (-1.1, 0, 1.1):
                m.box(x+k, 73.4, 7.3, .75, .75, .7, "8e9290", top="6a7072")


def highball(m):
    """Taupe brick upper floors carried over a recessed glass ground floor."""
    ring = rect(28.5, 16, 38.7, 67.2)
    soffit = 3.4
    m.prism(ring, soffit, 10.6, TAUPE, cap=WHITE, bottom=True)
    rim(m, ring, 10.6)
    m.prism(rect(28.5, 17.6, 36.7, 50), -3, soffit, IRON, cap=False)
    m.prism(rect(28.5, 50, 38.5, 67.2), -4.5, soffit, BLOCK, cap=False)
    front = m.wall((28.5, 17.6), (36.7, 17.6))
    side = m.wall((36.7, 17.6), (36.7, 50))
    for w, n, k in [(front, 5, 0), (side, 16, 1)]:
        for i in range(n):
            bay = w.length/n
            w.panel(bay*(i+.5), 1.1 if k else .5, bay-.14, 2.1 if k else 2.7,
                    ROOM if (i*5+k) % 7 in (0, 3) else PANE, .05)
        if k:
            w.box(w.length/2, -3, w.length, .16, 4, BLOCK, .08)
    for y in (17, 25.5, 34, 42.5, 49.5):
        m.box(38.1, y, -3, .5, .5, soffit+3, BLOCK)
    east = m.wall((38.7, 16), (38.7, 67.2))
    windows(m, east, (4.3, 7.8), 14, 8, slots=(soffit, 10.6))
    m.box(38.75, 41.6, soffit-.05, .3, 51.4, .25, IRON)
    m.box(33.6, 15.95, soffit-.05, 10.4, .3, .25, IRON)
    for i, f in [(0, 0), (3, 1), (5, 1), (7, 1), (10, 0), (12, 1)]:
        balcony(m, east, east.length*(i+.5)/14+.2, 3.65+3.5*f, "35b0bd")
    for y in (22, 33, 44):
        m.light(38, y, 3.1, 5, "ffc589", True)


def cinema(m):
    # Original hall. Its grey metal roof rises gently toward the street.
    x0, x1, y0, y1, a, b = -9, 38.1, -66.8, -21, 9.75, 10.6
    wall = "a89d90"
    for p, q, c, d in [((x0, y0), (x1, y0), a, b), ((x1, y0), (x1, y1), b, b),
                       ((x1, y1), (x0, y1), b, a), ((x0, y1), (x0, y0), a, a)]:
        m.quad((*p, -2), (*q, -2), (*q, d), (*p, c), wall)
    m.quad((x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a), "a5aaa8")
    m.prism(rect(x0, y1, 8.6, -16.8), -2, 9.85, wall, cap="a5aaa8")
    at = lambda x: a+(b-a)*(x-x0)/(x1-x0)
    for x in (2.7, 15.2, 26.4):
        m.box(x, (y0+y1)/2, at(x)-.1, .4, y1-y0-.4, .24, "d0d2cd", bottom=False)
    street = m.wall((x1, y0), (x1, y1))
    street.box(street.length/2, 10.2, street.length, .3, .75, IRON, 0)
    street.box(street.length/2, -2, street.length, .22, 3.4, BLOCK, .1)
    for i in range(10):
        street.box(.5+i*(street.length-1)/9, 1.4, .55, .3, 8.8, wall, .13)
    for i in (2, 6):
        street.panel((i+.5)*(street.length-1)/9+.5, .5, 1.9, 2.3, IRON, .24)
    south = m.wall((x0, y0), (x1, y0))
    for s, across in [(7, 3.4), (16, 1.2), (24, 1.2), (43, 3.2)]:
        south.panel(s, .5, across, 2.6, IRON, .06)
    m.box(25.6, -68.8, 4.5, 10.2, 4, .28, IRON, top="b9bbb5")
    for x in (20.9, 30.3):
        m.box(x, -70.5, 0, .25, .25, 4.5, IRON)
    m.light(25.6, -68.8, 4.2, 6, "ffd9a0")
    # The 2014 lobby and halls, with the red front facing the plaza.
    ring = [(8.6, -21), (38.4, -21), (38.4, -4.6), (28.5, -4.6), (28.5, 28.5), (8.6, 28.5)]
    # The entrance is cut back 1.9 m below the flush red wall.
    m.prism(ring[:4]+[(28.5, .8), (26.6, .8), (26.6, 16), (28.5, 16)]+ring[4:], -2, 5.1, BLOCK, cap=False)
    m.prism(ring, 5.1, 10.2, BLOCK, cap=WHITE)
    m.box(23.5, -20.95, 10.2, 29.6, .3, .7, STUCCO)
    # Projection stair and the tall plant enclosure that rise behind it.
    m.box(6.2, -4.1, 9, 4.8, 16.8, 6.3, STUCCO, top=WHITE)
    m.prism([(12.4, 28.4), (26.8, 28.4), (26.8, 32.8), (19.6, 32.8), (19.6, 35.2), (10.6, 35.2),
             (10.6, 32.8), (12.4, 32.8)], 10, 14.8, STUCCO, cap=WHITE)
    m.box(16.6, 30.2, 14.7, 3.8, 2.4, 1.9, STUCCO, top=WHITE)
    red_front(m)
    units = [(13.5, -10.5, 10.2), (13.5, -5.3, 10.2), (13.5, 1.5, 10.2), (13.5, 6.4, 10.2),
             (13.5, 9.8, 10.2), (12.7, -15.8, 10.2), (12.3, -26, 0), (10.4, -28, 0), (12.4, -30.8, 0),
             (12, -35, 0), (10, -47.3, 0), (12.2, -55.5, 0), (10.6, -60, 0), (12.3, -62.7, 0),
             (28.2, -57.6, 0), (32.3, -57.8, 0), (28.6, -60.8, 0), (32.2, -61, 0)]
    for x, y, z in units:
        z = z or at(x)
        m.box(x, y, z-.1, 2.9, 1.9, 1.5, "a9aca7", top="c9cbc5")
        if m.detail:
            m.column(x-.65, y, z+1.4, .52, .14, IRON, 8)
            m.column(x+.65, y, z+1.4, .52, .14, IRON, 8)
    if m.detail:
        m.column(18.2, 13.4, 10.2, 1.1, .7, "a9aca7", 10)
        m.box(17.9, -5.5, 10.2, 1.5, 1.5, .9, "a9aca7")


def red_front(m):
    base, top = 2.5, 11
    street = m.wall((38.4, -21), (38.4, -4.6))
    side = m.wall((38.4, -4.6), (28.5, -4.6))
    lobby = m.wall((28.5, -4.6), (28.5, 16))
    for w, seed in [(street, 0), (side, 2), (lobby, 4)]:
        w.box(w.length/2, 10.2, w.length+.3, .34, .82, IRON, .02)
    ribbed(m, street, 0, 12.9, base, top)
    ribbed(m, street, 13.8, street.length, base, top, 3)
    ribbed(m, side, .16, side.length, base, top, 2)
    street.box(13.35, -1, .9, .3, top+1, GREY, .1)
    # Timber portal. The red sheet spans above it and stops at the brick wing.
    left, right, head = 5.4, 20.6, 5.1
    middle, across = (left+right)/2, right-left
    ribbed(m, lobby, 0, left, base, top, 4)
    ribbed(m, lobby, left, right, head+.35, top, 1)
    lobby.box(middle, head-.02, across, 2.1, .37, TIMBER, -.8)
    lobby.box(left+.15, .3, .3, 2.1, head-.3, TIMBER, -.8)
    for k, out in enumerate((-1.4, -.8, -.2)):
        lobby.box(middle, head-.09, across-.7, .09, .07, lit("ffa458"), out)
    glazing = m.wall((26.6, 1.1), (26.6, 16))
    bays, w = 10, glazing.length/10
    for i in range(bays):
        s = w*(i+.5)
        glazing.panel(s, 3.0, w-.1, head-3.0, ROOM if i in (2, 7) else PANE, .1)
        glazing.panel(s, .8, w-.1, 1.86, ROOM if i in (1, 4, 8) else PANE, .1)
        if m.detail and i in (1, 2, 5, 6):
            # Pairs of pale gold doors.
            for d in (-1, 1):
                for e in (-.33, .33):
                    glazing.box(s+d*w*.235+e, .78, .09, .1, 1.8, TIMBER, .16)
                glazing.box(s+d*w*.235, 2.5, w*.44, .1, .12, TIMBER, .16)
                glazing.box(s+d*w*.235, .78, w*.44, .1, .2, TIMBER, .16)
    glazing.box(glazing.length/2, 2.68, across-.4, .24, .3, IRON, .1)
    for s in (8.5, 13, 17.5):
        x, y = lobby.xy(s, -.5)
        m.light(x, y, 4.7, 6, "ffb867", True)
    # Blank illuminated sign frames. Lettering is deliberately absent.
    lobby.box(16.6, 6.9, 6.2, .3, 2.2, IRON, .55)
    for z in (6.83, 9.04):
        lobby.box(16.6, z, 6.3, .16, .12, lit("ffc36c"), .72)
    for s in (13.5, 19.7):
        lobby.box(s, 6.83, .12, .16, 2.3, lit("ffc36c"), .72)
    m.box(39.9, -6.1, 5.6, 1.3, .35, 4.2, "b3282f")
    m.box(39.9, -6.1, 5.1, 2.1, .42, .9, IRON)
    for x in (39.2, 40.6):
        m.box(x, -6.1, 6, .1, .45, 3.9, lit("ff9d62"))
    m.box(38.9, -6.1, 8.8, 1, .12, .12, IRON)


def plaza(m):
    curb, leafy = "bdb8ac", "7f9a55"
    # The slab falls gently from the doors to the kerb.
    a, b, c, d = rect(26.5, -4.6, 39.2, 17.6)
    m.quad((*a, .78), (*b, .42), (*c, .42), (*d, .78), "c6c1b5")
    m.quad((*a, -2), (*b, -2), (*b, .42), (*a, .78), "b9b4a8")
    m.quad((*b, -2), (*c, -2), (*c, .42), (*b, .42), "b9b4a8")
    # The surveyed island by the kerb and a raised bed under the red return.
    for ring, z, inset in [([(38.7, -1.1), (41.2, -1.1), (41.4, 11.7), (35.6, 8.1)], .85, .9),
                           (rect(29.6, -4.3, 38, -1.7), 1.35, .84)]:
        cx, cy = sum(p[0] for p in ring)/4, sum(p[1] for p in ring)/4
        m.prism(ring, -1, z, curb)
        bed = [(cx+(x-cx)*inset, cy+(y-cy)*inset) for x, y in ring]
        m.prism(bed, z-.2, z+.22, leafy, cap="8ca565")
    if m.detail:
        for i in range(12):
            x, y = 38.4+(i % 3)*.9, .8+.72*i
            m.column(x, y, 1, .42, .65, "a3ad68" if i % 2 else "6f8f4c", 5, .12)
        for i in range(7):
            m.column(30.6+1.1*i, -3+.35*(i % 2), 1.5, .5, .75, "648747", 5, .15)
        # Pendant lamps on cables between the brick wing and the red block.
        for k, (x, end) in enumerate([(31.2, 30.6), (34.2, 33.8), (37.2, 37.4)]):
            pts = []
            for i in range(8):
                t = i/7
                pts.append((x+(end-x)*t, 15.8-20.1*t, 6.6+1.2*t-1.6*t*(1-t)*2))
            for p, q in zip(pts, pts[1:]):
                m.wire(p, q, .02, "3d4244")
            for p in pts[1:-1]:
                m.column(p[0], p[1], p[2]-.6, .13, .45, lit("ffe3b5"), 6)


def build(m):
    garage(m)
    apartments(m)
    highball(m)
    cinema(m)
    plaza(m)
    with m.drape():
        # Crown positions and heights from the lidar returns along each kerb.
        for y, h in [(-57, 4.6), (-49, 5.4), (-39, 4.6), (-31, 4.6), (-21, 5.1), (-11, 5.2), (20, 4.8),
                     (26, 7.4), (32, 7.6), (39, 8), (46, 5.7), (53, 5.4), (61, 8.6)]:
            m.tree(41.24, y, .2, h, "elm")
        for x, h in [(-11, 5.1), (-1.5, 5.6), (6, 6), (15, 5.6), (25, 6.6), (34, 5.4)]:
            m.tree(x, 86, .1, h, "elm")
        for y, h in [(-65, 6), (-55, 5.5), (-46, 6), (-37, 5.5), (-28, 6.6)]:
            m.tree(-37.2, y, .1, h, "elm")
