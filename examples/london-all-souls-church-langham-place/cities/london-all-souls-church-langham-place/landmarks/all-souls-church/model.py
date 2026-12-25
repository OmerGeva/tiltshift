"""All Souls Church, Langham Place. John Nash's round portico, belfry and spire.

The portico faces -Y. Angles around it run from the front door, positive
towards +X. The outline follows the generalized OS shape. Heights divide a
published 160 ft total by eye.
"""
from math import cos, sin, pi, radians
from art import (ashlar, circle, glass, lit_stone, metal, rectangle,
                 shingle, standing_seam, warm, washed)

FRONT, SIDE, BACK, REAR = 6.0, 12.1, 28.8, 31.8
NOTCH = 9.6
BODY = [(-SIDE, FRONT), (SIDE, FRONT), (SIDE, BACK), (NOTCH, BACK), (NOTCH, REAR), (-SIDE, REAR)]
APRON = [(9.35*sin(radians(a)), -9.35*cos(radians(a))) for a in range(-90, 91, 20)]

PLACE = dict(name="All Souls Church", at=[-0.14315774, 51.51802853], angle=-30.35,
             group="attraction", view=[0, 6, 19, 18.85, 57, 8], detail=54,
             anchor=[0, 0, 49],
             replace=[circle(0, 0, 7.95, 20), BODY],
             lot=dict(surface="plaza", ground=APRON + [
                 (12.45, 5.65), (12.45, 29.15), (9.95, 32.1), (-12.45, 32.1),
                 (-12.45, 5.65)]))

STONE = ashlar("d8c7a2")
BODY_STONE = ashlar("cdbb95")
TRIM = "e4d7b8"
SHADE = "b9a681"
STEP = "c9c2b1"
BELFRY = lit_stone("dccaa3")
SPIRE = lit_stone("d2c4a2")
INNER = lit_stone("cdb68c")
LEAD = standing_seam("8b9092")
LEAD_FLAT = metal("9ba0a1")
COPPER = standing_seam("8fb59a")
SLATE = shingle("5d6167")
DOOR = "26303d"
LOUVRE = "33332f"
DARK = glass("3a444c")
GOLD = washed("e2bd66")
BLACK = "1b1c1f"


def at(a, r):
    return (r*sin(a), -r*cos(a))


def plate(m, a, r, w, z, h, tint):
    """A flat panel facing outward from the round tower."""
    (x, y), tx, ty = at(a, r), cos(a), sin(a)
    m.quad((x-tx*w/2, y-ty*w/2, z), (x+tx*w/2, y+ty*w/2, z),
           (x+tx*w/2, y+ty*w/2, z+h), (x-tx*w/2, y-ty*w/2, z+h), tint)


def block(m, a, r, z, w, d, h, tint, **kw):
    m.box(*at(a, r), z, w, d, h, tint, a, **kw)


