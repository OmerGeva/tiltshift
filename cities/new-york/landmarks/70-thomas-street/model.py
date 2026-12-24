"""An 1870 brick loft on an iron storefront, with pedimented window heads.

Local +Y is the Thomas Street front. On the front wall s runs from the east
party line to the west one, left to right as seen from the street.
"""
from art import brick, glass, metal, warm, rectangle

PLACE = dict(name="70 Thomas Street", at=[-74.0077395, 40.7168244], angle=-30.872,
             group="building", detail=60, view=[0, 7, 12, 19.95, 28, 240],
             anchor=[0, 0, 24], replace=[[0, 0, 4, 6]])

W, FRONT, REAR = 7.52, 13.0, -13.87
HALF = W/2
LIP, CANT = FRONT-.45, FRONT-1.45           # raised membrane behind the cornice
SET = .24                                   # depth of the window reveals
BASE, TOP = 5.1, 22.0
RED = brick("b4664f")
BACK = brick("a5674f")
IRON = "605f53"
TRIM = "77766a"
SHADE = "47483f"
SASH = "39382f"
WIRE = "3a3834"
PANES = [glass(c) for c in ("4b5c68", "42525e", "566874")]
LIT = warm("6d6a62")
ROOF = "c0bfba"
COPING = "c3bfb5"
BAYS = (1.31, 3.76, 6.21)
OPEN = 1.32
FLOORS = ((5.36, 2.86), (9.45, 2.52), (13.25, 2.26), (16.8, 2.02))
FRONT_LIT = {(0, 1), (1, 0), (3, 1)}
REAR_LIT = {(0, 2), (2, 0)}


def roof_z(y):
    """Lidar puts the membrane at 20.9 m by the street and 20.3 m at the rear."""
    return 20.3+.6*(y-REAR)/(FRONT-REAR)


def extrude(w, points, near, far, paint):
    """A small profile in the wall plane, pushed out toward the street."""
    face = [w.pt(s, z, far) for s, z in points]
    for i in range(1, len(face)-1):
        w.model.tri(face[0], face[i], face[i+1], paint)
    for (a, b), (c, d) in zip(points, points[1:]+points[:1]):
        w.model.quad(w.pt(a, b, near), w.pt(c, d, near),
                     w.pt(c, d, far), w.pt(a, b, far), paint)


def sash(w, s, z, h, paint, out):
    """Two-over-two wood sash behind the brick face."""
    m = w.model
    w.panel(s, z, OPEN, h, SASH, out)
    if not m.detail:
        w.panel(s, z+.12, OPEN-.24, h-.24, paint, out+.05)
        return
    half = (h-.26)/2
    for j in (0, 1):
        for i in (-1, 1):
            w.panel(s+i*.27, z+.1+j*(half+.06), .49, half, paint, out+.03+.02*j)


def pediment(w, s, z):
    a, rise = .9, .3
    extrude(w, [(s-a, z), (s+a, z), (s+a, z+.24), (s, z+.24+rise), (s-a, z+.24)],
            0, .16, TRIM)
    for i in (-1, 1):
        points = [(s, z+.24+rise), (s+i*(a+.1), z+.21), (s+i*(a+.1), z+.34),
                  (s, z+.38+rise)]
        extrude(w, points if i > 0 else points[::-1], 0, .32, IRON)
    if w.model.detail:                      # stands in for the incised foliage
        extrude(w, [(s-.34, z+.2), (s, z+.12), (s+.34, z+.2), (s, z+.36)],
                .15, .18, SHADE)


