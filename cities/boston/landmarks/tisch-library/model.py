"""Tisch Library, Tufts University. A limestone hillside library with planted
roof terraces, a vaulted lobby and a later bowed front toward Professors Row.

Local +X runs along the long axis, down the hill. Heights are written as survey
elevations and lowered to the model base, 4 m under the map grade at the origin, by h().
"""
from math import atan2, cos, sin, hypot, pi, tau
from art import (ashlar, brick, glass, leaf, lit, metal, pavers, rectangle,
                 standing_seam, warm)
from details import shrub

PLACE = dict(name="Tisch Library", group="civic", at=[-71.1186, 42.4060], angle=-29.03,
             view=[-30, 6, 8, 18.35, 54, 66], detail=70, offset=-4,
             replace=[[-28, 8, 100, 50]])

# The model base sits below the lowest grade, so every wall meets the slope.
GROUND = 27.39-4
DECK, RIM = 37.25, 38.15        # lower terrace and its parapet
UPPER, CROWN = 41.15, 42.0      # planted terrace over the 1965 stacks

LIME = ashlar("e3d8c0")
PLAIN = "e6dcc6"
COPING = "f1e9d8"
SHADE = "b9ab91"
GRANITE = ashlar("a9a798")
MEMBRANE = "a5aaa9"
PAVER = pavers("b0aea6")
PALE = "cfccc0"
DARK = glass("3d5259")
LIGHT = warm("54666a")
MULLION = "7d7567"
COPPER = standing_seam("7fb0a6")
VERDIGRIS = "86aba4"
SKY = glass("86a4ad")
FRAME = "f4f2ea"
STEEL = "eef0ee"
GREEN = "71894f"
SEDUM = "8b7d55"
SOIL = "7a6a52"


def h(elevation):
    return elevation-GROUND


def occupied(i, floor, side):
    """The same scattered rooms stay lit in both levels of detail."""
    return (i*7+floor*5+side*3) % 11 in (0, 4, 9)


