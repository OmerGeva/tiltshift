"""Kapur Mahal, Marine Drive, Mumbai. Local -Y faces the sea, +X runs south."""
from math import cos, pi, sin
from art import glass, metal, pavers, warm

W, L = 31.9, 36.6          # plan envelope, including balconies
X, Y = W/2, L/2
CX, CY = X-1.55, Y-1.55    # main walls behind the balconies
BASE, STOREY, ROOF = 3.6, 3.35, 20.35

PLACE = dict(name="Kapur Mahal", at=[72.824644175, 18.937953965], angle=-89.13,
             group="attraction", view=[0, 0, 11, 18.75, 55, 52], detail=48,
             replace=[[-X, -Y, X, Y]],
             # The street floor is recessed, so paving stops beneath the balconies.
             lot=dict(ground=[-X-.15, -Y-.15, X+.15, Y+.15], surface="plaza"))

WHITE, WALL, TRIM = "f0eee7", "e3e0d6", "faf8f1"
GROOVE, SHADE, TERRACE = "bdbab0", "a9a69c", "c5c0b4"
PANES = [glass("4c6264"), glass("5b7375"), glass("415257"), glass("8d9b98")]
FRAME, BRONZE, IRON = metal("d9d8cf"), metal("7b6c50"), metal("55534e")
ROOM = [warm("b99a6c"), warm("a98f6b"), warm("c0a57c")]


def rounded(x0, y0, x1, y1, radii, n):
    """Counterclockwise from southwest. One radius for each corner."""
    out = []
    corners = [(x0, y0, 1, 1, pi), (x1, y0, -1, 1, 1.5*pi),
               (x1, y1, -1, -1, 0), (x0, y1, 1, -1, .5*pi)]
    for (x, y, sx, sy, a), r in zip(corners, radii):
        if not r:
            out.append((x, y))
        else:
            out += [(x+sx*r+r*cos(a+.5*pi*i/n), y+sy*r+r*sin(a+.5*pi*i/n)) for i in range(n+1)]
    return out


def outside(a, b):
    x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
    return abs(x) > CX+.02 or abs(y) > CY+.02


def bay(m, k, box, radii, level, is_open=False):
    """A solid balcony front with either an enclosed veranda or an open one."""
    n = 4 if m.detail else 2
    x0, y0, x1, y1 = box
    z = BASE+level*STOREY
    sill = z+(1.42 if level == 0 else 1.15)
    head = z+STOREY-.17
    ring = rounded(*box, radii, n)
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:]+ring[:1]) if outside(a, b)]
    # In the overview each parapet also supplies the slab edge directly below it.
    foot = z if m.detail or level == 0 else z-.17
    m.prism(ring, foot, sill, WHITE, False if is_open else TRIM, bottom=m.detail or level == 0)
    if m.detail or level == 4:
        m.prism(ring, head, z+STOREY, TRIM, False, bottom=m.detail)
    elif is_open:
        m.cap(ring, head, TRIM)
    if m.detail:
        for f in faces:
            for h in (.2, .43):
                f.panel(f.length/2, z+h, f.length, .055, GROOVE, .03)
    d = .2 if is_open else .16
    inner = rounded(x0+(d if x0 < -CX else 0), y0+(d if y0 < -CY else 0),
                    x1-(d if x1 > CX else 0), y1-(d if y1 > CY else 0),
                    [max(0, r-d) for r in radii], n)
    if is_open:
        # Hollow behind the parapet, with a real floor below its rim.
        m.cap(ring, sill, TRIM, [inner])
        m.sides(inner[::-1], z+.12, inner[::-1], sill, WALL)
        m.cap(inner, z+.12, TERRACE)
        return
    pane = PANES[(k*3+level*5+k*level) % 4]
    runs = [m.wall(a, b) for a, b in zip(inner, inner[1:]+inner[:1]) if outside(a, b)]
    for j, f in enumerate(runs):
        if f.length < .05:
            continue
        f.panel(f.length/2, sill, f.length, head-sill, pane, 0)
        if f.length < 1.2:
            continue
        count = max(2, round(f.length/1.28))
        w = f.length/count
        # One lit room is two neighbouring sashes. The same room stays lit far away.
        if (k*7+level*11+j*5+k*level) % 13 < 3:
            s = ((k+level+j) % (count-1)+1)*w
            f.panel(s, sill+.1, 2*w-.12, head-sill-.2, ROOM[(k+level) % 3], .03)
        if m.detail:
            tint = BRONZE if (k+level*2) % 5 == 0 else FRAME
            for i in range(count+1):
                f.panel(min(max(i*w, .05), f.length-.05), sill, .09, head-sill, tint, .06)
            f.panel(f.length/2, sill, f.length, .08, tint, .065)
            f.panel(f.length/2, head-.1, f.length, .1, tint, .065)


