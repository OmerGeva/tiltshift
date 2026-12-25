"""75 Hawthorne Street (Hawthorne Plaza), original geometry in metres.

Local -X faces Hawthorne Street. Every tier is symmetric about both axes.
See source.json for measurements and estimates.
"""
from art import glass, lit, metal, rectangle, window

PLACE = dict(
    name="75 Hawthorne Street", at=[-122.39803318, 37.78545756], angle=44.93,
    group="building", order=95, view=[0, 0, 42, 18.05, 56, 62], detail=54,
    replace=[[[-26.3, -19.3], [26.3, -19.3], [26.9, 21.5], [-26.3, 21.5]]],
)

STONE, JOINT, DECK = "ece3d4", "c9bfae", "c3beb4"
PANE = [glass("5c8a88"), glass("4f7b7d"), glass("6a9793")]
ROOM = [window("6b8f88"), window("738f82")]
CROWN, MULLION = glass("4c6f7b"), metal("8fa3a7")
SPANDREL, LOUVRE = "b4b3aa", "77736b"
FLOOR, BASE = 3.81, 6.75           # five floors reach the first terrace
T1, T2, T3, T4 = 25.8, 37.1, 60.0, 71.5
SHOULDER, ROOF = 75.3, 82.9


def symmetric(quarter):
    """Mirror a +X +Y corner path (from the X axis to the Y axis) twice."""
    a = quarter
    b = [(-x, y) for x, y in a[::-1]]
    return a + b + [(-x, -y) for x, y in a] + [(x, -y) for x, y in a[::-1]]


FULL = rectangle(0, 0, 52.5, 38.5)
CROSS = symmetric([(26.25, 15.75), (18.9, 15.75), (18.9, 19.25)])
UPPER = symmetric([(26.25, 11.75), (22.75, 11.75), (22.75, 15.75)])


def occupied(face, floor, bay):
    """A stable, sparse scatter of late rooms, the same at both scales."""
    n = (face*7919 + floor*104729 + bay*1299709 + floor*bay*611 + 37) & 0xffffffff
    n = ((n ^ (n >> 7))*2654435761) & 0xffffffff
    return (n >> 16) % 100 < 15, (n >> 9) % 3


def pane_for(face, floor, bay):
    on, tone = occupied(face, floor, bay)
    return ROOM[tone & 1] if on else PANE[tone]


def punched(m, w, face, lo, hi, first, skip=lambda s, z: False):
    """Square office windows, one to a 3.8 m bay, with a shadowed head."""
    if w.length < 2:
        return
    floors = round((hi-lo)/FLOOR)
    rise = (hi-lo)/floors
    count = max(1, round(w.length/3.85))
    step = w.length/count
    wide = min(2.45, step*.64)
    for f in range(floors):
        z = lo + f*rise
        if m.detail:
            w.panel(w.length/2, z-.07, w.length, .14, JOINT, .04)
        for b in range(count):
            s = (b+.5)*step
            if skip(s, z):
                continue
            w.panel(s, z+1.0, wide, 2.05, pane_for(face, first+f, b), .06)
            if m.detail:
                w.panel(s, z+2.9, wide, .15, "746f66", .09)
                # Air grilles sit under the paired central bays only.
                if count >= 8 and abs(b-(count-1)/2) < 2.1:
                    w.panel(s, z+.28, wide, .42, LOUVRE, .07)


def grouped(m, w, face, s, z, first):
    """Two storeys joined in one broad opening with a pale metal spandrel."""
    width, tall = 6.3, 2*FLOOR-1.25
    pane = (tall-1.5)/2
    w.panel(s, z+.65, width, tall, SPANDREL, .05)
    for f in range(2):
        for k in range(3):
            w.panel(s+(k-1)*width/3, z+.65+f*(pane+1.5), width/3-.12, pane,
                    pane_for(face, first+f, 20+k+int(s)), .09)
    if m.detail:
        w.panel(s, z+.65+tall-.16, width, .16, "746f66", .12)