def inset(ring, on, t):
    """Mitre the flagged edges inward. Other edges stay where they are."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        k = t if on(i) else 0
        lines.append((a[0]-dy/n*k, a[1]+dx/n*k, dx/n, dy/n))
    out = []
    for p, q in zip(lines[-1:]+lines[:-1], lines):
        det = p[2]*q[3]-p[3]*q[2]
        if abs(det) < 1e-6:
            out.append((q[0], q[1]))
            continue
        s = ((q[0]-p[0])*q[3]-(q[1]-p[1])*q[2])/det
        out.append((p[0]+s*p[2], p[1]+s*p[3]))
    return out


def shell(m, ring, foot, deck, top, wall, roof, hidden=(), t=.5):
    """Exterior walls, a real parapet thickness and a recessed roof deck."""
    inner = inset(ring, lambda i: i not in hidden, t)
    n = len(ring)
    for i in range(n):
        if i in hidden:
            continue
        a, b, c, d = ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, foot), (*b, foot), (*b, top), (*a, top), wall)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)
        m.quad((*c, deck), (*d, deck), (*d, top), (*c, top), PLAIN)
    m.cap(inner, deck, roof)


def opening(m, w, s, z, width, height, on, columns=2, rows=3, out=.06):
    w.panel(s, z, width, height, LIGHT if on else DARK, out)
    if not m.detail:
        return
    for j in range(columns+1):
        w.panel(s-width/2+j*width/columns, z, .11, height, MULLION, out+.05)
    for j in range(rows+1):
        w.panel(s, z+j*(height-.1)/rows, width, .1, MULLION, out+.05)


def bays(m, w, n, floors, side, share=.56, margin=.7, stone=True, columns=2):
    """Limestone frame, granite between the window columns."""
    pitch = (w.length-2*margin)/n
    low, high = floors[0][0]-.35, floors[-1][0]+floors[-1][1]+.3
    if stone:
        w.panel(w.length/2, low, w.length-2*margin+.3, high-low, GRANITE, .025)
    for i in range(n):
        s = margin+(i+.5)*pitch
        for f, (z, height) in enumerate(floors):
            opening(m, w, s, z, pitch*share, height, occupied(i, f, side), columns)
        if m.detail:
            for d in (-1, 1):
                w.box(s+d*(pitch*share/2+.12), low, .24, .2, high-low, PLAIN, .08)
            for z, height in floors:
                w.box(s, z-.24, pitch*share+.3, .26, .2, COPING, .1)


def fins(m, w, z, height, step=.62, base=.18, lean=.5, margin=.1):
    """The original precast crown. Each blade leans outward toward the top."""
    w.panel(w.length/2, z, w.length, height, SHADE, .04)
    if not m.detail:
        return
    n = max(1, round((w.length-2*margin)/step))
    for i in range(n):
        s = margin+(i+.5)*(w.length-2*margin)/n
        a, b = s-.14, s+.14
        p = [w.pt(a, z, base), w.pt(b, z, base), w.pt(b, z+height+.1, lean), w.pt(a, z+height+.1, lean)]
        q = [w.pt(a, z, .03), w.pt(b, z, .03), w.pt(b, z+height+.1, .03), w.pt(a, z+height+.1, .03)]
        m.quad(*p, PLAIN)
        m.quad(q[0], p[0], p[3], q[3], PLAIN)
        m.quad(p[1], q[1], q[2], p[2], PLAIN)
        m.quad(p[3], p[2], q[2], q[3], COPING)


def pyramid(m, x, y, z, size, curb, rise, paint, frame):
    m.box(x, y, z, size, size, curb, frame, bottom=False)
    r = rectangle(x, y, size-.3, size-.3)
    top = (x, y, z+curb+rise)
    for a, b in zip(r, r[1:]+r[:1]):
        m.tri((*a, z+curb+.02), (*b, z+curb+.02), top, paint)
        if m.detail:
            m.beam((*a, z+curb+.05), (x, y, z+curb+rise+.04), .06, frame, 3)
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2, z+curb+.05)
            m.beam(mid, (x, y, z+curb+rise+.04), .045, frame, 3)


def bow(cx, cy, r, a, b, n):
    return [(cx+r*cos(a+(b-a)*i/n), cy+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


# The shallow south bow and the large southeast bow are circular arcs.
SOUTH = bow(-26, 13.1, 34.4, atan2(-32.4, -11.2), atan2(-32.4, 11.2), 8)
LOBE = bow(13, 5.2, 19, atan2(-18.9, 1.7), atan2(18.95, 1.2), 18)
TERRACE = ([(-86, -15.3), (-64, -15.3), (-64, -24.3), (-43, -24.3), (-43, -17.3), (-37.2, -17.3)]
           + SOUTH + [(-14.8, -17.3), (-7, -17.3), (-7, -23.4), (14.7, -23.4)] + LOBE
           + [(14.2, 42.7), (-8.4, 42.7), (-8.4, 37.3), (-28.6, 37.3), (-28.6, 35),
              (-55.5, 35), (-55.5, 25.4), (-74.2, 25.4), (-74.2, 9), (-86, 9)])
STACKS = [(-87, 25.4), (-55.5, 25.4), (-55.5, 35), (-28.6, 35), (-28.6, 49.4), (-87, 49.4)]


def lower(m):
    k = len(TERRACE)
    at = TERRACE.index
    hidden = {at((-28.6, 37.3)), at((-28.6, 35)), at((-55.5, 35)), at((-55.5, 25.4))}
    shell(m, TERRACE, 0, h(DECK), h(RIM), LIME, MEMBRANE, hidden)
    second, first, garden = (h(33.95), 2.5), (h(29.9), 2.5), (h(25.75), 2.35)

    # Bowed reading rooms with a slim pier at every joint.
    for number, arc, floors in ((3, LOBE, [garden, first, second]), (4, SOUTH, [first, second])):
        n = len(arc)-1
        for i, (a, b) in enumerate(zip(arc, arc[1:])):
            w = m.wall(a, b)
            # The north end meets higher ground beside the service yard.
            use = floors[1:] if number == 3 and i > 10 else floors
            for f, (z, height) in enumerate(use):
                w.panel(w.length/2, z-.3, w.length-.55, height+.55, GRANITE, .025)
                opening(m, w, w.length/2, z, w.length-1.05, height, occupied(i, f, number), 2)
            w.box(w.length/2, h(37.0), w.length+.12, .5, .35, COPING, .2)
            w.box(w.length/2, h(33.0), w.length+.05, .3, .28, COPING, .1)
            if m.detail:
                w.box(0, 0, .62, .5, h(36.98), PLAIN, .06)
                # Short stone screens stand proud of the curved parapet.
                if i % 3 == 1:
                    w.box(w.length/2, h(37.35), w.length*.96, .3, .95, COPING, .5)

    # Two copper-capped pavilions face the street.
    for number, x0, x1, y, cx in ((5, -64, -43, -24.3, -53.3), (6, -7, 14.7, -23.4, 3.9)):
        w = m.wall((x0, y), (x1, y))
        c = cx-x0
        floors = [first, second] if number == 5 else [garden, first, second]
        for a, b in ((.9, c-4.3), (c+4.3, w.length-.9)):
            part = m.wall(w.xy(a), w.xy(b))
            bays(m, part, 2, floors, number, .55, .3)
        # Projecting limestone frame below the pyramid.
        w.box(c, 0, 8.2, 1.3, h(38.05), LIME, .65, COPING)
        front = m.wall(w.xy(c-4.1, 1.3), w.xy(c+4.1, 1.3))
        low = floors[0][0]
        for i, s in enumerate((1.75, 4.1, 6.45)):
            for f, (z, height) in enumerate(floors):
                opening(m, front, s, z, 1.7, height+(.35 if f == len(floors)-1 else 0),
                        occupied(i, f, number+2), 2, 3)
        if m.detail:
            for s in (.45, 2.92, 5.28, 7.75):
                front.box(s, low-.5, .55, .35, h(37.3)-low+.5, PLAIN, .12)
        front.box(4.1, h(33.0), 8.3, .4, .3, COPING, .1)
        front.box(4.1, h(37.3), 8.4, .5, .4, COPING, .12)
        for s in (.45, w.length-.45):
            w.box(s, 0, .95, .7, h(38.35), PLAIN, .22, COPING)
        w.box(w.length/2, h(33.0), w.length, .3, .28, COPING, .05)
        # Returns
        for a, b, n in (((x0, -15.3 if number == 5 else -17.3), (x0, y), 2 if number == 5 else 1),
                        ((x1, y), (x1, -17.3 if number == 5 else -13.7), 1 if number == 5 else 2)):
            bays(m, m.wall(a, b), n, floors[-2:], number+4, .5, 1)
        cy = y+4.15
        m.box(cx, cy, h(DECK), 8.0, 8.0, 1.85, LIME, bottom=False)
        for v in m.walls(rectangle(cx, cy, 8, 8)):
            v.panel(4, h(38.3), 6.6, .6, DARK, .04)
        eave = rectangle(cx, cy, 8.7, 8.7)
        m.sides(eave, h(39.08), eave, h(39.28), VERDIGRIS)
        m.cap(eave[::-1], h(39.08), SHADE)
        for a, b in zip(eave, eave[1:]+eave[:1]):
            m.tri((*a, h(39.28)), (*b, h(39.28)), (cx, cy, h(40.78)), COPPER)
        if m.detail:
            for p in eave:
                m.beam((*p, h(39.3)), (cx, cy, h(40.82)), .09, VERDIGRIS, 4)

    # Recesses either side of the shallow bow.
    for a, b in (((-43, -17.3), (-37.2, -17.3)), ((-14.8, -17.3), (-7, -17.3))):
        bays(m, m.wall(a, b), 2, [first, second], 9, .52, .7)

    # North service wing and its open mechanical yard.
    bays(m, m.wall((14.2, 42.7), (-8.4, 42.7)), 5, [second], 10, .5, 1.2)
    yard = [(14.2, 26.4), (20.4, 26.4), (20.4, 41.4), (14.2, 41.4)]
    shell(m, yard, 0, h(33.4), h(38.2), LIME, "8d8e8a", {3}, .55)
    w = m.wall((20.4, 26.4), (20.4, 41.4))
    for j in range(6 if m.detail else 0):
        w.panel(w.length/2, h(34.1+.52*j), 10.6, .22, SHADE, .05)
    for s in (.6, 14.4):
        w.box(s, 0, 1.2, .6, h(38.4), PLAIN, .2, COPING)
    for y in (31.2, 36.7):
        m.box(17.1, y, h(33.4), 3.3, 4.7, 3.5, "e4e6e2", bottom=False)
        if m.detail:
            for d in (-1.1, 1.1):
                m.column(17.1, y+d, h(36.9), .85, .18, "6f7777", 10)
    bays(m, m.wall((-8.4, 37.3), (-28.6, 37.3)), 4, [(h(34.4), 2)], 11, .4, 2)


def southwest(m):
    """The surviving 1965 wing: battered concrete piers, narrow dark slots."""
    for number, a, b, n in ((12, (-86, -15.3), (-64, -15.3), 9), (13, (-86, 9), (-86, -15.3), 10)):
        w = m.wall(a, b)
        pitch = w.length/n
        w.panel(w.length/2, h(31.2), w.length-.8, 5.0, DARK, .03)
        for i in range(n):
            s = (i+.5)*pitch
            if occupied(i, 1, number):
                w.panel(s+pitch/2, h(31.9), .56, 3.6, LIGHT, .07)
            u, v = s-pitch*.37, s+pitch*.37
            p = [w.pt(u, 0, 1.25), w.pt(v, 0, 1.25), w.pt(v, h(36.4), .4), w.pt(u, h(36.4), .4)]
            q = [w.pt(u, 0, 0), w.pt(v, 0, 0), w.pt(v, h(36.4), 0), w.pt(u, h(36.4), 0)]
            m.quad(*p, LIME)
            m.quad(q[0], p[0], p[3], q[3], PLAIN)
            m.quad(p[1], q[1], q[2], p[2], PLAIN)
            m.quad(p[3], p[2], q[2], q[3], COPING)
        w.box(w.length/2, h(36.4), w.length, .55, .75, PLAIN, .2)
        fins(m, w, h(37.15), .95, .62, .3, .6)
    # Plaza side, matching the renovated entry court.
    w = m.wall((-74.2, 9), (-86, 9))
    bays(m, w, 4, [(h(34.35), 2.1)], 14, .55, .9)
    w.box(w.length/2, h(36.6), w.length, .5, .55, PLAIN, .2)
    fins(m, w, h(37.15), .95, .62, .3, .6)
    # Planted roof in plain strips. The real planting's lettering is omitted.
    m.box(-75.2, -3.1, h(DECK), 19.4, 21.6, .13, PALE, bottom=False)
    for j in range(5):
        m.box(-81.8+3.3*j, -3.6, h(DECK)+.1, 1.75, 16.4, .16, SEDUM if j % 2 else GREEN, bottom=False)
    m.box(-75.2, 6.3, h(DECK)+.1, 16.6, .8, .16, SEDUM, bottom=False)


def upper(m):
    shell(m, STACKS, 0, h(UPPER), h(CROWN), LIME, PAVER, t=.6)
    for i, w in enumerate(m.walls(STACKS)):
        if i in (1, 2):
            fins(m, w, h(41.2), .8)
            continue
        w.box(w.length/2, h(40.15), w.length+.3, .5, .95, PLAIN, .15)
        fins(m, w, h(41.1), .95, .62, .42, .72, 0)
        if m.detail:
            n = round(w.length/4.9)
            for j in range(1, n):
                w.panel(j*w.length/n, h(33.2), .07, 6.9, SHADE, .03)
    # Two window stories overlook the court. Lower sills clear the map grade.
    w = m.wall(STACKS[0], STACKS[1])
    for i, s in enumerate((3.2, 5.0, 8.2, 11.3, 14.8, 17.9, 21.4, 24.5, 28.0)):
        if i > 1:
            w.panel(s-1.6, h(37.4), 1.15, 2.7, GRANITE, .05)
        if s < 12:
            if i > 1:
                w.panel(s-1.6, h(34.9), 1.15, 2.5, GRANITE, .05)
            opening(m, w, s, h(35.05), 1.55, 1.75, occupied(i, 0, 1), 2, 2)
        opening(m, w, s, h(37.55), 1.55, 2.4, occupied(i, 1, 1), 2, 3)
    # Service entrance at the east end.
    w = m.wall(STACKS[3], STACKS[4])
    w.panel(9.4, h(33.9), 4.4, 2.9, "6d706c", .05)
    w.box(9.4, h(36.85), 5.2, .9, .3, COPING, .35)


def terrace_garden(m):
    z = h(UPPER)
    # Central beds and the paved east court.
    beds = [(-63.6, 37.2, 6.2, 19.5), (-51.2, 42.3, 7.2, 11.6), (-43, 46.8, 7, 2.6), (-33, 47, 5.6, 1.9)]
    for x, y, w, d in beds:
        m.box(x, y, z, w, d, .5, PLAIN, bottom=False)
        m.box(x, y, z+.46, w-.7, d-.7, .1, GREEN, bottom=False)
    m.box(-36.4, 41.4, z, 8.4, 7.6, .06, brick("a9715d"), bottom=False)
    # Two clay-colored paving wedges below the steel trellis.
    for ring in ([(-81.6, 45.6), (-80.2, 32.8), (-76.8, 45.6)], [(-79.4, 32.2), (-73.6, 32.2), (-75.6, 44.6)]):
        m.prism(ring, z, z+.06, pavers("bf7c5a"))
    if m.detail:
        for i in range(13):
            x, y, w, d = beds[i % 2]
            shrub(m, x+((i*37) % 11/10-.5)*(w-2.4), y+(i/12-.5)*(d-2.8), z+.52,
                  .62+.12*(i % 3), ("5d8148", "7d8a4e", "6b7c45")[i % 3], 6)
        for i in range(3):
            m.box(-57.9, 32+i*5.2, z, 1.9, .5, .46, "9b7a5b", bottom=False)
    # White steel trellis on the west and south edges.
    top = h(44.12)
    west, south = (-86.4, -82.6), (26.1, 29.9)
    for x in west:
        m.box(x, 37.6, top-.24, .16, 23.2, .24, STEEL)
    for y in south:
        m.box(-78, y, top-.24, 17, .16, .24, STEEL)
    for y in (26.1, 31.8, 37.6, 43.3, 49.0):
        for x in west:
            m.box(x, y, z, .17, .17, top-z, STEEL, bottom=False)
    for x in (-78.0, -73.8, -69.6):
        for y in south:
            m.box(x, y, z, .17, .17, top-z, STEEL, bottom=False)
    if m.detail:
        for i in range(27):
            m.box(-84.5, 30.4+.72*i, top, 5.2, .12, .22, STEEL)
        for i in range(24):
            m.box(-86.6+.73*i, 28.0, top, .12, 5.2, .22, STEEL)
    else:
        for i in range(9):
            m.box(-84.5, 31+2.2*i, top, 5.2, .36, .12, STEEL)
        for i in range(8):
            m.box(-86.2+2.2*i, 28.0, top, .36, 5.2, .12, STEEL)


def penthouse(m):
    """Ribbed mechanical tower rising between the two terraces."""
    base = h(DECK)
    west = [(-46, 25.9), (-38.2, 25.9), (-38.2, 35.4), (-46, 35.4)]
    east = [(-38.2, 25.9), (-28.2, 25.9), (-28.2, 35.4), (-38.2, 35.4)]
    shell(m, west, base, h(42.1), h(43.8), LIME, "8d8e8a", {1})
    shell(m, east, base, h(45.42), h(45.9), LIME, "a6a7a2")
    for ring, top, skip in ((west, 43.8, {1}), (east, 45.9, {3})):
        for i, w in enumerate(m.walls(ring)):
            if i in skip:
                continue
            n = round(w.length/1.9)
            low = base if i != 2 else h(UPPER)
            for j in range(n):
                s = (j+.5)*w.length/n
                w.box(s, low, w.length/n*.66, .55, h(top)+.22-low, PLAIN, .24, COPING)
    m.box(-43.6, 30.6, h(42.1), 2.5, 5.4, 1.1, "c9cdca", bottom=False)
    m.box(-40.2, 30.6, h(42.1), 1.9, 3.4, .8, "b3b8b5", bottom=False)
    if m.detail:
        for y in (28.8, 30.6, 32.4):
            m.column(-43.6, y, h(43.2), .72, .22, "5f6867", 10)
        m.box(-35.5, 28.6, h(45.42), 1.6, 1.2, .8, "c9cdca", bottom=False)
        m.column(-31.2, 32.4, h(45.42), .35, .9, "8a908d", 8)


def lobby(m):
    """Barrel-vaulted roof light and the recessed entrance in front of it."""
    x0, x1, y0, y1 = -71.6, -57.0, 13.2, 21.8
    mid, half = (y0+y1)/2, (y1-y0)/2
    n = 12 if m.detail else 8
    def curve(y, crown=40.35, edge=38.7):
        return h(edge+(crown-edge)*(1-((y-mid)/half)**2))
    m.box((x0+x1)/2, mid, h(DECK), x1-x0, y1-y0, 38.7-DECK, PLAIN, top=False, bottom=False)
    ys = [y0+(y1-y0)*i/n for i in range(n+1)]
    for a, b in zip(ys, ys[1:]):
        m.quad((x0, a, curve(a)), (x1, a, curve(a)), (x1, b, curve(b)), (x0, b, curve(b)), VERDIGRIS)
        m.quad((x1, a, h(38.7)), (x1, b, h(38.7)), (x1, b, curve(b)), (x1, a, curve(a)), PLAIN)
        # Segmental stone arch seen above the doors.
        f, g = x0-.45, x0+.25
        lo, hi = (lambda y: curve(y, 40.0, 37.9)), (lambda y: curve(y, 40.75, 39.0))
        m.quad((f, b, lo(b)), (f, a, lo(a)), (f, a, hi(a)), (f, b, hi(b)), PLAIN)
        m.quad((f, a, hi(a)), (g, a, hi(a)), (g, b, hi(b)), (f, b, hi(b)), COPING)
        m.quad((f+.2, b, h(DECK)), (f+.2, a, h(DECK)), (f+.2, a, lo(a)), (f+.2, b, lo(b)), LIGHT if 3 <= round((a-y0)/(y1-y0)*8) < 5 else DARK)
        m.quad((g, a, h(38.7)), (g, b, h(38.7)), (g, b, hi(b)), (g, a, hi(a)), PLAIN)
    if m.detail:
        for i in range(1, 8):
            x = x0+(x1-x0)*i/8
            for a, b in zip(ys, ys[1:]):
                m.beam((x, a, curve(a)+.02), (x, b, curve(b)+.02), .05, "6f938c", 3)
    for y in (y0-.35, y1+.35):
        m.box(x0-.1, y, h(DECK), .9, .9, 39.25-DECK, PLAIN, top=COPING, bottom=False)

    # Deep portal. Doors sit on the main wall, under a blank lintel.
    front, back = -78.3, -74.2
    for y in (13.65, 20.45):
        m.box((front+back)/2, y, 0, back-front, 1.9, h(38.2), LIME, top=COPING, bottom=False)
        w = m.wall((front, y+.95), (front, y-.95))
        for j in range(4 if m.detail else 0):
            w.panel(.95, h(34.5+j*.92), 1.9, .08, SHADE, .03)
        m.box(front-.22, y, h(36.0), .3, .16, .16, "59615f")
        m.dome(front-.4, y, h(36.12), .27, .27, lit("fff0cf"), 8, 3)
        m.dome(front-.4, y, h(36.12), .27, -.27, lit("fff0cf"), 8, 3)
    m.box((front+back)/2+.1, 17.05, h(36.45), back-front-.2, 4.9, .8, PLAIN)
    lintel = m.wall((front+.1, 19.5), (front+.1, 14.6))
    fins(m, lintel, h(37.25), .95, .5, .1, .22)
    w = m.wall((-74.2, 25.4), (-74.2, 9))
    door = 25.4-17.05
    w.panel(door, h(33.6), 4.9, 2.85, warm("6e6656"), .05)
    if m.detail:
        for j in range(5):
            w.panel(door-2.45+j*4.9/4, h(33.6), .16, 2.85, "a08c6d", .1)
        w.panel(door, h(35.55), 4.9, .13, "a08c6d", .11)
    for s in (1.9, 14.6):
        w.panel(s, h(34), 3.3, 3.1, GRANITE, .025)
        opening(m, w, s, h(34.45), 1.9, 2.2, s < 5, 3, 3)
    m.light(-79.6, 17.05, h(35.6), 8, "ffc890")
    m.light(-76.3, 17.05, h(35.9), 5, "ffc890")

    # Court paving follows the map's slope.
    with m.drape():
        m.quad((-101, 9.4, .06), (-74.3, 9.4, .06), (-74.3, 25.1, .06), (-101, 25.1, .06), pavers("9fa4a5"))
        for x in (-96.5, -91.2, -85.9):
            m.quad((x-.6, 9.6, .1), (x+.6, 9.6, .1), (x+.6, 25, .1), (x-.6, 25, .1), "727a7c")
        for y in (13.4, 20.7):
            m.quad((-101, y-.55, .13), (-78.4, y-.55, .13), (-78.4, y+.55, .13), (-101, y+.55, .13), "727a7c")


def rooflights(m):
    # Raised roof behind the shallow south bow.
    m.box(-24.8, -7.25, h(DECK), 33.6, 13.9, 37.93-DECK, "999d9b", top="b1b5b3", bottom=False)
    for x in (-33.1, -26.3, -19.5):
        pyramid(m, x, -9.05, h(37.93), 3.5, .15, .95, SKY, "a8b0b0")
    for x in (-47.1, -40.4, -33.6):
        pyramid(m, x, 17.7, h(DECK), 4.7, 1.55, 1.45, SKY, FRAME)
    for x, y in ((3.3, 18.6), (3.1, 11.7), (3.3, 5), (3.5, -1.8), (3.6, -8.6), (2.7, 39)):
        pyramid(m, x, y, h(DECK), 2.7, .3, .95, SKY, "a8b0b0")
    m.box(-1.7, 26.5, h(DECK), 2.6, 3.1, 1.32, "dedfda", bottom=False)
    # Fine seam where the later addition joins the old roof.
    m.box(-7.6, 11.2, h(DECK), .32, 51, .1, "959a98", bottom=False)


def build(m):
    lower(m)
    southwest(m)
    upper(m)
    terrace_garden(m)
    penthouse(m)
    lobby(m)
    rooflights(m)
