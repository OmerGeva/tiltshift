"""The Bank of England. A windowless screen wall around Baker's tall ranges.

X runs along Threadneedle Street, Y towards Lothbury. Only the simplified
outer line OUTLINE follows survey data. Everything inside it is an estimate.
"""
from math import cos, sin, pi, hypot, radians
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from art import (along, ashlar, brass, circle, clay, edges, glass, metal,
                 rectangle, standing_seam, warm)

OUTLINE = [(-45.7, -30.2), (-44, -33.6), (-40.5, -35), (65, -35), (66.5, -32), (67.7, 41),
           (65.8, 44.2), (-39.6, 99.4), (-45, 99.4), (-46.5, 95.5)]
GROUND = [(-46.9, -30.6), (-44.9, -34.5), (-40.7, -36.1), (65.7, -36.1), (67.6, -32.3), (68.8, 41.3),
          (66.6, 45), (-39.3, 100.5), (-45.8, 100.5), (-47.6, 95.7)]
PLACE = dict(name="Bank of England", at=[-.0885, 51.514], angle=24.4, group="attraction",
             view=[10, 22, 14, 17.75, 56, 2], detail=76, replace=[OUTLINE],
             lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("e2d8c2")
SCREEN = ashlar("cfc4ae")
TRIM = "eee6d4"
SHADE = ashlar("a2977f")
DEEP = "686253"
TILE = clay("414749")
LEAD = "a3a9ab"
FLAT = "b5b1a5"
PANE = glass("3d4a52")
COPPER = standing_seam("86b298")
BRONZE = metal("574a37")
LOW, CORNICE, EAVES, RIDGE = 9.4, 24, 27.6, 34.6
DOME = (-36, 83)


def lothbury(s, d):
    """Metres east of the recess centre and metres in from the Lothbury wall."""
    return (13.05+.8859*s-.464*d, 71.7-.464*s-.8859*d)


def curve(a, b, c, n):
    return [tuple((1-t)**2*p+2*t*(1-t)*q+t*t*r for p, q, r in zip(a, b, c))
            for t in (i/n for i in range(n+1))]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inwards by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        u, v = (-(y-b)/p, (x-a)/p), (-(e-y)/q, (c-x)/q)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+k*(u[0]+v[0]), y+k*(u[1]+v[1])))
    return out


TALL = ([(-38, -17), (55, -17)]
        + curve((55, 27), (48.5, 30.5), lothbury(46, 13), 5)
        + [lothbury(23, 13), lothbury(23, 3), lothbury(9, 3)]
        + curve(lothbury(9, 11), lothbury(0, 21), lothbury(-9, 11), 6)
        + [lothbury(-9, 3), lothbury(-23, 3), lothbury(-23, 13)]
        + [(DOME[0]+12*cos(radians(a)), DOME[1]+12*sin(radians(a))) for a in (-27, -45, -63, -81, -99.6)])


def occupied(face, bay, row):
    return (face*7+bay*11+row*5+bay*row) % 19 < 3


def pane(wall, s, z, w, h, key, out=.07):
    wall.panel(s, z, w, h, warm("a39880") if occupied(*key) else PANE, out)


def bays(m, wall, face, rows, pitch=4.35, margin=1.6):
    n = max(1, round((wall.length-2*margin)/pitch))
    for i in range(n):
        s = margin+(wall.length-2*margin)*(i+.5)/n
        for r, (z, w, h) in enumerate(rows):
            if m.detail and h > 2:
                wall.panel(s, z-.3, w+.6, h+.65, TRIM, .035)
            pane(wall, s, z, w, h, (face, i, r))
    return n


def cap(m, shape, z, tint):
    for part in getattr(shape, "geoms", [shape]):
        part = orient(part)
        if part.area > .2:
            m.cap(list(part.exterior.coords)[:-1], z, tint,
                  [list(h.coords)[:-1] for h in part.interiors])


