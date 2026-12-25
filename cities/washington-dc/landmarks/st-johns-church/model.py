"""St. John’s Church, its gilded lantern and tower, and the adjoining parish house."""
from math import pi, sin, cos
from art import rectangle, glass, warm, washed, shingle, standing_seam, brass
from details import hip, shrub
from architecture import outline

PLACE = dict(
    name='St. John’s Church, Lafayette Square',
    at=[-77.0360756, 38.900442],
    angle=0,
    group='landmark',
    order=66,
    detail=62,
    replace=[[11.18, 1.13, 4, 4]],
    view=[9.2, 0, 8.4, 19.1, 58, 34],
)

BASE = -2.5
stucco = "f8e7ba"
white = "f5f1e6"
bright = washed("eee9dc")
slate = shingle("646b71")
deck = standing_seam("50585e")
flat = "c9c6ba"
dark = glass("44525c")
amber = warm("5a5a59")
door = "3f4a50"
louvre = "67727a"
gold = brass("e2b13f")


def span(x0, y0, x1, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def opening(w, s, z, width, h, fill, hood=False):
    """Rectangular sash in a white surround. The pane survives at a distance."""
    if w.model.detail:
        w.panel(s, z-.14, width+.36, h+.4, white, .05)
        w.box(s, z-.2, width+.56, .24, .15, white, .1)
        w.box(s, z+h+.2, width+(.8 if hood else .5), .36 if hood else .22, .19, white, .12)
        w.panel(s, z, width, h, fill, .1)
        w.panel(s, z+h*.49, width, .08, white, .13)
        if width > 1.6:
            for side in (-1, 1):
                w.panel(s+side*width*.27, z, .13, h, white, .14)
    else:
        w.panel(s, z, width, h, fill, .1)


def lunette(w, s, z, r, fill):
    """Semicircular fanlight with radiating bars."""
    m = w.model
    n = 10 if m.detail else 6

    def fan(radius, paint, out):
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(w.pt(s, z, out), w.pt(s+radius*cos(a), z+radius*sin(a), out),
                  w.pt(s+radius*cos(b), z+radius*sin(b), out), paint)
    if m.detail:
        fan(r+.2, white, .05)
        w.box(s, z-.2, 2*r+.6, .24, .2, white, .1)
    fan(r, fill, .1)
    if m.detail:
        for i in range(1, 6):
            a = pi*i/6
            m.beam(w.pt(s, z, .12), w.pt(s+r*cos(a), z+r*sin(a), .12), .04, white, 4)


def cornice(w, z, h=.42, out=.42, blocks=True):
    """Continuous eave with small modillions below it."""
    m = w.model
    w.box(w.length/2, z-h, w.length+2*out, out, h, white, out/2)
    if m.detail and blocks:
        n = max(2, round(w.length/.95))
        for i in range(n):
            w.box(w.length*(i+.5)/n, z-h-.17, .24, .28, .17, white, .14)


def gable(m, x0, y0, x1, y1, z, rise, *, along, ends=(True, True), over=.45):
    """Slate gable. `ends` marks exposed pediments at the low and high end."""
    def p(u, v, h):
        return (u, v, h) if along == "x" else (v, u, h)
    a0, a1, b0, b1 = (x0, x1, y0, y1) if along == "x" else (y0, y1, x0, x1)
    mid, half = (b0+b1)/2, (b1-b0)/2
    lo, hi = a0-(over if ends[0] else 0), a1+(over if ends[1] else 0)

    def quad(a, b, c, d, paint):
        m.quad(*((a, b, c, d) if along == "x" else (d, c, b, a)), paint)
    t = z+.1
    top = t+rise
    e = half+over
    quad(p(lo, mid-e, t), p(hi, mid-e, t), p(hi, mid, top), p(lo, mid, top), slate)
    quad(p(hi, mid+e, t), p(lo, mid+e, t), p(lo, mid, top), p(hi, mid, top), slate)
    for end, face, edge, sign in ((ends[0], a0, lo, -1), (ends[1], a1, hi, 1)):
        if not end:
            continue
        tri = [p(face, mid-half, z), p(face, mid+half, z), p(face, mid, top-.12)]
        if (sign < 0) == (along == "x"):
            tri = [tri[1], tri[0], tri[2]]
        m.tri(*tri, stucco)
        for side in (-1, 1):
            # Raking board: front, soffit and a lip standing clear of the slates.
            foot, peak = mid+side*(e+.04), mid
            face_at, inner = edge+sign*.06, edge-sign*.26
            front = [p(face_at, foot, t-.36), p(face_at, peak, top-.36), p(face_at, peak, top+.06), p(face_at, foot, t+.06)]
            lip = [p(face_at, foot, t+.06), p(face_at, peak, top+.06), p(inner, peak, top+.06), p(inner, foot, t+.06)]
            under = [p(face, foot, t-.36), p(face, peak, top-.36), p(face_at, peak, top-.36), p(face_at, foot, t-.36)]
            rear = [p(inner, foot, t-.02), p(inner, foot, t+.06), p(inner, peak, top+.06), p(inner, peak, top-.02)]
            # The first outline faces outward for one combination of end, side and axis.
            if (sign*side > 0) == (along == "x"):
                front, lip, under, rear = (q[::-1] for q in (front, lip, under, rear))
            for q in (front, lip, under, rear):
                m.quad(*q, white)


def tower(m, x, y):
    # Stucco block rising through the nave roof.
    m.box(x, y, 8.1, 4.3, 4.3, 5.55, stucco)
    m.box(x, y, 11.05, 4.48, 4.48, .24, white)
    m.box(x, y, 13.55, 4.6, 4.6, .2, white)
    m.box(x, y, 13.75, 5.1, 5.1, .25, white)
    if m.detail:
        for w in m.walls(rectangle(x, y, 4.3, 4.3)):
            w.panel(w.length/2, 11.6, 3.05, 1.55, "dfca98", .04)
            w.panel(w.length/2, 11.68, 2.9, 1.39, "fbecc6", .07)
    # Two canted white belfry stages, each with one louvred arch per face.
    for z, size, h, wide, tall in ((14, 3.3, 3.45, 1.1, 2.3), (18.15, 2.66, 3.05, .92, 1.95)):
        ring = outline(rectangle(x, y, size, size), .42)
        m.prism(ring, z, z+h, bright)
        if m.detail:
            m.prism(outline(rectangle(x, y, size+.22, size+.22), .45), z, z+.35, bright)
        for w in m.walls(rectangle(x, y, size, size)):
            c = w.length/2
            if m.detail:
                w.arch(c, z+.55, wide+.3, tall+.17, white, .045, 8)
                w.arch(c, z+.65, wide, tall, louvre, .08, 8)
                for i in range(5):
                    w.panel(c, z+.88+i*tall*.155, wide-.1, .09, white, .11)
                for side in (-1, 1):
                    w.box(c+side*(size/2-.52), z+.35, .2, .14, h-.35, white, .03)
            else:
                w.arch(c, z+.65, wide, tall, louvre, .08, 4)
        for k, (grow, lift) in enumerate(((.2, 0), (.85, .24))):
            m.prism(outline(rectangle(x, y, size+grow, size+grow), .5), z+h+lift, z+h+lift+.25, bright,
                    bottom=m.detail and bool(k))
    # Pediments on the lower stage give the tower its broken outline.
    z = 17.94
    for w in m.walls(rectangle(x, y, 4.0, 4.0)):
        c = w.length/2
        a, b, peak = w.pt(c-1.45, z, 0), w.pt(c+1.45, z, 0), w.pt(c, z+.62, 0)
        back = w.pt(c, z+.62, -1)
        m.tri(a, b, peak, bright)
        m.tri(b, w.pt(c+1.45, z, -1), back, bright)
        m.tri(b, back, peak, bright)
        m.tri(a, peak, back, bright)
        m.tri(a, back, w.pt(c-1.45, z, -1), bright)
    m.column(x, y, 21.69, 1.32, .2, gold, 16 if m.detail else 10)
    m.dome(x, y, 21.89, 1.17, 1.16, gold, 16 if m.detail else 10, 5 if m.detail else 3)
    m.column(x, y, 23, .1, .4, gold, 6)
    m.ellipsoid(x, y, 23.58, .27, .27, .27, gold, *((8, 4) if m.detail else (5, 3)))
    m.column(x, y, 23.8, .05, .75, gold, 5)
    # Arrow vane.
    m.beam((x-.95, y+.3, 24.3), (x+.95, y-.3, 24.3), .06, gold, 4)
    m.box(x-.78, y+.25, 24.12, .46, .07, .36, gold, -.306)


def lantern(m, x, y):
    ring = outline(rectangle(x, y, 3.5, 3.5), 1.025)
    m.box(x, y, 11.75, 3.9, 3.9, .5, deck)
    m.prism(outline(rectangle(x, y, 3.8, 3.8), 1.11), 12.25, 12.55, white)
    m.prism(ring, 12.55, 14.35, white)
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, 12.72, w.length-.42, 1.4, amber if i % 3 == 1 else dark, .05)
        if m.detail:
            w.panel(w.length/2, 12.72, .06, 1.4, white, .08)
    m.prism(outline(rectangle(x, y, 4, 4), 1.17), 14.35, 14.62, white, bottom=True)
    n = 18 if m.detail else 10
    m.dome(x, y, 14.62, 1.86, 1.02, gold, n, 5 if m.detail else 3)
    m.column(x, y, 15.58, .32, .22, gold, 8)
    m.ellipsoid(x, y, 15.98, .22, .22, .24, gold, *((7, 4) if m.detail else (5, 3)))
    m.box(x, y, 16.12, .15, .15, 1.15, gold)
    m.box(x, y, 16.72, .13, .74, .15, gold)


