"""A woven stone checkerboard on the plaza and a finned annex on Broadway."""
from random import Random

from art import ashlar, curtain, glass, metal, rectangle, warm

PLACE = dict(name="Jacob K. Javits Federal Building", at=[-74.00429074, 40.71551964], angle=-32.872,
             group="tower", order=130, detail=84, view=[4, 0, 96.6, 17.11, 54.0, -45],
             anchor=[4, 0, 178.9], replace=[[5.75, -0.05, 9, 9]],
             # Only the solid stub beneath the raised courthouse link.
             buildingCut=[[44.75, -26.4, 12.6, 7.4]])

PALE = "e4ddcb"
GREY = "8d9294"
SLATE = "6d777d"
GRANITE = "2b3036"
LOUVRE = metal("343b41")
PANES = curtain("50616e")
DARK = glass("37444d")
FRAME = metal("a9aba7")

BASE = 7.6          # soffit over the recessed street level
SHOULDER = 164.3    # lower roof of the 1967 tower
CROWN = 167.0       # foot of the annex louvres
ROOF = 177.9
RIM = 178.9
FLOORS = 41
STOREY = (SHOULDER-1.1-BASE)/FLOORS
PLANT = (13, 14)    # two louvred service floors
SILL = 1.72
_scatter = Random(26)
# Three separate lengths on each fin, an original irregular arrangement.
GRANITE_AT = [[(int(_scatter.uniform(k, k+.86)*(FLOORS-2)/3)+1, _scatter.random() < .2)
               for k in range(3)] for _ in range(25)]


def post(w, s, z, width, depth, height, tint):
    """An attached rib. Its back and ends are never seen."""
    a, b, top = s-width/2, s+width/2, z+height
    w.panel(s, z, width, height, tint, depth)
    w.model.quad(w.pt(a, z), w.pt(a, z, depth), w.pt(a, top, depth), w.pt(a, top), tint)
    w.model.quad(w.pt(b, z, depth), w.pt(b, z), w.pt(b, top), w.pt(b, top, depth), tint)


def bands(w, tint):
    """Spandrels run between the piers. Louvres fill the two service floors."""
    for i in range(FLOORS):
        w.panel(w.length/2, BASE+i*STOREY, w.length, SILL, tint, .12)
    w.panel(w.length/2, BASE+PLANT[0]*STOREY, w.length, len(PLANT)*STOREY, LOUVRE, .06)


def woven(w, parity=0):
    """Pale spandrels alternate by floor and bay, leaving two-storey dark slots."""
    m = w.model
    bands(w, SLATE)
    n = max(2, round(w.length/1.72))
    step = w.length/n
    if m.detail:
        for j in range(n):
            for i in range((j+parity) % 2, FLOORS, 2):
                w.panel((j+.5)*step, BASE+i*STOREY, step, SILL, PALE, .22)
        for j in range(n+1):
            size = .46
            w.panel(size/2+(w.length-size)*j/n, BASE, size, SHOULDER-BASE, PALE, .34)
    else:
        # Pairs of bays keep the weave and its average tone from afar.
        k = max(1, round(n/2))
        wide = w.length/k
        for j in range(k):
            for i in range((j+parity) % 2, FLOORS, 2):
                w.panel((j+.5)*wide, BASE+i*STOREY, wide, SILL, PALE, .3)
            w.panel((j+.5)*wide, BASE, .8, SHOULDER-BASE, PALE, .42)
    w.panel(w.length/2, SHOULDER-1.1, w.length, 1.1, PALE, .4)
    for s in (.5, w.length-.5):
        w.panel(s, BASE, 1, SHOULDER-BASE, PALE, .42)


def finned(w, granite=False):
    """Continuous limestone fins, with odd lengths replaced in black granite."""
    m = w.model
    bands(w, GREY)
    w.panel(w.length/2, SHOULDER-1.1, w.length, CROWN-SHOULDER+1.1, GREY, .12)
    n = round(w.length/3.05)
    step = w.length/n
    if m.detail:
        for j in range(n):
            w.panel((j+.5)*step, BASE, .3, CROWN-BASE, GREY, .18)
    for j in range(n+1):
        s = .32+(w.length-.64)*j/n
        post(w, s, BASE, .64, .62, RIM-BASE, PALE)
        if granite and 0 < j < n:
            for i, tall in GRANITE_AT[j]:
                rise = STOREY*(2 if tall else 1)
                if m.detail:
                    post(w, s, BASE+i*STOREY, .78, .74, rise, GRANITE)
                else:
                    w.panel(s, BASE+i*STOREY, .8, rise, GRANITE, .72)


