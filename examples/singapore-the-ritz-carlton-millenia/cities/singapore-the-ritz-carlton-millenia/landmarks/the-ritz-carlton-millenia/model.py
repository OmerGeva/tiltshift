"""Pale hotel slab on tall piers, with paired octagonal bath windows."""
from math import cos, pi, sin
from art import ashlar, glass, metal, rectangle, silvered, window

PLACE = dict(name="The Ritz-Carlton, Millenia Singapore", at=[103.8600635, 1.2905934],
             angle=-29.7, group="attraction", view=[0, 0, 58, 17.95, 60, 5], detail=60,
             # The bay half marks the tower and spares the shared podium behind it.
             replace=[[-53.6, -12.1, 53.6, 0]],
             lot=dict(ground=[-54.6, -13.1, 54.6, 13.1], surface="plaza"))

STONE = ashlar("ebe3d3")
SOFFIT = "b9b1a3"
SILL = "f4eddf"
ROOF = "aaa79f"
PANE = glass("2f3a42")
FRAME = metal("d5d8d4")
PLANT = metal("6d7274")

# The bay side faces -Y. Plan stations along the 107 m slab.
W, E, S, N = -53.5, 53.5, -12, 12
P1, P2, P3, P4, P5, P6 = -42, -17, -6, 9, 20, 43
RECESS, BACK = -6.5, 10.4
LINTEL, FIRST, FLOOR, ROWS, TOP = 22, 28, 3.2, 29, 129
HEAD = FIRST+(ROWS-1)*FLOOR-.55


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def under(m, box, z):
    m.cap(box[::-1], z, SOFFIT)


def body(m):
    for box in (rect(W, S, P1, N), rect(P2, S, P3, BACK), rect(P4, S, P5, BACK), rect(P6, S, E, N)):
        m.prism(box, 0, LINTEL, STONE, cap=False)
    back = [(E, N), (P6, N), (P6, BACK), (P1, BACK), (P1, N), (W, N)]
    m.prism([(W, S), (P1, S), (P1, RECESS), (P2, RECESS), (P2, S), (P5, S),
             (P5, RECESS), (P6, RECESS), (P6, S), (E, S)]+back, LINTEL, HEAD, STONE, cap=False)
    crown = [(W, S), (E, S)]+back
    m.prism(crown, HEAD, TOP, STONE, cap=False)
    for a, b, south in ((P1, P2, RECESS), (P3, P4, S), (P5, P6, RECESS)):
        under(m, rect(a, south, b, BACK), LINTEL)
    for a, b in ((P1, P2), (P5, P6)):
        under(m, rect(a, S, b, RECESS), HEAD)
    # A broad parapet surrounds the lower roof deck.
    inner = [(W+.7, S+.7), (E-.7, S+.7), (E-.7, N-.7), (P6+.7, N-.7), (P6+.7, BACK-.7),
             (P1-.7, BACK-.7), (P1-.7, N-.7), (W+.7, N-.7)]
    m.cap(crown, TOP, SILL, [inner])
    m.sides(inner[::-1], TOP-1.7, inner[::-1], TOP, STONE)
    m.cap(inner, TOP-1.7, ROOF)


def occupied(face, col, row):
    return (face*37+col*29+row*53+col*row*7+row*row*3) % 41 < 7


def opening(m, wall, s, z, kind, lit):
    """Wide bedroom window, narrow slot or an octagonal bathroom bay."""
    tint = window("8f7a5b") if lit else PANE
    w, h = dict(rect=(3.9, 1.65), slot=(1.1, 1.65), oct=(1.9, 1.9))[kind]
    if not m.detail:
        if kind == "oct":
            w = h = 1.7
        wall.panel(s, z, w, h, tint, .12)
        return
    if kind == "oct":
        c = .56
        p = [(-w/2+c, 0), (w/2-c, 0), (w/2, c), (w/2, h-c), (w/2-c, h),
             (-w/2+c, h), (-w/2, h-c), (-w/2, c)]
        q = [wall.pt(s+x, z+y, .1) for x, y in p]
        for i in range(1, 7):
            m.tri(q[0], q[i], q[i+1], tint)
    else:
        wall.panel(s, z, w, h, tint, .1)
    # Sloping hoods give the elevation its fine horizontal shadow.
    if kind != "slot":
        m.quad(wall.pt(s-w/2, z+h-.18, .62), wall.pt(s+w/2, z+h-.18, .62),
               wall.pt(s+w/2, z+h+.18, .04), wall.pt(s-w/2, z+h+.18, .04), SILL)


