"""1330 Connecticut Avenue: banded brick offices behind a retained masonry front."""
from math import hypot, pi

from art import brick, curtain, glass, metal, rectangle, standing_seam, warm
from details import flag

PLACE = dict(
    name="1330 Connecticut Avenue",
    at=[-77.0430006, 38.9077856],
    angle=0,
    group="building",
    order=40,
    detail=62,
    replace=[[0, 0, 3, 3]],
    view=[-4, -6, 15, 18.35, 58, 42],
)

# Surveyed limits of the west wing, and the 19th Street front in three equal
# ranges separated by two balcony recesses.
W, E, S, N = -21.9, -2.6, -46.9, 23.2
RANGE, GAP = 19.8, 5.35
C0, C1 = S+RANGE+GAP, S+2*RANGE+GAP
N0 = C1+GAP
S1 = S+RANGE
DEEP = -19.5            # back wall of the recesses
TERRACE = -15.4         # face of the upper setback

FIRST, STOREY = 5.6, 4.25
def level(k): return FIRST+(k-1)*STOREY

RED = brick("c98765")
OLD = brick("9c6256")
STONE = "d8cbb7"
SHADE = "bfb19d"
PALE = "dcdad2"
FRAME = metal("bcc3c4")
PANE = glass("5d7685")
GROUND = -3


def north(x):
    """The surveyed party line on the north side."""
    return 23.2+(x-W)*.476


def corners(ring, radius, cut):
    """Round the chosen corners, or slice them off for the glass behind."""
    out = []
    for i, (x, y) in enumerate(ring):
        if i not in cut:
            out.append((x, y))
            continue
        ends = []
        for a, b in (ring[i-1], ring[(i+1) % len(ring)]):
            k = radius/hypot(a-x, b-y)
            ends.append((x+(a-x)*k, y+(b-y)*k))
        (a, b), (c, d) = ends
        for j in range(7):
            t = j/6
            out.append(((1-t)**2*a+2*t*(1-t)*x+t*t*c, (1-t)**2*b+2*t*(1-t)*y+t*t*d))
    return out


def inset(ring, amount, chamfer, cut):
    """Pull in a nearly rectangular ring. Cut its open corners diagonally."""
    x0, y0 = [sum(p)/len(ring) for p in zip(*ring)]
    small = [(x+(amount if x < x0 else -amount), y+(amount if y < y0 else -amount))
             for x, y in ring]
    out = []
    for i, (x, y) in enumerate(small):
        if i not in cut:
            out.append((x, y))
            continue
        for a, b in (small[i-1], small[(i+1) % len(small)]):
            k = chamfer/hypot(a-x, b-y)
            out.append((x+(a-x)*k, y+(b-y)*k))
    return out


def offset(ring, distances):
    """Move each side of a convex outline inward by a chosen round distance."""
    lines = []
    for (x, y), (u, v), d in zip(ring, ring[1:]+ring[:1], distances):
        n = hypot(u-x, v-y)
        a, b = -(v-y)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for (a, b, c), (d, e, f) in zip(lines[-1:]+lines[:-1], lines):
        k = a*e-b*d
        out.append(((c*e-b*f)/k, (a*f-c*d)/k))
    return out


def occupied(seed, floor, i):
    return (seed*41+floor*59+i*37+(i//3)*floor*23) % 17 < 3


def ribbon(m, ring, floors, seed, skip=()):
    """Dark glass core. Individual occupied panes and fine mullions go on top."""
    a, b = level(floors[0])-1.4, level(floors[-1]+1)-1.2
    m.prism(ring, a, b, PANE, cap=False)
    for side, w in enumerate(m.walls(ring)):
        if side in skip or w.length < 1:
            continue
        count = max(1, round(w.length/1.55))
        step = w.length/count
        for k in floors:
            sill, high = level(k)+.75, 2.2
            for i in range(count):
                if occupied(seed+side, k, i):
                    w.panel((i+.5)*step, sill+.06, step-.12, high-.12,
                            warm("66727a"), .04)
            if m.detail:
                for i in range(count+1):
                    w.panel(min(w.length-.05, max(.05, i*step)), sill, .1, high, FRAME, .07)


def band(m, ring, k, cut=(), roof=False):
    shape = corners(ring, 1.75, cut)
    top = level(k)+.78
    m.prism(shape, level(k)-1.3, top, RED, PALE if roof else RED, bottom=True)
    if roof and m.detail:
        x0, y0 = [sum(p)/len(shape) for p in zip(*shape)]
        rim = [(x+(.14 if x < x0 else -.14), y+(.14 if y < y0 else -.14)) for x, y in shape]
        m.edge(rim, top+.04, .09, FRAME, 4)
        m.edge(rim, top+.72, .035, FRAME, 3)
        for a, b in zip(rim, rim[1:]+rim[:1]):
            n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/2.4))
            for i in range(n):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                m.beam((x, y, top), (x, y, top+.72), .03, FRAME, 3)


