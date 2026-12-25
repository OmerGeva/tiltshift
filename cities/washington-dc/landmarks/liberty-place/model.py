"""Liberty Place: the 1882 Firemen's Insurance corner and its 1991 office tower.

Plans follow the District's 2023 roof outline. Storey heights, setbacks and
roof fittings are estimates; see source.json.
"""
from art import (ashlar, brick, glass, warm, metal, shingle, lit,
                 rectangle, circle)
from details import flag

PLACE = dict(
    name='Liberty Place',
    at=[-77.0215767, 38.8945051],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-6, -14, 19, 18.65, 57, 26],
)

# 1991 tower
stone = ashlar("d9cbb5")
pale = "e8dfcf"
band = "c8b89f"
blue = [glass("4c6f8e"), glass("5a7d99"), glass("43647f")]
room = warm("64798a")
frame = "50626d"
gravel = "b7a78c"
terrace = "ddd8cc"
# 1882 corner
red = brick("994c38")
dark = "7b382b"
sand = "b3a78f"
lead = "a9b0b0"
sashes = "66736f"
panes = [glass("4b5c66"), glass("566a73")]
lamp = warm("6b6a62")
slate = shingle("6d7274")
gold = metal("d79f45")
shop = glass("31443f")

GROUND, STOREY = 4.9, 3.24          # 12 storeys, 40.5 m at the main roof
SET, ROOF = GROUND+9*STOREY, GROUND+11*STOREY

# Counterclockwise, metres from the site point.
COURT = [(-4.9, -14.6), (.9, -14.9), (.7, -8.6), (6, -8.6), (11.3, -2.3),
         (12.2, -4.6), (17.9, -2.6), (16.9, 3.4), (29.2, 7.6)]
LOWER = [(29.2, 22.5), (-15.4, 22.5), (-16.4, 21.5), (-16.4, -9.7), (-4.9, -9.7)]+COURT
UPPER = [(29.2, 20.9), (-14.1, 20.9), (-14.9, 20.1), (-14.9, -9.7), (-4.9, -9.7)]+COURT
BOW = [(-16.7, -9.7), (-16.7, -18.9), (-13, -20.6), (-8.2, -20.6), (-4.9, -18.6), (-4.9, -9.7)]
TURRET = [(-17.7, -36.6), (-17.7, -39.5), (-15.4, -41.4), (-12.4, -40.3),
          (-12, -37.6), (-14.6, -35.4)]
BODY = [(-16.5, -20.8), (-16.6, -35.6), (-12.3, -37.6), (-11, -37.7), (-9.6, -39),
        (-6.9, -38), (-6.6, -36.3), (-5, -35.4), (-10, -20.8)]
CROWN = [(-15.2, -20.8), (-15.2, -35.3), (-12.3, -36.3), (-10.6, -36.4), (-9.3, -37.5),
         (-7.7, -36.9), (-7.5, -35.5), (-5.6, -34.7), (-10, -20.8)]
GABLE = [(-5, -35.4), (-4.5, -36.8), (-.4, -35.3), (-.8, -34.2), (.2, -33.9),
         (-4.4, -20.8), (-10, -20.8)]


def occupied(*key):
    """A fixed scatter of lit rooms, about one bay in six."""
    n = 17
    for k in key:
        n = (n*131+k*37+11) % 9973
    return n % 6 == 0


def grow(ring, d):
    """Offset a convex ring outwards by about d metres."""
    x, y = (sum(c)/len(ring) for c in zip(*ring))
    r = sum(((a-x)**2+(b-y)**2)**.5 for a, b in ring)/len(ring)
    return [(x+(a-x)*(1+d/r), y+(b-y)*(1+d/r)) for a, b in ring]


def office(m, w, key, z, floors, bays, share=.7, start=0., end=None, medallion=False, pier=.3):
    """Wide office windows between stone piers, with a panelled spandrel."""
    end = w.length if end is None else end
    step = (end-start)/bays
    for i in range(bays):
        s = start+(i+.5)*step
        width = step*share
        for j in range(floors):
            b = z+j*STOREY
            on = occupied(key, i, j)
            w.panel(s, b+1.02, width, 2.0, room if on else blue[(i+2*j+key) % 3], .05)
            if m.detail:
                w.panel(s, b+2.35, width, .1, frame, .09)
                for k in ((-.18, .18) if width > 2 else (0,)):
                    w.panel(s+k*width, b+1.02, .09, 2.0, frame, .1)
                if medallion:
                    w.panel(s, b+.18, width, .66, pale, .07)
                    for k in (-.25, .25):
                        w.panel(s+k*width, b+.33, .36, .36, band, .1)
    if pier:
        for i in range(bays+1):
            s = start+i*step
            w.box(min(max(s, start+.35), end-.35), z-.2, step*(1-share)*.72, pier,
                  floors*STOREY+.1, stone, pier/2)


