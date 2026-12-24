"""Existing Nissan Stadium (opened 1999) · East Bank, Nashville, Tennessee.

Local +Y follows the long axis of the field, 24.5 degrees west of north.
Z is measured from the sunken field. The surrounding plaza is near z=7.7.
"""
from math import atan2, cos, hypot, sin
from art import (along, circle, curtain, display, edges, glass, lit, metal,
                 pavers, rectangle, seats, turf)

# The map's 32 m terrain mesh rounds off the sunken field. Clip it to a convex
# ring that stays wholly beneath the lower seating bowl.
BASIN = [(65,46),(64,56),(60.5,64),(56,72),(48.5,80),(39,85)]
BASIN = (BASIN + [(-x,y) for x,y in BASIN[::-1]] +
         [(-x,-y) for x,y in BASIN] + [(x,-y) for x,y in BASIN[::-1]])

PLACE = {'name': 'Nissan Stadium',
         'at': [-86.7712873, 36.1664674],
         'angle': 24.5,
         'group': 'attraction',
         'order': 9,
         'view': [0, -4, 16, 16.75, 50, -52],
         'detail': 190,
         'offset': -.1,
         'replace': [],
         'cut': [BASIN],
         'anchor': [0, 0, 52]}

NAVY, SCARLET = "2f4d80", "c93a43"
CONCRETE, CREAM, SHADE = "bab5aa", "d9d1bf", "4a4d50"
RED = "cf4b45"
PLAZA, TERRACE = 7.7, 29.6

# One surveyed quadrant, from midfield to the open north or south corner.
# The survey repeats within about a metre in all four quadrants.
Q = dict(
    club0=[(67.5,0),(67.5,20),(67.5,46),(66,56),(63,64),(58.5,72),(52,79),(46.5,83),(41.5,85.5)],
    club1=[(79.5,0),(79.5,20),(79.5,46),(78.5,56),(76,64),(72.5,72),(67,80),(60,90),(51,104.5)],
    deck0=[(81.5,0),(81.5,20),(81.5,46),(80.5,56),(78,64),(74.5,72),(69,80),(62.5,88),(57,97)],
    deck1=[(112.5,0),(112.5,20),(112,46),(109.7,58),(107,71),(103,81),(97,93),(88.5,105),(77.5,115.5)],
)
# The lower bowl continues around both ends of the field.
FIELD = [(39,0),(39,20),(39,44),(38.6,50),(36.8,54.5),(34,57.5),(30.5,59.5),(26,60),(13,60),(0,60)]
BOWL = [(66,0),(66,20),(66,46),(65,56),(61.5,64),(57,72),(49.5,80),(41,86),(20,88),(0,88)]


def side(points, s):
    """A full stand from south to north, or its half-turn on the far side."""
    path = [(x, -y) for x, y in points[:0:-1]] + points
    return [(s*x, s*y) for x, y in path]


def loop(points):
    half = side(points, 1)
    return half[:-1] + [(-x, -y) for x, y in half[:-1]]


def between(near, far, t):
    return [along(a, b, t) for a, b in zip(near, far)]


def outward(m, path, z, h, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a,z), (*b,z), (*b,h), (*a,h), tint)


def inward(m, path, z, h, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*b,z), (*a,z), (*a,h), (*b,h), tint)


def slope(m, near, far, z, h, tint):
    """Upward-facing strip. The first edge follows the row."""
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        m.quad((*c,h), (*d,h), (*b,z), (*a,z), tint)


def soffit(m, near, far, z, h, tint):
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        m.quad((*a,z), (*b,z), (*d,h), (*c,h), tint)


