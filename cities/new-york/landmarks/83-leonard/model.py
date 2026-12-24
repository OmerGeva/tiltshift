"""83 Leonard Street, a five-story marble loft of 1860-65 in Tribeca."""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="83 Leonard Street", at=[-74.0047886, 40.7174618], angle=-30.82,
             group="building", view=[0, -14, 13, 20.35, 36, 48],
             anchor=[0, -8, 27], detail=58,
             replace=[[0, 1, 4.6, 24]])

MARBLE = ashlar("b9b0a1")
TRIM = "c9c0b0"
SHADE = "958c7f"
IRON = "d9d0b4"          # painted storefront
INFILL = brick("8a5646")
PAINTED = brick("d3cbae")
BACK = brick("8d6a58")
CORNICE = metal("5d554c")
DARK = metal("4a443d")
SASH = metal("2e2f30")
MEMBRANE = "cdcac1"
COPING = "aaa498"
PANES = ("3f5058", "4a5c63", "35454d")

# Local metres: X runs west to east along Leonard Street, Y towards the rear.
W, S = -3.6, -15.0
WIDTH, REAR = 7.59, 30.2
END, PIER = .62, .50
BAY = (WIDTH-2*END-2*PIER)/3
CENTRES = [END+BAY/2+i*(BAY+PIER) for i in range(3)]
DEEP = .34               # window wall behind the marble piers


def at(t, s):
    return (W+t, S+s)


def east(s):
    """The lot narrows towards the rear."""
    return 7.59-1.19*s/24.19


def roof(s):
    return 22.85-.65*s/REAR


