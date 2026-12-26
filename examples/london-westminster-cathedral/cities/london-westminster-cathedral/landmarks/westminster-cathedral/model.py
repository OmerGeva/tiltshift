"""Westminster Cathedral. Bentley's banded brick, four copper domes and campanile.

Local frame: the west front faces -Y, the campanile and Ambrosden Avenue are on -X.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brass, brick, ceramic, circle, edges, glass, metal,
                 pavers, rectangle, shingle, standing_seam, warm)

FOOT = [(-24.3, -51.6), (-11.6, -53.4), (11.6, -53.4), (26, -51.6), (26, -39.4),
        (24.3, -39.4), (24.3, 53.3), (6.1, 53.3), (-6.4, 49.4), (-12.2, 42.8), (-17.2, 37.6), (-24.3, 35.6)]
APRON = [(-24.6, -54.9), (26.4, -54.9), (26.4, -39.1), (24.6, -39.1), (24.6, 53.6),
         (5.9, 53.6), (-6.6, 49.8), (-12.5, 43), (-17.5, 37.9), (-24.6, 35.9)]

PLACE = dict(name="Westminster Cathedral", at=[-0.1394582, 51.4958337], angle=212.074,
             group="attraction", view=[0, -6, 27, 17.55, 57, 122], detail=74,
             replace=[FOOT],
             lot=dict(ground=APRON, surface="plaza"))

BRICK = brick("ad5a40")
STONE = ashlar("e6dcca")
# From far away the courses blend, so the overview uses broader, softer ones.
FAR_BRICK = brick("b26a52")
FAR_BAND = ashlar("cfab98")
PALE = ashlar("d9d0c0")
SHADE = ashlar("b7a894")
GRANITE = ashlar("a6a29a")
DARK = glass("39434d")
VOID = metal("3a302d")
COPPER = standing_seam("82ae98")
PATINA = standing_seam("699582")
LEAD = standing_seam("7d888d")
SLATE = shingle("626763")
ROOF = "a5a7a6"
MOSAIC = ceramic("8d9da6")
AMBER = warm("a98658")
GOLD = brass("b89b5a")
PIVOT = pi/8


def oct(x, y, r, n=8):
    return circle(x, y, r, n, PIVOT)


def banded(m, ring, z, top, pitch=1.5, cap=None, share=.3, skip=()):
    """Alternating courses. One face owns each strip, so nothing overlaps."""
    count = max(1, round((top-z)/(pitch if m.detail else pitch*6.3)))
    step = (top-z)/count
    faces = [e for i, e in enumerate(edges(ring)) if i not in skip]
    red, pale = (BRICK, STONE) if m.detail else (FAR_BRICK, FAR_BAND)
    for i in range(count):
        a, b, c = z+i*step, z+(i+1-share)*step, z+(i+1)*step
        for p, q in faces:
            m.quad((*p, a), (*q, a), (*q, b), (*p, b), red)
            m.quad((*p, b), (*q, b), (*q, c), (*p, c), pale)
    if cap:
        m.cap(ring, top, cap)


def fan(m, f, s, z, r0, r1, out, tint, n, out1=None):
    """Half ring on a wall. A different inner depth makes a splayed arch."""
    inner = out if out1 is None else out1
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        t = tint[i % len(tint)] if isinstance(tint, list) else tint
        m.quad(f.pt(s+r0*cos(a), z+r0*sin(a), inner), f.pt(s+r1*cos(a), z+r1*sin(a), out),
               f.pt(s+r1*cos(b), z+r1*sin(b), out), f.pt(s+r0*cos(b), z+r0*sin(b), inner), t)


def half(m, f, s, z, r, out, tint, n):
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(f.pt(s, z, out), f.pt(s+r*cos(a), z+r*sin(a), out),
              f.pt(s+r*cos(b), z+r*sin(b), out), tint)


def lunette(m, f, s, z, r, out=.1, lit=()):
    """Bentley's big three-light half-round window with pierced tracery."""
    n = 12 if m.detail else 6
    half(m, f, s, z, r, out, DARK, n)
    fan(m, f, s, z, r, r*1.16, out+.05, [STONE, BRICK] if m.detail else STONE, n)
    for k in lit:
        f.panel(s+k*r*.62, z+.3, r*.46, r*.52, AMBER, out+.07)
    if m.detail:
        for k in (-.33, .33):
            f.panel(s+k*r, z, .34, r*.93, STONE, out+.14)
        f.panel(s, z+r*.4, r*1.75, .15, STONE, out+.12)