def colonnade(m, wall, s, width, n, z=.95, h=7.75, r=.47, out=.5, back=True):
    if back:
        wall.panel(s, z, width, h, SHADE, .05)
    for i in range(n):
        x, y = wall.xy(s-width/2+width*(i+.5)/n, out)
        m.column(x, y, z, r, h, TRIM, 8 if m.detail else 4, r*.86, cap=False, phase=wall.angle+pi/4)
        if m.detail:
            m.box(x, y, z+h-.85, r*2.5, r*2.5, .85, STONE, wall.angle, top=False)


def screen(m):
    face = inset(OUTLINE, 1)
    m.sides(face, -.4, face, 8.7, SCREEN)
    m.sides(OUTLINE, 8.7, OUTLINE, 10, STONE)
    m.cap(OUTLINE, 10, TRIM, [inset(OUTLINE, 1.7)])
    if m.detail:
        for a, b, c, d in zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1], face[1:]+face[:1], face):
            m.quad((*d, 8.7), (*c, 8.7), (*b, 8.7), (*a, 8.7), SHADE)
    front, back = inset(OUTLINE, .5), inset(OUTLINE, 1.1)
    m.sides(front, 10, front, 11.4, STONE)
    m.sides(back[::-1], LOW, back[::-1], 11.4, SCREEN)
    m.cap(front, 11.4, TRIM, [back])
    walls, rails = m.walls(face), m.walls(front)
    south, east, north, west = walls[2], walls[4], walls[6], walls[9]
    if m.detail:
        plinth = inset(OUTLINE, .75)
        m.sides(plinth, -.4, plinth, .85, SHADE)
        for a, b, c, d in zip(plinth, plinth[1:]+plinth[:1], face[1:]+face[:1], face):
            m.quad((*a, .85), (*b, .85), (*c, .85), (*d, .85), SCREEN)
        for wall in rails:
            n = round(wall.length/4.4)
            for i in range(n):
                wall.panel(wall.length*(i+.5)/n, 10.35, 3.1, .72, DEEP, .03)
        for wall, gaps in ((south, ((.5, 28), (.2, 20), (.8, 20))), (east, ((.5, 32),)),
                           (north, ((.33, 13), (.67, 13))), (west, ((.5, 12),))):
            n = round(wall.length/5.4)
            for i in range(n+1):
                s = 1+(wall.length-2)*i/n
                if all(abs(s-wall.length*k) > g/2 for k, g in gaps):
                    wall.box(s, .85, .95, .3, 7.85, TRIM, .15)
    # Threadneedle Street. Three bronze doors behind the middle columns.
    q = south.length
    colonnade(m, south, q/2, 26, 8)
    colonnade(m, south, q*.2, 18, 6)
    colonnade(m, south, q*.8, 18, 6)
    for t in (-6.5, 0, 6.5):
        south.panel(q/2+t, .9, 2.7, 5.1, BRONZE, .1)
    for k in (.335, .665):
        south.panel(q*k, .95, 3.2, 5.6, SHADE, .06)
    colonnade(m, east, east.length/2, 30, 8)
    for k in (.33, .67):
        colonnade(m, north, north.length*k, 11, 4)
    north.panel(north.length/2, .1, 4.4, 5.8, BRONZE, .08)
    colonnade(m, west, west.length/2, 9, 2)
    west.panel(west.length/2, .5, 3.1, 5.7, BRONZE, .1)
    for wall, s in ((north, north.length-11), (west, 11)):
        wall.arch(s, .05, 4.3, 6.1, DEEP, .08, 8 if m.detail else 4)
    # The open columned corner at Princes Street and Lothbury.
    for wall in walls[7:9]:
        colonnade(m, wall, wall.length/2, wall.length, 2, r=.42)
    colonnade(m, walls[0], walls[0].length/2, walls[0].length, 1)
    colonnade(m, walls[1], walls[1].length/2, walls[1].length, 1)
    m.light(*south.xy(q/2, 1.4), 5, 11, "ffd39a")
    for wall in (east, west):
        m.light(*wall.xy(wall.length/2, 1.4), 4.6, 9, "ffd39a")
    m.light(*north.xy(north.length-4, 1.5), 4.8, 9, "ffd39a")


