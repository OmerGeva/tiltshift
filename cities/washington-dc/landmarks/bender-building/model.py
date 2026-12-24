"""Bender Building, its street-level podium and the joined 18th Street block."""
from math import hypot
from art import (rectangle, brick, ashlar, metal, glass, warm, turf)

PLACE = dict(
    name='Bender Building',
    at=[-77.0411543, 38.9042353],
    angle=0,
    group='building',
    order=130,
    detail=62,
    replace=[[0, 0, 3, 3]],
    view=[3, -4, 17, 17.95, 50, 34],
)

GROUND = -2.4
PODIUM = 8.4        # two storeys, wider than the tower
SOFFIT = 11.3       # recessed third floor stops here
ROOF = 38.34        # survey median
MAST = 48.38        # survey maximum
SIDE_ROOF = 33.9    # 1111 18th Street, estimated

buff = brick("d3bf9c")
gravel = "b5a78f"
coping = "e6e0d1"
seafoam = "a5c8b3"
frame = "dcded6"
pane = glass("34495a")
recess = glass("2c363d")
panel = metal("c9cccb")
shop = glass("3d4a50")
roomlight = warm("6a604f")
precast = ashlar("c6b9a6")
precast_trim = "d9cebd"
sidepane = glass("3b4850")
white = "e6e4da"
steel = metal("8d9699")

# Sill heights of the nine glazed tower floors. A masonry belt divides 7 from 2.
SILLS = [12.0+2.88*k for k in range(7)] + [32.86, 35.70]
GLAZED = 1.62

TOWER = [(-28.97,-36.35),(22.7,-36.35),(22.63,-.83),(45.4,9.6),(38.2,26.5),
         (7.34,12.35),(10.06,6.53),(9.9,-.19),(-28.97,-.17)]
BASE = [(-32.72,-40.01),(22.73,-40.03),(22.63,-.83),(50.05,7.95),(41.7,27.75),
        (40.76,27.24),(7.34,12.35),(10.06,6.53),(9.9,-.19),(-28.97,-.17),
        (-28.97,-8.43),(-32.6,-8.41)]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1)%len(ring)]
        u = (p[0]-a[0], p[1]-a[1]); v = (b[0]-p[0], b[1]-p[1])
        lu, lv = hypot(*u), hypot(*v)
        n1, n2 = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((p[0]+k*(n1[0]+n2[0]), p[1]+k*(n1[1]+n2[1])))
    return out


def parapet(m, ring, z, h, paint, w=.42):
    """Closed coping with a real inner face, so the roof reads as sunken."""
    inner = inset(ring, w)
    m.cap(ring, z+h, paint, [inner])
    m.sides(inner[::-1], z, inner[::-1], z+h, paint)


def occupied(*key):
    n = 0
    for k in key:
        n = (n*37+k*101+17) % 1009
    return n % 13 < 2


def tower_bays(m, w, side, count, start=0, end=None):
    """Tall framed panels: three windows wide, green spandrels between floors."""
    end = w.length if end is None else end
    step = (end-start)/count
    width = step*.74
    for i in range(count):
        s = start+step*(i+.5)
        for low, high in ((SILLS[0], SILLS[6]+GLAZED), (SILLS[7]-1.08, SILLS[8]+GLAZED)):
            w.panel(s, low, width, high-low, seafoam, .06)
            if m.detail:
                for e in (-1, 1):
                    w.box(s+e*(width/2+.07), low-.14, .14, .3, high-low+.28, frame, .11)
                w.box(s, low-.14, width, .3, .14, frame, .11)
                w.box(s, high, width, .3, .14, frame, .11)
                for e in (-1, 1):
                    w.panel(s+e*width/6, low, .1, high-low, frame, .19)
        for k, z in enumerate(SILLS):
            w.panel(s, z, width, GLAZED, pane, .11)
            for j in range(3):
                if occupied(side, i, k, j):
                    w.panel(s+(j-1)*width/3, z+.06, width/3-.14, GLAZED-.12, roomlight, .15)
            if m.detail:
                w.panel(s, z-.05, width, .09, frame, .17)


