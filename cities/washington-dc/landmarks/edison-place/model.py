"""Edison Place: a bowed glass prow set against gridded precast stone."""
from math import hypot
from art import (rectangle, glass, clear_glass, metal, warm,
                 pavers)
from details import shrub

PLACE = dict(
    name='Edison Place',
    at=[-77.023472, 38.8990811],
    angle=0,
    group='landmark',
    order=96,
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[-6, -8, 17, 17.95, 56, 38],
)

stone = "ddd1bd"
coping = "e9e0cf"
gravel = "beb09a"
dark = glass("2d4258")
lobby = glass("425a62")
teal = glass("9dbfc0")
white = "d3d9d8"
steel = metal("9ba4a7")
panel = metal("263349")
room = warm("5b6468")
blade = "aebabd"
hedge = "667f45"

SOFFIT, STOREY, FLOORS = 7.4, 3.72, 8
DECK, STONE_TOP, GLASS_TOP = 37.35, 38.2, 39.1
PENT = 41.9
SEGMENTS = 14


def bow(y):
    """A smooth curve through three points of the surveyed west front."""
    a, b, c = (-40.39, -25.55), (-19.08, -28.68), (1.04, -29.23)
    ab = (b[1]-a[1])/(b[0]-a[0])
    bc = (c[1]-b[1])/(c[0]-b[0])
    return a[1]+ab*(y-a[0])+(bc-ab)/(c[0]-a[0])*(y-a[0])*(y-b[0])


# Counterclockwise plan. The last entries describe the glass prow.
MASONRY = [(-15.92, -37.5), (.17, -37.5), (.18, -28.2), (30.46, -28.2),
           (30.55, 27.1), (-26.2, 27.1), (-26.2, 11.5), (-28.9, 11.5),
           (-28.9, 8.66), (-27.63, 8.66), (-27.63, 1.04)]
CURVE = [(bow(y), y) for y in
         (1.04-41.43*i/SEGMENTS for i in range(SEGMENTS+1))]
PLAN = MASONRY+CURVE+[(-17.38, -38.65), (-17.38, -36.21), (-15.92, -36.21)]
FIRST = len(MASONRY)
PROW = range(FIRST, FIRST+SEGMENTS+1)
# Wall index: number of structural bays and its first exposed upper floor.
BAYS = {0: (5, 0), 2: (9, 4), 3: (17, 0), 4: (17, 0), 5: (4, 0)}


