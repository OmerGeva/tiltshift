"""The 1928 Dade County Courthouse, 73 West Flagler Street, Miami.

Every tier is square about the tower axis and shares one 4.65 m bay.
"""
from art import ashlar, brass, glass, leaf, metal, pavers, rectangle, scale, turf, warm

PLACE = dict(name="Miami-Dade County Courthouse", at=[-80.195139, 25.7746015],
             group="attraction", angle=1.9, view=[0, 0, 47, 18.35, 57, -48],
             detail=110, replace=[[-25.85, -25.8, 25.85, 25.8]])

BAY = 4.65
STONE = ashlar("e4dfd2")
TRIM = ashlar("f0ebdf")
SHADE = ashlar("c4beb0")
RECESS = ashlar("aaa597")
PLINTH = ashlar("b9b7b0")
STEP = ashlar("cfccc4")
SLATE = pavers("77807d")
DECK = ashlar("a29f97")
LEAD = ashlar("a9adac")
LEAD_EDGE = ashlar("c0c3c0")
GLASS = glass("35424b")
LIT = warm("9a8769")
MULLION = metal("d3cdbc")
BRONZE = brass("4d5a4e")
LAMP = warm("ffdf9f")
HEDGE = leaf("4f7040")


def square(half):
    return rectangle(0, 0, 2*half, 2*half)


def cross(arm, half):
    """A square with a notch in each corner."""
    a, h = arm, half
    return [(-a, -h), (a, -h), (a, -a), (h, -a), (h, a), (a, a),
            (a, h), (-a, h), (-a, a), (-h, a), (-h, -a), (-a, -a)]


def crown(half, back=10.3, arm=7.9):
    """Four projecting fronts joined by set-back diagonal corners."""
    a, b, h = arm, back, half
    return [(-a, -h), (a, -h), (a, -b), (b, -a), (h, -a), (h, a), (b, a), (a, b),
            (a, h), (-a, h), (-a, b), (-b, a), (-h, a), (-h, -a), (-b, -a), (-a, -b)]


def octagon(half):
    c = half*.757
    return [(-c, -half), (c, -half), (half, -c), (half, c),
            (c, half), (-c, half), (-half, c), (-half, -c)]


def occupied(face, floor, bay):
    n = face*7919+floor*3571+bay*1277+(floor+3)*(bay+5)*(face+2)*389
    return (n ^ n >> 5) % 101 < 13


def casement(m, face, s, z, w, h, lit=False, out=.05, bars=2, sill=True):
    """Bronze-framed opening. The same rooms are lit at both detail levels."""
    face.panel(s, z, w, h, LIT if lit else GLASS, out)
    if not m.detail:
        return
    for i in range(bars):
        face.panel(s+w*((i+1)/(bars+1)-.5), z, .1, h, MULLION, out+.04)
    face.panel(s, z+h*.6, w, .09, MULLION, out+.05)
    if sill:
        face.panel(s, z-.22, w+.36, .22, TRIM, out+.07)


def cornice(m, ring, z, h, tint=TRIM, top=DECK):
    m.prism(ring, z, z+h, tint, cap=top, bottom=True)


def parapet(m, outer, inner, z, top, floor, tint=STONE):
    """Upstand around a roof, open in the middle."""
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, SHADE)


def balusters(m, face, s, z, width, h):
    """Dark gaps read as a pierced balustrade."""
    if m.detail:
        n = max(3, round(width/.62))
        for i in range(n):
            face.panel(s+width*((i+.5)/n-.5), z, .27, h, RECESS, .04)
    else:
        face.panel(s, z, width, h, SHADE, .04)


def stair(m, side, width, out, z0, z1, run):
    """Steps climbing toward the building, `out` metres from the axis."""
    n = 9 if m.detail else 3
    rise, tread = (z1-z0)/n, run/n
    ends = [(-width/2, -out-run), (width/2, -out-run)]
    face = m.wall(*[(x*side, y*side) for x, y in ends])
    mid = width/2
    for i in range(n):
        near, far = -tread*i, -tread*(i+1)
        z = z0+rise*i
        face.panel(mid, z, width, rise, STEP, near)
        m.quad(face.pt(0, z+rise, near), face.pt(width, z+rise, near),
               face.pt(width, z+rise, far), face.pt(0, z+rise, far), TRIM)
        for s, flip in ((0, True), (width, False)):
            p = [face.pt(s, z0, near), face.pt(s, z0, far),
                 face.pt(s, z+rise, far), face.pt(s, z+rise, near)]
            m.quad(*(p[::-1] if flip else p), PLINTH)


