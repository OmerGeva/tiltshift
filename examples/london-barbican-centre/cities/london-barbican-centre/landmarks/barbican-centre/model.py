"""Barbican Centre: crescent, gallery pods, service turrets and glazed fly tower.

Local +X follows the lakeside front. The lake is on the negative Y side.
"""
from math import cos, sin, pi
from art import (brick, ceramic, glass, leaf, metal, pavers, warm,
                 rectangle, circle)

CX, CY, RI, RO, LEG = -23.8, 8, 29.5, 42, -7.6      # crescent, two straight legs
GRID = [50.1-10.63*i for i in range(11)]             # 35 ft bays along the lake
ARC, STRAIGHT = 22, 2


def crescent(r):
    """Bay boundaries from the east leg around to the west leg."""
    legs = [CY+(LEG-CY)*(1-i/STRAIGHT) for i in range(STRAIGHT)]
    return ([(CX+r, y) for y in legs]
            + [(CX+r*cos(pi*i/ARC), CY+r*sin(pi*i/ARC)) for i in range(ARC+1)]
            + [(CX-r, y) for y in legs[::-1]])


BODY = [(19, -36), (79.6, -36), (79.6, 5), (51.5, 20), (36.5, 36), (19, 30)]
LIFT = [(-38, 50), (-29.6, 50), (-29, 58), (-32.6, 63.5), (-37.8, 59.8)]
OUTLINE = ([(-61.2, -29.4), (-47.6, -29.4), (-47.6, -49), (56.6, -49), (56.6, -37),
            (80.3, -37), (80.3, 5.6), (52.2, 21), (37, 37.6), (19, 31.2)]
           + [(CX+42.9*cos(pi*i/ARC), CY+42.9*sin(pi*i/ARC)) for i in range(5, ARC+1, 2)]
           + [(-66.7, 8), (-66.7, -8.6), (-61.2, -8.6)])
WEST_PIER = [-57.9, -44.4, -54.5, -36.4]

PLACE = dict(
    name="Barbican Centre", at=[-0.093498577, 51.520074157], angle=-20,
    group="attraction", view=[-3, -6, 13, 17.75, 50, 2], detail=60,
    replace=[OUTLINE, WEST_PIER, LIFT],
    lot=dict(ground=[(-68, -45.4), (-48.8, -45.4), (-48.8, -50), (57.8, -50), (57.8, -38.2),
                     (80.7, -38.2), (80.7, 6), (52.6, 21.8), (37.3, 38.4), (19, 33), (8, 43),
                     (-12, 52), (-27.8, 52), (-27.8, 59), (-32.4, 65), (-39, 60.6),
                     (-39, 52), (-56, 41), (-68, 22)], surface="plaza"),
)

CONCRETE = "b5a68f"
PALE = "c8bba6"
SHADE = "85796a"
TILE = ceramic("ebeae3")
BRICK = brick("795145")
COURT = pavers("94675a")
PODIUM = "8f6558"
SHUTTER = "643832"
DARK = glass("2f3a40")
SMOKE = glass("3c4649")
SKY = glass("55676e")
CONSERVATORY = glass("8fb0ac")
FRAME = metal("e4e8e3")
GREEN = leaf("5d7c45")
LAMP = warm("d8b98a")


def occupied(i, j, k=0):
    return (i*7+j*11+k*5+i*j*3) % 17 < 3


def slab(m, a, b, z, h, tint):
    """A projecting curved parapet. Its inner edge stays open against the wall."""
    for i in range(len(a)-1):
        p, q, r, s = a[i], a[i+1], b[i], b[i+1]
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
        m.quad((*p, z+h), (*q, z+h), (*s, z+h), (*r, z+h), tint)
        if m.detail:
            m.quad((*r, z), (*s, z), (*q, z), (*p, z), SHADE)


def boat(m, x0, x1, back, front, z):
    """Long balcony with a canted underside and planted recesses on the pier axes."""
    low = [(x0+1.2, front+1.5), (x1-1.2, front+1.5), (x1-1.2, back), (x0+1.2, back)]
    top = [(x0, front), (x1, front), (x1, back), (x0, back)]
    m.prism(low, z, z+.75, CONCRETE, cap=False, roof=top, bottom=True)
    m.prism(top, z+.75, z+1.35, PALE, cap=CONCRETE)
    for x in GRID:
        if x0+2 < x < x1-2:
            m.box(x, front+1.45, z+1.35, 4.3, 1.6, .5, GREEN, bottom=False)