def rake(m, near, far, z, h, color, rows, bay=7.2, portals=0):
    """Stepped seating with continuous radial aisles and dark vomitories."""
    paint = seats(color)
    count = rows if m.detail else 1
    for i in range(count):
        s, t = i/count, (i+1)/count
        low, top = z+s*(h-z), z+t*(h-z)
        a, b = between(near, far, s), between(near, far, t)
        if m.detail:
            inward(m, a, low, top, paint)
            low = top
        slope(m, a, b, low, top, paint)
    lift = (h-z)/rows + .07 if m.detail else .09
    k = 0
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        width = hypot(d[0]-c[0], d[1]-c[1])
        n = max(1, round(width/bay))
        for i in range(n):
            u = (i+.5)/n
            def mark(s, t, w, tint, above):
                pts = []
                for e, j in ((t,-1),(t,1),(s,1),(s,-1)):
                    p, q = along(a, c, e), along(b, d, e)
                    span = hypot(q[0]-p[0], q[1]-p[1])
                    pts.append((*along(p, q, u+j*w/2/span), z+e*(h-z)+above))
                m.quad(*pts, tint)
            if m.detail:
                mark(0, 1, .72, "b9bcbd", lift)
                if portals and k % 2 == 0:
                    mark(portals, portals+.11, 2.5, "3c4046", lift+.05)
                    mark(portals+.11, portals+.14, 3.1, "c9c6bd", lift+.08)
            elif k % 2 == 0:
                mark(0, 1, .95, "8f979f", lift)
            k += 1


def gridiron(m, z):
    white = "f5f5e9"
    m.cap(loop(FIELD), z, turf("4c803f"))
    for j in range(12):
        m.cap(rectangle(0, (j-5.5)*9.144, 48.77, 9.144), z+.05, turf("5c9349" if j%2 else "528843"))
    for s in (-1, 1):
        m.cap(rectangle(s*25.2, 0, 1.6, 112.9), z+.1, white)
        m.cap(rectangle(0, s*55.65, 48.8, 1.6), z+.1, white)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .22 if abs(j)<10 else .36), z+.1, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-23.6, -2.82, 2.82, 23.6):
                    m.cap(rectangle(x, j*.9144, .66, .15), z+.11, white)
    gold = "f2cb45"
    for s in (-1, 1):
        y = s*54.86
        m.column(0, s*56.8, z, .2, 3, gold, 6)
        m.beam((0,s*56.8,z+2.9), (0,y,z+3.05), .12, gold, 4)
        m.beam((-2.82,y,z+3.05), (2.82,y,z+3.05), .11, gold, 4)
        for x in (-2.82, 2.82):
            m.beam((x,y,z+3.05), (x,y,z+13.7), .1, gold, 4)


def light_tower(m, x, y, tx, ty):
    """Red space-frame gantry. It kinks out around the rim and leans back in."""
    steel = metal(RED)
    ox, oy = ty, -tx                    # away from the field
    if ox*x + oy*y < 0:
        ox, oy = -ox, -oy
    def p(t, o, z):
        return (x+t*tx+o*ox, y+t*ty+o*oy, z)
    n = 4 if m.detail else 3
    def bar(a, b, r=.27):
        m.beam(p(*a), p(*b), r, steel, 3 if r < .2 else n)
    knots = [(2.4,29.6), (8.7,48.2), (4.9,59.9)]
    inner = [(1.0,29.6), (6.6,49.5), (1.8,56)]
    for t in (-8.2, 8.2):
        for path, r in ((knots,.36),(inner,.3)):
            for a, b in zip(path, path[1:]):
                bar((t,*a), (t,*b), r)
        if m.detail:
            for (a, b), (c, d) in zip(zip(knots, knots[1:]), zip(inner, inner[1:])):
                for i in range(4):
                    bar((t,*along(a,b,i/4)), (t,*along(c,d,(i+.5)/4)), .13)
                    bar((t,*along(c,d,(i+.5)/4)), (t,*along(a,b,(i+1)/4)), .13)
    # Horizontal box truss over the rear seats.
    chords = [(-3.3,56), (-3.3,60.2), (4.9,56), (4.9,60.2)]
    for o, z in chords:
        bar((-10,o,z), (10,o,z), .32)
    for t in (-10, 0, 10):
        bar((t,-3.3,60.2), (t,4.9,60.2), .24)
        bar((t,-3.3,56), (t,-3.3,60.2), .24)
        bar((t,4.9,56), (t,4.9,60.2), .24)
        bar((t,-3.3,56), (t,4.9,56), .24)
    bar((-8.2,6.8,53.2), (8.2,6.8,53.2), .27)
    bar((-8.2,8.2,49), (8.2,8.2,49), .27)
    if m.detail:
        for i in range(8):
            a, b = -10+i*2.5, -7.5+i*2.5
            for o in (-3.3, 4.9):
                bar((a,o,56 if i%2 else 60.2), (b,o,60.2 if i%2 else 56), .13)
            bar((a,-3.3 if i%2 else 4.9,60.2), (b,4.9 if i%2 else -3.3,60.2), .13)
        bar((-8.2,8.2,49), (0,6.8,53.2), .15)
        bar((8.2,8.2,49), (0,6.8,53.2), .15)
    yaw = atan2(ty, tx)
    fx, fy, _ = p(0, -3.95, 0)
    m.box(fx, fy, 56.3, 18.6, .8, 2.9, "555d63", yaw)
    for row in (0, 1):
        z = 56.55+row*1.35
        for i in range(10 if m.detail else 3):
            w = 18/(10 if m.detail else 3)
            t = -9+(i+.5)*w
            a, b = p(t-w*.4, -4.42, z), p(t+w*.4, -4.42, z)
            if (b[0]-a[0])*(-oy)-(b[1]-a[1])*(-ox) > 0:
                a, b = b, a
            m.quad(a, b, (*b[:2],z+1.05), (*a[:2],z+1.05), lit("fff4d8"))
    m.light(*p(0,-4.6,57.6), 17, "fff1d2", True)