def lamp(m, x, y, z):
    n = 8 if m.detail else 4
    m.column(x, y, z, .3, .8, BRONZE, n, .17)
    m.column(x, y, z+.8, .13, 2.9, BRONZE, n, .1)
    m.box(x, y, z+3.62, 1.35, .16, .16, BRONZE)
    for dx in (-.6, .6):
        m.column(x+dx, y, z+3.78, .22, .75, LAMP, n, .25)
        if m.detail:
            m.column(x+dx, y, z+4.53, .29, .22, BRONZE, n, .04)
    m.light(x, y, z+4, 5.5, "ffd08a")


def grounds(m):
    # Slate terrace with an area stair cut through its east and west sides.
    w, d, cut = 32.35, 36.95, 27.9
    m.prism([(-w, -d), (w, -d), (w, -2.1), (cut, -2.1), (cut, 2.1), (w, 2.1),
             (w, d), (-w, d), (-w, 2.1), (-cut, 2.1), (-cut, -2.1), (-w, -2.1)],
            0, 1.5, PLINTH, cap=SLATE)
    for side in (1, -1):
        stair(m, side, 49.6, d, 0, 1.5, 3.2)
        stair(m, side, 32.6, 26, 1.5, 3, 3)
        m.box(side*30.1, 0, 0, 4.4, 4.16, .09, metal("5c5c58"), bottom=False)
        for y0, y1 in ((-d, -2.1), (2.1, d)):
            m.box(side*(w-.2), (y0+y1)/2, 1.5, .4, y1-y0, .92, STEP, bottom=False)
            a, b = (side*w, y0), (side*w, y1)
            face = m.wall(a, b) if side > 0 else m.wall(b, a)
            if m.detail:
                n = 9
                for i in range(n):
                    face.panel(face.length*(i+.5)/n, 1.68, 2.9, .5, RECESS, .03)
            m.box(side*34.1, (y0+y1)/2, 0, 2.5, y1-y0-2, .1, turf("637b48"), bottom=False)
            m.box(side*33.6, (y0+y1)/2, .1, 1.05, y1-y0-4, .8, HEDGE, bottom=False)
        for end in (-1, 1):
            m.box(side*28.7, end*(d-.2), 1.5, 6.9, .4, .92, STEP, bottom=False)
        for x in (-19.8, -8, 8, 19.8):
            lamp(m, x, side*35.6, 1.5)
        for y, h in ((-34, 7.2), (-25.5, 6.4), (26, 6.8), (34, 7)):
            m.tree(side*34.4, y, .1, h, "Sabal palmetto")
        for y, h in ((-15, 3.2), (-6, 2.9), (9, 3.4), (18, 3.)):
            m.tree(side*34.5, y, .1, h, "")


