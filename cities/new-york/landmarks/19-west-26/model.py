"""Rowhouse behind an 1895 brick and limestone front, between a low office and a loft."""
from math import cos, sin, tau
from art import brick, glass, metal, warm, window

PLACE = dict(name="19 West 26th Street", at=[-73.9896018, 40.7442603],
             angle=-29, group="building", view=[0, -6, 11, 19.75, 38, 56],
             detail=52, anchor=[0, -5, 21], replace=[[0.2, 0, 5, 10]])

W, E, S, N = -3.68, 4.22, -11.81, 13.95      # party walls, street, rear wing
NOTCH_X, NOTCH_Y = 1.39, 6.45                # light court at the northeast
ROOF = 18.36
BASE = 8.0

front = brick("b58f70")
party = brick("8f745f")
buff = brick("cdb286")
stone = "d3c8b2"
stucco = "bdb5a5"
coping = "c6bfb0"
frame = metal("2f3536")
sash = metal("4a4d4a")
dark = [glass(c) for c in ("465056", "4e585d", "3e494f")]
membrane = "a8adac"

BAYS = (1.62, 3.95, 6.28)
LIT = {(3, 1), (5, 0), (4, 2)}               # floor, bay on the street
REAR_LIT = {(2, 1), (4, 0)}


def pane(floor, bay):
    if (floor, bay) in LIT:
        return window("8d7a5c")
    return dark[(floor + 2*bay) % 3]


def base(m, w):
    """Two-story shop base. Pier banding and wide show windows."""
    n = w.length
    for s in (.36, n-.36):
        w.box(s, 0, .72, .22, BASE-.5, stone, .11)
    w.panel(n/2, .12, n-1.44, 3.55, dark[0], .04)
    w.box(n/2, 3.72, n-1.44, .16, .95, stucco, .08)
    w.panel(n/2, 4.8, n-1.44, 2.5, dark[1], .04)
    w.box(n/2, 7.5, n+.02, .34, .32, stone, .17)
    w.box(n/2, 7.82, n+.02, .22, .18, stone, .11)
    # One lit shop bay and one lit room above. Everything else stays dark.
    w.panel(2.05, .65, 1.5, 2.15, warm("a58a65"), .075)
    w.panel(5.82, 4.95, 1.3, 2.2, window("8d7a5c"), .075)
    if not m.detail:
        return
    for s in (.36, n-.36):
        for i in range(12):
            w.box(s, .3+i*.6, .8, .29, .36, stone, .145)
    # Storefront: bulkhead, mullions, transom, shop door and stair door.
    w.box(2.9, .02, 4.3, .12, .5, frame, .1)
    for s in (.78, 1.25, 2.85, 4.25, 5.3, 5.5, 6.55, n-.78):
        w.box(s, .05, .09, .12, 3.62, frame, .1)
    w.box(n/2, 2.88, n-1.44, .12, .1, frame, .1)
    w.panel(6.03, .1, .92, 2.74, metal("55483d"), .1)
    w.panel(6.03, 1.35, .5, 1.1, dark[2], .125)
    w.box(3.0, 3.42, 4.6, .55, .13, frame, .3)
    for s in (4.36, 5.18):
        w.box(s, .55, .05, .14, .8, metal("8b8f8d"), .12)
    # Second-story show windows in three groups.
    for s in (.78, 2.84, 5.06, n-.78):
        w.box(s, 4.68, .15, .13, 2.78, frame, .1)
    for s in (1.81, 3.95, 6.1):
        w.box(s, 4.8, .06, .1, 2.5, frame, .09)
    for z in (4.68, 6.55, 7.28):
        w.box(n/2, z, n-1.44, .12, .1, frame, .1)


def sash_bars(w, s, z, width, height):
    for x in (s-width/2+.04, s+width/2-.04):
        w.panel(x, z, .08, height, sash, .115)
    w.box(s, z+height*.5, width, .06, .08, sash, .12)
    w.panel(s, z, width, .09, sash, .115)


def splay(m, w, s, z, half, h, out):
    """Flat arch: a stone lintel wider at its top, with a taller keystone."""
    m.quad(w.pt(s-half, z, out), w.pt(s+half, z, out),
           w.pt(s+half+.14, z+h, out), w.pt(s-half-.14, z+h, out), stone)
    if m.detail:
        m.quad(w.pt(s-.13, z-.05, out+.07), w.pt(s+.13, z-.05, out+.07),
               w.pt(s+.21, z+h+.12, out+.07), w.pt(s-.21, z+h+.12, out+.07),
               "e4ddcd")


def keyed(m, w, s, z, width, height):
    """Projecting jamb blocks alternating long and short."""
    n = max(4, round(height/.36))
    for i in range(n):
        reach = .27 if i % 2 == 0 else .13
        for side in (-1, 1):
            w.box(s+side*(width/2+reach/2), z+i*height/n, reach, .13,
                  height/n-.025, stone, .065)


