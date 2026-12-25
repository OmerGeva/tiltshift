"""Westminster Central Hall, 1905-11, by Lanchester and Rickards.

The origin is the middle of the square block. The entrance bow on Storey's
Gate is on the negative Y side, so +X is north and Tothill Street is on -X.
The outline follows a generalized OS building shape. Heights are estimates.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, glass, metal, rectangle,
                 standing_seam, warm)

H = 27.0                          # half of the square block
BOW = -30.8                       # front of the entrance bow
R, BOW_Y = 11.4, BOW + 11.4       # radius and centre of the bow

PLACE = dict(
    name="Westminster Central Hall",
    at=[-0.130073125, 51.500018575],
    angle=88.1,
    group="attraction",
    view=[0, -4, 24, 18.15, 62, -48],
    detail=70,
    replace=[[(-27, -27), (-8.6, -27.7), (-5, -30), (0, -30.8), (5, -30), (8.6, -27.7),
              (27, -27), (27, 27), (-27, 27)]],
    lot=dict(ground=[(-28.3, -28.3), (-15, -29), (-9.4, -29), (-5.4, -31.4), (0, -32.2), (5.4, -31.4),
                     (9.4, -29), (15, -29), (28.3, -28.3), (28.3, 28.3), (-28.3, 28.3)], surface="plaza"),
)

STONE = ashlar("d9d0bf")
PLAIN = "d9d0bf"
PALE = "e4dccd"
SHADE = "b3aa9a"
JOINT = "aaa191"
LEAD = standing_seam("909aa4")
TRIM = metal("7b858f")
ROOF = "8b8f92"
DARK = "565c62"
GOLD = brass("e2b13f")
PANE = glass("35424c")
LAMP = warm("35424c")             # the same glass by day, lit at night
DOOR = "5a3a2a"

STRING, SILL, CAPITAL, EAVE = 5.3, 7.3, 14.4, 17.3
ARM, ARM_CORNICE = 11.1, 29.0     # half width and cornice of the upper porticoes
DRUM, SPRING = 33.4, 35.8


def arc(n):
    """Points on the entrance bow, between the two flanking pavilions."""
    a = 0.838
    return [(R * sin(-a + 2 * a * i / n), BOW_Y - R * cos(-a + 2 * a * i / n)) for i in range(n + 1)]


def outline(recess):
    side = 9.0
    dent = [(H, -side), (H - recess, -side), (H - recess, side), (H, side)] if recess else []
    mirror = [(-x, -y) for x, y in dent]
    return ([(-H, -H), (-14.6, -H), (-14.6, -27.8), (-8.9, -27.8)] + arc(9) +
            [(8.9, -27.8), (14.6, -27.8), (14.6, -H), (H, -H)] + dent + [(H, H), (-H, H)] + mirror)


def grown(ring, d):
    """Push every edge of a counterclockwise ring outward by d."""
    out, n = [], len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i - 1], ring[i], ring[(i + 1) % n]
        p, q = hypot(bx - ax, by - ay), hypot(cx - bx, cy - by)
        ux, uy, vx, vy = (by - ay) / p, (ax - bx) / p, (cy - by) / q, (bx - cx) / q
        k = d / (1 + ux * vx + uy * vy)
        out.append((bx + k * (ux + vx), by + k * (uy + vy)))
    return out


def chamfered(h, c):
    return [(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)]


def mould(m, ring, steps, tint=PLAIN, cap=None):
    """A moulded band: (offset, height) pairs from the bottom up."""
    for (d, z), (e, y) in zip(steps, steps[1:]):
        m.sides(grown(ring, d), z, grown(ring, e), y, tint)
    if cap:
        m.cap(grown(ring, steps[-1][0]), steps[-1][1], cap)


def cornice(m, ring, z, reach=.9, cap=None):
    if m.detail:
        mould(m, ring, [(.0, z - 1.0), (.18, z - .9), (.25, z - .55), (reach, z - .3), (reach, z), (.0, z + .22)],
              PALE, cap)
    else:
        mould(m, ring, [(.0, z - .7), (reach, z - .3), (reach, z), (.0, z + .22)], PALE, cap)


def disc(m, w, s, z, r, tint, out=.1, n=12):
    p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(p[0], p[i], p[i + 1], tint)


def arched(m, w, s, z, width, h, lit=False, trim=.28):
    n = 8 if m.detail else 3
    if m.detail:
        w.arch(s, z, width + 2 * trim, h + trim, PALE, .06, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .12, n)
    if m.detail:
        # Iron glazing with the round light in the head.
        for i in (-1, 0, 1):
            w.panel(s + i * width / 4, z, .06, h - width / 2, DARK, .16)
        for i in range(1, 5):
            w.panel(s, z + i * (h - width / 2) / 4, width, .06, DARK, .16)


def shaft(m, w, s, r=.42, z=SILL, top=CAPITAL, out=.38):
    """An engaged column with a simple block capital and pedestal."""
    x, y = w.xy(s, out)
    m.column(x, y, z, r, top - z, PALE, 8 if m.detail else 3, upper=r * .88, cap=False, phase=pi / 4)
    if m.detail:
        w.box(s, top - .1, r * 2.5, r * 2.5, .7, PALE, out)
        w.box(s, z, r * 2.5, r * 2.5, .3, PALE, out)


def grooves(m, w, a, b, z=SILL + .5, top=EAVE - 2.6, step=.82):
    """Shadow lines of the banded French rustication."""
    if m.detail:
        while z < top:
            w.panel((a + b) / 2, z, b - a, .09, JOINT, .03)
            z += step


def cartouche(m, w, s, z=12.7):
    if m.detail:
        disc(m, w, s, z, .95, PALE, .16, 10)
        disc(m, w, s, z, .7, SHADE, .2, 10)
        w.box(s, z + .95, 1.5, .4, .5, PALE, .15)
        w.box(s, z - 1.35, .8, .3, .45, PALE, .12)


def bay(m, w, s, pitch, lit):
    arched(m, w, s, SILL + .25, 2.1, 5.0, lit)
    if m.detail:
        w.panel(s, 13.05, 1.75, 1.2, PALE, .1)
        w.panel(s, 12.7, 1.0, .4, PALE, .1)
    w.panel(s, 15.1, 1.7, .75, PANE, .06)


def colonnade(m, w, a, b, n, lit=(), ends=True):
    """Tall arched windows between engaged columns."""
    pitch = (b - a) / n
    for i in range(n):
        bay(m, w, a + pitch * (i + .5), pitch, i in lit)
    for i in range(n + 1):
        s = a + pitch * i
        shaft(m, w, s)
        if m.detail:
            w.box(s, 15.05, .5, .4, .95, PALE, .15)
            w.box(s, STRING + .45, 1.15, .7, SILL - STRING - .45, PALE, .3)
            if ends and i in (0, n):
                w.box(s + (-.95 if i == 0 else .95), SILL, .75, .3, CAPITAL + .6 - SILL, PALE, .1)


def ground(m, w, a, b, n, doors=(), lit=()):
    pitch = (b - a) / n
    for i in range(n):
        s = a + pitch * (i + .5)
        if i in doors:
            if m.detail:
                w.panel(s, 0, 2.2, 3.9, PALE, .05)
            w.panel(s, .1, 1.6, 3.4, DOOR, .1)
        else:
            if m.detail:
                w.panel(s, 1.75, 2.3, 2.0, PALE, .05)
            w.panel(s, 1.95, 1.8, 1.55, LAMP if i in lit else PANE, .1)


def street_side(m, x, seed):
    """Tothill Street and its matching north face: two pavilions, a recess."""
    k = 1 if x > 0 else -1
    lit = {0: ((1,), (0, 2), (2,)), 1: ((0,), (1,), (0, 1))}[seed]
    for j, (a, b) in enumerate(((-H, -9), (9, H))):
        w = m.wall((x, a), (x, b)) if k > 0 else m.wall((x, -a), (x, -b))
        colonnade(m, w, 4.1, 13.9, 3, lit[j])
        for s in (1.75, 16.25):
            cartouche(m, w, s)
        grooves(m, w, .15, 2.75)
        grooves(m, w, 15.25, 17.85)
        g = m.wall(w.xy(0, .35), w.xy(w.length, .35))
        ground(m, g, .4, 17.6, 5, (0,) if j == seed else (4,), (2,))
    inner = k * (H - 4)
    w = m.wall((inner, -9 * k), (inner, 9 * k))
    colonnade(m, w, 1.2, 16.8, 4, lit[2], False)
    g = m.wall((x + .35 * k, -9 * k), (x + .35 * k, 9 * k))
    ground(m, g, 1, 17, 4, (0, 3))
    # The single-storey block in the recess has a small stone aedicule.
    if m.detail:
        g.box(9, 0, 3.2, .7, 6.2, PALE, .2)
        g.box(9, 6.2, 4.0, 1.0, .45, PALE, .2)
        g.box(9, 6.65, 2.6, .8, .5, PALE, .2)


def storeys_gate(m):
    for a, lit in ((-H, (0, 2)), (14.6, (1,))):
        w = m.wall((a, -H), (a + 12.4, -H))
        colonnade(m, w, *((2.7, 11.6) if a < 0 else (.8, 9.7)), 3, lit, False)
        grooves(m, w, *((.1, 1.7) if a < 0 else (10.7, 12.3)))
        g = m.wall(w.xy(0, .35), w.xy(12.4, .35))
        ground(m, g, 1, 11.6, 3, (1,) if a < 0 else (), (2,))
    for a in (-14.6, 8.9):
        w = m.wall((a, -27.8), (a + 5.7, -27.8))
        grooves(m, w, .1, .8)
        grooves(m, w, 4.9, 5.6)
        for s in (1.15, 4.55):
            w.box(s, SILL, .75, .3, CAPITAL + .6 - SILL, PALE, .1)
        cartouche(m, w, 2.85)
        w.panel(2.85, 8.6, .95, 1.9, PANE, .06)
        w.panel(2.85, 15.1, 1.7, .75, PANE, .06)
        g = m.wall(w.xy(0, .35), w.xy(5.7, .35))
        ground(m, g, 1, 4.7, 1, (0,))
    # The bow, faced in the plane of its middle facet.
    for side in (-1, 1):
        for a in (15.5, 21.5, 40):
            t = side * a * pi / 180
            x, y = (R + .3) * sin(t), BOW_Y - (R + .3) * cos(t)
            m.column(x, y, SILL, .45, CAPITAL - SILL, PALE, 8 if m.detail else 4, upper=.4, cap=False, phase=pi / 4)
            if m.detail:
                m.box(x, y, CAPITAL - .1, 1.1, 1.1, .7, PALE, t)
                m.box(x, y, STRING + .4, 1.15, 1.15, SILL - STRING - .1, PALE, t)
        t = side * 31 * pi / 180
        d = (cos(t), sin(t))
        c = ((R + .02) * sin(t), BOW_Y - (R + .02) * cos(t))
        w = m.wall((c[0] - 1.3 * d[0], c[1] - 1.3 * d[1]), (c[0] + 1.3 * d[0], c[1] + 1.3 * d[1]))
        if m.detail:
            w.arch(1.3, SILL + .2, 2.1, 4.5, PALE, .08, 8)
            w.arch(1.3, SILL + .2, 1.6, 4.2, SHADE, .12, 8)
            w.panel(1.3, 12.7, 1.6, 1.4, PALE, .1)
        w.panel(1.3, 15.1, 1.6, .75, PANE, .1)
        w.panel(1.3, .1, 1.5, 3.3, DOOR, .45)
    w = m.wall((-2.4, BOW), (2.4, BOW))
    w.box(2.4, STRING, 4.8, 1.0, 1.95, PALE, .1)
    for s in (.35, 4.45):
        w.box(s, SILL, .7, .8, 6.3, PALE, .1)
    w.box(2.4, 13.6, 4.9, 1.0, .8, PALE, .15)
    w.arch(2.4, SILL + .2, 3.4, 6.2, LAMP, .14, 8 if m.detail else 4)
    if m.detail:
        for i in range(-2, 3):
            w.panel(2.4 + i * .62, SILL + .2, .07, 4.6, DARK, .19)
        for i in range(1, 6):
            w.panel(2.4, SILL + .2 + i * .9, 3.4, .07, DARK, .19)
        w.box(2.4, SILL, 3.5, .1, .9, DARK, .75)
        for s in (.9, 3.9):
            m.ellipsoid(*w.xy(s, .5), 14.8, .7, .4, .55, PALE, 7, 4)
        w.box(2.4, 14.4, 1.2, .8, .8, PALE, .3)
    w.box(2.4, 0, 4.6, 1.0, 4.6, PALE, .1)
    w.panel(2.4, .1, 2.6, 3.4, DOOR, .64)
    w.panel(2.4, 3.75, 3.2, .55, SHADE, .64)     # blank name panel
    for s in (.3, 4.5):
        if m.detail:
            w.box(s, 2.6, .35, .35, .8, warm("e8c48a"), 1.0)
    m.light(0, BOW - 1.4, 3.0, 6, "ffc987")


def west_side(m):
    """Matthew Parker Street end. Its bays repeat the visible fronts."""
    w = m.wall((H, H), (-H, H))
    colonnade(m, w, 4.1, 13.9, 3, (0,))
    colonnade(m, w, 19.2, 34.8, 4, (1, 3), False)
    colonnade(m, w, 40.1, 49.9, 3, (2,))
    for s in (1.75, 16.25, 37.75, 52.25):
        cartouche(m, w, s)
    for a, b in ((.15, 2.75), (15.25, 17.85), (36.15, 38.75), (51.25, 53.85)):
        grooves(m, w, a, b)
    ground(m, m.wall(w.xy(0, .35), w.xy(54, .35)), 1, 53, 13, (2, 6, 10), (4, 9))


def attics(m):
    """Blank parapets over the corner pavilions, with leaded flats behind."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 20.1, sy * 18.3
            ring = rectangle(x, y, 11.4, 14.6)
            m.prism(ring, EAVE, 20.4, STONE, cap=ROOF)
            mould(m, ring, [(0, 20.0), (.3, 20.2), (.3, 20.5), (-.25, 20.55)], PALE)
            if m.detail:
                for w in m.walls(ring):
                    w.panel(w.length / 2, 18.1, w.length - 2.6, 1.6, PALE, .06)
                    for s in (.55, w.length - .55):
                        w.box(s, EAVE + .1, .8, .7, 2.6, PALE, .05)
        # Attic storey of the pavilion beside the bow.
        ring = rectangle(sx * 11.75, -23.6, 5.7, 7.6)
        m.prism(ring, EAVE, 21.7, STONE, cap=ROOF)
        mould(m, ring, [(0, 21.2), (.5, 21.5), (.5, 21.8), (0, 21.95)], PALE, ROOF)
        w = m.walls(ring)[0]
        w.panel(2.85, 18.3, 1.3, 2.2, PANE, .08)
        if m.detail:
            for s in (.9, 4.8):
                w.box(s, EAVE + .2, .7, .3, 3.6, PALE, .1)
        m.walls(ring)[1 if sx > 0 else 3].panel(3.8, 18.5, 1.1, 1.9, PANE, .08)
    # Low lead roof over the bow, and the two chimney stacks to the west.
    m.prism(grown(arc(9) + [(8.9, -24.4), (-8.9, -24.4)], -.75), EAVE + .1, EAVE + .8, PALE, cap=ROOF)
    for sx in (-1, 1):
        m.box(sx * 21, 21, 20.4, 2.6, 1.4, 2.4, STONE)
        m.box(sx * 21, 21, 22.8, 3.0, 1.8, .35, PALE)