def base(m):
    h = 25.75
    m.prism([(x*1.012, y*1.012) for x, y in square(h)], 1.5, 3, PLINTH, cap=STEP)
    # Deep porches face Flagler Street and the north side. Shallow loggias
    # line the east and west walls.
    p, ns, ew = 15.45, 3.9, 1.95
    plan = [(-h, -h), (-p, -h), (-p, -h+ns), (p, -h+ns), (p, -h), (h, -h),
            (h, -p), (h-ew, -p), (h-ew, p), (h, p),
            (h, h), (p, h), (p, h-ns), (-p, h-ns), (-p, h), (-h, h),
            (-h, p), (-h+ew, p), (-h+ew, -p), (-h, -p)]
    m.sides(plan, 3, plan, 11.2, STONE)
    m.sides(square(h), 11.2, square(h), 13, STONE)
    for y in (-h+ns/2, h-ns/2):
        m.quad(*[(*q, 11.2) for q in rectangle(0, y, 2*p, ns)[::-1]], SHADE)
    for x in (-h+ew/2, h-ew/2):
        m.quad(*[(*q, 11.2) for q in rectangle(x, 0, ew, 2*p)[::-1]], SHADE)
    if m.detail:
        cornice(m, square(h+.18), 11.72, .2)
        cornice(m, square(h+.55), 12.72, .3)
    cornice(m, square(h+1.1), 13, .38)
    parapet(m, square(h+.05), square(h-.65), 13.38, 16.9, 16.1)
    m.cap(square(h-.65), 16.1, DECK)

    for j, wall in enumerate(m.walls(square(h))):
        mid, porch = wall.length/2, j % 2 == 0
        depth = ns if porch else ew
        if m.detail:
            wall.panel(mid, 15.95, wall.length, .16, SHADE, .1)
            for i in range(44):       # triglyphs
                wall.panel(mid+(i-21.5)*BAY/4, 11.95, .42, .72, SHADE, .05)
        for i in range(-5, 6):
            t = i*BAY
            casement(m, wall, mid+t, 13.78, 1.9, 1.75, occupied(j, 3, i+5), .12)
            if abs(i) < 4:
                inset = .06-depth
                if porch and i == 0:
                    wall.panel(mid, 3, 2.5, 4.6, warm("bb9a68"), inset)
                    if m.detail:
                        wall.panel(mid, 3, .14, 4.6, BRONZE, inset+.05)
                        wall.panel(mid, 6.1, 2.5, .2, BRONZE, inset+.05)
                else:
                    casement(m, wall, mid+t, 3.6, 2.1, 3.7, occupied(j, 1, i+5), inset)
                casement(m, wall, mid+t, 8.35, 2.1, 2.2, occupied(j, 2, i+5), inset)
            else:
                casement(m, wall, mid+t, 3.95, 2.05, 3.5, occupied(j, 1, i+5), .05)
                casement(m, wall, mid+t, 8.6, 2.05, 2.15, occupied(j, 2, i+5), .05)
        for i in range(6):
            x, y = wall.xy(mid+(i-2.5)*BAY, -.78)
            n = 14 if m.detail else 6
            m.column(x, y, 3, .8, 7.55 if m.detail else 7.85, TRIM, n, .66, cap=False)
            if m.detail:
                m.column(x, y, 10.55, .68, .3, TRIM, n, .92, cap=False)
            wall.box(mid+(i-2.5)*BAY, 10.85, 1.9, 1.5, .36, TRIM, -.78)
        for t in (-15.95, 15.95):
            wall.box(mid+t, 3, 1.25, .3, 7.8, TRIM, .02)
            if m.detail:
                wall.box(mid+t, 10.8, 1.5, .5, .4, TRIM, .02)
        if porch:
            for t in (-9.3, 0, 9.3):
                m.light(*wall.xy(mid+t, -1.8), 7.5, 7, "ffcf8c")