def window(m, f, s, z, w, h, k, lit=True):
    on = lit and k % 11 == 3
    if m.detail:
        f.panel(s, z-.09, w+.22, h+.18, TRIM, .03)
    f.panel(s, z, w, h, ROOM[k % 3] if on else PANES[k % 4], .06)
    if m.detail:
        for t in (-w/6, w/6):
            f.panel(s+t, z, .07, h, FRAME, .085)
        f.panel(s, z+h*.7, w, .07, FRAME, .085)


def walls(m):
    core = [(-CX, -CY), (CX, -CY), (CX, CY), (-CX, CY)]
    m.prism(core, 0, ROOF, WALL, TERRACE)
    front, south, rear, north = m.walls(core)
    mid = front.length/2
    # Street floor, partly shaded by the first balcony.
    for i, t in enumerate((-11.3, -7.2, 7.2, 11.3)):
        window(m, front, mid+t, .95, 2.15, 1.75, i*4)
    for i, t in enumerate((-2.75, 0, 2.75)):
        front.panel(mid+t, .12 if i == 1 else .6, 2.2, 2.75 if i == 1 else 2.27, BRONZE, .05)
        if m.detail:
            for q in (-.72, -.36, 0, .36, .72):
                front.panel(mid+t+q, .7, .06, 2.05, WHITE, .08)
            front.panel(mid+t, 1.7, 1.95, .07, WHITE, .085)
    m.light(*front.xy(mid, 1), 2.7, 4.5, "ffd39a")
    if m.detail:
        for f in (front, south, north):
            for z in (.35, .8, 2.86, 3.2):
                f.panel(f.length/2, z, f.length, .05, GROOVE, .022)
    # Quiet wall bays between the front balconies.
    for level in range(5):
        z = BASE+level*STOREY
        for side in (-1, 1):
            window(m, front, mid+side*7.45, z+.95, 2.45, 1.75, level*7+side*2+5)
            m.box(side*7.45, -CY-.33, z-.12, 4.9, .66, .2, TRIM)
            if m.detail and (level+side) % 3:
                for t in ((-1.15, 1.15) if level % 2 else (1.3,)):
                    m.box(side*7.45+t, -CY-.24, z+.18, .82, .38, .58, "d4d3cc")
                    front.panel(mid+side*7.45+t, z+.25, .44, .44, IRON, .45)
            face = south if side > 0 else north
            along = (lambda y: y+CY) if side > 0 else (lambda y: CY-y)
            for i, y in enumerate((-14.2, -10.2)):
                if level == 2:
                    window(m, face, along(y), z+.95, 1.6, 1.7, level+i*5+side+4)
            window(m, face, along(-7.75), z+1.4, .55, 1.05, 4, False)
            window(m, face, along(10.3), z+1.4, .55, 1.05, 5, False)
        for i in range(7):
            window(m, rear, 2.7+i*(rear.length-5.4)/6, z+.95, 1.65, 1.6, level*5+i*3+1)
        # Doors on the recessed centre veranda.
        if level == 2:
            for i, t in enumerate((-2.75, 2.75)):
                window(m, front, mid+t, z+.35, 2.3, 2.45, i*8+3)
            window(m, front, mid+12.3, z+.95, 2.3, 1.75, 2)
    for i in range(7):
        window(m, rear, 2.7+i*(rear.length-5.4)/6, 1.1, 1.5, 1.55, i*2+1)
    for f in (south, north):
        for i, t in enumerate((4.2, 8.4, 13.2, 22.6, 27.2, 31.2)):
            window(m, f, t if f is south else f.length-t, 1.05, 1.3, 1.55, i*3+(1 if f is south else 6))
    if m.detail:
        for f, turn in ((south, 1), (north, -1)):
            for y in (-8.2, 10.6):
                x, yy = f.xy(y+CY if turn > 0 else CY-y, .12)
                m.beam((x, yy, .1), (x, yy, ROOF-.03), .07, "c9c6bc", 5)


def balconies(m):
    for level in range(5):
        # Current enclosures vary by flat. Two middle verandas and one corner remain open.
        bay(m, 0, (-X, -Y, -9.9, -8.5), (0, .28, 0, .45), level)
        bay(m, 1, (9.9, -Y, X, -8.5), (.28, 0, .45, 0), level, level == 2)
        bay(m, 2, (-5, -Y+.12, 5, -CY), (.7, .7, 0, 0), level, level == 2)
        for i, (a, b) in enumerate(((-7, -.35), (3.35, 9.8), (10.8, 17.6))):
            loose = i == 0 and level == 2
            bay(m, 3+i, (CX, a, X, b), (0, 1.05, 1.05, 0), level, loose)
            bay(m, 6+i, (-X, a, -CX, b), (1.05, 0, 0, 1.05), level, loose)
    # A fluted pier splits the centre bay from the first floor to the terrace.
    pier = m.wall((-.62, -Y+.12), (.62, -Y+.12))
    m.box(0, -Y+.82, BASE, 1.24, 1.5, ROOF-BASE, WHITE, top=False, bottom=False)
    if m.detail:
        for level in range(5):
            z = BASE+level*STOREY+(1.42 if level == 0 else 1.15)
            for i in range(6):
                pier.panel(.12+i*.2, z, .07, STOREY-1.32-(.27 if level == 0 else 0), SHADE, .09)


