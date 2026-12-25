"""1300 19th Street NW. Brick and precast bands folded around stepped office bays."""
from art import (ashlar, brick, circle, glass, lit, metal,
                 rectangle, warm)
from details import shrub

PLACE = dict(
    name='1300 19th Street NW',
    at=[-77.0439868, 38.9074726],
    angle=0,
    group='building',
    order=99,
    detail=62,
    replace=[[0, -.5, 4, 4]],
    view=[5, -3, 12, 18.75, 52, -66],
)

# Survey roof outline, squared up. Counterclockwise from the southwest corner.
WEST, EAST, NORTH, SOUTH = -30.15, 28.92, 12.16, -11.1
FRONT, SIDE = -13.28, 31.12
BAYS = [(-19.77, -13.7), (-10.62, -4.7), (-1.48, 4.53), (7.67, 13.68), (16.82, 22.76)]
EAST_BAYS = [(-4.84, 1.08), (4.34, 10.19)]
PLAN = [(WEST, SOUTH)]
for _a, _b in BAYS:
    PLAN += [(_a, SOUTH), (_a, FRONT), (_b, FRONT), (_b, SOUTH)]
PLAN += [(EAST, SOUTH)]
for _a, _b in EAST_BAYS:
    PLAN += [(EAST, _a), (SIDE, _a), (SIDE, _b), (EAST, _b)]
PLAN += [(EAST, NORTH), (WEST, NORTH)]
# The street floor steps back beneath the corner bay to shelter the entrance.
COURT = BAYS[-1][1], EAST_BAYS[0][0]
STREET = [COURT if p == (EAST, SOUTH) else p for p in PLAN
          if p not in ((COURT[0], SOUTH), (EAST, COURT[1]))]

BASE, SOFFIT, FIRST = -2.6, 4.95, 5.55
STOREY, BRICK, SASH = 3.3, 1.0, 1.7
FLOORS = 6
ROOF, PARAPET = 25.7, 26.2

red = brick("93503f")
precast = ashlar("d8cebb")
column = ashlar("d9cfbc")
pane = glass("4b7480")
deep = glass("38545e")
frame = "a4aaa7"
gravel = "9c9b96"
solar = glass("26374f")
slate = ashlar("667770")
rooms = [warm("66705f"), warm("756c57"), warm("5b6a68")]