def crown(w, lo):
    """Tall mechanical louvres between slender posts."""
    n = round(w.length/3.05)
    for j in range(n+1):
        s = .25+(w.length-.5)*j/n
        if w.model.detail:
            post(w, s, lo, .42, .3, RIM-lo, PALE)
        else:
            w.panel(s, lo, .42, RIM-lo, PALE, .3)


def base(walls, bay, parity):
    """Dark piers in front of a recessed lobby. Only a few lobby bays glow."""
    for w in walls:
        n = max(1, round(w.length/bay))
        for j in range(n+1):
            s = .7+(w.length-1.4)*j/n
            w.model.box(*w.xy(s, -.62), -3.5, 1.15, 1.15, BASE+3.5, GRANITE, w.angle,
                        top=False, bottom=False)
            if j < n and (j+parity) % 3 == 0:
                w.panel(.7+(w.length-1.4)*(j+.5)/n, .4, min(3.4, w.length/n-1.5), 4.6,
                        warm("a89268"), -2.9)


def fan(m, x, y, z):
    m.column(x, y, z, 1.62, .9, "aeb3b1", 12, cap="3f474c")
    m.box(x, y, z+.92, 2.9, .24, .1, "c9ccc8", .5, bottom=False)
    m.box(x, y, z+.94, .24, 2.9, .1, "c9ccc8", .5, bottom=False)


def roofs(m):
    """Plant positions and heights follow the lidar returns."""
    # The northern part of the annex has a raised pale deck.
    m.box(-9, 13.2, ROOF, 21, 30.6, 1, "dfddd5", bottom=False)
    m.box(-9, 32.4, ROOF, 21, 7.2, .12, "d3d0c6", bottom=False)
    m.box(-9, -19.3, ROOF, 21, 33.6, .1, "62676a", bottom=False)
    # Long stair and duct housing, two lift houses, then the taller plant.
    for x, y, a, b, h, tint in [(-.4, -15.2, 4.4, 20.4, 2.8, "e2e0d8"),
                                (13, -21.2, 5.6, 7.4, 2.7, "dddcd5"),
                                (13, 29.2, 5.4, 5.6, 2.7, "dddcd5"),
                                (12.4, 16.4, 7.6, 6.6, 5, "8f9696"),
                                (19.4, 10.6, 9, 5, 4.3, "7d8587"),
                                (26.8, 24, 7.2, 8.6, 4.4, "a5aaa8")]:
        if m.detail or h > 2.7:
            m.box(x, y, ROOF, a, b, h, tint, bottom=False)
    # Screen beside the row of cooling towers.
    m.box(20.2, -15.4, ROOF, .5, 39, 4.4, "7f8789", bottom=False)
    m.box(25, -15.4, ROOF, 6.4, 40.6, .7, "596166", bottom=False)
    if m.detail:
        for y in (2.9, -2.5, -6.5, -11.6, -15.6, -20.8, -24.8, -30, -33.8):
            fan(m, 25, y, ROOF+.7)
        for x in (25.1, 28.5):
            for j in range(5):
                m.column(x, 20.7+j*1.65, ROOF+4.4, .62, .22, "3f474c", 8)
        # Low ridge skylight on the pale deck.
        m.box(-14.2, -18, ROOF+.1, 3.6, 23, .5, "858c8e", bottom=False)
        m.box(-14.2, -18, ROOF+.6, 1.4, 20, .35, DARK, bottom=False)
    m.beam((-1, 25, RIM), (-1, 25, RIM+11), .16, "9da3a3", 5)
    if m.detail:
        for x, y, a, b in [(-16.7, 13, .5, 23), (-1.6, 13, .5, 23), (-9.1, 24.6, 14.6, .5), (-9.1, 1.4, 14.6, .5)]:
            m.box(x, y, RIM, a, b, .08, "93877a", bottom=False)


def link(m):
    """Four glazed storeys bridge to the courthouse, clear of the ground."""
    plan = rectangle(45, -25.15, 13, 4.3)
    m.prism(plan, 6.1, 20.5, PANES, "a7aaa6", bottom=True)
    walls = m.walls(plan)
    for w in (walls[0], walls[2]):
        if m.detail:
            for i in range(5):
                w.panel(w.length/2, 6.1+i*3.45, w.length, .6, PALE, .16)
            for j in range(1, 6):
                w.panel(j*w.length/6, 6.1, .16, 14.4, GRANITE, .1)