def stairs(m):
    for side in (-1, 1):
        x = side*(CX-1.25)
        m.box(x, 1.5, ROOF, 3.3, 3.5, 2.55, WALL, bottom=False)
        m.box(x+side*.35, 1.5, ROOF+2.55, 4.8, 4.7, .28, TRIM)
        f = m.wall((CX, -.25), (CX, 3.25)) if side > 0 else m.wall((-CX, 3.25), (-CX, -.25))
        f.panel(1.75, BASE, 1.75, ROOF+2.1-BASE, PANES[1], .45)
        m.box(side*(CX+.22), 1.5, 0, .44, 2.3, ROOF+2.55, WHITE)
        if m.detail:
            for q in (.9, 1.75, 2.6):
                f.panel(q, BASE, .12, ROOF+2.1-BASE, TRIM, .48)
            for i in range(23):
                f.panel(1.75, BASE+i*.82, 1.75, .12, TRIM, .485)


def terrace(m):
    outer = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    m.prism(outer, ROOF-.02, ROOF+.23, TRIM, TERRACE, bottom=True)
    z = ROOF+.23
    t = .22
    for x, y, w, d in ((0, -Y+.35, W-.5, t), (0, Y-.35, W-.5, t),
                       (-X+.35, 0, t, L-.9), (X-.35, 0, t, L-.9)):
        m.box(x, y, z, w, d, .36, WHITE, bottom=False)
    posts = [(sx*x, -Y+.35) for sx in (-1, 1) for x in (7.6, 11.4, 15.6)]
    posts += [(sx*(X-.35), y) for sx in (-1, 1) for y in (-11, -4, 6, 12, 17.9)]
    for x, y in posts:
        m.box(x, y, z, .38, .38, 1.02, WHITE, bottom=False)
    if m.detail:
        for h in (.68, .95):
            for sx in (-1, 1):
                m.wire((sx*5, -Y+.35, z+h), (sx*(X-.35), -Y+.35, z+h), .025, IRON)
                m.wire((sx*(X-.35), -Y+.35, z+h), (sx*(X-.35), Y-.35, z+h), .025, IRON)
            m.wire((-X+.35, Y-.35, z+h), (X-.35, Y-.35, z+h), .025, IRON)


def turret(m):
    """Paired viewing loggias, winged canopies and the porthole between them."""
    z, front, back = ROOF+.23, -Y+.35, -12.4
    depth, y = back-front, (front+back)/2
    m.box(0, y, z, 9.7, depth, 1.25, WHITE, top=TERRACE, bottom=False)
    top = z+1.25
    head = top+1.62
    m.box(0, y, top, 3.35, depth, 2.05, WHITE, bottom=False)
    m.box(0, y, top+2.05, 4.55, depth+.35, .34, TRIM)
    r = (depth+.55)/2
    for side in (-1, 1):
        for x in ((2.05, 2.55, 4.05, 4.55) if m.detail else (2.3, 4.3)):
            for yy in (front+.28, back-.28):
                m.column(side*x, yy, top, .17 if m.detail else .24, 1.4, TRIM, 8 if m.detail else 4,
                         cap=False)
        m.box(side*3.27, front+.28, top+1.4, 3.1, .42, .22, TRIM)
        m.box(side*3.27, back-.28, top+1.4, 3.1, .42, .22, TRIM)
        n = 20 if m.detail else 8
        wing = [(1.5, y-r)]+[(4.65+r*1.08*cos(-pi/2+pi*i/n), y+r*sin(-pi/2+pi*i/n))
                              for i in range(n+1)]+[(1.5, y+r)]
        if side < 0:
            wing = [(-a, b) for a, b in reversed(wing)]
        m.prism(wing, head, head+.27, TRIM, WHITE, bottom=True)
    disk(m, front-.03, top+.92, .64, "35393a")
    if m.detail:
        ring = [(.7*cos(2*pi*i/20), front-.06, top+.92+.7*sin(2*pi*i/20)) for i in range(20)]
        m.rail(ring, .06, TRIM, 4, True)
    peak = top+2.39
    for x, h in ((-1.3, .85), (-.4, .6), (.6, .8)):
        m.beam((x, y, peak), (x, y, peak+h), .045, IRON, 3)


def disk(m, y, z, r, tint):
    n = 20 if m.detail else 8
    p = [(r*cos(2*pi*i/n), y, z+r*sin(2*pi*i/n)) for i in range(n)]
    for i in range(1, n-1):
        m.tri(p[0], p[i], p[i+1], tint)


def build(m):
    m.box(0, 0, 0, W, L, .07, pavers("b5afa4"), bottom=False)
    walls(m)
    balconies(m)
    stairs(m)
    terrace(m)
    turret(m)