def box(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def range_north(x1): return [(W, N0), (x1, N0), (x1, north(x1)), (W, north(W))]


def pillar(m, x, y, top, z=GROUND):
    m.column(x, y, z, .74, top-z, RED, 12 if m.detail else 7, cap=False)


def west_wing(m):
    south = box(W, E, S, S1)
    middle = box(W, TERRACE, C0, C1)
    upper = range_north(TERRACE)

    # Plate glass at street level, held back beneath the first brick band.
    shop = [(W+1.7, S+1.7), (E-.7, S+1.7), (E-.7, north(E)-.3), (W+1.7, north(W)-.3)]
    m.prism(shop, GROUND, level(1)-1.25, curtain("52646a"), cap=False)
    walls = m.walls(shop)
    for i in (0, 3):
        w = walls[i]
        w.panel(w.length/2, GROUND, w.length, .45-GROUND, "a7a199", .05)
        w.panel(w.length/2, 3.2, w.length, .13, FRAME, .06)
        n = round(w.length/(1.6 if m.detail else 6.4))
        for j in range(n+1):
            w.panel(min(w.length-.07, max(.07, j*w.length/n)), .45, .12, 3.9, FRAME, .08)
    entrance = walls[3]
    for s in (N-S1-1.5, N-C1-2.6):
        entrance.box(s, .1, 3.6, .5, 3.2, metal("788287"), .2)
        entrance.panel(s, .25, 2.7, 2.7, warm("8b7b61"), .48)

    # Recess wall, seen behind the balconies.
    m.prism([(DEEP, S+3), (E-.4, S+3), (E-.4, -7), (DEEP, -7)], level(1)-1, level(5)-1, PANE, cap=False)
    m.prism([(DEEP, -7), (-8, -7), (-8, north(-8)-.4), (DEEP, north(DEEP)-.4)],
            level(1)-1, level(6)-1, PANE, cap=False)

    for y0, y1, floors in ((S1, C0, (5,)), (C1, N0, (4, 5))):
        w = m.wall((DEEP, y1), (DEEP, y0))
        for k in floors:
            w.panel(w.length/2, level(k)-1.3, w.length, 2.08, RED, .06)

    # Each range has continuous strip windows and an open rounded corner.
    ribbon(m, inset(south, .42, 2.5, (0, 1, 3)), range(1, 5), 3)
    ribbon(m, inset(middle, .42, 2.3, (0, 3)), range(1, 6), 8, skip=(2,))
    ribbon(m, inset(upper, .42, 2.3, (0,)), range(1, 7), 13, skip=(2, 3))

    # Lower floors run through the recesses. Upper floors break into ranges.
    whole = [(W, S), (E, S), (E, north(E)), (W, north(W))]
    for k in (1, 2, 3):
        band(m, whole, k, (0, 1))
    band(m, box(W, E, S, C1), 4, (0, 1, 3))
    band(m, range_north(E), 4, (0,))
    band(m, south, 5, (0, 1, 3), True)
    band(m, middle, 5, (0, 3))
    band(m, upper, 5, (0,))
    band(m, middle, 6, (0, 3), True)
    band(m, upper, 6, (0,))
    band(m, upper, 7, (0,), True)

    d = 1.02
    for x, y, k in ((W+d, S+d, 5), (E-d, S+d, 5), (W+d, S1-d, 5), (W+d, C0+d, 6),
                    (W+d, C1-d, 6), (W+d, N0+d, 7)):
        pillar(m, x, y, level(k)-1)
    if m.detail:
        for y0, y1, floors in ((S1, C0, (1, 2, 3, 4)), (C1, N0, (1, 2, 3))):
            for k in floors:
                z = level(k)+.78
                for h in (.28, .55):
                    m.beam((W+.18, y0-.5, z+h), (W+.18, y1+.5, z+h), .035, FRAME, 4)
            for k in range(1, 6):
                w = m.wall((DEEP, y1), (DEEP, y0))
                for j in range(4):
                    w.panel(.2+j*(w.length-.4)/3, level(k)+.75, .1, 2.2, FRAME, .05)

    # Two setbacks at N Street and the occupied roof terrace above.
    fifth = box(W+2.1, E-.15, S+6.4, C0)
    ribbon(m, inset(fifth, .4, 1.9, (0, 1)), [5], 21, skip=(4,))
    band(m, fifth, 6, (0, 1), True)
    pillar(m, fifth[0][0]+.95, fifth[0][1]+.95, level(6)-1, level(5)+.7)
    pillar(m, fifth[1][0]-.95, fifth[1][1]+.95, level(6)-1, level(5)+.7)
    sixth = box(TERRACE, E-.3, S+12.8, -7.05)
    # The top floor is mostly blank brick above a low window strip.
    m.prism(inset(box(TERRACE, E-.3, C0-1, -7.05), .4, 1, ()), level(5)-1, level(6),
            PANE, cap=False)
    ribbon(m, inset(sixth, .4, 1.8, (0, 1)), [6], 27, skip=(4,))
    band(m, sixth, 7, (0, 1), True)

    top = level(7)+.78
    # Beds and the stair hatch divide the terrace into quarters and sixths.
    x0, x1, y0, y1 = TERRACE, E-.3, S+12.8, -7.05
    wide, deep = x1-x0, y1-y0
    for u, v, w, l, paint in ((1/5, 1/2, 1/4, 2/3, "7d8b58"), (3/4, 2/3, 1/3, 2/5, "65854b"),
                              (3/4, 1/6, 1/3, 1/6, "76774d")):
        m.box(x0+u*wide, y0+v*deep, top, w*wide, l*deep, .38, "a77c62", top=paint, bottom=False)
    hx, hy = x0+.75*wide, y0+deep/3
    m.box(hx, hy, top, 5, 2.5, 1.1, PALE, bottom=False)
    if m.detail:
        m.box(hx+.6, hy, top+1.1, 3, 1.4, .05, "4a5052")
    flag(m, fifth[0][0]+1.3, fifth[0][1]+1.3, level(6)+.78, 41.7-level(6)-.78)

    # Long ribbed roof light between the terrace and the main block.
    z = level(6)+.35
    m.box((TERRACE-9.9)/2, 8, level(5), 9.9+TERRACE+11.2, 30, z-level(5), RED, top="8a817a", bottom=False)
    m.box((TERRACE-9.9)/2+.5, 8, z, 4, 24, 1.2, FRAME, top=standing_seam("aebbc0"), bottom=False)

    # Low service roofs in the courtyard.
    m.box(-.9, -20.6, GROUND, 3.6, 26.8, 4.6-GROUND, RED, top="77736d", bottom=False)
    m.box(2.6, -30.5, GROUND, 3.5, 6.7, 4.3-GROUND, "a99e91", top="8b8882", bottom=False)


def avenue(m):
    roof = 31.05
    main = [(-9.9, -7.15), (37.5, -7.25), (20.4, 30.4), (15.8, 40.2),
            (4, 35), (-6.6, 30.3), (-9.9, 28.9)]
    m.prism(main, GROUND, roof, OLD, PALE)
    w = m.wall((37.5, -7.25), (15.8, 40.2))
    mid = w.length/2
    w.box(mid, roof, w.length, .5, .8, OLD, -.25, top=STONE)

    base, pitch = 9.05, 3.62
    unit = w.length/5
    # Limestone lower floors. The surface owns the wall below the brick.
    w.panel(mid, GROUND, w.length, base-GROUND, STONE, .14)
    for g in range(5):
        c = (g+.5)*unit
        lobby = g == 2
        for j in range(5):
            s = c+(j-2)*1.72
            for k in range(7):
                if lobby and k == 0:
                    continue
                on = occupied(g+2, k, j+g*5)
                w.panel(s, 6.15+k*pitch, 1.02, 1.95,
                        warm("66727a") if on else glass("536a7c"), .3)
                if m.detail:
                    w.panel(s, 7.08+k*pitch, 1.02, .09, metal("454b52"), .33)
                    w.panel(s, 6.05+k*pitch, 1.16, .1, STONE if k == 0 or 0 < j < 4 else OLD, .31)
        # Three pale window columns stand between brick outer columns.
        head = 6.15+5*pitch+1.95
        w.panel(c, base, 5.16, head-base, STONE, .2)
        cap = 6.15+6*pitch+1.95+.1
        w.panel(c, cap, 5.16, roof+.78-cap, STONE, .2)
        for j in range(4):
            w.panel(c+(j-1.5)*1.72, base, .3, cap-base, STONE, .25)
        if m.detail:
            for j in range(4):
                for side in (-.2, .2):
                    w.panel(c+(j-1.5)*1.72+side, base, .07, cap-base, SHADE, .27)
        # Wide flat brick piers mark the five bays.
        w.box(g*unit+(.55 if g == 0 else 0), base, 1.1 if g == 0 else 1.5, .3, roof-base, OLD, .15)
        opening, top = 8.0, 8.8 if lobby else 4.55
        w.panel(c, GROUND, opening+.5, top-GROUND+.2, SHADE, .2)
        w.panel(c, .25, opening, top-.25, glass("6f6a5c") if lobby else curtain("586263"), .26)
        w.panel(c, GROUND, opening, .25-GROUND, "817b72", .25)
        for j in range(5 if m.detail else 3):
            w.panel(c+opening*(j/(4 if m.detail else 2)-.5), .25, .13, top-.25, FRAME, .32)
        w.panel(c, 3.35, opening, .14, FRAME, .34)
        if lobby:
            # Selected warm panes suggest the timber-lined hall.
            for j, z, h in ((0, 5.2, 3.4), (1, .3, 2.95), (2, .3, 2.95), (2, 5.2, 3.4)):
                w.panel(c+opening*(j-1.5)/4, z, 1.8, h, warm("9a7a55"), .29)
    w.box(w.length-.55, base, 1.1, .3, roof-base, OLD, .15)
    # Shallow glass canopy at the lobby. No lettering or number.
    w.box(mid, 4.75, 9.4, 2.5, .2, FRAME, 1.4, top=glass("a4bdb6"))
    if m.detail:
        for j in (-1, 0, 1):
            w.box(mid+j*2.6, 4.68, .35, .35, .06, warm("ffdca8"), 1.6)
            m.light(*w.pt(mid+j*2.6, 4.5, 1.6), 3.4, "ffc98a")

    # Courtyard windows on the south wall.
    south = m.wall((-9.9, -7.15), (37.5, -7.25))
    for k in range(6):
        for j in range(7):
            on = occupied(31, k, j)
            south.panel(13+j*2.05, 6.4+k*pitch, 1.35, 1.75,
                        warm("66727a") if on else PANE, .06)

    # Broad beige upper storey, a little lower than the central plant roof.
    beige = "c6bba7"
    simple = [main[0], main[1], main[3], main[6]]
    first = offset(simple, (.4, 6, .5, .5))
    m.prism(first, roof, 35.2, "c9bfae", beige)
    f = m.wall(first[1], first[2])
    count = 15
    step = f.length/count
    for j in range(count):
        f.panel((j+.5)*step, roof+.9, step-.45, 1.9,
                warm("66727a") if occupied(37, 2, j) else PANE, .06)
    second = offset(first, (2.5, 3, 5, 3))
    (a, b), (c, d) = second[1:3]
    k = 2/hypot(c-a, d-b)
    second[1:2] = [(a-3.5, b), (a+(c-a)*k, b+(d-b)*k)]
    # Plant well at the west edge, a quarter of the roof wide, in two halves.
    west, base_y = second[0]
    length = second[-1][1]-base_y
    pw, pl = (second[2][0]-west)/4, .72*length
    px, py = west+.4+pw/2, base_y+.5+pl/2
    pit = rectangle(px, py, pw, pl)
    m.prism(second, 35.2, 37, "b9ae9b", cap=False)
    m.cap(second, 37, "cbc1ad", holes=[pit[::-1]])
    m.sides(pit[::-1], 35.3, pit[::-1], 37, "978d80")
    m.cap(pit, 35.3, "4e5051")
    m.box(px, py, 35.3, pw, .3, 1.65, "978d80", bottom=False)
    n = 14 if m.detail else 8
    fan = px+pw/2-2.1
    for y in (py+t*pl for t in (-.36, -.14, .14, .36)):
        m.box(fan, y, 35.35, 3.5, 3.5, 1.8, metal("8b999f"), bottom=False)
        m.column(fan, y, 37.15, 1.4, .3, metal("b8c5ca"), n, cap="394247")
        if m.detail:
            m.column(fan, y, 37.45, .35, .1, FRAME, 8)
            for a in (0, pi/2):
                m.box(fan, y, 37.47, 2.4, .22, .06, "b9c5c8", a)
    # Hatch and two small skylights at simple fractions of the roof.
    long = second[2][0]-west
    m.box(west+.36*long, base_y+.8*length, 37, 3, 4.8, .16, "e0ded6", .43, bottom=False)
    for u, v in ((.42, .5), (.62, .3)):
        m.box(west+u*long, base_y+v*length, 37, 1.6, 1.5, .5, FRAME, .3,
              top=glass("7f97a2"), bottom=False)
    if m.detail:
        # Ducts on the narrow north ledge.
        a, b = first[3], first[2]
        run = m.wall(a, b)
        for t, l, h in ((.2, 4.5, 1), (.5, 3, 1.5), (.75, 1.6, .9)):
            run.box(run.length*t, 35.2, l, 1.4, h, metal("a8adac"), 1.4)


def build(m):
    west_wing(m)
    avenue(m)