def church(m):
    # Survey roof outline: nave, wings, transept and chancel.
    nave = span(-16.5, -7.03, -4.95, 4.95)
    m.prism(nave, BASE, 8.1, stucco, cap=False)
    gable(m, -19.2, -7.03, -4.95, 4.95, 8.1, 2.3, along="x", ends=(True, False))
    walls = m.walls(nave)
    for i in (0, 2):
        w = walls[i]
        cornice(w, 8.15)
        for s in ((6.3, 9.45) if i == 0 else (2.1, 5.25)):
            opening(w, s, 1.5, 1.2, 2.5, amber if s in (6.3, 5.25) else dark)
            opening(w, s, 5.85, 1.75, .85, dark)
        opening(w, 2.4 if i == 0 else 9.15, 5.85, 1, .85, dark)

    # Six-column portico, two shallow steps above the plaza.
    front = walls[3]
    c = front.length/2
    m.prism(span(-20.35, -7.7, -16.5, 5.62), BASE, .54, "aa8877")
    m.prism(span(-19.85, -7.25, -16.5, 5.17), .54, .72, "bca093")
    for k in range(6):
        y = -6.42+k*(11.8-1.04)/5
        n = 14 if m.detail else 6
        m.column(-18.65, y, .72, .5, 6.18, bright, n, .41, cap=False)
        if m.detail:
            m.column(-18.65, y, .72, .62, .2, white, n)
            m.column(-18.65, y, 6.72, .43, .18, white, n, .6)
        m.box(-18.65, y, 6.9, 1.2, 1.2, .2, white, top=False)
    m.box(-17.85, -1.04, 7.1, 2.7, 11.98, 1, "f3e9cd")
    ends = m.walls(span(-19.2, -7.03, -16.5, 4.95))
    ends[3].box(c, 7.72, front.length+.84, .42, .42, white, .21)
    for w in (ends[0], ends[2]):
        cornice(w, 8.15)
    if m.detail:
        ends[3].box(c, 7.1, front.length+.1, .12, .16, white, .06)
        for i in range(13):
            ends[3].box(front.length*(i+.5)/13, 7.55, .24, .28, .17, white, .14)
    front.panel(c, .45, 2.1, 3.55, door, .1)
    if m.detail:
        front.box(c, 4, 2.7, .32, .3, white, .14)
        for side in (-1, 1):
            front.box(c+side*1.22, .45, .26, .16, 3.55, white, .08)
        front.panel(c, .45, .07, 3.4, "758186", .14)
        front.panel(c, 4.55, front.length, .2, white, .04)
    lunette(front, c, 4.85, 1.45, amber)
    m.light(*front.xy(c, 1.3), 4.1, 4.5, "ffc47c")

    # Low side wings with their own doors toward 16th Street.
    for y0, y1, out in ((-10.22, -7.03, 0), (4.95, 8.6, 2)):
        ring = span(-16.89, y0, -12.1, y1)
        m.prism(ring, BASE, 5.05, stucco, flat)
        ws = m.walls(ring)
        for i in (1, 3, out):
            w = ws[i]
            w.box(w.length/2, 4.95, w.length+.36, .3, .32, white, .05)
            if m.detail:
                w.panel(w.length/2, 4.2, w.length, .16, white, .04)
        opening(ws[3], ws[3].length/2, .3, 1.25, 2.5, door)
        opening(ws[out], ws[out].length/2, 1.35, 1.15, 2.4, amber if out == 0 else dark)

    # Transept arms, with a pediment and broad fanlight on each street face.
    arm = span(-4.95, -9.73, 6.6, 8.18)
    m.prism(arm, BASE, 8.1, stucco, cap=False)
    gable(m, -4.95, -9.73, 6.6, 8.18, 8.1, 2.15, along="y")
    ws = m.walls(arm)
    for i in (0, 2):
        w = ws[i]
        cornice(w, 8.15)
        c = w.length/2
        lunette(w, c, 4.75, 1.65, amber)
        opening(w, c, 1.3, 2, 2.35, amber if i else dark)
        for k in (-1, 1):
            opening(w, c+k*3.95, 1.3, 1.1, 2.35, amber if k == i-1 else dark)
            opening(w, c+k*3.95, 4.95, 1.1, 1.85, amber if k == 1 and i == 0 else dark)
        if m.detail:
            w.panel(c, 4.35, w.length, .2, white, .04)
    for w in m.walls(span(-4.95, -9.73, 6.6, -7.03))[1::2] + m.walls(span(-4.95, 4.95, 6.6, 8.18))[1::2]:
        w.box(w.length/2, 7.73, w.length, .4, .42, white, .2)

    # Chancel and the high Palladian window at its east gable.
    east = span(6.6, -7.01, 14.45, 4.95)
    m.prism(east, BASE, 8.1, stucco, cap=False)
    gable(m, 6.6, -7.01, 14.45, 4.95, 8.1, 2.3, along="x", ends=(False, True))
    ws = m.walls(east)
    for i in (0, 2):
        cornice(ws[i], 8.15)
    lunette(ws[0], ws[0].length*.56, 5.65, 1.3, amber)
    w, c = ws[1], ws[1].length/2
    for side in (-1, 1):
        w.box(c+side*(c-.7), 7.73, 1.4, .42, .42, white, .21)
        opening(w, c+side*1.35, 4.95, .72, 2.1, dark)
    if m.detail:
        w.arch(c, 4.8, 1.75, 4, white, .06, 10)
    w.arch(c, 4.95, 1.4, 3.65, amber, .11, 8 if m.detail else 5)

    # Raised crossing under a shallow hip.
    core = span(-4.95, -7.03, 6.6, 4.95)
    m.prism(core, 8.1, 10.85, stucco, cap=False)
    x, y = .825, -1.04
    m.prism(rectangle(x, y, 12.35, 12.8), 10.65, 10.95, white, cap=False, bottom=True)
    m.prism(rectangle(x, y, 12.45, 12.9), 10.95, 12.05, slate, roof=rectangle(x, y, 3.7, 3.7))
    lantern(m, x, y)
    tower(m, -14.4, y)

    # Low canted vestry bay and recessed door on H Street.
    m.prism(span(6.6, -9, 8.95, -7.01), BASE, 4.75, stucco, flat)
    entry = m.walls(span(6.6, -9, 8.95, -7.01))[0]
    entry.panel(1.2, .7, 1.25, 2.75, door, .08)
    entry.box(1.2, 4.55, 2.35, .3, .3, white, .1)
    if m.detail:
        entry.box(1.2, 3.55, 1.75, .3, .25, white, .12)
        for i in range(3):
            entry.box(1.2, -.2, 1.9, .35*(3-i), .3*(i+1), "b9aa9c", .17*(3-i))
    bay = [(8.95, -7.01), (8.95, -9.75), (10.45, -11.25), (12.9, -11.25), (14.4, -9.75), (14.4, -7.01)]
    m.prism(bay, BASE, 4.75, stucco, cap=False)
    m.prism([(8.7, -7.01), (8.7, -9.86), (10.34, -11.55), (13.01, -11.55), (14.7, -9.86), (14.7, -7.01)],
            4.7, 5, white, bottom=True, cap=False)
    m.prism([(8.7, -7.01), (8.7, -9.86), (10.34, -11.55), (13.01, -11.55), (14.7, -9.86), (14.7, -7.01)],
            5, 5.55, slate, roof=[(8.9, -7.01), (8.9, -7.4), (10.8, -7.8), (12.6, -7.8), (14.5, -7.4), (14.5, -7.01)])
    for i, w in enumerate(m.walls(bay)[1:4]):
        opening(w, w.length/2, 1.5, 1.35, 2.55, amber if i == 1 else dark)

    # Flat-roofed vestry and the glazed link to the parish house.
    m.prism(span(5.86, 4.95, 14.04, 11.65), BASE, 5.3, stucco, flat)
    m.prism(span(14.04, 1.74, 19.6, 11.35), BASE, 4.25, stucco, flat)
    link = m.walls(span(14.45, 1.74, 19.6, 11.35))[0]
    link.box(link.length/2, 4.05, link.length, .36, .42, white, .18)
    link.panel(2.9, .6, 1.95, 2.55, amber, .08)
    link.panel(.85, 1.5, 1.05, 1.6, dark, .08)
    if m.detail:
        for s in (1.87, 2.9, 3.93):
            link.box(s, .6, .16, .16, 2.65, white, .1)
        link.box(2.9, 3.2, 2.5, .24, .22, white, .12)
        for i in range(3):
            link.box(2.9, -.3, 3.4, .4*(3-i), .3*(i+1), "c9a284", .2*(3-i))
        m.box(17.1, 7.4, 4.25, .8, 1.6, .7, "8d9494")
        vestry = m.walls(span(5.86, 4.95, 14.04, 11.65))[2]
        for s in (2, 4.1, 6.2):
            opening(vestry, s, 1.6, .95, 1.8, dark)


