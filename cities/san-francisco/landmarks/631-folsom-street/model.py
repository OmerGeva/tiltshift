"""631 Folsom Street (BLU), original geometry in metres.

Local +Y faces Folsom Street and -X faces 633 Folsom. The southwest side steps
out four times. Each step turns a glazed corner towards the street.
See source.json for measurements and estimates.
"""
from art import glass, metal, pavers, rectangle, water, window

# Tower outline, counterclockwise from the inner corner of the northeast side.
RING = [(8, 1.2), (8, 26.8), (-5.3, 26.8), (-5.3, 17.3), (-7.1, 17.3), (-7.1, 4.9),
        (-9.2, 4.9), (-9.2, -7.4), (-12.7, -7.4), (-12.7, -20), (-1, -20),
        (-1, -23.1), (9.8, -23.1), (9.8, 1.2)]
INNER = [(7.3, .5), (7.3, 25.4), (-3.9, 25.4), (-3.9, 16.6), (-6.4, 16.6), (-6.4, 4.2),
         (-8.5, 4.2), (-8.5, -8.1), (-12, -8.1), (-12, -19.3), (-.3, -19.3),
         (-.3, -22.4), (9.1, -22.4), (9.1, .5)]

PLACE = dict(
    name="631 Folsom Street", at=[-122.3969135, 37.7848187], angle=44.6,
    group="building", order=96, view=[-1, 2, 31, 18.25, 57, 84], detail=54,
    replace=[RING],
)

PRECAST, JOINT, RIB = "eeece5", "cbc9c2", "bdbab2"
FRAME, FASCIA = metal("aab7c1"), "ccd0d1"
PANE = [glass("4c7596"), glass("5d87a0"), glass("426a8c"), glass("7899a9")]
ROOM = [window("7894a3"), window("6c8ca0")]
BAND, FAR = glass("3e5f7d"), glass("57809a")
DARK, ROOFING = glass("3a4b57"), "b9bab6"
DECK, FLOOR, FLOORS = 4.1, 2.975, 20
ROOF, RIM = 63.6, 64.75


def occupied(face, floor, bay):
    """A stable, sparse scatter of late rooms, the same at both scales."""
    n = (face*7919 + floor*104729 + bay*1299709 + floor*bay*611 + 91) & 0xffffffff
    n = ((n ^ (n >> 7))*2654435761) & 0xffffffff
    return (n >> 16) % 100 < 12, (n >> 9) % 4


def pane_for(face, floor, bay):
    on, tone = occupied(face, floor, bay)
    return ROOM[tone & 1] if on else PANE[tone]


def glazed(m, w, face, start, widths, low=0, top=RIM-.05):
    """A framed glass bay. Narrow lights hold an opening sash."""
    z0, wide = DECK+low*FLOOR, sum(widths)
    w.panel(start+wide/2, z0, wide, top-z0, FRAME if m.detail else FAR, .05)
    for f in range(low, FLOORS):
        z = DECK+f*FLOOR
        high = (top if f == FLOORS-1 else z+FLOOR)-z-.55
        if not m.detail:
            w.panel(start+wide/2, z, wide, .2, FRAME, .11)
        s = start
        for b, width in enumerate(widths):
            c, clear = s+width/2, width-.14
            s += width
            tint = pane_for(face, f, b)
            if not m.detail:
                if occupied(face, f, b)[0]:
                    w.panel(c, z+.5, clear, high, tint, .11)
                continue
            w.panel(c, z+.09, clear, .33, BAND, .1)
            if width < 1:
                w.panel(c, z+.5, clear, .8, tint, .1)
                w.panel(c, z+1.38, clear, high-.88, tint, .1)
            else:
                w.panel(c, z+.5, clear, high, tint, .1)
    if not m.detail:
        s = start
        for width in widths[:-1]:
            s += width
            w.panel(s, z0, .12, top-z0, FRAME, .15)