def arched(m, f, s, z, w, h, tint=DARK, out=.1, trim=True, far=True):
    if m.detail:
        if trim:
            f.arch(s, z-.12, w+.62, h+.42, STONE, out-.05, 8)
        f.arch(s, z, w, h, tint, out, 6)
    elif far or tint is AMBER:
        f.panel(s, z, w, h*.93, tint, out)


def cupola(m, x, y, z, r, h, tint, n=8, cross=1.3):
    m.dome(x, y, z, r, h, tint, n if not m.detail else n+4, 5 if m.detail else 3)
    m.column(x, y, z+h-.1, .11, cross+.1, GOLD, 4)


def saucer(m, y, r, z, h):
    """Shallow copper dome. Seams run from the finial to a pale lead kerb."""
    n = 32 if m.detail else 12
    m.column(0, y, z, r+.55, .55, ROOF, n, r+.2, cap=False)
    m.column(0, y, z+.55, r+.2, .01, ROOF, n)
    k = 6 if m.detail else 4
    m.lathe(0, y, [(r*cos(pi*i/2/k), z+.56+(h-.56)*sin(pi*i/2/k)) for i in range(k+1)], COPPER, n)
    m.column(0, y, z+h-.12, .85, .62, PATINA, 8, .45)


def campanile(m):
    x, y, s = -17.6, -39.3, 9.15
    h = s/2
    # Broad corner piers with a recessed middle on every side.
    ring = []
    for a in range(4):
        c, d = round(cos(a*pi/2)), round(sin(a*pi/2))
        for u, v in ((-h, -h), (-h+2.1, -h), (-h+2.1, -h+.34), (h-2.1, -h+.34), (h-2.1, -h)):
            ring.append((x+u*c-v*d, y+u*d+v*c))
    plain = rectangle(x, y, s, s)
    banded(m, ring if m.detail else plain, 13, 66.6, 1.78)
    m.box(x, y, 0, s, s, 2.6, GRANITE, top=False, bottom=False)
    banded(m, plain, 2.6, 13, 1.78)
    banded(m, rectangle(x, y, s+.35, s+.35), 66.6, 70.6, 1.33, SHADE, .42)
    for j, f in enumerate(m.walls(plain)):
        c = f.length/2
        inset = -.24 if m.detail else .08
        for i, z in enumerate((25, 34, 43, 52)):
            f.panel(c, z, .95, 2.6, AMBER if (j+i) % 5 == 1 else DARK, inset)
            if m.detail:
                f.panel(c, z+2.62, 1.3, .32, STONE, inset+.04)
                f.panel(c, z-3, 1.9, 1.1, VOID, inset)
        # Viewing gallery at the published 210 ft.
        if m.detail:
            f.arch(c, 60.7, 4, 5.4, STONE, -.2, 10)
        for k in (-.85, .85):
            arched(m, f, c+k, 61.2, 1.45, 3.4, VOID, .0 if m.detail else .1, False)
        if m.detail:
            f.box(c, 60.6, 4, .7, 1, STONE, .1)
            for k in range(9):
                f.panel(c-3.6+k*.9, 67.1, .42, 1.5, VOID, .26)
    # Octagon steps back behind corner pinnacles, then the stone lantern.
    for a in range(4):
        px, py = x+(h-.75)*(1 if a in (0, 3) else -1), y+(h-.75)*(1 if a < 2 else -1)
        m.column(px, py, 70.6, .85, 2.6, BRICK, 8 if m.detail else 4, cap=False, phase=PIVOT)
        m.column(px, py, 73.2, .95, 1.5, STONE, 8 if m.detail else 4, .12, phase=PIVOT)
    body = oct(x, y, 3.85)
    banded(m, body, 70.6, 74.6, 1.33, SHADE, .35)
    banded(m, oct(x, y, 3.2), 74.6, 77.2, 1.3, SHADE, .35)
    for f in m.walls(body):
        arched(m, f, f.length/2, 71.3, 1.5, 2.5, VOID, .08, far=False)
    if m.detail:
        for px, py in oct(x, y, 3.65):
            m.box(px, py, 74.6, .6, .6, 1.5, BRICK, top=False, bottom=False)
            m.column(px, py, 76.1, .42, .9, STONE, 4, 0)
        for f in m.walls(oct(x, y, 3.2)):
            arched(m, f, f.length/2, 75, 1.1, 1.8, VOID, .08, False)
        m.edge(rectangle(x, y, s-.3, s-.3), 71.7, .07, VOID, 4)
    m.column(x, y, 77.2, 2.72, 3.1, STONE, 16 if m.detail else 8)
    m.column(x, y, 80.3, 2.95, .75, VOID, 16 if m.detail else 8)
    m.dome(x, y, 81.05, 2.75, 2.95, LEAD, 16 if m.detail else 8, 5 if m.detail else 3)
    m.box(x, y, 83.9, .24, .24, 2.66, PATINA)
    m.box(x, y, 85.35, 1.25, .2, .24, PATINA)
    m.box(x, y, 84.8, .85, .2, .2, PATINA)


