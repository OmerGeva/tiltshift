"""Lisner Auditorium, a limestone cube behind a deep three-bay portico."""
from art import metal, glass, warm
from details import hip, shrub

PLACE = dict(
    name="Lisner Auditorium",
    at=[-77.0471, 38.8993],
    angle=0,
    group="theater",
    order=82,
    detail=62,
    replace=[[0, .6, 4, 4]],
    view=[3, 1, 7, 18.75, 60, -128],
)

# Survey plan. The body, then the shallow projection of the portico.
WEST, EAST, SOUTH, NORTH = -24.2, 22.55, -16.55, 17.75
FRONT, LEFT, RIGHT = 25.07, -7.0, 8.3
PIER, BAY, RECESS = 1.75, 2.77, 20.4
FLOOR, SOFFIT, PORCH, TOP = .95, 12.95, 14.6, 18.25
DECK, WELL = 17.68, 16.5

LIME = "d8cdb9"
BLOCKS = [LIME, "dfd5c3", LIME, "d0c5b0", "dbcfb8", "d4cbbb"]
stone = LIME
JOINT = "bbb09d"
trim = "e0d6c4"
base = "c0b5a3"
paving = "c9c1b2"
membrane = "d3d1c8"
bronze = metal("4b4840")
green = "78948b"
dark = "4b4841"

BODY = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
OPENINGS = [LEFT + PIER + k*(PIER+BAY) for k in range(3)]


def blocks(w, lo, hi, z, top, seed, holes=()):
    """Alternate courses of square and long stones in close natural tones."""
    course = 1.22
    for j in range(15):
        a, b = max(z, j*course), min(top, (j+1)*course)
        if b-a < .3:
            continue
        size = course*(1+j % 2)
        n = max(1, round((hi-lo)/size))
        step = (hi-lo)/n
        for i in range(n):
            tone = BLOCKS[((i*37 + j*59 + seed*23 + i*j*11) % 17) % 6]
            s = lo+step*(i+.5)
            if any(s+step/2 > p and s-step/2 < q and b > u and a < v for p, q, u, v in holes):
                continue
            if tone != LIME:
                w.panel(s, a, step, b-a, tone, .025)
            if i:
                w.panel(s-step/2, a, .035, b-a, JOINT, .04)
        if a > z:
            w.panel((lo+hi)/2, a-.018, hi-lo, .036, JOINT, .04)


def grille(w, s, z, width, height, rows, cols):
    """A pierced limestone vent with staggered slots."""
    w.panel(s, z, width, height, trim, .05)
    if not w.model.detail:
        w.panel(s, z+height*.2, width*.8, height*.6, "8d8474", .08)
        return
    for j in range(rows):
        for i in range(cols):
            u = (i+.5+(.18 if j % 2 else -.18))/(cols+.36)-.5+.18/(cols+.36)
            w.panel(s+u*width, z+height*(j+.3)/rows, width/cols*.6, height/rows*.42, dark, .08)


