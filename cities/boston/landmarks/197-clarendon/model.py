"""197 Clarendon, the 1922 John Hancock building. Local +X runs toward Berkeley.

The west front has the portico. The east side is a party wall with the
separate tower at 200 Berkeley, which stays in the survey.
"""
from math import hypot
from art import ashlar, glass, warm, metal, shingle, rectangle, circle, along
from details import archway, flag, hip, lamp

PLACE = dict(name="197 Clarendon", group="building", at=[-71.0739647, 42.3495771],
             angle=19.85, view=[-6, 0, 17, 18.05, 52, 112], detail=80,
             # One survey piece joins this parapet to the neighbor's podium.
             # Clip it at the party wall as well as removing our own parts.
             replace=[[-1.7, -1.4, 80.4, 81.2]],
             buildingCut=[[-1.95, -1.4, 81.0, 81.4]])

STONE = ashlar("ddcfb6")
TRIM = "ebdfc9"
SHADE = "bcab90"
BRONZE = "4a4a46"
PANE = glass("4b626a")
ROOM = warm("5b6c6e")
ROOF = "e6e2d8"
DECK = "8b8d86"
PLANT = "a9afac"
SKY = glass("547279")
BAR = metal("bccac7")
TILE = shingle("96614f")

EAST = 38.5
TOP = 31.0      # roof deck
PARAPET = 34.4
LEDGE = 16.6    # top of the original four storeys
FLOORS = [17.35+3.42*i for i in range(4)]


def room(side, floor, column):
    """The same occupied rooms at both scales."""
    return ROOM if (side*47+floor*31+column*19+floor*column*7) % 11 < 2 else PANE


def pane(w, s, z, width, h, tint, out):
    w.panel(s, z, width, h, tint, out+.05)
    if w.model.detail:
        w.panel(s, z, .08, h, BRONZE, out+.09)
        w.panel(s, z+h*.62, width, .07, BRONZE, out+.09)
        w.panel(s, z-.2, width+.3, .2, TRIM, out+.12)
        w.panel(s, z+h, width+.1, .14, SHADE, out+.07)


def pilaster(w, s, out, width=1.05):
    if not w.model.detail:
        w.model.box(*w.xy(s, out), .9, width, .56, 9.1, STONE, w.angle, False, False)
        w.panel(s, 10, width+.3, 1.2, TRIM, out+.42)
        return
    w.box(s, .9, width+.25, .75, .6, TRIM, out)
    w.box(s, 1.5, width, .56, 8.5, STONE, out)
    # A Corinthian capital reduced to two flared tiers and an abacus.
    w.box(s, 10, width+.08, .66, .5, TRIM, out)
    w.box(s, 10.5, width+.26, .84, .45, SHADE, out)
    w.box(s, 10.95, width+.4, .98, .25, TRIM, out)


def tall_bay(w, s, width, base, side, k):
    """Bronze shopfront of two storeys below a pair of third-floor windows."""
    w.panel(s, 1.35, width, 6.15, BRONZE, base+.04)
    for j in (0, 1, 2):
        x = s+(j-1)*width*.32
        w.panel(x, 4.75, width*.27, 2.5, room(side, 9, k*3+j), base+.09)
        if w.model.detail:
            w.panel(x, 1.75, width*.27, 2.2, PANE, base+.09)
    w.panel(s, 7.75, width+.3, .4, SHADE, base+.06)
    for j in (-1, 1):
        pane(w, s+j*width*.25, 8.6, width*.41, 2, room(side, 8, k*2+(j > 0)), base)


def cornice(w, a, b, out, z, h, reach, dentils=True):
    s, n = (a+b)/2, b-a
    w.box(s, z, n+.2, reach, h*.45, SHADE, out)
    w.box(s, z+h*.45, n+.5, reach*2, h*.55, TRIM, out)
    if dentils and w.model.detail:
        count = round(n/.85)
        for i in range(count):
            w.panel(a+(i+.5)*n/count, z+h*.08, .4, h*.32, TRIM, out+reach*.5+.06)


