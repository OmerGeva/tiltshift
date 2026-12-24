"""An Ionic reading-room front over South Lawn, brick flanks and a copper crest."""
from math import cos, sin, tau
from art import ashlar, brick, circle, glass, metal, pavers, rectangle, warm

PLACE = dict(name="Butler Library", at=[-73.96319049, 40.80637761], angle=-28.795,
             group="landmark", order=118, detail=72, view=[0, 4, 14, 18.05, 59, 232],
             anchor=[0, 0, 39.5], replace=[[0, 0, 62, 34]], clear=[[0, 0, 76, 46]])

STONE = ashlar("e8dfcc")
TRIM = "e9dfca"
BRICK = brick("a86f5a")
PANE = glass("414b50")
ROOM = warm("6b6252")
BRONZE = metal("3b3a36")
COPPER = "83aa99"
ROOF = "cdc8bb"

# Survey plan, then the roof tiers moved 0.6 m onto it.
BASE = [(-40.05, -25.23), (40.08, -25.23), (40.05, 24.64), (29.94, 24.64),
        (29.94, 25.43), (-29.62, 25.43), (-29.62, 24.64), (-40.05, 24.64)]
MIDDLE = [(-39.8, -25), (39.8, -25), (39.8, 24.4), (29.7, 24.4), (29.7, 25.2),
          (25.75, 25.2), (25.75, 22.9), (-25.45, 22.9), (-25.45, 25.2),
          (-29.4, 25.2), (-29.4, 24.4), (-39.8, 24.4)]
CROWN = [(-40.6, -25.8), (40.6, -25.8), (40.6, 25.2), (30.5, 25.2), (30.5, 26),
         (-30.2, 26), (-30.2, 25.2), (-40.6, 25.2)]
BELT, FRIEZE, WING = 9.6, 20.9, 23.85
BAYS, PITCH = 15, 51.2/15


def occupied(seed):
    return sin(seed*12.9898+1.7)*43758.5453 % 1 < .22


def pane(m, w, s, z, width, h, seed, out=.18, sill=True):
    """One sash. The same rooms stay lit at both levels of detail."""
    w.panel(s, z, width, h, ROOM if occupied(seed) else PANE, out)
    if m.detail:
        w.panel(s, z+h*.5-.05, width, .1, BRONZE, out+.06)
        if sill:
            w.box(s, z-.2, width+.36, .34, .2, TRIM, .17)


def pavilion(m, w, s, seed, pair):
    """A stone-edged brick bay with one arched window and a pair above."""
    w.panel(s, 10.3, 6.5, 6.9, BRICK, .1)
    w.panel(s, 17.8, 6.5, 2.8, BRICK, .1)
    w.arch(s, 10.3, 3.7, 6.5, TRIM, .16, 10 if m.detail else 6)
    w.arch(s, 10.7, 2.6, 5.6, ROOM if seed % 2 else PANE, .24, 10 if m.detail else 6)
    w.panel(s, 17.8, 3.4, 2.8, TRIM, .16)
    for d in (-.75, .75):
        pane(m, w, s+d, 18.1, 1.05, 2.1, seed+int(d*4), .24, False)
    if m.detail:
        w.box(s, 13.1, 2.7, .3, .42, TRIM, .27)
        w.box(s, 16.6, .55, .4, .8, TRIM, .2)
        w.panel(s, 10.7, .1, 5.4, BRONZE, .3)
    for d in ((-1.3, 1.3) if pair else (0,)):
        pane(m, w, s+d, 4.1, 1.5, 2.9, seed+3+int(d*2))
        if pair:
            pane(m, w, s+d, .7, 1.3, 1.6, seed+9+int(d*2), sill=False)


