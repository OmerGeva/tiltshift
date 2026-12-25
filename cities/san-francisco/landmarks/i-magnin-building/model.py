"""I. Magnin Building, 233 Geary Street. Local metres above the site grade.

+Y faces Geary Street and Union Square, +X faces Stockton Street. The lot is a
137.5 ft square, so both street fronts share one recipe. See source.json.
"""
from math import cos, pi, sin
from art import glass, lit, metal, warm, window

H = 20.96                 # half the surveyed square
DECK, TOP = 43.65, 48.9   # main roof and parapet
PLACE = dict(name="I. Magnin Building", at=[-122.40688627, 37.78725303],
             angle=9.043, group="building", order=98,
             view=[0, 0, 24, 18.1, 57, 212], detail=60,
             replace=[[[-H, -H], [H, -H], [H, H], [-H, H]]])

MARBLE = "e4e1d9"         # large smooth panels, so no block pattern
COPING = "f0eee7"
STUCCO = "dcd9d0"
GRANITE = metal("25272b")
FRAME = metal("a9afb3")
PANE = glass("3c4c58")
STEEL = metal("9da2a2")

R = .9                    # rounded corner at Geary and Stockton
CORNER = [(H-R+R*cos(pi*i/8), H-R+R*sin(pi*i/8)) for i in range(5)]
PLAN = [(-H, -H), (H, -H), *CORNER, (-H, H)]

PITCH, WIDE = 4.55, 2.35
# Sill and height for floors 3 to 10. The lower two are tall.
FLOORS = [(9.7, 4.15), (14.95, 4.15)] + [(20.55+4.04*i, 2.5) for i in range(6)]
# Occupied rooms as floor, bay. Shared by both detail levels.
LIT = ({(0, 1), (0, 5), (1, 3), (2, 6), (3, 0), (3, 4), (4, 2), (5, 5), (6, 1), (7, 6)},
       {(0, 3), (1, 0), (1, 6), (2, 2), (3, 5), (4, 7), (5, 1), (5, 4), (7, 3)})


def grade(x, y):
    """Sidewalk height fitted to the terrain. Stockton falls to the south."""
    if y > H-1.5:
        return .38 + (H-x)/(2*H)*.77
    return .38 - (H-y)/(2*H)*1.5


def storefront(m, wall, face):
    """Three double-height bays with two square show windows between them."""
    n = wall.length

    def opening(s, w, low, high, paint, out):
        a, b = s-w/2, s+w/2
        za, zb = (grade(*wall.xy(t)) + low for t in (a, b))
        m.quad(wall.pt(a, za, out), wall.pt(b, zb, out),
               wall.pt(b, high, out), wall.pt(a, high, out), paint)

    # The dark granite plinth follows the sloping pavement.
    ends = [grade(*wall.xy(t)) for t in (0, n)]
    m.quad(wall.pt(0, -3, .1), wall.pt(n, -3, .1), wall.pt(n, ends[1]+.6, .1),
           wall.pt(0, ends[0]+.6, .1), GRANITE)
    # Distances run from the wall's own start, but the bays are laid out from
    # the lot's edges. Only the north wall begins at the rounded corner.
    shift = R if face == 0 else 0
    for i, middle in enumerate((5.1, H, 2*H-5.1)):
        s = middle-shift
        service = face == 1 and i == 0
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*3.62, -1.4, .36, .34, 9.4, GRANITE, .1)
            wall.box(s, 7.66, 6.9, .34, .34, GRANITE, .1)
            wall.box(s, 4.35, 6.9, .2, .75, GRANITE, .1)
        opening(s, 7.6, .02, 8, GRANITE, .12)
        if service:
            opening(s-2, 2.2, .1, 3.4, metal("4a4d50"), .16)
            opening(s+2, 1.5, .1, 3.4, metal("4a4d50"), .16)
            continue
        for k in range(3):
            at = s+(k-1)*2.25
            door = k == 1
            opening(at, 2.05, .12 if door else .5, 4.2,
                    PANE if door or (i, k, face) in ((0, 0, 0), (2, 2, 1)) else warm("d9b98a"), .16)
            wall.panel(at, 5.25, 2.05, 2.25, window("7c7768") if k == (i+face) % 3 and i != 1 else PANE, .16)
    for middle in (11.15, 15.0, 2*H-15.0, 2*H-11.15):
        s = middle-shift
        opening(s, 3.1, .75, 4.75, GRANITE, .12)
        opening(s, 2.5, 1.1, 4.4, warm("c9ad84") if middle in (11.15, 2*H-15.0) else PANE, .17)
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*1.42, 1.3, .26, .24, 3.45, GRANITE, .12)


