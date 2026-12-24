"""The Lexington, a twelve-storey brick corner block at 8th and E Streets."""
from art import (brick, ashlar, glass, warm, metal, clay, pavers, rectangle)

PLACE = dict(
    name='The Lexington',
    at=[-77.0232868, 38.8959464],
    angle=0,
    group='building',
    detail=58,
    replace=[[0, 0, 4, 4]],
    view=[2.5, 0, 16, 18.75, 57, 212],
)

FIRST, STOREY, ROOF = 4.35, 2.65, 33.5
BELT, ATTIC = FIRST+STOREY, FIRST+9*STOREY
buff = brick("cdc2b0")
base = brick("bcae9a")
groove = "8d7f6d"
stone = ashlar("ddd3c1")
coping = "e6e1d5"
granite = "68676b"
frame = metal("4b4d4e")
gravel = "aaa9a4"
steel = metal("c9ccca")
dark = [glass("4d5b64"), glass("56666e"), glass("465159")]
room = [warm("66655c"), warm("5c6263")]


def occupied(face, floor, bay):
    """About one bay in five, the same rooms at both levels of detail."""
    return (face*11+floor*7+bay*5+floor*bay*3) % 16 in (1, 6, 12)


def hollow(m, outer, holes, z, top, side, cap):
    """Free-standing walls around one or more open wells."""
    m.sides(outer, z, outer, top, side)
    for ring in holes:
        back = ring[::-1]
        m.sides(back, z, back, top, side)
    m.cap(outer, top, cap, holes)


def opening(w, s, z, width, height, face, floor, bay):
    """A pair of sashes under a precast lintel."""
    on = occupied(face, floor, bay)
    w.panel(s, z, width, height, frame, .05)
    half = width/2
    for k, u in enumerate((s-half/2, s+half/2)):
        tint = room[bay % 2] if on and k == (floor+bay) % 2 else dark[(floor+2*bay+k) % 3]
        w.panel(u, z+.09, half-.15, height-.18, tint, .09)
    if w.model.detail:
        w.panel(s, z+height*.56, width-.12, .07, frame, .12)
        w.panel(s, z+height, width+.36, .24, stone, .1)
        w.box(s, z-.15, width+.3, .24, .15, stone, .1)


def street(m, w, face, count, margin, width):
    """Rusticated two-storey base, plain shaft and trimmed attic."""
    c = w.length/2
    step = (w.length-2*margin)/count
    at = [margin+step*(i+.5) for i in range(count)]
    w.box(c, -3.6, w.length+.16, .2, 4.25, granite, .04)
    if m.detail:
        z = 1.15
        while z < BELT-.4:
            w.panel(c, z, w.length, .075, groove, .035)
            z += .53
    for i, s in enumerate(at):
        door = face == 1 and i == 1
        w.panel(s, .1 if door else .65, width+.55, 3.35 if door else 2.8, frame, .16)
        w.panel(s, .25 if door else .8, width+.31, 2.35 if door else 1.8,
                warm("8a7455") if door else (room[0] if (i+face) % 3 == 0 else dark[i % 3]), .2)
        w.panel(s, 2.72, width+.31, .6, dark[1], .2)
        if m.detail:
            w.panel(s, .25, .1, 3.05, frame, .23)
            w.box(s, 3.45, width+.85, .22, .28, stone, .1)
    for j in range(1, 12):
        z = FIRST+(j-1)*STOREY+.62
        for i, s in enumerate(at):
            opening(w, s, z, width, 1.62, face, j, i)
    w.box(c, BELT-.05, w.length+.36, .36, .46, stone, .02)
    w.box(c, ATTIC-.07, w.length+.28, .3, .3, stone, .01)
    w.box(c, ROOF-.42, w.length+.7, .62, .42, stone, .06)