def facade(m):
    def column(face, wall, i, s, kind, rows):
        for r in rows:
            opening(m, wall, s, FIRST+r*FLOOR, kind, occupied(face, i, r))

    every, lower = range(ROWS), range(ROWS-1)
    south = m.wall((W, S), (E, S))
    deep = m.wall((W, RECESS), (E, RECESS))
    k = 0
    for x, kind in ((-51.2, "oct"), (-46.1, "rect"), (46.9, "rect"), (51.4, "oct"),
                    (-15, "slot"), (-10.7, "oct"), (-6.6, "rect"), (-.1, "oct"), (3.1, "oct"),
                    (9.6, "rect"), (13.7, "oct"), (18, "slot")):
        column(0, south, k, x-W, kind, every)
        k += 1
    for x, kind in ((-40.7, "slot"), (-37.6, "oct"), (-34.7, "oct"), (-30.2, "rect"),
                    (-24.4, "rect"), (-19.5, "oct"), (22.5, "oct"), (26.9, "rect"),
                    (32.3, "rect"), (36.5, "oct"), (39.2, "oct"), (41.6, "slot")):
        column(0, deep, k, x-W, kind, lower)
        # The top row sits flush, above the deep reveal.
        column(0, south, k, x-W, kind, range(ROWS-1, ROWS))
        k += 1
    north = m.wall((E, N), (W, N))
    inset = m.wall((E, BACK), (W, BACK))
    for k, (x, kind) in enumerate(((51.4, "oct"), (46.6, "rect"), (-46, "rect"), (-51.3, "oct"))):
        column(1, north, k, E-x, kind, every)
    unit = (P6-P1)/5
    for i in range(5):
        for j, (t, kind) in enumerate(((.145, "rect"), (.415, "oct"), (.585, "oct"), (.855, "rect"))):
            column(2, inset, i*4+j, E-(P6-(i+t)*unit), kind, every)
    for face, wall in ((3, m.wall((E, S), (E, N))), (4, m.wall((W, N), (W, S)))):
        for i, s in enumerate((9.6, 14.4)):
            column(face, wall, i, s, "oct", every)


def lobby(m):
    """Glazed barrel vaults tucked between the piers."""
    n = 10 if m.detail else 5
    hall = 12.2
    for a, b, south in ((P1, P2, -4.8), (P3, P4, -9), (P5, P6, -4.8)):
        x, r, north = (a+b)/2, 6.6, 9.8
        # Side walls join the vaults to each pier.
        m.box(x, (south+north)/2, 0, b-a, north-south, hall, silvered("6f8f98"),
              top="c4c0b4", bottom=False)
        arc = [(x+r*cos(pi*i/n), hall+r*.88*sin(pi*i/n)) for i in range(n+1)]
        for (x1, z1), (x2, z2) in zip(arc, arc[1:]):
            m.quad((x1, south, z1), (x1, north, z1), (x2, north, z2), (x2, south, z2), glass("80a5ab"))
            m.tri((x, south, hall), (x1, south, z1), (x2, south, z2), window("a08863"))
            m.tri((x, north, hall), (x2, north, z2), (x1, north, z1), PANE)
        if m.detail:
            for y in (south-.05, (south+north)/2, north+.05):
                for (x1, z1), (x2, z2) in zip(arc, arc[1:]):
                    m.beam((x1, y, z1), (x2, y, z2), .12, FRAME, 4)
            for side, y in ((m.wall((a, south), (b, south)), south), (m.wall((b, north), (a, north)), north)):
                bays = round((b-a)/3)
                for i in range(1, bays):
                    side.panel((b-a)*i/bays, 0, .16, hall-.2, FRAME, .06)
                for z in (5.8, hall-.5):
                    side.panel((b-a)/2, z, b-a, .5, SILL, .09)
        m.light(x, south-1, 5, 11, "ffd49a")


def rooftop(m):
    # Low plant and two cradle arms are the only items above the stone edge.
    m.box(12, 1, TOP-1.7, 10, 7, 2.6, PLANT, bottom=False)
    m.box(-14, 1.5, TOP-1.7, 15, 6, 1.5, PLANT, bottom=False)
    for x, lean in ((-48, -2), (48, 2)):
        m.box(x, 0, TOP-1.7, 3, 3, 1.4, PLANT, bottom=False)
        for y in (-.9, .9):
            m.beam((x, y, TOP-.4), (x+lean, y, TOP+2.4), .13, FRAME, 4)


def build(m):
    body(m)
    facade(m)
    lobby(m)
    rooftop(m)
