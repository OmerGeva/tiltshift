"""Four-storey tan brick loft: ribbon windows over two wide garage doors.

Local -Y faces Schermerhorn Street. Plan from the city footprint, roof,
parapets and rear light court from public laser returns.
"""
from art import brick, glass, metal, warm

PLACE = dict(name="155 Schermerhorn Street", at=[-73.9874611, 40.6898253], angle=-27.354,
             group="building", order=145, detail=58, view=[-1, -10, 9, 20.55, 61, 62],
             anchor=[0, 0, 19.5], replace=[[0, 0, 6, 6]])

W, E, S, N = -7.64, 6.67, -17.1, 15.7   # main block
COURT, STEP = 9.71, 5.99                # east edge and south end of the court
ROOF, FRONT, BACK = 17.47, 18.4, 18.2
TAN, PLAIN, TRIM = brick("cdb38a"), "bfa984", "a08a68"
COPING, STEEL = "5f5a54", metal("3b4041")
ROOFING = "77777a"

GARAGE = [(.55, 6.75), (7.4, 13.25)]
BAYS = [(.85, 6.75), (7.55, 13.6)]
FLOORS = [(6.5, 8.95), (10.5, 12.65), (14.3, 16.3)]
OCCUPIED = {(0, 0, 2), (0, 1, 1), (1, 0, 1), (2, 1, 0)}   # floor, bay, unit


def opening(m, w, a, b, z, top, depth):
    """Four brick reveals turned into the wall."""
    p = w.pt
    m.quad(p(a, z), p(a, z, -depth), p(a, top, -depth), p(a, top), PLAIN)
    m.quad(p(b, z, -depth), p(b, z), p(b, top), p(b, top, -depth), PLAIN)
    m.quad(p(a, z), p(b, z), p(b, z, -depth), p(a, z, -depth), TRIM)
    m.quad(p(a, top, -depth), p(b, top, -depth), p(b, top), p(a, top), TRIM)