def ramp(m, x, y, ax, ay, ox, oy, length, width, wing):
    """Three open switchback tiers. The survey fixes the uppermost circuit."""
    def p(s, t):
        return (x+s*ax+t*ox, y+s*ay+t*oy)
    def slab(s0, s1, t0, t1, z0, z1):
        ring = [(p(s0,t0),z0), (p(s0,t1),z0), (p(s1,t1),z1), (p(s1,t0),z1)]
        area = sum(a[0][0]*b[0][1]-b[0][0]*a[0][1] for a, b in edges(ring))
        if area < 0:
            ring = ring[::-1]
        m.quad(*[(*q,z) for q,z in ring], "8f9699")
        m.quad(*[(*q,z-.75) for q,z in ring[::-1]], "77797a")
        for k,((a,u),(b,v)) in enumerate(edges(ring)):
            m.quad((*a,u-.75), (*b,v-.75), (*b,v), (*a,u), "a65a53")
            # Rails follow the lanes and stay clear of the turns.
            if m.detail and (k%2 or s1-s0 < 4):
                m.beam((*a,u+1.05), (*b,v+1.05), .07, "d5d8d5", 3)
    turn = length-14
    half = width*.47
    for k in range(3):
        d = -6.6*k
        slab(turn, length, wing, width, 30.8+d, 30.8+d)
        slab(3, turn, width-half, width, 26.2+d, 30.8+d)
        slab(3, turn, 0, half-.5, 25.6+d, 24.2+d)
        slab(0, 3, 0, width, 25.9+d, 25.9+d)
    count = 8 if m.detail else 4
    for i in range(count):
        s = 1+(length-2)*i/(count-1)
        top = 30 if s >= turn else 25.3+4.2*s/turn
        for t in (.35, width-.35):
            if t < 1 and 3 < s < turn:
                m.column(*p(s,t), PLAZA-1.4, .34, 24.2-PLAZA, "dddcd3", 5, cap=False)
            else:
                m.column(*p(s,t), PLAZA-1.4, .34, top-PLAZA+1.4, "dddcd3", 5, cap=False)
    if wing < 0:
        for s in (turn+.5, length-.5):
            m.column(*p(s,wing+.5), PLAZA-1.4, .34, 30-PLAZA+1.4, "dddcd3", 5, cap=False)