def arch(m, wall, s, spring, top, half, paint, out=0, back=-DEEP, soffit=SHADE):
    """Fill between a round opening and a level line, with its soffit."""
    n = 10 if m.detail else 4
    pts = [(s-half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, y) in zip(pts, pts[1:]):
        m.quad(wall.pt(a, z, out), wall.pt(b, y, out), wall.pt(b, top, out),
               wall.pt(a, top, out), paint)
        if m.detail:
            m.quad(wall.pt(a, z, back), wall.pt(b, y, back), wall.pt(b, y, out),
                   wall.pt(a, z, out), soffit)


def ribbon(m, wall, s, spring, r, width, paint, out, n=10):
    """A raised archivolt."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        q = [wall.pt(s-k*cos(t), spring+k*sin(t), out)
             for k, t in ((r, a), (r, b), (r+width, b), (r+width, a))]
        m.quad(*q, paint)


def sash(m, wall, s, z, h, half, paint, arched):
    out = -DEEP+.05
    if arched:
        wall.arch(s, z, 2*half, h, paint, out, 10 if m.detail else 5)
    else:
        wall.panel(s, z, 2*half, h, paint, out)
    if not m.detail:
        return
    rect = h-half if arched else h
    wall.panel(s, z, .13, h-(.03 if arched else 0), SASH, out+.06)
    for d in (-1, 1):
        wall.panel(s+d*(half-.05), z, .1, rect, SASH, out+.06)
    wall.panel(s, z+h*.47, 2*half, .09, SASH, out+.09)
    wall.panel(s, z, 2*half, .1, SASH, out+.09)
    if arched:
        # The timber head makes a pair of small round lights.
        ribbon(m, wall, s, z+rect, half-.1, .1, SASH, out+.06)
        for d in (-1, 1):
            ribbon(m, wall, s+d*half*.5, z+rect, half*.5-.07, .07, SASH, out+.09, 6)


def fluted_panel(m, wall, s, z, h):
    """Marble spandrel with a row of little round-headed flutes."""
    wall.box(s, z, BAY, .2, h, MARBLE, -DEEP+.1)
    if m.detail:
        wall.box(s, z+h-.13, BAY, .3, .13, TRIM, -DEEP+.15)
        wall.box(s, z, BAY, .28, .1, TRIM, -DEEP+.14)
        for i in range(6):
            wall.arch(s+(i-2.5)*BAY/6.4, z+.18, .15, h-.4, SHADE, -DEEP+.235, 4)


def arcade(m, wall, floor, z, middle, sill, spring, top):
    """Two floors tied together by tall piers and round arches."""
    half = BAY/2
    xs = [END/2] + [(a+b)/2 for a, b in zip(CENTRES, CENTRES[1:])] + [WIDTH-END/2]
    for i, s in enumerate(xs):
        w = END if i in (0, 3) else PIER
        wall.box(s, z, w, DEEP, top-z, MARBLE, -DEEP/2, top=False)
        wall.box(s, z, w+.08, .3, .86, TRIM, .02)          # pedestal
        wall.box(s, spring-.17, w+.1, .24, .17, TRIM, .01)  # impost
        if m.detail:
            wall.panel(s, z+.2, w*.46, .46, SHADE, .21)
            wall.box(s, z+.86, w+.02, .2, .13, TRIM, .02)
            for y, h in ((z+1.2, middle-z-1.35), (middle+.1, spring-middle-.5)):
                wall.panel(s, y, w*.44, h, SHADE, .035)
                wall.panel(s, y+.07, w*.28, h-.14, MARBLE, .06)
    for i, s in enumerate(CENTRES):
        arch(m, wall, s, spring, top, half, MARBLE)
        if i == 2:
            # The east bay is bricked up on every upper floor.
            wall.panel(s, z, BAY, middle-z, INFILL, -.17)
            wall.arch(s, sill, BAY, spring+half-sill, INFILL, -.17,
                      10 if m.detail else 5)
        else:
            for k, (y, h, arched) in enumerate(((z+.12, middle-z-.12, False),
                                                (sill, spring+half-sill, True))):
                key = (floor+k, i)
                paint = (warm("8b8a78") if key in ((3, 0), (4, 1)) else
                         window("87949a") if key == (5, 1) else
                         glass(PANES[(3*i+floor+k) % 3]))
                sash(m, wall, s, y, h, half, paint, arched)
        fluted_panel(m, wall, s, middle, sill-middle)
        if m.detail:
            ribbon(m, wall, s, spring, half+.015, .17, TRIM, .05)
            wall.box(s, spring+half-.05, .24, .2, .34, TRIM, .06)


def storefront(m, wall):
    top, spring = 5.02, 3.68
    half = BAY/2
    r = half-.12
    xs = [END/2] + [(a+b)/2 for a, b in zip(CENTRES, CENTRES[1:])] + [WIDTH-END/2]
    for i, s in enumerate(xs):
        wall.box(s, 0, PIER+.12 if i in (0, 3) else PIER, DEEP-.1, top, IRON,
                 -DEEP/2-.05, top=False)
        x, y = wall.xy(s, -.02)
        wall.box(s, 0, .56, .42, .62, IRON, 0)
        m.column(x, y, .62, .2, top-.8, IRON, 12 if m.detail else 6, upper=.175, cap=False)
        wall.box(s, top-.18, .46, .42, .18, IRON, 0)
        if m.detail:
            wall.panel(s, .15, .34, .32, "b5ac92", .25)
            for a in range(5):
                q = pi*(a+1)/6
                m.beam((x-.205*cos(q), y-.205*sin(q), .8),
                       (x-.18*cos(q), y-.18*sin(q), top-.32), .014, "b5ac92", 3)
    for i, s in enumerate(CENTRES):
        for d in (-1, 1):
            wall.box(s+d*(half-.06), 0, .12, .2, spring, IRON, -.18)
        # Flat fill between the column line and the inset iron arch.
        arch(m, wall, s, spring, top, r, IRON, -.1)
        for d in (-1, 1):
            wall.panel(s+d*(half-.06), spring, .12, top-spring, IRON, -.1)
        if i == 2:
            # Painted brick above a roll-down shutter.
            wall.arch(s, 2.5, 2*r, spring+r-2.5, PAINTED, -.22, 10 if m.detail else 5)
            wall.box(s, 2.38, 2*r, .3, .34, "c2b894", -.16)
            wall.panel(s, .12, 2*r, 2.26, DARK, -.24)
            if m.detail:
                for k in range(8):
                    wall.panel(s, .3+k*.26, 2*r, .045, "6a6359", -.205)
        else:
            pane = glass("303d42") if i else warm("a08e6c")
            wall.arch(s, .14, 2*r, spring+r-.14, glass("303d42"), -DEEP+.05,
                      10 if m.detail else 5)
            if not i:
                wall.panel(s, .95, 2*r-.3, 1.85, pane, -DEEP+.1)
            if m.detail:
                for z in ((.14, .86, 2.88, spring-.05) if not i else (.14, 2.45, spring-.05)):
                    wall.panel(s, z, 2*r, .13, DARK, -DEEP+.14)
                if not i:
                    wall.panel(s, .27, 2*r, .59, DARK, -DEEP+.11)
                for d in ((-1, 1) if not i else (-1, 0, 1)):
                    wall.panel(s+d*(r-.05), .14, .1, (spring if d else 2.45)-.14, DARK, -DEEP+.14)
        if m.detail:
            ribbon(m, wall, s, spring, r, .1, "c5bb9e", -.06)
            wall.box(s, spring+r-.03, .2, .16, .3, IRON, -.06)
    # Stepped iron vault at the building line.
    wall.box(WIDTH/2, 0, WIDTH-.1, .95, .12, metal("67645e"), .48)
    if m.detail:
        wall.box(WIDTH/2, .12, WIDTH-.1, .4, .12, metal("77736b"), .4)


def entablature(m, wall):
    base = 21.75
    wall.box(WIDTH/2, base, WIDTH, .55, 1.62, CORNICE, -.225)
    wall.box(WIDTH/2, base, WIDTH, .22, .2, CORNICE, .13)
    wall.box(WIDTH/2, base+1.62, WIDTH, 1.42, .2, CORNICE, .2)
    wall.box(WIDTH/2, base+1.82, WIDTH, 1.6, .53, CORNICE, .3, top=COPING)
    for i in range(4):
        s = .24+i*(WIDTH-.48)/3
        wall.box(s, base+.1, .34, .52, 1.52, CORNICE, .3)
        if m.detail:
            wall.box(s, base+1.0, .4, .7, .62, CORNICE, .36)
            wall.panel(s, base+.3, .16, .55, "443d37", .59)
    for i in range(3):
        s = .24+(i+.5)*(WIDTH-.48)/3
        wall.panel(s, base+.42, 1.72, .66, "3f3934", .09)
        if m.detail:
            wall.panel(s, base+.53, 1.46, .44, "655c52", .13)
            for j in range(6):
                wall.box(s+(j-2.5)*.3, base+1.36, .15, .34, .24, CORNICE, .2)


def build(m):
    def solid(ring, top, wall, cap):
        """Vertical sides meeting one sloping roof plane."""
        pts = [(*at(t, s), top(s)) for t, s in ring]
        for a, b in zip(pts, pts[1:]+pts[:1]):
            m.quad((a[0], a[1], 0), (b[0], b[1], 0), b, a, wall)
        for i in range(1, len(pts)-1):
            m.tri(pts[0], pts[i], pts[i+1], cap)

    solid([(0, DEEP), (east(DEEP), DEEP), (east(REAR), REAR), (0, REAR)],
          roof, BACK, MEMBRANE)
    # One-story rear extension, narrower than the lot.
    solid([(0, REAR), (4.95, REAR), (4.95, 35.33), (0, 35.33)],
          lambda s: 5.5-.26*(s-REAR), BACK, "77746e")

    front = m.wall(at(0, 0), at(WIDTH, 0))
    storefront(m, front)
    front.box(WIDTH/2, 5.02, WIDTH, .5, .3, IRON, -.1)
    front.box(WIDTH/2, 5.32, WIDTH, .74, .16, IRON, .03, top=TRIM)
    arcade(m, front, 2, 5.48, 8.8, 9.75, 12.05, 13.3)
    front.box(WIDTH/2, 13.3, WIDTH, .55, .2, SHADE, -.02)
    front.box(WIDTH/2, 13.5, WIDTH, .82, .2, CORNICE, .1)
    if m.detail:
        for i in range(19):
            front.box((i+.5)*WIDTH/19, 13.33, .16, .2, .17, CORNICE, .33)
    arcade(m, front, 4, 13.7, 16.95, 17.85, 20.35, 21.75)
    entablature(m, front)

    # Party parapets step above a pale membrane that falls to the rear.
    for a, b in ((at(0, REAR), at(0, .5)), (at(east(.5), .5), at(east(REAR), REAR))):
        w = m.wall(a, b)
        w.box(w.length/2, 22.1, w.length, .28, 1.4, BACK, -.21, top=COPING)
    m.box(*at(east(REAR)/2, REAR-.12), 22.1, east(REAR)-.6, .22, .36, COPING, bottom=False)
    if m.detail:
        for s in (10.2, 19.6):
            m.quad(*[(*at(t, y), roof(y)+.035) for t, y in
                     ((.3, s), (east(s)-.3, s), (east(s)-.3, s+.12), (.3, s+.12))], "b8b5ac")

    # Brick shaft at the southeast corner.
    m.box(*at(6.3, 1.75), 22.6, 2.35, 1.9, 3.6, brick("a87f66"), top="ddd3bd", bottom=False)
    if m.detail:
        m.box(*at(6.3, 1.75), 26.2, 2.47, 2.02, .14, COPING, bottom=False)
        m.box(*at(6.3, 1.75), 26.34, .42, .42, .3, metal("4e4c48"), bottom=False)

    # Raking stair bulkhead near the rear, rising north along the party wall.
    a, b, lo, hi = 4.55, 5.9, 23.5, 28.9
    p = [at(a, lo), at(b, lo), at(b, hi), at(a, hi)]
    zs = (23.35, 23.35, 25.45, 25.45)
    q = [(*k, z) for k, z in zip(p, zs)]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*p[i], 22.15), (*p[j], 22.15), q[j], q[i], "c6c1b5")
    m.quad(*q, "e6e3da")
    rear_bulkhead = m.wall(p[2], p[3])
    rear_bulkhead.panel(.7, 22.4, .85, 2.05, DARK, .04)

    # Rear elevation is plain brick. Openings here are estimated.
    back = m.wall(at(east(REAR), REAR), at(0, REAR))
    for floor, z in enumerate((6.6, 10.5, 14.5, 18.4)):
        for i in range(3):
            s = back.length*(i+.5)/3
            lit = (floor, i) in ((0, 1), (2, 2))
            back.panel(s, z, 1.1, 2.15, warm("88826f") if lit else glass(PANES[(floor+i) % 3]), .06)
            if m.detail:
                back.box(s, z-.16, 1.34, .24, .16, SHADE, .08)
                back.box(s, z+2.15, 1.34, .16, .22, SHADE, .05)
                back.panel(s, z+1.05, 1.1, .08, SASH, .1)