def crown(m):
    """A glazed box that folds back at 52 degrees behind a pale roof rim."""
    low, high = rectangle(0, 0, 48, 27.4), rectangle(0, 0, 37.4, 16.6)
    m.sides(low, T3, low, SHOULDER, CROWN)
    m.sides(low, SHOULDER, high, ROOF+.7, CROWN)
    m.cap(high, ROOF, "dedbd2")
    # The rim turns inside to screen the roof edge.
    inner = rectangle(0, 0, 36.6, 15.8)
    m.sides(high[::-1], ROOF, high[::-1], ROOF+.7, "d8d5cc")
    m.cap(high, ROOF+.72, "e6e2d8", [inner[::-1]])

    def at(i, t, v, out=.07):
        """Along edge i of the crown, at height share v of the slope."""
        j = (i+1) % 4
        p = [low[i][k]+(high[i][k]-low[i][k])*v for k in (0, 1)]
        q = [low[j][k]+(high[j][k]-low[j][k])*v for k in (0, 1)]
        nx, ny = ((0, -1), (1, 0), (0, 1), (-1, 0))[i]
        return (p[0]+(q[0]-p[0])*t+nx*out, p[1]+(q[1]-p[1])*t+ny*out,
                SHOULDER+(ROOF+.7-SHOULDER)*v+out*.7)

    for i, w in enumerate(m.walls(low)):
        w.panel(w.length/2, SHOULDER-.2, w.length, .28, MULLION, .07)
        if not m.detail:
            continue
        for v in (.34, .67):
            m.quad(at(i, 0, v), at(i, 1, v), at(i, 1, v+.018), at(i, 0, v+.018), MULLION)
        n = round(w.length/3.85)
        for k in range(1, n):
            t, e = k/n, .055/w.length
            m.quad(at(i, t-e, 0), at(i, t+e, 0), at(i, t+e, 1), at(i, t-e, 1), MULLION)
        for z in range(1, 8):
            w.panel(w.length/2, T3+z*FLOOR/2, w.length, .1, MULLION, .05)
        for k in range(1, 2*n):
            w.panel(k*w.length/(2*n), T3, .1, SHOULDER-T3, MULLION, .055)


def entrance(m):
    """Raised brick forecourt, planters, steps and the recessed doors."""
    brick, wall, plant = "a9614c", "c9c3b7", "5f7f4e"
    m.box(-30.5, -4, -2.5, 8.4, 15.6, 3.3, wall, top=brick)
    m.box(-24.7, 0, -2.5, 3.2, 6.58, 3.3, wall, top=brick)
    for k in range(4):
        m.box(-35.1-k*.45, -1.2, -2.5, .9, 8.4, 3.12-.2*(k+1), "b9b5ab")
    for y, d in ((-9.6, 4.6), (4.9, 3.4)):
        m.box(-32, y, -2.5, 7.2, d, 4.0, wall, top="756a57")
        m.box(-32, y, 1.5, 6.4, d-.8, .75, plant)
        if m.detail:
            for k in range(5):
                m.ellipsoid(-34.4+k*1.2, y+(.35 if k % 2 else -.3), 2.25, .85, .9, .6,
                            ("698a55", "587848")[k % 2], n=6, rows=3)
    # Doors stand in the back of the portal.
    m.quad((-23.2, 3.1, .8), (-23.2, -3.1, .8), (-23.2, -3.1, 5.7), (-23.2, 3.1, 5.7),
           window("8a9a90"))
    if m.detail:
        for k in range(5):
            m.box(-23.32, -3.1+k*1.55, .8, .16, .13, 4.9, "e9e7df")
        m.box(-23.32, 0, 3.05, .16, 6.2, .16, "e9e7df")
        for y in (-3.1, 3.1):
            m.beam((-36.4, y, 1.0), (-34.7, y, 1.7), .05, metal("bcc0c0"), 4)
    m.light(-25.2, 0, 5.3, 7, "ffcf96")