def middle(m):
    """The courtroom floors, a notched square with giant Corinthian order."""
    arm, half, p, dip = 16.45, 21.05, 11.25, 1.05
    ring = cross(arm, half)
    plan = []
    for a, b in zip(ring, ring[1:]+ring[:1]):
        plan.append(a)
        wall = m.wall(a, b)
        if wall.length > 30:
            s = wall.length/2
            plan += [wall.xy(s-p), wall.xy(s-p, -dip), wall.xy(s+p, -dip), wall.xy(s+p)]
    m.sides(plan, 16.1, plan, 26.3, STONE)
    m.sides(ring, 26.3, ring, 28.4, STONE)
    if m.detail:
        cornice(m, cross(arm+.2, half+.2), 26.95, .22)
    cornice(m, cross(arm+.75, half+.75), 28.35, .42)
    parapet(m, cross(arm+.2, half+.2), cross(arm-.35, half-.35), 28.77, 30.7, 29.47)
    m.cap(cross(arm-.35, half-.35), 29.47, DECK)
    j = 0
    for a, b in zip(ring, ring[1:]+ring[:1]):
        wall = m.wall(a, b)
        s = wall.length/2
        rail = m.wall(wall.xy(0, .2), wall.xy(wall.length, .2))
        if wall.length < 30:
            for k, z in enumerate((17.8, 22.2)):
                casement(m, wall, s, z, 1.75, 2.35, occupied(j, 4+k, 7))
            balusters(m, rail, s, 29.28, 2.9, .95)
            continue
        m.quad(*[wall.pt(s+t, 26.3, d) for t, d in ((-p, -dip), (p, -dip), (p, 0), (-p, 0))][::-1], SHADE)
        for i in range(-3, 4):
            if abs(i) == 3:
                for k, z in enumerate((17.8, 22.2)):
                    casement(m, wall, s+i*BAY, z, 1.8, 2.35, occupied(j, 4+k, i+3))
                balusters(m, rail, s+i*BAY, 29.28, 2.9, .95)
                continue
            t = s+i*BAY
            casement(m, wall, t, 17.2, 2.35, 3.15, occupied(j, 4, i+3), .05-dip)
            casement(m, wall, t, 22.1, 2.75, 3.75, occupied(j, 5, i+3), .05-dip)
            if m.detail:
                wall.panel(t, 20.8, 3.1, .85, TRIM, .09-dip)
                wall.panel(t, 21, 2.5, .4, SHADE, .12-dip)
            balusters(m, rail, t, 29.28, 3.5, .95)
        for i in range(4):
            x, y = wall.xy(s+(i-1.5)*BAY, -.35)
            n = 12 if m.detail else 6
            m.column(x, y, 16.1, .66, 8.8 if m.detail else 9.85, TRIM, n, .56, cap=False)
            if m.detail:
                m.column(x, y, 24.9, .56, 1.05, TRIM, n, .85, cap=False)
            wall.box(s+(i-1.5)*BAY, 25.95, 1.65, 1.4, .36, TRIM, -.35)
        for t in (-11.75, 11.75):
            wall.box(s+t, 16.1, 1.05, .26, 9, TRIM, .02)
            if m.detail:
                wall.box(s+t, 25.1, 1.3, .44, 1.2, TRIM, .02)
        j += 1


def roundels(m, wall, z, out):
    """Plain raised blocks stand in for the carved panels between windows."""
    if m.detail:
        for t in (-11.35, -7, -2.33, 2.33, 7, 11.35):
            w = 1. if abs(t) > 11 else 1.95
            wall.panel(wall.length/2+t, z, w, 1.75, SHADE, out)
            wall.panel(wall.length/2+t, z+.28, w-.5, 1.19, TRIM, out+.05)


def shaft(m):
    core, front = 12., 12.17
    m.prism(square(12.24), 29.47, 33.55, STONE, cap=TRIM)
    m.sides(square(core), 33.55, square(core), 69.1, STONE)
    # The middle three bays stand a hand's breadth forward to the top.
    for j, wall in enumerate(m.walls(square(core))):
        s = wall.length/2
        wall.box(s, 33.55, 15.8, .34, 35.55, STONE, 0)
        for f in range(11):
            z = 30.95+f*3.47
            for i in range(-2, 3):
                out = .29 if f == 0 else .22 if abs(i) < 2 else .05
                casement(m, wall, s+i*BAY, z, 1.62, 2.08, occupied(j, 6+f, i+2), out,
                         sill=0 < f < 10)
        roundels(m, wall, 31.1, .28)
        roundels(m, wall, 65.75, .22)
        if m.detail:
            for t in (-10.1, 10.1):
                balusters(m, wall, s+t, 69.35, 2.5, .72)
    for z, h, grow in ((33.4, .34, .5), (64.75, .3, .4), (68.35, .42, .55)):
        if m.detail or z > 68:
            cornice(m, square(core+grow), z, h)
    parapet(m, square(core+.1), square(core-.35), 68.77, 70.45, 69.1)
    m.cap(square(core-.35), 69.1, DECK)
    for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.light(x*13.4, y*13.4, 31, 9, "ffd79b")
        m.light(x*11.2, y*11.2, 70, 7, "ffd79b")


