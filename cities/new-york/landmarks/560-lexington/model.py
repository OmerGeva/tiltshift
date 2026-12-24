"""560 Lexington Avenue. East is Lexington, south is 50th Street in this frame."""
from math import pi, cos, sin
from art import along, brick, edges, glass, lit, metal, window, warm

PLACE = dict(name="560 Lexington Avenue", at=[-73.9726364, 40.7568634], angle=-29.22,
             group="building", detail=50, replace=[[0, 0, 7, 7]],
             view=[2, -2, 56, 17.95, 50, 108], anchor=[3, -2, 102])

W, E, S, N = -18.36, 27.62, -14.16, 12.4
TOWER = [(W,S), (E,S), (E,N), (-2.97,N), (-2.97,14.98), (-14.25,14.98), (-14.25,11.87), (W,11.87)]
WING = [(-27.2,-10.7), (W,-10.7), (W,11.87), (-14.25,11.87), (-14.25,14.98), (-27.2,14.98)]
SHOPS = [(W,-10.8), (-5,-10.8), (4,-3), (10,4.2), (23.6,6), (25.6,6), (25.6,12.3), (W,11.8)]
SOFFIT, DECK, WELL, TOP = 10, 89.1, 94.8, 100.8
SILL, STOREY = 12.45, 3.6

CLAY, PIER, JOINT = brick("a0705f"), brick("ad7d6b"), "825044"
FRAME, STEEL = metal("3b3a3c"), metal("8e8783")
PANES = [glass(c) for c in ("46545f", "505d66", "3f4c58", "59646a")]
ROOMS = [window(c) for c in ("b39b77", "a08e74", "8d9396")]
CREAM, ROOF = "e4ddcf", "8a8583"


