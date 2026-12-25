"""Shakespeare's Globe, Bankside. A twenty-bay oak playhouse around an open yard.

Local +Y runs from the stage toward the audience, about 48 degrees east of north.
Stair towers stand three bays to either side of +Y. The north one faces the river.
"""
from math import cos, hypot, pi, radians, sin
from art import circle, edges, glass, metal, pavers, warm

R, YARD, TOWER, REACH = 15.24, 10.65, 2.8, 19.9
EAVES, RIDGE, TOP = 9.75, 13.0, 18.3
PHASE = radians(9)


RIVER, REAR = 7, 1      # bays that open into the stair towers


def spin(bay, x, y):
    """Turn a point on a bay's outward axis into the model frame."""
    a = radians(18*(bay+1))
    return (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a))


def outline(r, half, reach):
    """Twenty-sided ring with the two stair towers added."""
    c = circle(0, 0, r, 20, PHASE)
    (ax, ay), (bx, by) = c[0], c[1]
    x = ax+(bx-ax)*(half-ay)/(by-ay)
    step = [(x, -half), (reach, -half), (reach, half), (x, half)]
    near, far = ([spin(bay, *p) for p in step] for bay in (REAR, RIVER))
    return c[:1] + near + c[3:7] + far + c[9:]


PLACE = dict(name="Shakespeare's Globe", at=[-0.09711732, 51.50810351],
             group="attraction", angle=-48, view=[0, 0, 5, 19.15, 56, 212],
             detail=60, replace=[outline(16, 3.4, 20.55)],
             lot=dict(ground=outline(16.4, 3.95, 21.1), surface="plaza"))

PLASTER, INNER = "eee9dc", "d8cbb0"
OAK, OLD_OAK, NEW_OAK = "66594b", "4d4034", "a3764c"
THATCH, MOSS, CROWN, EDGE = "7a6d53", "706a4c", "8a7b5d", "574a36"
FLOOR, SEAT, BALUSTER = "85623f", "9a7149", "a4604a"
LEAD, BOARD, MARBLE, GOLD = metal("87939a"), "8b6a4a", "8c4038", metal("c79b45")
DARK = glass("2b2a29")
LIT = warm("a88358")

# Half section of the thatch, measured out from the ridge and up from the ground.
SECTION = [(3.05, 9.5), (1.3, 11.75), (.5, 12.76), (0, RIDGE)]
SIMPLE = [(3.05, 9.5), (.62, 12.62), (0, RIDGE)]
RAILS = [(.0, .2), (1.35, .15), (3.1, .19), (4.7, .16), (6.4, .16), (8.0, .16), (9.5, .25)]


def curve(face, s, z, dx, dz, tint=OAK, width=.16, flip=1):
    """A bent brace on the wall, from the post at (s, z) out to (s+dx, z+dz)."""
    pts = []
    for t in (0, pi/6, pi/3, pi/2):
        u, v = (sin(t), 1-cos(t)) if flip > 0 else (1-cos(t), sin(t))
        pts.append((s+dx*u, z+dz*v))
    for (a, b), (c, d) in zip(pts, pts[1:]):
        k = width/2/hypot(c-a, d-b)
        u, v = (b-d)*k, (c-a)*k
        face.model.quad(face.pt(a-u, b-v, .07), face.pt(c-u, d-v, .07),
                        face.pt(c+u, d+v, .07), face.pt(a+u, b+v, .07), tint)


def opening(face, s, z, lit=False, w=.68, h=.92):
    m = face.model
    face.panel(s, z, w, h, LIT if lit else DARK, .06)
    if m.detail:
        for t in (-.17, 0, .17):
            face.panel(s+t, z, .055, h, OLD_OAK, .085)
        for t in (-1, 1):
            face.panel(s+t*(w/2+.07), 4.86 if 4.7 < z < 6 else z, .14, 1.54 if 4.7 < z < 6 else h, OAK, .09)
        face.panel(s, z+h, w, .1, OAK, .09)


def door(face, s, w=1.9, h=2.35):
    face.panel(s, .05, w, h, OLD_OAK, .12)
    if face.model.detail:
        face.panel(s, h, w+.35, .2, OAK, .15)
        face.panel(s, .1, .06, h-.1, "2f2822", .15)