def portal(m):
    n = 20 if m.detail else 8
    f = m.wall((-11.4, -53.3), (11.4, -53.3))
    c, z, r = 11.4, 9.2, 7.3
    # Stone screen with a true half-round opening.
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.quad(f.pt(c+r*cos(a), z+r*sin(a)), f.pt(c+r*cos(a), 17.2),
               f.pt(c+r*cos(b), 17.2), f.pt(c+r*cos(b), z+r*sin(b)), STONE)
    for s in (2.05, 20.75):
        f.panel(s, z, 4.1, 8, STONE, .035)
    # Splayed orders step back to the plain tympanum. Its mosaic is not copied.
    radii = [7.3, 6.75, 6.15, 5.65, 5.05]
    for i, (a, b) in enumerate(zip(radii, radii[1:])):
        fan(m, f, c, z, b, a, .1-i*.62, [BRICK, STONE] if i % 2 == 0 else STONE, n, -.52-i*.62)
    half(m, f, c, z, 5.05, -2.4, MOSAIC, n)
    fan(m, f, c, z, 7.3, 7.75, .16, SHADE, n)
    # Entrance wall, three doors, and the column groups beside them.
    back = m.wall((-11.4, -50.9), (11.4, -50.9))
    back.panel(c, 0, 22.8, 9.2, PALE, 0)
    m.quad((-7.3, -53.2, 9.2), (7.3, -53.2, 9.2), (7.3, -50.9, 9.2), (-7.3, -50.9, 9.2), PALE)
    back.box(c, 8.5, 14.6, .7, .7, STONE, .35)
    for s, w, h in ((c, 3.1, 6.2), (c-5, 1.9, 4), (c+5, 1.9, 4)):
        back.panel(s, .45, w+.9, h+.55, STONE, .12)
        back.panel(s, .45, w, h, VOID, .2)
        if s != c:
            back.panel(s, 5.35, 2, 1.5, AMBER, .14)
    if m.detail:
        fan(m, back, c, 7, 1.7, 2.1, .3, STONE, 8)
        for i in range(3):
            m.box(0, -53.4-.0+i*.42, i*.15, 14.2-i*.5, 2.9-i*.84, .15, GRANITE, bottom=False)
    for side in (-1, 1):
        x = side*9.45
        m.box(x, -52.1, 0, 3.9, 2.5, 2.7, GRANITE, top=PALE, bottom=False)
        m.box(x, -52.1, 7.75, 4.3, 2.8, 1.45, STONE)
        for k in range(4 if m.detail else 2):
            px = x-1.5+k*(1 if m.detail else 3)
            m.column(px, -52.85, 2.7, .28, 5.05, PALE, 8 if m.detail else 4, cap=False)
            if m.detail:
                m.box(px, -52.85, 7.3, .8, .8, .45, STONE)
        # Upper loggias
        s = c+x
        f.panel(s, 9.2, 4.1, 1.35, PALE, .2)
        for k in (-.95, .95):
            arched(m, f, s+k, 10.9, 1.5, 4.7, AMBER if (k > 0) == (side > 0) else VOID, .12, False)
        if m.detail:
            for k in (-1.85, 0, 1.85):
                px, py = f.xy(s+k, .35)
                m.column(px, py, 10.6, .2, 4, PALE, 6, cap=False)
                f.box(s+k, 14.5, .6, .6, .4, STONE, .3)
    m.box(0, -51.3, 16.9, 23.4, 4.6, .5, SHADE, top=False)
    m.box(0, -51.3, 17.4, 23, 4.2, 1.1, STONE, top=ROOF, bottom=False)
    front = m.wall((-11.5, -53.4), (11.5, -53.4))
    if m.detail:
        for s in (1.4, 3.7, 6, 17, 19.3, 21.6):
            front.panel(s, 17.6, 1.7, .65, VOID, .05)
    front.panel(11.5, 17.52, 8.4, .82, PALE, .09)  # blank dedication panel