def facade(m, wall, face):
    shift = R if face == 0 else 0
    for f, (z, h) in enumerate(FLOORS):
        for bay in range(8):
            s = H-shift + (bay-3.5)*PITCH
            pane = window("6f6c60") if (f, bay) in LIT[face] else PANE
            if m.detail:
                # Pflueger's sashes stand proud of the marble.
                for side in (-1, 1):
                    a, b = s+side*WIDE/2, s+side*(WIDE/2+.09)
                    lo, hi = min(a, b), max(a, b)
                    m.quad(wall.pt(lo, z, .2), wall.pt(hi, z, .2),
                           wall.pt(hi, z+h, .2), wall.pt(lo, z+h, .2), FRAME)
                    edge = [wall.pt(b, z, .2), wall.pt(b, z, 0),
                            wall.pt(b, z+h, 0), wall.pt(b, z+h, .2)]
                    m.quad(*(edge if side > 0 else edge[::-1]), FRAME)
                wall.box(s, z-.1, WIDE+.18, .24, .1, FRAME, .1)
                wall.box(s, z+h, WIDE+.18, .24, .1, FRAME, .1)
            wall.panel(s, z, WIDE, h, pane, .17)
    storefront(m, wall, face)
    # A line of slots below the coping reads as a balustrade against the sky.
    if m.detail:
        count = 18
        gap = (2*H-1.6)/count
        for i in range(count+1):
            s = .8-shift+i*gap
            wall.box(s, TOP-.85, .55, .42, .55, COPING, -.23, False)


def parapets(m):
    t = .46
    low = TOP-.85 if m.detail else TOP
    inner = [(-H+t, -H+t), (H-t, -H+t), (H-t, H-t), (-H+t, H-t)]
    # Street faces and the blank party walls.
    n = len(PLAN)
    for i, (a, b) in enumerate(zip(PLAN, PLAN[1:]+PLAN[:1])):
        street = 0 < i < n-1
        top = low if street else 46.4 if i == n-1 else TOP
        m.quad((*a, -3), (*b, -3), (*b, top), (*a, top), MARBLE if street else STUCCO)
    # Inner faces and copings of the two street parapets.
    m.quad((H-t, H-t, DECK), (H-t, -H, DECK), (H-t, -H, low), (H-t, H-t, low), STUCCO)
    m.quad((-H, H-t, DECK), (H-t, H-t, DECK), (H-t, H-t, low), (-H, H-t, low), STUCCO)
    rim = [(H, -H), *CORNER, (-H, H), (-H, H-t), (H-t, H-t), (H-t, -H)]
    m.cap(rim, low, COPING)
    if m.detail:
        m.prism(rim, TOP-.3, TOP, COPING, bottom=True)
    # The west parapet steps down in the middle for ductwork.
    m.quad((-H+t, H, DECK), (-H+t, -H, DECK), (-H+t, -H, 46.4), (-H+t, H, 46.4), STUCCO)
    m.quad((-H, -H, 46.4), (-H+t, -H, 46.4), (-H+t, H, 46.4), (-H, H, 46.4), COPING)
    for lo, hi in ((-H, -9.3), (6.2, H-t)):
        m.box(-H+t/2, (lo+hi)/2, 46.4, t, hi-lo, TOP-46.4, STUCCO, top=COPING, bottom=False)
    # The south wall shows above the roof on either side of the plant rooms.
    for lo, hi, z in ((-H+t, -13.4, 48.4), (16, H-t, 47.55)):
        m.box((lo+hi)/2, -H+t/2, z, hi-lo, t, TOP-z, STUCCO, top=COPING, bottom=False)


def block(m, x0, y0, x1, y1, z, top, paint, roof):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=roof, bottom=False)