def storefront(m, w, side, count, door=None):
    """Glazed shops, a pale fascia and one continuous upper window band."""
    step = w.length/count
    c = w.length/2
    w.panel(c, 5.05, w.length-.9, 2.0, shop, .06)
    for i in range(count):
        s = step*(i+.5)
        w.panel(s, .25, step-.95, 3.35, shop, .06)
        if occupied(side, i, 3) or i == door:
            w.panel(s, .3, step-1.15, 3.2, roomlight, .1)
        for j in range(3):
            if occupied(side, i, 5, j):
                w.panel(s+(j-1)*step/3, 5.1, step/3-.16, 1.9, roomlight, .1)
        if m.detail:
            for j in range(3):
                w.panel(s+(j-1.5)*step/3, 5.05, .13, 2.0, frame, .14)
            w.panel(s, .25, .1, 3.35, frame, .14)
            w.panel(s, 2.85, step-.95, .1, frame, .15)
    w.box(c, 3.85, w.length, .3, .5, panel, .12)
    if m.detail:
        w.box(c, 4.86, w.length-.7, .24, .15, frame, .1)
        w.box(c, 7.08, w.length-.7, .24, .15, frame, .1)


def mushroom(m, x, y, z, r=.55):
    m.column(x, y, z, r*.55, .55, steel, 8, cap=False)
    m.column(x, y, z+.55, r, .4, white, 10, r*.55)


def bender(m):
    m.prism(BASE, GROUND, PODIUM, panel, cap="aeb0aa")
    parapet(m, BASE, PODIUM, .3, coping, .35)
    m.prism(inset(TOWER, .75), PODIUM, SOFFIT, recess, cap=False)
    m.prism(TOWER, SOFFIT, ROOF-.45, buff, cap=gravel, bottom=True)
    m.sides(TOWER, ROOF-.45, TOWER, ROOF, coping)
    parapet(m, TOWER, ROOF-.45, .45, coping)

    t = m.walls(TOWER)
    tower_bays(m, t[0], 0, 9, .5, t[0].length-.5)            # L Street
    tower_bays(m, t[1], 1, 3, 18.6, t[1].length-.4)          # light court
    tower_bays(m, t[2], 2, 4, .5, t[2].length-.5)            # Connecticut wing, south
    tower_bays(m, t[3], 3, 3, .55, t[3].length-.55)          # Connecticut Avenue
    tower_bays(m, t[4], 4, 5, .5, t[4].length-.5)            # Connecticut wing, north
    tower_bays(m, t[7], 7, 6, 1.5, t[7].length-1)            # service lane
    tower_bays(m, t[8], 8, 6, .5, t[8].length-.5)            # 18th Street

    b = m.walls(BASE)
    storefront(m, b[0], 10, 9, door=6)
    storefront(m, b[3], 13, 4, door=0)
    storefront(m, b[11], 21, 5)
    # Garage and loading opening between the podium and the 18th Street block.
    b[9].panel(4.1, 0, 6.2, 3.9, "343638", .06)

    # Canopies: L Street doors, and Connecticut Avenue with a glass pyramid.
    b[0].box(b[0].length*6.5/9, 3.95, 3.9, 3.4, .55, white, 1.75)
    m.light(*b[0].xy(b[0].length*6.5/9, 2.0), 3.5, 5.5, "ffcf96")
    av = b[3]
    av.box(2.9, 3.75, 4.4, 2.6, .65, white, 1.35)
    x, y = av.xy(2.9, 1.35)
    sky = rectangle(x, y, 1.9, 1.9, av.angle)
    for p, q in zip(sky, sky[1:]+sky[:1]):
        m.tri((*p, 4.4), (*q, 4.4), (x, y, 5.35), glass("a9c4c8"))
    m.light(x, y, 3.4, 5, "ffcf96")
    # Planted strips on the podium beside the Connecticut wing.
    lawn = turf("5f9a55")
    m.cap([av.xy(1.0,-.7), av.xy(av.length-.9,-.7), av.xy(av.length-.9,-3.2), av.xy(1.0,-3.2)],
          PODIUM+.12, lawn)


