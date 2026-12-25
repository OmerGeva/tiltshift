"""Ten-storey Tribeca warehouse with a chamfered entrance bay and a roof tank."""
from math import atan2, cos, hypot, pi, sin
from art import brick, glass, metal, warm
from lofts import escape, segment

SW, SE, NE = (-9.37, -11.52), (6.23, -13.43), (9.88, 13.96)
KINK, NW, WEST = (7.02, 15.49), (-5.84, 17.08), (-7.93, .15)
TOWER = [SW, SE, NE, KINK, NW, WEST]
REAR = [SW, (-9.57, -13.15), (-5.58, -16.48), (2.28, -17.25),
        (6.62, -14.23), (6.68, -13.69), SE]

PLACE = dict(name="139 Franklin Street", at=[-74.0073137, 40.7189319], angle=0,
             group="attraction", detail=52, view=[1, 5, 20, 19.15, 56, 206],
             anchor=[0, 1, 51],
             replace=[[(-8.6, -11), (5.7, -12.8), (9.1, 13.6), (6.8, 14.9), (-5.2, 16.4)]])

ROOF = 39.6      # footprint survey, 129.91 ft
THIRD = 9.0
STOREY = (ROOF-THIRD)/8
BUFF, REAR_BRICK = brick("cbb99d"), brick("9c7e68")
PIER = brick("d3c3a8")
PAINTED, STONE, TRIM = "c8c5bc", "d2c7ad", "ddd3bd"
SASH, IRON, DOOR = "393b3c", "34383a", "465450"
MEMBRANE, COPING = "adb0ac", "a9a79f"


def floor(n):
    return THIRD+STOREY*(n-3)


def sash(w, s, z, width, h, key, arch=None, sill=STONE, out=.03, tint=None):
    """Two-over-two window. A few fixed rooms stay lit at every distance."""
    on = key % 13 == 4
    pane = warm("566068") if on else glass(("40505b", "4a5a64", "384852")[key % 3])
    if not w.model.detail:
        w.panel(s, z, width, h, pane, out+.03)
        return
    w.panel(s, z, width, h, SASH, out)
    for side in (-1, 1):
        for low, tall in ((.08, h*.5-.12), (h*.5+.04, h*.5-.12)):
            w.panel(s+side*width*.243, z+low, width*.43, tall, pane, out+.035)
    w.box(s, z-.17, width+.24, .24, .17, sill, out)
    if arch:
        segment(w, s, z+h-.02, width+.12, .2, .2, arch, out+.05)
    elif tint:
        w.panel(s, z+h, width+.2, .24, tint, out+.02)


def front(m, w, bays, first, end):
    """Bays are (centre, window width, is an end bay)."""
    L = w.length
    # The coursed stone base is two storeys high.
    w.panel(L/2, 0, L, THIRD-.3, STONE, .04)
    for j in range(9 if m.detail else 0):
        w.panel(L/2, 5.2+j*.36, L, .045, "aa9f88", .055)
    for i, (s, width, edge) in enumerate(bays):
        k = first+i
        sash(w, s, 5.55, width, 2.45, k*5+2, out=.08, sill=TRIM)
        for n in range(3, 11):
            z, h = floor(n)+.72, 2.38
            curved = n in (8, 10) or (edge and 3 < n < 9)
            sash(w, s, z, width, h, k*7+n*5+(k*n) % 4, arch=TRIM if curved else None,
                 tint=TRIM)
            if not m.detail:
                continue
            if n == 8:
                w.box(s, z+h+.02, .3, .16, .55, TRIM, .1)
            if n == 3 and edge:
                w.box(s, z+h+.16, width+.75, .5, .23, TRIM, .2)
                for side in (-1, 1):
                    w.box(s+side*(width/2+.2), z+h-.17, .2, .3, .33, TRIM, .15)
            if n == 4 and edge:
                d = .2
                y = floor(4)+.12
                m.quad(w.pt(s, y-d, .06), w.pt(s+d, y, .06), w.pt(s, y+d, .06),
                       w.pt(s-d, y, .06), TRIM)
            if n == 10:
                y = floor(10)-.02
                w.panel(s, y-.32, width, .64, TRIM, .05)
                w.panel(s, y-.2, width-.24, .4, "b5a88e", .07)
                at = [w.pt(s+.25*cos(pi*q/4), y+.25*sin(pi*q/4), .1) for q in range(8)]
                for q in range(1, 7):
                    m.tri(at[0], at[q], at[q+1], TRIM)
        # Brick corbel table beneath the parapet.
        if m.detail:
            w.panel(s, ROOF-.05, width+.18, .5, "a2927a", .02)
            for q in (-1, 0, 1):
                w.box(s+q*(width/2-.13), ROOF-.05, .27, .22, .5, BUFF, .1)
    # Projecting giant piers fill the gaps between bays.
    edges = [0]
    for s, width, _ in bays:
        edges += [s-width/2-.1, s+width/2+.1]
    edges.append(L)
    for a, b in zip(edges[::2], edges[1::2]):
        w.box((a+b)/2, THIRD+.15, b-a, .24, ROOF+.4-THIRD, PIER, .11)
    # Cornices above the second and eighth storeys.
    w.box(L/2, THIRD-.62, L+.1, .55, .3, TRIM, .27)
    w.box(L/2, THIRD-.32, L+.24, .8, .5, STONE, .36, TRIM)
    w.box(L/2, floor(9)-.02, L+.1, .5, .34, TRIM, .25)
    if m.detail:
        for a, b in zip(edges[::2], edges[1::2]):
            w.box((a+b)/2, floor(9)-.37, .3, .42, .35, TRIM, .22)
            w.box((a+b)/2, THIRD-1, .3, .4, .38, TRIM, .2)
    # The wall continues above the roof as a low parapet.
    w.box(L/2, ROOF, L, .42, 1.0, BUFF, -.21, COPING)
    w.box(L/2, ROOF+.42, L, .3, .55, PIER, .12, COPING)
    lo, hi = end
    c, span = (lo+hi)/2, hi-lo
    w.box(c, ROOF+.9, span, 1.05, 2.45, BUFF, -.3, COPING)
    for s in (lo+.36, hi-.36):
        w.box(s, ROOF+.9, .72, 1.25, 3.0, PIER, -.28, COPING)
        if m.detail:
            w.box(s, ROOF+3.9, .86, 1.4, .18, TRIM, -.28)
    if m.detail:
        w.panel(c, ROOF+1.3, span-1.6, 1.55, "b9a88c", .24)


