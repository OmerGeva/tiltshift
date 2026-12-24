"""Old Queens: a brownstone Federal college hall with four pediments and a white belfry.

Local x runs along the front, which faces local -y (south-southeast on the map).
"""
from math import cos, sin, pi, tau
from art import ashlar, brick, washed, shingle, glass, warm, metal, rectangle, circle

PLACE = dict(
    name="Old Queens", at=[-74.44626171, 40.49875928], angle=21.75,
    group="landmark", detail=62, replace=[],
    view=[0, 0, 8, 19.15, 58, 8],
)

STONE = ashlar("a87c62")
RUBBLE = ashlar("8f7260")
SMOOTH = "95694f"
TRIM = washed("f3efe4")
WHITE = "eeeae0"
ROOF = shingle("9b978c")
DARK = glass("35424a")
ROOM = warm("5b5340")
STACK = brick("a8705a")

RIDGE, SLOPE = 15.05, .368       # main gable, from the survey
PEAK, PITCH = 14.05, .45         # front and rear cross gables
END, WING, PAV = 17.68, 11.2, 4.6
OVER = .47

# Wall face as (x0, x1, distance from the ridge), west to east.
SOUTH = [(-END, -WING, 8.25), (-WING, -PAV, 7.3), (-PAV, PAV, 7.55),
         (PAV, WING, 7.3), (WING, END, 8.25)]
NORTH = [(a, b, {7.3: 7.2, 7.55: 7.6}.get(d, d)) for a, b, d in SOUTH]
BAYS = [-15.95, -12.9, -9.45, -6.4, -3.0, 0, 3.0, 6.4, 9.45, 12.9, 15.95]
# sill, height, width for the three storeys
STOREYS = [(.95, 1.75, 1.25), (4.2, 2.65, 1.3), (8.05, 2.1, 1.25)]


def main(y):
    return RIDGE-SLOPE*abs(y)


def occupied(side, floor, bay):
    return (bay*7+floor*5+side*3) % 11 in (0, 4)


def window(m, w, s, floor, lit):
    z, h, wide = STOREYS[floor]
    w.panel(s, z-.1, wide+.3, h+.2, TRIM, .06)
    w.panel(s, z, wide, h, ROOM if lit else DARK, .11)
    if floor == 0:
        for k in (-1, 1):
            w.panel(s+k*(wide/2+.48), z-.1, .6, h+.2, WHITE, .09)
    if m.detail:
        for k in (-1, 1):
            w.panel(s+k*wide/6, z, .045, h, TRIM, .135)
        for k in range(1, 4):
            w.panel(s, z+h*k/4-.03, wide, .09 if k == 2 else .045, TRIM, .14)
        w.box(s, z-.25, wide+.5, .22, .15, SMOOTH, .08)


def bullseye(m, w, s, z, r):
    n = 20 if m.detail else 10
    for radius, paint, out in ((r*1.24, TRIM, .07), (r, DARK, .12)):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.tri(w.pt(s, z, out), w.pt(s+radius*cos(a), z+radius*sin(a), out),
                  w.pt(s+radius*cos(b), z+radius*sin(b), out), paint)
    if m.detail:
        for i in range(4):
            a = pi*i/4
            m.beam(w.pt(s-r*cos(a), z-r*sin(a), .15), w.pt(s+r*cos(a), z+r*sin(a), .15), .025, WHITE, 4)


def rake(m, a, b, out, depth=.42):
    """A raking cornice below the roof edge a-b, projecting from the wall by out (dx, dy)."""
    dx, dy = out
    a2, b2 = [(p[0]-dx, p[1]-dy, p[2]) for p in (a, b)]
    lo = lambda p: (p[0], p[1], p[2]-depth)
    m.quad(lo(a), lo(b), b, a, TRIM)
    m.quad(lo(a2), lo(b2), lo(b), lo(a), WHITE)


def eaves(m, w, s, length, top):
    """Frieze and projecting dentilled cornice, meeting the roof edge at top."""
    w.box(s, 10.75, length+.1, .12, top-10.75-.35, TRIM, .03, top=False)
    w.box(s, top-.42, length+2*OVER, OVER+.1, .40, TRIM, OVER/2-.05)
    if m.detail:
        n = round(length/.42)
        for i in range(n):
            w.panel(s-length/2+length*(i+.5)/n, top-.62, .2, .17, WHITE, .16)


