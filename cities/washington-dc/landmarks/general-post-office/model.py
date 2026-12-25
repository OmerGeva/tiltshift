"""The marble General Post Office, four pilastered fronts around a hotel court."""
from math import cos, sin, pi
from art import (Paint, along, ashlar, clear_glass, edges, glass, lit, metal, pavers,
                 rectangle, warm, washed)

PLACE = dict(
    name="General Post Office",
    at=[-77.0224404, 38.8966884],
    angle=0,
    group="landmark",
    order=58,
    detail=62,
    # The main block and two pavilions in the court. All three sample points
    # lie inside this rectangle, which stops short of our own outside walls.
    replace=[[0, -1, 58, 82]],
    view=[0, 0, 7, 18.05, 52, 152],
)

marble = ashlar("e3ddd0")
rustic = ashlar("d6cfc1")
trim = "eee9dd"
shade = "b9b2a5"
column = washed("eae0cd")
seam = metal("a39c90")
ridge = metal("c5c2ba")
array = metal("26303e")
rack = "8d949b"
dark = [glass("38464f"), glass("425058"), glass("303d47"), glass("4a575c")]
burgundy = "7b2029"
iron = "30343a"

# Elevations above the ground at the center of the block.
BASE, GROUND, BELT, CAPITAL, CORNICE, PARAPET, RIDGE = -3, 1.75, 6.75, 15.05, 16.75, 17.65, 18.1

# Survey roof outline, squared up and drawn counterclockwise from the southwest.
ROOF = [(-31.62, -44.25), (-6.9, -44.25), (-6.9, -44.85), (6.85, -44.85), (6.85, -44.25), (31.4, -44.25),
        (31.4, -32.55), (32.02, -32.55), (32.02, -23.53), (31.65, -23.53), (31.65, -9.74), (32.28, -9.74),
        (32.28, 7.31), (31.65, 7.31), (31.65, 21.2), (31.98, 21.2), (31.98, 30.2), (31.5, 30.2), (31.5, 41.77),
        (27.7, 41.77), (27.7, 42.3), (18.2, 42.3), (18.2, 41.77), (12.34, 41.77), (12.34, 42.92),
        (-12.67, 42.92), (-12.67, 41.77), (-18.5, 41.77), (-18.5, 42.35), (-27.7, 42.35), (-27.7, 41.77),
        (-31.62, 41.77), (-31.62, 30.18), (-32.14, 30.18), (-32.14, 21.16), (-31.7, 21.16), (-31.7, 7.2),
        (-32.35, 7.2), (-32.35, -9.72), (-31.65, -9.72), (-31.65, -23.72), (-32.08, -23.72), (-32.08, -32.59),
        (-31.62, -32.59)]
# The open court, clockwise so its walls face inward.
COURT = [(14.4, 24.7), (14.4, -23.55), (-14.72, -23.55), (-14.72, 22.62), (-10.5, 22.62), (-10.5, 24.7)]

# Bays on each front in the order of ROOF. A capital letter is a broad triple window.
FRONTS = {0: "ssssssss", 2: "sSs", 4: "ssssssss",
          6-1: "ssS", 7: "S", 9: "SssS", 11: "sss", 13: "SssS", 15: "S", 17: "Sss",
          18: "s", 20: "S", 22: "ss", 26: "ss", 28: "S", 30: "s",
          31: "ssS", 33: "S", 35: "SssS", 37: "sas", 39: "SssS", 41: "S", 43: "Sss"}
PAVILIONS = {2, 7, 11, 15, 20, 28, 33, 37, 41}