def portico(w, s, base):
    m = w.model
    front = base+2.55
    for j in range(5):
        w.box(s, .17*j, 18.6-.3*j, 5.6-.7*j, .17, TRIM, base+.6)
    # Dark recessed doors and the row of small screened windows above them.
    w.arch(s, .85, 4.5, 6.7, BRONZE, base+.1)
    if m.detail:
        archway(w, s, 5.3, 2.25, .5, .5, TRIM, SHADE, base+.2, 12)
        for j in (-1, 1):
            w.panel(s+j*.95, .95, 1.1, 2.6, ROOM, base+.16)
    for j in (-1, 1):
        w.panel(s+j*5.4, .85, 2.1, 4.1, BRONZE, base+.1)
        w.panel(s+j*5.4, .95, 1.4, 2.4, ROOM, base+.16)
        w.panel(s+j*5.4, 5.6, 1.5, 1.8, SHADE, base+.1)
    w.panel(s, 7.75, 15.6, .4, SHADE, base+.08)
    for i in range(7):
        w.panel(s+(i-3)*1.98, 8.6, 1.35, 1.95, PANE, base+.08)
    for x in (-7.45, -3.2, 3.2, 7.45):
        px, py = w.xy(s+x, front-.75)
        n = 14 if m.detail else 8
        w.box(s+x, .4, 1.9, 1.9, 1, TRIM, front-.75)
        if m.detail:
            m.column(px, py, 1.4, .82, .22, TRIM, n)
        m.column(px, py, 1.5, .68, 8.35, TRIM, n, .58)
        m.column(px, py, 9.85, .58, 1.1, SHADE, n, .92)
        w.box(s+x, 10.92, 1.75, 1.75, .28, TRIM, front-.75)
    for x in (-8.55, 8.55):
        pilaster(w, s+x, base, .9)
    w.box(s, 11.2, 17.7, 3.2, 1.35, STONE, base+1)
    cornice(w, s-8.9, s+8.9, front, 12.5, .95, .55)
    w.box(s, 12.5, 17.8, 2.6, 1, TRIM, base+1.2)
    w.box(s, 13.4, 16.8, 2.2, 2.75, STONE, base+1.15)
    w.box(s, 16.1, 17.3, 2.6, .35, TRIM, base+1.15)
    if m.detail:
        # Blank panels stand in for the carved date and scrollwork.
        for x, width in ((-6, 3.4), (0, 7), (6, 3.4)):
            w.panel(s+x, 14.1, width, 1.3, SHADE if x else TRIM, base+2.31)
        for x in (-10.7, 10.7):
            lamp(m, *w.xy(s+x, base+2.6), .1, 4.6)
    for x in (-5.3, 0, 5.3):
        m.light(*w.xy(s+x, base+1.4), 8, 7, "ffc27c")