def framing(face, number, posts, windows=True):
    """Plaster panels between silvered oak posts and rails."""
    m, n = face.model, face.length
    rails = RAILS if m.detail else [RAILS[2], RAILS[4], RAILS[6]]
    for z, h in rails:
        face.panel(n/2, z, n, h, OAK, .05)
    for i, s in enumerate(posts):
        w = .3 if 0 < s < n and i % 2 == 0 else .19
        face.panel(min(max(s, w/2), n-w/2), 0, w, EAVES, OAK, .11)
    if windows:
        for i, (a, b) in enumerate(zip(posts, posts[1:])):
            opening(face, (a+b)/2, 4.95, (number*7+i*5) % 13 == 2)
    if m.detail:
        for s, way in ((.16, 1), (n-.16, -1)):
            curve(face, s, 4.6, way*1.12, -1.4)
            curve(face, s, 8.25, way*.95, 1.28, flip=-1)


def ring_roof(m):
    half = SECTION if m.detail else SIMPLE
    middle = 12.95
    tints = [THATCH, MOSS, CROWN] if m.detail else [THATCH, CROWN]
    for side in (1, -1):
        for (a, za), (b, zb), tint in zip(half, half[1:], tints):
            low, high = (circle(0, 0, middle+side*v, 20, PHASE) for v in (a, b))
            if side > 0:
                m.sides(low, za, high, zb, tint)
            else:
                m.sides(high, zb, low, za, tint)
        lip = circle(0, 0, middle+side*3.05, 20, PHASE)
        under = circle(0, 0, middle+side*2.93, 20, PHASE)
        wall = circle(0, 0, middle+side*2.2, 20, PHASE)
        if side > 0:
            m.sides(under, 9.16, lip, 9.5, EDGE)
            if m.detail:
                m.sides(wall, 9.5, under, 9.16, EDGE)
        else:
            m.sides(lip, 9.5, under, 9.16, EDGE)
            if m.detail:
                m.sides(under, 9.16, wall, 9.5, EDGE)
    if m.detail:
        # Small sprinkler heads stand along the crown.
        for x, y in circle(0, 0, middle, 20):
            m.box(x, y, RIDGE-.05, .09, .09, .36, OLD_OAK, bottom=False)


def gable_roof(m, place, start, end, half, hip=0.):
    """Thatch on a straight ridge. place(along, across, z) gives a point."""
    def at(t, u, z):
        return place(t+(hip*(z-half[0][1]) if t == start else 0), u, z)
    tints = [THATCH, MOSS, CROWN] if m.detail else [THATCH, CROWN]
    for side in (1, -1):
        for (a, za), (b, zb), tint in zip(half, half[1:], tints):
            q = [at(start, side*a, za), at(end, side*a, za), at(end, side*b, zb), at(start, side*b, zb)]
            m.quad(*(q if side < 0 else q[::-1]), tint)
            # The cut end of the thatch reads as a thick dark verge.
            v = [at(end, side*a, za-.42), at(end, side*b, zb-.42), at(end, side*b, zb), at(end, side*a, za)]
            m.quad(*(v if side > 0 else v[::-1]), EDGE)
            if m.detail:
                s = [at(start, side*a, za-.42), at(end, side*a, za-.42), at(end, side*b, zb-.42), at(start, side*b, zb-.42)]
                m.quad(*(s[::-1] if side < 0 else s), EDGE)
        a, z = half[0]
        e = [at(start, side*a, z-.42), at(end, side*a, z-.42), at(end, side*a, z), at(start, side*a, z)]
        m.quad(*(e if side < 0 else e[::-1]), EDGE)


def tower(m, bay):
    """Gabled stair tower on one bay of the ring."""
    root, river = 14.72, bay == RIVER
    c = [spin(bay, *p) for p in ((root, -TOWER), (REACH, -TOWER), (REACH, TOWER), (root, TOWER))]
    for j in range(3):
        face = m.wall(c[j], c[j+1])
        n = face.length
        m.quad(face.pt(0, 0), face.pt(n, 0), face.pt(n, EAVES), face.pt(0, EAVES), PLASTER)
        posts = [0, n/2, n]
        framing(face, 23+j, posts, False)
        if j == 1:
            m.tri(face.pt(0, EAVES), face.pt(n, EAVES), face.pt(n/2, 12.75), PLASTER)
            face.panel(n/2, EAVES, .2, 2.6, OAK, .11)
            for z in (4.95, 8.3):
                opening(face, n/2-.62, z, river and z < 5, .74)
                opening(face, n/2+.62, z, False, .74)
            if m.detail:
                face.panel(n/2, 11.05, 2.7, .16, OAK, .05)
                for s, d in ((.2, 1), (n-.2, -1)):
                    a, b = face.pt(s, 9.72, .08), face.pt(n/2, 12.65, .08)
                    m.beam(a, b, .1, OAK, 4)
        else:
            s = n*(.75 if j == 0 else .25)
            inner = n-s
            for z in (3.45, 6.6):
                opening(face, inner, z, z > 5 and j == (2 if river else 0))
            opening(face, inner, 8.35, False, .68, .8)
            # The river tower's flank door opens to the piazza.
            if river and j == 0:
                door(face, inner, 1.55, 2.2)
    gable_roof(m, lambda t, u, z: (*spin(bay, t, u), z), 12.95, 20.55, SECTION if m.detail else SIMPLE)


