"""UT System Building · Austin, Texas. Original recipe in metres."""
from art import clear_glass, glass, metal, warm

PLACE = {'name': 'UT System Building',
 'at': [-97.74422753, 30.26978936],
 'angle': -18.1,
 'group': 'building',
 'order': 72,
 'view': [2, -2, 38, 17.95, 47, -56],
 'detail': 67,
 'replace': [[0, 0, 8, 8]],
 'anchor': [-14, 0, 80.8]}

# Heights above the middle of the sloping block, from the survey.
BASE, SOFFIT, PARK, OFFICE, ROOF, CROWN = -4.2, 3.9, 11.8, 39.6, 73.9, 78.6
RISE, DECK = 4.13, 3.475
# Corner terraces: x0, y0, x1, y1, floor, ceiling.
SW = (-41, -15, -36.2, -6, OFFICE+7*RISE, OFFICE+7*RISE+3.4)
SE = (36.3, -19.6, 42.2, -13.7, OFFICE+4*RISE, OFFICE+4*RISE+3.4)
SHELL = [(-41, -15), (-27.3, -15), (-27.3, -19.6), (42.2, -19.6), (42.2, 14.9),
         (28, 16), (13, 17.3), (-37.2, 17.3), (-37.2, 14.9), (-41, 14.9)]
CUT_SW = [(-36.2, -15)]+SHELL[1:]+[(-41, -6), (-36.2, -6)]
CUT_SE = SHELL[:3]+[(36.3, -19.6), (36.3, -13.7), (42.2, -13.7)]+SHELL[4:]

FRIT = "d3dcde"
PANE = glass("3f6b78")
OFFICE_LIT = [warm("4d7680"), warm("567d82"), warm("466f7c")]
FRAME = metal("8fa0a6")
SCREEN = metal("5a5d64")
SHADE = "24282d"
CONCRETE = "c3bfb5"
WHITE = "e6e8e4"


def occupied(floor, bay, side):
    """A fixed scatter of rooms, with short runs of neighbours."""
    n = (floor*37+(bay//2)*53+side*29+floor*(bay//2)*11) % 17
    return n < 5 and (bay+floor*3+side) % 5 != 0


def bands(wall, a, b, z, detail):
    """Fritted glass at one floor line: a broad stripe between two fine ones."""
    s, w = (a+b)/2, b-a
    wall.panel(s, z-.36, w, .78, FRIT, .09)
    if detail:
        wall.panel(s, z-.76, w, .2, FRIT, .09)
        wall.panel(s, z+.74, w, .2, FRIT, .09)


def rooms(wall, side, floor, z, rise, a=0, b=None):
    """Lit rooms are individual bays, identical at both levels of detail."""
    b = wall.length if b is None else b
    n = max(1, round(wall.length/3.05))
    step = wall.length/n
    for j in range(n):
        s = (j+.5)*step
        if a <= s <= b and occupied(floor, j, side):
            wall.panel(s, z+1.0, step-.16, rise-1.86, OFFICE_LIT[(j+floor) % 3], .045)


def mullions(wall, z, top):
    n = max(1, round(wall.length/3.05))
    for j in range(n+1):
        s = min(wall.length-.05, max(.05, j*wall.length/n))
        wall.panel(s, z, .085, top-z, FRAME, .12)


def garage(m, wall, a, b, side):
    """Eight open decks behind perforated screens, inset from the glass corners."""
    s, w = (a+b)/2, b-a
    n = max(1, round(w/9.1))
    for k in range(8):
        z = PARK+k*DECK
        wall.panel(s, z+.42, w, 1.38, SCREEN, .075)
        wall.panel(s, z+1.8, w, DECK-2.16, SHADE, .06)
        for j in range(n):
            if m.detail:
                wall.panel(a+w*(j+.36)/n, z+1.8, .72, DECK-2.16, CONCRETE, .075)
            if (3*k+5*j+side) % 7 < 2:
                wall.panel(a+w*(j+.7)/n, z+2.55, 1.3, .13, warm("8c8069"), .08)


def terrace(m, notch, corner):
    """Pale soffit, paved floor and a clear guard on the two open edges."""
    x0, y0, x1, y1, z, top = notch
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), "aaa79e")
    m.quad((x0, y1, top), (x1, y1, top), (x1, y0, top), (x0, y0, top), "bdb6a6")
    if not m.detail:
        return
    side = [(x0, y1), (x0, y0)] if corner == "sw" else [(x1, y0), (x1, y1)]
    for a, b in ([(x0, y0), (x1, y0)], side):
        w = m.wall(a, b)
        w.panel(w.length/2, z+.42, w.length, .64, clear_glass("9fc7cf"), .02)
        w.box(w.length/2, z+1.06, w.length, .09, .07, FRAME, -.03)
    m.light((x0+x1)/2, (y0+y1)/2, z+2.9, 4, "ffcf94")


