"""767 Third Avenue. Ribbons of brown brick bend around a piano-curved tower."""
from math import atan2, ceil, cos, hypot, pi, sin, tan
from art import (brick, clear_glass, glass, lit, metal, pavers, warm,
                 washed, window)

# +X runs down 48th Street, away from Third Avenue. +Y faces 48th Street.
PLACE = dict(name="767 Third Avenue", at=[-73.97144, 40.754255], angle=-29.1,
             group="building", view=[0, 0, 73, 17.95, 48, 130], detail=105,
             replace=[[0, 0, 9, 9]], anchor=[0, 0, 143])

BRICK = brick("80584c")
PANE = glass("456577")
DRAPE = glass("83a2a5")
DEEP = glass("2f4857")
LIT = window("8a9a92")
FRAME = metal("2b2a2c")
COPING = "ded8ca"
CONCRETE = "9c9388"
PITCH, HEAD = 3.28, 1.62
SOFFIT, PODIUM, ROOF, SCREEN = 7.0, 25.7, 135.2, 139.8


def path(corners, steps=4):
    """Round a polygon. Each point also says if a curve starts there."""
    out = []
    for i, (x, y, r) in enumerate(corners):
        ax, ay, _ = corners[i-1]
        bx, by, _ = corners[(i+1) % len(corners)]
        if not r:
            out.append((x, y, False))
            continue
        a, b = hypot(ax-x, ay-y), hypot(bx-x, by-y)
        ux, uy, vx, vy = (ax-x)/a, (ay-y)/a, (bx-x)/b, (by-y)/b
        turn = pi-abs(atan2(ux*vy-uy*vx, ux*vx+uy*vy))
        t = r*tan(turn/2)
        px, py, qx, qy = x+ux*t, y+uy*t, x+vx*t, y+vy*t
        k = r/cos(turn/2)/hypot(ux+vx, uy+vy)
        cx, cy = x+(ux+vx)*k, y+(uy+vy)*k
        start = atan2(py-cy, px-cx)
        sweep = atan2(qy-cy, qx-cx)-start
        sweep = (sweep+pi) % (2*pi)-pi
        for j in range(steps+1):
            q = start+sweep*j/steps
            out.append((cx+r*cos(q), cy+r*sin(q), j < steps))
    return out