def front(m):
    portal(m)
    # Second stage, three round windows between striped buttresses.
    ring = [(-10.4, -49.2), (10.4, -49.2), (10.4, -43.8), (-10.4, -43.8)]
    banded(m, ring, 18.5, 23, 1.5, ROOF, skip=(2,))
    f = m.wall(*ring[:2])
    for i, s in enumerate((4.7, 10.4, 16.1)):
        half(m, f, s, 19.1, 1.25, .1, AMBER if i == 1 else DARK, 8 if m.detail else 4)
        if m.detail:
            fan(m, f, s, 19.1, 1.25, 2.3, .1, [STONE, BRICK], 10)
    for s in (1.4, 7.5, 13.3, 19.4):
        f.box(s, 18.5, 1.1, .9, 4.6, BRICK, .4, STONE)
        if m.detail:
            f.box(s, 21, 1.25, 1.05, .4, STONE, .42)
            f.box(s, 23.1, 1.3, 1.1, .5, STONE, .4)
    # Nave gable: broad arched window and a small pediment.
    g = m.wall((-9.6, -43.8), (9.6, -43.8))
    fan(m, g, 9.6, 22.9, 5.3, 6.3, .16, [STONE, BRICK] if m.detail else STONE, 14 if m.detail else 7)
    half(m, g, 9.6, 22.9, 5.3, .1, DARK, 14 if m.detail else 7)
    m.prism([(-4.4, -45), (4.4, -45), (4.4, -43.7), (-4.4, -43.7)], 23, 24.4, BRICK, cap=False)
    m.quad((-4.8, -45.1, 24.4), (4.8, -45.1, 24.4), (0, -45.1, 26.4), (0, -45.1, 26.4), STONE)
    m.quad((-4.8, -45.1, 24.4), (0, -45.1, 26.4), (0, -43.7, 26.4), (-4.8, -43.7, 24.4), ROOF)
    m.quad((0, -45.1, 26.4), (4.8, -45.1, 24.4), (4.8, -43.7, 24.4), (0, -43.7, 26.4), ROOF)
    if m.detail:
        for k in range(13):
            s = 2.4+k*1.2
            if abs(s-9.6) < 7:
                g.panel(s, 29.3 if abs(s-9.6) < 4 else 28.2, .45, 1, STONE, .2)
        for s in (3.2, 16):
            m.quad(g.pt(s, 26.9, .22), g.pt(s+.8, 28, .22), g.pt(s, 29.1, .22), g.pt(s-.8, 28, .22), STONE)
    for x in (-9.9, 9.9):
        turret(m, x, -43.9, 2.5, 18.5, 34.6)
    # Pair of big stair turrets with lead domes.
    for x in (-14.3, 14.3):
        ring = oct(x, -49.6, 3.75)
        m.prism(ring, 0, 3, GRANITE, cap=False)
        banded(m, ring, 3, 17.2, 1.5, SHADE)
        upper = oct(x, -49.6, 3.35)
        banded(m, upper, 17.2, 21.4, 1.4, SHADE)
        for i, w in enumerate(m.walls(ring)):
            mid = w.length/2
            if w.sn < .4 and w.cs > -.1 or abs(w.sn) > .9:
                for z in (4.2, 9.1):
                    lit = (i*3+int(z)+int(x)) % 7 == 1
                    if m.detail or lit:
                        w.panel(mid, z, 1.05, 2.1, AMBER if lit else DARK, .08)
        for w in m.walls(upper):
            arched(m, w, w.length/2, 17.9, 1.3, 2.3, VOID, .08)
        if m.detail:
            m.prism(oct(x, -49.6, 3.95), 17, 17.4, STONE, bottom=True)
        m.column(x, -49.6, 21.4, 3.5, .4, STONE, 8, phase=PIVOT)
        cupola(m, x, -49.6, 21.8, 3.15, 3.1, LEAD, 8, 1.6)
    wing(m, -24.3, -16.8, True)
    wing(m, 16.8, 26, False)
    # Flags are plain cloth without emblems.
    for x, tint in ((-10.6, "e2c65c"), (10.6, "a84b51")):
        m.beam((x, -52.7, 18.4), (x, -52.7, 31), .13 if m.detail else .17, PALE, 4)
        for a, b in (((x, -52.7), (x+.1, -51.2)), ((x+.1, -51.2), (x-.1, -49.8))):
            m.quad((*a, 28.9), (*b, 28.7), (*b, 30.6), (*a, 30.8), tint)
            m.quad((*b, 28.7), (*a, 28.9), (*a, 30.8), (*b, 30.6), tint)