def shopfront(m, w, bays, start=0., end=None):
    """Street-level glazing with a few lit shops and dark fabric awnings."""
    end = w.length if end is None else end
    step = (end-start)/bays
    for i in range(bays):
        s = start+(i+.5)*step
        w.panel(s, .35, step*.74, 3.3, lamp if i % 3 == 1 else shop, .05)
        w.box(start+i*step+.35, -2, .7, .34, GROUND+1.7, stone, .17)
        if m.detail:
            w.panel(s, .35, .1, 3.3, frame, .1)
            w.panel(s, 2.65, step*.74, .1, frame, .1)
            a, b = s-step*.37, s+step*.37
            m.quad(w.pt(a, 2.8, 1.15), w.pt(b, 2.8, 1.15), w.pt(b, 3.75, .1),
                   w.pt(a, 3.75, .1), "3d5268")


def cornice(m, w, z, depth=.8):
    w.box(w.length/2, z-.75, w.length+.3, depth*.55, .45, band, depth*.27)
    w.box(w.length/2, z-.3, w.length+depth, depth, .45, pale, depth*.5)


def tower(m):
    m.prism(LOWER, -2, SET, stone, terrace)
    m.prism(UPPER, SET, ROOF, stone, gravel)
    m.prism(BOW, -2, ROOF, stone, terrace)

    low, high, bow = m.walls(LOWER), m.walls(UPPER), m.walls(BOW)
    for k, w, n in ((1, low[0], 10), (2, low[2], 7)):
        office(m, w, k, GROUND, 9, n, .7, medallion=True)
        shopfront(m, w, n)
        w.box(w.length/2, GROUND-.55, w.length, .4, .5, pale, .22)
        cornice(m, w, SET+.3, .85)
    low[1].box(low[1].length/2, SET-.3, 1.8, .85, .6, pale, .4)
    for k, w, n in ((3, high[0], 10), (4, high[2], 7)):
        office(m, w, k, SET, 2, n, .76, pier=.16)
        w.box(w.length/2, ROOF-.3, w.length+.3, .4, .85, pale, .1)
    # The bowed south pavilion rises unbroken above the older roofs.
    office(m, bow[0], 5, GROUND, 11, 2, .62, medallion=True, pier=.12)
    for k in (1, 2, 3):
        w = bow[k]
        # Only the upper storeys clear the 1882 building behind.
        office(m, w, 5+k, GROUND+5*STOREY, 6, 1, .7, medallion=True, pier=0)
    office(m, bow[4], 9, GROUND+5*STOREY, 6, 2, .5, pier=0)
    for k in range(5):
        w = bow[k]
        cornice(m, w, ROOF+.1, .9)
        if m.detail:
            w.box(w.length/2, ROOF+1.0, w.length, .06, .06, lead, -.2)
            for i in range(1, int(w.length/.7)):
                w.panel(i*.7, ROOF+.25, .05, .8, lead, -.17)
        w.box(.3, ROOF+.2, .75, .75, 1.05, pale, -.1)
    # Plainer elevations face the alley and the rear court.
    for k, i, n, base in ((10, 13, 3, 0), (11, 12, 3, 1), (12, 10, 1, 3), (13, 8, 2, 4),
                          (14, 7, 1, 4)):
        w = low[i]
        office(m, w, k, GROUND+base*STOREY, 11-base, n, .46, pier=0)
    for i in range(5, 14):
        w = high[i]
        w.box(w.length/2, ROOF-.1, w.length, .3, .8, pale, -.15)
    # Entrance canopy recorded in the roof outline.
    m.box(-18.2, -14.35, 3.95, 3.0, 6.5, .55, lead, top="d7dbd8")
    m.box(-18.2, -14.35, 3.9, 2.4, 5.6, .05, lit("ffd9a0"), top=False)
    w = bow[0]
    w.panel(4.65, .1, 5.2, 3.6, lamp, .08)
    if m.detail:
        for s in (2.9, 4.65, 6.4):
            w.panel(s, .1, .14, 3.6, frame, .14)
        m.light(-18.6, -14.35, 3.4, 5, "ffcf90")
    # Stone link between the two buildings.
    m.prism([(-16, -18.5), (-16, -20.8), (-4.4, -20.8), (-4.4, -18.5)], -2, 21.6, stone, pale)