def scoreboard(m, s):
    """Twin-faced end board on an exposed frame. All sign faces are blank."""
    y = s*119.3
    dark, white = "6e757a", metal("dfe1de")
    m.box(0, y, 18.6, 52, 6.6, 17.9, dark)
    m.box(.5, y+s*.2, 36.5, 17, 5.6, 7.2, "81878b")
    if s > 0:
        m.box(1, y, 43.7, 8.4, 1.5, 4, "e2e2dc")
    face = m.wall((-26,y-3.3), (26,y-3.3)) if s > 0 else m.wall((26,y+3.3), (-26,y+3.3))
    face.panel(26, 19.6, 48, 15.8, display("315b83"), .12)
    back = m.wall((19,y+9.2), (-19,y+9.2)) if s > 0 else m.wall((-19,y-9.2), (19,y-9.2))
    back.box(19, 20.5, 37, .5, 14, "ebe9e1")
    for x in (-24, -14, -5, 5, 14, 24):
        m.box(x, y, PLAZA-1.4, 1.2, 1.4, 12.4, white)
        if abs(x) < 20:
            m.beam((x,y+s*8.5,PLAZA-1.4), (x,y+s*8.5,34.8), .32, white, 4)
            m.beam((x,y+s*8.5,34.6), (x,y+s*3.1,34.6), .22, white, 4)
            if m.detail:
                for z in (14, 20.5, 27.5):
                    m.beam((x,y+s*8.5,z), (x,y+s*3.1,z), .2, white, 4)
    if m.detail:
        for a, b in ((-14,-5),(5,14)):
            m.beam((a,y+s*8.6,8), (b,y+s*8.6,20.3), .19, white, 4)
            m.beam((b,y+s*8.6,8), (a,y+s*8.6,20.3), .19, white, 4)
        for z in (24.6, 30.6):
            for x in (-26.02, 26.02):
                m.box(x, y, z, .1, 6.7, .3, "9aa1a4")
        for i in range(17):
            m.box(-24+i*3, y+s*2.6, 36.5, .12, .12, 1.1, white, bottom=False)
        m.box(0, y+s*2.6, 37.55, 48.2, .12, .12, white)
    # Low concession sheds and entry kiosks below the board.
    if s < 0:
        for x in (-29.5, 29.5):
            m.box(x, -126.5, PLAZA-1.4, 12.5, 9, 11.7, "d6d7d3", top="8d9394")
            for k in range(2):
                m.box(x, -126.5, 12.2+k*3.3, 12.7, 9.2, .5, metal("eef0ec"), top=False, bottom=False)
            m.box(x, -131.05, PLAZA-1.4, 9, .2, 4.2, glass("3c4950"))
    else:
        m.box(-31, 131, PLAZA-1.4, 13.5, 32, 4.7, CREAM, top="8a8d8b")
        m.box(-31, 119, 11.1, 10, 9, 1.2, "9da3a4")
    m.box(0, s*113.4, PLAZA-1.4, 44, 4.6, 4.5, "56677b", top="8e9596")