def wing(m, x0, x1, porch):
    ring = [(x0, -51.5), (x1, -51.5), (x1, -39.4), (x0, -39.4)]
    if porch:
        ring = [(x0, -51.5), (x1, -51.5), (x1, -43.8), (x0, -43.8)]
    m.prism(ring, 0, 2.8, GRANITE, cap=False)
    banded(m, ring, 2.8, 15.4, 1.5)
    m.prism(ring, 15.4, 16, STONE, cap=ROOF)
    f = m.wall(*ring[:2])
    c = f.length/2-(.9 if porch else -.9)
    if porch:
        for k in (-1.65, 1.65):
            arched(m, f, c+k, 3, 2.3, 4.2, DARK)
            arched(m, f, c+k, 10.3, 2.1, 3.7, AMBER if k > 0 else DARK)
        half(m, f, c, 8, 2.2, .1, DARK, 8 if m.detail else 4)
    else:
        arched(m, f, c, 3.2, 2.3, 3.6, DARK)
        lunette(m, f, c, 8, 2.6, lit=(0,))
        for k in range(4):
            arched(m, f, c-2.4+k*1.6, 12.2, 1.15, 2.4, AMBER if k == 2 else VOID, .1, k % 2 == 0)
    side = m.wall(ring[3], ring[0]) if porch else m.wall(ring[1], ring[2])
    for k in range(2):
        arched(m, side, side.length*(k+.5)/2, 8.6, 1.7, 4, DARK)


def turret(m, x, y, r, z, top):
    """Slim octagon stair turret with a stone cap."""
    ring = oct(x, y, r) if m.detail else circle(x, y, r, 6)
    banded(m, ring, z, top-3.4, 1.5, SHADE)
    m.column(x, y, top-3.4, r*.74, 1.7, STONE, 8, phase=PIVOT)
    m.dome(x, y, top-1.7, r*.8, 1.7, PALE, 8, 4 if m.detail else 2)
    if m.detail:
        for f in m.walls(ring):
            f.panel(f.length/2, top-6, .7, 1.4, VOID, .07)


def nave(m):
    w, y0, y1 = 12.2, -43.8, 23.4
    ring = [(-w, y0), (w, y0), (w, y1), (-w, y1)]
    banded(m, ring, 18.4, 29.4, 1.6)
    m.cap(ring, 29.4, ROOF)
    for x in (-w+.28, w-.28):
        m.box(x, (y0+y1)/2, 29.4, .56, y1-y0, 1, BRICK, top=STONE, bottom=False)
    for y in (y0+.3, y1-.3):
        m.box(0, y, 29.4, 2*w-1.2, .56, 1, BRICK, top=STONE, bottom=False)
    for y in (-31.9, -10.2, 11.5):
        saucer(m, y, 9.3, 29.4, 6.3)
    for side in (-1, 1):
        f = m.wall((-w, y1), (-w, y0)) if side < 0 else m.wall((w, y0), (w, y1))
        for i, y in enumerate((-31.9, -10.2, 11.5)):
            s = y1-y if side < 0 else y-y0
            lunette(m, f, s, 23.4, 4.5, .1, (0,) if i == 1 else (1,) if side > 0 and i == 2 else ())
        # Crenellated run of internal buttresses showing through the parapet.
        for y in (-37.2, -26.6, -21, -15.5, -4.8, .7, 6.2, 17)[::1 if m.detail else 2]:
            m.box(side*(w+.45), y, 21, 1.1, 1.7, 9.2, BRICK, top=STONE, bottom=False)
            if m.detail:
                for z in (23.4, 25.6, 27.8):
                    m.box(side*(w+.49), y, z, 1.14, 1.8, .42, STONE, top=False, bottom=False)
        flank(m, side)