def front(m, side, a, b, corners, centre, recess, base, entrance=False):
    """A pavilion plane from A to B. The bays between sit back by recess."""
    w = m.wall(a, b)
    left, right = corners
    s0 = (left+w.length-right)/2 if entrance else centre[0]
    c0, c1 = s0-centre[1]/2, s0+centre[1]/2
    bays = []
    for u, v in ((left, c0), (c1, w.length-right)):
        step = (v-u)/4
        bays += [(u+(i+.5)*step, step) for i in range(4)]
    solid = [(0, left), (c0, c1), (w.length-right, w.length)]
    open_ = [(left, c0), (c1, w.length-right)]
    # Column positions are shared by every floor above the giant order.
    columns = []
    for s, step in bays:
        columns += [(s-1.1, -recess), (s+1.1, -recess)]
    for u, v in (solid[0], solid[2]):
        columns += [((u+v)/2-1.25, 0), ((u+v)/2+1.25, 0)]
    columns += [(s0+x, 0) for x in (-centre[1]*.35, -1.35, 1.35, centre[1]*.35)]
    for k, (s, out) in enumerate(columns):
        for f, z in enumerate(FLOORS):
            pane(w, s, z, 1.5, 2.15, room(side, f, k), out)
        if not (entrance and k >= 20):
            pane(w, s, 13.7, 1.5, 1.95, room(side, 5, k), base)
    # Original lower storeys.
    for k, (s, step) in enumerate(bays):
        tall_bay(w, s, 3.35, base, side, k)
    for k, (u, v) in enumerate((solid[0], solid[2])):
        tall_bay(w, (u+v)/2, 3.6, base, side, 8+k)
        for s in (u+.95, v-.65):
            pilaster(w, s, base)
    for u, v in open_:
        for i in range(1, 4):
            pilaster(w, u+(v-u)*i/4, base)
    if entrance:
        portico(w, s0, base)
    else:
        for k in range(3):
            tall_bay(w, s0+(k-1)*centre[1]/3, 3.35, base, side, 10+k)
        for k in range(4):
            pilaster(w, s0+(k-1.5)*centre[1]/3.15, base)
    half = w.length/2
    w.box(half, 0, w.length+.4, .7, .9, SHADE, base)
    w.box(half, 11.2, w.length+.2, .7, 1, STONE, base)
    cornice(w, 0, w.length, base, 12.2, .9, .5)
    cornice(w, 0, w.length, base, 15.95, .65, .45, False)
    # Upper cornice breaks forward over the pavilions.
    for u, v in solid:
        cornice(w, u, v, 0, TOP-.55, 1.35, .75)
        w.box((u+v)/2, TOP+.8, v-u, .9, PARAPET-TOP-1.05, STONE, -.45)
        w.box((u+v)/2, PARAPET-.25, v-u+.25, 1.15, .25, TRIM, -.45)
        if m.detail:
            w.panel((u+v)/2, TOP+1.45, (v-u)*.45, 1.05, SHADE, .05)
    for u, v in open_:
        cornice(w, u, v, -recess, TOP-.55, 1.35, .75)
        s, n, back = (u+v)/2, v-u, -recess-.45
        if not m.detail:
            w.box(s, TOP+.8, n, .5, 2, STONE, back)
            continue
        w.box(s, TOP+.8, n, .6, .5, STONE, back)
        w.box(s, TOP+2.45, n, .6, .35, TRIM, back)
        for i in range(4):
            x = u+(i+.5)*n/4
            w.box(x+n/8 if i < 3 else x-n/8, TOP+1.3, .8, .55, 1.15, STONE, back)
            for j in range(-3, 4):
                bx, by = w.xy(x+j*.52, back)
                m.box(bx, by, TOP+1.3, .24, .24, 1.15, TRIM, w.angle, False, False)


def frustum(m, low, z, high, top):
    """The atrium skylight, with rafters ending on the hips."""
    m.prism(low, z, top, SKY, cap=DECK, roof=high)
    for p, q in zip(low, high):
        m.beam((*p, z+.08), (*q, top+.08), .16, BAR, 4)
    m.edge(low, z+.05, .17, BAR, 4)
    m.edge(high, top+.05, .14, BAR, 4)
    if not m.detail:
        return
    for i in range(4):
        a, b, c, d = low[i], low[(i+1) % 4], high[(i+1) % 4], high[i]
        length = hypot(b[0]-a[0], b[1]-a[1])
        ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
        t0 = (d[0]-a[0])*ux+(d[1]-a[1])*uy
        t1 = (c[0]-a[0])*ux+(c[1]-a[1])*uy
        nx, ny = d[0]-a[0]-ux*t0, d[1]-a[1]-uy*t0
        for k in range(1, 26):
            t = length*k/26
            f = min(1, t/t0, (length-t)/(length-t1))
            p = (a[0]+ux*t, a[1]+uy*t)
            m.beam((*p, z+.05), (p[0]+nx*f, p[1]+ny*f, z+(top-z)*f+.05), .06, BAR, 3)
        for k in range(1, 8):
            f = k/8
            m.beam((*along(a, d, f), z+(top-z)*f+.05),
                   (*along(b, c, f), z+(top-z)*f+.05), .05, BAR, 3)