def shell(m):
    # One notched plan gives the piers, deep jambs and door walls together.
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, LEFT), (FRONT, LEFT)]
    for y in OPENINGS:
        ring += [(FRONT, y), (RECESS, y), (RECESS, y+BAY), (FRONT, y+BAY)]
    ring += [(FRONT, RIGHT), (EAST, RIGHT), (EAST, NORTH), (WEST, NORTH)]
    m.prism(ring, FLOOR, SOFFIT, stone, cap=False)
    plain = [(WEST, SOUTH), (EAST, SOUTH), (EAST, LEFT), (FRONT, LEFT),
             (FRONT, RIGHT), (EAST, RIGHT), (EAST, NORTH), (WEST, NORTH)]
    m.prism(plain, -3.2, FLOOR, base, cap=False)
    m.prism(BODY, SOFFIT, TOP, stone, cap=False)
    # The portico roof steps down from the wall behind it.
    a, b = (EAST, LEFT), (EAST, RIGHT)
    c, d = (FRONT, RIGHT), (FRONT, LEFT)
    for p, q in ((a, d), (d, c), (c, b)):
        m.quad((*p, SOFFIT), (*q, SOFFIT), (*q, PORCH), (*p, PORCH), stone)
    m.quad(*[(*p, PORCH-.22) for p in (a, d, c, b)], membrane)
    rim = .34
    m.box(FRONT-rim/2, .65, PORCH-.22, rim, RIGHT-LEFT, .24, trim, bottom=False)
    for y in (LEFT+rim/2, RIGHT-rim/2):
        m.box((EAST+FRONT-rim)/2, y, PORCH-.22, FRONT-EAST-rim, rim, .24, trim, bottom=False)

    door = m.wall((RECESS, LEFT), (RECESS, RIGHT))
    for y in OPENINGS:
        mid = y+BAY/2
        s = mid-LEFT
        m.quad((RECESS, y, FLOOR), (FRONT, y, FLOOR), (FRONT, y+BAY, FLOOR),
               (RECESS, y+BAY, FLOOR), paving)
        m.quad((RECESS, y, SOFFIT), (RECESS, y+BAY, SOFFIT), (FRONT, y+BAY, SOFFIT),
               (FRONT, y, SOFFIT), "cfc4b0")
        door.panel(s, FLOOR, BAY-.1, 2.75, metal("b9b7ae"), .05)
        for sign in (-1, 1):
            door.panel(s+sign*.62, FLOOR+.12, 1.02, 2.1, warm("4e4a40"), .1)
        # Pale stone panel above the polished door frame.
        door.panel(s, FLOOR+3.0, BAY*.62, SOFFIT-FLOOR-3.5, "e0d6c1", .04)
        if m.detail:
            door.panel(s, FLOOR+2.34, BAY-.4, .3, dark, .1)
            for sign in (-1, 1):
                door.panel(s+sign*.14, FLOOR+.95, .06, .5, metal("e0ddd0"), .15)
            for x in (21.9, 23.7):
                m.quad((x-.3, mid-.8, SOFFIT-.03), (x-.3, mid+.8, SOFFIT-.03),
                       (x+.3, mid+.8, SOFFIT-.03), (x+.3, mid-.8, SOFFIT-.03), dark)
        m.light(23.2, mid, 4.0, 5.2, "ffcf94")


def walls(m):
    south, east, north, west = m.walls(BODY)
    length = EAST-WEST
    # Five stacked vents over a recessed door on each long side.
    for i, w in enumerate((south, north)):
        s = length-4.4 if i == 0 else 4.4
        for j in range(5):
            grille(w, s, 4.25+2.02*j, 1.85, .72, 3, 4)
        w.panel(s, 1.25, 1.9, 2.35, "a99e8b", .045)
        w.panel(s, 1.25, 1.5, 2.15, metal("575249"), .08)
        small = (length*.72, length*.86) if i == 0 else (length*.70, length*.86)
        if i == 0:
            small = [length-q for q in small]
        for q in small:
            w.panel(q, 1.55, 1.25, 1.2, trim, .045)
            w.panel(q, 1.65, 1.0, 1.0, glass("39454a"), .075)
        if m.detail:
            blocks(w, 0, length, FLOOR, TOP-.3, i, [(s-1, s+1, 0, 13.2)] +
                   [(q-.7, q+.7, 1.4, 2.9) for q in small])
    # Low decorative grilles flank the entrance.
    for y in (LEFT-2.1, RIGHT+2.1):
        grille(east, y-SOUTH, 1.35, .8, 1.75, 5, 2)
    # Rear service entry. Its detail is an estimate.
    west.panel(NORTH+5.5, FLOOR, 2.8, 2.8, metal("767168"), .06)
    if m.detail:
        d = NORTH-SOUTH
        l, r = LEFT-SOUTH, RIGHT-SOUTH
        blocks(east, 0, l, FLOOR, PORCH, 3, [(l-2.6, l-1.6, 1.2, 3.2)])
        blocks(east, r, d, FLOOR, PORCH, 4, [(r+1.6, r+2.6, 1.2, 3.2)])
        blocks(east, 0, d, PORCH+.06, TOP-.3, 5)
        blocks(west, 0, d, FLOOR, TOP-.3, 6, [(NORTH+4, NORTH+7, 0, 3.9)])
        front = m.wall((FRONT, LEFT), (FRONT, RIGHT))
        for k in range(4):
            s = k*(PIER+BAY)
            blocks(front, s, s+PIER, FLOOR, SOFFIT, 7+k)
        blocks(front, 0, RIGHT-LEFT, SOFFIT, PORCH-.24, 15)
        for k, y in enumerate(OPENINGS):
            blocks(m.wall((FRONT, y), (RECESS, y)), 0, FRONT-RECESS, FLOOR, SOFFIT, 16+k)
            blocks(m.wall((RECESS, y+BAY), (FRONT, y+BAY)), 0, FRONT-RECESS, FLOOR, SOFFIT, 19+k)
        for k, (a, b) in enumerate((((EAST, LEFT), (FRONT, LEFT)), ((FRONT, RIGHT), (EAST, RIGHT)))):
            blocks(m.wall(a, b), 0, FRONT-EAST, FLOOR, PORCH, 11+k)
        for w in (south, east, north, west):
            w.panel(w.length/2, TOP-.28, w.length, .28, trim, .04)