def offices(m, floor, z, plan, skip=()):
    for i, w in enumerate(m.walls(plan)):
        if i in skip:
            if w.length > 4:
                w.panel(w.length*.5, z+.2, w.length*.72, 2.7, warm("7f8f85"), .03)
            continue
        side = round(w.angle*2)+3
        rooms(w, side, floor, z, RISE)


def shell(m, plan, z, top, skip=()):
    m.prism(plan, z, top, PANE, cap=False)
    if m.detail:
        for i, w in enumerate(m.walls(plan)):
            if i not in skip:
                mullions(w, z, top)


def rooftop(m):
    m.cap(SHELL, ROOF, WHITE)
    # Low parapet of the long eastern block.
    for i, w in enumerate(m.walls(SHELL)):
        if i in (2, 3, 4, 5, 6):
            w.box(w.length/2, ROOF, w.length, .38, .62, WHITE, -.19)
    # The higher west wing hides an open equipment well.
    x0, y0, x1, y1 = -41, -15, -25.4, 14.9
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(-37.1, -13.5), (-26, -13.5), (-26, 13.6), (-37.1, 13.6)]
    m.sides(outer, ROOF, outer, CROWN, PANE)
    m.sides(inner[::-1], ROOF, inner[::-1], CROWN-1.0, "c5cac9")
    m.cap(outer, CROWN-1.0, WHITE, [inner[::-1]])
    for i, w in enumerate(m.walls(outer)):
        w.box(w.length/2, CROWN-1.0, w.length, .24, 1.06, WHITE, -.12)
        if i == 1:
            w.panel(w.length/2, ROOF, w.length, CROWN-ROOF, "cdd3d2", .04)
            continue
        w.panel(w.length/2, ROOF+2.65, w.length, .72, FRIT, .09)
        w.panel(w.length/2, CROWN-.2, w.length, .26, FRIT, .09)
        if m.detail:
            w.panel(w.length/2, ROOF+.42, w.length, .22, FRIT, .09)
            mullions(w, ROOF, CROWN)
    for x, width in ((-34.9, 3.5), (-30.1, 3.2)):
        for y in (-7.4, 7.1):
            m.box(x, y, ROOF+.35, width, 10.4, 2.75, "b9b4a8", top="a7a398", bottom=False)
            if m.detail:
                for j in range(5):
                    for dx in (-.24, .24):
                        m.column(x+dx*width, y+(j-2)*2.02, ROOF+3.1, .66, .14, "5c5e5d", 8)
    # Continuous lift and plant penthouse.
    m.box(-2.6, -1, ROOF, 45.4, 12.4, 6.2, metal("c9d0d1"), top=WHITE, bottom=False)
    if m.detail:
        for x, y, w, d in ((-2.6, -7.08, 45.4, .24), (-2.6, 5.08, 45.4, .24),
                           (-25.18, -1, .24, 11.92), (19.98, -1, .24, 11.92)):
            m.box(x, y, ROOF+6.2, w, d, .3, WHITE, bottom=False)
        north = m.wall((20.1, 5.2), (-25.3, 5.2))
        for s in (20.3, 24.1):
            north.panel(s, ROOF+2.4, 2.1, 2.1, "6d7679", .06)
        m.box(17, -3, ROOF+6.2, 2.4, 3.4, .85, "b5b9b7", bottom=False)
        m.box(-21.8, 1.2, ROOF+6.2, 3, 2.3, .85, "b5b9b7", bottom=False)