def penthouse(m):
    m.box(-.7, -.1, 38.6, 29.6, 18.7, 2.6, STONE, top=DECK, bottom=False)
    m.edge(rectangle(-.7, -.1, 29.3, 18.4), 41.25, .15, TRIM, 4)
    # Eleven small glazed gables bridge the skylight and penthouse terrace.
    for sign, y0, y1 in ((1, 9.25, 13.2), (-1, -9.45, -14)):
        for i in range(11):
            x = -14.3+27.5*(i+.5)/11
            a, b = x-1.2, x+1.2
            p, q = (x, y0, 41.1), (x, y1, 40.9)
            left = [(a, y0, 39.9), (a, y1, 39.86), q, p]
            right = [(b, y1, 39.86), (b, y0, 39.9), p, q]
            for face in (left, right):
                m.quad(*(face if sign < 0 else face[::-1]), SKY)
            end = [(a, y1, 39.86), (b, y1, 39.86), q]
            m.tri(*(end if sign < 0 else end[::-1]), SKY)
            if m.detail:
                m.beam(p, q, .08, BAR, 3)
                m.beam(end[0], q, .08, BAR, 3)
                m.beam(q, end[1], .08, BAR, 3)
    m.box(-.55, -.2, 41.2, 26.7, 9.4, 3.7, STONE, top=False, bottom=False)
    m.box(-.6, -.2, 41.2, 13.2, 13.6, 3.7, STONE, top=False, bottom=False)
    for i, ring in enumerate((rectangle(-.55, -.2, 26.7, 9.4), rectangle(-.6, -.2, 13.2, 13.6))):
        for j, w in enumerate(m.walls(ring)):
            if j % 2 == i:
                continue
            n = 3
            for k in range(n):
                w.panel((k+.5)*w.length/n, 42, 1.3, 2.05, room(j, 6+i, k), .05)
    # Cross-hipped terracotta roof with a small glazed lantern.
    hip(m, -.55, -.2, 44.9, 27.7, 10.4, 3.4, TILE, 17.2)
    hip(m, -.6, -.2, 44.9, 14.2, 14.6, 4.96, TILE, .1)
    m.box(-.6, -.2, 44.72, 28, 10.7, .17, TRIM)
    m.box(-.6, -.2, 44.7, 14.5, 14.9, .17, TRIM)
    m.box(-.6, -.2, 48.7, 2.8, 2.8, .85, metal("8e9893"))
    m.prism(rectangle(-.6, -.2, 2.9, 2.9), 49.55, 50.35, SKY, roof=rectangle(-.6, -.2, .2, .2))
    for x, y in ((-10.9, 6.6), (9.6, -7)):
        m.column(x, y, 41.2, 1.05, 1.5, PLANT, 12 if m.detail else 8)