def summit(m):
    ring = crown(12.12)
    m.sides(ring, 69.1, ring, 78.6, STONE)
    cornice(m, crown(12.9, 10.75, 8.35), 78.6, .5)
    attic = crown(12.25, 10.35, 7.95)
    m.sides(attic, 79.1, attic, 81.6, STONE)
    cornice(m, crown(12.6, 10.6, 8.15), 81.6, .3, top=DECK)
    if m.detail:
        cornice(m, crown(12.35, 10.5, 8.05), 77.45, .25)
    for j, wall in enumerate(m.walls(square(12.12))):
        s = wall.length/2
        # Low pediment, plain in place of its carved field.
        a, b, c = [(s-8.15, 81.9), (s+8.15, 81.9), (s, 83.85)]
        for out, tint in ((.4, TRIM), (-.6, SHADE)):
            tri = [wall.pt(*q, out) for q in (a, b, c)]
            m.tri(*(tri if out > 0 else tri[::-1]), tint)
        for q, r in ((b, c), (c, a)):
            m.quad(wall.pt(*q, .4), wall.pt(*q, -.6), wall.pt(*r, -.6), wall.pt(*r, .4), TRIM)
        if m.detail:
            tri = [wall.pt(*q, .44) for q in ((s-6.2, 82.08), (s+6.2, 82.08), (s, 83.52))]
            m.tri(*tri, SHADE)
            m.beam(wall.pt(s, 82.68, .42), wall.pt(s, 82.68, .54), .46, TRIM, 10)
            for i in range(-4, 5):
                wall.box(s+i*1.95, 83.7-abs(i)*.45, .34, .3, .55, TRIM, .2)
        for i in (-1, 0, 1):
            t = s+i*BAY
            for z, h, k in ((70.55, 1.65, 17), (72.75, 2.15, 18), (75.1, 2.2, 19)):
                casement(m, wall, t, z, 3.05 if m.detail else 2.5, h, occupied(j, k, i+2), .05, 2, False)
            if m.detail:
                for u in (-.72, .72):
                    wall.box(t+u, 70.4, .3, .24, 7, TRIM, .08, top=False)
                wall.panel(t, 72.28, 3.2, .4, TRIM, .14)
            wall.panel(t, 79.75, 2.5, 1.1, LIT if occupied(j, 20, i+2) else GLASS, .18)
            if m.detail:
                for u in (-.75, .75):
                    wall.panel(t+u, 79.75, .3, 1.1, STONE, .22)
        m.light(*wall.xy(s, 1.6), 71, 8, "ffd79b")
    # Two small windows on each diagonal corner.
    for k in (2, 6, 10, 14):
        wall = m.wall(ring[k], ring[(k+1) % 16])
        for u in (-.78, .78):
            for z in (71.6, 74.9):
                casement(m, wall, wall.length/2+u, z, .95, 1.9, False, .05, 1, False)
            wall.panel(wall.length/2+u, 79.75, .95, 1.1, GLASS, .1)

    drum = octagon(9.5)
    m.sides(drum, 81.9, drum, 87.25, STONE)
    cornice(m, octagon(9.92), 87.25, .5, top=LEAD)
    for k, (a, b) in enumerate(zip(drum, drum[1:]+drum[:1])):
        wall = m.wall(a, b)
        for i in ((-1, 0, 1) if k % 2 == 0 else (0,)):
            casement(m, wall, wall.length/2+i*BAY, 84.6, 1.15, 1.7,
                     k % 2 == 0 and occupied(k, 21, i+2), .05, 2, False)
    # Fourteen lead-grey steps. Surveyed treads are 0.68 m, risers 1.03 m.
    # From afar every second step is enough. Both versions end at one height.
    step = 1 if m.detail else 2
    for i in range(step-1, 14, step):
        z = 87.75 if i < step else 88.8+(i-step)*1.03
        r = octagon(9.55-.682*(i-(step-1)/2))
        inner = octagon(9.55-.682*(i+(step+1)/2))
        top = 88.8+i*1.03
        m.sides(r, z, r, top, LEAD)
        m.cap(r, top, LEAD_EDGE, holes=[inner[::-1]] if i < 13 else [])
    m.column(0, 0, 102.19, .5, .75, LEAD_EDGE, 8, .32)
    m.column(0, 0, 102.94, .3, .92, TRIM, 8, .06)
    if m.detail:
        for x, y in octagon(1.7):
            m.wire((x, y, 100.1), (x, y, 101.7), .05, metal("8f9492"))


def build(m):
    grounds(m)
    base(m)
    middle(m)
    shaft(m)
    summit(m)