def turret(m, x, y, z, w, d, top):
    m.box(x, y, z, w, d, top-z, CONCRETE, bottom=False)
    m.box(x, y, top+.01, w-.75, d-.75, .03, SHADE, bottom=False)
    if m.detail:
        for s in (-1, 1):
            face = y+s*(d/2+.03)
            a, b = (x-.55, x+.55) if s < 0 else (x+.55, x-.55)
            m.quad((a, face, top-2.6), (b, face, top-2.6), (b, face, top-1.3), (a, face, top-1.3), DARK)


def pod(m, x, y, w, d, z, h):
    """White tiled gallery room with a gridded roof light."""
    m.box(x, y, z, w, d, h, TILE)
    m.box(x, y, z+h, w*.6, d*.55, .3, SKY, bottom=False)
    if m.detail:
        for i in (-1, 1):
            m.box(x+i*w*.1, y, z+h+.3, .13, d*.55, .08, FRAME, bottom=False)


def housing(m):
    """Five balconied floors on an open arcade, with radial roof vaults."""
    inner, outer = crescent(RI+.9), crescent(RO-.9)
    lip_in, lip_out = crescent(RI), crescent(RO)
    base, floor, n = 13.8, 2.9, 5
    eave = base+floor*n
    arcade = crescent(RI+4.2)
    for i in range(len(inner)-1):
        a, b, c, d = inner[i], inner[i+1], outer[i], outer[i+1]
        m.quad((*b, base), (*a, base), (*a, eave+.6), (*b, eave+.6), SHUTTER)
        m.quad((*c, base), (*d, base), (*d, eave+.6), (*c, eave+.6), SHUTTER)
        p, q = arcade[i], arcade[i+1]
        m.quad((*q, 10.5), (*p, 10.5), (*p, base), (*q, base), SMOKE)
        m.quad((*b, base), (*q, base), (*p, base), (*a, base), SHADE)
        m.quad((*b, 10.5), (*a, 10.5), (*p, 10.5), (*q, 10.5), COURT)
        m.quad((*c, 0), (*d, 0), (*d, 9.5), (*c, 9.5), BRICK)
        m.quad((*c, 10.8), (*d, 10.8), (*d, base), (*c, base), SMOKE)
    slab(m, lip_out, outer, 9.5, 1.3, PALE)
    for f in range(n+1):
        z = base+f*floor-.35
        slab(m, lip_out, outer, z, 1.25, CONCRETE)
        slab(m, lip_in[::-1], inner[::-1], z, 1.25, CONCRETE)
    # Occupied rooms use the same bays and panel size at both levels of detail.
    for side, path in enumerate((inner[::-1], outer)):
        for i, wall in enumerate(m.wall(a, b) for a, b in zip(path, path[1:])):
            for f in range(n):
                z = base+f*floor+.95
                for k in range(3):
                    s = wall.length*(k+.5)/3
                    if occupied(i, f, k+side*3):
                        wall.panel(s, z, .95, 1.35, LAMP, .06)
                    elif m.detail and (i+f+k) % 2:
                        wall.panel(s, z, .9, 1.4, DARK, .05)
    for i, (x, y) in enumerate(crescent(RI+1.2)[1:-1]):
        if m.detail or i % 2 == 0:
            m.column(x, y, 10.5, .62, base-10.5, CONCRETE, 8 if m.detail else 4, cap=False)
    # Each white barrel vault spans one bay, with its open end above the balconies.
    steps = 6 if m.detail else 3
    e_in, e_out = crescent(RI+.5), crescent(RO-.5)
    z0, rise = eave+.9, 1.75
    for i in range(len(e_in)-1):
        def rib(a, b):
            return [(a[0]+(b[0]-a[0])*(1-cos(pi*j/steps))/2,
                     a[1]+(b[1]-a[1])*(1-cos(pi*j/steps))/2,
                     z0+rise*sin(pi*j/steps)) for j in range(steps+1)]
        near, far = rib(e_in[i], e_in[i+1]), rib(e_out[i], e_out[i+1])
        for j in range(steps):
            m.quad(far[j], far[j+1], near[j+1], near[j], TILE)
        for j in range(1, steps):
            m.tri(near[0], near[j+1], near[j], SKY)
            m.tri(far[0], far[j], far[j+1], SKY)
    # Concrete service ends close the two legs.
    for s in (-1, 1):
        x = CX+s*(RI+RO)/2
        m.box(x, LEG+.5, 0, RO-RI, 1.4, eave+1.1, CONCRETE, bottom=False)
        end = m.wall((x-6.25, LEG-.2), (x+6.25, LEG-.2))
        for f in range(n):
            for k, u in enumerate((2.4, 5.1)):
                tint = LAMP if occupied(f, k+s, 5) else DARK
                end.panel(u, base+f*floor+.7, 1.7, 1.6, tint, .05)
        m.box(x+s*2.5, LEG+1.9, eave+1.1, 5.2, 4.2, 2.1, PALE, bottom=False)
        m.box(x+s*2.5, LEG+1.9, eave+3.22, 4, 3, .03, SHADE, bottom=False)