def shopfront(m, main, entry):
    L = main.length
    # Five loading bays between cast-iron piers.
    main.panel(L/2-.1, .95, L-.7, 3.7, IRON, .06)
    for i in range(5):
        s = .5+(L-1.2)*(i+.5)/5
        w = (L-1.2)/5
        main.panel(s, 1.05, w-.4, 2.25, DOOR if i != 2 else "6c7272", .1)
        main.panel(s, 3.42, w-.4, .95, glass("50616a"), .1)
        if m.detail:
            main.box(s-w/2, 1, .24, .3, 3.6, "59605d", .18)
            main.panel(s, 3.42, .07, .95, IRON, .12)
            for q in (-1, 0, 1) if i != 2 else ():
                main.panel(s+q*.66, 1.2, .5, 1.15, "38443f", .12)
                main.panel(s+q*.66, 2.5, .5, .55, glass("475760"), .12)
            for q in range(8 if i == 2 else 0):
                main.panel(s, 1.2+q*.26, w-.42, .05, "4b5151", .12)
    main.box(L/2-.1, 4.62, L-.5, .55, .32, "7c8178", .27)
    # Raised loading platform with steps beside the entrance.
    main.box(L/2+.35, 0, L-2.3, 1.75, 1.0, "77776f", .9, "92938b")
    if m.detail:
        main.box(L/2+.35, .84, L-2.26, .1, .17, "b2a45c", 1.78)
        for j in range(4):
            main.box(1.36-j*.27, 0, .28, 1.5, .8-j*.2, "85857d", .82)
        for i in range(6):
            main.panel(2.4+i*1.75, .28, 1.25, .38, glass("3f484a"), 1.79)
    # Shallow metal awning with skylights, hung from the second storey.
    a, b = .35, L-.35
    for z, tint in ((4.52, "59635f"), (4.4, "4d5653")):
        q = [main.pt(a, z, .3), main.pt(b, z, .3),
             main.pt(b, z-.42, 2.85), main.pt(a, z-.42, 2.85)]
        # Walls run east to west, hence the reversed upper face.
        m.quad(*(q[::-1] if z > 4.5 else q), tint)
    main.box((a+b)/2, 3.92, b-a, .12, .32, "c9c8bd", 2.85)
    for i in range(6):
        s = a+.35+(b-a-.7)*i/5
        m.wire(main.pt(s, 7.95, .3), main.pt(s, 4.2, 2.78), .035, IRON)
    if m.detail:
        for i in range(5):
            s = a+(b-a)*(i+.5)/5
            def p(x, d):
                return main.pt(s+x, 4.55-.42*(d-.3)/2.55+.03, d)
            m.quad(p(-.8, 2.4), p(.8, 2.4), p(.8, .8), p(-.8, .8), glass("6f8285"))
    m.light(*main.pt(L*.3, 3.7, 1.7), 4.5, "ffc078")
    m.light(*main.pt(L*.72, 3.7, 1.7), 4.5, "ffc078")

    # Tuscan entrance in the chamfered bay. The entablature carries no lettering.
    c = entry.length/2
    entry.panel(c, .15, 1.6, 3.35, IRON, .1)
    if m.detail:
        for side in (-1, 1):
            entry.panel(c+side*.37, .25, .66, 2.25, DOOR, .13)
            entry.panel(c+side*.37, 1.2, .42, 1.05, glass("44545c"), .15)
        entry.arch(c, 2.65, 1.4, .95, glass("586a70"), .14, 6)
    for side in (-1, 1):
        x, y = entry.xy(c+side*1.13, .5)
        entry.box(c+side*1.13, 0, .76, .8, 1.05, STONE, .5)
        m.column(x, y, 1.05, .27, 2.65, TRIM, 12 if m.detail else 6, .23)
        if m.detail:
            entry.box(c+side*1.13, 3.7, .64, .64, .16, TRIM, .5)
            entry.box(c+side*1.13, 1.05, .64, .64, .14, TRIM, .5)
    entry.box(c, 3.86, 3.05, .82, .6, STONE, .48)
    entry.box(c, 4.46, 3.22, 1.1, .22, TRIM, .56)
    m.light(*entry.pt(c, 3.3, .7), 3.2, "ffc98d")