def rooftop(m):
    # The penthouse south wall runs parallel to Indiana Avenue.
    pent = [(16.4, 15.8), (-9.4, 15.8), (-9.4, -4.9), (16.4, 3.7)]
    m.prism(pent, ROOF, 45.2, "cdbfa8", gravel)
    for w in m.walls(pent):
        w.box(w.length/2, 44.95, w.length+.2, .3, .5, pale, .05)
    w = m.walls(pent)[2]
    for i in range(6):
        w.panel(2.2+i*4.1, ROOF+.2, 3.1, 2.5, room if i in (1, 4) else blue[i % 3], .05)
    # Pale paving marks the occupied terrace; the north side is gravel.
    m.cap([(-14.7, 8), (-14.7, -9.6), (-5, -9.6), (-5, -14.4), (.7, -14.7), (.5, -8.4),
           (5.9, -8.4), (11.2, -2), (12.4, -4.3), (17.6, -2.4), (16.6, 3.6), (16.4, 3.7),
           (-9.4, -4.9), (-9.4, 8)], ROOF+.06, terrace)
    # White shade roof over the terrace.
    shade = [(11, 1.6), (-7.2, -4.5), (-6.1, -8.3), (5.2, -4.6), (10.6, -1.4)]
    m.prism(shade, ROOF+2.75, ROOF+2.95, "f2f1ea", "f7f6f0", bottom=True)
    for x, y in ((-5.7, -8), (-.4, -6.2), (5, -4.5), (10.3, -1.5)):
        m.box(x, y, ROOF, .18, .18, 2.75, lead)
    # Open plant yard with two cooling towers.
    yard = [(28.9, 15.8), (16.6, 15.8), (16.6, 3.6), (28.9, 7.9)]
    for w in m.walls(yard):
        w.box(w.length/2, ROOF, w.length, .22, 3.0, "cdbfa8", 0, pale)
    for x in (22.9, 26.5):
        m.box(x, 11.8, ROOF, 3.2, 4.6, 2.5, "aeb5b5")
        m.column(x, 11.8, ROOF+2.5, 1.3, .35, "8b9496", 14 if m.detail else 8, cap="4a545a")
    m.box(18.8, 12.6, ROOF, 2.3, 4.2, 2.1, "7b8588")
    if m.detail:
        for i in range(5):
            m.beam((-8+i*2.2, 14, 45.2), (-8+i*2.2, 14, 46), .05, lead, 4)
        m.column(9, 9, 45.2, .12, .7, lead, 6)
        m.column(9, 9, 45.9, .2, .3, "e9ecea", 9, .75)
        for x, y in ((-14, 6), (-14, 2.4), (-14, -1.2), (-14, -4.8), (-10.4, -8),
                     (-12.2, -11.5), (-8, -11.8), (-9.8, -14.6)):
            m.box(x, y, ROOF+.68, 1.1, 1.1, .07, "4d5553")
            m.box(x, y, ROOF, .12, .12, .68, "4d5553", top=False, bottom=False)
        for x, y in ((-15.6, -10.8), (-6, -17.6)):
            m.box(x, y, ROOF, .9, .9, .7, "8d8573")
            m.column(x, y, ROOF+.7, .75, 1.1, "5c7f4c", 7, .3)
    flag(m, -13.6, -18.2, ROOF, 6.5, .62)
    m.column(-10, -18.2, ROOF, .06, 6.5, "faf0de", 6, .04)
    if m.detail:
        # The District's bands, seen from both sides.
        for i, tint in enumerate(("fff9ea", "c8443f", "fff9ea", "c8443f", "fff9ea")):
            z = ROOF+6.3-.28*i
            a, b = (-10, -18.2), (-7.9, -17.9)
            m.quad((*a, z-.28), (*b, z-.4), (*b, z-.12), (*a, z), tint)
            m.quad((*b, z-.4), (*a, z-.28), (*a, z), (*b, z-.12), tint)


def pane(m, w, s, z, width, h, key, arched=False):
    """A tall Victorian sash with a stone sill and brick hood."""
    tint = lamp if occupied(*key) else panes[key[-1] % 2]
    if not m.detail:
        w.panel(s, z, width, h, tint, .06)
        return
    if arched:
        w.arch(s, z-.06, width+.24, h+.2, sashes, .045, 6)
        w.arch(s, z, width, h, tint, .08, 6)
    else:
        w.panel(s, z+h, width+.7, .32, dark, .045)
        for k in (-1, 1):
            w.panel(s+k*(width/2+.27), z+h-.18, .24, .6, sand, .07)
        w.panel(s, z, width+.24, h+.1, sashes, .055)
        w.panel(s, z, width, h, tint, .085)
    w.panel(s, z+h*.52, width, .08, sashes, .11)
    w.box(s, z-.2, width+.45, .22, .17, sand, .1)