def upper(m, w):
    width = 1.24
    n = w.length
    for floor, sill, h in ((3, 8.8, 2.4), (4, 12.25, 2.0), (5, 15.35, 1.85)):
        for bay, s in enumerate(BAYS):
            tint = pane(floor, bay)
            if floor == 3:
                w.arch(s, sill, width+.34, h+.17, stone, .045, 10 if m.detail else 5)
                w.arch(s, sill, width, h, tint, .085, 10 if m.detail else 5)
                if m.detail:
                    keyed(m, w, s, sill, width, h-width/2)
                    w.box(s, sill+h-.1, .26, .3, .48, stone, .15)
                    w.box(s, sill+h+.25, .34, .36, .13, stone, .18)
                    w.box(s, sill+h-width/2, width, .07, .09, sash, .12)
            else:
                w.panel(s, sill, width+.26, h, stone, .045)
                w.panel(s, sill, width, h, tint, .085)
                splay(m, w, s, sill+h, width/2+.13, .36, .07)
                if m.detail:
                    keyed(m, w, s, sill, width, h)
            if m.detail:
                sash_bars(w, s, sill, width, h-(width/2 if floor == 3 else 0))
                for side in (-1, 1):
                    w.box(s+side*.62, sill-.4, .17, .2, .25, stone, .1)
            w.box(s, sill-.15, width+.44, .28, .15, stone, .14)
    for z, h in ((11.52, .2), (14.72, .16), (17.92, .26)):
        w.box(n/2, z, n-.02, .2, h, stone, .1)

    # Limestone quoins turn the exposed southwest corner above No. 21.
    if m.detail:
        count, lift = 23, (17.9-BASE)/23
        for i in range(count):
            z, long = BASE+i*lift, i % 2 == 0
            a, d = (.5, .32) if long else (.32, .5)
            m.box(W+a/2-.05, S+d/2-.07, z, a, d, lift-.035, stone)
            m.box(E-a/2, S+.1, z, a, .34, lift-.035, stone)
    else:
        w.panel(.25, BASE, .5, 9.9, stone, .05)
        w.panel(n-.25, BASE, .5, 9.9, stone, .05)
        m.wall((W, S+.5), (W, S)).panel(.25, BASE, .5, 9.9, stone, .05)


def parapet(m, w):
    """The later brick parapet, stepped up around one open oculus."""
    n, mid, t = w.length, w.length/2, .36
    top, crown = 19.5, 20.05
    half, r, cz = .85, .43, 19.22
    for s, length in ((mid-half)/2, mid-half), ((n+mid+half)/2, mid-half):
        w.box(s, ROOF, length, t, top-ROOF, buff, -t/2)
        w.box(s, top, length+.02, t+.14, .12, coping, -t/2)
    w.box(mid, crown, half*2+.16, t+.16, .14, coping, -t/2)
    if not m.detail:
        w.box(mid, ROOF, half*2, t, crown-ROOF, buff, -t/2)
        for k in range(8):
            m.tri(w.pt(mid, cz, .04),
                  w.pt(mid+r*cos(tau*k/8), cz+r*sin(tau*k/8), .04),
                  w.pt(mid+r*cos(tau*(k+1)/8), cz+r*sin(tau*(k+1)/8), .04),
                  "6f6252")
        return

    # Square panel with a real round opening through it.
    steps = 16

    def rim(k):
        c, s = cos(tau*k/steps), sin(tau*k/steps)
        q = max(abs(c), abs(s))
        u, v = c/q, s/q
        z = cz + v*((crown-cz) if v > 0 else (cz-ROOF))
        return (mid+r*c, cz+r*s), (mid+half*u, z)
    for k in range(steps):
        (a, b), (c, d) = rim(k), rim(k+1)
        m.quad(w.pt(*a), w.pt(*b), w.pt(*d), w.pt(*c), buff)
        m.quad(w.pt(*b, -t), w.pt(*a, -t), w.pt(*c, -t), w.pt(*d, -t), buff)
        m.quad(w.pt(*a, 0), w.pt(*c, 0), w.pt(*c, -t), w.pt(*a, -t), buff)
        # Brick ring around the opening.
        def ring(p):
            x, z = p
            return mid+(x-mid)*1.24, cz+(z-cz)*1.24
        m.quad(w.pt(*a, .045), w.pt(*ring(a), .045), w.pt(*ring(c), .045),
               w.pt(*c, .045), front)
    for side in (-1, 1):
        x = mid+side*half
        a, b = w.pt(x, top, 0), w.pt(x, top, -t)
        c, d = w.pt(x, crown, -t), w.pt(x, crown, 0)
        if side == 1:
            m.quad(a, b, c, d, buff)
        else:
            m.quad(b, a, d, c, buff)
    # Simple crossed brick grille.
    for offset in (-.15, .15):
        length = 2*(r*r-offset*offset)**.5
        w.box(mid+offset, cz-length/2, .075, .12, length, buff, -.16)
        w.box(mid, cz+offset-.0375, length, .1, .075, buff, -.16)
    # Shallow raised panels and a coursed foot on either side.
    for s in (1.55, n-1.55):
        w.box(s, 18.72, 2.2, .1, .5, front, .02)
    w.box(mid, ROOF-.02, n-.04, .12, .13, buff, .03)