def pavilion(m):
    """Low coursed-stone screening pavilion on Broadway, mostly blank."""
    stone = ashlar("85898a")
    hall = rectangle(-30.3, -.4, 6.7, 75.8)
    m.prism(hall, -3.5, 9, stone, "a3a5a1")
    m.prism([(-38.5, -7.7), (-33.65, -7.7), (-33.65, 8.1), (-38.5, 8.1)], -3.5, 5.5, DARK, "a3a5a1")
    m.prism([(-26.95, -8.4), (-20, -8.4), (-20, 7.4), (-26.95, 7.4)], -3.5, 5.65, DARK, "a3a5a1")
    front = m.wall((-38.5, 8.1), (-38.5, -7.7))
    front.panel(front.length/2, 4.7, front.length, .8, FRAME, .14)
    if m.detail:
        for s in (5.2, 10.4):
            front.panel(s, .3, 2.6, 3.4, warm("a89268"), .08)
        for j in range(8):
            front.panel(.1+j*(front.length-.2)/7, -1, .2, 5.7, FRAME, .16)
        for w in m.walls(hall):
            w.panel(w.length/2, 8.55, w.length, .45, "b3b5b1", .1)
        for a, b in [((-33.65, 37.5), (-33.65, 8.1)), ((-33.65, -7.7), (-33.65, -38.3))]:
            w = m.wall(a, b)
            for s in (.24, .62):
                w.panel(w.length*s, 5.3, 5.4, .8, DARK, .07)


def build(m):
    east = rectangle(22.3, 0, 32.4, 92)
    west = [(-20, -36.7), (6.1, -36.7), (6.1, 36.7), (-20, 36.7)]
    top = rectangle(5.75, 0, 51.5, 73.4)

    # Recessed street level below both slabs.
    m.prism(rectangle(22.3, 0, 26.2, 85.8), -3.5, BASE, DARK, cap=False)
    m.prism([(-16.9, -33.6), (10, -33.6), (10, 33.6), (-16.9, 33.6)], -3.5, BASE, DARK, cap=False)
    # The two slabs meet along x = 6.1, so neither needs piers on that line.
    base(m.walls(east)[:3], 6.2, 0)
    base([w for i, w in enumerate(m.walls(west)) if i != 1], 6.1, 1)

    m.prism(east, BASE, SHOULDER, PANES, "6f7475", bottom=True)
    m.prism(west, BASE, CROWN, PANES, cap=False, bottom=True)
    south, plaza, north, _ = m.walls(east)
    woven(south)
    woven(plaza, 1)
    woven(north)
    woven(m.wall((6.1, 46), (6.1, 36.7)), 1)
    # The matching southern return is blank grey stone.
    blank = m.wall((6.1, -36.7), (6.1, -46))
    blank.panel(blank.length/2, BASE, blank.length, SHOULDER-BASE, SLATE, .3)

    walls = m.walls(west)
    finned(walls[0])
    finned(walls[2])
    finned(walls[3], True)

    # One louvred plant storey spans the annex and most of the older tower.
    m.prism([(-20, -36.7), (6.1, -36.7), (6.1, 36.7), (-20, 36.7)], CROWN, ROOF, LOUVRE, cap=False)
    m.prism([(6.1, -36.7), (31.5, -36.7), (31.5, 36.7), (6.1, 36.7)], SHOULDER, ROOF, LOUVRE, cap=False)
    m.cap(top, ROOF, "b7a68c")
    for a, b in [((6.1, -36.7), (31.5, -36.7)), ((31.5, -36.7), (31.5, 36.7)), ((31.5, 36.7), (6.1, 36.7))]:
        w = m.wall(a, b)
        crown(w, SHOULDER)
        w.panel(w.length/2, SHOULDER, w.length, .7, PALE, .2)
    for w in m.walls(top):
        w.box(w.length/2, ROOF-.35, w.length, .5, RIM-ROOF+.35, PALE, -.1)
    for w in (south, plaza, north):
        w.box(w.length/2, SHOULDER-.1, w.length, .5, .85, PALE, .15)
    if m.detail:
        # Open ribs over the southern terrace.
        for j in range(12):
            m.box(15+j*1.8, -41.4, SHOULDER+.6, .22, 7.2, .3, "aab0b0")
        m.box(25, -44.8, SHOULDER+.05, 21, .3, .8, "8b9294", bottom=False)
        m.box(25, -38, SHOULDER+.05, 21, .3, .8, "8b9294", bottom=False)
    roofs(m)
    link(m)
    pavilion(m)