def roof(m):
    t = .45
    x0, x1, y0, y1 = WEST+t, EAST-t, SOUTH+t, NORTH-t
    inner = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(BODY, TOP, trim, [inner[::-1]])
    m.sides(inner[::-1], WELL, inner[::-1], TOP, "beb5a5")
    # The stage roof is a shallow well between two side strips.
    a, b, side = -9.5, 10.6, -12.9
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, b), (side, b), (side, a), (x0, a)],
          DECK, membrane)
    m.quad((x0, a, WELL), (side, a, WELL), (side, b, WELL), (x0, b, WELL), "dad8d0")
    for p, q in (((side, a), (x0, a)), ((side, b), (side, a)), ((x0, b), (side, b))):
        m.quad((*p, WELL), (*q, WELL), (*q, DECK+.3), (*p, DECK+.3), "a8a59b")
    for x, y, w, d in ((side+.13, (a+b)/2, .26, b-a+.52), ((x0+side)/2, a-.13, side-x0, .26),
                       ((x0+side)/2, b+.13, side-x0, .26)):
        m.box(x, y, DECK, w, d, .3, "bfbdb4", bottom=False)
    for y in (8.35, -7.35):
        m.box(-18.4, y, WELL, 4.9, 3.9, 2.5, metal("55514b"), top=False, bottom=False)
        hip(m, -18.4, y, WELL+2.5, 5.2, 4.2, 1.35, metal("46433f"))
    # Penthouse, copper skylight and stair hatches.
    m.box(-11.1, 14.3, DECK, 4.6, 2.5, 2.0, "dcdad2", bottom=False)
    for x, y, w, d, h in ((-2.4, 2.0, 1.4, 2.8, 1.3), (-9.2, -14.0, 2.8, 2.5, 1.2),
                          (-22.4, 15.2, 2.3, 3.4, .55), (-22.4, -13.7, 2.3, 3.4, .55)):
        m.box(x, y, DECK, w, d, h, green, bottom=False)
        if m.detail:
            for i in range(1, 5):
                m.box(x, y-d/2+d*i/5, DECK+h, w, .07, .06, "a9beb5", bottom=False)
    for x, y, w, d in ((-19.6, -11.2, 2.1, 1.5), (-16.8, -13.8, 3.5, 2.3)):
        m.box(x, y, DECK, w, d, .6, "a7aaa3", top=glass("63777a"), bottom=False)
        if m.detail:
            for i in range(1, 4):
                m.box(x-w/2+w*i/4, y, DECK+.6, .08, d, .05, "c2c6bf", bottom=False)
            m.box(x, y, DECK+.6, w, .08, .05, "c2c6bf", bottom=False)
    if m.detail:
        for x, y in ((-8.6, 12.0), (19.4, 12.3), (-8.9, -11.0), (19.4, -10.9)):
            m.column(x, y, DECK, .28, .6, green, 8)
            m.column(x, y, DECK+.6, .5, .28, green, 8, .2)
        for x, y in ((8.0, 16.6), (20.9, 1.2), (20.6, 10.9), (20.6, -9.6)):
            m.box(x, y, DECK, .55, .55, .5, "c5c3bb", bottom=False)
    solar(m)