def flank(m, side):
    """Lean-to gallery, flat chapels and the twin-gabled transept on one side."""
    def ring(a, b, y0, y1):
        x = sorted((side*a, side*b))
        return [(x[0], y0), (x[1], y0), (x[1], y1), (x[0], y1)]

    def outer(x, y0, y1):
        return m.wall((side*x, y0), (side*x, y1)) if side > 0 else m.wall((side*x, y1), (side*x, y0))

    start = -34.7 if side < 0 else -39.4
    # Gallery wall and slate slope. The south end closes behind the stair turret.
    chapel, start = start, -34.7 if side < 0 else -46
    gallery = ring(12.2, 17.2, start, -2.2)
    banded(m, gallery, 12.6, 18.6, 1.5, skip=(1,) if side < 0 else (3,))
    a, b = ((side*17.4, start), (side*17.4, -2.2)) if side > 0 else ((side*17.4, -2.2), (side*17.4, start))
    c, d = (side*12.2, b[1]), (side*12.2, a[1])
    m.quad((*a, 18.6), (*b, 18.6), (*c, 22.2), (*d, 22.2), SLATE)
    tip = [(side*12.2, start, 18.6), (side*17.4, start, 18.6), (side*12.2, start, 22.2)]
    m.tri(*(tip if side > 0 else (tip[1], tip[0], tip[2])), BRICK)
    count = 6
    f = outer(17.2, chapel, -2.2)
    for i in range(count):
        s = f.length*(i+.5)/count
        arched(m, f, s, 13.8, 1.8, 3.4, AMBER if (i*2+side) % 7 == 1 else DARK)
    # Chapels, flat roofs
    lower = ring(17.2, 21.6, chapel, -2.2)
    m.prism(lower, 0, 2.6, GRANITE, cap=False)
    banded(m, lower, 2.6, 11.8, 1.5)
    m.prism(lower, 11.8, 12.6, STONE, cap=ROOF)
    f = outer(21.6, chapel, -2.2)
    for i in range(count):
        s = f.length*(i+.5)/count
        for k in (-1.1, 1.1):
            arched(m, f, s+k, 6.2, 1.4, 3.6, AMBER if (i*5+side+int(k)) % 11 == 3 else DARK, far=False)
        if m.detail and i:
            f.box(f.length*i/count, 2.6, .9, .7, 9.3, BRICK, .3, STONE)
    # Transept with paired slate gables to the street
    t0, t1 = -2.2, 18
    body = ring(12.2, 24.1, t0, t1)
    m.prism(body, 0, 2.6, GRANITE, cap=False)
    banded(m, body, 2.6, 18.6, 1.6)
    f = outer(24.1, t0, t1)
    for i in range(2):
        a, b = t0+i*10.1, t0+(i+1)*10.1
        mid = (a+b)/2
        xs, xe = side*12.2, side*24.1
        for p, q in ((a, mid), (mid, b)):
            zp, zq = (18.6, 23.8) if q == mid else (23.8, 18.6)
            face = [(xs, p, zp), (xe, p, zp), (xe, q, zq), (xs, q, zq)]
            m.quad(*(face if side > 0 else face[::-1]), SLATE)
        lo, hi = ((a, b) if side > 0 else (b, a))
        m.tri((xe, lo, 18.6), (xe, hi, 18.6), (xe, mid, 23.8), BRICK)
        s = mid-t0 if side > 0 else t1-mid
        for k in (-2, 2):
            arched(m, f, s+k, 12.6, 1.9, 5, AMBER if (i, k, side) in ((0, 2, -1), (1, -2, 1)) else DARK)
            arched(m, f, s+k, 5, 1.7, 3.6, DARK, far=False)
        arched(m, f, s, 19.4, 1.2, 2.3, DARK)
        if m.detail:
            for p in ((lo, 18.75), (hi, 18.75)):
                m.beam((xe, *p), (xe, mid, 23.95), .24, STONE, 4)
    for s in (0.5, 10.1, 19.7) if m.detail else ():
        f.box(s, 2.6, 1.2, .8, 17.2, BRICK, .2, STONE)
        if m.detail:
            for k in range(8):
                f.box(s, 4+k*2, 1.3, .9, .45, STONE, .22, False)
    turret(m, side*14.7, -3.1, 1.95, 18, 32.4)
    turret(m, side*14.7, 19, 1.95, 16, 32.4)
    # Square turret under a stone pyramid
    px, py = side*21.2, 20.7
    sq = rectangle(px, py, 5.1, 5.1)
    m.prism(sq, 0, 2.6, GRANITE, cap=False)
    banded(m, sq, 2.6, 24.5, 1.6)
    m.box(px, py, 24.5, 5.7, 5.7, .5, STONE)
    m.prism(rectangle(px, py, 5.5, 5.5), 25, 31.4, SHADE, cap=False, roof=rectangle(px, py, .2, .2))
    m.column(px, py, 31.2, .3, .9, STONE, 4)
    for f in m.walls(sq):
        for k in (-1, 1):
            arched(m, f, f.length/2+k, 20.6, 1.15, 2.7, DARK, far=False)


