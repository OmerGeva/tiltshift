"""Capitol Center and its attached Congress Avenue row · Austin, Texas.

Local +X runs east along Tenth Street and +Y runs north up Congress.
Heights are laser survey levels less .7 m, the local grade at the middle.
"""
from art import brick, glass, metal, rectangle, standing_seam, warm
from architecture import mechanical

PLACE = dict(name="Capitol Center", at=[-97.7411963, 30.2712047], angle=-17.1,
             group="building", order=70, view=[0, 14, 25, 18.35, 57, 128],
             detail=67, replace=[[0, 0, 3, 3]], anchor=[0, 27.4, 66])

GRANITE, PALE, BROWN, DARK = "cdbeb4", "ddd0c5", "a27b6b", "8c6759"
PANE, ROOM, FRAME = glass("465260"), warm("6d6659"), "3b4146"
GREEN = metal("2f5550")
FLOORS, FIRST, RISE = 13, 12.2, 3.36
EAVE, RIDGE, MID = 58.25, 65.5, 27.4

# Two shallow V notches in each short end give the shaft its eight corners.
SHAFT = [(-21.55, 13.1), (23.8, 13.1), (23.8, 22.3), (22.5, 24.8), (23.8, 27.1),
         (22.5, 29.4), (23.8, 31.9), (23.8, 41.7), (-21.55, 41.7), (-21.55, 32),
         (-20.3, 30), (-21.5, 27.7), (-20.3, 25.3), (-21.55, 22.9)]


def occupied(face, floor, bay):
    """A few scattered rooms, identical in the near and far models."""
    return (face*37 + floor*floor*11 + bay*23 + floor*bay*7) % 13 < 2


def opening(m, w, s, z, width, height, pane, out=.05):
    w.panel(s, z, width, height, pane, out)
    if m.detail:
        w.panel(s, z+height*.31, width, .09, FRAME, out+.04)
        w.panel(s, z, .09, height, FRAME, out+.04)


def shaft(m):
    m.prism(SHAFT, 11.4, 55.6, GRANITE, cap="b3a59b")
    for k, w in enumerate(m.walls(SHAFT)):
        if w.length > 40:
            pitch = [4.92]*4 + [2.995]*2 + [4.92]*4
        elif w.length > 5:
            pitch = [w.length/2]*2
        else:
            pitch = [w.length]
        s = 0
        for j, p in enumerate(pitch):
            width = 3.2 if p > 4 else (2.05 if p > 2.9 else 1.72)
            for i in range(FLOORS):
                opening(m, w, s+p/2, FIRST+i*RISE+.62, width, 2.22,
                        ROOM if occupied(k, i, j) else PANE)
            s += p
        w.box(w.length/2, 55.6, w.length, .5, .7, PALE, -.25)
        if m.detail:
            for i in range(1, FLOORS):
                w.panel(w.length/2, FIRST+i*RISE+.1, w.length, .045, "aa9a90", .02)