def balustrade(m, r, z, h, bays, span, per_bay):
    """Piers and coping in both versions, turned balusters close up."""
    n = bays*(4 if m.detail else 28//bays)
    arc = [-span+2*span*i/n for i in range(n+1)]
    for p, q in zip(arc, arc[1:]):
        # One band reads as the parapet from afar. Close up it opens into rails.
        for low, high, d in ((0, .2, .19), (h-.2, h, .24)) if m.detail else ((0, h, .22),):
            a, b = at(p, r+d), at(q, r+d)
            c, e = at(q, r-d), at(p, r-d)
            m.quad((*a, z+low), (*b, z+low), (*b, z+high), (*a, z+high), TRIM)
            m.quad((*c, z+low), (*e, z+low), (*e, z+high), (*c, z+high), TRIM)
            m.quad((*a, z+high), (*b, z+high), (*c, z+high), (*e, z+high), TRIM)
    step = 2*span/bays
    closed = span > 3.1
    for i in range(bays + (0 if closed else 1)):
        a = -span+i*step
        if m.detail:
            block(m, a, r, z, .72*h, .46, h+.03, TRIM, bottom=False)
        if m.detail and i < bays:
            for j in range(per_bay):
                x, y = at(a+step*(.16+.68*(j+.5)/per_bay), r)
                m.column(x, y, z+.2, .1, .28, TRIM, 5, .13, cap=False)
                m.column(x, y, z+.48, .13, h-.68, TRIM, 5, .07, cap=False)


def order(m, a, r, z, h, rad, ionic):
    """One column of the lower Ionic or upper Corinthian ring."""
    x, y = at(a, r)
    n = (16 if ionic else 10) if m.detail else 6
    cap = .72 if ionic else .85
    if m.detail:
        block(m, a, r, z, rad*2.75, rad*2.75, .2, TRIM, bottom=False)
        m.column(x, y, z+.2, rad*1.32, .2, TRIM, n, rad*1.2)
    m.column(x, y, z+(.4 if m.detail else 0), rad, h-cap-(.4 if m.detail else 0),
             STONE if ionic else BELFRY, n, rad*.84, cap=False)
    top = z+h-cap
    if not m.detail:
        block(m, a, r, top, rad*2.5, rad*2.2, cap, TRIM, top=False, bottom=False)
    elif ionic:
        m.column(x, y, top, rad*.9, .34, TRIM, 12, rad*1.12)
        block(m, a, r, top+.52, rad*2.75, rad*2.6, .2, TRIM)
        for side in (-1, 1):
            u, v = x+side*rad*1.16*cos(a), y+side*rad*1.16*sin(a)
            p, q = (rad*1.22*sin(a), -rad*1.22*cos(a))
            m.beam((u-p, v-q, top+.3), (u+p, v+q, top+.3), .29, TRIM, 9)
            m.column(u+p, v+q, top+.24, .09, .12, SHADE, 5)
            # Close the outer end of each scroll.
            ring = [(u+p+.29*cos(t*pi/4)*cos(a), v+q+.29*cos(t*pi/4)*sin(a), top+.3+.29*sin(t*pi/4))
                    for t in range(8)]
            for i in range(1, 7):
                m.tri(ring[0], ring[i], ring[i+1], TRIM)
    else:
        m.column(x, y, top, rad*.86, .4, TRIM, 8, rad*1.18, cap=False)
        m.column(x, y, top+.36, rad*.95, .34, TRIM, 8, rad*1.42, cap=False)
        block(m, a, r, top+.7, rad*2.5, rad*2.5, .15, TRIM)


def clock(m, a):
    r = 4.02
    block(m, a, r-.1, 14.75, 2.35, .32, 2.35, TRIM)
    plate(m, a, r+.09, 1.98, 14.94, 1.98, BLACK)

    def dial(t, d):
        x, y = at(a, r+.13)
        return (x+d*sin(t)*cos(a), y+d*sin(t)*sin(a), 15.93+d*cos(t))
    if m.detail:
        for i in range(12):
            t = i*pi/6
            m.wire(dial(t, .58), dial(t, .82), .042, GOLD)
            m.wire(dial(t, .89), dial(t+pi/6, .89), .025, GOLD)
    for t, d in ((radians(305), .47), (radians(60), .76)):
        m.wire(dial(t+pi, .12), dial(t, d), .05, GOLD)


def portico(m):
    n = 60 if m.detail else 20
    # Curved steps. The floor meets the body wall behind.
    for i in range(7 if m.detail else 3):
        k = 7 if m.detail else 3
        r = 9.25-1.25*i/(k-1)
        m.column(0, 0, 1.2*i/k, r, 1.2/k, STEP, n, cap=STEP)
    m.column(0, 0, 1.2, 4.9, 8.7, INNER, 36 if m.detail else 18, cap=False)
    m.box(0, 5.0, 1.2, 6.4, 2.2, 8.7, INNER, top=False, bottom=False)
    if m.detail:
        for z in (4.9, 5.6):
            m.lathe(0, 0, [(4.9, z), (5.02, z+.05), (5.02, z+.2), (4.9, z+.25)], TRIM, 36)
    for a in (0, -1.18, 1.18):
        tall = 3.9 if a == 0 else 3.0
        w = 1.75 if a == 0 else 1.35
        block(m, a, 4.88, 1.2, w+.7, .42, tall+.4, TRIM)
        plate(m, a, 5.12, w, 1.22, tall, DOOR)
        if m.detail:
            block(m, a, 5.0, 1.6+tall, w+1.1, .7, .24, TRIM)
            plate(m, a, 5.13, .05, 1.22, tall, BLACK)
            for u in (-.25, .25):
                for z in (.3, .54):
                    b = a+u*w/5.12
                    plate(m, b, 5.15, w*.33, 1.22+tall*z, tall*.2, "303c4c")
    # The small round light over the door.
    x, y = at(0, 5.0)
    disc = [(x+.44*sin(i*pi/6), y, 7.35+.44*cos(i*pi/6)) for i in range(12)]
    for i in range(1, 11):
        m.tri(disc[0], disc[i+1], disc[i], warm("e8c987"))
    if m.detail:
        for i in range(12):
            m.beam(disc[i], disc[(i+1) % 12], .07, TRIM, 4)
        # Blank notice panels either side of the main door.
        for a in (-.42, .42):
            plate(m, a, 5.04, 1.15, 2.6, 1.8, "4c4a40")
    for a in range(-135, 136, 30):
        order(m, radians(a), 7.05, 1.2, 8.6, .53, True)
    # Entablature, soffit, cornice and lead roof.
    m.cap(circle(0, 0, 7.5, n)[::-1], 9.8, TRIM)
    m.lathe(0, 0, [(7.5, 9.8), (7.5, 10.28), (7.58, 10.3), (7.58, 11.15), (7.72, 11.25),
                   (7.95, 11.45), (7.95, 11.72), (7.75, 11.8)] if m.detail else
            [(7.5, 9.8), (7.5, 11.2), (7.95, 11.45), (7.95, 11.72), (7.75, 11.8)], STONE, n)
    m.cap(circle(0, 0, 7.75, n), 11.8, LEAD_FLAT)
    if m.detail:
        for i in range(108):
            a = -2.45+4.9*i/107
            plate(m, a, 7.76, .2, 11.24, .17, SHADE)
        for i in range(34):
            a = -2.4+4.8*i/33
            m.wire((*at(a, 4.35), 11.87), (*at(a, 7.4), 11.87), .035, "7c8283")
    balustrade(m, 7.5, 11.8, 1.15, 12, radians(140), 8)
    # Green copper runs from the tower to the nave roof.
    m.box(0, 5.1, 11.82, 6.4, 3.8, .3, COPPER, bottom=False)


def tower(m):
    n = 48 if m.detail else 18
    m.lathe(0, 0, [(4.2, 11.8), (4.2, 13.0), (4.05, 13.1), (3.95, 13.6), (3.88, 13.65), (3.88, 17.35),
                   (4.08, 17.5), (4.25, 17.75), (4.25, 17.95), (4.0, 18.1)], BELFRY, n)
    m.cap(circle(0, 0, 4.0, n), 18.1, LEAD_FLAT)
    for a in (0, pi/2, -pi/2):
        clock(m, a)
    # The spire's own shaft shows behind the open ring of columns.
    turn = pi/14
    core = circle(0, 0, 2.95, 14, -pi/2+turn)
    neck = circle(0, 0, 2.35, 14, -pi/2+turn)
    m.prism(core, 18.1, 24.6, BELFRY, cap=False, roof=neck)
    for i in range(0, 14, 2):
        a = i*pi/7
        tilt = .6/6.5
        lo, hi = 2.95*cos(turn)-.06-tilt*.8, 2.95*cos(turn)-.06-tilt*5.5
        (x, y), (u, v), c, s = at(a, lo+.12), at(a, hi+.12), cos(a), sin(a)
        m.quad((x-.36*c, y-.36*s, 18.9), (x+.36*c, y+.36*s, 18.9),
               (u+.29*c, v+.29*s, 23.6), (u-.29*c, v-.29*s, 23.6), LOUVRE)
        if m.detail:
            for j in range(11):
                z = 19.1+j*.41
                x, y = at(a, lo+.15-tilt*(z-18.9))
                m.wire((x-.3*c, y-.3*s, z), (x+.3*c, y+.3*s, z), .028, "6e6a5d")
    for i in range(14):
        order(m, (i+.5)*pi/7, 3.5, 18.1, 6.4, .29, False)
    m.cap(circle(0, 0, 3.78, n)[::-1], 24.5, TRIM)
    m.lathe(0, 0, [(3.78, 24.5), (3.8, 25.15), (3.92, 25.25), (4.12, 25.45), (4.12, 25.65),
                   (3.95, 25.75)], BELFRY, n)
    m.cap(circle(0, 0, 3.95, n), 25.75, LEAD_FLAT)
    balustrade(m, 3.72, 25.75, .9, 14, pi, 5)


def spire(m):
    """Fourteen shallow hollow faces rise to a small copper tip."""
    def star(r):
        pts = []
        for i in range(14):
            a = -pi/2+(i+.5)*pi/7
            pts.append((r*cos(a), r*sin(a)))
            if m.detail:
                pts.append((r*.9*cos(a+pi/14), r*.9*sin(a+pi/14)))
        return pts
    base, tip = 2.28, .13
    z0, z1 = 25.75, 47.7
    m.prism(star(base), z0, z1, SPIRE, roof=star(tip))
    m.column(0, 0, z1, .17, .85, metal("5f8f7e"), 6, .05)
    m.column(0, 0, z1+.85, .05, .22, metal("5f8f7e"), 5, .01)


def church(m):
    m.prism(BODY[:3]+[(-SIDE, BACK)], 0, 11.0, BODY_STONE, cap=False)
    rear = rectangle((NOTCH-SIDE)/2, (BACK+REAR)/2, NOTCH+SIDE, REAR-BACK)
    m.prism(rear, 0, 10.2, BODY_STONE, cap=LEAD_FLAT)
    mid = (FRONT+BACK)/2
    deep = BACK-FRONT
    # A projecting stone cornice and a lead gutter around the slate hips.
    for z, h, out in ((11.0, .3, .12), (11.3, .3, .4)):
        m.box(0, mid, z, 2*(SIDE+out), deep+2*out, h, TRIM)
    m.box(0, mid, 11.6, 2*SIDE+.5, deep+.5, .16, LEAD, bottom=False)
    x, y0, y1 = SIDE-1.9, FRONT+1.9, BACK-1.9
    ridge = 15.1
    a, b, c, d = [(-x, y0, 11.77), (x, y0, 11.77), (x, y1, 11.77), (-x, y1, 11.77)]
    p, q = (0, mid-2.2, ridge), (0, mid+2.2, ridge)
    m.tri(a, b, p, SLATE)
    m.quad(b, c, q, p, SLATE)
    m.tri(c, d, q, SLATE)
    m.quad(d, a, p, q, SLATE)
    if m.detail:
        for s, e in ((a, p), (b, p), (c, q), (d, q), (p, q)):
            m.beam(s, e, .13, LEAD_FLAT, 4)
    # Small roof vent near the front hip, set into the slate.
    m.box(0, mid-3.6, 13.8, 1.5, 1.1, 1.0, LEAD_FLAT, bottom=False)

    walls = [m.wall((-SIDE, FRONT), (SIDE, FRONT)), m.wall((SIDE, FRONT), (SIDE, BACK)),
             m.wall((-SIDE, BACK), (-SIDE, FRONT))]
    for w in walls:
        for z, h, out in ((0, 1.1, .1), (4.45, .22, .12), (5.35, .26, .14)):
            if m.detail or z == 5.35:
                w.box(w.length/2, z, w.length+.2, .24, h, TRIM if z else BODY_STONE, out-.12)
    if m.detail:
        for w in walls:
            for i in range(int(w.length/.52)):
                w.panel(.3+i*.52, 11.03, .25, .22, SHADE, .15)
    front = walls[0]
    for s in (2.0, front.length-2.0):
        front.box(s, 0, 1.7, .3, 2.95, TRIM, .05)
        front.panel(s, .15, 1.25, 2.55, "35433e", .23)
    for j, w in enumerate(walls[1:]):
        for i in range(6):
            s = w.length*(i+.5)/6
            on = (i*5+j*3) % 7 in (1, 4)
            low = (i*3+j*5) % 7 == 2
            if m.detail:
                w.box(s, 1.55, 2.0, .3, .2, TRIM, .06)
                w.box(s, 5.72, 2.2, .3, .2, TRIM, .06)
                w.arch(s, 5.92, 2.15, 4.5, TRIM, .05, 12)
                w.panel(s, 1.75, 1.9, 2.55, TRIM, .05)
            w.panel(s, 1.8, 1.5, 2.3, warm("a99a78") if low else DARK, .1)
            w.arch(s, 5.95, 1.75, 4.2, warm("b5a37b") if on else DARK, .1, 12 if m.detail else 5)
            if m.detail:
                for u in (-.29, .29):
                    w.panel(s+u, 5.95, .07, 4.05, TRIM, .14)
                    w.panel(s+u*.86, 1.8, .06, 2.3, TRIM, .14)
                for z in (6.8, 7.65, 8.5, 9.27):
                    w.panel(s, z, 1.7, .06, TRIM, .15)
                for z in (2.55, 3.3):
                    w.panel(s, z, 1.5, .06, TRIM, .15)


def build(m):
    church(m)
    portico(m)
    tower(m)
    spire(m)
    for a in (-75, -45, -15, 15, 45, 75):
        m.light(*at(radians(a), 6.0), 6.2, 4.6, "ffc27a")
    for i in range(7):
        m.light(*at((i-3)*2*pi/7, 3.2), 21.2, 3.4, "ffc37d")