def bender_roof(m):
    deck = ROOF-.45
    # Low white equipment deck with four dark wells.
    m.box(-12.0, -15.8, deck, 13.4, 12.2, 1.75, white, bottom=False)
    m.box(-2.95, -14.4, deck, 4.7, 9.4, 1.75, white, bottom=False)
    for x, y, w, d in ((-15.8,-13.0,2.7,3.5),(-9.3,-13.0,2.6,3.5),
                       (-15.8,-18.3,2.7,3.4),(-9.0,-18.3,1.3,3.4)):
        m.quad(*[(*p, deck+1.83) for p in rectangle(x, y, w, d)], "343d43")
    for y in (-13.0, -17.6):
        m.box(-5.4, y, deck+1.75, 1.9, 2.4, .9, "dfddd3", bottom=False)
    # Tall square plant room, with a braced antenna frame rising from it.
    top = 44.2
    room = rectangle(8.7, -15.6, 11, 10.6)
    m.prism(room, deck, top-.4, brick("b9a88d"), cap="85796a")
    m.sides(room, top-.4, room, top, white)
    parapet(m, room, top-.4, .4, white, .4)
    foot = rectangle(8.9, -15.6, 4.6, 4.6)
    head = rectangle(8.9, -15.6, 1.5, 1.5)
    peak = MAST-1.7
    for i in range(4):
        m.beam((*foot[i], top-.4), (*head[i], peak), .24, steel, 4)
        m.beam((*head[i], peak), (*head[(i+1)%4], peak), .18, steel, 4)
        if m.detail:
            j = (i+1)%4
            m.beam((*foot[i], top-.4), (*head[j], peak), .11, steel, 3)
            m.beam((*foot[j], top-.4), (*head[i], peak), .11, steel, 3)
    m.beam((8.9,-15.6,peak-.3), (8.9,-15.6,MAST), .2, steel, 5)
    # Air handlers and ducts at the root of the Connecticut wing.
    for x, y, w, d, h in ((5.8,-8.4,4.2,2.2,1.5),(13.9,-8.4,2.6,2.3,1.2),
                          (12.6,8.3,2.6,4.6,1.7),(13.3,2.6,3.0,2.6,1.3),
                          (32.4,13.2,4.6,1.9,1.4)):
        m.box(x, y, deck, w, d, h, "b8bcba", .42 if y > 0 else 0, bottom=False)
    if m.detail:
        m.box(12.6, -3.8, deck, .55, 7.0, .5, "d2d3cd", bottom=False)
        m.box(15.4, 6.6, deck, 1.2, 3.4, .9, "a57f66", .42, bottom=False)
        for x, y in ((-19.6,-2.6),(-17.8,-32.2),(.1,-32.2),(14.7,-18.9),(18,8.6),
                     (18.9,5.9),(34.8,12.7)):
            mushroom(m, x, y, deck)
        for x, y in ((-18.6,-5.3),(-2.8,-5.3),(13.6,-31.3),(21.6,11.8)):
            m.box(x, y, deck, 1.0, 1.0, .5, white, bottom=False)
        for x in (-17.5, 6.5, 18.3):
            m.box(x, -38.2, PODIUM, 4.2, 1.0, .75, steel, bottom=False)