def sides(m, east, west, rear):
    E, W, R = east.length, west.length, rear.length
    # The party walls have openings where they clear the six-storey neighbours.
    for n in range(7, 11):
        for i, t in enumerate((.09, .25, .41, .54, .75, .885)):
            if n == 7 and i:
                continue
            sash(east, E*t, floor(n)+.8, .95 if i in (2, 3) else 1.25, 2.2,
                 n*7+i*3, sill=COPING)
    for i, s in enumerate((1.6, 3.3)):
        sash(east, s, 5.6, 1.15, 2.3, i+1, sill=COPING)
    for n in range(8, 11):
        for i, t in enumerate((.13, .255, .42, .55, .68, .9)):
            sash(west, W*t, floor(n)+.8, .8 if i == 4 else 1.25, 2.2,
                 n*5+i*7+1, sill=COPING)
    # Three pairs of rear windows and the central fire escape.
    for n in range(3, 11):
        for i, t in enumerate((.135, .25, .445, .56, .76, .875)):
            sash(rear, R*t, floor(n)+.75, 1.2, 2.3, n*11+i*3, sill="b5a78e",
                 tint="b5a78e")
    s = R*.503
    if m.detail:
        escape(rear, s, 3.5, [floor(n)+.55 for n in range(3, 11)], 1.05, IRON)
    else:
        for n in range(3, 11):
            rear.box(s, floor(n)+.55, 3.5, 1.05, .22, IRON, .55)
    # Exterior flue on the west party wall, starting above its neighbour.
    west.box(W*.345, 23.7, .9, .72, ROOF+1.0-23.7, PAINTED, .34, "777770")


def low_rear(m):
    m.prism(REAR, 0, 9.55, REAR_BRICK, cap="9b9b94")
    walls = m.walls(REAR)
    for k, ww in enumerate(walls[1:4]):
        n = (2, 4, 2)[k]
        for level in (4.0, 6.75):
            for i in range(n):
                sash(ww, ww.length*(i+.5)/n, level, 1.15, 2.05, k*3+i+int(level), sill=STONE)
        ww.box(ww.length/2, 9.4, ww.length, .22, .35, "82654d", .02)
    if m.detail:
        w = walls[2]
        w.panel(w.length/2, .1, 1.15, 2.25, DOOR, .05)