def long_side(m, sections, sign, side):
    for a, b, d in sections:
        # Walk each wall with its outside to the right.
        w = m.wall((a, -d), (b, -d)) if sign < 0 else m.wall((b, d), (a, d))
        to = (lambda x: x-a) if sign < 0 else (lambda x: b-x)
        eaves(m, w, w.length/2, w.length, main(d+OVER))
        w.box(w.length/2, 3.42, w.length+.06, .12, .24, SMOOTH, .03)
        if m.detail:
            w.box(w.length/2, -.9, w.length+.08, .16, 1.35, SMOOTH, .02)
        for k, x in enumerate(BAYS):
            if not a < x < b:
                continue
            for floor in range(3):
                if floor == 0 and x == 0:
                    door(m, w, to(x), sign)
                else:
                    window(m, w, to(x), floor, occupied(side, floor, k))
        if a == -PAV:
            if sign < 0:
                for x in (-4.28, -1.5, 1.5, 4.28):
                    w.box(to(x), 3.66, .62, .26, 6.75, SMOOTH, .11)
                    w.box(to(x), 10.36, .84, .42, .36, SMOOTH, .16)
                    if m.detail:
                        w.box(to(x), 3.66, .76, .34, .24, SMOOTH, .14)
            foot, tip = main(d)-.25, PEAK-.14
            half = (tip-foot)/PITCH
            m.tri(w.pt(w.length/2-half, foot), w.pt(w.length/2+half, foot),
                  w.pt(w.length/2, tip), STONE if sign < 0 else RUBBLE)
            bullseye(m, w, w.length/2, 12.72, .56)


def door(m, w, s, sign):
    if sign < 0:
        w.arch(s, -.1, 2.1, 3.3, SMOOTH, .1, 12 if m.detail else 6)
        w.arch(s, -.1, 1.55, 2.95, DARK, .15, 12 if m.detail else 6)
        w.panel(s, -.1, 1.45, 2.1, WHITE, .19)
        w.panel(s, 2.08, 1.35, .14, ROOM, .2)
    else:
        w.panel(s, 0, 1.7, 2.85, TRIM, .08)
        w.panel(s, .1, 1.2, 2.1, "4b3a33", .13)
        w.panel(s, 2.3, 1.2, .38, ROOM, .13)
    w.box(s, -.8, 2.5, .9, .95, "a99a8c", .45)
    m.light(*w.pt(s, 2.6, 1.0), 4.5, "ffc987")


def end_side(m, sign):
    x = sign*END
    w = m.wall((x, -8.25), (x, 8.25)) if sign > 0 else m.wall((x, 8.25), (x, -8.25))
    c = w.length/2
    top = main(8.25+OVER)
    eaves(m, w, c, w.length, top)
    w.box(c, 3.42, w.length+.06, .12, .24, SMOOTH, .03)
    m.tri(w.pt(0, top), w.pt(w.length, top), w.pt(c, RIDGE-.05), STONE)
    bullseye(m, w, c, 13.12, .68)
    for k, s in enumerate((-6.2, -3.1, 0, 3.1, 6.2)):
        for floor in range(3):
            if floor or k != 2:
                window(m, w, c+s, floor, occupied(2+(sign > 0), floor, k))
    # Low glazed entry vestibule, visible in the survey at both ends.
    w.box(c, -.8, 3.1, 1.9, 4.35, WHITE, .95)
    w.box(c, 3.55, 3.5, 2.15, .35, TRIM, 1.03, top="a9aaa5")
    w.panel(c, .15, 1.15, 2.6, "56443a", 1.95)
    for k in (-1, 1):
        w.panel(c+k*1.02, .9, .6, 1.9, DARK, 1.95)
    w.panel(c, 2.85, 1.15, .4, ROOM, 1.95)


def roof(m):
    e, k = END+OVER, WING-OVER
    v = (RIDGE-PEAK)/SLOPE
    for sign, sections in ((-1, SOUTH), (1, NORTH)):
        def face(points, paint=ROOF):
            pts = [(x, sign*y, z) for x, y, z in points]
            if sign > 0:
                pts = pts[::-1]
            for i in range(1, len(pts)-1):
                m.tri(pts[0], pts[i], pts[i+1], paint)
        far, near, mid = [sections[i][2]+OVER for i in (0, 1, 2)]
        g = (PEAK-main(mid))/PITCH
        for a, b, d in ((-e, -k, far), (-k, -g, near), (g, k, near), (k, e, far)):
            face([(a, d, main(d)), (b, d, main(d)), (b, 0, RIDGE), (a, 0, RIDGE)])
        face([(-g, mid, main(mid)), (0, v, PEAK), (0, 0, RIDGE), (-g, 0, RIDGE)])
        face([(0, v, PEAK), (g, mid, main(mid)), (g, 0, RIDGE), (0, 0, RIDGE)])
        face([(-g, mid, main(mid)), (0, mid, PEAK), (0, v, PEAK)])
        face([(0, mid, PEAK), (g, mid, main(mid)), (0, v, PEAK)])
        # Cornice returns where the end blocks step forward.
        for x in (-k, k):
            p = [(x, sign*near, main(far)-.42), (x, sign*far, main(far)-.42),
                 (x, sign*far, main(far)), (x, sign*near, main(near))]
            m.quad(*(p if (x < 0) == (sign > 0) else p[::-1]), TRIM)
        # Raking cornices of the cross gable.
        left, peak, right = (-g-.25, mid, main(mid)-.1), (0, mid, PEAK), (g+.25, mid, main(mid)-.1)
        for a, b in ((left, peak), (peak, right)):
            a, b = [(p[0], sign*p[1], p[2]) for p in ((a, b) if sign < 0 else (b, a))]
            rake(m, a, b, (0, sign*OVER), .34)
    for sign in (-1, 1):
        x, d = sign*e, 8.25+OVER
        pts = [(x, -d, main(d)), (x, 0, RIDGE), (x, d, main(d))]
        if sign < 0:
            pts = pts[::-1]
        rake(m, pts[0], pts[1], (sign*OVER, 0))
        rake(m, pts[1], pts[2], (sign*OVER, 0))