def dish(m, x, y, z, r):
    ring = [(x+r*cos(2*pi*i/12), y+.35*r*sin(2*pi*i/12)+.3, z+r*sin(2*pi*i/12))
            for i in range(12)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((x, y-.15, z), a, b, "b9bab5")
        m.tri((x, y-.15, z), b, a, "b9bab5")
    m.beam((x, y, z-r-.4), (x, y, z), .08, STEEL, 4)


def roof(m):
    m.cap([(-H+.46, -H), (H-.46, -H), (H-.46, H-.46), (-H+.46, H-.46)], DECK, "8d8b84")
    # Glazed eleventh floor in the southeast quarter, then its plant rooms.
    house = 47.55
    block(m, -6.9, -12.8, H-.46, 2.4, DECK, house, "e3e0d8", "77716c")
    block(m, 15.7, 2.4, H-.46, 4.7, DECK, 47, "e3e0d8", "aaa79f")
    block(m, 16, -H+.05, H-.46, -12.8, DECK, house, "e3e0d8", "655c5a")
    shed = [(1.1, -12.8), (9.5, -12.8), (9.5, -.4), (1.1, -.4)]
    m.sides(shed, house, shed, 51.05, metal("c3c7c5"))
    m.quad((1.1, -12.8, 51.45), (9.5, -12.8, 51.45), (9.5, -.4, 51.05), (1.1, -.4, 51.05),
           "cfd1cc")
    for x, back in ((1.1, True), (9.5, False)):
        tri = [(x, -12.8, 51.05), (x, -.4, 51.05), (x, -12.8, 51.45)]
        m.tri(*(tri[::-1] if back else tri), metal("d4d7d5"))
    block(m, 1.3, -H+.05, 16, -12.8, DECK, 55.35, STUCCO, "aaa7a0")
    block(m, -13.4, -H+.05, 1.3, -12.8, DECK, 52.0, STUCCO, "9b9992")
    block(m, -8.45, -19.3, -3, -13.7, 52.0, 54.35, "d2cfc7", "a5a39c")
    block(m, -H+.46, -H+.05, -13.4, -9.4, DECK, 48.4, STUCCO, "8f8d86")
    # Air handlers behind the Geary parapet and along the west wall.
    for x in (-4.4, 0.6):
        for y in (10.1, 14.0):
            block(m, x-2, y-1.5, x+2, y+1.5, DECK+.5, 46.2, STEEL, "b9bbb7")
    block(m, -20.2, 7.2, -17.5, 17, DECK, 48.2, "c5c3bc", "aaa9a3")
    # One flagpole at the middle of each street parapet and a tall mast.
    for x, y, z, top, r in ((-.6, 19.85, DECK, 61.9, .11), (19.75, -.9, house, 61.4, .11),
                            (12.4, -1.8, house, 75.6, .17)):
        m.beam((x, y, z), (x, y, top), r, metal("d3d5d2"), 5 if m.detail else 3, r*.55)

    north = m.wall((15.7, 2.4), (-6.9, 2.4))
    west = m.wall((-6.9, 2.4), (-6.9, -12.8))
    for wall, bays, on in ((north, 5, 3), (west, 3, 1)):
        step = wall.length/bays
        for i in range(bays):
            s = (i+.5)*step
            wall.panel(s, DECK+.35, step-.8, 2.95, window("7a7565") if i == on else PANE, .05)
            if m.detail:
                for k in (-1, 0, 1):
                    wall.panel(s+k*(step-.8)/4, DECK+.35, .07, 2.95, "e8e6df", .08)
                wall.panel(s, DECK+1.75, step-.8, .07, "e8e6df", .09)
    if not m.detail:
        return
    for a, b in (((16, 2.2), (-6.7, 2.2)), ((-6.7, 2.2), (-6.7, -12.6))):
        for z in (.55, 1.05):
            m.beam((*a, house+z), (*b, house+z), .035, STEEL, 3)
        for i in range(8):
            x, y = (p+(q-p)*i/7 for p, q in zip(a, b))
            m.beam((x, y, house), (x, y, house+1.05), .035, STEEL, 3)
    dish(m, -4.7, .4, house+1.9, 1.3)
    dish(m, -2, .6, house+1.4, .8)
    # Fans, the open steel dunnage beside them, ducts and small curbs.
    for x in (-4.4, 0.6):
        for y in (10.1, 14.0):
            for dx in (-1, 1):
                m.column(x+dx, y, 46.2, .78, .3, metal("767b7c"), 10, cap="484c4e")
    for y in (13.2, 16.3, 19.2):
        m.box(10.6, y, 45.2, 13.2, .26, .32, STEEL)
    for x in (4.2, 8.5, 12.8, 17):
        m.box(x, 16.2, 44.9, .26, 6.2, .3, STEEL)
        for y in (13.2, 19.2):
            m.box(x, y, DECK, .24, .24, 1.3, STEEL, top=False, bottom=False)
    block(m, 9.2, 16.8, 13, 18.8, 45.52, 46.7, "d9d8d2", "8c6660")
    block(m, -18.9, -7.6, -17.7, 6.4, DECK+.6, 45.9, STEEL, "b3b5b1")
    block(m, -17.7, -2, -13.5, -.9, DECK+.5, 45.3, STEEL, "b3b5b1")
    block(m, -16.8, 12.4, -14.6, 15.2, DECK, 45.3, STEEL, "a4a6a2")
    block(m, -12.6, 16.2, -7.6, 18.3, DECK, 45.4, "c9c7c0", "a9a7a0")
    for x, y in ((-16.8, -19), (-16.8, -15.6), (-16.8, -12.2)):
        m.box(x, y, 48.4, 3.2, 1.7, .9, STEEL, bottom=False)
    for x, y, z, w in ((4.6, -17, 55.35, 2.2), (10.8, -17.4, 55.35, 2.8),
                       (-11.2, -17, 52, 2), (-.9, -16.4, 52, 1.6)):
        m.box(x, y, z, w, 1.8, 1.1, STEEL, bottom=False)


def build(m):
    parapets(m)
    facade(m, m.wall((H-R, H), (-H, H)), 0)
    facade(m, m.wall((H, -H), (H, H-R)), 1)
    roof(m)
    for wall, s in ((m.wall((H-R, H), (-H, H)), H-R), (m.wall((H, -H), (H, H-R)), H)):
        x, y = wall.xy(s, 1.6)
        m.light(x, y, grade(*wall.xy(s))+3, 7, "ffcf96")