FLOORS = ((5.7, 2.55), (9.6, 2.45), (13.4, 2.35), (17.1, 1.95))


def victorian(m, w, key, spots, width=1.05, ground=True, paired=True):
    """Stacked windows. The fifth storey has paired round heads."""
    for i, s in enumerate(spots):
        if ground:
            pane(m, w, s, 1.1, width, 2.75, (key, i, 0))
        for j, (z, h) in enumerate(FLOORS):
            if j == 3 and paired:
                for k in (-1, 1):
                    pane(m, w, s+k*.46, z, .66, h, (key, i, j), True)
            else:
                pane(m, w, s, z, width, h, (key, i, j), j == 3)


def courses(m, w):
    if m.detail:
        for z in (4.75, 8.9, 12.75):
            w.panel(w.length/2, z, w.length, .13, dark, .03)
        w.panel(w.length/2, 19.6, w.length, .28, dark, .05)


def firemens(m):
    m.prism(BODY, -2, 20.3, red, cap=False)
    m.prism(BODY, 20.3, 22.9, slate, "e6e6df", roof=CROWN)
    walls = m.walls(BODY)
    west = walls[0]
    # Seventh Street: a gabled three-window end, then two broad bays.
    victorian(m, west, 21, (1.5, 3.1, 4.7), .82, False, False)
    victorian(m, west, 22, (8.2, 11.5), 1.05, False)
    for s, n in ((3.1, 5), (9.8, 5.4)):
        w = west
        w.panel(s, .3, n, 2.9, lamp if s < 4 else shop, .06)
        w.box(s, 3.35, n+.5, .5, .42, lead, .22)
        if m.detail:
            for k in (-.5, -.17, .17, .5):
                w.panel(s+k*n, .3, .16, 3.05, "2f5146", .11)
    for w in walls[:7]:
        courses(m, w)
        w.box(w.length/2, 20.05, w.length+.35, .5, .42, lead, .2)
    a, b, c = west.pt(.1, 20.4, .3), west.pt(6.1, 20.4, .3), west.pt(3.1, 22.7, .3)
    m.tri(a, b, c, red)
    ridge = (-11.5, west.xy(3.1)[1], 22.7)
    m.tri(a, c, ridge, slate)
    m.tri(c, b, ridge, slate)
    m.rail([a, c, b], .16, lead, 4)
    if m.detail:
        west.arch(3.1, 20.7, 1.2, .95, panes[0], .36, 6)
        west.box(6.45, -.2, .14, .16, 20.2, dark, .08)
    # Round-headed dormers in the slate.
    for s in (8.2, 11.4):
        x, y = west.xy(s)
        m.box(x+.95, y, 20.4, 1.3, 1.6, 1.25, lead)
        m.wall((x+.3, y+.8), (x+.3, y-.8)).arch(.8, 20.55, 1.25, 1.35, panes[1], .02, 6)
    m.box(-15.4, -30.6, 20.3, .8, 1.0, 4.0, red, top=dark)
    # Canted bay on Indiana Avenue.
    for k, i in enumerate((3, 4, 5)):
        w = walls[i]
        victorian(m, w, 24+k, (w.length/2,), .95, True, i == 4)
    m.prism([(-10.5, -36.2), (-9.3, -37.3), (-7.8, -36.8), (-7.6, -35.4), (-9.6, -34.6)],
            22.9, 23.3, lead, "d6d8d2")
    # Roof plant behind the parapet.
    m.box(-12.7, -30.8, 22.9, 1.9, 1.7, .8, "8b9496")
    m.box(-11.6, -25.2, 22.9, 2.2, 1.6, 1.1, "c9ccc6")
    corner(m)
    gabled(m)