def flag(m):
    x, y = spin(RIVER, REACH+.42, -.5)
    n = 6 if m.detail else 4
    m.column(x, y, 7.9, .1, TOP-7.9-.16, "e4e2dc", n, .06, cap=False)
    m.column(x, y, TOP-.18, .13, .18, GOLD, n)
    if m.detail:
        for z in (8.2, 10.1):
            m.beam((*spin(RIVER, REACH, -.5), z), (x, y, z), .05, "e4e2dc", 4)
    cloth = [(*spin(RIVER, REACH+.42, -.5-u), z) for u, z in ((.1, 15.95), (2.05, 15.75), (2.05, 17.05), (.1, 17.3))]
    m.quad(*cloth, "cf6d60")
    m.quad(*cloth[::-1], "cf6d60")


def galleries(m):
    """Three raked tiers face the yard, except behind the stage."""
    back, front = circle(0, 0, 14.95, 20, PHASE), circle(0, 0, YARD, 20, PHASE)
    levels = (.95, 3.75, 6.95)
    # Close off the tiring house behind the stage.
    behind = [i for i in range(20) if (front[i][1]+front[(i+1) % 20][1])/2 < -7.4]
    first, last = behind[0], (behind[-1]+1) % 20
    for i in (first, last):
        p, q = front[i], back[i]
        side = [(*p, 0), (*q, 0), (*q, 9.7), (*p, 9.7)]
        m.quad(*side, INNER)
        m.quad(*side[::-1], INNER)
    arc = circle(0, 0, 11.4, 20, PHASE)
    m.cap([arc[i] for i in behind]+[arc[last]], 9.42, OLD_OAK)
    for i in range(20):
        a, b, c, d = front[i], front[(i+1) % 20], back[(i+1) % 20], back[i]
        m.quad((*c, 0), (*d, 0), (*d, 9.7), (*c, 9.7), INNER)
        if (a[1]+b[1])/2 < -7.4:
            continue
        face = m.wall(b, a)
        n = face.length
        for f, z in enumerate(levels):
            m.quad((*a, z), (*d, z+1.25), (*c, z+1.25), (*b, z), SEAT if m.detail else FLOOR)
            if m.detail:
                m.quad((*b, z-.22), (*c, z-.22), (*d, z-.22), (*a, z-.22), OLD_OAK)
            face.panel(n/2, z-.22, n, 1.18, BALUSTER, .02)
            if m.detail:
                face.panel(n/2, z-.22, n, .3, NEW_OAK, .07)
                face.panel(n/2, z+.84, n, .13, NEW_OAK, .07)
                for k in range(5):
                    face.panel(n*(k+.9)/5.8, z+.08, .13, .76, OLD_OAK, .045)
        face.panel(n/2, 0, n, .75, NEW_OAK, .02)
        face.panel(n/2, 9.2, n, .3, NEW_OAK, .05)
        m.box(*a, 0, .3, .3, 9.5, NEW_OAK, radians(9+18*i), top=False, bottom=False)
        if i % 3 == 0:
            x, y = ((p+q)*.42+(r+s)*.08 for p, q, r, s in zip(a, b, c, d))
            m.light(x, y, 5.9, 4.2, "ffc27c")


