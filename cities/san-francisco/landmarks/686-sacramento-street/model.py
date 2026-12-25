"""686 Sacramento Street. Metres, see source.json.

Local -Y faces Sacramento Street. Three sawtooth monitors face north, away
from the street, behind a flat front roof.
"""
from art import glass, metal, warm, window

FRONT = [(-6.6, -8.85), (7.41, -8.64)]
RING = FRONT+[(7.29, -4.2), (6.17, -3.9), (6.17, 8.9), (-6.08, 9.45), (-6.35, 4.4)]
ROOF, PARAPET = 7.6, 9.0

PLACE = dict(name="686 Sacramento Street", at=[-122.4042724, 37.7937783], angle=9.4,
             group="building", order=90, view=[0, -5.5, 5, 20.9, 44, 48], detail=60,
             replace=[[0, 0, 10, 14]])

CREAM, PALE, SHADE = "cdc3ae", "d9d0bd", "b3a893"
RED, BANNER = "8c2f33", "9c2438"
MEMBRANE, PARTY = "d9dad6", "b9b3a6"
FRAME = "2f3233"
PANE = glass("3f4d52")

# Laser profile, front to back: foot of slope, ridge, foot of the glazed drop.
TEETH = ((-5.0, 7.66, -.62, 9.64, 7.9), (.55, 7.9, 3.88, 9.7, 7.95), (4.8, 7.98, 7.6, 9.55, 7.95))
# Piers from the west end, measured along the front.
PIERS = ((.28, .56), (4.4, .5), (8.8, .5), (13.62, .78))
BAYS = [(a+w/2, b-v/2) for (a, w), (b, v) in zip(PIERS, PIERS[1:])]


def west(y):
    """The party wall line, very slightly bent."""
    a, b = ((-6.6, -8.85), (-6.35, 4.4)) if y < 4.4 else ((-6.35, 4.4), (-6.08, 9.45))
    return a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1])


def street(m):
    wall = m.wall(*FRONT)
    mid, run = wall.length/2, wall.length
    for i, (a, b) in enumerate(BAYS):
        c, w = (a+b)/2, b-a
        lite = w/3
        # Upper floor. Broad openings with three sashes each.
        wall.panel(c, 4.2, w, 2.45, PANE, .04)
        for j in ((1,), (), (0, 1))[i]:
            wall.panel(a+lite*(j+.5), 4.28, lite-.2, 2.28, window("8a7a62"), .08)
        # Shopfront below, with a row of small transom lights.
        wall.panel(c, .55, w, 3.05, glass("333e42"), .04)
        if i:
            wall.panel(a+lite*(i-.5), .8, lite-.2, 1.9, warm("89694a"), .08)
        if m.detail:
            for j in range(1, 3):
                wall.box(a+lite*j, 4.2, .15, .14, 2.45, FRAME, .07)
                wall.box(a+lite*j, .55, .12, .14, 3.05, FRAME, .07)
            for j in range(3):                              # halved transom lights
                wall.panel(a+lite*(j+.5), 2.86, .07, .74, FRAME, .12)
            wall.panel(c, 5.95, w, .09, FRAME, .13)
            wall.panel(c, 4.2, w, .1, FRAME, .13)
            wall.box(c, 2.72, w, .18, .14, CREAM, .1)
            wall.box(c, 4.02, w+.06, .34, .18, PALE, .13)
        if i:
            wall.box(c, -1.2, w, .2, 1.75, "7c3a37", .06)      # red stall riser
    # Entry in the west bay, beside a blank red panel.
    a, b = BAYS[0]
    wall.panel(a+.52, .1, .95, 2.55, RED, .13)
    wall.panel(a+2.55, 0, 1.7, 2.6, glass("20282b"), .12)
    if m.detail:
        for s in (1.7, 2.55, 3.4):
            wall.box(a+s, 0, .1, .1, 2.6, FRAME, .15)
        wall.box(a+2.55, 2.6, 1.8, .12, .12, FRAME, .15)
    for s, w in PIERS:
        wall.box(s, -1.2, w, .36, 7.9, CREAM, .1)
        if m.detail:
            wall.box(s, -1.2, w+.08, .44, 1.65, SHADE, .12)
    # Red fascia between plain bands. The lettering is left out.
    wall.box(mid, 3.6, run, .26, .42, CREAM, .08)
    wall.box(mid, 6.65, run, .4, .28, PALE, .12)
    wall.box(mid, 6.93, run, .16, .72, CREAM, .04)
    wall.panel(mid, 6.98, run-1.1, .6, RED, .15)
    # Cornice, then a plain parapet set back above it.
    wall.box(mid, 7.65, run, .5, .3, SHADE, .15)
    wall.box(mid, 7.95, run, .8, .26, CREAM, .27)
    wall.box(mid, 8.21, run, 1.05, .27, PALE, .36)
    # Two blank banners stand square to the front on the middle piers.
    for s, _ in PIERS[1:3]:
        x, y = wall.xy(s, 1.12)
        m.box(x, y, 3.75, .07, 1.35, 2.7, BANNER, wall.angle)
        if m.detail:
            for z in (3.72, 6.46):
                m.beam(wall.pt(s, z, .2), wall.pt(s, z, 1.88), .035, FRAME, 4)