def corner(m):
    """The faceted corner tower, its gilded dome and open lantern."""
    x, y = -14.85, -38.45
    m.prism(TURRET, -2, 21.1, red, cap=False)
    attic = grow(TURRET, -.12)
    m.prism(attic, 21.1, 24.6, red, cap=False)
    # Shared flaring cornices.
    m.prism(grow(TURRET, .1), 20.75, 21.35, lead, lead, roof=grow(TURRET, .5), bottom=True)
    m.prism(grow(TURRET, .05), 24.2, 25.1, lead, lead, roof=grow(TURRET, .75), bottom=True)
    m.prism(grow(TURRET, .3), 25.1, 26.2, lead, "c5cac7")
    for i, w in enumerate(m.walls(TURRET)[:4]):
        c = w.length/2
        wide = 1.2 if i == 1 else 1.05
        victorian(m, w, 30+i, (c,), wide, i != 1)
        courses(m, w)
        if i < 3:
            # Shallow stone hoods divide the third and fourth storeys.
            e = w.length-.12
            a, b, t = w.pt(.12, 12.6, .3), w.pt(e, 12.6, .3), w.pt(c, 13.05, .3)
            w.box(c, 12.42, w.length-.24, .3, .18, sand, .15)
            m.tri(a, b, t, red)
            m.quad(b, w.pt(e, 12.6), w.pt(c, 13.05), t, sand)
            m.quad(w.pt(.12, 12.6), a, t, w.pt(c, 13.05), sand)
    for i, w in enumerate(m.walls(attic)):
        pane(m, w, w.length/2, 21.9, 1.25, 1.75, (40, i), True)
    door = m.walls(TURRET)[1]
    door.panel(door.length/2, .05, 1.6, 3.45, "2f5146", .06)
    door.panel(door.length/2, .25, 1.2, 2.3, lamp, .1)
    door.panel(door.length/2, 4.55, 2.5, .95, "d8c5ae", .1)
    if m.detail:
        door.box(door.length/2, 5.5, 2.8, .34, .16, sand, .16)
        for k in (-.45, .45):
            m.light(*door.xy(door.length/2+k, .5), 3.9, 1.8, "ffd9a0", True)
    n = 24 if m.detail else 14
    m.column(x, y, 26.2, 2.7, .35, lead, n)
    m.lathe(x, y, [(2.5, 26.5), (2.62, 27.2), (2.5, 28.1), (2.1, 28.95), (1.5, 29.55),
                   (.95, 29.85)], gold, n)
    m.column(x, y, 29.8, 1.05, .3, lead, n//2)
    m.column(x, y, 30.1, .5, 1.6, "59646a", 8)
    for px, py in circle(x, y, .74, 8 if m.detail else 4):
        m.column(px, py, 30.1, .13, 1.6, lead, 5, cap=False)
    m.column(x, y, 31.7, .85, .3, lead, n//2, 1.02)
    m.dome(x, y, 32, .85, .85, gold, n//2, 4)
    m.column(x, y, 32.8, .07, 1.5, gold, 5, .02)


def gabled(m):
    """The narrow brick front beside it, with a pinnacled corner."""
    m.prism(GABLE, -2, 17.4, red, "cfcac0")
    front = m.walls(GABLE)[1]
    c = front.length/2
    # A steep slate roof runs back from the avenue behind the pale gable.
    ux, uy = -.325, .946
    a, b, t = front.pt(0, 17.4), front.pt(front.length, 17.4), front.pt(c, 21.3)

    def back(p, d=7.5):
        return (p[0]+ux*d, p[1]+uy*d, p[2])
    m.tri(front.pt(0, 17.4, .06), front.pt(front.length, 17.4, .06), front.pt(c, 21.3, .06), "d3d8da")
    m.quad(b, back(b), back(t), t, slate)
    m.quad(back(a), a, t, back(t), slate)
    m.tri(back(b), back(a), back(t), red)
    m.rail([front.pt(-.1, 17.3, .1), front.pt(c, 21.45, .1), front.pt(front.length+.1, 17.3, .1)],
           .14, lead, 4)
    for z in (8.7, 12.9, 16.9):
        front.box(c, z, front.length, .3, .35, sand, .1)
    front.arch(c, 4.7, 2.7, 3.7, sand, .05, 8)
    front.arch(c, 4.8, 2.3, 3.4, lamp, .1, 8)
    front.panel(c, .4, 2.9, 3.4, shop, .06)
    for j, z in enumerate((9.6, 13.7)):
        for k in (-1, 0, 1):
            pane(m, front, c+k*.95, z, .68, 2.5, (50, k+1, j), True)
    px, py = front.xy(.1, .05)
    n = 12 if m.detail else 7
    m.column(px, py, 11.6, .1, 1.1, sand, n, .5, cap=False)
    m.column(px, py, 12.7, .5, 5.2, red, n)
    m.column(px, py, 17.9, .55, .25, lead, n)
    m.column(px, py, 18.1, .36, 1.9, lead, n)
    m.column(px, py, 20, .46, 2.9, lead, n, 0)


def build(m):
    tower(m)
    rooftop(m)
    firemens(m)