def front(m):
    w = m.wall((29.94, 25.43), (-29.62, 25.43))
    mid = w.length/2
    recess = m.wall((25.75, 22.9), (-25.45, 22.9))
    for i in range(BAYS):
        s = PITCH*(i+.5)
        if abs(i-7) > 1:
            pane(m, w, mid+(i-7)*PITCH, 4, 1.7, 2.8, i+2)
            pane(m, recess, s, 10.25, 1.05, 1.35, i+5, sill=False)
        # The reading room rises behind the columns.
        recess.panel(s, 12.5, 2.62, 8.3, ROOM if i in (1, 4, 5, 9, 12) else PANE, .12)
        if m.detail:
            for d in (-.44, .44):
                recess.panel(s+d, 12.5, .09, 8.3, BRONZE, .2)
            for z in (14.4, 16.4, 18.4):
                recess.panel(s, z, 2.62, .12, BRONZE, .19)
    recess.box(25.6, 12.05, 51.2, .3, .4, TRIM, .15)
    # Fourteen Ionic columns carry the plain frieze. No inscriptions.
    n = 12 if m.detail else 6
    for i in range(1, BAYS):
        x, y = 25.75-PITCH*i, 24.25
        m.column(x, y, BELT, .79, 10.55, STONE, n, .67, cap=False)
        m.box(x, y, 20.15, 1.5, 1.5, .75, TRIM, bottom=False, top=False)
        if m.detail:
            m.box(x, y, BELT, 2, 1.9, .28, TRIM, bottom=False)
            m.column(x, y, BELT+.28, .97, .34, TRIM, 12, .84)
            for d in (-.8, .8):
                m.beam((x+d, y-.82, 20.3), (x+d, y+.82, 20.3), .32, TRIM, 7)
                eye = [(x+d+.32*cos(tau*k/7), y+.82, 20.3+.32*sin(tau*k/7)) for k in range(7)]
                for a, b in zip(eye[1:], eye[2:]):
                    m.tri(eye[0], b, a, TRIM)
    m.box(.15, 24.05, FRIEZE, 51.2, 2.3, WING-FRIEZE, STONE, top=False)
    # The single public door, bronze lanterns and a stepped terrace.
    w.box(mid, 1.2, 4.2, .5, 6.4, TRIM, .2)
    w.box(mid, 7.3, 4.9, 1.1, .5, TRIM, .45)
    w.panel(mid, 1.2, 2.5, 5.4, BRONZE, .5)
    w.panel(mid, 5, 2.2, 1.3, ROOM, .56)
    for d in (-.56, .56):
        w.panel(mid+d, 1.4, .95, 3.2, ROOM if m.detail else PANE, .56)
    for d in (-3.5, 3.5):
        x, y = w.xy(mid+d, .85)
        m.column(x, y, 4, .42, 1.7, warm("d8c69c"), 6)
        if m.detail:
            m.column(x, y, 3.3, .1, .7, BRONZE, 6, .48)
            m.column(x, y, 5.7, .54, .3, BRONZE, 6)
            for a, b in circle(x, y, .44, 6):
                m.beam((a, b, 4), (a, b, 6.8), .055, BRONZE, 3)
            m.column(x, y, 6, .12, 1.8, BRONZE, 5, 0)
            w.box(mid+d, 3.2, .3, .9, .2, BRONZE, .4)
        m.light(x, y, 4.7, 6, "ffc47d")
    m.prism(rectangle(.15, 29.1, 48, 7.4), -1.5, 1.2, STONE, pavers("d8d0bf"))
    for i in range(4):
        m.box(.15, 33+.4*i, -1.5, 17, .4, 2.4-.3*i, STONE, bottom=False)
    for s in (-1, 1):
        m.box(.15+s*16.2, 32.6, 1.2, 15.4, .45, .8, TRIM, bottom=False)
        m.box(.15+s*23.7, 29, 1.2, .45, 7.2, .8, TRIM, bottom=False)
        m.box(.15+s*8.9, 33.4, -1.5, .7, 1.9, 3.5, TRIM, bottom=False)