def lower_roofs(m):
    court = Polygon([lothbury(*p) for p in ((9, 1.1), (-9, 1.1), (-9, 18), (9, 18))])
    tall = Polygon(TALL)
    cap(m, Polygon(inset(OUTLINE, 1.1)).difference(tall).difference(court), LOW, FLAT)
    cap(m, court.difference(tall), .6, "9b978d")
    for s, a, b in ((9, 3, 1.1), (-9, 1.1, 3)):
        p, q = lothbury(s, a), lothbury(s, b)
        m.quad((*p, 0), (*q, 0), (*q, LOW), (*p, LOW), SCREEN)
    p, q = lothbury(9, 1.1), lothbury(-9, 1.1)
    m.quad((*q, 0), (*p, 0), (*p, LOW), (*q, LOW), SCREEN)
    # Domed halls east of the portico and the long vault to its west.
    n = 8
    for x, y, r in ((33, -25.4, 4.6), (44, -25.4, 4.6), (55.5, -25.4, 4.2), (60.4, -8, 3.6), (60.4, 14, 3.6)):
        m.column(x, y, LOW, r, 2, PANE, n, cap=False, phase=pi/8)
        m.column(x, y, LOW+2, r+.25, .5, FLAT, n, phase=pi/8)
        m.dome(x, y, LOW+2.5, r*.66, 1.5, "ebe7dc", 12 if m.detail else 8, 3 if m.detail else 2)
    k = 8 if m.detail else 5
    arc = [(-25.5+4.8*cos(pi*i/k), LOW+3.5*sin(pi*i/k)) for i in range(k+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad((-28, a, z), (-7, a, z), (-7, b, t), (-28, b, t), "e3ddce")
    for x, order in ((-28, 1), (-7, -1)):
        for (a, z), (b, t) in list(zip(arc, arc[1:])):
            tri = [(x, -25.5, LOW), (x, a, z), (x, b, t)]
            m.tri(*(tri[::-1] if order > 0 else tri), STONE)
    m.column(-17.5, -25.5, LOW+3.3, 1.5, .9, PANE, 8, .5)


def ranges(m):
    walls = m.walls(TALL)
    attic, eave, ridge = inset(TALL, 1.5), inset(TALL, 1.05), inset(TALL, 5.4)
    for i, w in enumerate(walls):
        base = 0 if 10 <= i <= 17 else LOW-.1
        m.quad((*w.a, base), (*w.b, base), (*w.b, CORNICE), (*w.a, CORNICE), STONE)
    lip = inset(TALL, -.6)
    m.sides(lip, CORNICE, lip, CORNICE+.6, TRIM)
    m.sides(TALL, CORNICE+.6, TALL, CORNICE+1.7, STONE)
    m.cap(lip, CORNICE+.6, TRIM, [TALL])
    m.cap(TALL, CORNICE+1.7, TRIM, [attic])
    m.sides(attic, CORNICE+1.7, attic, EAVES, STONE)
    m.sides(eave, EAVES, ridge, RIDGE, TILE)
    if m.detail:
        for a, b, c, d in zip(TALL, TALL[1:]+TALL[:1], lip[1:]+lip[:1], lip):
            m.quad((*a, CORNICE), (*b, CORNICE), (*c, CORNICE), (*d, CORNICE), SHADE)
    slope = (RIDGE-EAVES)/4.35
    for i, w in enumerate(walls):
        if w.length < 7:
            if i == 4 or w.length > 3.05:
                for r, (z, h) in enumerate(((14.7, 3.1), (19.7, 2.1))):
                    pane(w, w.length/2, z, 1.5, h, (i, 0, r))
            continue
        portico = i in (9, 18)
        rows = [(11, 1.5, 2), (14.7, 1.7, 3.3), (19.7, 1.6, 2.2)]
        if portico:
            w.panel(w.length/2, 13.8, w.length-2, 9.6, SHADE, .05)
            bays(m, w, i, [(14.7, 1.7, 3.3), (19.7, 1.6, 2.2)], 3.6, 1.8)
            colonnade(m, w, w.length/2, w.length-1.4, 6, 13.8, 10.2, .5, .62, False)
            w.box(w.length/2, 13, w.length, 1.5, .8, TRIM, .75)
            m.light(*w.xy(w.length/2, 1.6), 16, 9, "ffd9a6")
        else:
            bays(m, w, i, rows)
        n = max(1, round((w.length-7)/4.35))
        for j in range(n):
            s = 3.5+(w.length-7)*(j+.5)/n
            if m.detail:
                pane(w, s, CORNICE+1.85, 1.5, 1.3, (i, j, 4), -1.44)
                w.box(s, EAVES+.45, 2.05, 2.2, 2, TRIM, -2.45)
            pane(w, s, EAVES+.7, 1.5, 1.5, (i, j, 5), -1.3 if m.detail else -1.25)
        if i in (1, 25):
            s = w.length/2 if i == 1 else 66
            w.box(s, CORNICE+.6, 4.6, 1.8, 4.1, STONE, -.4)
            w.panel(s, CORNICE+1, 1.9, 2.8, DEEP, .55)
            p = [w.pt(s-2.7, CORNICE+4.7, .7), w.pt(s+2.7, CORNICE+4.7, .7), w.pt(s, CORNICE+6, .7)]
            m.tri(*p, TRIM)
            q = [w.pt(s-2.7, CORNICE+4.7, -2.2), w.pt(s+2.7, CORNICE+4.7, -2.2), w.pt(s, CORNICE+6, -2.8)]
            m.quad(p[1], q[1], q[2], p[2], LEAD)
            m.quad(p[0], p[2], q[2], q[0], LEAD)
    roof(m, ridge)


def roof(m, ridge):
    """Flat lead walks between the mansards, the courts and the round well."""
    court = rectangle(9, 9, 56, 20)
    upper = rectangle(9, 9, 66, 30)
    slot, valley = rectangle(8, 31.5, 60, 7), rectangle(8, 31.5, 53, .8)
    plant = [(-2, 38), (28, 38), (-2, 51)]
    floor = [(-1, 40.5), (21, 40.5), (-1, 50)]
    n = 24 if m.detail else 14
    drum = circle(-19, 56, 9, n)
    m.cap(ridge, RIDGE, LEAD, [upper, slot, plant, drum])
    m.sides(upper[::-1], RIDGE, inset(upper, 4.2)[::-1], 27, TILE)
    m.sides(court[::-1], 0, court[::-1], 25.8, STONE)
    rim = inset(upper, 4.2)
    m.sides(rim[::-1], 25.8, rim[::-1], 27, TRIM)
    m.cap(rim, 25.8, TRIM, [court])
    m.cap(court, .1, "8b8f7c")
    m.sides(slot[::-1], RIDGE, valley[::-1], 29, TILE)
    m.cap(valley, 29, LEAD)
    m.sides(plant[::-1], RIDGE, floor[::-1], 30.8, TILE)
    m.cap(floor, 30.8, "93928b")
    for i, w in enumerate(m.walls(court[::-1])):
        # Reversed rings face into the court.
        bays(m, w, 30+i, [(1, 2.5, 4.6), (7.6, 2.3, 3.7), (13.4, 1.5, 2.2), (17.2, 1.5, 2.8), (21.7, 1.5, 1.9)]
             if m.detail else [(1, 2.5, 4.6), (7.6, 2.3, 3.7), (17.2, 1.5, 2.8), (21.7, 1.5, 1.9)], 5)
        if m.detail:
            w.box(w.length/2, 12.2, w.length, .5, .5, TRIM, .25)
            k = round(w.length/5)
            for j in range(k):
                s = w.length*(j+.5)/k
                w.box(s, 27.4, 1.9, 2, 1.9, TRIM, -1.9)
                pane(w, s, 27.6, 1.4, 1.45, (40+i, j, 1), -.85)
    # Three window bands around the circular light well.
    m.sides(drum[::-1], 17, drum[::-1], RIDGE, "d5cfc0")
    m.cap(drum, 17, "77766f")
    for i, w in enumerate(m.walls(drum[::-1])):
        for r, z in enumerate((22, 26.2, 30.4)):
            pane(w, w.length/2, z, w.length*.82, 2.4, (50, i, r), .06)
    ring = circle(-19, 56, 9.9, n)
    m.sides(ring, RIDGE, ring, RIDGE+.55, "cfcabc")
    m.cap(ring, RIDGE+.55, "cfcabc", [drum])
    m.sides(drum[::-1], RIDGE, drum[::-1], RIDGE+.55, "cfcabc")
    # Rooftop plant, kept in both versions.
    grey = metal("bdc0bd")
    for x, y, w, d, h in ((4, 43.4, 5, 3.6, 3), (11, 42.6, 5, 2.6, 2.6), (2.6, 47, 3.6, 2.6, 4.4)):
        m.box(x, y, 30.8, w, d, h, grey, bottom=False)
    m.column(16.6, 41.8, 30.8, 1.15, 5.2, "e5e4dd", 10 if m.detail else 6)
    for x, y in ((-20, 35.8), (36, 36.2), (-20, 26), (32, 26)):
        m.box(x, y, RIDGE, 1.6, 2.4, 1.6, "a5745b", bottom=False)
    if not m.detail:
        return
    sky = glass("4d5a60")
    runs = [((-28, -8.8), (46, -8.8), 15), ((45.7, -3), (45.7, 24), 6), ((-28.4, -3), (-28.4, 38), 8),
            ((-20, 26), (36, 26), 9), (lothbury(41, 20.6), lothbury(27, 20.6), 3)]
    for a, b, count in runs:
        turn = pi/2 if a[0] == b[0] else 0
        for i in range(count):
            x, y = along(a, b, (i+.5)/count)
            m.box(x, y, RIDGE, 3, 1.7, .6, sky, turn, bottom=False)


def portico(m):
    x, front = 11, -30
    m.box(x, -23.5, LOW, 27, 13, CORNICE-LOW, STONE, top=False, bottom=False)
    m.box(x, -23.5, CORNICE, 28, 14, .6, TRIM)
    m.box(x, -23.5, CORNICE+.6, 27, 13, 1.7, STONE, bottom=False, top=FLAT)
    m.box(x, -23, CORNICE+2.3, 12, 7, 1.3, standing_seam("6f7a75"), bottom=False)
    m.box(x, -31.4, LOW, 23, 2.8, 4.9, STONE, top=TRIM, bottom=False)
    wall = m.wall((x-11.5, front), (x+11.5, front))
    wall.panel(11.5, 14.3, 21.6, 8, SHADE, .05)
    for i in range(7):
        for r, (z, h) in enumerate(((14.8, 3.6), (19.9, 1.9))):
            pane(wall, 11.5+(i-3)*2.95, z, 1.4, h, (60, i, r), .1)
    colonnade(m, wall, 11.5, 22, 8, 14.3, 7.9, .53, 1.95, False)
    m.box(x, -31.4, 22.2, 23.6, 3.2, 1.6, TRIM)
    base = m.wall((x-11.5, -32.8), (x+11.5, -32.8))
    for i in range(5):
        s = 11.5+(i-2)*4.4
        base.arch(s, 10.2, 1.7, 3.5, warm("b3a486") if i in (1, 2) else PANE, .06, 6 if m.detail else 3)
    a, b, c = (x-12.3, 23.8), (x+12.3, 23.8), (x, 28)
    y, z = -33.2, -29.5
    for p, q in ((b, c), (c, a)):
        m.quad((p[0], y, p[1]), (p[0], z, p[1]), (q[0], z, q[1]), (q[0], y, q[1]), LEAD)
    m.tri((a[0], y, a[1]), (b[0], y, b[1]), (c[0], y, c[1]), STONE)
    m.tri((b[0], z, b[1]), (a[0], z, a[1]), (c[0], z, c[1]), STONE)
    if m.detail:
        # Plain raking frame. The sculpted tympanum is left blank.
        for p, q in ((b, c), (c, a)):
            m.beam((p[0], y, p[1]), (q[0], y, q[1]), .27, TRIM, 4)
    for wall, k in zip(m.walls(rectangle(x, -23.5, 27, 13)), range(4)):
        if k in (1, 3):
            pane(wall, 6.5, 15, 2, 4.2, (62, k, 1))
            pane(wall, 6.5, 20.6, 1.4, 1.7, (62, k, 2))
    m.column(x, -25, 27.6, .2, 13.4, "f3f1e9", 6, .09)
    m.light(x, -34, 17, 13, "ffd9a6")


def princes_street(m):
    """The square bay and round colonnaded porch above the west wall."""
    m.box(-38.8, 30, LOW, 2, 17, CORNICE-LOW, STONE, top=False, bottom=False)
    m.box(-38.9, 30, CORNICE, 2.8, 18, .6, TRIM)
    m.box(-38.8, 30, CORNICE+.6, 2, 17, 1.1, STONE, bottom=False)
    n = 16 if m.detail else 10
    x, y = -39.6, 30
    m.column(x, y, LOW, 3.9, 4.4, STONE, n, cap=TRIM)
    m.column(x, y, 13.8, 2.6, 8.4, SHADE, n, cap=False)
    for a in range(5):
        t = pi/2+pi*(a+.5)/5
        m.column(x+3.4*cos(t), y+3.4*sin(t), 13.8, .42, 8.4, TRIM, 8 if m.detail else 4, .36, cap=False)
    under = circle(x, y, 4.1, n)
    m.cap(under[::-1], 22.2, SHADE)
    m.column(x, y, 22.2, 4.1, 2.4, TRIM, n)
    m.column(x, y, 24.6, 3.8, 1.1, STONE, n)


def tivoli(m):
    """Copper saucer, columned stone lantern and a plain gilt finial."""
    x, y = DOME
    n = 24 if m.detail else 12
    m.column(x, y, LOW, 8.9, 1.7, STONE, n, cap=TRIM)
    m.lathe(x, y, [(8.2, 11.1), (7.6, 13), (6.2, 15), (4.3, 16.4)], COPPER, n)
    for i in range(8):
        a = pi*(i+.5)/4
        c, s = cos(a), sin(a)
        wall = m.wall((x+8.15*c+1.7*s, y+8.15*s-1.7*c), (x+8.15*c-1.7*s, y+8.15*s+1.7*c))
        wall.arch(1.7, 11.15, 3, 2.1, PANE, .1, 6 if m.detail else 3)
    m.column(x, y, 16.3, 4.4, 1, STONE, n)
    m.column(x, y, 17.3, 2.95, 5.2, STONE, 8, cap=False, phase=pi/8)
    for i, w in enumerate(m.walls(circle(x, y, 2.95, 8, pi/8))):
        w.panel(w.length/2, 17.9, 1.4, 3.7, warm("b3a486") if i in (2, 5) else PANE, .06)
    for i in range(8):
        a = pi*(i+.5)/4
        m.column(x+3.65*cos(a), y+3.65*sin(a), 17.3, .3, 5.2, TRIM, 6 if m.detail else 4, cap=False)
    m.cap(circle(x, y, 4.15, 16)[::-1], 22.5, SHADE)
    m.column(x, y, 22.5, 4.15, .9, TRIM, 16)
    m.column(x, y, 23.4, 3.3, 1.2, STONE, 16, cap=False)
    m.dome(x, y, 24.6, 3.3, 3.3, "a19d92", 16 if m.detail else 10, 5 if m.detail else 3)
    m.lathe(x, y, [(.55, 27.7), (.25, 28.6), (.5, 29.3), (.16, 30.2), (0, 31.4)], brass("d9a93c"), 6)
    m.light(x, y, 19, 9, "ffd9a6")


def build(m):
    screen(m)
    lower_roofs(m)
    ranges(m)
    portico(m)
    princes_street(m)
    tivoli(m)