def crown(m):
    """Pitched metal roof between stone gable margins, open over the plant."""
    def z(y):
        return RIDGE-(RIDGE-EAVE)*abs(y-MID)/10.95
    def slope(a, b, south, north, paint):
        m.quad((a, south, z(south)), (b, south, z(south)),
               (b, north, z(north)), (a, north, z(north)), paint)
    west, east, south, north = -20.1, 22.3, MID-10.95, MID+10.95
    m.quad((west, south, 55.6), (east, south, 55.6), (east, south, EAVE), (west, south, EAVE), "c08f74")
    m.quad((east, north, 55.6), (west, north, 55.6), (west, north, EAVE), (east, north, EAVE), "c08f74")
    for x, a, b in ((east, south, north), (west, north, south)):
        m.quad((x, a, 55.6), (x, b, 55.6), (x, b, EAVE), (x, a, EAVE), GRANITE)
        m.tri((x, a, EAVE), (x, b, EAVE), (x, MID, RIDGE), GRANITE)
    green, stone = standing_seam("627d75"), "cbbfb5"
    x0, x1, y0, y1, floor = -1.8, 13.4, 23.9, 30.9, 59.4
    for a, b, paint in ((west, west+2.6, stone), (west+2.6, x0, green),
                        (x1, east-2.6, green), (east-2.6, east, stone)):
        slope(a, b, south, MID, paint)
        slope(a, b, MID, north, paint)
    slope(x0, x1, south, y0, green)
    slope(x0, x1, y1, north, green)
    dark = "4a5553"
    m.quad((x0, y0, floor), (x1, y0, floor), (x1, y1, floor), (x0, y1, floor), "59615f")
    m.quad((x1, y0, floor), (x0, y0, floor), (x0, y0, z(y0)), (x1, y0, z(y0)), dark)
    m.quad((x0, y1, floor), (x1, y1, floor), (x1, y1, z(y1)), (x0, y1, z(y1)), dark)
    for x, a, b in ((x0, y0, y1), (x1, y1, y0)):
        m.quad((x, a, floor), (x, b, floor), (x, b, z(b)), (x, a, z(a)), dark)
        m.tri((x, a, z(a)), (x, b, z(b)), (x, MID, RIDGE), dark)
    for x, w in ((2.2, 5), (9, 5.4)):
        m.box(x, 27.3, floor, w, 4.2, 3.5, "8b9490", bottom=False)
    if m.detail:
        for i in range(7):
            y = y0+.5+i
            m.box(5.8, y, z(y)-.3, 15.2, .16, .22, "74857f")
        for y in (y0, y1):
            m.beam((5.8, y, z(y)-.2), (5.8, MID, RIDGE-.2), .14, "74857f", 4)


def awning(m, w, s, width, door=False):
    """Green framed greenhouse window between two granite piers."""
    w.panel(s, .25, width, 7.25, glass("2e3d40"), .05)
    lit = warm("77705f")
    if door:
        w.panel(s, .25, width*.62, 2.7, lit, .1)
    else:
        w.panel(s, .9, width-.35, 2.05, lit if int(s) % 3 == 0 else glass("384a4c"), .1)
        w.box(s, -.8, width, .5, 1.5, BROWN, .25)
    a, b = s-width/2+.08, s+width/2-.08
    p = [w.pt(x, z, d) for z, d in ((3.1, 1.2), (4.4, 1.2), (6.1, .12)) for x in (a, b)]
    m.quad(p[0], p[1], p[3], p[2], glass("3c5250"))
    m.quad(p[2], p[3], p[5], p[4], glass("83a1b2"))
    for x, flip in ((a, 0), (b, 1)):
        ends = [w.pt(x, 3.1, .06), w.pt(x, 3.1, 1.2), w.pt(x, 4.4, 1.2), w.pt(x, 6.1, .08)]
        if flip:
            ends.reverse()
        m.quad(*ends, glass("4a6462"))
    if m.detail:
        w.box(s, 3, width, .14, .14, GREEN, 1.2)
        w.box(s, 4.36, width, .12, .1, GREEN, 1.22)
        for i in range(5):
            x = a+(b-a)*i/4
            m.beam(w.pt(x, 3.1, 1.24), w.pt(x, 4.4, 1.24), .05, GREEN, 4)
            m.beam(w.pt(x, 4.4, 1.24), w.pt(x, 6.1, .16), .05, GREEN, 4)
            w.panel(x, 6.1, .08, 1.4, GREEN, .1)
        m.beam(w.pt(a, 5.25, .72), w.pt(b, 5.25, .72), .05, GREEN, 4)
        w.panel(s, 6.75, width, .09, GREEN, .1)