def street(m):
    """Set the south arcade back under the podium, with glass at the corners."""
    plan = [(-41, -15), (-27.3, -15), (-27.3, -14.6), (37.6, -14.6), (37.6, -13.2),
            (42.2, -13.2)]+SHELL[4:]
    m.prism(plan, BASE, SOFFIT, "6f7475", cap=False)
    m.quad((-27.3, -14.6, SOFFIT), (42.2, -14.6, SOFFIT), (42.2, -19.6, SOFFIT),
           (-27.3, -19.6, SOFFIT), "c8c4b9")
    m.quad((37.6, -13.2, SOFFIT), (42.2, -13.2, SOFFIT), (42.2, -14.6, SOFFIT),
           (37.6, -14.6, SOFFIT), "c8c4b9")
    walls = m.walls(plan)
    # South-west lobby, shops along Seventh, and the Colorado front.
    for i, a, b, z in ((0, .2, 13.5, .1), (2, 26, 38, -.7), (2, 41, 64.4, -1.4), (5, .6, 22, -1.2),
                       (11, 18.6, 29.6, .5)):
        w = walls[i]
        n = round((b-a)/3.05)
        step = (b-a)/n
        w.panel((a+b)/2, z, b-a, SOFFIT-.45-z, glass("355a63"), .05)
        for j in range(n):
            s = a+(j+.5)*step
            if j % 3 == 1:
                w.panel(s, z+.1, step-.18, SOFFIT-.75-z, warm("5f7d7c"), .075)
            if m.detail:
                w.panel(a+j*step, z, .11, SOFFIT-.45-z, FRAME, .11)
                w.panel(s, z+2.35, step, .1, FRAME, .1)
    # Garage entrance on Lavaca and the loading court beneath the podium.
    walls[11].panel(9.6, .6, 7.2, 2.95, SHADE, .06)
    walls[11].panel(9.6, 3.12, 5.6, .14, warm("a58a5e"), .09)
    walls[2].panel(12.2, -.5, 16.5, 3.8, SHADE, .06)
    # The survey ground falls about two metres from west to east.
    for x in (-25.8, -16.7, -7.6, 1.5, 10.6, 19.7, 28.8, 36.4):
        m.column(x, -18.7, BASE, .46, SOFFIT-BASE, CONCRETE, 10 if m.detail else 5, cap=False)
    m.box(41.3, -14.4, BASE, 1.6, 2.2, SOFFIT-BASE, CONCRETE, top=False, bottom=False)
    if m.detail:
        for x in (-20, -6, 8, 22, 36):
            m.light(x, -17.2, SOFFIT-.2, 5.2, "ffcf94")
        m.light(-34, -16.4, 3.2, 5, "ffcf94")


def podium(m):
    """The projecting meeting-room box floats over the Seventh Street sidewalk."""
    x0, x1, y0, y1 = -27.3, 7, -20.15, -19.5
    z = SOFFIT-.35
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, z, PARK+.1, "b1b6b6", "c9ccc9", bottom=True)
    front = m.walls(ring)[0]
    n = 11
    step = (front.length-.5)/n
    front.panel(front.length/2, SOFFIT+.35, front.length-.5, 5.7, glass("55808a"), .05)
    for j in range(n):
        s = .25+(j+.5)*step
        if j in (2, 3, 7):
            front.panel(s, SOFFIT+.5, step-.14, 5.4, warm("8c9b82"), .075)
        if m.detail:
            front.panel(.25+j*step, SOFFIT+.35, .09, 5.7, FRAME, .12)
    for end in (m.walls(ring)[1], m.walls(ring)[3]):
        end.panel(end.length/2, SOFFIT+.35, end.length-.08, 5.7, glass("55808a"), .03)
    for j in range(4 if m.detail else 2):
        q = 4 if m.detail else 2
        front.panel(front.length/2, SOFFIT+.35+5.7*(j+1)/(q+1), front.length-.5, .16, FRIT, .11)


def build(m):
    street(m)
    podium(m)
    # Closed ranges, separated by the two recessed terrace floors.
    shell(m, SHELL, SOFFIT, SE[4])
    shell(m, CUT_SE, SE[4], SE[5], (3, 4))
    shell(m, SHELL, SE[5], SW[4])
    shell(m, CUT_SW, SW[4], SW[5], (len(CUT_SW)-1, len(CUT_SW)-2))
    shell(m, SHELL, SW[5], ROOF)
    terrace(m, SW, "sw")
    terrace(m, SE, "se")
    walls = m.walls(SHELL)
    # Two floors above the street, then eight parking decks and eight offices.
    for i, w in enumerate(walls):
        for z in (SOFFIT+.4, SOFFIT+3.95):
            bands(w, 0, w.length, z, m.detail)
        for k in range(8):
            bands(w, 0, w.length, PARK+k*DECK, False)
        side = round(w.angle*2)+3
        for k in range(2):
            if i != 2:
                rooms(w, side, k, SOFFIT+.05+k*3.95, 3.95)
            else:
                rooms(w, side, k, SOFFIT+.05+k*3.95, 3.95, 36)
        for k in range(8):
            z = OFFICE+k*RISE
            bands(w, 0, w.length, z, m.detail)
        w.panel(w.length/2, ROOF-1.15, w.length, .72, FRIT, .09)
        if i in (2, 3, 4, 5, 6):
            w.panel(w.length/2, ROOF+.36, w.length, .26, FRIT, .09)
    garage(m, walls[2], 34.4, 65, 0)
    garage(m, walls[3], 6.1, 31.6, 2)
    garage(m, walls[4], 3, walls[4].length, 5)
    garage(m, walls[5], 0, walls[5].length, 1)
    garage(m, walls[6], 0, 43.4, 3)
    garage(m, walls[9], 2.8, 20.8, 4)
    for k in range(8):
        plan, skip = SHELL, ()
        if k == 4:
            plan, skip = CUT_SE, (3, 4)
        elif k == 7:
            plan, skip = CUT_SW, (len(CUT_SW)-1, len(CUT_SW)-2)
        offices(m, k, OFFICE+k*RISE, plan, skip)
    rooftop(m)