def stand(m, s):
    """East side for s=1. The west side is its half-turn."""
    c0, c1, d0, d1 = [side(Q[k], s) for k in ("club0","club1","deck0","deck1")]
    outer = between(d0, d1, .9)
    # Recessed suite level below the club, then the red club seating.
    inward(m, between(c0, c1, .22), 7, 13.4, glass("38444c"))
    soffit(m, c0, c1, 12.9, 18.4, "8b8982")
    inward(m, c0, 12.9, 14.9, CREAM)
    inward(m, between(c0, c1, -.012), 13.15, 14.05, display("3b6da6"))
    rake(m, c0, c1, 14.4, 19.8, SCARLET, 9, portals=.42)
    # Two suite floors tucked behind the upper-deck overhang.
    inward(m, between(d0, d1, .02), 19.4, 28.6, curtain("4c6170"))
    slope(m, c1, between(d0, d1, .02), 19.8, 19.85, CONCRETE)
    if m.detail:
        w = between(d0, d1, -.002)
        inward(m, w, 23.7, 24.4, CREAM)
        soffit(m, w, between(d0, d1, .02), 23.7, 23.7, CREAM)
        slope(m, w, between(d0, d1, .02), 24.4, 24.4, CREAM)
    # Upper deck, its raking soffit, navy ends and continuous red rail.
    soffit(m, d0, d1, 28.3, 46.8, "a5a198")
    inward(m, d0, 28.3, 30.7, CONCRETE)
    inward(m, between(d0, d1, -.006), 28.7, 29.7, display("3b6da6"))
    rake(m, d0, d1, 29.8, 48.2, NAVY, 12, portals=.2)
    outward(m, d1, 46.8, 48.25, CONCRETE)
    outward(m, between(d0, d1, 1.006), 48.25, 50.5, metal("b94b48"))
    inward(m, d1, 48.2, 50.5, metal("a84543"))
    for i, order in ((0,1), (-1,-1)):
        for near, far, lo, hi, a, b, tint in (
                (c0[i],c1[i],12.9,18.4,14.4,19.8,"32456b"),
                (d0[i],d1[i],28.3,46.8,29.8,48.2,"2a3f6b")):
            q = [(*near,lo),(*far,hi),(*far,b),(*near,a)]
            m.quad(*(q if order > 0 else q[::-1]), tint)
    # Main building. A glazed hall fills the middle of each long facade.
    slope(m, between(d0, d1, .06), outer, TERRACE, TERRACE, "a9a79f")
    middle = range(6, 10)               # stations between y=-46 and y=46
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        L = w.length
        central = i in middle
        w.panel(L/2, 27, L, TERRACE-27, CREAM, 0)
        if central:
            w.panel(L/2, PLAZA-1.4, L, 6.4, glass("394147"), -1.6)
            w.panel(L/2, 13.6, L, 13.4, curtain("6d8f9b"), 0)
            w.box(L/2, 12.6, L, 2.2, 1.25, RED if s < 0 else CREAM, .9)
            n = max(2, round(L/6.5))
            for j in range(n):
                w.box((j+.5)*L/n, PLAZA-1.4, 1.1, 1.1, 6.4, CONCRETE, -.4)
            if m.detail:
                for z in (17, 20.4, 23.8):
                    w.box(L/2, z, L, .2, .22, metal("d3d9d8"), .08)
                for j in range(1, round(L/4.8)):
                    w.box(j*L/round(L/4.8), 13.8, .16, .26, 13.2, metal("d3d9d8"), .1)
        else:
            w.panel(L/2, PLAZA-1.4, L, 28.4-PLAZA, CREAM, 0)
            n = max(1, round(L/7)) if m.detail else 1
            for j in range(n):
                for z, h in ((PLAZA-1.4,4.7),(14,3.1),(20.2,3.1)):
                    w.panel((j+.5)*L/n, z, L/n-1.6, h, SHADE, .06)
        if m.detail:
            w.box(L/2, TERRACE, L, .25, 1.05, "e3ddcf", -.2)
    # Pylons bracket the glazed hall.
    for i in (6, 10):
        a = outer[i]
        m.box(a[0]+s*.8, a[1], PLAZA-1.4, 5.2, 6.4, TERRACE-PLAZA+2.2, CONCRETE, top="98968f")
    # Open concourses at the two ends of the stand.
    for i, order in ((0,-1), (-1,1)):
        path = [along(c0[i],c1[i],.22), along(c1[i],d0[i],.72), outer[i]]
        for k, (a, b) in enumerate(zip(path, path[1:])):
            w = m.wall(b, a) if order > 0 else m.wall(a, b)
            top = 13 if k == 0 else TERRACE
            w.panel(w.length/2, PLAZA-1.4, w.length, top-PLAZA+1.4, SHADE, 0)
            for z in ((12.2,) if k == 0 else (13, 18.6, 24, 28.6)):
                w.box(w.length/2, z, w.length, 1.5, 1, CREAM, .7)
            for j in range(4 if k else 2):
                w.box(w.length*(j+.5)/(4 if k else 2), PLAZA-1.4, .9, .9, top-PLAZA+.8, CREAM, 1)
    # Concrete raker frames give the high rear overhang its open rhythm.
    step = 2 if m.detail else 1
    for i, (a, b, c, d) in enumerate(zip(d0, d0[1:], d1, d1[1:])):
        width = hypot(d[0]-c[0], d[1]-c[1])
        n = 1 if width < 14 and not m.detail else step if width < 21 else step+1
        for j in range(n):
            t = (j+.5)/n
            p, q = along(a, b, t), along(c, d, t)
            r0, r1, foot = along(p,q,.42), along(p,q,.985), along(p,q,.74)
            m.beam((*r0,28.3+.42*18.5-.6), (*r1,28.3+.985*18.5-.6), .72, CREAM, 4)
            m.column(*foot, TERRACE, .62, 28.3+.74*18.5-.8-TERRACE, CREAM, 6 if m.detail else 4, cap=False)
            if m.detail:
                m.beam((*along(p,q,.8),TERRACE+4), (*r1,28.3+.985*18.5-.8), .34, CREAM, 4)