def dormer(w, s, z, width, depth, h):
    m = w.model
    w.box(s, z, width, depth, h, white, -depth/2, top=deck)
    w.panel(s, z+.28, width*.58, h-.5, dark, .05)
    # A little pediment remains part of the parish-house roofline.
    a, b, c = w.pt(s-width*.68, z+h, .14), w.pt(s+width*.68, z+h, .14), w.pt(s, z+h+.52, .14)
    d, e, f = w.pt(s-width*.68, z+h, -depth), w.pt(s+width*.68, z+h, -depth), w.pt(s, z+h+.52, -depth)
    m.tri(a, b, c, white)
    m.quad(b, e, f, c, deck)
    m.quad(a, c, f, d, deck)


def parish(m):
    x0, y0, x1, y1 = 19.58, -7.0, 38.52, 12.38
    body = span(x0, y0, x1, y1)
    top = 13.5
    m.prism(body, BASE, top, stucco, cap=False)
    floors = ((1.45, 2.75), (5.6, 2.55), (9.6, 2))
    ws = m.walls(body)
    # The outer pairs of bays stand slightly proud of the centre.
    for u0, u1 in ((x0, x0+7.25), (x1-7.25, x1)):
        m.prism(span(u0, y0-.38, u1, y0), BASE, top, stucco, cap=False)
    south = m.wall((x0, y0-.38), (x1, y0-.38))
    for j, (z, h) in enumerate(floors):
        for k, s in enumerate((1.95, 5.35, 9.47, 13.59, 16.99)):
            lit = (2*j+3*k) % 7 in (1, 4)
            if k == 2:
                if j:
                    opening(ws[0], s, z, 2.6, h, amber if lit else dark, True)
            else:
                opening(south, s, z, 1.25, h, amber if lit else dark, True)
    for i, count in ((1, 4), (2, 5), (3, 4)):
        w = ws[i]
        for j, (z, h) in enumerate(floors):
            for k in range(count):
                if i == 1 and k > 1:
                    continue
                opening(w, w.length*(k+.5)/count, z, 1.1, h,
                        amber if (2*j+3*k+i) % 7 == 2 else dark)
    if m.detail:
        for i, w in enumerate((south, *ws[1:])):
            w.panel(w.length/2, 13.0, w.length, .14, white, .04)
        for u0, u1 in ((0, 7.25), (11.69, 18.94)):
            south.panel((u0+u1)/2, 4.8, u1-u0, .2, white, .04)

    # Entrance hood, white steps and the two angled flag staffs.
    w = ws[0]
    w.panel(9.47, 1.05, 1.5, 3, door, .08)
    w.box(9.47, 4.15, 2.7, .95, .3, white, .47)
    for side in (-1, 1):
        w.box(9.47+side*1.05, 1.05, .28, .4, 3.1, white, .2)
        w.box(9.47+side*1.5, BASE, .32, 3.1, 3.7 if m.detail else 3.5, white, 1.55)
    for i in range(5 if m.detail else 1):
        w.box(9.47, BASE, 2.7, .62*(5-i), 2.5+.21*(i+1), "d9d3c6", .31*(5-i))
    for side in (-1, 1):
        s = 9.47+side*1.9
        a, b = w.pt(s, 6, .1), w.pt(s, 7.5, 2)
        m.beam(a, b, .045, white, 4)
        rows = 5 if m.detail else 1
        for i in range(rows):
            t, u = i/rows, (i+1)/rows
            paint = ("c94c48" if i % 2 == 0 else "f6efe0") if side < 0 else ("f3eddd" if i != 2 else "c94c48")
            if not m.detail:
                paint = "d58078" if side < 0 else "eadfd2"
            p = [w.pt(s, 6.35+1.15*q, .55+1.45*q) for q in (t, u)]
            low = [(q[0], q[1], q[2]-1.7) for q in p]
            m.quad(low[0], low[1], p[1], p[0], paint)
            m.quad(low[1], low[0], p[0], p[1], paint)
            if m.detail and side < 0 and i > 2:
                # Navy canton at the hoist, near the tip of the staff.
                for d in (-.04, .04):
                    c = [w.pt(s+d, 6.35+1.15*q-h, .55+1.45*q) for q, h in ((t, .8), (u, .8), (u, 0), (t, 0))]
                    m.quad(*(c if d > 0 else c[::-1]), "3c4f78")

    # Heavy bracketed eave, slate mansard, white curb and low metal roof.
    ring = span(x0, y0-.38, x1, y1)
    m.prism(span(x0-.75, y0-1.13, x1+.75, y1+.75), top-.1, top+.3, white, bottom=True)
    if m.detail:
        for w in m.walls(ring):
            n = round(w.length/1.2)
            for i in range(n):
                w.box(w.length*(i+.5)/n, top-.72, .25, .55, .62, white, .27)
    foot = span(x0+.15, y0-.23, x1-.15, y1-.15)
    head = span(x0+1.4, y0+1.02, x1-1.4, y1-1.4)
    m.prism(foot, top+.3, 17.1, slate, cap=False, roof=head)
    cx, cy = (x0+x1)/2, (y0-.38+y1)/2
    wide, deep = x1-x0-2.8, y1-y0-2.42
    m.prism(rectangle(cx, cy, wide+.3, deep+.3), 17.0, 17.28, white, bottom=True)
    hip(m, cx, cy, 17.29, wide, deep, 1.15, deck)
    ws = m.walls(foot)
    for i, spots in ((0, (3.5, 9.32, 15.14)), (1, (4, 15)), (2, (4, 14.6)), (3, (7.2, 12.4))):
        for s in spots:
            dormer(ws[i], s, top+.35, 1.55, 1.15, 1.75)

    # Tall party-wall chimneys and the small vents visible from above.
    for x, y, w, d in ((x0+.55, 8.4, .85, 1.75), (x0+.55, -2.4, .85, 1.75), (27.3, y1-.5, 1.8, .85),
                       (x1-.55, 7, .85, 1.75), (x1-.55, -1.6, .85, 1.75)):
        m.box(x, y, top+.3, w, d, 5.35, white)
        m.box(x, y, 18.95, w+.3, d+.3, .24, white)
    for x, y in ((22.8, 5.4), (21.6, 2.5), (24.9, 1.5)):
        m.column(x, y, 17.4, .33, 1.05, "a9574b", 8 if m.detail else 5)
    m.box(28.6, 7.3, 17.5, 1, .75, 1.05, "aeb6b8")

    # Open escape stair at the rear of the east side.
    ex = span(38.52, 2.23, 39.75, 8.2)
    for z in (4.3, 8.3, 12.3):
        m.prism(ex, z, z+.2, "ead8a8", bottom=True)
    for y in (2.33, 5.2, 8.1):
        m.box(39.65, y, BASE, .18, .18, 14.8, "ead8a8")
    if m.detail:
        for z, a, b in ((.2, 2.4, 8), (4.5, 8, 2.4), (8.5, 2.4, 8)):
            m.beam((39.1, a, z), (39.1, b, z+3.9), .13, "d8c08a", 4)
        for x in (20.8, 22.5, 24.2, 33.9, 35.6, 37.3):
            shrub(m, x, -9.1, 0, .6, "5b8b50", 7)
        for x in (-10.8, -9.1, -7.4, -5.9):
            shrub(m, x, -8.5, 0, .62, "5b8b50", 7)
        for x in (-3.2, -1, 2.7, 5):
            shrub(m, x, -10.75, 0, .52, "648f54", 7)


def build(m):
    church(m)
    parish(m)