def build(m):
    tower = rectangle(2.68, .29, 24.96, 15.98)
    m.prism(tower, -3.6, BELT, base, cap=False)
    m.prism(tower, BELT, ROOF, buff, gravel)
    south, east, north, west = m.walls(tower)
    street(m, east, 1, 3, 1.75, 2.45)
    street(m, north, 2, 6, .85, 2.25)
    # Lot-line wall over the lower theatre-row roofs. Bands turn the corner.
    for w in (south, west):
        c = w.length/2
        w.box(c, ATTIC-.07, w.length, .2, .3, stone, 0)
        w.box(c, ROOF-.42, w.length+.1, .4, .42, stone, 0)
    for j in range(3, 12):
        for i, s in enumerate((4.2, 8.4, 12.3)):
            opening(west, s, FIRST+(j-1)*STOREY+.62, 1.7, 1.62, 3, j, i)
    inner = rectangle(2.68, .29, 23.7, 14.72)
    hollow(m, tower, [inner], ROOF, ROOF+1, stone, coping)

    # Low terrace link over the E Street driveway.
    deck = 9.65
    link = [(-16.24, -7.7), (-9.8, -7.7), (-9.8, 4.84), (-16.24, 4.84)]
    m.prism(link, -3.6, deck, base, pavers("b3aa9d"))
    hollow(m, link, [[(-15.94, -7.4), (-9.82, -7.4), (-9.82, 4.54), (-15.94, 4.54)]],
           deck, deck+.95, stone, coping)
    gate = m.walls(link)[2]
    gate.panel(3.2, -.9, 4.7, 4.6, stone, .05)
    gate.panel(3.2, -.9, 4.2, 4.2, "3a3c3e", .1)
    gate.panel(3.2, 6.1, 3.5, 1.7, frame, .05)
    gate.panel(3.2, 6.2, 3.3, 1.5, dark[0], .09)
    m.box(-13.7, -5.4, deck, 3.6, 3.5, 2.1, buff, top=gravel)

    # Penthouse: a roofed core between two screened equipment wells.
    x, y, top = 2.5, .7, 38.2
    wells = [rectangle(x-5.35, y, 4.1, 5.6), rectangle(x, y, 5.9, 5.6),
             rectangle(x+5.35, y, 4.1, 5.6)]
    hollow(m, rectangle(x, y, 15.4, 6.2), wells, ROOF, top, buff, coping)
    m.cap(wells[1], top-.35, gravel)
    m.box(x-4.9, y, ROOF, 1.8, 4.4, 3.3, metal("d5d0bb"))
    m.box(x+5.5, y-.1, ROOF, 1.7, 4, 3.1, metal("7d8b93"))
    # Terracotta stair slot on the south, with an air handler to each side.
    m.box(1.45, -4.7, ROOF, 2.5, 4.55, .08, clay("bd7b60"), bottom=False)
    m.box(1.95, -5.2, ROOF+.08, 1.2, 3.3, .05, "4a3b38", bottom=False)
    for u in (.12, 2.78):
        m.box(u, -4.7, ROOF, .16, 4.55, 1.05, coping, bottom=False)
    for u in (-2.3, 4.7):
        m.box(u, -4.6, ROOF+.3, 3, 1.35, 1.35, steel)
    m.box(12.1, -1.7, ROOF+.2, 1.6, 1.7, 1.2, metal("a9aca8"))
    m.box(.9, 6, ROOF+.2, 1.3, 1.1, .95, metal("a9aca8"))
    if m.detail:
        for u in (-.7, .7):
            m.box(4.7+u, -4.6, ROOF, .15, 1.2, .3, frame)
            m.box(-2.3+u, -4.6, ROOF, .15, 1.2, .3, frame)
            for v in (-.4, .4):
                m.column(12.1+u*.55, -1.7+v, ROOF+1.4, .3, .06, "42494c", 8)
        m.beam((x+3.9, y+2.2, top-1), (x+6.7, y+2.2, top-1), .16, coping, 6)
        m.beam((x+3.9, y+2.2, top-1), (x+3.9, y-.5, top-1), .16, coping, 6)
        for u, v in [(-7.5, -1.9), (-6.8, -3), (-5, -5.9), (-4.2, -5.9), (5, 5.4),
                     (6.6, 5), (2.6, 5), (8.2, -3.2), (6, -5.9), (6.9, -5.9), (-7.2, 2)]:
            m.column(u, v, ROOF, .2, .55, steel, 7)
            m.column(u, v, ROOF+.55, .33, .22, steel, 7, .12)
        for v in (-6.1, -4.9):
            m.column(-13.7, v, deck+2.1, .28, .4, steel, 7)

    # Lobby canopy on 8th Street.
    s = 1.75+(east.length-3.5)/2
    east.box(s, 3.5, 4.1, 2.1, .22, frame, 1.2)
    east.panel(s, 3.56, 3.7, .1, warm("8a7455"), 2.27)
    m.light(*east.xy(s, 1.9), 1.6, 3.6, "e0a868")
    for i in (1, 4):
        m.light(*north.xy(.85+3.877*(i+.5), 1), 3.2, 4.5, "ffc27c")