def portico(m, turn, front, lit):
    """One arm of the hall: lunette, tetrastyle screen and curved attic."""
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][turn]

    def at(x, y):
        return x * c - y * s, x * s + y * c

    def ring(half, y0, y1):
        return [at(-half, y0), at(half, y0), at(half, y1), at(-half, y1)]

    step = -18.6
    outer = ring(ARM, -front, step)
    inner = ring(ARM + .8, step, -10)
    for r in (outer, inner):
        m.sides(r, EAVE - .2, r, ARM_CORNICE, STONE)
        cornice(m, r, ARM_CORNICE, .8, ROOF)
    w = m.wall(at(-ARM, -front), at(ARM, -front))
    mid = w.length / 2
    w.box(mid, 21.1, w.length + .5, .5, .45, PALE, .05)
    if m.detail:
        w.arch(mid, 18.0, 6.0, 2.75, PALE, .05, 10)
    n = 8 if m.detail else 4
    for i in range(n):
        p = [(mid + 2.3 * cos(pi * j / n), 18.3 + 1.95 * sin(pi * j / n)) for j in (i, i + 1)]
        m.tri(w.pt(mid, 18.3, .12), *[w.pt(u, z, .12) for u, z in p], PANE)
    # Paired columns stand free of a shaded back wall.
    w.panel(mid, 21.55, 15.2, 6.2, SHADE, .04)
    for u in (-7.0, -5.9, -2.75, -1.65, 1.65, 2.75, 5.9, 7.0):
        shaft(m, w, mid + u, .42, 21.55, 27.1, .5)
    w.box(mid, 27.65, 15.6, 1.0, .5, PALE, .45)
    for u in (-8.6, 8.6) + ((-10.2, 10.2) if m.detail else ()):
        w.box(mid + u, 21.55, 1.0, .3, 6.3, PALE, .1)
    arched(m, w, mid, 22.7, 1.7, 3.8, lit == 0, .2)
    for i, u in enumerate((-4.3, 4.3)):
        w.panel(mid + u, 23.2, 1.2, 2.4, LAMP if lit == i + 1 else PANE, .1)
    # Segmental attic. Its inscription is left out.
    n = 12 if m.detail else 6
    top = [(-8.2 + 16.4 * i / n, 31.0 + 2.0 * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
    for a, b, tint in ((-.1, 2.2, STONE),):
        for (p, z), (q, y) in zip(top, top[1:]):
            m.quad(w.pt(mid + p, 29.1, -.1), w.pt(mid + q, 29.1, -.1), w.pt(mid + q, y, -.1), w.pt(mid + p, z, -.1), tint)
            m.quad(w.pt(mid + q, 29.1, -b), w.pt(mid + p, 29.1, -b), w.pt(mid + p, z, -b), w.pt(mid + q, y, -b), tint)
            m.quad(w.pt(mid + p, z, .3), w.pt(mid + q, y, .3), w.pt(mid + q, y, -b), w.pt(mid + p, z, -b), PALE)
            m.quad(w.pt(mid + p, z - .35, .3), w.pt(mid + q, y - .35, .3), w.pt(mid + q, y, .3), w.pt(mid + p, z, .3), PALE)
    for u in (-8.2, 8.2):
        w.box(mid + u, 29.1, 1.1, 2.3, 1.9, PALE, -1.0)
        w.box(mid + u * 1.19, 29.1, 1.6, 1.8, .8, PALE, -1.0)
    # Side lunettes light the hall above the lower roofs. Only the outer part
    # of these walls shows, because the drum's corner faces cross in front.
    for side in (1, -1):
        e, shown = side * (ARM + .8), 3.3
        ends = (step, step + shown)
        w = m.wall(*[at(e, y) for y in (ends if side > 0 else ends[::-1])])
        n = 8 if m.detail else 4
        for i in range(n):
            p = [(shown / 2 + 1.15 * cos(pi * j / n), 22.6 + 1.15 * sin(pi * j / n)) for j in (i, i + 1)]
            m.tri(w.pt(shown / 2, 22.6, .1), *[w.pt(u, z, .1) for u, z in p], PANE)
        ends = (-front, step)
        q = m.wall(*[at(side * ARM, y) for y in (ends if side > 0 else ends[::-1])])
        for i in range(9 if m.detail else 0):
            if i not in (2, 3):
                w.panel(shown / 2, 21.0 + i * .82, shown - .2, .09, JOINT, .03)
            q.panel(q.length / 2, 21.0 + i * .82, q.length - .3, .09, JOINT, .03)


def drum(m):
    ring = chamfered(15.6, 4.0)
    m.sides(ring, EAVE - .2, ring, DRUM, STONE)
    cornice(m, ring, DRUM, .7)
    for w in m.walls(ring)[1::2]:
        s = w.length / 2
        disc(m, w, s, 24.2, 1.75, PALE, .06, 14 if m.detail else 8)
        disc(m, w, s, 24.2, 1.4, PANE, .1, 14 if m.detail else 8)
        w.panel(s, 30.2, 3.9, 1.9, PALE, .08)
        if m.detail:
            w.panel(s, 29.7, 2.6, .5, PALE, .08)
            for u in (-2.2, 2.2):
                w.box(s + u, 29.9, .5, .4, 2.3, PALE, .1)
    m.cap(ring, DRUM + .22, TRIM)
    lead = [(.2, DRUM + .2), (.2, 34.1), (-.3, 34.2), (-.3, 34.9), (-.1, 35.0), (-.1, 35.4), (-.75, 35.5), (-.75, SPRING)]
    mould(m, ring, lead if m.detail else [(.2, DRUM + .2), (.0, 35.4), (-.75, SPRING)], TRIM)


TOP, HALF, CUT = 45.6, 14.85, .25   # the corner faces are narrow, so it reads as square


def section(a):
    """Dome half width and height at an angle up from the springing."""
    return HALF * cos(a), SPRING + (TOP - SPRING) * sin(a) / sin(1.19)


def dome(m):
    n = 9 if m.detail else 5
    rings = [section(1.19 * i / n) for i in range(n + 1)]
    for (h, z), (k, y) in zip(rings, rings[1:]):
        m.sides(chamfered(h, h * CUT), z, chamfered(k, k * CUT), y, LEAD)
    if m.detail:
        for i in range(8):
            path = [(*chamfered(h, h * CUT)[i], z) for h, z in rings]
            m.rail(path, .13, TRIM, 4)
    # A round dormer on each broad face.
    h, z = section(.62)
    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        d = (c * .9, s * .9, .436)
        a = (c * (h - .5), s * (h - .5), z - .3)
        b = tuple(p + 1.25 * q for p, q in zip(a, d))
        k = 14 if m.detail else 8
        m.beam(a, b, 1.55, TRIM, k)
        u, v = (-s, c, 0), (-c * .436, -s * .436, .9)
        for r, tint, f in ((1.55, metal("a3abb2"), 0), (1.1, PANE, .06)):
            p = [tuple(b[j] + f * d[j] + r * (cos(tau * i / k) * u[j] + sin(tau * i / k) * v[j]) for j in range(3))
                 for i in range(k)]
            for i in range(1, k - 1):
                m.tri(p[0], p[i], p[i + 1], tint)
    # Lead urns and garlands mark the narrow corner faces.
    for sx in (-1, 1):
        for sy in (-1, 1):
            q = sx * sy * pi / 4 + (0 if sx > 0 else pi)
            e = 15.6 - 2.0 - .3
            x, y = sx * e, sy * e
            m.box(x, y, DRUM + .2, 1.9, 2.6, 1.3, DARK, q)
            m.lathe(x, y, [(.45, 34.9), (.95, 35.8), (.95, 36.2), (.35, 36.6), (.3, 37.2), (0, 37.9)] if m.detail
                    else [(.7, 34.9), (.9, 36.2), (0, 37.9)], DARK, 8 if m.detail else 5)
            if m.detail:
                for u in (-1.9, 1.9):
                    m.ellipsoid(x - sx * .2 + sx * u * .7, y - sy * .2 - sy * u * .7, DRUM + .1, 1.2, .55, .8, DARK, 7, 4,
                                q + pi / 2)
                # A shell with a garland falling to either side.
                def face(a, u):
                    h, z = section(a)
                    f = h * (1 - CUT / 2) + .12
                    return sx * (f + u * .7), sy * (f - u * .7), z + .1
                x, y, z = face(.84, 0)
                m.ellipsoid(x, y, z - .6, 1.05, .6, .75, DARK, 8, 4, q + pi / 2)
                for v in (-1, 1):
                    m.rail([face(a, v * u) for a, u in ((.86, .3), (.83, .95), (.72, 1.15), (.58, 1.25))], .3, DARK, 5)


def lantern(m):
    base = chamfered(section(1.19)[0] + .1, 1.5)
    mould(m, base, [(0, TOP - .1), (.35, TOP + .2), (.35, TOP + .5), (-.2, TOP + .65), (-.2, TOP + .9)], TRIM, ROOF)
    rail = grown(base, -.35)
    z = TOP + .9
    for w in m.walls(rail):
        long = w.length > 4
        for s in (.3, w.length - .3) if long else ():
            w.box(s, z, .7, .4, 1.0, TRIM, -.1)
        w.box(w.length / 2, z + .85, w.length, .4, .2, TRIM, -.1)
        if m.detail and long:
            for i in range(8):
                w.box(1.05 + (w.length - 2.1) * i / 7, z, .16, .16, .85, TRIM, -.1)
        elif not long:
            w.box(w.length / 2, z, w.length, .35, .85, TRIM, -.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.lathe(sx * 4.45, sy * 4.45, [(.3, z + 1), (.55, z + 2.0), (.5, z + 2.25), (.2, z + 2.5), (.35, z + 2.8), (0, z + 3.4)]
                    if m.detail else [(.4, z + 1), (.5, z + 2.2), (0, z + 3.4)], DARK, 8 if m.detail else 4)
    m.box(0, 0, z, 6.4, 6.4, .6, DARK)
    m.box(0, 0, z + .6, 5.4, 5.4, .5, DARK)
    z += 1.1
    # An open aedicule: four corner piers around a dark room.
    m.box(0, 0, z, 2.6, 2.6, 4.3, "2f3439", top=False, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx * 1.6, sy * 1.6, z, 1.3, 1.3, 4.3, DARK, top=False, bottom=False)
    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        m.box(c * 2.0, s * 2.0, z + 3.4, .5 if c else 2.0, .5 if s else 2.0, .9, DARK)
        if not m.detail:
            continue
        m.box(c * 2.0, s * 2.0, z, .3 if c else 2.0, .3 if s else 2.0, .9, DARK)
    z += 4.3
    for wide, high in ((5.0, .3), (5.7, .35), (4.4, .8), (3.7, .3), (2.9, .7), (3.2, .25), (2.2, .6), (1.4, .5)):
        m.box(0, 0, z, wide, wide, high, DARK)
        z += high
    if m.detail:
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.lathe(sx * 1.95, sy * 1.95, [(.25, z - 3.15), (.3, z - 2.6), (0, z - 1.9)], DARK, 6)
    m.column(0, 0, z, .3, .5, DARK, 6)
    z += .45
    m.ellipsoid(0, 0, z, .62, .62, .55, GOLD, 10 if m.detail else 6, 6 if m.detail else 3)
    m.column(0, 0, z + 1, .13, .9, GOLD, 5)
    z += 2.45
    # Gilded sunburst finial.
    m.ellipsoid(0, 0, z - .4, .4, .4, .4, GOLD, 6, 3)
    for i in range(12 if m.detail else 4):
        t = tau * i / (12 if m.detail else 4)
        for d in ((cos(t), 0, sin(t)), (0, cos(t), sin(t))):
            m.beam((0, 0, z), tuple(p + .95 * q for p, q in zip((0, 0, z), d)), .1, GOLD, 3, .02)


def build(m):
    lower, upper = grown(outline(0), .35), outline(4)
    m.sides(lower, 0, lower, STRING - .3, STONE)
    mould(m, outline(0), [(.35, STRING - .4), (.7, STRING - .15), (.7, STRING + .1), (.1, STRING + .4)], PALE,
          PLAIN)
    m.sides(upper, STRING + .3, upper, EAVE - .7, STONE)
    mould(m, upper, [(0, SILL - .3), (.2, SILL - .2), (.2, SILL), (0, SILL + .05)], PALE)
    cornice(m, upper, EAVE, 1.0, ROOF)
    street_side(m, -H, 0)
    street_side(m, H, 1)
    storeys_gate(m)
    west_side(m)
    attics(m)
    for turn, front, lit in ((0, 24.6, 0), (1, 22.8, 1), (2, 22.8, 3), (3, 22.8, 2)):
        portico(m, turn, front, lit)
    drum(m)
    dome(m)
    lantern(m)