def front(m, w):
    # Brick piers and spandrels leave true openings in front of the glazing.
    marks = [0]+[b+d for b in BAYS for d in (-OPEN/2, OPEN/2)]+[W]
    top = 20.5
    for a, b in zip(marks[::2], marks[1::2]):
        w.box((a+b)/2, BASE, b-a, SET, top-BASE, RED, -SET/2)
    for bay, s in enumerate(BAYS):
        levels = [BASE]+[q for z, h in FLOORS for q in (z, z+h)]+[top]
        for a, b in zip(levels[::2], levels[1::2]):
            w.box(s, a, OPEN, SET, b-a, RED, -SET/2)
        for floor, (z, h) in enumerate(FLOORS):
            tint = LIT if (floor, bay) in FRONT_LIT else PANES[(floor*2+bay) % 3]
            sash(w, s, z, h, tint, -SET+.02)
            pediment(w, s, z+h)
            w.box(s, z-.17, 1.62, .3, .17, TRIM, .12)
            if floor and m.detail:
                for i in (-1, 1):
                    w.box(s+i*.62, z-.39, .2, .2, .22, TRIM, .1)


def storefront(m, w):
    """Iron piers and entablature around freight doors, entry and show window."""
    w.box(W/2, 4.02, W, .3, .72, IRON, .1)
    w.box(W/2, 4.74, W+.04, .52, .16, TRIM, .2)
    w.box(W/2, 4.9, W+.04, .66, .2, IRON, .27)
    piers = (.24, 2.53, 4.99, W-.24)
    for s in piers:
        w.box(s, 0, .46, .42, 4.02, IRON, .03)
        w.box(s, .15, .54, .5, .24, TRIM, .04)
        w.box(s, 3.8, .56, .54, .22, TRIM, .05)
        if m.detail:
            for z in (1.15, 1.8, 2.45, 3.1):
                w.box(s, z, .51, .48, .15, TRIM, .035)
    # Dark, unlettered transoms.
    for a, b in zip(piers, piers[1:]):
        s, span = (a+b)/2, b-a-.46
        w.panel(s, .18, span, 3.84, SHADE, -.2)
        w.panel(s, 3.42, span-.12, .5, glass("2d3134"), -.17)
    # Paired freight doors, east bay.
    s = (piers[0]+piers[1])/2
    w.panel(s, .3, 1.74, 2.98, IRON, -.17)
    if m.detail:
        w.panel(s, .3, .05, 2.98, SHADE, -.14)
        for i in (-1, 1):
            c = s+i*.435
            for a, b in ((1.5, 2.95), (.42, 1.0)):
                for j in (-1, 1):
                    m.beam(w.pt(c-j*.33, a, -.14), w.pt(c+j*.33, b, -.14),
                           .042, TRIM, 4)
            w.panel(c, 1.2, .76, .1, TRIM, -.13)
    # Glazed entry, centre bay.
    s = (piers[1]+piers[2])/2
    w.panel(s, .3, 1.9, 2.98, IRON, -.17)
    for i in (-1, 1):
        w.panel(s+i*.47, 1.2, .68, 1.85, warm("7a705f"), -.13)
        if m.detail:
            w.panel(s+i*.47, .48, .68, .48, TRIM, -.13)
            w.box(s+i*.07, 1.35, .05, .07, .4, metal("b2965b"), -.1)
    # Single-pane show window, west bay.
    s = (piers[2]+piers[3])/2
    w.panel(s, .3, 1.88, .8, IRON, -.17)
    w.panel(s, 1.15, 1.8, 2.12, glass("6d716c"), -.14)
    # Diamond-plate vault step along the building line.
    w.box(W/2, 0, W, .8, .17, metal("6b6e6d"), .58)
    m.light(*w.pt(W/2, 3.3, .8), 4.2, "ffc98a")


def cornice(m, w):
    w.box(W/2, 20.02, W, .22, .2, TRIM, .08)
    w.box(W/2, 20.22, W, .3, 1.1, IRON, 0)
    for z, depth, high, paint in ((21.32, .74, .2, TRIM), (21.52, .96, .3, IRON),
                                 (21.82, 1.1, TOP-21.82, TRIM)):
        w.box(W/2, z, W, depth, high, paint, depth/2-.45)
    for s in (.22, 2.58, 4.94, W-.22):
        w.box(s, 20.3, .27, .42, 1.02, TRIM, .3)
        w.box(s, 19.98, .23, .26, .32, IRON, .2)
    if m.detail:
        for a in (.22, 2.58, 4.94):
            for i in range(1, 5):
                w.box(a+2.36*i/5, 21.06, .17, .3, .26, TRIM, .28)


