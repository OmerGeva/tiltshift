"""150 California Street, San Francisco. HOK, 2000. Original geometry in metres.

After PLACE.angle, +X runs east along California Street and +Y runs north
along Front Street. See source.json for measured and estimated dimensions.
"""
from math import hypot
from art import glass, metal, pavers, warm, window

PLACE = dict(name='150 California Street', at=[-122.3984806, 37.793678], angle=8.33,
             group='building', order=88, view=[-2, 0, 55, 18.5, 60, 42], detail=56,
             replace=[[[-21.4, -17.2], [17.6, -16.9], [17.8, 22.6], [5.2, 22.6],
                       [5.2, 10.6], [-21.4, 10.8]]])

STONE = 'd4cdc0'
LIMESTONE = 'ded6c6'
JOINT = 'b0aa9f'
PLINTH = '56625d'
TRIM = metal('aeb5b5')
FRAME = metal('858e90')
PALE = metal('c3cbcd')
PANE = glass('4d6a86')
SKY = glass('6e93b4')
SPANDREL = glass('93aabb')
ROOF = 'bdbbb3'

# Window heads from the survey. Low floors are 3.95 m apart, high ones 3.656 m.
HEADS = [9.15, 13.1, 17.05, 21.05, 24.95]+[28.65+3.656*k for k in range(18)]
SILLS = [6.7]+[h+1.3 for h in HEADS[:-1]]
PODIUM, DECK = 23.3, 22.45
TOP, PARAPET = 93.2, 94.5

# The bow on California Street, west to east.
BOW = [(-8.8, -17.75), (-7.0, -18.25), (-5.2, -18.45), (-3.4, -18.1), (-1.45, -17.45)]
SE, NE = (19.6, -17.15), (3.4, 10.85)
TOWER = BOW+[(-1.45, -17.1), (.35, -17.1), (.35, -17.35), SE, NE, (-1.45, 10.85)]
# Six terraces step down behind the diagonal, two window bays each.
EDGE = [-14.3, -7.25, -1.2, 4.85, 10.9, 17.05, 23.1]
DECKS = [73.9, 70.25, 66.6, 62.93, 59.27, 55.62]
EAST = 18.6


def diagonal(y):
    t = (y-SE[1])/(NE[1]-SE[1])
    return SE[0]+t*(NE[0]-SE[0])