def punched(m, w, face, centres, width=2.2):
    """Precast wall windows, a fixed light beside a narrow sash."""
    for f in range(FLOORS):
        z = DECK+f*FLOOR+.72
        for b, s in enumerate(centres):
            tint = pane_for(face, f, b)
            w.panel(s, z, width, 1.75, tint, .06)
            if m.detail:
                w.panel(s+width*.17, z, .09, 1.75, FRAME, .1)
                w.panel(s, z+1.75, width+.1, .1, "8f959a", .1)


def joints(m, w, start, end, floors=FLOORS):
    if m.detail:
        for f in range(1, floors):
            w.panel((start+end)/2, DECK+f*FLOOR+.1, end-start, .07, JOINT, .04)


def facades(m):
    w = m.walls(RING)
    # Folsom Street: full width glass in three repeated groups.
    glazed(m, w[1], 1, 0, [1.7, .85, 1.88]*3, top=64.25)
    # First southwest bay. Its white wall stops below one storey of glass.
    glazed(m, w[2], 2, 0, [1.7, .75, 1.2, .65], top=64.25)
    glazed(m, w[2], 3, 4.3, [1.7, .8, 1.8, .9], low=FLOORS-1, top=64.25)
    joints(m, w[2], 4.3, 9.5, FLOORS-1)
    for f in range(FLOORS-1):
        z = DECK+f*FLOOR+1.55
        w[2].panel(8.55, z, .85, .55, PANE[2], .06)
        if m.detail:      # the long tapered reveal beside each slot
            m.tri(w[2].pt(5.3, z+.55, .055), w[2].pt(8.12, z, .055),
                  w[2].pt(8.12, z+.55, .055), "bebcb5")
    for step, side, face in ((3, 4, 4), (5, 6, 6), (7, 8, 8)):
        run = w[step].length
        glazed(m, w[step], face, 0, [run] if run < 3 else [run*.38, .9, run*.62-.9])
        glazed(m, w[side], face+1, 0, [1.85, .8])
        joints(m, w[side], 2.65, w[side].length)
        punched(m, w[side], face+20, [7.05, 10.2])
    # Rear, with one glazed corner beside the planted deck.
    joints(m, w[9], 0, w[9].length)
    punched(m, w[9], 40, [2.2, 5.6, 9])
    joints(m, w[11], 0, 7.8)
    punched(m, w[11], 41, [2.2, 5.6])
    glazed(m, w[11], 42, 7.8, [.8, 2.2])
    # Northeast: glass corners, paired windows and the ribbed lift core.
    glazed(m, w[12], 43, 0, [1.85, .8])
    joints(m, w[12], 2.65, 21.6)
    punched(m, w[12], 44, [5.6, 9, 13.6, 17])
    glazed(m, w[12], 45, 21.6, [.8, 1.9])
    glazed(m, w[13], 46, 0, [1.8])
    punched(m, w[0], 47, [2.05], 2.3)
    w[0].panel(12.1, DECK, 17, RIM-DECK, RIB, .04)
    if m.detail:
        for k in range(28):
            w[0].panel(3.95+k*.604, DECK, .2, RIM-DECK, "d0cdc5", .08)
    glazed(m, w[0], 48, 20.7, [.75, 1.6, .85, 1.7], top=64.25)


def solarium(m, x0, x1, y0, y1, top=66.85):
    """Penthouse stair and garden room on a private roof deck."""
    ring = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    m.prism(ring, ROOF, top, "d9dbd8", "c6c9c7")
    for w in m.walls(ring):
        if w.length > 2:
            n = max(1, round(w.length/1.6)) if m.detail else 1
            for k in range(n):
                w.panel(w.length*(k+.5)/n, ROOF+.5, w.length/n-.18, top-ROOF-.95, PANE[1], .05)