def fire_escape(m, w):
    """The east half of the escape shared with the building next door."""
    a, b, depth = 5.18, W-.04, 1.08
    mid, span = (a+b)/2, b-a
    decks = [z-.08 for z, h in FLOORS]
    for j, z in enumerate(decks):
        z += .02 if j else .12
        if not m.detail:
            w.box(mid, z, span, depth, .07, WIRE, depth/2+.05)
            w.box(mid, z+.88, span, .07, .07, WIRE, depth)
            for s in (a, b):
                w.box(s, z, .07, .07, .9, WIRE, depth)
            continue
        for i in range(8):                  # open slats
            w.box(mid, z, span, .075, .045, WIRE, .12+i*.135)
        for s in (a, mid, b):
            w.box(s, z-.06, .05, depth, .06, WIRE, depth/2+.03)
            m.beam(w.pt(s, z, depth), w.pt(s, z+.9, depth), .024, WIRE, 4)
        for h in (.12, .9):
            m.beam(w.pt(a, z+h, depth), w.pt(b, z+h, depth), .024, WIRE, 4)
            for s in (a, b):
                m.beam(w.pt(s, z+h, 0), w.pt(s, z+h, depth), .024, WIRE, 4)
        for u, v in ((a, mid), (mid, b)):
            m.wire(w.pt(u, z+.12, depth), w.pt(v, z+.9, depth), .02, WIRE)
            m.wire(w.pt(u, z+.9, depth), w.pt(v, z+.12, depth), .02, WIRE)
        for s in (a, b):
            m.wire(w.pt(s, z+.12, .05), w.pt(s, z+.9, depth), .02, WIRE)
            m.beam(w.pt(s, z-.75, .05), w.pt(s, z-.05, depth-.1), .026, WIRE, 4)
    for low, high in zip(decks, decks[1:]):
        for d in (.42, .86):
            m.beam(w.pt(a+.35, low+.1, d), w.pt(b-.4, high, d),
                   .035 if m.detail else .055, WIRE, 4)
        if m.detail:
            for i in range(1, 12):
                t = i/12
                w.box(a+.35+(span-.75)*t, low+.1+(high-low-.1)*t,
                      .16, .44, .035, WIRE, .64)


def back(m, w):
    """Plain yard elevation. Its three-bay rhythm is an estimate."""
    for floor, (z, h) in enumerate(FLOORS):
        z = z+.45 if floor == 0 else z
        h = 2.15 if floor == 0 else h-.2
        for bay, s in enumerate((1.3, 3.76, 6.22)):
            tint = LIT if (floor, bay) in REAR_LIT else PANES[(floor+bay*2) % 3]
            sash(w, s, z, h, tint, .04)
            if m.detail:
                w.box(s, z-.14, 1.5, .2, .14, COPING, .06)
                w.box(s, z+h, 1.56, .16, .2, COPING, .04)