def inset(ring, d):
    """Offset by a mitred distance towards the inside of a CCW ring."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for s, e in ((a, p), (p, b)):
            w = hypot(e[0]-s[0], e[1]-s[1])
            n.append((-(e[1]-s[1])/w, (e[0]-s[0])/w))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((p[0]+(n[0][0]+n[1][0])*k, p[1]+(n[0][1]+n[1][1])*k))
    return out


# The avenue wall is split where the tall top-floor glazing stops.
TOWER = path([(-16.18, -12.5, 1.9), (16.15, -12.5, 1.9), (16.15, 1.65, 1.9),
              (-1.2, 1.65, 4.6), (-6.85, 7.55, 4.6), (-16.18, 7.55, 2),
              (-16.18, 1.3, 0)])
BASE = path([(-18.65, -12.5, 2.5), (19.1, -12.5, 2.5), (19.1, 11.55, 2.5),
             (-18.65, 11.55, 2.5)])
LOBBY = path([(4.6, -12.3, 0), (4.6, -1.4, 2.6), (-2.6, -1.4, 3.2),
              (-6.8, 6.7, 4), (-15.2, 6.7, 3.2), (-15.2, -10.6, 0)], 5)
CORE = [(-12.8, -15.46), (11.46, -15.46), (11.46, -4.7), (-12.8, -4.7)]


def flat(points):
    return [(x, y) for x, y, _ in points]


def behind_core(w):
    x, y = w.xy(w.length/2)
    return y < -12.3 and -12.8 < x < 11.46


def down(m, ring, z, paint):
    """A ceiling. Its triangles face the pavement."""
    n = len(m.faces)
    m.cap(ring, z, paint)
    m.faces[n:] = [(a, c, b, t) for a, b, c, t in m.faces[n:]]


def bays(ring):
    """Window walls and bay widths. A flat run is split into even panes."""
    for i, (x, y, curve) in enumerate(ring):
        u, v, _ = ring[(i+1) % len(ring)]
        run = hypot(u-x, v-y)
        count = 1 if curve else max(1, round(run/1.42))
        yield i, (x, y), (u, v), curve, count, run


def ribbons(m, points, bottom, top, sills, salt, tall=()):
    """Glass runs behind the brick, so every surface has one visible owner."""
    ring = flat(points)
    back = inset(ring, .16)
    m.sides(back, bottom, back, top, PANE)
    levels = [bottom] + [z+HEAD for z in sills]
    tops = list(sills) + [top]
    for i, a, b, curve, count, run in bays(points):
        j = (i+1) % len(ring)
        w, g = m.wall(a, b), m.wall(back[i], back[j])
        for f, (low, high) in enumerate(zip(levels, tops)):
            last = f == len(sills)
            if i in tall and f == len(sills)-1:
                if m.detail:
                    w.panel(run/2, low+.7, run, .1, FRAME, -.05)
                continue
            # The sill steps down where the wall turns the corner.
            z = high-(.42 if curve and not last else 0)
            m.quad((*a, low), (*b, low), (*b, z), (*a, z), BRICK)
            if m.detail:
                if not last:
                    m.quad((*a, z), (*b, z), (*back[j], z), (*back[i], z), "6f5046")
                    if not curve:
                        for p, q in ((a, back[i]), (back[j], b)):
                            m.quad((*q, z-.42), (*p, z-.42), (*p, z), (*q, z), "6f5046")
                if f and len(sills) < 9:
                    w.panel(run/2, low-.12, run, .12, FRAME, -.03)
        step = g.length/count
        for n in range(count):
            s = (n+.5)*step
            x, y = g.xy(s)
            if y < -12 and -12.8 < x < 11.46:
                continue
            if m.detail:
                g.panel(n*step+.04, sills[0]-.42, .085, sills[-1]+HEAD-sills[0]+.42,
                        FRAME, .10)
            # Rooms two or three panes wide share a switch.
            room = i*7+n//(2+i % 2)
            for f, z in enumerate(sills):
                h = ((f+salt)*7919+room*104729+(f+salt)*room*613) % 10007
                h = (h*h+31*h) % 997
                pane = (h*13+n*271+f*97) % 17
                low = z-(.42 if curve else 0)
                if h < 150 and pane > 1:
                    g.panel(s, low, step-.02, z+HEAD-low, LIT, .05)
                elif m.detail and pane < 5:
                    g.panel(s, low, step-.02, z+HEAD-low, DRAPE if pane < 3 else DEEP, .05)


def rim(m, ring, low, high, deck, width=.42):
    """A parapet with a pale metal coping around a recessed deck."""
    inner = inset(ring, width)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], high), (*ring[j], high), (*inner[j], high), (*inner[i], high), COPING)
        m.quad((*inner[j], low), (*inner[i], low), (*inner[i], high), (*inner[j], high), "8d8175")
    m.cap(inner, low, deck)


def street(m):
    # Brick plaza, sheltered by the podium and open towards 48th Street.
    with m.drape():
        m.cap([(-19.35, -15.4), (26.7, -15.4), (26.7, 12.05), (-19.35, 12.05)], .07, pavers("94614f"))
    down(m, flat(BASE), SOFFIT, washed("cfc4b5"))
    ring = flat(LOBBY)
    with m.drape():
        m.cap(ring, .14, "d6c6a8")
    # Pale elevator hall seen through the clear, curving lobby glass.
    m.prism([(-9.5, -15.4), (11.4, -15.4), (11.4, -5.2), (-9.5, -5.2)], -1, SOFFIT,
            washed("e9ddc7"), cap=False)
    # The hall wall is an intentional glowing backdrop after dark.
    for a, b in (((4.4, -5.2), (-9.5, -5.2)), ((-9.5, -5.2), (-9.5, -8))):
        w = m.wall(a, b)
        w.panel(w.length/2, .1, w.length, SOFFIT-.4, warm("e9dcc3"), .06)
    m.box(-14, -13, -1, 9, 4.8, SOFFIT+1, CONCRETE, top=False, bottom=False)
    for i, w in enumerate(m.walls(ring)):
        if i in (0, len(ring)-1):
            continue
        w.panel(w.length/2, 0, w.length, SOFFIT, clear_glass("9fc6c8"), 0)
        w.panel(w.length/2, 0, w.length, .16, FRAME, .04)
        w.panel(w.length/2, SOFFIT-.18, w.length, .18, FRAME, .04)
        if m.detail:
            n = max(1, round(w.length/2.3))
            for j in range(n):
                w.panel(j*w.length/n, 0, .055, SOFFIT, FRAME, .05)
    stone = "a49b8d"
    for x, y in ((-16.4, 5), (-16.4, -.2), (-16.4, -5.4), (-16.4, -10.2),
                 (-9.4, 1), (-3, 8.2), (3.8, 7.6), (10.4, 7.6), (16, 7.2),
                 (1.2, 1.2), (7.6, 1), (14.6, .4), (14.8, -6), (14.8, -11)):
        m.column(x, y, -1, .68, SOFFIT+1, stone, 14 if m.detail else 5, cap=False)
    for x, y, r in ((-14, 9.4, 7), (-10, 1.5, 9), (-5, -3.4, 7), (4, 4.6, 8), (13, 6, 7), (13, -4, 7)):
        m.light(x, y, .4, r, "ffe0b0")
    # Two revolving doors and one swing door on the avenue.
    for y in (2.4, -2.8):
        if m.detail:
            m.column(-15.5, y, .1, 1.2, 2.75, clear_glass("9dbbbb"), 12, cap=False)
            m.column(-15.5, y, 2.75, 1.26, .24, FRAME, 12)
            for a in range(4):
                m.box(-15.5+1.2*cos(a*pi/2+.4), y+1.2*sin(a*pi/2+.4), .1, .08, .08, 2.7, FRAME)
            m.box(-15.5, y, .1, 2.2, .05, 2.6, FRAME, .7)
            m.box(-15.5, y, .1, .05, 2.2, 2.6, FRAME, .7)
    if not m.detail:
        return
    m.wall((-15.2, -6.9), (-15.2, -8.5)).panel(.8, .1, 1.5, 2.8, FRAME, .06)
    m.wall((-15.2, -6.9), (-15.2, -8.5)).panel(.8, .25, 1.26, 2.5, window("d9c6a2"), .09)
    m.box(-11.2, .3, .16, 1, 4.6, 1.05, "e6dfd2")
    # Openings in the ceiling gather towards the middle of the plaza.
    for i in range(78):
        a, r = i*2.39996, 1.36*(i+.5)**.5
        x, y = 7+1.25*r*cos(a), 3.2+.8*r*sin(a)
        if not (-17.4 < x < 17.8 and -11 < y < 10.4) or (y < -4.6 and x < 12):
            continue
        s = .11+.013*r
        m.quad((x-s, y-s, SOFFIT-.04), (x-s, y+s, SOFFIT-.04),
               (x+s, y+s, SOFFIT-.04), (x+s, y-s, SOFFIT-.04), lit("fff0cf"))
    for y in range(-9, 11, 3):
        for x in (-17.6, -13.2):
            m.quad((x-.13, y-.13, SOFFIT-.04), (x-.13, y+.13, SOFFIT-.04),
                   (x+.13, y+.13, SOFFIT-.04), (x+.13, y-.13, SOFFIT-.04), lit("fff0cf"))
    # Concentric concrete benches make a small outdoor room.
    for r, high in ((3.7, .48), (4.7, .92)):
        outer = [(8.2+r*cos(t), 4.6+r*.8*sin(t)) for t in [pi+pi*j/12 for j in range(13)]]
        inner = [(8.2+(r-1)*cos(t), 4.6+(r-1)*.8*sin(t)) for t in [pi+pi*j/12 for j in range(13)]]
        m.prism(outer+inner[::-1], -.2, high, "b9b1a3")
    for a, b in (((13.6, 9.6), (18.6, 9.6)), ((3, 9.8), (6.4, 9.8)), ((18.6, 9.6), (18.6, 3))):
        n = ceil(hypot(b[0]-a[0], b[1]-a[1])/1.7)
        for j in range(n+1):
            x, y = a[0]+(b[0]-a[0])*j/n, a[1]+(b[1]-a[1])*j/n
            m.box(x, y, 0, .06, .06, 1, metal("8e8f8c"))
        m.beam((*a, 1), (*b, 1), .04, metal("a8a9a5"), 4)
    # Benches and planting in the open court beyond the tower.
    for y in (-9.5, -5.5, -1.5):
        m.box(23.4, y, .42, 2.4, .5, .1, "c8a873")
        m.box(23.4, y, 0, 1.7, .3, .42, "6d655e")
    for x in (16.8, 20.6, 24.4):
        m.box(x, -14.4, 0, 2.8, 1.3, .75, "8b8378", top="5f7a49")
        m.tree(x, -14.4, .7, 4.2, "Amelanchier")


def terrace(m):
    ring = flat(BASE)
    rim(m, ring, PODIUM-.9, PODIUM, "a59a8b", .5)
    z = PODIUM-.9
    # Garden beds on the wide terrace facing 48th Street.
    for x, y, w, d in ((5, 9.6, 9, 1.4), (14.2, 9.4, 4.4, 1.4), (-5, 9.9, 7, 1), (17.4, 3.6, 1.2, 7)):
        m.box(x, y, z, w, d, .65, "756a5f", top="647d4c", bottom=False)
        if m.detail:
            n = max(2, round(max(w, d)/2.3))
            for j in range(n):
                t = (j+.5)/n-.5
                m.tree(x+(w*t if w > d else 0), y+(0 if w > d else d*t), z+.6, 1.7+.4*(j % 3), "Amelanchier")
    if m.detail:
        for x in (3, 7.4, 11.8):
            m.column(x, 5.6, z, .62, .74, "d9d3c6", 10)
            for a in range(4):
                m.box(x+1.05*cos(a*pi/2+.7), 5.6+1.05*sin(a*pi/2+.7), z, .45, .45, .45, "665e57")


def crown(m):
    ring = flat(TOWER)
    rim(m, ring, ROOF-1.1, ROOF, "a08c7c")
    # Faceted glass cone over the rounded northwest rooms.
    x, y, z = -11.9, 3.9, ROOF-1.1
    m.column(x, y, z, 2.35, .5, "c9c5ba", 12, cap=False)
    m.column(x, y, z+.5, 2.3, 1.15, glass("7fa3a2"), 12, upper=.12)
    if m.detail:
        for i in range(12):
            a = i*pi/6
            m.beam((x+2.32*cos(a), y+2.32*sin(a), z+.53), (x+.12*cos(a), y+.12*sin(a), z+1.7),
                   .035, "d6d8d2", 3)
        # Window-washing carriage on the avenue edge.
        m.box(-14.2, -1.6, z, 1.5, 2.6, 1.1, metal("8d8e8b"))
        m.beam((-14.2, -1.6, z+1.1), (-15.9, .6, z+2.5), .11, metal("a9aba7"), 4)
        m.beam((-14.2, -2.2, z+1.1), (-15.9, -3.6, z+2.5), .11, metal("a9aba7"), 4)

    # Open mechanical screen rises above the service core.
    shell = "aaa294"
    m.sides(CORE, ROOF-1.1, CORE, SCREEN, shell)
    rim(m, CORE, SCREEN-2.6, SCREEN, "8f7d6e", .34)
    z = SCREEN-2.6
    m.box(-5.4, -9.6, z, 8.6, 4.6, 2.9, metal("8c8a83"))
    for x in (-8.1, -5.4, -2.7):
        m.column(x, -9.6, z+2.9, 1.18, .42, "b6b3aa", 14 if m.detail else 8, cap="3a3b3c")
        if m.detail:
            for a in range(3):
                m.box(x, -9.6, z+3.34, 2.15, .2, .05, "a4a49e", a*pi/3)
    m.column(6.8, -8.6, z+1.1, 1.65, 3, "8c694e", 16 if m.detail else 9, cap=False)
    m.column(6.8, -8.6, z+4.1, 1.82, 1.15, "b08c69", 16 if m.detail else 9, upper=0)
    m.box(1.4, -9.6, z, 2.2, 6.2, 1.7, metal("9a978f"))
    if m.detail:
        for x, y in ((5.8, -9.6), (7.8, -9.6), (5.8, -7.6), (7.8, -7.6)):
            m.box(x, y, z, .2, .2, 1.1, "4d4a47")
        for q in (.35, 1.4, 2.5):
            m.column(6.8, -8.6, z+1.1+q, 1.69, .06, "4e443d", 16)
        for y in (-13.2, -13.7):
            m.beam((-1, y, z+.55), (9.6, y, z+.55), .14, "c9c7be", 5)
        for x, y in ((-11.4, -7), (-11, -13), (9.8, -13.8)):
            m.box(x, y, z, .8, .8, .9, metal("85837d"))


def build(m):
    street(m)
    sills = [9.05+PITCH*i for i in range(5)]
    ribbons(m, BASE, SOFFIT, PODIUM, sills, 0)
    if m.detail:
        # Fine pale edge between the brick and the overhanging ceiling.
        ring = inset(flat(BASE), -.025)
        m.sides(ring, SOFFIT, ring, SOFFIT+.16, "d8d1c4")
    terrace(m)
    sills = [26.0+PITCH*i for i in range(33)]
    tall = {i for i, a, b, curve, *_ in bays(TOWER)
            if (a[1]+b[1])/2 > 1.3 and (a[0]+b[0])/2 < -8 and not (a[0] > -9 and curve)}
    ribbons(m, TOWER, PODIUM-.9, ROOF, sills, 5, tall)
    crown(m)
    # Blank service wall against 757 Third Avenue.
    slot = [(-12.8, -12.4), (-12.8, -15.46), (11.46, -15.46), (11.46, -12.4)]
    for a, b in zip(slot, slot[1:]):
        m.quad((*a, SOFFIT), (*b, SOFFIT), (*b, ROOF-1.1), (*a, ROOF-1.1), CONCRETE)
    down(m, slot, SOFFIT, CONCRETE)