def rooftop(m):
    m.box(-.7, -.17, TOP, 51.2, 51.5, 1.75, STONE, top=TRIM, bottom=False)
    frustum(m, [(-25.6, -25.25), (24, -25.25), (24.2, 24.9), (-25.4, 24.9)], 32.8,
            [(-14.4, -14), (13.1, -14), (13.2, 13.2), (-14.3, 13.2)], 39.8)
    penthouse(m)
    for x, y, w, d, top in ((5.3, -27.25, 4.7, 3.2, 33.9), (-33.65, -23.85, 3.6, 6.1, 34),
                            (-33.65, 23.25, 3.6, 6.1, 34), (-6.85, 27.3, 5, 2.8, 34.9),
                            (34.45, 31.3, 8, 12.6, 35), (34.15, -24.25, 7.6, 8.7, 34.3)):
        m.box(x, y, TOP, w, d, top-TOP, STONE, top=ROOF, bottom=False)
        if m.detail:
            m.edge(rectangle(x, y, w, d), top, .1, TRIM, 4)
    # Open cooling yard along the party wall.
    for x, y, w, d in ((30.65, 2.5, .6, 44.8), (37.7, 2.5, .6, 44.8),
                       (34.17, 24.55, 6.44, .6), (34.17, -19.6, 6.44, .6)):
        m.box(x, y, TOP, w, d, 36.7-TOP, SHADE, bottom=False)
    m.box(34.17, 2.5, TOP, 6.4, 43.5, .15, "777a76", bottom=False)
    n = 14 if m.detail else 8
    for y in (-13.8, 2.5, 18.65):
        m.box(34.3, y, TOP+.15, 3.9, 7, 5.25, PLANT, bottom=False)
        m.column(34.3, y, 36.4, 1.55, .5, "87908d", n, cap="4a5251")
        if m.detail:
            for j in range(3):
                dx, dy = circle(0, 0, 1.35, 6)[j]
                m.beam((34.3-dx, y-dy, 36.94), (34.3+dx, y+dy, 36.94), .07, "c1c8c4", 4)
            m.beam((32.7, y+3.5, 35.4), (32.7, y+8.2, 35.4), .3, "c9cdc8", 6)
            m.beam((35.8, y+3.5, 34.7), (35.8, y+8.2, 34.7), .3, "c9cdc8", 6)
    if m.detail:
        # Dark service walk around the pale membrane.
        for x, y, w, d in ((-35.9, 0, .55, 71.8), (-3, -35.6, 65.2, .55), (-3, 35.6, 65.2, .55),
                           (-7, 31.9, .5, 6.8), (6, -32.2, .5, 6.3)):
            m.box(x, y, TOP, w, d, .1, "6c726d", bottom=False)
    flag(m, -34.2, 0, TOP, 14, 1.35)


def build(m):
    # Survey offsets on Stuart Street. The other two fronts use a small estimate.
    upper = [(-39.8, -39.6), (-30.7, -39.6), (-30.7, -38.7), (-8.5, -38.7), (-8.5, -39.6),
             (7.6, -39.6), (7.6, -38.7), (28.4, -38.7), (28.4, -39.6), (EAST, -39.6),
             (EAST, 38.8), (29.1, 38.8), (29.1, 38.5), (7.45, 38.5), (7.45, 38.8),
             (-8.75, 38.8), (-8.75, 38.5), (-30.4, 38.5), (-30.4, 38.8), (-39.8, 38.8),
             (-39.8, 30.1), (-39.5, 30.1), (-39.5, 8.9), (-39.8, 8.9), (-39.8, -9.7),
             (-39.5, -9.7), (-39.5, -30.9), (-39.8, -30.9)]
    m.prism(upper, LEDGE-.1, TOP, STONE, cap=ROOF)
    lower = [(-40.2, -40.6), (EAST, -40.6), (EAST, 39.1), (-40.2, 39.1)]
    m.prism(lower, -.3, LEDGE, STONE, cap=TRIM)
    m.box(38.25, -.4, TOP, .5, 77.8, 2.9, STONE, bottom=False)
    front(m, 0, (-39.8, 38.8), (-39.8, -39.6), (8.7, 8.7), (0, 18.6), .3, .4, True)
    front(m, 1, (-39.8, -39.6), (EAST, -39.6), (9.1, 10.1), (39.35, 16.1), .9, 1.0)
    front(m, 2, (EAST, 38.8), (-39.8, 38.8), (9.4, 9.4), (39.15, 16.2), .3, .3)
    rooftop(m)
