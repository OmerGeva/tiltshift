"""Church of the True Light, Singapore. Perak Road is on the negative Y side
and Dickson Road is on the negative X side. The tower stands on their corner."""
from math import cos, pi, sin, sqrt

from art import circle, clay, glass, leaf, pavers, rectangle, warm

LEFT, FRONT, BACK = -6.32, -11.22, 11.22  # the matched footprint
CUT = 6.1                                 # chamfer behind the tower
GABLE, MID, END = 9.4, 15.2, 21.7         # estimated Perak Road divisions
REAR = -.2                                # back of the lower Perak Road wing

OUTLINE = [(LEFT, FRONT+CUT), (LEFT+CUT, FRONT), (END, FRONT), (END, REAR),
           (GABLE, REAR), (GABLE, BACK), (LEFT, BACK)]

PLACE = dict(
    name="Church of the True Light", at=[103.85397748, 1.30527879], angle=-126.23,
    group="attraction", view=[3, -4, 10, 20.2, 60, 160], detail=52,
    replace=[OUTLINE],
    lot=dict(ground=[(LEFT-1, FRONT+CUT-.5), (LEFT+CUT-.5, FRONT-1), (END+.9, FRONT-1),
                     (END+.9, REAR+.9), (GABLE+.9, REAR+.9), (GABLE+.9, BACK+.3),
                     (LEFT-1, BACK+.3)], surface="plaza"))

WALL = "ebe5da"
SHADE = "cfc7ba"
RED = "8d333b"
FRAME = "4b3b34"
PANE = glass("35453f")
GREEN = glass("2f6b51")
GLOW = warm("66705c")
TILE = clay("8c5a48")
DARK_TILE = clay("65443c")
ROOF = "b9b3a8"
WHITE = "f7f5ee"
SLAB = 3.95  # underside of the upper floors
FLAT = 12.6  # flat roof behind the Dickson Road parapet


def shape(w, points, out, tint):
    """A convex upright panel. Points are (along, height), counterclockwise."""
    first = w.pt(*points[0], out)
    for a, b in zip(points[1:], points[2:]):
        w.model.tri(first, w.pt(*a, out), w.pt(*b, out), tint)


def pointed(s, z, width, h, n=4):
    """A lancet. Each side is an arc centred on the opposite springing point."""
    r = width/2
    rise = r*sqrt(3)
    side = [(s-r+width*cos(pi/3*i/n), z+h-rise+width*sin(pi/3*i/n)) for i in range(n+1)]
    return [(s-r, z), (s+r, z), *side, *[(2*s-x, y) for x, y in side[-2::-1]]]


def lancet(m, w, s, z, width, h, light=False):
    n = 4 if m.detail else 2
    if m.detail:
        shape(w, pointed(s, z, width, h, n), .04, FRAME)
        w.box(s, z-.14, width+.45, .24, .14, RED, .1)
    shape(w, pointed(s, z+.07, width-.16, h-.17, n), .08, GLOW if light else PANE)
    if m.detail:
        w.box(s, z, .07, .05, h-.3, FRAME, .1)
        rows = int(h/.55)
        for i in range(1, rows):
            y = z+i*.5
            if y < z+h-width*.75:
                w.panel(s, y, width-.12, .045, FRAME, .115)