def rooftop(m):
    """Screened plant, two taller cooling units and the window-washing rig."""
    screen, unit, dark = "cfcdc5", metal("b7bbb9"), "596267"
    m.box(-4.4, -.1, ROOF, 19.8, 8.2, 4.2, screen, top="8f9391", bottom=False)
    m.box(-8.1, -.4, ROOF+4.2, 6.2, 3.7, 2.7, unit, bottom=False)
    m.box(-2.9, 2.5, ROOF+4.2, 3.0, 1.0, 1.7, unit, bottom=False)
    m.box(9.9, -.1, ROOF, 7.0, 7.4, 5.1, screen, top=dark, bottom=False)
    m.box(8.0, 5.5, ROOF, 4.0, 2.7, 3.7, unit, bottom=False)
    # Rig parked across the parapet towards the southeast side.
    m.box(6.1, -5.4, ROOF, 1.5, 1.5, 4.0, unit, bottom=False)
    m.beam((6.5, -4.6, 87.2), (4.2, -14.9, 87.2), .33, metal("d3d4cf"), 4)
    if m.detail:
        for x in (-9.65, -6.55):
            m.column(x, -.4, ROOF+6.9, 1.2, .22, dark, 10)
        for k in range(5):
            m.box(1.2, -3+k*1.35, ROOF+4.2, 5.4, .55, .35, unit, bottom=False)
        for z in (1.2, 2.2, 3.2):
            for w in m.walls(rectangle(-4.4, -.1, 19.8, 8.2)):
                w.panel(w.length/2, ROOF+z, w.length, .12, "aaa9a2", .05)
        for x, y in ((-15, 5.6), (-15, -6), (14.8, -5.8)):
            m.box(x, y, ROOF, 1.7, 1.3, .9, unit, bottom=False)


def build(m):
    # Ground storey, with a real recess at the door and the northwest ledge.
    portal = [(-26.25, 3.3), (-23.15, 3.3), (-23.15, -3.3), (-26.25, -3.3)]
    ground = [(-26.25, -19.25), (26.25, -19.25), (26.25, 21.4), (-26.25, 21.4)] + portal
    m.prism(ground, -3, BASE, STONE, DECK)
    m.box(-24.7, 0, 5.75, 3.1, 6.6, 1.0, STONE, top=False)
    # Main terraces. Each cap is mostly hidden beneath the next tier.
    m.prism(FULL, BASE, T1, STONE, DECK)
    m.prism(CROSS, T1, T2, STONE, DECK)
    m.prism(UPPER, T2, T3, STONE, DECK)
    crown(m)

    fronts = m.walls(FULL)
    for i, w in enumerate(fronts):
        end = i in (1, 3)
        # The five-storey 95 Hawthorne building joins the south corner.
        joined = (lambda s, z: s < 19.6 and z < 24) if i == 0 else (lambda s, z: False)
        if end:
            for k in range(5):
                s = w.length*(k+.5)/5
                grouped(m, w, i, s, BASE, 2)
                if i == 3 and k == 2:
                    continue
                if i == 3 or k % 2 == 0:
                    w.panel(s, .9, 6.1, 4.7, PANE[1], .06)
                    if m.detail:
                        for q in (-1, 0, 1):
                            w.panel(s+q*2.03, .9, .12, 4.7, "dddcd4", .1)
                        w.panel(s, 3.8, 6.1, .12, "dddcd4", .1)
            grouped(m, w, i, w.length/2, BASE+2*FLOOR, 4)
            punched(m, w, i, BASE+2*FLOOR, T1, 4,
                    lambda s, z, c=w.length/2: abs(s-c) < 3.8 and z < BASE+4*FLOOR-.5)
        else:
            punched(m, w, i, BASE, T1, 2, joined)
    for face, w in enumerate(m.walls(CROSS)):
        punched(m, w, 10+face, T1, T2, 7)
    for face, w in enumerate(m.walls(UPPER)):
        punched(m, w, 30+face, T2, T3, 10)

    # Six masonry slabs clasp the glass crown and leave its corners open.
    slabs = [(sx*25.1, 0, 2.3, 16.7) for sx in (-1, 1)]
    slabs += [(sx*11.1, sy*14.7, 15.7, 2.1) for sx in (-1, 1) for sy in (-1, 1)]
    for j, (x, y, wide, deep) in enumerate(slabs):
        ring = rectangle(x, y, wide, deep)
        m.prism(ring, T3, T4, STONE, "d9d1c3")
        for i, w in enumerate(m.walls(ring)):
            if w.length < 3:
                continue
            middle = w.xy(w.length/2, 1)
            if abs(middle[0]) > 26.2 or abs(middle[1]) > 15.7:
                punched(m, w, 50+j*4+i, T3, T4, 16)
    rooftop(m)
    entrance(m)
    if m.detail:
        for ring, z in ((CROSS, T1), (UPPER, T2)):
            for w in m.walls(ring):
                w.panel(w.length/2, z+.02, w.length, .3, "aaa498", .05)