def base(m):
    """Brown granite podium with a deep terrace south and east of the tower."""
    plan = [(-21.75, .3), (26.8, .3), (26.8, 40.4), (23.95, 40.4), (23.95, 42.1), (-21.75, 42.1)]
    m.prism(plan, -3, 11.3, BROWN, cap="b4998a")
    for w in m.walls(plan):
        c = w.length/2
        w.box(c, 11.3, w.length+.3, .55, .75, PALE, -.05)
        if m.detail:
            w.panel(c, 10.6, w.length, .2, DARK, .03)
            for z in (2, 4.2, 8.4):
                w.panel(c, z, w.length, .06, DARK, .025)
    west, north = m.wall(plan[5], plan[0]), m.wall(plan[4], plan[5])
    for w, spots in ((west, [2.8+4.85*i for i in range(7)]),
                     (north, [north.length-2.8-4.92*i for i in range(4)])):
        for j, s in enumerate(spots):
            awning(m, w, s, 3.55, door=w is north and j == 2)
            for x in (s-2.42, s+2.42):
                if .4 < x < w.length-.4:
                    w.box(x, -1.2, 1.15, .5, 8.7, BROWN, .22)
            w.panel(s, 7.5, 4.84, .55, DARK, .48)
    # Blank fascia panel in place of the tenant's name.
    north.panel(north.length-7.7, 8.85, 6.4, .95, "b08a7a", .06)
    for x, y in ((-24, 38), (-24, 14)):
        m.light(x, y, 3.4, 5, "ffd3a0")


def shops(m):
    """The low party-wall row, with the closed storefronts left plain."""
    stone, white = "8f887c", "d9d6cd"
    specs = [(-6.1, .3, 26.4, 8.55, 8.55, stone, 9.7),
             (-13.2, -6.1, .9, 8.5, 4, white, 9.4),
             (-20.3, -13.2, 11, 8.5, 3.9, "84796d", 9.4)]
    for n, (a, b, x, high, low, paint, top) in enumerate(specs):
        y, d = (a+b)/2, b-a
        m.box((x-21.6)/2, y, -3, x+21.6, d, high+3, paint, top=("77736b", "8e8069", "a08d70")[n], bottom=False)
        if x < 20:
            m.box((x+26.4)/2, y, -3, 26.4-x, d, low+3, "91857a", top="857c70", bottom=False)
        w = m.wall((-21.6, b), (-21.6, a))
        w.box(d/2, high-.6, d, .35, top-high+.6, paint, -.05)
        w.box(d/2, top-.12, d, .6, .2, "c9c4b8" if n == 1 else "777166", .08)
        w.panel(d/2, -1, d-.5, 4.3, ("70736f", "85867f", "77786f")[n], .07)
        w.box(d/2, 3.4, d-.3, .3, .32, "5d5850", .12)
        for i in range(3):
            s = d*(i+.5)/3
            w.panel(s, 4.75, 1.15, 2.4, "3a3b39", .06)
            if m.detail:
                w.panel(s, 4.55, 1.45, .2, paint if n != 1 else "bcb8ad", .14)
                w.arch(s, 7.0, 1.4, .8, "9b968a" if n != 1 else "c5c1b7", .1, 6)
                w.panel(s, 5.9, 1.15, .1, "aaa598", .1)
        if m.detail:
            for i in range(14):
                w.box(d*(i+.5)/14, high-.15, .2, .28, .36, "c9c4b8" if n == 1 else "777166", .16)
    # 905 Congress: white facade held between fluted pilasters.
    y, d = -23.95, 7.3
    m.box(-8, y, -3, 27.2, d, 12, white, top="c7c5bd", bottom=False)
    m.box(16, y, -3, 20.8, d, 10.6, "c4beb2", top="b3b0a8", bottom=False)
    w = m.wall((-21.6, y+d/2), (-21.6, y-d/2))
    w.box(d/2, 8.2, d, .4, 2.2, white, -.05)
    for s in (.75, d-.75):
        w.box(s, -1, 1.35, .45, 11.1, "e3e0d7", .15)
        if m.detail:
            for i in range(5):
                w.panel(s-.48+i*.24, .6, .09, 8.8, "aba89f", .39)
    w.panel(d/2, 4.6, 4.3, 2.9, PANE, .06)
    w.panel(d/2, -.6, 4.4, 3.5, warm("62615a"), .06)
    if m.detail:
        w.box(d/2, 3, 4.6, 1, .25, "45494a", .5)
        for s in (-1.4, 0, 1.4):
            w.panel(d/2+s, 4.6, .09, 2.9, FRAME, .1)
            w.panel(d/2+s, -.6, .09, 3.5, FRAME, .1)