def flank(m, w, seed):
    """Five brick bays of three windows between limestone pilasters."""
    step = (w.length-3.4)/5
    for i in range(5):
        c = 1.7+step*(i+.5)
        w.panel(c, 10.2, step-1.5, 10.3, BRICK, .1)
        w.panel(c, 16.9, step-1.5, .35, TRIM, .14)
        for j in (-1, 0, 1):
            s = c+j*2.55
            for k, z in enumerate((10.8, 14.1, 17.7)):
                if m.detail and j == 0 and k < 2:
                    w.panel(s, z-.3, 1.9, 2.9, TRIM, .15)
                pane(m, w, s, z, 1.25, 2.3, seed+i*5+j*3+k*11, .2)
            pane(m, w, s, 4.1, 1.4, 2.9, seed+i*3+j*7+2)
            pane(m, w, s, .7, 1.2, 1.6, seed+i*11+j*5, sill=False)
        if m.detail:
            w.box(c, 16.75, 2.4, .7, .28, TRIM, .3)
    for i in range(6):
        w.box(1.7+step*i, BELT, 1.35, .5, 11.3, STONE, .2)


def rear(m):
    """Seventeen narrow bays over 114th Street, between arched pavilions."""
    w = m.wall((-40.05, -25.23), (40.08, -25.23))
    for s, seed in ((5.1, 3), (w.length-5.1, 8)):
        pavilion(m, w, s, seed, True)
    step = 60/17
    for i in range(17):
        s = 10.06+step*(i+.5)
        w.panel(s, 10, step-1.2, 10.7, BRICK, .08)
        for k, z in enumerate((10.4, 13.1, 15.8, 18.4)):
            pane(m, w, s, z, 1.45, 1.95, i*5+k*8+1, .16)
        pane(m, w, s, 4.1, 1.4, 2.8, i*3+4)
        if i in (0, 16):
            w.panel(s, -.4, 2.1, 3.1, BRONZE, .18)
            w.box(s, 2.95, 4.6, 2.2, .3, BRONZE, 1.05)
            if m.detail:
                for d in (-1.8, 1.8):
                    m.beam(w.pt(s+d, 5, .1), w.pt(s+d, 3.25, 2), .05, BRONZE, 4)
        else:
            pane(m, w, s, .7, 1.2, 1.5, i*7+5, sill=False)
    for i in range(18):
        w.box(10.06+step*i, BELT, 1.15, .8, 11.3, STONE, .2)