def rooftop(m):
    y0, y1 = REAR, CANT
    a, b = roof_z(y0), roof_z(y1)
    m.quad((-HALF, y0, a), (HALF, y0, a), (HALF, y1, b), (-HALF, y1, b), ROOF)
    # Membrane canted up behind the street cornice.
    m.quad((-HALF, y1, b), (HALF, y1, b), (HALF, LIP, 21.8), (-HALF, LIP, 21.8), ROOF)
    # Low party-wall curbs and rear coping follow the fall.
    for x in (-HALF+.13, HALF-.13):
        low = [(*p, roof_z(p[1])-.05) for p in rectangle(x, (y0+y1)/2, .26, y1-y0)]
        top = [(p[0], p[1], p[2]+.23) for p in low]
        for i in range(4):
            k = (i+1) % 4
            m.quad(low[i], low[k], top[k], top[i], COPING)
        m.quad(*top, COPING)
    m.box(0, y0+.14, a-.03, W-.52, .28, .19, COPING, bottom=False)
    # Stair bulkhead with a long metal slope rising toward the yard.
    x0, x1, r, f = .72, 3.48, -12.6, -6.15
    hi, lo = 23.6, 21.65
    side, slope = "a6a59f", metal("7c8486")
    m.quad((x0, r, 20.2), (x1, r, 20.2), (x1, r, hi), (x0, r, hi), side)
    m.quad((x1, f, 20.2), (x0, f, 20.2), (x0, f, lo), (x1, f, lo), side)
    m.quad((x0, f, 20.2), (x0, r, 20.2), (x0, r, hi), (x0, f, lo), side)
    m.quad((x1, r, 20.2), (x1, f, 20.2), (x1, f, lo), (x1, r, hi), side)
    m.quad((x0, r, hi), (x1, r, hi), (x1, f, lo), (x0, f, lo), slope)
    m.wall((x0, r), (x1, r)).panel(1.3, 20.5, .9, 2.05, "5d625f", .03)
    if m.detail:
        for i in range(1, 5):
            y, z = f+(r-f)*i/5, lo+(hi-lo)*i/5
            m.beam((x0, y, z+.02), (x1, y, z+.02), .035, "747b7d", 4)
    # Brown framed skylight on a curb.
    x, y = -1.75, .75
    z = roof_z(y)
    m.box(x, y, z-.05, 2.75, 1.65, .38, "7a6656", bottom=False)
    m.box(x, y, z+.33, 2.45, 1.35, .06, glass("76685d"), bottom=False)
    if m.detail:
        for i in (-1, 0, 1):
            m.box(x+i*.61, y, z+.39, .06, 1.35, .04, "7a6656", bottom=False)
    # Domed vent, plus two small rear stacks.
    x, y = 1.55, -5.1
    z = roof_z(y)
    m.column(x, y, z-.03, .3, .5, "a9adaa", 10 if m.detail else 6)
    m.dome(x, y, z+.47, .42, .32, metal("b5bab8"), 10 if m.detail else 6, 3 if m.detail else 1)
    for x, y in ((-2.7, -12.9), (-1.2, -13.0)):
        m.column(x, y, roof_z(y)-.03, .13, .85, metal("8d918e"), 8 if m.detail else 5)


def build(m):
    y = FRONT-SET
    body = [(-HALF, REAR), (HALF, REAR), (HALF, y), (-HALF, y)]
    heights = [roof_z(q) for _, q in body]
    for i, (p, q) in enumerate(zip(body, body[1:]+body[:1])):
        j = (i+1) % 4
        paint = SHADE if i == 2 else BACK
        m.quad((*p, -.5), (*q, -.5), (*q, heights[j]), (*p, heights[i]), paint)
    # Party-wall returns behind the cornice, up to the canted membrane.
    for x, flip in ((HALF, False), (-HALF, True)):
        ring = [(x, CANT, roof_z(CANT)), (x, y, roof_z(y)), (x, y, 21.8), (x, LIP, 21.8)]
        m.quad(*(ring[::-1] if flip else ring), BACK)
    w = m.wall((HALF, FRONT), (-HALF, FRONT))
    front(m, w)
    storefront(m, w)
    cornice(m, w)
    fire_escape(m, w)
    # One-storey rear extension, seen in lidar at 5.3 m.
    m.box(0, REAR-1.24, -.5, W, 2.48, 5.6, BACK, top="b9b6ae", bottom=False)
    m.box(0, REAR-2.36, 5.1, W, .24, .25, COPING, bottom=False)
    back(m, m.wall((-HALF, REAR), (HALF, REAR)))
    rooftop(m)
