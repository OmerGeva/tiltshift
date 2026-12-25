"""900 16th Street NW: a stone office block with a faceted glass church porch."""
from art import ashlar, metal, glass, warm, rectangle

PLACE = dict(
    name='900 16th Street NW',
    at=[-77.0369927, 38.9017266],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1, -2, 14, 18.45, 57, -42],
)

marble = ashlar("d9dcdd")
pale = "e3e4e2"
lime = ashlar("cdbea6")
buff = "d8cbb5"
bronze = metal("4b3b31")
roofing = "c9c4b8"
green = "6f7a49"
panes = [glass("4f7182"), glass("5b7d8c"), glass("466573")]
shop = glass("3a4850")
room = warm("8a8878")

BASE, FLOOR, MAIN, ROOF, TOP = 8.6, 3.45, 29.3, 33.1, 39.1
LOWER = BASE+5*FLOOR

# Generalized survey outline, counterclockwise from the southwest corner.
PLAN = [(-11.2,-29.9),(15.4,-29.9),(15.5,15.2),(12.4,15.2),(12.4,27.35),
        (-18.4,27.35),(-18.4,2.3),(-11.2,2.3)]


def pane(i, j, side):
    """Same occupied rooms at every scale, scattered by bay, floor and side."""
    k = (i*37+j*61+side*23+i*j*17) % 29
    return room if k < 5 else panes[k % 3]