def lamp(face, floor, bay):
    """Stable scatter of occupied rooms, shared by both detail levels."""
    q = ((face*7919+floor*3571+(bay+floor*3)//2*1237+53)*2654435761 >> 13) % 101
    if q >= 17:
        return None
    return warm('64788a') if q % 3 else window('67809a')


def openings(m, w, face, centres, width, floors, first=0):
    for f in floors:
        sill, head = SILLS[f], HEADS[f]
        for b, s in enumerate(centres):
            if m.detail:
                w.panel(s, sill-.12, width+.22, head-sill+.24, TRIM, .04)
                # A transom line and a thin projecting head, as on the street fronts.
                w.panel(s, head-.5, width, .09, TRIM, .11)
                w.panel(s, head+.02, width+.34, .2, FRAME, .22)
            w.panel(s, sill, width, head-sill, lamp(face, f, first+b) or PANE, .08)


def joints(m, w, z, top):
    if not m.detail:
        return
    for h in HEADS:
        if z < h+.62 < top-.3:
            w.panel(w.length/2, h+.62, w.length, .06, JOINT, .02)


def curtain_bay(m, w, face, bays, floors, start=0):
    """Glass wall with pale spandrels and a projecting ledge at each floor."""
    span = w.length-start
    mid = start+span/2
    for f in floors:
        sill, head = SILLS[f], HEADS[f]
        w.panel(mid, head, span, 1.3, SPANDREL, .04)
        for b in range(bays):
            tint = lamp(face, f, b)
            if tint:
                w.panel(start+(b+.5)*span/bays, sill, span/bays-.12, head-sill, tint, .05)
        if m.detail:
            w.box(mid, head-.08, span+.1, .42, .16, PALE, .21)
            w.panel(mid, sill-.05, span, .1, PALE, .08)
        else:
            w.panel(mid, head-.1, span, .3, PALE, .2)
    if m.detail:
        lo, hi = SILLS[floors[0]], HEADS[floors[-1]]+1.3
        for b in range(bays+1):
            w.panel(start+b*span/bays, lo, .1, hi-lo, PALE, .07)


def trellis(m, a, b, z, reach, n):
    """Louvred cornice on brackets, outward from the wall a to b."""
    w = m.wall(a, b)
    w.box(w.length/2, z-.16, w.length, .22, .32, FRAME, reach)
    for i in range(n+1):
        s = .12+(w.length-.24)*i/n
        w.box(s, z-.2, .2, reach, .26, FRAME, reach/2)
        if m.detail:
            m.beam(w.pt(s, z-1.5, .1), w.pt(s, z-.2, reach-.15), .08, FRAME, 4)
    count = 4 if m.detail else 1
    for k in range(count):
        out = reach*(k+.6)/(count+.2)
        d = .13 if m.detail else .5
        w.box(w.length/2, z-.06, w.length, d, .09, PALE, out)


def canopies(m, w, centres, width, face):
    """Tall shopfronts with sloping metal canopies, all sign panels blank."""
    for i, s in enumerate(centres):
        tint = warm('b09a7a') if (i+face) % 2 else glass('50616a')
        w.panel(s, .25, width, 5.0, tint, .07)
        if m.detail:
            w.panel(s, .05, width+.5, 5.5, FRAME, .04)
            for t in (-.5, -.17, .17, .5):
                w.panel(s+t*width, .25, .1, 5.0, FRAME, .12)
            w.panel(s, 3.05, width, .1, FRAME, .12)
            w.panel(s, 3.15, width*.32, .5, '7d8688', .15)
        lo, hi = s-width/2, s+width/2
        a, b = w.pt(lo, 3.95, .1), w.pt(hi, 3.95, .1)
        c, d = w.pt(hi, 4.4, 2.6), w.pt(lo, 4.4, 2.6)
        m.quad(a, b, c, d, PALE)
        m.quad(*[(x, y, z-.09) for x, y, z in (d, c, b, a)], FRAME)
        if m.detail:
            w.box(s, 4.32, width, .12, .16, FRAME, 2.6)
            for t in (-.3, 0, .3):
                m.beam(w.pt(s+t*width, 3.88, .1), w.pt(s+t*width, 4.3, 2.4), .07, FRAME, 4)


def podium(m):
    ring = [(-21.85, -17.65), (-8.8, -17.65), (-8.8, 9.4), (-1.45, 9.4),
            (-1.45, 11.35), (-22.05, 11.35)]
    south, west, north = m.wall(ring[0], ring[1]), m.wall(ring[5], ring[0]), m.wall(ring[4], ring[5])
    for w in (south, west, north):
        w.panel(w.length/2, -.8, w.length, PODIUM+.8, STONE, 0)
        joints(m, w, 6, PODIUM)
        if w is not north:
            w.panel(w.length/2, -.8, w.length, 1.5, PLINTH, .025)
            w.panel(w.length/2, 5.65, w.length, .32, TRIM, .1)
    m.cap(ring, DECK, pavers('b8b2a5'))
    inner = [(-21.45, -17.25), (-8.8, -17.25), (-8.8, 10.95), (-21.65, 10.95)]
    # Parapet with its inside faces above the terrace.
    m.box(-15.3, -17.45, DECK, 13, .4, PODIUM-DECK, STONE, bottom=False)
    m.box(-21.75, -3.1, DECK, .4, 28.3, PODIUM-DECK, STONE, bottom=False)
    m.box(-11.7, 11.15, DECK, 20, .4, PODIUM-DECK, STONE, bottom=False)
    openings(m, south, 1, [2.55+3*b for b in range(4)], 2.25, range(4))
    openings(m, west, 2, [2.15+3.1*b for b in range(9)], 2.3, range(4))
    canopies(m, south, [4.05, 10.55], 3.9, 0)
    canopies(m, west, [5.65, 11.85, 18.35, 24.85], 4.1, 1)
    trellis(m, (-22.0, 10.9), (-21.85, -18.0), 23.5, 1.3, 9)
    trellis(m, (-23.1, -17.65), (-10.7, -17.65), 23.5, 1.25, 4)
    # Terrace room at the north end, planters and three narrow conifers.
    m.box(-15.0, 8.0, DECK, 9.4, 2.0, 3.2, SKY, top=PALE, bottom=False)
    for x, y, sx, sy in ((-19.2, 2, 2.3, 4.2), (-13.6, -15, 8.2, 1.5), (-11.4, -9, 1.0, 8)):
        m.box(x, y, DECK, sx, sy, .6, LIMESTONE, top='71805b', bottom=False)
    for y, h in ((-6.6, 7.0), (-10.4, 6.5), (-12.7, 7.5)):
        m.lathe(-18.6, y, [(.35, DECK), (.68, DECK+1.4), (.5, DECK+h*.65), (0, DECK+h)], '5f7a55', 7)
    # The curved terrace shelter rises between two low pointed ends.
    rows = [(-13.0, .5, 24.3), (-10.5, 1.7, 26.2), (-7.2, 2.4, 27.0), (-4.2, 2.5, 27.1),
            (-1.8, 1.9, 26.2), (.6, .8, 24.3)]
    for (y0, r0, z0), (y1, r1, z1) in zip(rows, rows[1:]):
        for sgn in (-1, 1):
            c0, c1 = -14.4-.05*y0, -14.4-.05*y1
            q = [(c0, y0, z0+.3), (c1, y1, z1+.3), (c1+sgn*r1, y1, z1-.4), (c0+sgn*r0, y0, z0-.4)]
            q = q if sgn < 0 else q[::-1]
            m.quad(*q[::-1], 'b4bab6')
            m.quad(*[(x, y, z-.08) for x, y, z in q], '8f9896')
    for x, y in ((-15.6, -9.5), (-12.6, -9.5), (-16.2, -3.5), (-12.4, -3.5)):
        m.box(x, y, DECK, .14, .14, 4.1, FRAME, top=False, bottom=False)


def wings(m):
    """Two-bay steps on the east, visible as descending terraces."""
    rim = .3
    east = m.wall((EAST, EDGE[0]), (EAST, EDGE[-1]))
    for i, deck in enumerate(DECKS):
        a, b = EDGE[i], EDGE[i+1]
        top = deck+1.1
        xa = diagonal(a) if a < NE[1] else 4.8
        xb = diagonal(b) if b <= NE[1]+.1 else 4.8
        w = m.wall((EAST, a), (EAST, b))
        w.panel(w.length/2, -.8, w.length, top+.8, STONE, 0)
        w.panel(w.length/2, -.8, w.length, 6.4, LIMESTONE, .03)
        joints(m, w, 6, top)
        openings(m, w, 3, [2.0+3.05*k for k in (0, 1)] if i == 0 else [1.5, 4.55], 2.5,
                 [f for f, h in enumerate(HEADS) if h < deck], 2*i)
        low = DECKS[i+1] if i < 5 else -.8
        n = m.wall((EAST, b), (xb, b))
        n.panel(n.length/2, low, n.length, top-low, STONE, 0)
        if i < 5:
            # Rear window pairs look onto each lower terrace.
            for s in (2.1, 5.0):
                if s+1.2 < n.length:
                    n.panel(s, low+.15, 2.1, 2.3, PANE, .06)
        else:
            openings(m, n, 4, [2.0, 5.1, 8.2, 11.3], 2.3,
                     [f for f, h in enumerate(HEADS) if h < deck])
            joints(m, n, 6, top)
        m.cap([(xa, a), (EAST-rim, a), (EAST-rim, b-rim), (xb, b-rim)], deck, 'b4b8b7')
        # Coping and inner parapet faces.
        m.quad((EAST-rim, a, top), (EAST, a, top), (EAST, b, top), (EAST-rim, b, top), PALE)
        m.quad((xb, b-rim, top), (EAST-rim, b-rim, top), (EAST-rim, b, top), (xb, b, top), PALE)
        m.quad((EAST-rim, b-rim, deck), (EAST-rim, a, deck), (EAST-rim, a, top), (EAST-rim, b-rim, top), STONE)
        m.quad((xb, b-rim, deck), (EAST-rim, b-rim, deck), (EAST-rim, b-rim, top), (xb, b-rim, top), STONE)
    side = m.wall((4.8, EDGE[-1]), (4.8, NE[1]))
    for lo, hi, a, b in ((-.8, DECKS[5]+1.1, EDGE[5], EDGE[6]), (-.8, DECKS[4]+1.1, NE[1], EDGE[5])):
        s = EDGE[-1]-(a+b)/2
        side.panel(s, lo, b-a, hi-lo, STONE, 0)
    # Small return beside the recessed southeast corner.
    m.quad((diagonal(EDGE[0]), EDGE[0], -.8), (EAST, EDGE[0], -.8),
           (EAST, EDGE[0], DECKS[0]+1.1), (diagonal(EDGE[0]), EDGE[0], DECKS[0]+1.1), STONE)


def tower(m):
    walls = m.walls(TOWER)
    floors = list(range(len(HEADS)))
    # Glass bow and the recessed strip beside it.
    for k in range(4):
        w = walls[k]
        w.panel(w.length/2, -.8, w.length, 94.1, SKY, 0)
        curtain_bay(m, w, 5+k, 1, floors)
        w.panel(w.length/2, 5.2, w.length, 1.25, PALE, .16)
        w.panel(w.length/2, HEADS[3]+.1, w.length, 1.15, PALE, .16)
    for k in (4, 6):
        w = walls[k]
        w.panel(w.length/2, -.8, w.length, 94, STONE, 0)
    slot = walls[5]
    slot.panel(.9, -.8, 1.8, 94, STONE, 0)
    slot.panel(.9, SILLS[3], 1.5, 90.9-SILLS[3], SPANDREL, .03)
    for f in floors[3:]:
        slot.panel(.9, SILLS[f], 1.4, HEADS[f]-SILLS[f], lamp(9, f, 0) or SKY, .06)
    # Granite south front, five regular bays and a glazed corner.
    south = walls[7]
    south.panel(south.length/2, -.8, south.length, PARAPET+.8, STONE, 0)
    south.panel(south.length/2, -.8, south.length, 1.5, PLINTH, .025)
    south.panel(south.length/2, 5.65, south.length, .32, TRIM, .1)
    joints(m, south, 6, 93)
    centres = [2.2+3*b for b in range(5)]
    openings(m, south, 10, centres, 2.25, floors)
    corner = m.wall(SE, (diagonal(EDGE[0]), EDGE[0]))
    corner.panel(corner.length/2, -.8, corner.length, DECKS[0]+.8, STONE, 0)
    for f in floors:
        sill, head = SILLS[f], HEADS[f]
        tint = lamp(11, f, 0) or PANE
        south.panel(17.95, sill, 2.6, head-sill, tint, .08)
        corner.panel(1.5, sill, 3.0, head-sill, tint, .08)
        if m.detail:
            south.panel(17.95, head+.02, 2.7, .2, TRIM, .3)
            corner.panel(1.5, head+.02, 3.0, .2, TRIM, .3)
            south.panel(17.95, sill-.14, 2.6, .14, TRIM, .1)
    # Upright fins mark the first tower floors and carry the crown trellis.
    for s in [.7+3*b for b in range(6)]:
        for lo, hi in ((SILLS[3], HEADS[3]), (SILLS[4], HEADS[6])):
            if m.detail:
                for t in (-.24, .24):
                    south.box(s+t, lo, .13, .16, hi-lo, TRIM, .08)
        if m.detail:
            south.box(s, 89.0, .2, .22, 3.8, TRIM, .11)
    canopies(m, south, [.85, 6.7, 12.7], 3.4, 0)
    trellis(m, (.35, -17.35), (19.55, -17.15), 92.95, 1.45, 6)
    # Pale panelled diagonal with two window columns near its south point.
    diag = walls[8]
    diag.panel(diag.length/2, 55, diag.length, PARAPET-55, 'cfd0ca', 0)
    for f in floors[17:]:
        for b, s in enumerate((4.9, 7.9)):
            if HEADS[f] > DECKS[0] or b == 0 and f > 17:
                diag.panel(s, SILLS[f], 2.4, HEADS[f]-SILLS[f], lamp(12, f, b) or PANE, .08)
                if m.detail:
                    diag.panel(s, HEADS[f]+.02, 2.6, .2, TRIM, .16)
    if m.detail:
        for k in range(8):
            diag.panel(10+k*3, 58+k*2.0, .07, PARAPET-58-k*2.0, 'abb0af', .03)
        for h in HEADS[14:]:
            diag.panel(21, h+.6, 22.6, .06, 'b2b7b5', .03)
    # Quiet stone rear.
    rear = m.wall(NE, (-1.45, 10.85))
    rear.panel(rear.length/2, -.8, rear.length, PARAPET+.8, STONE, 0)
    joints(m, rear, 24, 93)
    step = m.wall((-1.45, 10.85), (-1.45, 9.4))
    step.panel(step.length/2, 20, step.length, PARAPET-20, STONE, 0)
    north = m.wall((-1.45, 9.4), (-9.05, 9.4))
    north.panel(north.length/2, 20, north.length, 69.55, STONE, 0)
    joints(m, north, 24, 88)
    openings(m, north, 13, [2.2, 5.3], 2.2, floors[4:22])
    # Front Street curtain wall with a stone pier at the north end.
    west = m.wall((-9.05, 9.4), (-8.8, -17.75))
    west.panel(west.length/2, 20, west.length, 69.55, SKY, 0)
    west.panel(west.length/2+3, 89.55, west.length-6, 3.75, SKY, 0)
    curtain_bay(m, west, 14, 9, floors[4:22])
    # The last storey stops at the lower north roof.
    long, mid = west.length-6, west.length/2+3
    west.panel(mid, 90.9, long, .3, PALE, .2)
    west.panel(mid, 91.2, long, 1.9, SPANDREL, .05)
    if m.detail:
        for z in (91.8, 92.5):
            west.panel(mid, z, long, .09, PALE, .08)
        for b in range(8):
            west.panel(6+b*long/7, 88.6, .1, 4.5, PALE, .09)


def lantern(m):
    """Tapered glass enclosure over the west bay, open above stepped roofs."""
    def rim(y):
        return 96+(9.5-y)*4.1/27.9
    ring = [(-8.1, -18.0), (-5.2, -18.4), (-2.9, -17.95), (-2.9, 9.4), (-8.1, 9.4)]
    for i in range(5):
        a, b = ring[i], ring[(i+1) % 5]
        za, zb = rim(a[1]), rim(b[1])
        q = [(*a, 89.4), (*b, 89.4), (*b, zb), (*a, za)]
        m.quad(*q, SKY)
        # The inner glass sits just inside, so the two faces never coincide.
        m.quad(*[(-5.5+(x+5.5)*.95, y*.99, max(z, 94.8)) for x, y, z in q[::-1]], SPANDREL)
        m.beam((*a, za), (*b, zb), .12, PALE, 4)
        w = m.wall(a, b)
        if m.detail:
            n = max(1, round(w.length/3))
            for k in range(n+1):
                y = a[1]+(b[1]-a[1])*k/n
                w.panel(w.length*k/n, 93.3, .1, rim(y)-93.3, PALE, .05)
            for z in (94.1, 94.9, 95.7):
                w.panel(w.length/2, z, w.length, .09, PALE, .05)
            if i < 2:
                for z in (96.6, 97.5, 98.4, 99.3):
                    w.panel(w.length/2, z, w.length, .09, PALE, .05)
    cuts = [9.4, 2.0, -4.0, -10.2, -17.9]
    for k in range(4):
        z = 95.1+.92*k
        m.quad((-8.05, cuts[k+1], z), (-2.95, cuts[k+1], z), (-2.95, cuts[k], z), (-8.05, cuts[k], z), 'a9bac5')
        if k:
            m.quad((-2.95, cuts[k], z-.92), (-8.05, cuts[k], z-.92), (-8.05, cuts[k], z), (-2.95, cuts[k], z), PALE)
    # Ledge around the lantern foot, stopping before the lower north end.
    m.cap([(-8.8, -17.75), *BOW[1:], (-1.45, 3.6), (-9.0, 3.6)], 93.25, ROOF)
    m.quad((-1.45, 3.6, 89.5), (-9.0, 3.6, 89.5), (-9.0, 3.6, 93.25), (-1.45, 3.6, 93.25), STONE)
    m.cap([(-9.04, 3.6), (-1.45, 3.6), (-1.45, 9.4), (-9.05, 9.4)], 89.55, ROOF)


def roof(m):
    outer = [(-1.45, -17.1), (.35, -17.1), (.35, -17.35), SE, NE, (-1.45, 10.85)]
    field = [(.75, -16.8), (18.75, -16.65), (3.1, 10.4), (-1.0, 10.4), (-1.0, 5.2), (.75, 5.2)]
    shaft = [(1.4, 4.6), (4.2, 5.4), (2.0, 9.05), (0, 7.9)]
    m.cap([(-1.45, -17.1), (.75, -17.1), (18.75, -16.65), (3.1, 10.4), (-1.45, 10.4)],
          TOP, ROOF, [shaft])
    m.sides(shaft[::-1], 91.4, shaft[::-1], TOP, '858985')
    m.cap(shaft, 91.4, '62686a')
    # Raised parapet beside the south, diagonal and north walls.
    runs = [(outer[2], outer[3], field[0], field[1]), (outer[3], outer[4], field[1], field[2]),
            (outer[4], outer[5], field[2], field[3]), (outer[5], (-1.45, 5.2), field[3], field[4])]
    for a, b, c, d in runs:
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), PALE)
        m.quad((*d, TOP), (*c, TOP), (*c, PARAPET), (*d, PARAPET), STONE)
    m.quad((-1.45, 9.4, 89.5), (-1.45, 5.2, 89.5), (-1.45, 5.2, PARAPET), (-1.45, 9.4, PARAPET), STONE)
    # Triangular plant enclosure.
    room = [(.15, -11.65), (11.2, -11.5), (2.5, 3.5), (.15, 3.5)]
    m.prism(room, TOP, 96.6, 'cac8c0', cap='9da3a6')
    for w in m.walls(room):
        w.box(w.length/2, 96.6, w.length, .25, .3, PALE, -.13)
        if m.detail:
            n = max(2, round(w.length/2.2))
            for k in range(n):
                w.panel((k+.5)*w.length/n, 93.8, w.length/n-.4, 2.1, FRAME, .04)
    for x, y in ((4.3, -10.4), (6.0, -10.4)):
        m.column(x, y, 96.6, .38, 2.6, metal('929a9c'), 8)
    if m.detail:
        for x, y in ((3, -7.4), (6.2, -7.6), (2.4, -3.2)):
            m.box(x, y, 96.6, 1.7, 1.3, .55, metal('a8aeae'), bottom=False)
        m.column(4.7, 2.6, TOP, .5, .7, metal('9aa1a3'), 8)
    # Slender mast beside the glass bow, beginning above the fifth floor.
    m.column(-.6, -17.62, 21.4, .15, 68, PALE, 6, .13, cap=False)
    m.column(-.6, -17.62, 89.4, .13, 14.15, PALE, 6, .05)
    for z in HEADS[4::3] if m.detail else ():
        m.box(-.6, -17.35, z, .12, .5, .12, FRAME)


def build(m):
    podium(m)
    wings(m)
    tower(m)
    lantern(m)
    roof(m)
    for x, y in ((-17.8, -19.3), (-11.3, -19.3), (1.2, -19.0), (7, -19), (13, -19)):
        m.light(x, y, 3.4, 3.6, 'e2aa6c')
    for y in (5.6, -.6, -7, -13.5):
        m.light(-23.5, y, 3.4, 3.6, 'e2aa6c')