def court(m):
    inside = crescent(RI+1.4)
    m.prism([(-52.4, -14), (4.8, -14)]+inside, 0, 10.5, BRICK, cap=COURT)
    # Two stepped stair masses rise against the inside of the crescent.
    for s in (-1, 1):
        x = CX+s*9.2
        low = [(x-3.9, 26.2), (x+3.9, 26.2), (x+3.9, 34.8), (x-3.9, 34.8)]
        high = [(x-1.6, 29.8), (x+3.3, 29.8), (x+3.3, 36.5), (x-1.6, 36.5)]
        if s < 0:
            high = [(2*x-a, b) for a, b in high][::-1]
        m.prism(low, 10.5, 15.7, CONCRETE)
        m.prism(high, 15.7, 21.4, CONCRETE)
        m.box(x-s*2.7, 32, 15.7, 2, 4, .8, GREEN, bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-42+i*6, -5, 10.5, 2.5, 2.2, .7, "6e6259", bottom=False)
            m.box(-42+i*6, -5, 11.2, 2.1, 1.8, .6, GREEN, bottom=False)
    m.prism(LIFT, 0, 20.5, CONCRETE, cap=SHADE)


def gallery(m):
    m.prism([(-48, -34), (19, -34), (19, -13.6), (-48, -13.6)], 0, 10.5, BRICK, cap=COURT)
    # Recessed foyer glass, a slung library and shaded gallery windows.
    foyer = m.wall((-46, -34), (8, -34))
    foyer.panel(27, .25, 52, 5.8, SMOKE, .08)
    m.box(-25, -40.3, 6.1, 41, 12.5, 3.4, TILE)
    library = m.wall((-45.5, -46.55), (-4.5, -46.55))
    for i in range(16):
        s = 41*(i+.5)/16
        lit = occupied(i, 2, 1)
        if m.detail or lit:
            library.panel(s, 7.75, 2, 1.25, LAMP if lit else DARK, .05)
    if not m.detail:
        library.panel(20.5, 7.75, 40, 1.25, DARK, .025)
    boat(m, -47.5, 8.9, -34, -48.8, 9.5)
    m.box(-14.5, -27, 10.5, 65, 26, 4.1, SMOKE, top=PALE, bottom=False)
    m.box(-14.5, -27, 14.6, 65.8, 26.8, .5, CONCRETE)
    m.box(-19, -28.2, 15.1, 55, 9.5, 2.1, PALE, bottom=False)
    for i in range(5):
        x = (GRID[4+i]+GRID[5+i])/2
        pod(m, x, -40.6, 7.2, 14.4, 14.7, 4.7)
        pod(m, x, -18.1, 7.4, 10.6, 14.7, 4.1)
    for i, x in enumerate(GRID[3:10]):
        for y in (-29.4, -21):
            turret(m, x, y, 15.1, 2.6, 2.6, 20.9)
    for x in GRID[3:10]:
        turret(m, x, -40.7, 0, 3.3, 7.8, 22.3)
    # The west portico: raised room, two square piers and the grand stair.
    turret(m, -56.2, -40.4, 0, 3.2, 7.8, 22.3)
    for y in (-27.7, -11.8):
        turret(m, -59.4, y, 0, 3, 3, 22.3)
    pod(m, -54.4, -19.75, 12.8, 12.4, 13, 5.8)
    n = 12 if m.detail else 4
    for i in range(n):
        x0 = -61+13*i/n
        m.box((x0-48)/2, -19.75, 0, -48-x0, 12, 6.4*(i+1)/n, BRICK, bottom=False)
    m.wall((-48, -14), (-48, -25.7)).panel(5.85, 6.45, 9, 4, SMOKE, .1)
    # Curved glass stair at the junction of gallery and theatre.
    m.box(13, -38.5, 0, 7.4, 9.5, 17.2, SMOKE, top=PALE, bottom=False)
    n = 16 if m.detail else 8
    m.column(13, -44.6, 0, 2.65, 18.3, glass("35454b"), n, cap=False)
    m.dome(13, -44.6, 18.3, 2.65, 2.2, glass("35454b"), n, 3 if m.detail else 2)
    if m.detail:
        for z in range(3, 19, 3):
            m.column(13, -44.6, z, 2.75, .28, FRAME, n)
        for x in (8, -8, -24, -40):
            m.light(x, -46, 4.4, 5, "ffc988")