def inset(ring, amounts):
    """Move each edge inward by its own distance and join adjacent lines."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        s = hypot(dx, dy)
        lines.append((a[0]-dy/s*amounts[i], a[1]+dx/s*amounts[i], dx/s, dy/s))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        p, q, s, t = lines[i-1]
        cross = s*v-t*u
        k = ((x-p)*v-(y-q)*u)/cross
        out.append((p+s*k, q+t*k))
    return out


def occupied(face, i, j):
    return (i*5+j*7+face*3+(i//3)*(j+2)) % 13 in (0, 4)


def masonry(m, w, face, count, start, ground=True):
    """Recessed windows behind continuous stone piers and floor bands."""
    step = w.length/count
    opening = step*.61
    levels = [(SOFFIT+j*STOREY+.98, SOFFIT+(j+1)*STOREY-.36) for j in range(start, FLOORS)]
    if start == 0 and ground:
        levels.insert(0, (.55, 6.35))
    low = -3
    for k, (a, b) in enumerate(levels+[(STONE_TOP, 0)]):
        # The upper two office floors share a taller opening.
        if k == len(levels)-1:
            w.panel(w.length/2, low, w.length, a-low, teal, -.29)
        else:
            w.panel(w.length/2, low, w.length, a-low, stone, 0)
            if m.detail:
                for z in ([a] if k < len(levels) else [])+([low] if k else []):
                    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, z, -.35),
                           w.pt(0, z, -.35), coping)
        if m.detail and k < len(levels):
            w.panel(w.length/2, b-.22, w.length, .22, white, -.26)
        low = b
    for i in range(count+1):
        width = step-opening if 0 < i < count else (step-opening)/2
        s = i*step if 0 < i < count else (width/2 if i == 0 else w.length-width/2)
        w.panel(s, -3, width, STONE_TOP+3, stone, .025)
        if m.detail:
            for e in (s-width/2, s+width/2):
                if .05 < e < w.length-.05:
                    m.quad(w.pt(e, 0, .025), w.pt(e, 0, -.35), w.pt(e, STONE_TOP-1, -.35),
                           w.pt(e, STONE_TOP-1, .025), coping)
    for i in range(count):
        s = (i+.5)*step
        for j in range(start, FLOORS):
            if occupied(face, i, j):
                w.panel(s, SOFFIT+j*STOREY+.98, opening, STOREY-1.34, room, -.31)
        if m.detail:
            w.panel(s, .55 if start == 0 else SOFFIT+start*STOREY, .09,
                    STONE_TOP-1.5-(.55 if start == 0 else SOFFIT+start*STOREY), steel, -.24)


def ledge(m, w, z, out, h, paint, over=0):
    """Projecting blade. The distant mesh omits its concealed underside."""
    a, b = -over, w.length+over
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), paint)
    if m.detail:
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h), w.pt(a, z+h), paint)
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, out), w.pt(a, z, out), paint)


def prow(m, outer):
    walls = m.walls(outer)
    for i in PROW:
        w = walls[i]
        south = i == FIRST+SEGMENTS
        panes = 5 if south else 2
        c = w.length/2
        for j in range(FLOORS+1):
            z = SOFFIT+j*STOREY
            w.panel(c, z, w.length, .8 if j < FLOORS else GLASS_TOP-z, teal, .035)
            ledge(m, w, z-.2, .5, .28, blade)
            if j < FLOORS:
                for k in range(panes):
                    if occupied(8, (i-FIRST)*2+k, j):
                        w.panel((k+.5)*w.length/panes, z+.8, w.length/panes-.12,
                                STOREY-1.02, room, .045)
        ledge(m, w, GLASS_TOP-.16, .12, .2, blade)
        if m.detail:
            for k in range(panes+(south)):
                w.panel(max(.05, min(w.length-.05, k*w.length/panes)), SOFFIT, .09,
                        GLASS_TOP-SOFFIT, white, .07)


def body(m):
    count = len(PLAN)
    glazed = set(range(5, count))-{5}
    core = inset(PLAN, [0 if i in glazed else .35 for i in range(count)])
    inner = inset(PLAN, [.35]*count)
    # The restaurant and lobby glazing sits behind the raised prow.
    ground = list(core)
    for i in PROW:
        ground[i] = (core[i][0]+2.9, core[i][1]+(2.9 if i == PROW[-1] else 0))
    ground[FIRST+SEGMENTS+1] = (-17.38, -36.3)
    m.sides(ground, -3, ground, SOFFIT, lobby)
    m.sides(core, SOFFIT, core, DECK, dark)
    m.cap(inner, DECK, gravel)
    for i in range(FIRST-1, FIRST+SEGMENTS+2):
        k = (i+1) % count
        m.quad((*core[i], SOFFIT), (*ground[i], SOFFIT), (*ground[k], SOFFIT),
               (*core[k], SOFFIT), white)
    walls = m.walls(PLAN)
    for i in range(count):
        k = (i+1) % count
        high = GLASS_TOP if i in PROW else STONE_TOP
        m.quad((*PLAN[i], high), (*PLAN[k], high), (*inner[k], high), (*inner[i], high), coping)
        m.quad((*inner[k], DECK), (*inner[i], DECK), (*inner[i], high), (*inner[k], high), coping)
        if i in glazed and i not in PROW:
            walls[i].panel(walls[i].length/2, DECK-.8, walls[i].length, high-DECK+.8, coping, .02)
    for i in (FIRST, FIRST+SEGMENTS+1):
        m.quad((*PLAN[i], DECK), (*inner[i], DECK), (*inner[i], GLASS_TOP),
               (*PLAN[i], GLASS_TOP), coping)
    for i, (n, start) in BAYS.items():
        masonry(m, walls[i], i, n, start)
    # Solid returns beside lower neighbours and the shadow slot at the prow.
    for i in (1, 6, 7, count-1):
        walls[i].panel(walls[i].length/2, -3, walls[i].length, STONE_TOP+3, stone, .025)
    for j in range(1, FLOORS+1):
        for i in (9, count-3, count-2):
            w = walls[i]
            w.panel(w.length/2, SOFFIT+j*STOREY-.3, w.length, .55, white, .04)
    prow(m, PLAN)
    # Round columns carry the prow over a double-height restaurant front.
    for i in range(1, SEGMENTS, 2):
        x, y = CURVE[i]
        m.column(x+1.25, y, -3, .58, SOFFIT+3, coping, 12 if m.detail else 6, cap=False)
    m.column(-23.9, -38.6, -3, .58, SOFFIT+3, coping, 12 if m.detail else 6, cap=False)
    front = m.walls(ground)
    for i in PROW:
        w = front[i]
        w.panel(w.length/2, 3.5, w.length, .28, white, .04)
        if m.detail:
            for k in range(2 if i < PROW[-1] else 4):
                w.panel((k+.5)*w.length/(2 if i < PROW[-1] else 4), 0, .1, SOFFIT, steel, .05)
        if (i-FIRST) % 5 in (0, 2) or i == PROW[-1]:
            w.panel(w.length/2, .4, w.length*.7, 2.8, warm("66655f"), .03)
    # Slim portal and open-topped entrance recess on Ninth Street.
    for y in (1.45, 6.7):
        m.box(-29.15, y, -3, 3, .82, STONE_TOP+3, stone, top=coping)
    m.box(-30.35, 4.07, STONE_TOP-.9, .6, 4.42, .9, stone, top=coping)
    m.box(-29.1, 4.07, 4.6, 2.9, 4.42, .35, white)


def oriels(m):
    """Four shallow vertical bays facing Eighth Street."""
    for k, y in enumerate((-20.92, -11.73, -2.63)):
        m.prism(rectangle(30.95, y, 1.2, 5.28), 3.9, 35.1, dark, white)
        for w in m.walls(rectangle(30.95, y, 1.2, 5.28))[:3]:
            for j in range(9):
                z = SOFFIT+(j-1)*STOREY if j else 3.9
                w.panel(w.length/2, z, w.length, .7, teal, .03)
                ledge(m, w, z-.12, .16, .2, blade)
            if m.detail and w.length > 2:
                for s in (.05, 1.76, 3.52, 5.23):
                    w.panel(s, 3.9, .09, 31.2, white, .06)
            if w.length > 2:
                for j in range(FLOORS-1):
                    if (j*3+k*2) % 7 in (0, 3):
                        w.panel(w.length*(.17 if j % 2 else .5), SOFFIT+j*STOREY+.75,
                                1.6, 2.7, room, .045)
    m.box(30.9, 7.16, -3, 1.24, 3.97, STONE_TOP+3.05, stone, top=coping)


def tower(m):
    """Service tower, open crown and its slender roof mast."""
    ring = rectangle(-25.95, 15.05, 9.84, 8.3)
    m.prism(ring, -3, 41.6, stone, gravel)
    south, _, north, west = m.walls(ring)
    for w, s, width in ((west, 4.15, 7.7), (south, .95, 1.7), (north, 8.89, 1.7)):
        w.panel(s, 4.2, width, 36.8, dark, .05)
        for j in range(10):
            z = SOFFIT+j*STOREY
            w.panel(s, z-.3, width, .95, teal, .07)
            w.panel(s, z-.3, width, .2, blade, .1)
        if m.detail:
            for k in range(round(width/1.54)+1):
                w.panel(s-width/2+k*width/round(width/1.54), 4.2, .09, 36.8, white, .12)
    for j, k in ((1, 1), (3, 3), (4, 0), (6, 2)):
        west.panel(.3+1.54*(k+.5), SOFFIT+j*STOREY+.7, 1.4, 2.65, room, .085)
    x, y, w, d = -26, 14.9, 10.4, 9.3
    for sign in (-1, 1):
        m.box(x, y+sign*(d/2-.55), 43.06, w, 1.1, .48, white)
        m.box(x+sign*(w/2-.55), y, 43.06, 1.1, d-2.2, .48, white)
        for v in (-3.6, 0, 3.6):
            m.box(x+sign*4.3, y+v, 41.6, .22, .22, 1.46, white)
    if m.detail:
        for k in range(1, 12):
            m.box(x+3.55, y-d/2+.75*k+.15, 43.18, 1, .13, .22, white)
    m.column(-29.7, 11.6, 41.6, .17, 14.4, white, 6 if m.detail else 4, .07)


def roof(m):
    # Broad mechanical penthouse, with two corners open to the sky.
    ring = [(-21, -21.5), (21.7, -21.5), (21.7, -.5), (10.5, -.5), (10.5, 19.2),
            (-9.2, 19.2), (-9.2, 13), (-21, 13)]
    m.prism(ring, DECK, PENT, stone, gravel)
    for w in m.walls(ring):
        w.box(w.length/2, PENT, w.length, .35, .22, coping, -.18)
    for x, y, w, d in ((21.35, 9.35, .7, 19.7), (15.75, 18.6, 10.5, 1.2),
                       (-15.1, 18.6, 11.8, 1.2), (-20.6, 15.5, .8, 5)):
        m.box(x, y, DECK, w, d, PENT-DECK+.22, steel)
    for k, (x, y, w) in enumerate(((16.8, 15.7, 6), (15.7, 11.1, 6.6), (16.8, 6, 6))):
        m.box(x, y, DECK, w, 3.1, 3.7, "a5afaf")
        if m.detail:
            m.column(x, y, DECK+3.7, 1.35, .3, "59656b", 14)
            for a in (0, 1.571):
                m.box(x, y, DECK+4.02, 2.3, .2, .06, white, a)
    for x, y in ((-17.2, 15), (-12.8, 16.1)):
        m.box(x, y, DECK, 3.7, 1.8, 2.5, "527f71")
    # Dark solar groups form an open U around roof hatches and exhausts.
    arrays = [(-15.1, -4, 6, 29), (-10.9, 8.2, 2, 3.5), (-10.9, -15.4, 2, 6),
              (-3.4, 11, 6.3, 10.8), (3.4, 10.4, 6, 11.8),
              (-4, -15.9, 6, 5.8), (13.5, -10.6, 10.4, 14.3), (7.1, -9, 2.1, 3.4),
              (7.1, -13.5, 2.1, 2.2), (7.1, -17, 2.1, 2.1)]
    for x, y, w, d in arrays:
        m.box(x, y, PENT+.16, w, d, .2, panel, bottom=False)
        if m.detail:
            for k in range(1, round(d/1.7)):
                m.box(x, y-d/2+k*d/round(d/1.7), PENT+.36, w, .1, .03, steel, bottom=False)
            for k in range(1, round(w/2.05)):
                m.box(x-w/2+k*w/round(w/2.05), y, PENT+.36, .08, d, .035, steel, bottom=False)
    for x, y, w, h in ((-7, 3.5, 2.1, 1.1), (-2.6, 3.5, 2.1, 1.1), (.9, 3.1, 1.9, .7),
                       (-8.8, -5.5, 2, 1), (-7, -9, 1.9, .7), (1.2, -9.8, 1.9, 1.1)):
        m.box(x, y, PENT, w, w*.87, h, "dadbd3")
    m.box(3.5, -4.5, PENT, 2.7, 1.4, 1.1, "a57564")
    m.column(2.7, -15.4, PENT, .55, 1.3, steel, 8)
    # Low service enclosure on the west roof strip.
    m.box(-23, -9.5, DECK, 3.8, 13, .5, "ada89b")
    m.box(-23, -14.4, DECK+.5, 3, 3.5, 2.2, "c7d0d2")


def terrace(m):
    """Occupied south roof with hedges, dining tables and five pale trellises."""
    m.cap([(-24.2, -37.6), (-17.7, -36.4), (-17.7, -35.7), (-.35, -35.7),
           (-.35, -27.7), (8.5, -27.7), (8.5, -21.6), (-27, -21.6)],
          DECK+.12, pavers("d9cbb8"))
    for x, y, w, d, a in ((-26.2, -28.6, 1, 14, .115), (-9, -36.4, 13, .9, 0),
                          (-.9, -32.5, .9, 7, 0), (-20.6, -37.2, 5.8, .9, .21),
                          (-13.5, -22.2, 16, .8, 0), (8, -24.8, 1.1, 5, 0)):
        m.box(x, y, DECK, w, d, .55, "a59379", a)
        m.box(x, y, DECK+.55, w*.9, d*.96, .6, hedge, a, bottom=False)
    for k in range(5):
        x = -12.7+2.45*k
        for dx in (-.65, .65):
            m.box(x+dx, -25.6, DECK+2.7, .13, 6.4, .18, white)
            if m.detail:
                for y in (-28.6, -22.8):
                    m.box(x+dx, y, DECK+.1, .13, .13, 2.6, white)
        if m.detail:
            for j in range(9):
                m.box(x, -28.4+.7*j, DECK+2.88, 1.6, .07, .08, white)
            shrub(m, x, -29.6, DECK+.12, .72, "8a5545" if k == 3 else "5b7a45", 7)
    if m.detail:
        for x, y in ((-24, -25), (-23.8, -31), (-21.5, -33.5), (-11.8, -33),
                     (-6.2, -32.5), (-2.8, -34), (3.5, -24.8)):
            m.box(x, y, DECK+.75, 1, 2, .1, "d8d6cd")
            m.box(x, y, DECK+.12, .18, 1.2, .63, steel)
        shrub(m, -18.7, -28.8, DECK+.12, 1.35, "687d47")
        shrub(m, -16.5, -28.7, DECK+.12, 1.05, "9a5541")
    for x in (-20, -7):
        m.light(x, -31, DECK+2.4, 5, "ffc37b")


def street(m):
    # Light glass canopy over the Ninth Street planting and cafe edge.
    outer = -31.1
    for i in range(1, SEGMENTS):
        (x, y), (u, v) = CURVE[i], CURVE[i+1]
        if i < SEGMENTS-1:
            m.quad((outer, v, 4.7), (u+2, v, 4.35), (x+2, y, 4.35), (outer, y, 4.7),
                   clear_glass("b8d2d3"))
        if m.detail:
            m.beam((outer, y, 4.62), (x+2, y, 4.27), .08, white, 4)
        if i % 3 == 1:
            m.column(outer+.25, y, -1, .1, 5.65, white, 6 if m.detail else 4)
    m.box(outer, (CURVE[1][1]+CURVE[-2][1])/2, 4.58, .14, CURVE[1][1]-CURVE[-2][1], .22, white)
    for y in (-30, -18, -6):
        m.light(-29.4, y, 4.1, 5.5, "ffc27a")
    m.light(-20.5, -41.5, 4.6, 6, "ffc27a")
    m.light(-29.8, 4, 4.2, 4.5, "ffd2a0")
    # Low rear wings close the measured gap to the next office building.
    m.prism([(-26.2, 27.1), (0, 27.1), (0, 30.55), (-26.2, 30.55)], -3, 33.6, stone, "b7a58d")
    m.prism([(0, 27.1), (30.55, 27.1), (30.8, 34.4), (-2.65, 34.4), (-2.65, 30.55), (0, 30.55)],
            -3, 8, stone, "a18b72")
    m.prism([(-30.75, 19.2), (-26.2, 19.2), (-26.2, 30.55), (-30.4, 30.55)],
            -3, SOFFIT, stone, "8e8d87")
    m.wall((-30.4, 30.55), (-30.75, 19.2)).panel(5.7, .4, 8.6, 5, lobby, .05)


def build(m):
    body(m)
    oriels(m)
    tower(m)
    roof(m)
    terrace(m)
    street(m)
