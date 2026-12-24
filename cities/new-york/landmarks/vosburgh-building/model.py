"""A narrow painted Queen Anne showroom with an ogee gable on Fulton Street."""
from math import cos, sin, pi, tau
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="W. C. Vosburgh Building", at=[-73.98624349, 40.69077394],
             angle=-27.73, group="building", detail=48,
             view=[0, 9, 14.5, 20.0, 52, 160], anchor=[0, 11, 27.2],
             replace=[[0, 0, 5, 14]])

# Local +Y is the Fulton Street front. The plan is the surveyed 8.46 x 23.90 m.
W, SOUTH, NORTH = 4.21, -11.93, 11.68
ROOF, RIM, GABLE = 24.18, 25.0, 21.42
WHITE, CREAM, SHADE = "e9e5da", "f4f0e6", "cbc5b7"
SIDE = "dedacf"
MAROON = "74313a"
PANES = [glass(c) for c in ("2f3a42", "3a454c", "293239")]
LIGHT = window("e8bf86")
BAYS = (-1.82, 1.82)


def crest(u):
    """Top of the gable at distance u from its centre line."""
    if u <= .2:
        return 26.4
    if u <= 1.72:                                 # ogee between the inner piers
        t = (u-.2)/1.52
        return 26.05 - 2.0*(t-.115*sin(tau*t))
    t = min(1, (u-1.72)/1.76)                     # quarter-round shoulders
    return 22.5 + 1.42*(1-sin(pi*t/2))


def gable(m, w, mid):
    n = 7 if m.detail else 4
    half = [0, .2] + [.2+1.52*i/n for i in range(1, n+1)]
    half += [1.7201] + [1.72+1.76*i/n for i in range(1, n+1)]
    xs = [-u for u in half[:0:-1]] + half
    front, back = .2, -.18
    for a, b in zip(xs, xs[1:]):
        za, zb = crest(abs(a)), crest(abs(b))
        if b-a > .001:
            m.quad(w.pt(mid+a, GABLE, front), w.pt(mid+b, GABLE, front),
                   w.pt(mid+b, zb, front), w.pt(mid+a, za, front), WHITE)
            m.quad(w.pt(mid+b, GABLE, back), w.pt(mid+a, GABLE, back),
                   w.pt(mid+a, za, back), w.pt(mid+b, zb, back), SIDE)
        m.quad(w.pt(mid+a, za, front), w.pt(mid+b, zb, front),
               w.pt(mid+b, zb, back), w.pt(mid+a, za, back), CREAM)
        if m.detail and .2 <= min(abs(a), abs(b)) and b-a > .001:
            m.beam(w.pt(mid+a, za-.05, .24), w.pt(mid+b, zb-.05, .24), .085, CREAM, 4)


def field(m, w, mid, sign, a, b, low):
    """A darker terracotta ground, inset from the curved gable edge."""
    n = 5
    for i in range(n):
        u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        p, q = max(low, crest(u)-.2), max(low, crest(v)-.2)
        if sign < 0:
            u, v, p, q = -v, -u, q, p
        m.quad(w.pt(mid+u, low, .215), w.pt(mid+v, low, .215),
               w.pt(mid+v, q, .215), w.pt(mid+u, p, .215), "b9b2a4")


def scroll(m, w, s, z, r, sign, tint=SHADE):
    """Simplified foliage: one open curl, with three leaves around it."""
    path = [w.pt(s+sign*r*(1-.12*i)*cos(.9*i), z+r*(1-.12*i)*sin(.9*i), .25)
            for i in range(7)]
    m.rail(path, .05, tint, 3)
    for a in (.7, 2.5, 4.4):
        x, y = s+sign*r*1.25*cos(a), z+r*1.25*sin(a)
        m.beam(w.pt(x, y, .23), w.pt(x+sign*.16*cos(a+.7), y+.16*sin(a+.7), .25),
               .08, tint, 3, .02)


def frieze(m, w, s, z, width):
    """A shallow leaf band between storeys."""
    w.panel(s, z, width, .36, SHADE, .06)
    if m.detail:
        n = round(width/.29)
        for i in range(n):
            x = s-width/2+width*(i+.5)/n
            m.quad(w.pt(x-.1, z+.18, .1), w.pt(x, z+.05, .1),
                   w.pt(x+.1, z+.18, .1), w.pt(x, z+.31, .1), CREAM)