def screen(m, x0, x1, y0, y1, h=2.3):
    """An open well of low walls around roof plant."""
    wall, t = "d3d3ce", .28
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    core = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.prism(ring, ROOF, ROOF+h, wall, cap=False)
    m.cap(ring, ROOF+h, wall, [core[::-1]])
    m.sides(core[::-1], ROOF, core[::-1], ROOF+h, "aeb0ad")
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, ROOF, w*.55, d*.55, 1.35, metal("a9b0b2"), top="8d9698", bottom=False)
    if m.detail:
        for k in (-.14, .14):
            x, y = (cx+k*w, cy) if w > d else (cx, cy+k*d)
            m.column(x, y, ROOF+1.35, min(w, d)*.17, .3, "56616a", 10)


def rooftop(m):
    m.cap(RING, RIM, FASCIA, [INNER[::-1]])
    m.sides(INNER[::-1], ROOF, INNER[::-1], RIM, "d2d1cb")
    m.cap(INNER, ROOF, ROOFING)
    # Flat metal brow around the street end only.
    m.prism([(8.4, 17.3), (8.4, 27.25), (-5.75, 27.25), (-5.75, 17.3), (-3.9, 17.3),
             (-3.9, 25.4), (7.3, 25.4), (7.3, 17.3)], 64.3, 64.98, FASCIA, bottom=True)
    # Lift core: a tall rim around lower plant.
    core, well = (rectangle(5.6, 9.3, 4.5, 16.3), rectangle(5.4, 9.3, 3.3, 14.9))
    m.prism(core, ROOF, 67.5, "dddcd6", cap=False)
    m.cap(core, 67.5, "e5e4de", [well[::-1]])
    m.sides(well[::-1], 66.35, well[::-1], 67.5, "b5b6b1")
    m.cap(well, 66.35, "a5a8a5")
    for y, d in ((13.6, 3.2), (4.9, 2.2)):
        m.box(5.0, y, 66.35, 1.4, d, 1.35, metal("a9b0b2"), bottom=False)
    # Six penthouse garden rooms, most with an L-shaped plan.
    for box in ((-.6, 3.3, 17.6, 23.4), (-.6, 2.1, 10.9, 17.6), (-1.95, -.6, 10.9, 14.8),
                (-2.9, -.15, -1.6, 5), (-4.65, -2.9, -1.6, 2.25), (1.1, 4.05, -5, 1.1),
                (4.05, 5.6, -5, -1.6), (-9.15, -1.75, -15.1, -11.5),
                (3.1, 7.85, -15.1, -11.5), (3.1, 4.85, -17.1, -15.1)):
        solarium(m, *box)
    for x, y, w, d in ((.75, 12.7, 1.2, 3.2), (-1.5, .6, .9, 3.4), (-6, -12.6, 2, 1.5)):
        m.box(x, y, 66.85, w, d, .8, "d9dbd8", top="c6c9c7", bottom=False)
    screen(m, -5.35, 0, -11.3, -4.6)
    screen(m, .1, 3, -14.9, -8.5)
    screen(m, -2.9, 2.6, 5.2, 7.8)
    if m.detail:
        # Private decks with low partitions, read from the laser survey.
        for x0, x1, y0, y1 in ((-2.7, -.8, 19.8, 24.5), (3.5, 5.4, 19.8, 24.5),
                               (-4.2, -2.1, 8.8, 14.6), (-6.9, -4.8, -3.6, 2.1),
                               (5.8, 7.8, -7.3, -.3), (-10.3, -3.8, -17.4, -15.3),
                               (5, 7.8, -20.6, -15.3)):
            m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, .22, "a99f90", bottom=False)
            for x in (x0, x1):
                m.box(x, (y0+y1)/2, ROOF, .12, y1-y0, .95, "d8d8d3", bottom=False)