def solar(m):
    """Twenty tilted rows, with gaps for the skylight and roof drains."""
    pv = glass("26303f")
    for i in range(20):
        y = 15.35-1.53*i
        lo = -8.0 if i < 2 or i > 16 else -12.0
        hi = 18.0 if i in (2, 3, 16, 17) else 20.2
        runs = [(lo, hi)]
        if 7 <= i <= 9:
            runs = [(lo, -4.6), (-.4, hi)]
        if i == 8:
            runs = [(-.4, hi)]
        for a, b in runs:
            s, n = y-.55, y+.55
            low, high = DECK+.32, DECK+.52
            m.quad((a, s, low), (b, s, low), (b, n, high), (a, n, high), pv)
            if m.detail:
                m.quad((b, n, DECK), (a, n, DECK), (a, n, high), (b, n, high), "8e9193")
                k = max(1, round((b-a)/3.05))
                for j in range(1, k):
                    x = a+(b-a)*j/k
                    m.quad((x-.045, s, low+.025), (x+.045, s, low+.025),
                           (x+.045, n, high+.025), (x-.045, n, high+.025), "8996a0")


def grounds(m):
    # Broad entrance stair between low stone cheeks.
    y0, y1 = -5.1, 6.5
    n = 6 if m.detail else 3
    for j in range(n):
        d = 1.83/n
        m.box(FRONT+d*(j+.5), (y0+y1)/2, -.6, d, y1-y0, .6+FLOOR-(FLOOR+.03)*j/n, paving, bottom=False)
    for y in ((LEFT+y0)/2, (RIGHT+y1)/2):
        m.box(FRONT+.92, y, -.6, 1.84, 1.8, 1.45, base, top=trim, bottom=False)
    # Three inlaid brick panels in the paved forecourt.
    if m.detail:
        with m.drape():
            for y in OPENINGS:
                c = y+BAY/2
                m.quad((27.7, c-1.4, .26), (30.0, c-1.4, .26), (30.0, c+1.4, .26), (27.7, c+1.4, .26), "b77762")
    # Raised side walks with a retaining wall and steps up from 21st Street.
    for sign, wall, edge in ((1, NORTH, 19.6), (-1, SOUTH, -19.0)):
        c, d = (wall+edge)/2, abs(edge-wall)
        west = -20.4 if sign > 0 else -22.6
        m.box((west+19.6)/2, c, -2.2, 19.6-west, d, 3.4, base, top=paving, bottom=False)
        m.box((west+22.6)/2, edge+sign*.16, -2.2, 22.6-west, .32, 4.0, base, top=trim, bottom=False)
        k = 7 if m.detail else 3
        for j in range(k):
            r = 3.0/k
            m.box(19.6+r*(j+.5), c, -.7, r, d, .7+1.2-1.25*(j+.5)/k, paving, bottom=False)
    # Hedges and low curbs frame the forecourt.
    beds = ((27.2, 10.2, 6.0, 4.1), (27.2, 16.2, 6.0, 2.7), (27.2, -11.5, 6.0, 9.3))
    for x, y, w, d in beds:
        m.box(x, y, -.7, w, d, .95, "bcb2a1", top="6c5a48", bottom=False)
        if not m.detail:
            m.box(x, y, .25, w-1, d-1, .8, "5f8050", bottom=False)
            continue
        nx, ny = 3, max(1, round(d/1.7))
        for i in range(nx):
            for j in range(ny):
                shrub(m, x-w/2+w*(i+.5)/nx, y-d/2+d*(j+.5)/ny, .22,
                      .72+.09*((3*i+5*j) % 3), ("5b7f4c", "6c8d50", "4f7447")[(i+2*j) % 3], 7)


def build(m):
    shell(m)
    walls(m)
    roof(m)
    grounds(m)