def pane(side, row, col):
    """Neighbouring bays often share one office. Same result at both scales."""
    k = ((row+5)*(side+3)*131 + (col//2+7)*(row+2)*57 + side*19) % 97
    if k < 17 and (k % 5 or col % 2):
        return ROOMS[k%3], True
    return PANES[(k+col)%4], False


def post(m, wall, s, z, top, width, out, paint):
    """Three faces of an attached pier, with a cap."""
    a, b = s-width/2, s+width/2
    for (p, u), (q, v) in (((a,0),(a,out)), ((a,out),(b,out)), ((b,out),(b,0))):
        m.quad(wall.pt(p,z,u), wall.pt(q,z,v), wall.pt(q,top,v), wall.pt(p,top,u), paint)
    m.quad(wall.pt(a,top,out), wall.pt(b,top,out), wall.pt(b,top,-.35), wall.pt(a,top,-.35), paint)


def windows(m, wall, side, bays, first=0):
    """Paired windows between broad piers. Each middle pier stops over the arcade."""
    step = (wall.length-1.2)/bays       # Corner piers sit fully on the wall.
    for row in range(first, 21):
        z = SILL + row*STOREY
        if not m.detail:
            wall.panel(wall.length/2, z, wall.length-1, 1.95, PANES[(row+side)%3], .07)
        for col in range(bays):
            s = .6+(col+.5)*step
            paint, occupied = pane(side, row, col)
            if m.detail:
                wall.panel(s, z-.08, 1.94, 2.1, FRAME, .07)
                for k in (-1, 1):
                    wall.panel(s+k*.46, z, .84, 1.95, paint, .12)
            elif occupied:
                wall.panel(s, z, 1.86, 1.95, paint, .13)
    for j in range(bays+1):
        s = .6+j*step
        main = j % 2 == 0
        low = SILL + first*STOREY - (2.45 if main else 1.55)
        if first:
            low = 27.6
        post(m, wall, s, low, DECK+(1.12 if main else .96), 1.18 if main else (.8 if m.detail else 1.18),
             .32 if main else .2, PIER if main else CLAY)
        if not main and m.detail and not first:
            wall.box(s, low-.18, 1.15, .4, .2, PIER, .2)
            wall.panel(s, low+.12, .55, .42, JOINT, .26)


def blank(m, wall, low, high):
    """Party walls have a brick course joint at each floor."""
    if m.detail:
        for row in range(21):
            z = SILL-.8 + row*STOREY
            if low < z < high-.5:
                wall.panel(wall.length/2, z, wall.length, .12, JOINT, .05)


def parapet(m, ring, z, height, skip=()):
    for i, wall in enumerate(m.walls(ring)):
        if i not in skip:
            wall.box(wall.length/2, z, wall.length, .36, height, CLAY, -.18, "b98474")


def plaza(m):
    with m.drape():
        m.cap([(W,S), (E,S), (E,6), (23.6,6), (10,4.2), (4,-3), (-5,-10.8), (W,-10.8)], .06, "d6d3cb")
    m.quad((W,11.8,SOFFIT), (E,11.8,SOFFIT), (E,S,SOFFIT), (W,S,SOFFIT), "e6e2da")
    for x, back in ((-13,-10.9), (-7.5,-10.9), (-2,-8.4), (3.5,-3.6), (9,2.8), (14.5,4.6), (20,5.3), (24.6,5.8)):
        m.quad((x,back,SOFFIT-.05), (x+.24,back,SOFFIT-.05),
               (x+.24,S+1.5,SOFFIT-.05), (x,S+1.5,SOFFIT-.05), lit("fff0d6"))
    m.prism(SHOPS, -.8, SOFFIT, CREAM, cap=False)
    for i, wall in enumerate(m.walls(SHOPS)[:6]):
        s, n = wall.length/2, max(1, round(wall.length/2.4))
        wide = wall.length-.35
        wall.panel(s, 8.75, wall.length, 1.2, metal("40444a"), .06)
        if i == 2:       # Tall glazed lobby
            wall.panel(s, .1, wide, 8.3, warm("8d8370"), .08)
        else:
            wall.panel(s, .55, wide, 3.0, window("a88f6b" if i % 2 else "8f8877"), .08)
            wall.panel(s, 4.7, wide, 3.3, brick("b0684a"), .08)
        if m.detail:
            for j in range(n+1):
                wall.panel(.2+(wall.length-.4)*j/n, .1, .12, 8.3 if i == 2 else 3.5, STEEL, .15)
            if i == 2:
                wall.panel(s, 3.7, wide, .22, STEEL, .15)
            wall.panel(s, .1, wide, .4, STEEL, .16)
    # Clad interior columns and the clear, curved subway enclosure.
    for x, y in ((21,-7.4), (14.4,-7.4), (7.9,-7.4), (14.4,-1), (21,-1)):
        m.box(x, y, -.6, .95, .95, SOFFIT+.6, CREAM, top=False, bottom=False)
    if m.detail:
        from art import clear_glass
        n = 16
        arc = [(12.2+4.6*cos(a), -4.4+3.1*sin(a)) for a in (pi*(.62+1.55*i/n) for i in range(n+1))]
        for a, b in zip(arc, arc[1:]):
            m.quad((*a,.7), (*b,.7), (*b,3.5), (*a,3.5), clear_glass("b7cdd0"))
            m.quad((*a,-.3), (*b,-.3), (*b,.7), (*a,.7), STEEL)
            m.quad((*b,-.3), (*a,-.3), (*a,.7), (*b,.7), STEEL)
            m.beam((*a,3.5), (*b,3.5), .06, STEEL, 4)
    for x, y in ((20,-9), (7,-9), (-8,-12.3)):
        m.light(x, y, 4, 7, "ffdcae")


def crown(m):
    """Battered brick screen around an open equipment well."""
    foot = [(-17.3,-11.9), (24.9,-11.9), (24.9,7.4), (-17.3,7.4)]
    rim = [(-15.28,-9.69), (22.77,-9.69), (22.77,6.3), (-15.28,6.3)]
    well = [(-14.83,-9.24), (22.32,-9.24), (22.32,5.85), (-14.83,5.85)]
    m.sides(foot, DECK, rim, TOP, CLAY)
    m.cap(rim, TOP, "bd8977", [well[::-1]])
    for a, b in edges(well):
        m.quad((*b,WELL), (*a,WELL), (*a,TOP), (*b,TOP), "80645c")
    m.cap(well, WELL, "777475")
    if m.detail:
        for k in range(1, 5):
            t, u = k/5-.006, k/5+.006
            low = [along(a,b,t) for a,b in zip(foot,rim)]
            high = [along(a,b,u) for a,b in zip(foot,rim)]
            for (a,b), (c,d) in zip(m_walls(m,low), m_walls(m,high)):
                m.quad(a(DECK+(TOP-DECK)*t), b(DECK+(TOP-DECK)*t),
                       d(DECK+(TOP-DECK)*u), c(DECK+(TOP-DECK)*u), JOINT)
        # Open steel framing just under the rim.
        for y in (-7.6, 1.2):
            m.box(3.75, y, TOP-.8, 37.1, .22, .28, STEEL)
        for x in (-9, -1, 5, 17.8):
            m.box(x, -1.7, TOP-.8, .22, 15, .28, STEEL)

    # Four-cell cooling tower. Its position and plan are surveyed.
    m.box(11.1, -5.1, WELL, 11.6, 5.4, 3.7, metal("b5bab9"), bottom=False)
    for j in range(4):
        x = 11.1+(j-1.5)*2.85
        m.column(x, -5.1, WELL+3.7, 1.25, .5, metal("d0d2cf"), 12 if m.detail else 7, cap="424a50")
        if m.detail:
            for a in (0, pi/2):
                m.box(x, -5.1, WELL+4.22, 2.3, .17, .06, STEEL, a)
    # Shallow, upturned rooftop dish.
    m.column(-5.8, -.6, WELL, .3, 2.1, STEEL, 6, cap=False)
    m.column(-5.8, -.6, WELL+2.0, .5, .75, "d9c8a5", 18 if m.detail else 10, 2.2)

    m.prism([(-14.25,6.3), (-2.97,6.3), (-2.97,14.98), (-14.25,14.98)], DECK, TOP, CLAY, ROOF)
    m.box(.27, 9, DECK, 6.4, 5.2, WELL-DECK, CLAY, top=ROOF, bottom=False)
    if m.detail:
        m.box(-5, 8, TOP-.55, 1.5, 1.3, .53, STEEL, bottom=False)


def m_walls(m, ring):
    """Endpoints a few centimetres outside each wall."""
    for wall in m.walls(ring):
        yield (lambda z, w=wall: w.pt(0,z,.05)), (lambda z, w=wall: w.pt(w.length,z,.05))


def build(m):
    plaza(m)
    crown(m)
    m.prism(TOWER, SOFFIT, DECK, CLAY, cap=ROOF)
    parapet(m, TOWER, DECK, .9, skip=(3, 4, 5))
    walls = m.walls(TOWER)
    windows(m, walls[0], 0, 14)
    windows(m, walls[1], 1, 8)
    # The west elevation rises above the rear terrace.
    windows(m, m.wall((W,11.87), (W,S)), 2, 8, 5)
    for i in (2, 3, 4, 5):
        blank(m, walls[i], 28 if i > 3 else SOFFIT, DECK)

    # Brick columns: seven bays on 50th Street and four on Lexington.
    for i, n in ((0,7), (1,4)):
        for j in range(n+1):
            if i and not j:
                continue
            wall = walls[i]
            s = .6+j*(wall.length-1.2)/n
            wall.box(s, -.8, 1.2, 1.5, SOFFIT+.8, PIER, -.43, top=False)

    # Low rear wing, set back from the street, with a planted roof terrace.
    m.prism(WING, -.8, 27.6, CLAY, cap="9b9083")
    parapet(m, WING, 27.6, 1.1, skip=(1, 2, 3))
    front = m.wall(*WING[:2])
    for row in range(4):
        for col in range(2):
            s = front.length*(col*2+1)/4
            front.panel(s, SILL+row*STOREY, 2.3, 1.95, pane(3,row,col)[0], .08)
            if m.detail:
                front.panel(s, SILL+row*STOREY, .16, 1.95, FRAME, .13)
    front.panel(front.length/2, 0, 4.6, 4.2, FRAME, .08)
    m.box(-25.6, 1.8, 27.6, 1.7, 21, .8, "6d7f50", bottom=False)
    for y in (-7, -1, 5, 10.5):
        m.tree(-25.6, y, 28.3, 4.2)

    # Bare flagpoles on Lexington Avenue.
    for y in (S+(N-S)/4, S+(N-S)*3/4):
        m.beam((E+.4,y,11.8), (E+3.1,y,16.6), .09, STEEL, 5 if m.detail else 3)
        m.box(E+.5, y, 11.3, .45, .4, .8, FRAME)