def casement(m, w, s, z, width, h, light=False, vent=False):
    if m.detail:
        w.panel(s, z, width, h, FRAME, .04)
    leaves = max(1, round(width/.95))
    each = width/leaves
    # The same single leaf stays lit when the dark panes merge at a distance.
    if m.detail:
        for i in range(leaves):
            u = s-width/2+(i+.5)*each
            w.panel(u, z+.07, each-.12, h-.14, GLOW if light and i == leaves//2 else PANE, .08)
            for j in (1, 2, 3):
                w.panel(u, z+j*h/4, each-.12, .04, FRAME, .105)
        w.box(s, z-.13, width+.3, .22, .13, RED, .09)
        if vent:
            for j in range(3):
                w.panel(s, z+h+.2+j*.12, width, .05, SHADE, .05)
    else:
        w.panel(s, z, width, h, PANE, .06)
        if light:
            u = s-width/2+(leaves//2+.5)*each
            w.panel(u, z+.07, each-.12, h-.14, GLOW, .1)


def round_window(m, w, s, z, r):
    n = 14 if m.detail else 8
    if m.detail:
        shape(w, circle(s, z, r+.1, n), .04, SHADE)
    shape(w, circle(s, z, r, n), .08, PANE)


def canopy(m, w, a, b, z, depth=.95):
    """Thin concrete sunshade with rounded ends and a painted edge."""
    r = .55 if m.detail else 0
    path = [(a, 0), (a, depth-r)]
    if r:
        path += [(a+r*(1-cos(t)), depth-r+r*sin(t)) for t in (pi/6, pi/3, pi/2)]
        path += [(b-r*(1-cos(t)), depth-r+r*sin(t)) for t in (pi/2, pi/3, pi/6)]
    path += [(b, depth-r), (b, 0)]
    ring = [w.xy(s, out) for s, out in path]
    w.model.prism(ring, z, z+.2, RED, bottom=True)


def coping(w, a, b, z):
    w.box((a+b)/2, z, b-a, .46, .16, RED, -.12)


def parapet(m, w, a, b, z, top):
    w.box((a+b)/2, z, b-a, .28, top-z, WALL, -.14)
    coping(w, a, b, top)


def stepped(m, w, mid, z, widths, rise=.36):
    """Stepped centre of a parapet, with the finial cross and its thin mast."""
    for i, width in enumerate(widths):
        w.box(mid, z+i*rise, width, .3, rise, WALL, -.14)
        above = widths[i+1] if i+1 < len(widths) else 0
        for side in (-1, 1):
            t = (width-above)/2
            w.box(mid+side*(above+t)/2, z+(i+1)*rise, t, .44, .12, RED, -.13)
    top = z+len(widths)*rise
    x, y = w.xy(mid, -.14)
    cross(m, x, y, top, 1.35, w.angle)
    m.beam((x, y, top+1.3), (x, y, top+2.9), .035, WHITE, 4)


def cross(m, x, y, z, h, angle, size=None):
    t = size or h*.1
    m.box(x, y, z, t, t, h, WHITE, angle)
    m.box(x, y, z+h*.62, h*.62, t, t, WHITE, angle)


def arcade(m, w, stops, depth, head=SLAB):
    """Open five-foot way: piers at the street and a darker wall set back."""
    for s in stops:
        w.box(s, 0, .62, .62, head, WALL, -.31, top=False)
    for a, b in zip(stops, stops[1:]):
        s, width = (a+b)/2, b-a-1.25
        w.panel(s, .7, width, 2.3, PANE, -depth+.05)
        if m.detail:
            w.panel(s, 2.95, width, .12, FRAME, -depth+.09)
            w.panel(s, .7, .1, 2.3, FRAME, -depth+.09)
            w.box(s, 1.02, b-a-.62, .05, .05, FRAME, -.2)
            count = int((b-a-.62)/.42)
            for i in range(1, count):
                u = a+.31+(b-a-.62)*i/count
                w.panel(u, .08, .05, .95, FRAME, -.2)


def hall(m):
    ring = [(LEFT, FRONT+CUT), (LEFT+CUT, FRONT), (GABLE, FRONT), (GABLE, BACK), (LEFT, BACK)]
    m.prism(ring, SLAB, FLAT, WALL, cap=ROOF, bottom=True)
    # Ground-floor rooms sit behind the covered walk.
    m.prism([(LEFT+2, -3.2), (LEFT+CUT+1, FRONT+2), (GABLE, FRONT+2), (GABLE, BACK), (LEFT+2, BACK)],
            0, SLAB, SHADE, cap=False)
    m.box(LEFT+1.31, BACK-.12, 0, 1.38, .24, SLAB, SHADE, top=False)

    perak = m.wall((LEFT+CUT, FRONT), (GABLE, FRONT))
    n = perak.length
    mid, eave, peak = n/2, 14.05, 17.8
    front = [(0, FLAT), (n, FLAT), (n, eave), (mid, peak), (0, eave)]
    shape(perak, front, 0, WALL)
    inner = m.wall((GABLE, FRONT+.35), (LEFT+CUT, FRONT+.35))
    shape(inner, front, 0, WALL)
    for s, face in ((n, 1), (0, -1)):
        a, b = perak.pt(s, FLAT), perak.pt(s, FLAT, -.35)
        c, d = perak.pt(s, eave, -.35), perak.pt(s, eave)
        m.quad(*((a, b, c, d) if face > 0 else (b, a, d, c)), WALL)
    # Sloping painted coping, one closed strip on each side.
    for (s1, z1), (s2, z2) in (((-.08, eave), (mid, peak)), ((mid, peak), (n+.08, eave))):
        o, i = .1, -.45
        m.quad(perak.pt(s1, z1+.17, o), perak.pt(s2, z2+.17, o), perak.pt(s2, z2+.17, i), perak.pt(s1, z1+.17, i), RED)
        m.quad(perak.pt(s1, z1-.03, o), perak.pt(s2, z2-.03, o), perak.pt(s2, z2+.17, o), perak.pt(s1, z1+.17, o), RED)
        m.quad(perak.pt(s2, z2-.03, i), perak.pt(s1, z1-.03, i), perak.pt(s1, z1+.17, i), perak.pt(s2, z2+.17, i), RED)
    x, y = perak.xy(mid, -.17)
    m.box(x, y, peak+.1, .55, .5, .35, RED)
    cross(m, x, y, peak+.45, 1.75, 0)
    # Small relief cross below the apex. The lettering around it is left out.
    perak.box(mid, 15.98, .16, .12, 1.0, WHITE, .06)
    perak.box(mid, 16.55, .62, .12, .16, WHITE, .06)

    # Tiled main roof behind the front gable.
    x0, x1, xm = LEFT+CUT+.05, GABLE-.02, (LEFT+CUT+GABLE)/2
    y0, y1, low, high = FRONT+.35, BACK, 13.3, 17.1
    m.quad((x0, y1, FLAT), (x0, y0, FLAT), (x0, y0, low), (x0, y1, low), WALL)
    m.quad((x1, y0, FLAT), (x1, y1, FLAT), (x1, y1, low), (x1, y0, low), WALL)
    back = m.wall((x1, y1), (x0, y1))
    w = back.length
    shape(back, [(0, FLAT), (w, FLAT), (w, low), (w/2, high), (0, low)], 0, WALL)
    o, drop = .3, .3*(high-low)/(xm-x0)
    m.quad((x1+o, y0, low-drop), (x1+o, y1, low-drop), (xm, y1, high), (xm, y0, high), TILE)
    m.quad((x0-o, y1, low-drop), (x0-o, y0, low-drop), (xm, y0, high), (xm, y1, high), TILE)
    m.box(xm, (y0+y1)/2, high-.06, .34, y1-y0, .2, DARK_TILE)

    canopy(m, perak, .1, n, 7.2)
    canopy(m, perak, .1, n, 11.75)
    if m.detail:
        perak.box(mid, 4.78, n-.6, .14, .1, RED, .05)
        perak.box(mid, 8.86, n-.6, .14, .1, RED, .05)
    lancet(m, perak, 1.55, 4.95, 1.1, 2.1)
    casement(m, perak, mid, 4.95, 2.8, 2.15, True)
    lancet(m, perak, n-1.55, 4.95, 1.1, 2.1)
    casement(m, perak, 1.55, 9.0, 1.05, 2.1)
    casement(m, perak, mid, 9.35, 2.2, 1.75)
    casement(m, perak, n-1.55, 9.0, 1.05, 2.1, True)
    lancet(m, perak, 1.55, 12.35, 1.0, 1.95)
    lancet(m, perak, mid, 12.35, 2.0, 3.15, True)
    lancet(m, perak, n-1.55, 12.35, 1.0, 1.95)
    arcade(m, perak, [.35, 2.9, 6.2, n-.31], 2)

    dickson = m.wall((LEFT, BACK), (LEFT, FRONT+CUT))
    n = dickson.length
    parapet(m, dickson, 0, n, FLAT, 13.4)
    stepped(m, dickson, 7.1, 13.4, [6.4, 4.3, 2.2])
    canopy(m, dickson, .05, n-.1, 7.2)
    canopy(m, dickson, .05, n-.1, 11.75)
    for s, width, light in ((2.1, 3.2, False), (6.5, 4.3, True), (11.35, 3.7, False)):
        casement(m, dickson, s, 4.95, width, 2.05, light)
    for s, width, light in ((1.8, 1.7, True), (4.75, .8, False), (6.55, 1.8, False),
                            (8.35, .8, False), (11.5, 3, True)):
        casement(m, dickson, s, 9.2, width, 1.75, light, True)
    lancet(m, dickson, n-1.35, 4.95, 1.1, 2.1)
    lancet(m, dickson, n-1.35, 9.1, 1.1, 2.3)
    if m.detail:
        dickson.box(n/2, 4.78, n-.5, .14, .1, RED, .05)
        dickson.box(n/2, 8.95, n-.5, .14, .1, RED, .05)
    arcade(m, dickson, [.31, 4.1, 8.8, 13, n-.31], 2)
    for y in (6, -1):
        m.light(LEFT+1, y, 3.3, 3.6, "ffd199")


def wing(m, x0, x1, top, slab):
    """One of the two lower sections along Perak Road."""
    y = (FRONT+REAR)/2
    m.box((x0+x1)/2, y, slab, x1-x0, REAR-FRONT, top-.75-slab, WALL, top=ROOF)
    m.box((x0+x1)/2, y+1, 0, x1-x0, REAR-FRONT-2, slab, SHADE, top=False, bottom=False)
    w = m.wall((x0, FRONT), (x1, FRONT))
    parapet(m, w, 0, w.length, top-.75, top)
    return w


def annex(m):
    w = wing(m, GABLE, MID, 13.05, SLAB)
    n = w.length
    canopy(m, w, .05, n, 7.2)
    canopy(m, w, .05, n, 11.45)
    for z in (6.05, 10.2):
        round_window(m, w, 1.15, z, .5)
    casement(m, w, 3.9, 4.95, 2.5, 2.05, True)
    casement(m, w, 3.9, 9.3, 2.2, 1.5)
    arcade(m, w, [.31, 2.1, n-.31], 2)
    # Rounded entrance canopy.
    canopy(m, w, 2, n+.4, 3.35, .98)
    m.light(*w.xy(3.8, -.8), 3, 3.6, "ffd199")
    for a, b in (((GABLE+.3, REAR-.1), (MID-.1, REAR-.1)), ((MID-.1, REAR-.1), (MID-.1, FRONT+.3))):
        for z in (12.75, 13.3) if m.detail else (13.3,):
            m.beam((*a, z), (*b, z), .035, "8e8a84", 4)
        if m.detail:
            for i in range(6):
                x, y = (u+(v-u)*i/5 for u, v in zip(a, b))
                m.box(x, y, 12.3, .06, .06, 1.02, "8e8a84")
    if m.detail:
        w.box(n/2, 13.75, n-.2, .05, .05, FRAME, -.14)
        for i in range(6):
            w.box(.15+i*(n-.3)/5, 13.2, .05, .05, .56, FRAME, -.14)

    w = wing(m, MID, END, 11.75, 3.7)
    n = w.length
    canopy(m, w, .05, n-.05, 6.65)
    canopy(m, w, .05, n-.05, 10.35)
    stepped(m, w, n/2, 11.75, [4.2, 2.8, 1.4], .3)
    for z, light in ((4.6, False), (8.3, True)):
        for i, s in enumerate((1.75, n-1.75)):
            casement(m, w, s, z, 2.1, 1.65, light and i == 0)
    arcade(m, w, [.31, n/2, n-.31], 2, 3.7)
    if m.detail:
        w.box(n/2, 8.1, n-.5, .14, .1, RED, .05)
        w.box(n/2, 4.4, n-.5, .14, .1, RED, .05)
    side = m.wall((END, FRONT), (END, REAR))
    # Plain end wall over the lane, and the side of the taller middle section.
    parapet(m, side, 0, side.length, 11, 11.75)
    for z in (4.6, 8.3):
        casement(m, side, 3, z, 1.1, 1.5)
        casement(m, side, 7, z, 2.1, 1.5, z > 5)
    rear = m.wall((END, REAR), (GABLE, REAR))
    for z in (1.1, 4.8, 8.5):
        for i, s in enumerate((1.9, 4.8, 8, 10.6)):
            casement(m, rear, s, z, 1.3, 1.5, (i*5+int(z)) % 7 == 1)
    court = m.wall((GABLE, REAR), (GABLE, BACK))
    for z in (1.1, 5.1, 9.2):
        for i, s in enumerate((2, 5.6, 9.2)):
            casement(m, court, s, z, 1.6, 1.7, (i*3+int(z)) % 8 == 4)
    # Small rooftop plant on the lowest roof.
    m.box(18.3, -3, 11, 2.2, 1.6, 1.15, "a5a49f")


def tower(m):
    a = -pi/4
    c, s = cos(a), sin(a)
    # Centre of the chamfer, then local across and inward directions.
    px, py = LEFT+CUT/2, FRONT+CUT/2
    inward = (sqrt(.5), sqrt(.5))

    def block(width, depth, z, top, out, tint, **kw):
        k = depth/2-out
        ring = rectangle(px+inward[0]*k, py+inward[1]*k, width, depth, a)
        m.prism(ring, z, top, tint, **kw)
        return ring

    lower = block(8.62, 5.2, SLAB-.1, 13.75, .18, WALL, bottom=True)
    shaft = block(7.8, 4.9, 13.75, 22.2, .18, WALL, cap=False)
    front, right, rear, left = m.walls(shaft)
    base = m.wall(*lower[:2])
    # Red coping only on the narrow shoulders. The street face runs through.
    for u in (.17, base.length-.17):
        base.box(u, 13.75, .5, 5.36, .17, RED, -2.6)

    # Tall stair window, one pointed panel divided by a mullion and transoms.
    mid, low, high, width = front.length/2, 5.2, 21.4, 2.75
    spring = high-.95

    def glazing(inset, out, tint):
        r = width/2-inset
        points = [(mid-r, low+inset), (mid+r, low+inset), (mid+r, spring), (mid+r*.72, spring+.56),
                  (mid, high-inset), (mid-r*.72, spring+.56), (mid-r, spring)]
        shape(front, points, out, tint)

    glazing(0, .07, FRAME)
    glazing(.13, .11, GREEN)
    step = (spring-low)/28
    for i in (4, 5, 11, 18, 19, 25):
        side = -1 if i % 2 else 1
        front.panel(mid+side*.64, low+i*step+.05, 1.14, step-.1, warm("477a5c"), .135)
    if m.detail:
        for i in range(1, 29):
            front.panel(mid, low+i*step-.035, width-.2, .07, FRAME, .16)
    front.panel(mid, low, .13, high-low-.2, FRAME, .165)
    # Blank fascia where the building carries its name.
    base.box(base.length/2, 4.12, 6.1, .1, .55, "ded6c8", .03)
    if m.detail:
        base.box(base.length/2, SLAB-.14, 8.62, .1, .14, SHADE, .05)

    # Paired louvre slots on the flanks, in two tiers.
    for w in (left, right, rear):
        for t in (-.75, .75):
            for z, h in ((17.9, 3.35), (14.9, 2.5)):
                if w is rear and z < 17:
                    continue
                shape(w, pointed(w.length/2+t, z, .72, h, 2), .05, FRAME)
                if m.detail:
                    for i in range(1, int(h/.36)-1):
                        w.box(w.length/2+t, z+i*.36, .66, .1, .08, SHADE, .07)

    # Broad flat eaves and a low hipped tile roof.
    k = 4.9/2-.18
    cx, cy = px+inward[0]*k, py+inward[1]*k
    eaves = rectangle(cx, cy, 10, 7.1, a)
    m.prism(eaves, 22.2, 22.5, "d8cdbd", cap=False, bottom=True)
    rim = rectangle(cx, cy, 10.2, 7.3, a)
    ridge = rectangle(cx, cy, 3, .1, a)
    m.prism(rim, 22.5, 22.66, DARK_TILE, bottom=True, cap=False)
    m.prism(rim, 22.66, 24.05, DARK_TILE, roof=ridge)
    if m.detail:
        for p, q in zip(rim, ridge):
            m.beam((*p, 22.7), (*q, 24.08), .1, "513731", 4)
        for w in m.walls(rim):
            count = int(w.length/.5)
            for i in range(count):
                w.box((i+.5)*w.length/count, 22.6, .2, .16, .14, "513731", .03)
    cross(m, cx, cy, 23.95, 1.9, a, .2)

    # Corner porch: two piers, the set-back wall and the standing cross.
    for u in (.4, base.length-.4):
        base.box(u, 0, .8, .7, SLAB-.1, WALL, -.4, top=False)
    recess = m.wall((LEFT+2, -3.2), (LEFT+CUT+1, FRONT+2))
    recess.panel(recess.length/2, .75, 5, 2.1, PANE, .05)
    if m.detail:
        for t in (-1.7, 0, 1.7):
            recess.panel(recess.length/2+t, .75, .1, 2.1, FRAME, .09)
        x, y = base.xy(base.length/2, -.7)
        cross(m, x, y, .1, 3.1, a, .14)
        for i in range(7):
            x, y = base.xy(1.3+i, -.45)
            m.dome(x, y, .08, .5, .55+.12*sin(i*2.1), leaf("5f8446"), 7, 3)
    m.light(*base.xy(base.length/2, -1.4), 3.2, 4.5, "ffd199")


def build(m):
    m.prism(PLACE["lot"]["ground"], .01, .08, pavers("bdb6aa"))
    hall(m)
    annex(m)
    tower(m)