def chamfered(h, c, y=.1):
    return [(-h+c, y-h), (h-c, y-h), (h, y-h+c), (h, y+h-c),
            (h-c, y+h), (-h+c, y+h), (-h, y+h-c), (-h, y-h+c)]


def cupola(m):
    y = .1
    m.prism(rectangle(0, y, 4.5, 4.5), 13.0, 16.2, washed("e9e6dc"), TRIM, roof=rectangle(0, y, 4.05, 4.05))
    m.prism(chamfered(1.98, .4), 16.2, 16.45, TRIM)
    m.prism(chamfered(1.72, .45), 16.45, 19.75, TRIM, cap=False)
    m.prism(chamfered(1.92, .45), 19.6, 20.05, TRIM, bottom=True)
    m.prism(chamfered(2.2, .5), 20.05, 20.42, TRIM, bottom=True)
    faces = [((-1.72, y-1.72), (1.72, y-1.72)), ((1.72, y-1.72), (1.72, y+1.72)),
             ((1.72, y+1.72), (-1.72, y+1.72)), ((-1.72, y+1.72), (-1.72, y-1.72))]
    for a, b in faces:
        w = m.wall(a, b)
        w.arch(1.72, 16.95, 1.12, 2.5, "343d40", .05, 10 if m.detail else 5)
        for s in (.62, 2.82):
            m.column(*w.xy(s, .06), 16.45, .15, 3.2, TRIM, 8 if m.detail else 5, cap=False)
        w.panel(1.72, 16.95, 1.12, .1, WHITE, .1)
        w.panel(1.72, 17.5, 1.3, .12, WHITE, .1)
        if m.detail:
            for k in range(5):
                w.panel(1.27+k*.225, 17.03, .1, .48, WHITE, .1)
            for k in range(4):
                w.panel(1.72, 17.8+k*.28, 1.0, .05, "6a7272", .08)
    oct_ = lambda r: circle(0, y, r, 8, pi/8)
    m.prism(oct_(1.5), 20.42, 21.75, TRIM, cap=False)
    m.prism(oct_(1.72), 21.75, 22.05, TRIM, bottom=True)
    m.lathe(0, y, [(1.4, 22.05), (1.12, 22.5), (.68, 22.95), (.2, 23.3)], metal("5a6464"),
            16 if m.detail else 8)
    # Gilded ball and iron weathervane. Their height above the dome is estimated.
    gold = metal("e0b04c")
    m.ellipsoid(0, y, 23.62, .33, .33, .33, gold, 10 if m.detail else 6, 6 if m.detail else 4)
    m.column(0, y, 23.9, .055, 2.9, "343a3b", 5, .035)
    # Swallow-tailed banner: a slim pointer one way, a broader tail the other.
    for flip in (1, -1):
        f = y-.03*flip
        for shape in ([(-.75, 26.2), (0, 26.12), (0, 26.28)],
                      [(0, 26.1), (1.0, 26.04), (.8, 26.2), (0, 26.3)],
                      [(0, 26.3), (.8, 26.2), (1.0, 26.36)]):
            pts = [(u, f, z) for u, z in shape][::flip]
            for i in range(1, len(pts)-1):
                m.tri(pts[0], pts[i], pts[i+1], gold)
    if m.detail:
        for a in (0, pi/2):
            u, v = .55*cos(a), .55*sin(a)
            m.beam((-u, y-v, 24.75), (u, y+v, 24.75), .03, "343a3b", 4)


def build(m):
    front = [p for a, b, d in SOUTH for p in ((a, -d), (b, -d))]
    back = [p for a, b, d in NORTH[::-1] for p in ((b, d), (a, d))]
    ring = front+back
    n = len(front)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        rear = n <= i < len(ring)-1
        m.quad((*a, -1.2), (*b, -1.2), (*b, 12.0 if abs(a[0]-b[0]) > .01 and abs(a[1]) < 8 else 11.8),
               (*a, 12.0 if abs(a[0]-b[0]) > .01 and abs(a[1]) < 8 else 11.8), RUBBLE if rear else STONE)
    long_side(m, SOUTH, -1, 0)
    long_side(m, NORTH, 1, 1)
    end_side(m, -1)
    end_side(m, 1)
    roof(m)
    for x, y in ((-11.5, -3.65), (11.45, -3.75), (-11.5, 3.85)):
        m.box(x, y, 12.8, 1.0, 1.8, 3.25, STACK, top=False, bottom=False)
        m.box(x, y, 16.05, 1.1, 1.9, .2, STACK, top="4a4340")
    cupola(m)