def broad(m, w, s, z, h, tone, lit):
    """Paired maroon sash beneath a transom, inside a deep ornamented border."""
    width = 2.55
    w.panel(s, z, width, h, MAROON, .04)
    for i, x in enumerate((s-.61, s+.61)):
        pane = LIGHT if lit == i else PANES[(tone+i) % 3]
        w.panel(x, z+.1, 1.02, h*.71, pane, .07)
        w.panel(x, z+h*.80, 1.02, h*.15, PANES[(tone+2) % 3], .07)
        if m.detail:
            for k in (.25, .48):
                w.panel(x, z+h*k, 1.02, .055, MAROON, .1)
    if not m.detail:
        return
    w.box(s, z, .15, .13, h*.76, MAROON, .1)
    for sign in (-1, 1):
        w.box(s+sign*(width/2+.14), z-.04, .28, .27, h+.32, CREAM, .1)
        for k in range(7):
            w.panel(s+sign*(width/2+.14), z+.12+k*h/7, .13, .2, SHADE, .25)
    w.box(s, z+h, width, .27, .28, CREAM, .1)
    for k in range(8):
        w.panel(s-width/2+(k+.5)*width/8, z+h+.08, .2, .12, SHADE, .25)
    w.box(s, z-.13, width+.6, .4, .13, CREAM, .17)


def arches(m, w, s, z, tone, lit):
    for i, x in enumerate((s-.72, s+.72)):
        n = 8 if m.detail else 4
        w.arch(x, z, 1.24, 2.32, CREAM, .05, n)
        w.arch(x, z, 1.02, 2.18, MAROON, .08, n)
        w.arch(x, z+.08, .84, 2.0, LIGHT if lit == i else PANES[(tone+i) % 3], .11, n)
        if m.detail:
            w.panel(x, z+1.02, .84, .07, MAROON, .14)
            c = z+2.18-.51
            hood = [w.pt(x+.65*cos(pi*k/8), c+.65*sin(pi*k/8), .15) for k in range(9)]
            m.rail(hood, .085, CREAM, 4)
            for k in range(1, 8):                 # radiating acanthus leaves
                a = pi*k/8
                w_in, w_out = .56, .68
                m.beam(w.pt(x+w_in*cos(a), c+w_in*sin(a), .2),
                       w.pt(x+w_out*cos(a), c+w_out*sin(a), .24), .04, SHADE, 3)
    if m.detail:
        for x in (s-1.44, s, s+1.44):             # colonnettes and capitals
            m.column(*w.xy(x, .13), z, .075, 1.55, CREAM, 6, cap=False)
            w.box(x, z+1.5, .24, .25, .19, CREAM, .13)
            w.box(x, z-.02, .22, .23, .14, CREAM, .13)
        w.box(s, z-.15, 3.05, .3, .15, CREAM, .13)
        for k in range(9):                        # square terracotta tiles
            for j in range(2):
                w.panel(s-1.4+.35*k, z+2.48+.25*j, .21, .16, SHADE, .055)


def shopfront(m, w, mid):
    stone, frame = ashlar("bcb8af"), metal("4b5054")
    w.panel(mid, 0, 2*W-.16, 5.35, stone, .03)
    w.panel(mid, .3, 6.7, 3.45, frame, .07)
    for i in range(5):
        x = mid-2.64+1.32*i
        w.panel(x, .5 if i != 3 else .12, 1.17, 2.48 if i != 3 else 2.86,
                window("c9b189") if i in (1, 4) else glass("384a52"), .11)
        w.panel(x, 3.1, 1.17, .5, glass("425159"), .11)
    w.box(mid, 4.0, 7.15, .24, 1.05, metal("54595b"), .15)     # blank sign band
    if m.detail:
        w.box(mid+1.32, 1.15, .06, .12, .75, metal("aeb5b6"), .19)
        for x in (mid-3.75, mid+3.75):
            w.box(x, 0, .62, .2, 3.9, stone, .12)
        w.box(mid, 5.3, 2*W, .28, .14, SHADE, .12)
        for z in (6.65, 8.0):
            w.panel(mid, z, 2*W-.2, .035, SHADE, .035)