def stage(m):
    m.box(0, -3.5, .05, 13.1, 8.2, 1.47, NEW_OAK, top="a78460", bottom=False)
    # The carved screen has three doors below a balcony.
    face = m.wall((7.55, -7.6), (-7.55, -7.6))
    n = face.length
    face.panel(n/2, 1.5, n, 8.1, "9c8059", 0)
    for s in (-4.3, 0, 4.3):
        face.panel(n/2+s, 1.52, 1.5 if s else 2.2, 2.55, "38261f", .05)
    face.panel(n/2, 5.6, 9.2, 2.1, "38261f", .05)
    face.panel(n/2, 4.75, 9.6, .9, BALUSTER, .2)
    if m.detail:
        for s in (-6.5, -5.5, -3.1, -1.6, 1.6, 3.1, 5.5, 6.5):
            face.panel(n/2+s, 1.52, .3, 3.05, MARBLE, .12)
            face.panel(n/2+s, 4.57, .42, .18, GOLD, .14)
        for s in (-3, 0, 3):
            face.panel(n/2+s, 5.65, .22, 2.05, GOLD, .09)
        face.panel(n/2, 7.85, n, .22, GOLD, .07)
    for x in (-3.85, 3.85):
        m.column(x, -1.9, 1.52, .62, 1.0, "55655a", 8)
        m.column(x, -1.9, 2.5, .4, 5.2, MARBLE, 10 if m.detail else 6, .35, cap=False)
        m.column(x, -1.9, 7.65, .37, .6, GOLD, 10 if m.detail else 6, .7)
    heavens(m)
    m.light(0, -3.4, 4.1, 7.2, "ffce8e")


def heavens(m):
    """A lead pent roof runs around the thatched gable above the stage."""
    eave, top = 8.75, 9.75
    a, b = (-6.35, .35), (6.35, .35)
    c, d = (4.5, -1.75), (-4.5, -1.75)
    m.quad((*b, eave), (*a, eave), (*d, top), (*c, top), LEAD)
    m.quad((b[0], -7.75, eave), (*b, eave), (*c, top), (c[0], -7.75, top), LEAD)
    m.quad((*a, eave), (a[0], -7.75, eave), (d[0], -7.75, top), (*d, top), LEAD)
    m.box(0, -3.75, eave-.32, 12.7, 8.2, .3, "7e4c36", top=False, bottom=False)
    m.quad((6.35, -7.85, eave-.32), (6.35, .35, eave-.32), (-6.35, .35, eave-.32), (-6.35, -7.85, eave-.32), "3d5266")
    # Weatherboarded attic with its shuttered hatch.
    z, half, peak = top-.05, 4.15, 13.85
    m.tri((half, -1.72, z), (-half, -1.72, z), (0, -1.72, peak), BOARD)
    face = m.wall((half, -1.72), (-half, -1.72))
    face.panel(half, 10.6, 1.45, 1.3, "b08a5e", .08)
    if m.detail:
        for k in range(1, 10):
            h = z+k*.4
            w = 2*half*(peak-h)/(peak-z)-.15
            face.panel(half, h, w, .055, "664b34", .04)
        for t in (-.48, -.16, .16, .48):
            face.panel(half+t, 10.65, .07, 1.2, "765536", .11)
        for k in range(-5, 6):
            m.beam((k*1.2, .3, eave+.03), (k*.85, -1.75, top+.03), .035, LEAD, 3)
    # The far end is hipped into the ring, so the gable stays inside the wall.
    roof = [(4.65, 9.6), (2.0, 12.35), (.75, 13.68), (0, 14.0)]
    if not m.detail:
        roof = [roof[0], (.95, 13.5), roof[-1]]
    gable_roof(m, lambda t, u, h: (-u, t, h), -14.6, -1.25, roof, .5)
    for (p, zp), (q, zq) in zip(roof, roof[1:]):
        yp, yq = -14.6+.5*(zp-9.6), -14.6+.5*(zq-9.6)
        m.quad((-p, yp, zp), (p, yp, zp), (q, yq, zq), (-q, yq, zq), THATCH)


def build(m):
    m.cap(outline(16.35, 3.9, 21.05), .04, pavers("a39a8c"))
    m.cap(circle(0, 0, YARD, 20, PHASE), .09, "a29a8d")
    corners = circle(0, 0, R, 20, PHASE)
    for i, (a, b) in enumerate(edges(corners)):
        if i in (RIVER, REAR):
            continue
        face = m.wall(a, b)
        n = face.length
        m.quad((*a, 0), (*b, 0), (*b, EAVES), (*a, EAVES), PLASTER)
        framing(face, i, [0, n/2, n])
        if i in (4, RIVER-1):
            door(face, n*.5 if i == 4 else n*.72, 2.3 if i == 4 else 1.7)
    galleries(m)
    stage(m)
    ring_roof(m)
    tower(m, RIVER)
    tower(m, REAR)
    flag(m)