def monitors(m):
    """Slopes rise toward the rear and drop at a north-facing strip of glass."""
    east = 5.95
    for k, (y0, z0, y1, z1, foot) in enumerate(TEETH):
        x0, x1 = west(y0)+.2, west(y1)+.2
        y2 = y1+.3
        m.quad((x0, y0, z0), (east, y0, z0), (east, y1, z1), (x1, y1, z1), MEMBRANE)
        m.quad((x1, y1, z1), (east, y1, z1), (east, y2, z1-.04), (x1, y2, z1-.04), "c6c8c4")
        m.quad((east, y2, ROOF), (x1, y2, ROOF), (x1, y2, z1-.04), (east, y2, z1-.04), "a8aaa6")
        for x, flip in ((x1, True), (east, False)):          # closed ends
            p = [(x, y0, ROOF), (x, y2, ROOF), (x, y2, z1-.04), (x, y1, z1), (x, y0, z0)]
            if flip:
                p = p[::-1]
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i+1], "c9c8c1")
        wall = m.wall((east, y2), (x1, y2))
        unit = wall.length/3
        h = z1-foot-.42
        for i in range(3):                                   # three glazed groups per monitor
            s = unit*(i+.5)
            wall.panel(s, foot+.2, unit-.55, h, glass("4b5c63"), .04)
            if (i+k*2) % 5 == 1:
                wall.panel(s-unit*.16, foot+.26, unit*.3, h-.12, window("93866f"), .07)
            if m.detail:
                for j in range(1, 5):
                    wall.panel(s-(unit-.55)/2+(unit-.55)*j/5, foot+.2, .06, h, "d1d3cf", .1)


def roof(m):
    # Party parapet to the west, a low kerb at the taller eastern neighbor.
    for a, b in ((-8.5, 4.4), (4.4, 9.2)):
        w = m.wall((west(b), b), (west(a), a))
        w.box(w.length/2, ROOF, w.length, .24, PARAPET-ROOF, PARTY, -.13, top="d8d5cb")
    m.box(7.2, -6.35, ROOF, .24, 4.2, .4, PARTY)
    m.box(6.06, 2.4, ROOF, .2, 12.5, .3, PARTY)
    back = m.wall(RING[4], RING[5])
    back.box(back.length/2, ROOF, back.length, .3, 1.45, PARTY, -.16, top="d8d5cb")
    front = m.wall(*FRONT)
    front.box(front.length/2, ROOF, front.length, .55, PARAPET-ROOF, CREAM, -.28, top="d8d5cb")
    # Raised rooflight on the flat front roof, two low glazed peaks on one kerb.
    x, y, w, d = -.45, -5.2, 2.45, 3.0
    m.box(x, y, ROOF, w, d, 1.2, "a9aca9", top="8b9090", bottom=False)
    for i in (-1, 1):
        c = x+i*w/4
        base = [(c-.58, y-1.42), (c+.58, y-1.42), (c+.58, y+1.42), (c-.58, y+1.42)]
        top = [(c-.12, y-1.0), (c+.12, y-1.0), (c+.12, y+1.0), (c-.12, y+1.0)]
        m.prism(base, ROOF+1.21, ROOF+1.8, glass("66757a"), cap=metal("a5aaa8"), roof=top)
    # Low dark hatch near the southeast corner and a small vent to the west.
    m.box(5.2, -6.7, ROOF, 1.7, 1.6, .22, "8f9391", top=glass("333c40"), bottom=False)
    m.column(-4.9, -6.4, ROOF, .22, .5, metal("8d9392"), 8 if m.detail else 5)
    if m.detail:
        m.column(-4.9, -6.4, ROOF+.5, .32, .1, metal("a9afad"), 8)
        for y in (-7.4, -5.9):                               # membrane seams
            m.box(-3.95, y, ROOF, 4.2, .07, .03, "c5c7c2", bottom=False)
            m.box(2.6, y, ROOF, 3.2, .07, .03, "c5c7c2", bottom=False)
        for y in (.05, 4.45, 8.3):                           # gutters below the glass
            m.box(-.2, y, ROOF, 12, .3, .36, "aeb0ac", bottom=False)


def build(m):
    m.prism(RING, -1.2, ROOF, PARTY, cap=MEMBRANE)
    front = m.wall(*FRONT)
    front.panel(front.length/2, -1.2, front.length, ROOF+1.2, CREAM, .015)
    street(m)
    monitors(m)
    roof(m)