def rear(m):
    walls = [(m.wall((NOTCH_X, N), (W, N)), (1.35, 3.72)),
             (m.wall((NOTCH_X, NOTCH_Y), (NOTCH_X, N)), (2.2, 5.3)),
             (m.wall((E, NOTCH_Y), (NOTCH_X, NOTCH_Y)), (1.42,))]
    for k, (w, bays) in enumerate(walls):
        for floor, z in enumerate((1.1, 4.9, 8.7, 12.15, 15.3)):
            for i, s in enumerate(bays):
                on = k == 0 and (floor, i) in REAR_LIT
                w.panel(s, z, 1.02, 1.8, window("8d7a5c") if on
                        else dark[(floor+i+k) % 3], .05)
                if m.detail:
                    w.box(s, z-.13, 1.25, .16, .13, stone, .08)
                    w.box(s, z+1.8, 1.25, .08, .2, stone, .04)
                    w.box(s, z+.88, 1.02, .05, .07, sash, .06)


def roof(m, ring):
    # Low coping along the party and court walls, clear of the street parapet.
    edge = [(W, S+.36), (W, N), (NOTCH_X, N), (NOTCH_X, NOTCH_Y),
            (E, NOTCH_Y), (E, S+.36)]
    inner = [(W+.28, S+.36), (W+.28, N-.28), (NOTCH_X-.28, N-.28),
             (NOTCH_X-.28, NOTCH_Y-.28), (E-.28, NOTCH_Y-.28), (E-.28, S+.36)]
    top = ROOF+.38
    for a, b, c, d in zip(edge, edge[1:], inner, inner[1:]):
        m.quad((*b, ROOF), (*a, ROOF), (*a, top), (*b, top), party)
        m.quad((*c, ROOF), (*d, ROOF), (*d, top), (*c, top), party)
        m.quad((*a, top), (*c, top), (*d, top), (*b, top), coping)

    # Stair bulkhead with its pale skylight, along the east side.
    m.box(2.0, -2.9, ROOF, 2.3, 5.3, 2.35, "6c6a66", top="858986", bottom=False)
    m.box(2.2, -2.8, ROOF+2.35, 1.1, 1.9, .28, glass("8fa3a8"), bottom=False)
    # Flues on the east wall, beyond the bulkhead.
    for y in (1.6, 4.3):
        m.box(E-.48, y, ROOF, .9, 1.35, 1.75, party, top="4c4642", bottom=False)
        if m.detail:
            m.box(E-.48, y, ROOF+1.6, 1.0, 1.47, .16, coping)
            for dy in (-.32, .32):
                m.column(E-.48, y+dy, ROOF+1.76, .15, .42, "8d5b43", 8, cap="37302c")
    m.box(1.5, -8.1, ROOF, 1.2, 1.7, .55, "8b9190", bottom=False)
    m.box(-2.15, -.1, ROOF+.12, .7, 1.45, .75, "d2d5d3", bottom=False)
    if m.detail:
        for y in (-7.9, -5.5, NOTCH_Y-.05):
            m.box((W+NOTCH_X)/2-.4, y, ROOF, 4.0, .14, .07, "8b908f", bottom=False)
        door = m.wall((.85, .4-.65), (.85, -1.55))
        door.panel(.62, ROOF+.12, .9, 1.95, metal("54595a"), .03)
        for y in (-.5, .3):
            m.box(-2.15, y, ROOF, .8, .1, .12, frame)
        m.beam((-1.8, .45, ROOF+.1), (.85, .45, ROOF+.1), .045, "a9adab", 4)
        m.column(-2.7, 9.4, ROOF, .13, .75, metal("8d9493"), 8)
        m.column(-.4, 11.6, ROOF, .22, .5, metal("8d9493"), 8)


def build(m):
    ring = [(W, S), (E, S), (E, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, N), (W, N)]
    for i, wall in enumerate(m.walls(ring)):
        wall.panel(wall.length/2, 0, wall.length, ROOF, front if i == 0 else party, 0)
    m.cap(ring, ROOF, membrane)
    street = m.wall((W, S), (E, S))
    base(m, street)
    upper(m, street)
    parapet(m, street)
    rear(m)
    roof(m, ring)
    # Old flue scar and a patched render field on the exposed west wall.
    west = m.wall((W, N), (W, S))
    west.panel(22.5, 12, 1.25, ROOF-12, brick("775f52"), .025)
    west.panel(19.8, 12, 3.6, ROOF-12.5, stucco, .025)
    m.light(*street.pt(6.03, 3.2, .75), 3.2, "ffc27c", m.detail)