def roof(m, main, west, east):
    # Coping on the painted sides and rear.
    for w in (west, east, m.wall(SW, SE)):
        w.box(w.length/2, ROOF-.02, w.length, .34, .42, PAINTED, -.17, COPING)
    # West lift housing stands directly behind the raised front corner.
    x, y = main.xy(main.length-1.65, -2.75)
    m.box(x, y, ROOF, 2.6, 3.5, 2.8, "bab8af", main.angle+pi, "7f8d87")
    # East lift housing. Its lower western half has a sloping roof.
    a = east.angle-pi/2
    m.box(*east.xy(12.0, -1.45), ROOF, 2.5, 3.2, 3.5, PAINTED, a, "a7a9a4")
    m.box(*east.xy(12.0, -3.35), ROOF, 1.35, 2.6, 1.8, "aaa79f", a, "8f918e")
    # Four dark skylights and the small vents near Franklin Street.
    for i, (x, y, w, d) in enumerate(((.5, 3.7, 2.4, 1.7), (.1, -1.0, 2.4, 1.7),
                                      (6.7, 4.4, 1.3, 2.1), (-7.0, -2.9, 1.3, 4.6))):
        m.box(x, y, ROOF, w, d, .55, "817d74", a, glass("4a5555"))
        if m.detail:
            for q in (-.25, .25):
                m.box(x+q*w*cos(a), y+q*w*sin(a), ROOF+.55, .07, d, .06, "9b978b", a)
    if m.detail:
        for x, y in ((.8, 13.0), (2.0, 12.8), (3.3, 12.6)):
            m.column(x, y, ROOF, .17, .75, "8e918d", 8)
        for j in range(1, 7):
            (x1, y1), (x2, y2) = west.xy(4*j, -.4), east.xy(east.length-4*j, -.4)
            m.box((x1+x2)/2, (y1+y2)/2, ROOF+.01, hypot(x2-x1, y2-y1), .05, .025, "a9aca8",
                  atan2(y2-y1, x2-x1))
    # Timber tank on a braced steel frame at the southeast.
    x, y = 3.6, -6.7
    top = ROOF+4.9
    feet = []
    for i in range(4):
        q = a+pi/4+i*pi/2
        lo = (x+2.45*cos(q), y+2.45*sin(q), ROOF)
        hi = (x+1.65*cos(q), y+1.65*sin(q), top)
        feet.append((lo, hi))
        m.beam(lo, hi, .13, IRON, 4)
    for i in range(4):
        p, q = feet[i], feet[(i+1) % 4]
        if m.detail:
            m.wire(p[0], q[1], .04, IRON)
            m.wire(q[0], p[1], .04, IRON)
            mid = [tuple((u+v)/2 for u, v in zip(*leg)) for leg in (p, q)]
            m.beam(mid[0], mid[1], .07, IRON, 4)
    m.box(x, y, top, 3.3, 3.3, .3, "555650", a)
    n = 18 if m.detail else 10
    m.column(x, y, top+.3, 1.85, 3.5, "8a7763", n, 1.78, cap=False)
    m.column(x, y, top+3.8, 1.98, 1.5, "b39a76", n, 0, cap=False)
    if m.detail:
        for j in range(6):
            m.column(x, y, top+.55+j*.58, 1.875, .05, "555047", n, cap=False)
        m.column(x, y, top+5.2, .09, .5, IRON, 6)
        m.column(x, y, ROOF, .24, 4.9, "767770", 8)
        for side in (-.2, .2):
            m.wire((x+side, y+2.15, ROOF), (x+side, y+1.95, top+3.8), .035, IRON)
        for j in range(17):
            z = ROOF+.4+j*.5
            m.wire((x-.2, y+2.13-.02*j/2, z), (x+.2, y+2.13-.02*j/2, z), .025, IRON)


def build(m):
    walls = m.walls(TOWER)
    paints = [REAR_BRICK, PAINTED, BUFF, BUFF, PAINTED, PAINTED]
    for (a, b), paint in zip(zip(TOWER, TOWER[1:]+TOWER[:1]), paints):
        m.quad((*a, 0), (*b, 0), (*b, ROOF), (*a, ROOF), paint)
    m.cap(TOWER, ROOF, MEMBRANE)
    rear, east, entry, main = walls[:4]
    west = m.wall(NW, SW)
    L = main.length
    pitch = (L-3.0)/4
    bays = [(.3+pitch*(i+.5), 1.55, False) for i in range(4)]+[(L-1.42, 1.25, True)]
    front(m, entry, [(entry.length/2, 1.25, True)], 0, (0, entry.length))
    front(m, main, bays, 1, (L-2.8, L))
    # Close the outside corner where the chamfer meets the main front.
    m.prism([KINK, entry.xy(entry.length, .23), main.xy(0, .23)],
            THIRD+.15, ROOF+.97, PIER, COPING)
    for out, z, top, tint in ((.75, THIRD-.32, THIRD+.18, STONE),
                              (.49, floor(9)-.02, floor(9)+.32, TRIM)):
        m.prism([KINK, entry.xy(entry.length, out), main.xy(0, out)], z, top, tint,
                TRIM, bottom=True)
    shopfront(m, main, entry)
    sides(m, east, west, rear)
    low_rear(m)
    roof(m, main, west, east)