def tiers(m, w, pairs, floors, side, z=BASE, projecting=True):
    """Paired tall windows between broad piers, tied into two-storey tiers."""
    step = w.length/pairs
    size = step*.325
    top = z+floors*FLOOR
    for j in range(floors):
        # The lower storey of each pair sits directly on its belt course.
        low = z+j*FLOOR+(.22 if (floors-j) % 2 == 0 else .14)
        for i in range(2*pairs):
            s = step*(i//2+.5)+(-.226 if i % 2 == 0 else .226)*step
            if m.detail:
                w.panel(s, low, size+.14, 2.9, bronze, .04)
            w.panel(s, low+.07, size, 2.76, pane(i, j, side), .075)
            if m.detail:
                w.panel(s, low+.55, size, .08, bronze, .1)
    if not projecting:
        return
    for i in range(pairs+1):
        s = min(max(i*step, .23), w.length-.23)
        w.box(s, z, .46, .34, top-z, lime, .13)
    if m.detail:
        for i in range(pairs):
            w.box((i+.5)*step, z, .27, .2, top-z-.4, buff, .08)
    for j in range(floors-2, -1, -2):
        if j:
            w.box(w.length/2, z+j*FLOOR-.42, w.length, .46, .46, buff, .2)
    w.box(w.length/2, top-.42, w.length+.3, .6, .72, buff, .16)


def storefronts(m, w, widths, side, entrance=None):
    """Two-storey marble frame with bronze shop windows and light panels."""
    gap = (w.length-sum(widths))/(len(widths)+1)
    s = gap
    for i, width in enumerate(widths):
        c = s+width/2
        w.panel(c, .25, width+.1, 7.05, bronze, .05)
        w.panel(c, 5.35, width-.3, 1.8, room if (i+side) % 3 == 0 else shop, .1)
        if i == entrance:
            for u, d in ((-.37, .2), (0, .44), (.37, .2)):
                w.panel(c+u*width, .4, width*d, 3.55, room if u == 0 else shop, .1)
            w.box(c, 4.25, width+1.1, 2.3, .68, bronze, 1.2)
            w.model.light(*w.xy(c, 1.6), 3.9, 7, "ffd19a")
        else:
            w.panel(c, .5, width-.3, 3.35, room if (i+side) % 4 == 1 else shop, .1)
            w.panel(c, 4.42, width-.25, .55, warm("d3ddd5"), .1)
        if m.detail:
            if width > 3:
                w.panel(c, 5.35, .14, 1.8, bronze, .14)
                if i != entrance:
                    for u in (-.27, .27):
                        w.panel(c+u*width, .5, .13, 3.35, bronze, .14)
            if i != entrance:
                w.panel(c, 3.3, width-.3, .1, bronze, .15)
        s += width+gap
    if m.detail:
        w.panel(w.length/2, -.2, w.length, .5, "b7babb", .06)
        w.panel(w.length/2, 7.72, w.length, .07, "b4b8ba", .05)


def corner(m, x, y, w, d, outer):
    """Bronze framed bay filling a notch in the stone block, with a planted top."""
    ring = rectangle(x, y, w, d)
    top = LOWER-.2
    m.prism(ring, BASE, top, panes[1], green)
    walls = m.walls(ring)
    for k in outer:
        q = walls[k]
        for j in range(5):
            if (j*3+k+(y > 0)) % 5 < 2:
                q.panel(q.length/2, BASE+j*FLOOR+.5, q.length-.3, 2.6, room, .04)
            q.box(q.length/2, BASE+(j+1)*FLOOR-.45, q.length+.1, .16, .36, bronze, .06)
        for s in (.09, q.length/2, q.length-.09) if m.detail else (.09, q.length-.09):
            q.box(s, BASE, .18, .18, top-BASE, bronze, .07)


def porch(m):
    """Original folded glass composition: a jagged screen climbing north."""
    tint = [glass("7fa9ba"), glass("40555f"), glass("a3c6d1"), glass("5d7f8b")]
    peaks = [11.2, 12.4, 13.2, 14.5, 17.0, 21.8]
    n = len(peaks)
    y0, step = 15.35, 11.85/n
    back = 12.45
    foot = [(14.5+.35*(i % 2), y0+i*step, -.6) for i in range(n+1)]
    waist = [(16.3-.6*(i % 2), y0+i*step, 3.4+1.5*(i % 2)) for i in range(n+1)]
    dips = [(14.0, y0+i*step, z) for i, z in enumerate((7.5, 8.1, 8.7, 9.4, 10.4, 12.0, 14.6))]
    bars = []
    for i, height in enumerate(peaks):
        a, b, c, d = waist[i], waist[i+1], dips[i+1], dips[i]
        tip = (13.0, y0+(i+.5+.05*i)*step, height)
        ridge = (15.9, y0+(i+.5)*step, 7.0+.55*i)
        m.quad(foot[i], foot[i+1], b, a, room if i in (1, 3, 4) else tint[1])
        for k, (p, q) in enumerate(((a, b), (b, c), (c, tip), (tip, d), (d, a))):
            m.tri(p, q, ridge, tint[(k+i) % 4])
            bars.append((p, ridge))
        bars += [(foot[i], a), (a, b), (a, d), (d, tip), (tip, c)]
        # Return each jagged edge to the wall so the screen has a closed top.
        for p, q in ((d, tip), (tip, c)):
            m.quad(p, q, (back, q[1], q[2]), (back, p[1], p[2]), tint[1])
    for i, order in ((0, 1), (n, -1)):
        side = [(back, waist[i][1], -.6), foot[i], waist[i], dips[i],
                (back, waist[i][1], dips[i][2])][::order]
        for k in range(1, 4):
            m.tri(side[0], side[k], side[k+1], tint[1])
    if m.detail:
        for p, q in bars:
            m.beam(p, q, .06, "2e393e", 3)
    m.light(16.4, 21.3, 2.6, 6, "ffd9a8")


def rooftop(m):
    # Glazed ninth floor, wrapped around the west service well.
    plan = [(-11.2,-23.4),(8.3,-23.4),(8.3,7.6),(5,7.6),(5,27.3),(-8,27.3),
            (-8,6),(-11.2,6),(-11.2,-2.5),(-1.6,-2.5),(-1.6,-8.4),(-11.2,-8.4)]
    m.prism(plan, MAIN, ROOF, lime, roofing)
    for k, w in enumerate(m.walls(plan)[:4]):
        n = max(1, round(w.length/3.2))
        step = w.length/n
        for i in range(n):
            w.panel((i+.5)*step, MAIN+.25, step-.35, 2.75, pane(i, k, 6), .06)
            if m.detail:
                w.panel((i+.5)*step, MAIN+.25, .1, 2.75, bronze, .1)
    # Planted roof kept inside pale paving at every edge.
    planted = [(-9.8,-22),(6.9,-22),(6.9,6.2),(3.6,6.2),(3.6,25.9),(-6.6,25.9),
               (-6.6,3.4),(-9.8,3.4),(-9.8,-1.1),(-.2,-1.1),(-.2,-9.8),(-9.8,-9.8)]
    m.cap(planted, ROOF+.12, green)
    # Pergola: outer beam on slim posts, cross beams, open sky between.
    z = ROOF-.55
    m.box(-0.05, -26.1, z, 22.3, .5, .5, buff)
    m.box(11.1, -8.65, z, .5, 34.6, .5, buff)
    m.box(9.7, 8.4, z, 3.3, .5, .5, buff)
    for i in range(7):
        x = -10.9+3.2*i
        m.box(x, -24.65, z+.03, .32, 2.45, .42, buff)
        if i % 2 == 0:
            m.box(x, -26.1, MAIN, .34, .34, z-MAIN, buff)
    for i in range(10):
        y = -23.2+3.2*i
        m.box(9.57, y, z+.03, 2.5, .32, .42, buff)
        if i % 2 == 0:
            m.box(11.1, y, MAIN, .34, .34, z-MAIN, buff)
    m.box(11.1, -26.1, MAIN, .4, .4, z-MAIN, buff)
    # Hipped skylight and the small open shaft to its north.
    m.box(-2.1, 9.8, ROOF, 5, 8.8, .45, pale)
    a, b = rectangle(-2.1, 9.8, 4.2, 8), rectangle(-2.1, 9.8, .3, 4)
    m.prism(a, ROOF+.45, ROOF+1.55, glass("628697"), roof=b)
    m.box(-2.7, 23.2, ROOF, 4, 2.6, .6, pale)
    m.box(-2.7, 23.2, ROOF+.6, 2.8, 1.4, .05, "343b3e")
    # Highest enclosure, then the screened plant court beside the alley.
    m.box(-10.4, 10, MAIN, 5.8, 7.8, TOP-MAIN, "cbc8bf", top="d9d6ce")
    m.box(-9.6, 7.8, TOP-.02, 3, 1.4, .04, "4b5254")
    for x, y, w, d in ((-13.2,27.15,10.2,.3),(-18.25,20.7,.3,13),(-13.2,14.15,10.2,.3)):
        m.box(x, y, MAIN, w, d, ROOF-MAIN, lime, top=pale)
    m.box(-14, 17.7, MAIN, 6.4, 5, 2.7, "bcc3c4")
    for x in (-15.6, -12.4):
        m.column(x, 17.7, MAIN+2.7, 1.35, .45, "566166", 12 if m.detail else 7)
    m.box(-13.4, 25.3, MAIN, 6.6, 1.9, 2, "aeb6b8")
    m.box(-11, 22.3, MAIN, 2.6, 2.1, 1.7, "ccd0cf")
    m.box(-15.9, 22.3, MAIN, 2.6, 2, 1.5, "969fa2")
    m.box(-15.6, 8, MAIN, 1.3, 8.8, 1.5, "c3c9ca")
    m.box(-6.5, -5.4, MAIN, 6, 1.6, 1.7, "bec5c6")
    if m.detail:
        for x in (-15.6, -12.4):
            m.column(x, 17.7, MAIN+3.15, .45, .12, "aab1b2", 8)
        for y in (5.2, 8, 10.8):
            m.box(-16.6, y, MAIN, .9, 1.1, 1.1, "8f999c")
        for x, y in ((-7,-14),(2,-16),(4,-3),(1,17)):
            m.box(x, y, ROOF+.12, .7, .7, .4, "d8d8d2")


def build(m):
    # Street base on the full surveyed outline.
    m.prism(PLAN, -1.5, BASE, marble, pale)
    walls = m.walls(PLAN)
    storefronts(m, walls[0], [4.6, 4.6, 4.6, 4.6, 2.4], 1)
    storefronts(m, walls[1], [2.4, 4.6, 4.6, 2.4, 5.4, 2.4, 4.6, 4.6, 2.4], 2, 4)
    for w in walls[:2]:
        w.box(w.length/2, BASE-.3, w.length+.24, .3, .38, pale, .02)

    # Stone block with a notch at each street corner and a lower church range.
    upper = [(-11.15,-29.5),(12.1,-29.5),(12.1,-26.5),(15.05,-26.5),(15.05,12),
             (12.1,12),(12.1,15.2),(9,15.2),(9,27.3),(-18.35,27.3),(-18.35,2.35),(-11.15,2.35)]
    m.prism(upper, BASE, MAIN, lime, roofing)
    u = m.walls(upper)
    tiers(m, u[0], 7, 6, 1)
    tiers(m, u[3], 12, 6, 2)
    tiers(m, m.wall((9,15.25),(9,27.25)), 4, 1, 3, LOWER, False)
    church = [(9,15.2),(12.2,15.2),(12.2,27.3),(9,27.3)]
    m.prism(church, BASE, LOWER, lime, roofing)
    tiers(m, m.walls(church)[1], 4, 5, 4)
    corner(m, 13.5, -28.05, 2.8, 2.9, (0, 1))
    corner(m, 13.5, 13.55, 2.8, 3, (1, 2))
    # Plain alley elevations with single punched windows.
    for side, w, n in ((7, u[9], 7), (8, u[11], 9)):
        step = w.length/n
        for j in range(6):
            for i in range(n):
                w.panel((i+.5)*step, BASE+j*FLOOR+.75, 1.5, 1.95, pane(i, j, side), .05)
    # Roof edge.
    for k in (0, 3, 8, 9, 11):
        w = u[k]
        w.box(w.length/2, MAIN, w.length, .35, .55, buff, -.18)
    porch(m)
    rooftop(m)