def inset(ring, d):
    """Offset an axis-aligned outline inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        for p, q in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(q[0]-p[0]) > abs(q[1]-p[1]):
                v = y+(d if q[0] > p[0] else -d)
            else:
                u = x+(-d if q[1] > p[1] else d)
        out.append((u, v))
    return out


def divisions(length):
    return max(1, round(length/3))


def glazing(m, ring, z, height, rails, seed, share):
    """Folded ribbon glass. Occupied rooms match at both levels of detail."""
    for i, w in enumerate(m.walls(ring)):
        n = divisions(w.length)
        step = w.length/n
        for k in range(n):
            if w.length > 2.5 and (i*37+seed*53+k*29+i*k*7) % 100 < share:
                w.panel(step*(k+.5), z+.05, step-.16, height-.1,
                        rooms[(i+seed+k) % 3], .03)
        if not m.detail:
            continue
        for r in rails:
            w.panel(w.length/2, z+r-.045, w.length, .09, frame, .07)
        for k in range(n+1):
            s = min(max(k*step, .07), w.length-.07)
            w.panel(s, z, .14, height, frame, .085)


def array(m, x0, y0, x1, y1, z):
    """Low photovoltaic field with narrow aisles between the rows."""
    m.box((x0+x1)/2, (y0+y1)/2, z+.2, x1-x0, y1-y0, .12, metal("6e7780"), top=solar)
    if not m.detail:
        return
    top = z+.35
    nx, ny = max(1, round((x1-x0)/2.1)), max(1, round((y1-y0)/1.75))
    for i in range(1, nx):
        x = x0+(x1-x0)*i/nx
        m.quad((x-.05, y0, top), (x+.05, y0, top), (x+.05, y1, top), (x-.05, y1, top), "a7b0b7")
    for j in range(1, ny):
        y = y0+(y1-y0)*j/ny
        m.quad((x0, y-.07, top+.02), (x1, y-.07, top+.02), (x1, y+.07, top+.02),
               (x0, y+.07, top+.02), "8d979d")


def drum(m, x, y):
    """Full-height round pier standing in a notch, jointed at each storey."""
    m.column(x, y, BASE, .72, PARAPET+.12-BASE, column, 16 if m.detail else 8)
    if m.detail:
        for f in range(FLOORS+1):
            m.column(x, y, FIRST+f*STOREY-.62, .755, .1, "b9ae9b", 16)


def entrance(m):
    x, y = COURT
    # Exposed ceiling below the corner bay, facing down.
    m.quad((x, y, SOFFIT), (EAST, y, SOFFIT), (EAST, SOUTH, SOFFIT), (x, SOUTH, SOFFIT),
           "c4b8a2")
    n = 3
    for j in range(n):
        d = .42*(n-1-j)
        m.box((x+EAST+d)/2, (y+SOUTH-d)/2, BASE, EAST+d-x, y-SOUTH+d, .16*(j+1)-BASE,
              ashlar("b5b5ae"), bottom=False)
    back = m.wall((x, y), (EAST, y))
    back.panel(3.1, .5, 3.6, 2.75, warm("8a7452"), .1)
    if m.detail:
        for s in (1.3, 2.5, 3.7, 4.9):
            back.panel(s, .5, .1, 2.75, metal("c9cfcf"), .14)
        back.box(3.1, 3.3, 4.1, .9, .16, metal("c9cfcf"), .45)
        for u in (24.6, 27):
            m.column(u, -8, SOFFIT-.06, .18, .05, lit("ffdfa8"), 8)
    # Low slate planter between the entrance steps and N Street.
    m.box(27.4, -13.45, BASE, 6.6, 2.2, .62-BASE, slate, top="6d5b47", bottom=False)
    if m.detail:
        for i in range(5):
            shrub(m, 24.9+i*1.25, -13.45+.2*(-1)**i, .6, .56+.06*(i % 3),
                  ("5b8a50", "7d9a55", "a593b8")[i % 3], 7)
    m.light(25.8, -8, 3.6, 5.5, "ffcf8e")


def rooftop(m):
    inner = inset(PLAN, .38)
    m.cap(PLAN, PARAPET, "ddd4c3", [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, precast)
    m.cap(inner, ROOF, gravel)
    # Penthouse, plant well and lift overrun.
    x0, x1, y0, y1, top = -23.5, 19, -6.9, 5.4, 28.8
    m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, "c3b9a7", top="dddcd6", bottom=False)
    if m.detail:
        for w in m.walls(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)):
            w.box(w.length/2, top, w.length, .3, .28, "d5cfc2", -.16)
    m.box(.5, 1.9, top, 10.4, 5, 1.1, "cfcac0", bottom=False)
    array(m, -4.3, -.2, 5.3, 4, top+1.1)
    m.box(-19.3, 1.9, top, 6.6, 5, .5, "4f585b", bottom=False)
    m.box(-18.9, 1.9, top+.5, 4.6, 4, .6, metal("8f9a9f"), bottom=False)
    m.column(-18.9, 1.9, top+1.1, 1.75, .3, metal("c3cacd"), 16 if m.detail else 8, cap="39444a")
    if m.detail:
        for a in circle(-18.9, 1.9, 1.6, 6):
            m.beam((-18.9, 1.9, top+1.46), (*a, top+1.46), .13, "dfe4e5", 4)
    for field in ((-14, .2, -6, 4), (-21, -6, 17.4, -3), (9, -2.6, 17.4, 3.2)):
        array(m, *field, top)
    for field in ((19.9, -7, 27, 4.4), (17.6, 6.6, 27.6, 10.2),
                  (-26, -10, 4.6, -7.9), (5.8, -10, 25.4, -7.9), (-28.7, -8.6, -26.9, 9)):
        array(m, *field, ROOF)


def build(m):
    # Tall street floor, with an open southeast corner.
    m.sides(STREET, BASE, STREET, .45, slate)
    m.sides(STREET, .45, STREET, SOFFIT, deep)
    glazing(m, STREET, .45, SOFFIT-.45, (.02, 1.75, 2.5, 3.2, 3.9), 1, 24)
    # The same three bands wrap every fold of the plan, on every upper floor.
    m.sides(PLAN, SOFFIT, PLAN, FIRST, precast)
    for f in range(FLOORS):
        z = FIRST+f*STOREY
        sill, head = z+BRICK, z+BRICK+SASH
        m.sides(PLAN, z, PLAN, sill, red)
        m.sides(PLAN, sill, PLAN, head, pane)
        glazing(m, PLAN, sill, SASH, (.05, .46, .87, 1.28), f+2, 21)
        m.sides(PLAN, head, PLAN, PARAPET if f == FLOORS-1 else z+STOREY, precast)
    # One round pier per notch, plus the pair that frames the entrance corner.
    for (_, a), (b, _) in zip(BAYS, BAYS[1:]):
        drum(m, (a+b)/2, SOUTH-.55)
    drum(m, BAYS[-1][1]+1.35, SOUTH-.45)
    drum(m, EAST+.45, EAST_BAYS[0][0]-1.35)
    drum(m, EAST+.45, (EAST_BAYS[0][1]+EAST_BAYS[1][0])/2)
    drum(m, EAST+.45, NORTH-.85)
    entrance(m)
    rooftop(m)