def podium(m):
    """Street level shop, planted terrace and the deck behind the tower."""
    ring = [(-13, -36.5), (15, -36.5), (15, 13.2), (8, 13.2), (8, 25.6), (-12, 25.6),
            (-12, 6.3), (-13, 6.3)]
    m.prism(ring, -1, DECK, "c9c8c2", "aeaca4")
    walls = m.walls(ring)
    for w, n in ((walls[4], 7), (walls[5], 7)):
        w.panel(w.length/2, .15, w.length-.3, 3.45, FRAME if m.detail else DARK, .05)
        if m.detail:
            step = (w.length-.4)/n
            for k in range(n):
                tint = window("7f8f92") if k in (1, 4) else DARK
                w.panel(.2+(k+.5)*step, .25, step-.12, 2.35, tint, .1)
                w.panel(.2+(k+.5)*step, 2.7, step-.12, .8, DARK, .1)
    # The pale slab runs past the shop and turns along the driveway.
    m.prism([(8.4, 25.5), (8.4, 27.5), (-14, 27.5), (-14, 6.3), (-11.9, 6.3),
             (-11.9, 25.5)], 3.6, 4.15, FASCIA, bottom=True)
    # Terrace planter, then the lower planter beside the driveway.
    for x, y, w, d in ((-10.4, 15.9, 1.2, 19.4), (-7.6, 25.75, 4.4, 1.1), (-12.4, -.5, 1.1, 13)):
        m.box(x, y, DECK, w, d, .95, "e2e1db", top="66734e", bottom=False)
        if m.detail:
            n = round(max(w, d)/1.5)
            for k in range(n):
                t = (k+.5)/n-.5
                m.ellipsoid(x+(w*t if w > d else 0), y+(d*t if d > w else 0), DECK+1.05,
                            .62, .62, .5, ("6c8a50", "8a5d52", "587a48")[k % 3], n=6, rows=3)
    for x, y, h in ((-10, -28, 9), (-10.2, -33.6, 8), (-2.4, -34.8, 9), (1.6, -34.4, 8),
                    (-1.4, -27.4, 7.5), (12, -28.6, 8.5), (12.3, -33.4, 10), (5.6, -26.6, 5.5),
                    (12.4, -20, 4.5), (12.4, -12, 4.5), (12.4, -5, 4.5), (12.4, 2.4, 4.5)):
        m.tree(x, y, DECK, h)


def entrance(m):
    """The set back lobby with an open terrace framed above it."""
    slab = "a3adb4"
    m.quad((14.4, 13.27, .15), (8.7, 13.27, .15), (8.7, 13.27, 3.3), (14.4, 13.27, 3.3),
           window("c1b79d"))
    m.box(11.5, 9.8, DECK, 7, 9.2, .5, slab)
    m.box(11.5, 13.8, 3.35, 7, 1.2, 1.25, slab)
    m.box(11.6, 9.8, 8, 7.2, 9.2, .75, slab)
    for x in (8.4, 14.7):
        m.box(x, 13.5, -.5, .75, 1.5, 3.85, slab, bottom=False)
        m.box(x, 13.5, 4.6, .75, 1.5, 3.4, slab, bottom=False)
    m.prism([(9.3, 14.3), (13.9, 14.3), (13.4, 16.8), (9.8, 16.8)], 3.2, 3.5, slab, bottom=True)
    m.light(11.5, 14.8, 2.9, 7, "ffcf96")
    if m.detail:
        for x in (10.1, 11.5, 12.9):
            m.box(x, 13.35, .15, .08, .08, 3.15, FRAME, bottom=False)
        m.beam((8.8, 14.2, 5.65), (14.3, 14.2, 5.65), .05, FRAME, 4)
        m.box(11.8, 19.6, -.3, 4, 1.6, .75, "8b8d8a", top=water("35525c"), bottom=False)
        m.box(11.5, 17.2, -.3, 6, 6.2, .36, pavers("b6b2a8"), bottom=False)


def build(m):
    m.prism(RING, DECK-.6, RIM, PRECAST, cap=False)
    facades(m)
    rooftop(m)
    podium(m)
    entrance(m)