def storey(m, w, z, sill, head, top, spans, depth):
    """One brick band with its openings left out, so nothing overlaps."""
    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, sill), w.pt(0, sill), TAN)
    m.quad(w.pt(0, head), w.pt(w.length, head), w.pt(w.length, top), w.pt(0, top), TAN)
    stops = [0, *(s for span in spans for s in span), w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        m.quad(w.pt(a, sill), w.pt(b, sill), w.pt(b, head), w.pt(a, head), TAN)
    for a, b in spans:
        opening(m, w, a, b, sill, head, depth)


def windows(m, w, floor, bay):
    a, b = BAYS[bay]
    z, top = FLOORS[floor]
    unit, back = (b-a)/3, -.28
    split = z+(top-z)*.56 if floor == 0 else top
    for k in range(3):
        s = a+unit*(k+.5)
        lit = (floor, bay, k) in OCCUPIED
        w.panel(s, z, unit, split-z, warm("4a5254") if lit else
                glass("3f4c50" if (floor+bay+k) % 2 else "485659"), back)
        if floor == 0:      # solid panels fill the upper sash
            w.panel(s, split, unit, top-split, "8c8570", back)
    if not m.detail:
        return
    for k in (1, 2):
        w.panel(a+unit*k, z, .17 if floor == 0 else .11, top-z,
                TRIM if floor == 0 else STEEL, back+.06)
    if floor == 0:
        w.panel((a+b)/2, split-.05, b-a, .1, STEEL, back+.04)
        for k in range(3):
            w.panel(a+unit*(k+.5), z, .07, split-z, STEEL, back+.04)
    else:
        for j in (1, 2, 3):
            w.panel((a+b)/2, z+(top-z)*j/4-.03, b-a, .06, STEEL, back+.04)
        for k in range(3):
            for t in (1/3, 2/3):
                w.panel(a+unit*(k+t), z, .045, top-z, STEEL, back+.03)
        # a few replacement panes, paler than the old wired glass
        for k, j in (((0, 3), (4, 1)) if (floor+bay) % 2 else ((2, 0), (7, 2))):
            h = (top-z)/4
            w.panel(a+unit*(k+.5)/3, z+h*j+.05, unit/3-.09, h-.1, "a9aaa0", back+.05)


def garage(m, w, a, b, door):
    z, top, back = .05, 4.45, -.75
    c = (a+b)/2
    w.panel(c, z, b-a, top-z, metal("8f836b"), back)
    if m.detail:
        for j in range(1, 11):
            w.panel(c, z+j*.4, b-a, .05, "6f6655", back+.03)
        w.panel(c, 2.0, 1.35, .62, "343638", back+.07)   # blank notice board
        w.panel(c, 2.09, 1.15, .44, "b9b8b0", back+.1)
    if door:
        w.panel(a+.62, z, 1.05, 2.4, metal("7f8a8c"), back+.12)


def parapet(m, x, y, w, d, top):
    m.box(x, y, ROOF, w, d, top-.1-ROOF, PLAIN, bottom=False, top=False)
    m.box(x, y, top-.1, w+.08, d+.08, .1, COPING)


def build(m):
    front = m.wall((W, S), (E, S))
    storey(m, front, -1.2, .05, 4.45, 5.4, GARAGE, .75)
    for (sill, head), base, top in zip(FLOORS, (5.4, 9.6, 13.4), (9.6, 13.4, FRONT-.1)):
        storey(m, front, base, sill, head, top, BAYS, .28)
    for floor in range(3):
        for bay in range(2):
            windows(m, front, floor, bay)
        front.box(front.length/2, FLOORS[floor][0]-.14, front.length-.5, .16, .13, TRIM, .06)
    for i, (a, b) in enumerate(GARAGE):
        garage(m, front, a, b, i == 0)
        if m.detail:
            front.box((a+b)/2, 4.62, .4, .2, .22, "d9d5c8", .1)
        m.light(*front.pt((a+b)/2, 4.4, .5), 4.5, "ffc887")
    if m.detail:            # conduit by the centre pier
        s = 7.07
        m.beam(front.pt(s, .1, .08), front.pt(s, 5.15, .08), .05, "6f675a", 4)
        m.beam(front.pt(s-2.9, 5.15, .08), front.pt(s, 5.15, .08), .04, "6f675a", 4)

    # Party walls, roof and the low infill at the bottom of the rear court.
    m.quad((W, N, -1.2), (W, S, -1.2), (W, S, ROOF), (W, N, ROOF), PLAIN)
    m.quad((E, S, -1.2), (E, STEP, -1.2), (E, STEP, ROOF), (E, S, ROOF), PLAIN)
    m.quad((COURT, N, -1.2), (W, N, -1.2), (W, N, ROOF), (COURT, N, ROOF), PLAIN)
    m.quad((E, STEP, 5.2), (E, N-.4, 5.2), (E, N-.4, ROOF), (E, STEP, ROOF), PLAIN)
    m.quad((E, N-.4, 5.2), (COURT, N-.4, 5.2), (COURT, N-.4, ROOF), (E, N-.4, ROOF), PLAIN)
    m.prism([(E, STEP), (COURT, STEP), (COURT, N-.4), (E, N-.4)], -1.2, 5.2, PLAIN, ROOFING)
    m.quad((COURT, N-.4, -1.2), (COURT, N, -1.2), (COURT, N, ROOF), (COURT, N-.4, ROOF), PLAIN)
    m.cap([(W, S), (E, S), (E, N-.4), (W, N-.4)], ROOF, ROOFING)

    # Front parapet: its street face already belongs to the brick above.
    m.quad((E, S+.35, ROOF), (W, S+.35, ROOF), (W, S+.35, FRONT-.1), (E, S+.35, FRONT-.1), PLAIN)
    for x, a, b in ((W, S+.35, S), (E, S, S+.35)):
        m.quad((x, a, ROOF), (x, b, ROOF), (x, b, FRONT-.1), (x, a, FRONT-.1), PLAIN)
    m.box((W+E)/2, S+.175, FRONT-.1, E-W+.08, .5, .1, COPING)
    parapet(m, W+.16, (S+.35+N-.4)/2, .32, N-S-.75, BACK)
    parapet(m, (W+COURT)/2, N-.2, COURT-W, .4, BACK)
    parapet(m, E-.16, (STEP+N-.4)/2, .32, N-.4-STEP, FRONT)

    # Flue on its pad in the back corner, a vent and the small aerial.
    m.box(4.0, 14.6, ROOF, 1.3, 1.1, 1.2, "a9a398", bottom=False)
    m.column(4.0, 14.6, ROOF+1.2, .2, 2.9, metal("77736c"), 8 if m.detail else 5)
    m.beam((-6.5, -5, ROOF), (-6.5, -5, 19.6), .06, metal("a5a8a8"), 4)
    m.beam((-7.2, -5, 19.35), (-5.8, -5, 19.35), .045, metal("a5a8a8"), 4)
    m.box(1.3, -9.3, ROOF, .7, .5, .4, "8f8e8a", bottom=False)