def theatre(m):
    # Brick street base, porthole offices, then the canted podium edge.
    m.prism(BODY, 0, 5.1, BRICK, cap=False)
    m.prism(BODY, 5.1, 8.5, CONCRETE, cap=False)
    edge = [(19, -36.8), (80.1, -36.8), (80.1, 5.5), (52, 20.8), (36.7, 37.1), (19, 30.9)]
    m.prism(BODY, 8.5, 9.3, CONCRETE, cap=False, roof=edge)
    m.prism(edge, 9.3, 10.5, PALE, cap=PODIUM)
    for j, wall in enumerate(m.walls(BODY)[1:5]):
        count = max(2, int(wall.length/3.6))
        for i in range(count):
            lit = occupied(i, j, 4)
            if m.detail or lit:
                wall.panel(wall.length*(i+.5)/count, 6, 2.05, 1.35, LAMP if lit else DARK, .06)
    street = m.wall(BODY[2], BODY[3])
    corner = m.wall(BODY[3], BODY[4])
    corner.panel(8, .15, 11, 4.2, SMOKE, .08)
    for s in (4.4, 8, 11.6):
        corner.panel(s, .3, 1.7, 3, LAMP, .13)
    if m.detail:
        corner.box(8, 4.4, 12, .55, .55, metal("343a3d"), .25)
        for s in (2.4, 13.6):
            corner.box(s, 0, .45, .55, 4.4, metal("343a3d"), .25)
        street.panel(24, .15, 6, 3.7, metal("2f3436"), .07)
    m.light(*corner.xy(8, 1.4), 3.6, 7, "ffc988")
    # Blank concrete sign block above the Silk Street entrance.
    m.box(52.3, 14.3, 10.5, 7.8, 3.9, 5.3, CONCRETE, bottom=False)

    # Lakeside restaurant and cafe below the glazed garden room.
    m.box(37.7, -41.8, 0, 34.8, 11.6, 9.5, TILE, bottom=False)
    front = m.wall((20.3, -47.6), (55.1, -47.6))
    for f, z in enumerate((.7, 4.3, 7.5)):
        if not m.detail:
            front.panel(17.4, z, 33.4, 1.55, DARK, .025)
        for i in range(14):
            lit = occupied(i, f+3, 2)
            if m.detail or lit:
                front.panel(34.8*(i+.5)/14, z, 1.95, 1.55, LAMP if lit else DARK, .06)
    boat(m, 19.6, 56.2, -36, -48.8, 9.5)
    m.box(39.5, -36.7, 10.5, 24, 3.4, 5, SMOKE, top=PALE, bottom=False)
    for x in GRID[:3]:
        turret(m, x, -40.7, 9.5, 3.3, 7.8, 22.3)

    # Mitred conservatory panes lean onto the exposed concrete fly tower.
    eave = [(21, -34.8), (53, -34.8), (64.5, -24), (64.5, 1), (48, 18), (21, 25.5)]
    fly = [(35.6, -19.8), (46.5, -19.8), (55.2, -11.9), (55.2, -2.2), (47.2, 6.5), (36.1, 6.5)]
    m.prism(eave, 10.5, 15.2, CONSERVATORY, cap=False)
    m.sides(eave, 15.2, fly, 26.8, CONSERVATORY)
    m.prism(fly, 26.3, 31.2, CONCRETE, cap=False)
    crown = [(45+(x-45)*.86, -6.6+(y+6.6)*.86) for x, y in fly]
    m.prism(fly, 31.2, 33, PALE, roof=crown, cap=CONCRETE)
    for i in range(4):
        m.box(43.2, -14.3+i*5.1, 33, 6.5, 3.4, .28, SHADE, bottom=False)
    for i in range(6):
        k = (i+1) % 6
        a, b, c, d = eave[i], eave[k], fly[k], fly[i]
        length = ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
        count = max(2, int(length/3.1)) if m.detail else 1
        for j in range(count):
            t = j/count
            p = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
            q = (d[0]+(c[0]-d[0])*t, d[1]+(c[1]-d[1])*t)
            m.wire((*p, 15.3), (*q, 26.9), .1 if j else .17, FRAME)
            if m.detail:
                m.wire((*p, 10.6), (*p, 15.25), .1, FRAME)
        m.wire((*a, 15.3), (*b, 15.3), .19, FRAME)
        if m.detail:
            for t in (.33, .66):
                p = [a[n]+(d[n]-a[n])*t for n in (0, 1)]
                q = [b[n]+(c[n]-b[n])*t for n in (0, 1)]
                z = 15.3+11.6*t
                m.wire((*p, z), (*q, z), .08, FRAME)


def build(m):
    court(m)
    housing(m)
    gallery(m)
    theatre(m)