def east(m):
    # Sanctuary. Its raised sides carry large arched lights.
    y0, y1 = 23.4, 41.8
    ring = [(-10.6, y0), (10.6, y0), (10.6, y1), (-10.6, y1)]
    banded(m, ring, 10, 27, 1.6, ROOF)
    for side in (-1, 1):
        f = m.wall((10.6, y0), (10.6, y1)) if side > 0 else m.wall((-10.6, y1), (-10.6, y0))
        n, c, r = 14 if m.detail else 7, f.length/2, 8.4
        def top(i):
            q = -r+2*r*i/n
            return q, 27+3.1*(1-(q/r)**2)
        for i in range(n):
            (a, za), (b, zb) = top(i), top(i+1)
            m.quad(f.pt(c+a, 27), f.pt(c+b, 27), f.pt(c+b, zb), f.pt(c+a, za), BRICK)
            m.quad(f.pt(c+a, za), f.pt(c+b, zb), f.pt(c+b, zb, -1), f.pt(c+a, za, -1), STONE)
            m.quad(f.pt(c+b, 27, -1), f.pt(c+a, 27, -1), f.pt(c+a, za, -1), f.pt(c+b, zb, -1), BRICK)
        lunette(m, f, c, 22.6, 5.1, .12, (-1,) if side < 0 else (0,))
        for k in (-2.4, 2.4):
            arched(m, f, c+k, 17.6, 1.6, 2.6, DARK, far=False)
    # Low choir chapels. The south one ends in a rounded apse.
    for side in (-1, 1):
        x0, x1 = sorted((side*10.6, side*20.6))
        y2 = 36.6
        end = [(x1, y2)] + [((x0+x1)/2+5*cos(pi*i/6), y2+3.4*sin(pi*i/6)) for i in range(1, 6)] + [(x0, y2)]
        if side < 0:
            end = [(x1, 37.4), (x0, 36.2)]
        low = [(x0, 18), (x1, 18)]+end
        m.prism(low, 0, 2.6, GRANITE, cap=False)
        banded(m, low, 2.6, 15.4, 1.6)
        m.prism(low, 15.4, 16, STONE, cap=ROOF)
        f = m.wall((x1, 23.4), (x1, 36.4)) if side > 0 else m.wall((x0, 36), (x0, 23.4))
        for i in range(4):
            arched(m, f, 1.6+i*3.1, 10, 1.4, 3.8, AMBER if i == 1+(side > 0) else DARK)
            if m.detail:
                f.panel(1.6+i*3.1, 5, 1.3, 1.5, DARK, .1)
    # Copper drum with splayed buttresses and an inner cap.
    y, n = 32.5, 24 if m.detail else 9
    m.lathe(0, y, [(10.1, 27), (9.1, 28.4), (8.7, 30.9)], PATINA, n)
    m.lathe(0, y, [(9.2, 30.9), (9.1, 31.3), (6.9, 31.9)], COPPER, n)
    m.lathe(0, y, [(6.9, 31.9), (6.7, 32.3), (5.4, 33.6), (3.1, 34.7), (0, 35.2)], COPPER, n)
    m.column(0, y, 35, .7, .7, PATINA, 8, .4)
    if m.detail:
        for i in range(12):
            a = tau*(i+.5)/12
            m.box(9.35*cos(a), y+9.35*sin(a), 27, 1.7, .55, 3.9, COPPER, a, bottom=False)
            b = tau*i/12
            m.box(8.95*cos(b), y+8.95*sin(b), 28.3, .3, 1.2, 1.9, VOID, b, bottom=False)
    # Tall round-capped turrets beside the retro-choir
    for x in (-9.9, 9.9):
        ring = oct(x, 40.7, 2.75)
        m.prism(ring, 0, 2.6, GRANITE, cap=False)
        banded(m, ring, 2.6, 32.4, 1.6, SHADE)
        upper = oct(x, 40.7, 2.2)
        banded(m, upper, 32.4, 35.4, 1.5, SHADE)
        cupola(m, x, 40.7, 35.4, 2.25, 2.4, LEAD, 8, .7)
        for f in m.walls(ring):
            arched(m, f, f.length/2, 28.6, 1.1, 2.6, VOID, .08)
        if m.detail:
            for f in m.walls(upper):
                f.panel(f.length/2, 33.2, .8, 1.2, VOID, .07)
            m.prism(oct(x, 40.7, 2.95), 32.1, 32.6, STONE, bottom=True)
    # Curved retro-choir with a dark eaves gallery
    n = 12 if m.detail else 5
    apse = [(8.3, 41.8)]+[(8.3*cos(pi*i/n), 41.8+7.6*sin(pi*i/n)) for i in range(1, n)]+[(-8.3, 41.8)]
    m.prism(apse, 0, 2.6, GRANITE, cap=False)
    banded(m, apse, 2.6, 21.2, 1.6)
    m.prism(apse, 21.2, 24, VOID, cap=False)
    m.prism([(x*1.06, 41.8+(y-41.8)*1.06) for x, y in apse], 24, 24.6, STONE, cap=False, bottom=True)
    roof = [(x*1.06, 41.8+(y-41.8)*1.06) for x, y in apse]
    m.prism(roof, 24.6, 27, PATINA, cap=PATINA, roof=[(x*.25, 41.8+(y-41.8)*.1) for x, y in roof])
    for i, (a, b) in enumerate(list(edges(apse))[:-1]):
        f = m.wall(a, b)
        if m.detail:
            f.box(0, 21.2, .32, .32, 2.8, STONE, .1)
        if i % 2 or not m.detail:
            arched(m, f, f.length/2, 14.5, 1.1, 3.4, AMBER if i == 3 else DARK)
    # Sacristy, a separate low gable under green copper
    x0, x1, y2, y3 = 9.2, 24.1, 41.6, 53
    ring = [(x0, y2), (x1, y2), (x1, y3), (x0, y3)]
    mid = (y2+y3)/2
    m.prism(ring, 0, 2.6, GRANITE, cap=False)
    banded(m, ring, 2.6, 9.6, 1.6)
    m.quad((x0, y2, 9.6), (x1, y2, 9.6), (x1, mid, 15.6), (x0, mid, 15.6), COPPER)
    m.quad((x0, mid, 15.6), (x1, mid, 15.6), (x1, y3, 9.6), (x0, y3, 9.6), COPPER)
    m.tri((x1, y2, 9.6), (x1, y3, 9.6), (x1, mid, 15.6), BRICK)
    m.tri((x0, y3, 9.6), (x0, y2, 9.6), (x0, mid, 15.6), BRICK)
    f = m.wall((x1, y2), (x1, y3))
    for k in (-1.1, 1.1):
        arched(m, f, f.length/2+k, 5.4, 1.4, 3.7, DARK)
    arched(m, f, f.length/2, 10.5, 1.4, 3, AMBER)
    if m.detail:
        for a in (y2, y3):
            m.beam((x1, a, 9.7), (x1, mid, 15.7), .24, STONE, 4)


def build(m):
    m.cap(APRON, .03, pavers("b9b0a4"))
    front(m)
    campanile(m)
    nave(m)
    east(m)
    # Warm facade washes seen in dusk photographs.
    for x, y, z, r in ((0, -55, 12, 9), (0, -50.5, 23, 8), (-17.6, -45.5, 24, 10),
                       (-17.6, -45.5, 42, 9), (-17.6, -45.5, 60, 9), (-24.4, -39.3, 34, 9),
                       (-17.6, -39.3, 76, 6)):
        m.light(x, y, z, r, "ffc77a")