def corner(m):
    """901 Congress: limestone and brick with a setback roof pavilion."""
    red, lime, trim = brick("9b6553"), "d5c8b1", "e2d7c3"
    plan = [(-22.7, -42.5), (26.4, -42.5), (26.4, -28.2), (-22.7, -28.2)]
    m.prism(plan, -3, 7.7, lime, cap=False)
    m.prism(plan, 7.7, 22.3, red, cap="b9b1a3")
    main = rectangle(3.6, -35.35, 45.6, 14.3)
    m.prism(main, 22.3, 25.7, red, cap="cfcdc6")
    for w in m.walls(main):
        w.box(w.length/2, 25.7, w.length, .35, 1.15, red, -.18, top=trim)
    for k, w in enumerate(m.walls(plan)):
        count = (10, 3, 10, 5)[k]
        pitch = w.length/count
        for j in range(count):
            s = (j+.5)*pitch
            if k == 2 and j < 7:
                continue
            wide = 2.35 if (k == 3 and j == 2) else 1.35
            for i in range(4):
                opening(m, w, s, 8.5+i*3.5, wide, 2.05, ROOM if occupied(k+20, i, j) else PANE)
                if m.detail:
                    w.panel(s, 8.3+i*3.5, wide+.35, .2, trim, .1)
            if k in (0, 3):
                opening(m, w, s, 4.9, wide, 2, ROOM if occupied(k+24, 1, j) else PANE)
                w.panel(s, -.3, pitch*.66, 3.7, warm("6b6153") if j % 3 == 1 else glass("394348"), .06)
        if k in (0, 3):
            w.box(w.length/2, 7.55, w.length+.2, .3, .3, trim, .1)
            w.box(w.length/2, 21.75, w.length+1, .95, .55, trim, .2)
            for s in ((.6, w.length-.6) if k == 0 else (.6, 5.55, 8.75, w.length-.6)):
                w.box(s, 7.7, .8, .22, 14.1, lime, .08)
    # The glazed pavilion faces the terrace beneath a broad timber soffit.
    front = m.wall((-19.2, -29), (-19.2, -41.7))
    front.panel(6.35, 22.5, 11.4, 2.2, warm("75654f"), .06)
    m.box(-18.7, -35.35, 24.65, 4.2, 14.3, .3, "80624d", top="8f918d")
    if m.detail:
        for i in range(5):
            front.panel(.7+i*2.8, 22.5, .12, 2.2, FRAME, .1)
        rim = [(-19.4, -28.5), (-22.4, -28.5), (-22.4, -42.2), (-19.4, -42.2)]
        for z in (22.85, 23.3):
            m.rail([(x, y, z) for x, y in rim], .035, metal("555c60"), 4)
    # Dark street canopy on slim columns along both frontages.
    steel = metal("463f39")
    m.box(-24, -36.6, 3.95, 2.5, 16.6, .38, steel)
    m.box(-9.2, -43.7, 3.95, 27.1, 2.4, .38, steel)
    for x, y in [(-25, -29-3.15*i) for i in range(6)] + [(-20.5+4.8*i, -44.7) for i in range(6)]:
        if not m.detail:
            break
        m.box(x, y, -1.2, .26, .26, 5.15, steel, bottom=False)
    mechanical(m, 18, -34.2, 25.7, 3.1, 7, 2.6, "b8bab5")
    mechanical(m, 22.5, -34.8, 25.7, 2.2, 5.2, 1.9, "c3c4be")
    mechanical(m, 1.8, -34.5, 25.7, 3.6, 5.4, 1.25, "b8bab5")
    if m.detail:
        for i in range(5):
            for y in (-32, -37.8):
                m.box(6.3+i*2.1, y, 25.7, 1.3, 1.4, .9, "a7aca9", bottom=False)


def build(m):
    base(m)
    shaft(m)
    crown(m)
    shops(m)
    corner(m)