def plaza(m, s):
    """Entry court between the open ends of the two stands."""
    ring = [(-41,85.4),(-20,87.6),(0,87.6),(20,87.6),(41,85.4),(54,106),(44,115),(-44,115),(-54,106)]
    ring = [(s*x, s*y) for x, y in ring]
    if s > 0:
        ring = ring[::-1]
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    m.prism(ring if area > 0 else ring[::-1], 4.8, 8.05, "a49f94", cap=pavers("b4afa4"))
    if m.detail:
        for x in (-34,-17,17,34):
            m.box(x, s*101, 8.05, 5, 3.4, 3, "59718f" if x%2 else CREAM, top="d9ddda")


def build(m):
    gridiron(m, .1)
    field, bowl = loop(FIELD), loop(BOWL)
    ring0, ring1 = field+field[:1], bowl+bowl[:1]
    inward(m, ring0, -.4, 1.4, "5c91b9")
    rake(m, ring0, ring1, 1.4, 7.95, NAVY, 12)
    # Concourse behind the lower bowl, hidden below each club deck.
    for s in (-1, 1):
        slope(m, side(BOWL[:8], s), side(Q['club1'][:8], s), 7.95, 7.97, CONCRETE)
        stand(m, s)
        plaza(m, s)
        scoreboard(m, s)
        for y in (-32.2, 32.2):
            light_tower(m, s*107, y, 0, 1)
        for y in (-98, 98):
            k = .7071
            light_tower(m, s*87.7, y, k, -k*(1 if s*y > 0 else -1))
        # North ramps parallel the sideline; south ramps splay toward the gate.
        ramp(m, s*102.6, 78, 0, 1, s, 0, 67, 15.8, 0)
        ramp(m, s*107, -71, -s*.436, -.9, s*.9, -.436, 71, 14, -11)
        def poly(points, z, h, tint, cap):
            pts = [(s*x, y) for x, y in points]
            m.prism(pts if s > 0 else pts[::-1], z, h, tint, cap=cap, bottom=True)
        poly([(83.5,107.5),(88,101.5),(103,118),(103,129)], 30, 30.8, "a65a53", "8f9699")
        poly([(68,-118),(78,-113),(83,-123),(74,-126)], 30, 30.8, "a65a53", "8f9699")
        # Stair landing behind each north deck and elevator cores by the ramps.
        poly([(74.5,115),(84,109.5),(86.5,113.5),(77.5,123)], 29.6, 34.9, CREAM, "98968f")
        for x, y in ((78,119),(84,113)):
            m.column(s*x, y, PLAZA-1.4, .6, 23.4, CREAM, 6, cap=False)
        m.box(s*110.3, 70.5, PLAZA-1.4, 7, 15, 34.7, CONCRETE, top="a5a39b")
        m.box(s*116.9, 70.5, PLAZA-1.4, 6.2, 15, 27.7, CREAM, top="a5a39b")
        m.box(s*60.5, -114.5, PLAZA-1.4, 10.5, 9.5, 30.6, CONCRETE, s*.42, top="a5a39b")
        # Plain color bands stand in for changing banners, without their art.
        yaw = s*.42
        m.box(s*60.5+4.9*sin(yaw), -114.5-4.9*cos(yaw), 9.5, 7.4, .3, 25, "4b86b8" if s < 0 else "3d4650", yaw)
        if m.detail:
            for j in range(3):
                m.box(s*116.9, 70.5, 13+j*6.2, 6.4, 15.2, 1, CONCRETE, top=False, bottom=False)
    for y in (-32, 32):
        m.light(0, y, 12, 44, "8d846f")