def inset(ring, d):
    """Move the sides of a squared ring inward, or outward for a negative d."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        x, y = b
        for p, q in ((a, b), (b, c)):
            if abs(p[0]-q[0]) > abs(p[1]-q[1]):
                y = b[1] + d*(1 if q[0] > p[0] else -1)
            else:
                x = b[0] - d*(1 if q[1] > p[1] else -1)
        out.append((x, y))
    return out


def pane(face, floor, bay, court=False):
    """Mostly dark hotel rooms, with the same lit bays at both scales."""
    n = (face*11 + floor*17 + bay*7 + face*bay*3 + floor*bay*5) % 23
    return warm("6b675c") if n in ((2, 9, 16) if court else (3, 11, 18)) else dark[n % 4]


def opening(w, s, z, width, h, paint, hood=None):
    w.panel(s, z, width, h, paint, .10)
    if not w.model.detail:
        return
    w.panel(s, z-.2, width+.5, .2, trim, .2)
    for side in (-1, 1):
        w.panel(s+side*(width/2+.1), z, .2, h, trim, .13)
    if width > 2:
        for side in (-1, 1):
            w.panel(s+side*width*.25, z, .15, h, trim, .15)
    w.panel(s, z+h*.5, width, .08, trim, .14)
    w.panel(s, z+h, width+.4, .2, trim, .15)
    if hood:
        a, b, y = s-width/2-.34, s+width/2+.34, z+h+.38
        rise = .52 if hood == "point" else .46
        w.box(s, y-.12, width+.68, .32, .14, trim, .14)
        if hood == "point":
            m = w.model
            m.tri(w.pt(a, y, .28), w.pt(b, y, .28), w.pt(s, y+rise, .28), trim)
            m.quad(w.pt(a, y, .28), w.pt(s, y+rise, .28), w.pt(s, y+rise), w.pt(a, y), trim)
            m.quad(w.pt(s, y+rise, .28), w.pt(b, y, .28), w.pt(b, y), w.pt(s, y+rise), trim)
        else:
            old = [(a, y)]
            for t in (.25, .5, .75, 1):
                p = (a+(b-a)*t, y+rise*sin(pi*t))
                w.model.tri(w.pt(s, y, .28), w.pt(*p, .28), w.pt(*old[-1], .28), trim)
                w.model.quad(w.pt(*old[-1], .28), w.pt(*p, .28), w.pt(*p), w.pt(*old[-1]), trim)
                old.append(p)


def order(w, s, engaged=False, width=.78):
    """One giant Corinthian support from the belt to the architrave."""
    m, z, h = w.model, BELT+.35, CAPITAL-BELT-.35
    if not m.detail:
        w.panel(s, z, width, h, trim, .3)
        return
    if engaged:
        m.column(*w.xy(s, .2), z+.3, .42, h-1.25, trim, 8, .36, cap=False)
    else:
        w.box(s, z+.3, width, .3, h-1.25, trim, .12, top=False)
    w.box(s, z, width+.24, .5, .3, trim, .18)
    # A flared bell stands for the leaves without copying their carving.
    x, y = w.xy(s, .16)
    lower = rectangle(x, y, width*.92, .44, w.angle)
    upper = rectangle(x, y, width*1.34, .74, w.angle)
    m.prism(lower, CAPITAL-.95, CAPITAL, shade, False, upper)


def front(m, w, face, kinds):
    pavilion = face in PAVILIONS
    weights = {"s": 1, "S": 1.42, "a": 1.25}
    unit = w.length/sum(weights[k] for k in kinds)
    at, marks = 0, [0]
    for bay, kind in enumerate(kinds):
        width = unit*weights[kind]
        s = at+width/2
        at += width
        marks.append(at)
        broad = kind == "S"
        size = min(2.65, width*.52) if broad else min(1.32, width*.47)
        if kind == "a":
            # The mail carriageway in the middle of the 8th Street front.
            w.arch(s, .15, 3.3, 5.65, "3a3632", .12, 10 if m.detail else 5)
            if m.detail:
                w.box(s, 5.55, .62, .4, 1, trim, .2)
        elif face == 2 and bay == 1:
            # The recessed E Street door takes the place of a ground window.
            w.panel(s, GROUND, 2.6, 3.7, warm("695b45"), .1)
            if m.detail:
                for q in (-1.38, 1.38):
                    w.panel(s+q, GROUND, .24, 3.7, trim, .16)
                for q in (-.68, .68):
                    w.panel(s+q, GROUND, .14, 3.7, trim, .15)
                w.panel(s, GROUND+2.75, 2.6, .14, trim, .15)
                w.box(s, GROUND+3.7, 3.4, .4, .3, trim, .14)
        else:
            opening(w, s, GROUND+.85, size, 2.55, pane(face, 0, bay))
        opening(w, s, BELT+1.1, size, 2.95, pane(face, 1, bay), "arc" if broad or bay % 5 == 3 else "point")
        opening(w, s, CAPITAL-2.45, size, 1.4, pane(face, 2, bay))
        if m.detail and kind != "a" and not (face == 2 and bay == 1):
            w.panel(s, .1, size, .95, "474b4c", .1)
    if m.detail:
        # Deep joints cut the ground floor into broad courses.
        for j in range(1, 6):
            w.panel(w.length/2, GROUND+j*.78, w.length, .075, shade, .035)
    for i, s in enumerate(marks):
        end = i in (0, len(kinds))
        inner = s if not end else (.48 if i == 0 else w.length-.48)
        order(w, inner, pavilion)
        if pavilion and end and face != 2:
            order(w, inner+(1.08 if i == 0 else -1.08), True)
        if m.detail and not end:
            w.box(s, GROUND+.2, 1.02, .22, BELT-GROUND-.35, rustic, .09, top=False)


def shell(m):
    wall = inset(ROOF, .45)
    m.sides(wall, BASE, wall, GROUND, rustic)
    m.sides(wall, GROUND, wall, BELT, rustic)
    # The upper wall steps back behind the F Street columns.
    k = 24
    a, b = wall[k-1], wall[k]
    c, d = wall[k+1], wall[k+2]
    ax, dx = 11.0, -11.3
    back = 39.55
    upper = wall[:k+1] + [(ax, b[1]), (ax, back), (dx, back), (dx, c[1])] + wall[k+1:]
    m.sides(upper, BELT, upper, CAPITAL, marble)
    m.quad((dx, back, BELT), (ax, back, BELT), (ax, b[1], BELT), (dx, b[1], BELT), trim)
    m.quad((dx, b[1], CAPITAL), (ax, b[1], CAPITAL), (ax, back, CAPITAL), (dx, back, CAPITAL), trim)
    m.sides(wall, CAPITAL, wall, CORNICE-.75, trim)
    lip = inset(ROOF, -.12)
    m.sides(wall, CORNICE-.75, lip, CORNICE-.3, trim)
    m.sides(lip, CORNICE-.3, lip, CORNICE, trim)
    out, inner = inset(ROOF, .7), inset(ROOF, 1.15)
    for ((p, q), (r, s)) in zip(edges(lip), edges(out)):
        m.quad((*p, CORNICE), (*q, CORNICE), (*s, CORNICE+.05), (*r, CORNICE+.05), trim)
    m.sides(out, CORNICE, out, PARAPET, marble)
    for ((p, q), (r, s)) in zip(edges(out), edges(inner)):
        m.quad((*p, PARAPET), (*q, PARAPET), (*s, PARAPET), (*r, PARAPET), trim)
    m.sides(inner[::-1], CORNICE, inner[::-1], PARAPET, marble)
    m.cap(inner, CORNICE+.02, seam, [COURT])
    walls = m.walls(wall)
    for face, w in enumerate(walls):
        if face in FRONTS:
            front(m, w, face, FRONTS[face])
        if w.length < 3:
            continue
        w.box(w.length/2, BELT-.12, w.length+.2, .34, .36, trim, .12)
        if m.detail:
            n = round(w.length/1.05)
            for j in range(n):
                # Three exposed sides and the underside of each cornice bracket.
                s = (j+.5)*w.length/n
                z = CORNICE-.68
                f = [w.pt(s-.17, z, .47), w.pt(s+.17, z, .47)]
                r = [w.pt(s-.17, z, .05), w.pt(s+.17, z, .05)]
                up = lambda p: (p[0], p[1], z+.3)
                m.quad(*f, up(f[1]), up(f[0]), shade)
                m.quad(r[0], r[1], f[1], f[0], shade)
        if face in PAVILIONS or face == 24:
            # Raised attic blocks mark every projecting pavilion on the skyline.
            w.box(w.length/2, PARAPET-.02, w.length*.98, .62, .34, marble, -.5, top=trim)
            w.box(w.length/2, PARAPET+.32, w.length*.68, .5, .34, marble, -.5, top=trim)
        elif m.detail:
            for j in range(1, len(FRONTS.get(face, "s"))):
                w.box(j*w.length/len(FRONTS[face]), PARAPET, .85, .56, .2, trim, -.48)
    portico(m, walls[24])
    return walls


def portico(m, w):
    """Five entrance arches below paired, freestanding columns."""
    c, step = w.length/2, 3.98
    for j in range(5):
        s = c+(j-2)*step
        lamp = warm("7b6547") if j == 2 else glass("39434a")
        w.arch(s, GROUND+.05, 2.15, 4.0, lamp, .1, 10 if m.detail else 4)
        if m.detail:
            w.box(s, GROUND+3.95, .42, .35, .75, trim, .14)
            w.panel(s, GROUND+.05, .12, 3.5, trim, .15)
            w.panel(s, GROUND+2.65, 2.15, .13, trim, .15)
        back = w.model.wall((11.0, 39.55), (-11.3, 39.55))
        t = back.length/2+(j-2)*step
        opening(back, t, BELT+1.1, 1.32, 2.95, pane(24, 1, j), "point")
        opening(back, t, CAPITAL-2.45, 1.32, 1.4, pane(24, 2, j))
    if m.detail:
        for j in range(1, 6):
            w.panel(c, GROUND+j*.78, w.length, .075, shade, .035)
    for j in range(4):
        for side in (-.6, .6):
            x, y = w.xy(c+(j-1.5)*step+side, -.72)
            z = BELT+.02
            if m.detail:
                m.box(x, y, z, 1.08, 1.08, .4, trim, bottom=False)
                m.column(x, y, z+.4, .47, CAPITAL-z-1.4, column, 12, .4, cap=False)
                m.prism(rectangle(x, y, .72, .72), CAPITAL-1, CAPITAL, shade, False, rectangle(x, y, 1.14, 1.14))
            else:
                m.column(x, y, z, .47, CAPITAL-z, column, 6, .42, cap=False)
    for side in (-1, 1):
        for q in (.55, 1.55):
            order(w, c+side*(c-q))
    # The broad stair reaches the lowered street, with a covered middle flight.
    n = 9 if m.detail else 3
    for j in range(n):
        w.box(c, BASE, 31, 3.6/n, (GROUND-BASE)-(j*1.5/n), trim if j % 2 else rustic, .05+3.6*(j+.5)/n)
    for side in (-1, 1):
        w.box(c+side*15.9, BASE, .8, 3.9, GROUND-BASE+.45, marble, 1.95)
        if m.detail:
            lantern(m, *w.xy(c+side*6.1, 3.2), .5)
    awning(w, c, 2.7, .4, 6.3, 4.55)
    m.light(*w.xy(c, 2.4), 3.1, 7, "ffc987")


def lantern(m, x, y, z):
    m.column(x, y, z, .09, 3, iron, 6)
    m.column(x, y, z+3, .2, .52, lit("ffdca0"), 6, .3)


def awning(w, s, width, near, far, z):
    """Blank burgundy barrel canopy on four slim posts."""
    m, n = w.model, 6 if w.model.detail else 3
    p = [(s+width/2*cos(pi*i/n), z+.75*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(p, p[1:]):
        m.quad(w.pt(a, h, near), w.pt(a, h, far), w.pt(b, k, far), w.pt(b, k, near), burgundy)
        m.tri(w.pt(s, z, far), w.pt(a, h, far), w.pt(b, k, far), burgundy)
    for side in (-1, 1):
        e = s+side*width/2
        a, b = w.pt(e, z-.4, near), w.pt(e, z-.4, far)
        c, d = w.pt(e, z, far), w.pt(e, z, near)
        m.quad(*((a, b, c, d) if side < 0 else (b, a, d, c)), burgundy)
        if m.detail:
            m.column(*w.xy(e, far-.15), BASE, .06, z-BASE, metal("b89a60"), 6)
    w.panel(s, z-.4, width, .4, burgundy, far)


def slope(m, across, u, v, s, t, lines=1.75):
    """A solar field on one roof plane, given two spans in plan and a height rule."""
    def at(p, q):
        x, y = (p, q) if across == "x" else (q, p)
        return x, y, surface(x, y)+.13
    pts = [at(u, s), at(v, s), at(v, t), at(u, t)]
    if (pts[1][0]-pts[0][0])*(pts[2][1]-pts[0][1])-(pts[1][1]-pts[0][1])*(pts[2][0]-pts[0][0]) < 0:
        pts.reverse()
    m.quad(*pts, array)
    if m.detail:
        n = max(2, round((t-s)/lines))
        up = lambda p: (p[0], p[1], p[2]+.04)
        for j in range(1, n):
            q = s+(t-s)*j/n
            line = [at(u, q-.05), at(v, q-.05), at(v, q+.05), at(u, q+.05)]
            if across != "x":
                line.reverse()
            m.quad(*map(up, line), rack)
        q = (u+v)/2
        line = [at(q-.05, s), at(q+.05, s), at(q+.05, t), at(q-.05, t)]
        if across != "x":
            line.reverse()
        m.quad(*map(up, line), rack)


WX, SY = 22.65, -33.4       # side and south ridges
EAVE = CORNICE+.12


def surface(x, y):
    rise = RIDGE-EAVE
    side = 1-abs(abs(x)-WX)/8.05
    if y > -23.55:
        return EAVE+rise*side
    south = 1-abs(y-SY)/9.85
    return EAVE+rise*max(0, min(south, side) if y < SY and abs(x) > WX else south if abs(x) < WX else side)


def roofs(m):
    e, r = EAVE, RIDGE
    sw, se, ne, nw = (-30.7, -43.25), (30.7, -43.25), (30.7, 40.8), (-30.7, 40.8)
    a, b = (-WX, SY), (WX, SY)
    n1, n2 = (-WX, 33), (WX, 33)
    c1, c2 = (-14.6, -23.55), (14.6, -23.55)
    d1, d2 = (-14.6, 40.8), (14.6, 40.8)
    def q(p, i, s, j, t, k, u, l):
        m.quad((*p, i), (*s, j), (*t, k), (*u, l), seam)
    q(sw, e, se, e, b, r, a, r)
    q(c2, e, c1, e, a, r, b, r)
    q(nw, e, sw, e, a, r, n1, r)
    q(c1, e, d1, e, n1, r, a, r)
    q(se, e, ne, e, n2, r, b, r)
    q(d2, e, c2, e, b, r, n2, r)
    m.tri((*d1, e), (*nw, e), (*n1, r), seam)
    m.tri((*ne, e), (*d2, e), (*n2, r), seam)
    for x in (-WX, WX):
        m.box(x, -.3, r-.04, .62, 66.5, .16, ridge, bottom=False)
    # The small triangular roof behind the E Street pavilion.
    m.tri((-8.2, -43.4, e+.12), (8.2, -43.4, e+.12), (0, -35.4, r+.05), seam)
    # Cross roof behind the F Street portico, with a lower southern deck.
    from details import hip
    hip(m, -.1, 34.6, e, 20.6, 8.2, 1.35, metal("8c8983"), ridge=20.3)
    m.box(-.1, 27.6, CORNICE, 20.8, 5.7, .32, ridge, top=seam, bottom=False)
    for x in (-5, 5):
        m.box(x, 40.6, e, 7, 1.8, .16, array, bottom=False)
    m.box(-.1, 26.5, e+.22, 15.4, 2.6, .15, array, bottom=False)
    for x in (-1, 1):
        # Long arrays on the 1855 extension and short ones between Mills's flues.
        for s, t in ((-11.2, 8.8), (10.8, 30)) if x < 0 else ((-10.2, 22), (23.8, 35)):
            slope(m, "x", x*24.2, x*29.2, s, t)
        for s, t in ((-10.8, -3), (11.2, 28.5)) if x < 0 else ((-9.8, 5.2), (9.6, 28)):
            slope(m, "x", x*16.6, x*21.4, s, t)
        for s, t in ((-23, -15.8), (-34.2, -27)):
            slope(m, "x", x*24.2, x*29.2, s, t)
        slope(m, "x", x*16.8, x*21, -21.5, -15.2)
        slope(m, "y", -42, -34.8, *sorted((x*10.8, x*19)))
        slope(m, "y", -39.2, -34.9, *sorted((x*3.7, x*7.2)))
    slope(m, "y", -31.6, -25.6, -6.8, .3)
    slope(m, "y", -31.6, -25.6, 4, 7)
    for x in (-1, 1):
        for u, y in ((27, -13.2), (27, -25), (27, -36.3), (18.6, -13.2), (18.6, 8)):
            flue(m, x*u, y, 2.9, 1.35)
        for u, y in ((8.9, -39.6), (21.2, -39.9), (8.9, -27.6)):
            flue(m, x*u, y, 1.35, 2.9)
        glazed_dome(m, x*18.2, -28.7, 1.55, .8, "bcc2bf")
    glazed_dome(m, 0, -33.4, 2.25, .92, "86aaa3")
    # Cooling fans sit in a cut on the southeast wing.
    m.box(12.5, -27.6, e, 4.6, 5.5, 1.75, "5c6265", bottom=False)
    for y in (-28.8, -26.4):
        m.column(12.5, y, e+1.75, 1.03, .2, "d4d7d5", 12 if m.detail else 6)
        if m.detail:
            m.column(12.5, y, e+1.96, .72, .04, "3f4649", 10)


def flue(m, x, y, w, d):
    z = surface(x, y)
    m.box(x, y, z-.6, w, d, 1.75, marble, bottom=False, top=False)
    m.box(x, y, z+1.15, w+.25, d+.25, .2, shade, bottom=m.detail)
    if m.detail:
        m.box(x, y, z+1.35, w*.7, d*.55, .05, "55524d", bottom=False)


def glazed_dome(m, x, y, r, h, tint):
    n = 12 if m.detail else 8
    z = surface(x, y)-.55
    m.column(x, y, z, r+.18, .75, trim, n)
    m.dome(x, y, z+.75, r, h, metal(tint), n, 3 if m.detail else 2)
    if m.detail:
        m.column(x, y, z+.73+h, .3, .22, trim, 8)
        for i in range(n):
            a = 2*pi*i/n
            p = [(x+r*1.015*cos(a)*k, y+r*1.015*sin(a)*k, z+.77+h*j) for k, j in ((1, 0), (.866, .5), (.5, .866), (.1, 1))]
            for u, v in zip(p, p[1:]):
                m.wire(u, v, .045, "f0f2eb")


def court(m):
    m.sides(COURT, BASE, COURT, CORNICE+.3, ashlar("d8cdbb"))
    for face, w in enumerate(m.walls(COURT)):
        if w.length < 5:
            continue
        n = round(w.length/3.55)
        for floor, (z, h) in enumerate(((GROUND+.4, 2.5), (BELT+.9, 2.8), (CAPITAL-2.5, 1.5))):
            for j in range(n):
                s = (j+.5)*w.length/n
                w.panel(s, z, 1.35, h, pane(face+30, floor, j, True), .08)
                if m.detail:
                    w.panel(s, z-.18, 1.7, .18, trim, .11)
        w.panel(w.length/2, CORNICE-.25, w.length, .5, trim, .1)
        if m.detail:
            w.panel(w.length/2, BELT, w.length, .22, trim, .09)
    with m.drape():
        m.cap(COURT[::-1], .42, pavers("b9aea1"))
    from details import hip
    # The old mail-sorting room keeps its long hipped roof and glass monitor.
    hall = [(-6.8, 2), (6.72, 2), (6.72, 24.6), (-6.8, 24.6)]
    m.prism(hall, BASE, 7, ashlar("d4c5ae"), False)
    hip(m, 0, 13.2, 7, 14.3, 23.3, 2, seam, ridge=14)
    m.box(0, 13.4, 8.55, 3, 13.8, .62, glass("40515d"), bottom=False)
    if m.detail:
        for j in range(1, 14):
            m.box(0, 6.5+j*.985, 9.17, 3.05, .09, .06, ridge, bottom=False)
    for i, w in enumerate(m.walls(hall)):
        n = 5 if i % 2 else 3
        if i == 2:
            continue
        for j in range(n):
            w.arch((j+.5)*w.length/n, 1.1, 2.2, 4.8, warm("665b4a") if (i+j) % 4 == 1 else dark[j % 4], .08,
                   8 if m.detail else 3)
    # Service roof and glazed terrace on either side of the hall.
    m.box(-8.65, 14.7, BASE, 3.7, 15.6, 6.2, "aaa69d", bottom=False)
    m.box(8.5, 14.7, BASE, 3.55, 15.6, 6.6, glass("51616a"), top="75797a", bottom=False)
    if m.detail:
        for y in (9.5, 13.5, 18):
            m.box(-8.7, y, 3.2, 2.1, 2.9, 1.15, metal("a9b0b1"), bottom=False)
    # Restaurant pavilion. Its outline and roof height come from the survey.
    room = rectangle(-.1, -5.1, 11.22, 11.37)
    m.prism(room, BASE, 5.25, glass("4b565a"), False)
    m.prism(rectangle(-.1, -5.1, 11.5, 11.65), 5.25, 5.6, "50555b", False)
    m.prism(rectangle(-.1, -5.1, 11.5, 11.65), 5.6, 6.05, metal("666b72"), metal("5b6067"),
            rectangle(-.1, -5.1, 5.7, 5.8))
    m.box(-.1, -5.1, 6.05, 3.2, 3.4, .5, "7d8489", top=glass("35444f"), bottom=False)
    for w in m.walls(room):
        for j in range(4):
            w.panel((j+.5)*w.length/4, .5, 2.2, 3.9, warm("75624a") if j == 1 else dark[j], .07)
        if m.detail:
            for j in range(5):
                w.panel(.15+j*(w.length-.3)/4, 0, .28, 5.25, "c4bdaf", .12)
    # The survey also records a low glass-roofed bar against the south range.
    m.box(.05, -20.7, 2.72, 9.8, 4.75, .2, metal("c9ced0"))
    for x in (-4.6, 0, 4.7):
        for y in (-22.8, -18.6):
            m.box(x, y, BASE, .16, .16, 2.72-BASE, iron, bottom=False, top=False)
    if m.detail:
        for x in (-1.63, 1.63):
            m.box(x, -20.7, 2.92, .1, 4.75, .06, trim, bottom=False)
        for x, y in ((-12.4, -7), (-12.4, -9.7), (-12.4, -12.3), (-12, -17.6), (12, .3), (12, -14.5), (12, -17)):
            m.column(x, y, .2, .05, 2.3, iron, 5)
            m.column(x, y, 2.45, 1.05, .5, "eee7d8" if x < 0 else "6f9b97", 8, .05)
    for x, y in ((-9, 1), (-8, -14), (8.3, -5), (7.2, -14.5)):
        m.tree(x, y, 0, 4.2, "Acer rubrum")
    m.light(-10, -12, 2.4, 6, "ffbd78")
    m.light(10, -10, 2.4, 6, "ffbd78")


def grounds(m, walls):
    # E Street stair crosses the planted areaway between two low cheek walls.
    w = walls[2]
    c = w.length/2
    n = 9 if m.detail else 3
    for j in range(n):
        w.box(c, BASE, 4.6, 5.2/n, GROUND-BASE-j*1.6/n, trim if j % 2 else rustic, .05+5.2*(j+.5)/n)
    for side in (-1, 1):
        w.box(c+side*2.65, BASE, .7, 5.5, GROUND-BASE+.35, marble, 2.75)
    m.light(*w.xy(c, 2), 3, 5, "ffc987")
    for side in (-1, 1):
        x = side*18.2
        m.box(x, -47.4, BASE, 27.6, 4.6, .12-BASE, "71805d", bottom=False)
        m.box(x, -50.1, BASE, 28.4, .5, .65-BASE, marble, bottom=False)
        if m.detail:
            fence(m, (x-14, -50.1), (x+14, -50.1), .65)
            for j in range(13):
                m.ellipsoid(x-12.2+j*2.03, -48.6+.25*(j % 2), .5, .95, .7, .62, ("5a7048", "637a4e")[j % 2], 7, 4, j)


def fence(m, a, b, z):
    n = 14
    for h in (.2, .95):
        m.wire((*a, z+h), (*b, z+h), .03, iron)
    for j in range(n*3+1):
        p = along(a, b, j/(n*3))
        m.wire((*p, z), (*p, z+1.05), .022 if j % 7 else .05, iron)


def build(m):
    walls = shell(m)
    roofs(m)
    court(m)
    grounds(m, walls)