def roofs(m):
    # South range: a copper slope, a dark louver strip and a flat walk.
    m.prism(rectangle(-.25, -3.4, 70.1, 37.4), WING, 29.09, STONE, ROOF)
    lo, hi = [(-35.3, -24.7), (34.8, -24.7)], [(-35.3, -22.1), (34.8, -22.1)]
    m.prism([lo[0], lo[1], (34.8, -23.7), (-35.3, -23.7)], WING, 26.3, STONE, False)
    m.quad((*lo[0], 26.3), (*lo[1], 26.3), (*hi[1], 28.55), (*hi[0], 28.55), COPPER)
    for x, a, b in ((-35.3, hi[0], lo[0]), (34.8, lo[1], hi[1])):
        m.quad((*a, WING), (*b, WING), (*b, 28.55 if b in hi else 26.3),
               (*a, 28.55 if a in hi else 26.3), STONE)
    m.box(-.25, -22.1, 28.4, 70.1, .6, .69, STONE, bottom=False)
    m.box(-.25, -21, 29.09, 68.6, 1.5, .1, glass("4b5356"), bottom=False)
    if m.detail:
        for i in range(35):
            m.box(-33.6+i*1.96, -21, 29.12, .3, 1.5, .16, TRIM, bottom=False)
    for x in (-37.45, 37.4):
        m.box(x, -20.6, WING, 4.9, 8.8, 3.1, STONE, top=ROOF, bottom=False)
        m.box(x, -20.6, 26.5, 5.3, 9.2, .3, TRIM, top=ROOF)
    # Front attic.
    m.prism(rectangle(.15, 21.3, 59.4, 7.2), WING, 28.28, STONE, ROOF)
    w = m.wall((29.85, 24.9), (-29.55, 24.9))
    mid = w.length/2
    for i in range(BAYS):
        pane(m, w, mid+(i-7)*PITCH, 24.75, 1.3, 2.1, i*3+1)
    for i in range(BAYS+1):
        w.box(mid+(i-7.5)*PITCH, 24.1, .95, .36, 3.4, TRIM, .12)
    w.box(mid, 27.5, 59.9, .75, .5, TRIM, .2)
    for s in (2, w.length-2):
        w.box(s, WING, 3.9, .7, 4.9, STONE, .1)
    # Main block, with a copper cornice and cresting.
    ring = rectangle(-.15, -.35, 61.8, 36.2)
    m.prism(ring, 28, 33.32, STONE, ROOF)
    for k, side in enumerate(m.walls(ring)):
        count = 15 if k % 2 == 0 else 8
        gap = PITCH if k % 2 == 0 else 3.8
        if k % 2:
            side.panel(side.length/2, 29.4, side.length-3.4, 2.3, BRICK, .1)
        for i in range(count):
            pane(m, side, side.length/2+(i-(count-1)/2)*gap, 29.7, 1.15, 1.5,
                 i*5+k*3+2, .18, False)
        side.box(side.length/2, 32.05, side.length+.7, .7, .45, TRIM, .2)
        side.box(side.length/2, 32.5, side.length+1.5, 1.1, .95, COPPER, .25)
        if m.detail:
            total = round(side.length/2.05)
            for i in range(total+1):
                side.box(side.length*i/total, 33.45, .42, .2, .5, COPPER, .6)
    # Penthouse outline is surveyed. Smaller plant is placed by eye.
    m.prism([(-7.5, -7.35), (7.1, -7.35), (7.1, -3.65), (12, -3.65), (12, .15),
             (-7.5, .15)], 33.32, 38.34, STONE, "d6d1c4")
    for x, y, a, b, h, tint in ((0, 5.2, 11, 7.8, 3.6, "aebbbb"),
                                (0, 13.2, 9, 3.2, 2.6, "c2beb2"),
                                (.6, -14, 10, 3.6, 2.6, "c2beb2"),
                                (-25.4, -2, 4, 7.8, 3, "aebbbb"),
                                (25.4, -4, 4, 7.8, 3, "aebbbb"),
                                (-25.6, -12.8, 4.6, 6, 2.8, "c2beb2"),
                                (23.4, -12, 5.4, 4.4, 2.8, "c2beb2"),
                                (-10, -2, 4, 4, 3, "c2beb2")):
        m.box(x, y, 33.32, a, b, h, tint, bottom=False)
        if m.detail and tint == "aebbbb":
            for i in range(4):
                m.box(x, y+b*(i-1.5)/4, 33.32+h, a*.86, .3, .16, "8c999b", bottom=False)
    if m.detail:
        # A dark service track loops around the plant.
        for x, y, a, b in ((3, 12.9, 37, 1.3), (-5, -15.2, 21, 1.3),
                           (-15, -1.2, 1.3, 26.8), (21, 5, 1.3, 14.5)):
            m.box(x, y, 33.32, a, b, .09, "8d928f", bottom=False)
        m.box(25, 9.5, 33.32, 2, 7.4, .5, glass("5f7d7a"), bottom=False)
        for x in (-21, -18):
            m.box(x, -3, 33.7, 4, .5, .45, metal("c7cccb"))


def build(m):
    m.prism(BASE, -1.5, BELT, STONE, TRIM)
    m.prism(MIDDLE, BELT, WING, STONE, ROOF)
    m.prism(CROWN, 22.55, 23.2, TRIM, TRIM, bottom=True)
    for wall in m.walls(BASE):
        if wall.length > 1:
            wall.box(wall.length/2, 9.15, wall.length+.3, .5, .45, TRIM, .1)
            wall.box(wall.length/2, 2.75, wall.length+.2, .3, .25, TRIM, .06)
    front(m)
    for a, b, seed in (((40.05, 24.64), (29.94, 24.64), 5),
                       ((-29.62, 24.64), (-40.05, 24.64), 2)):
        w = m.wall(a, b)
        pavilion(m, w, w.length/2, seed, False)
    flank(m, m.wall((40.08, -25.23), (40.05, 24.64)), 4)
    flank(m, m.wall((-40.05, 24.64), (-40.05, -25.23)), 9)
    rear(m)
    roofs(m)