def front(m):
    w = m.wall((W, NORTH), (-W, NORTH))
    mid = W
    shopfront(m, w, mid)
    # Projecting ledge above the later plain wall that covers the second floor.
    w.box(mid, 9.28, 2*W, .46, .2, CREAM, .2)
    for level, (z, h) in enumerate(((10.22, 2.55), (14.08, 2.55))):
        for i, x in enumerate(BAYS):
            broad(m, w, mid+x, z, h, level+i, 1 if (level, i) == (1, 0) else -1)
        for x in BAYS:
            frieze(m, w, mid+x, z+h+.45, 3.0)
        w.box(mid, z+h+.88, 2*W-1.0, .33, .15, CREAM, .15)
    for i, x in enumerate(BAYS):
        arches(m, w, mid+x, 18.0, i+1, 0 if i else -1)
    w.box(mid, GABLE-.24, 2*W-.75, .56, .24, CREAM, .25)

    for x in (-3.55, 0, 3.55):                   # full height piers
        w.box(mid+x, 9.48, .34, .32, GABLE-9.72, WHITE, .16)
        if m.detail:
            for z in (12.92, 16.78, 20.4):
                w.box(mid+x, z, .46, .44, .32, CREAM, .19)
                w.box(mid+x, z+.32, .54, .5, .1, CREAM, .21)
    if m.detail:
        for x in (-3.98, 3.98):                  # rock-faced side strips
            for j in range(20):
                w.box(mid+x, 9.55+j*.59, .43, .12 if j % 2 else .2, .52,
                      WHITE if j % 3 else CREAM, .05)

    gable(m, w, mid)
    for i, x in enumerate((-.88, .88)):
        w.panel(mid+x, 21.55, .98, 1.5, MAROON, .23)
        w.panel(mid+x, 21.63, .8, 1.34, PANES[i], .26)
        if m.detail:
            for k in (.42, .86):
                w.panel(mid+x, 21.63+k, .8, .05, MAROON, .285)
            for sign in (-1, 1):
                w.box(mid+x+sign*.57, 21.5, .15, .16, 1.72, CREAM, .27)
            w.box(mid+x, 23.05, 1.0, .16, .17, CREAM, .27)
    w.box(mid, GABLE, .25, .24, 4.98, CREAM, .27)
    w.box(mid, 26.4, .55, .5, .17, CREAM, .1)
    for sign in (-1, 1):
        w.box(mid+sign*1.72, GABLE, .27, .24, 2.6, CREAM, .27)
        w.box(mid+sign*3.55, GABLE, .3, .34, 1.25, CREAM, .2)
        if m.detail:
            w.box(mid+sign*1.72, 24.02, .4, .4, .13, CREAM, .25)
            w.box(mid+sign*3.55, 22.67, .42, .44, .11, CREAM, .2)
            field(m, w, mid, sign, 1.95, 3.3, 21.52)
            field(m, w, mid, sign, .2, 1.52, 23.34)
            for u, z, r in ((2.28, 22.55, .24), (2.4, 21.93, .27), (2.98, 21.95, .2),
                            (.48, 24.55, .19), (.52, 23.86, .28), (1.13, 23.67, .18)):
                scroll(m, w, mid+sign*u, z, r, sign if u > 1.7 else -sign, CREAM)
            m.column(*w.xy(mid+sign*1.72, .32), 20.92, .08, .28, CREAM, 6, .2)
    if m.detail:                                 # abstract keystone and side volutes
        w.box(mid, 20.72, .38, .3, .68, CREAM, .43)
        for sign in (-1, 1):
            scroll(m, w, mid+sign*.42, 21.0, .2, sign)


def shell(m):
    plan = [(-W, SOUTH), (W, SOUTH), (W, NORTH), (-W, NORTH)]
    sides = m.walls(plan)
    for i, w in enumerate(sides):
        top = {0: 24.5, 2: RIM}.get(i, RIM)
        tint = {0: brick("a59683"), 2: WHITE}.get(i, SIDE)
        w.panel(w.length/2, -1, w.length, top+1, tint, 0)
    m.quad((-W, SOUTH, ROOF), (W, SOUTH, ROOF), (W, NORTH, ROOF), (-W, NORTH, ROOF), "50565a")
    # Coping and the inside faces of the parapets.
    t = .3
    for sign in (-1, 1):
        x = sign*(W-t/2)
        m.box(x, (SOUTH+NORTH)/2, ROOF, t, NORTH-SOUTH, RIM-ROOF, SIDE,
              top="d9d8d0", bottom=False)
    m.box(0, SOUTH+.13, ROOF, 2*(W-t), .26, .32, "8e8e88", top="c0c1bc", bottom=False)
    m.box(0, NORTH-.16, ROOF, 2*(W-t), .32, RIM-ROOF, SIDE, top=CREAM, bottom=False)
    w = m.wall((W, NORTH), (-W, NORTH))
    w.box(W, RIM-.22, 2*W, .3, .22, CREAM, .12)

    # Rear openings are estimated, above the lower neighbouring roof.
    rear = sides[0]
    for j, z in enumerate((16.4, 20.2)):
        for i, s in enumerate((1.6, 4.2, 6.8)):
            rear.panel(s, z, 1.15, 1.9, PANES[(i+j) % 3], .05)
            if m.detail:
                rear.panel(s, z+.93, 1.15, .07, "77776f", .08)
                rear.box(s, z-.12, 1.4, .16, .12, "b7ad9c", .08)


def rooftop(m):
    # The city's equipment survey records three small units at these positions.
    for i, (x, y) in enumerate(((2.34, 3.62), (1.13, 4.11), (-.45, 3.66))):
        m.box(x, y, ROOF+.22, .95, 1.1, .86, metal("aab1b2"), top="8b9395", bottom=False)
        if m.detail:
            m.box(x, y, ROOF+.02, .75, 1.3, .2, "6a6d6c", bottom=False)
            m.column(x, y, ROOF+1.08, .36, .05, "3b4447", 10)
            for k in range(3):
                m.box(x, y, ROOF+.38+.2*k, .98, 1.13, .05, "7e8789", top=False, bottom=False)
    if m.detail:
        m.column(-2.9, 1.2, ROOF, .13, .55, "8a8f8f", 7)
        m.column(-2.7, -2.2, ROOF, .1, .45, "8a8f8f", 7)


def build(m):
    shell(m)
    front(m)
    rooftop(m)