def eighteenth(m):
    """1111 18th Street: a lower, plainer slab joined in the same survey outline."""
    plan = [(-32.42,2.98),(.6,2.75),(.52,40.2),(-32.39,39.84)]
    deck = SIDE_ROOF-.4
    m.prism(plan, GROUND, deck, precast, cap="b7a68b")
    m.sides(plan, deck, plan, SIDE_ROOF, precast_trim)
    parapet(m, plan, deck, .4, precast_trim)
    for side, w in enumerate(m.walls(plan)):
        if side == 2:       # party wall
            continue
        count = 7 if side == 3 else 6
        step = (w.length-1.2)/count
        for k in range(9):
            z = 5.75+3.1*k
            if side == 1 and z < 8.6:
                continue
            for i in range(count):
                s = .6+step*(i+.5)
                w.panel(s, z, step-1.0, 1.75, sidepane, .07)
                for j in range(2):
                    if occupied(30+side, i, k, j):
                        w.panel(s+(j-.5)*(step-1)/2, z+.06, (step-1)/2-.16, 1.63,
                                roomlight, .11)
                if m.detail:
                    w.panel(s, z, .11, 1.75, precast_trim, .15)
            if m.detail:
                w.box(w.length/2, z-.24, w.length, .22, .2, precast_trim, .06)
        if side == 3:
            for i in range(count):
                s = .6+step*(i+.5)
                w.panel(s, .25, step-1.1, 3.7, shop, .07)
                if i == 3 or occupied(40, i):
                    w.panel(s, .3, step-1.3, 3.5, roomlight, .11)
                if m.detail:
                    w.panel(s, .25, .11, 3.7, precast_trim, .15)
            w.box(w.length/2, 4.35, w.length, .5, .5, precast_trim, .2)
            w.box(.6+step*3.5, 3.6, 4.6, 2.2, .4, "6f6a62", 1.1)
            m.light(*w.xy(.6+step*3.5, 1.5), 3.2, 5, "ffcf96")
    # Low infill beside the rear court.
    m.prism([(.6,2.75),(5.09,2.71),(5.09,18.55),(.6,18.5)], GROUND, 8.5, precast, cap="9c9284")
    # Open mechanical screen and a higher lift room, offset west.
    x0, x1, y0, y1 = -20, -6.6, 9.2, 35.6
    high = deck+4.6
    screen = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.sides(screen, deck, screen, high, precast)
    parapet(m, screen, deck+.04, high-deck-.04, precast_trim, .35)
    m.box(-18.9, 21.8, deck, 9.2, 9.5, 6.3, "cfc6b6", top=white, bottom=False)
    m.box(-13.0, 24.8, deck, 3.0, 6.0, 5.2, "cfc6b6", top=white, bottom=False)
    m.box(-14.5, 32.6, deck, 5.2, 2.8, 2.6, "bcc0be", bottom=False)
    m.box(-14.4, 14.3, deck, 5.6, 4.4, 3.3, "a7adad", bottom=False)
    if m.detail:
        for x in (-15.8, -13.0):
            m.column(x, 14.3, deck+3.3, 1.2, .35, "59666c", 14)
            m.column(x, 14.3, deck+3.65, .35, .15, white, 8)
        for y in (17.5, 21.5, 26):
            m.box(-8.8, y, deck, 1.9, 1.4, 1.8, steel, bottom=False)


def shopfront(m):
    """Small Connecticut Avenue shop filling the slot north of the podium."""
    rear = [(7.34,12.35),(34.35,24.38),(30.13,33.29),(5.7,21.9),(.64,21.68),(.64,18.5),(6.94,18.67)]
    front = [(34.35,24.38),(40.76,27.24),(36.47,36.24),(30.13,33.29)]
    m.prism(rear, GROUND, 8.6, "b9b0a2", cap="77756f")
    m.prism(front, GROUND, 12.3, white, cap="aaa79c")
    parapet(m, front, 12.3, .35, white, .3)
    m.sides(front, 12.3, front, 12.65, white)
    w = m.wall(front[1], front[2])
    c = w.length/2
    for k, (z, h) in enumerate(((.25,3.4),(4.5,3.0),(8.4,2.9))):
        w.panel(c, z, w.length-1.5, h, glass("5f8a82"), .06)
        for j in range(4):
            u = (w.length-1.5)/4
            if (j+2*k) % 5 == 1:
                w.panel(c+(j-1.5)*u, z+.06, u-.2, h-.12, roomlight, .1)
            if m.detail and j:
                w.panel(c+(j-2)*u, z, .12, h, white, .14)
    for z in (3.8, 7.7, 11.6):
        w.box(c, z, w.length+.1, .4, .4, white, .15)
    # Shallow arched crest over the centre.
    n = 8 if m.detail else 4
    pts = [(c-2.3+4.6*i/n, 12.65+1.15*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        for out, flip in ((.1, False), (-.35, True)):
            q = [w.pt(a,12.6,out), w.pt(b,12.6,out), w.pt(b,zb,out), w.pt(a,za,out)]
            m.quad(*(q[::-1] if flip else q), white)
        m.quad(w.pt(a,za,.1), w.pt(b,zb,.1), w.pt(b,zb,-.35), w.pt(a,za,-.35), white)
    for t, x, y, a, d, h in ((0,12.5,18.2,2.4,3.2,1.5),(1,22,24.2,3.2,1.6,1.3),(2,27.2,26.4,2.6,2.6,1.7)):
        m.box(x, y, 8.6, a, d, h, "a5abab", .42, bottom=False)


def build(m):
    bender(m)
    bender_roof(m)
    eighteenth(m)
    shopfront(m)
