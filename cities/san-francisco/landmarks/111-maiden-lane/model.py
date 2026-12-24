"""111 Maiden Lane, with 120 Geary Street and 125 Grant Avenue.

Metres in the street grid. +X runs east along Geary, +Y north to Maiden Lane.
Planes, bays, sills and roof levels follow the public laser survey in source.json.
"""
from art import ashlar, glass, metal, warm, window

PLACE = dict(
    name="111 Maiden Lane", at=[-122.405465, 37.7879885], angle=9.25,
    group="building", view=[2, 0, 11, 18.75, 52, 236], detail=54,
    replace=[[(-18.4, -20.2), (9.4, -20.2), (10.9, -20.0), (10.9, -3.5), (21.4, -3.6),
              (21.4, 17.5), (-16.8, 17.4), (-16.9, 2.2), (-18.4, 2.2)]])

STONE, SAND, TRIM = ashlar("d3ccbd"), ashlar("ded3bc"), "e6ddc9"
GREY, PALE = "87918a", "d9d5cb"
ROOF, WHITE_ROOF, PLANT = "b9b4a9", "d5d3cc", "a9aaa4"
IRON, BRONZE = metal("33383a"), metal("6b5a40")
PANE, SHOP = glass("4d626c"), glass("3f4d52")

W, X9, STEP, S, N = -18.45, 9.3, -.3, -19.85, 17.0   # south block and north face
NW, T0, T1, E, NOTCH = -16.9, -5.1, 2.2, 21.15, -3.75

# Openings, measured along each front.
GEARY = [(-17.65, -15.5), (-14.4, -12.25), (-11.15, -9.0), (-7.95, -5.85),
         (-3.6, -1.6), (-.4, 1.55), (2.7, 4.65), (5.8, 7.75)]
GRANT = [(-.4, 1.6), (2.5, 4.5), (5.4, 7.4), (8.35, 10.35), (11.2, 13.2)]
SHOPS = [(-3.3, -1.2), (-.45, 1.65), (2.55, 4.65), (11.2, 13.25), (14.05, 16.15)]
MAIDEN = [(14.95, 17.1), (11.95, 14.05), (8.9, 10.95), (5.75, 7.8), (2.65, 4.7), (-.5, 1.7)]
WEST = [(-7.35, -5.65), (-10.5, -8.6), (-13.3, -11.35), (-16.2, -14.15)]


def build(m):
    fine = m.detail

    def block(x0, y0, x1, y1, top, paint, roof=ROOF, base=-3):
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base, paint, top=roof, bottom=False)

    def curb(x0, y0, x1, y1, base, top, paint):
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base, paint, bottom=False)

    # --- massing: one street block front, a spine, and two low wings
    block(W, S, X9, STEP, 25.75, PALE)
    block(T0, STEP, T1, 15.9, 25.75, PALE)
    block(T0, 15.9, T1, N, 15.6, STONE)
    block(NW, STEP, T0, N, 17.75, GREY)
    block(W, STEP, NW, 2.25, 17.75, GREY)
    block(T1, STEP, E, N, 15.6, STONE, WHITE_ROOF)
    block(15.5, NOTCH, E, STEP, 15.6, STONE, WHITE_ROOF)
    block(X9, NOTCH, 15.5, STEP, 18.8, PALE)
    block(X9, S, 10.9, NOTCH, 19.7, PALE)
    block(X9, -8.2, 10.9, -4.4, 23.2, PLANT, base=19.7)

    # Parapets sit inside the wall line, so each outer plane is one surface.
    curb(E-.4, NOTCH, E, N, 15.6, 17.15, STONE)
    curb(T0, N-.4, E-.4, N, 15.6, 17.15, STONE)
    curb(NW, N-.35, T0, N, 17.75, 18.7, GREY)
    curb(NW, 2.25, NW+.35, N-.35, 17.75, 18.7, GREY)
    curb(T0, 15.55, T1, 15.9, 25.75, 26.85, PALE)
    curb(W, S+.4, W+.35, STEP, 25.75, 26.9, PALE)
    curb(X9-.3, S+.4, X9, STEP, 25.75, 26.15, PALE)
    curb(W, S, X9, S+.4, 25.75, 27, SAND)

    # Elevator and plant rooms on the spine.
    block(-3.3, -8.2, 2, 2.9, 29.95, PALE, base=25.75)
    block(-2.4, 2.9, 1, 6.7, 27.5, PLANT, base=25.75)
    block(-3.3, 8.2, 2, 13.9, 29.95, PALE, base=25.75)
    block(-5, -12.4, -2.5, -9.6, 28.6, PLANT, base=25.75)
    block(-5, -16, -2.5, -12.4, 27.75, PLANT, base=25.75)
    block(6.6, 1, 8.6, 3, 16.8, PLANT, base=15.6)
    if fine:
        for x, y, z, r, h in ((6.9, 7.5, 15.6, .5, .8), (9.9, 6.6, 15.6, .5, .8),
                              (12.1, -2, 18.8, .55, .6), (14, -2, 18.8, .4, .6),
                              (0, 11, 29.95, .55, .5), (-1.4, -2.6, 29.95, .5, .5),
                              (.8, -2.4, 29.95, .5, .5)):
            m.column(x, y, z, r, h, metal("8c908e"), 10)
        for x in (-4.3, -3.2):
            for y in (-15, -13.6):
                m.column(x, y, 27.75, .45, .3, metal("6f7472"), 10)

    # --- facades. Each front knows how to turn a measured x or y into a run.
    def front(a, b, start, sign):
        w = m.wall(a, b)
        return w, lambda p, q: ((sign*(p-start)+sign*(q-start))/2, abs(q-p))

    def opening(w, s, width, z, top, paint, frame, cols=2, rows=2):
        w.panel(s, z, width, top-z, paint, .05)
        if fine:
            for i in range(cols+1):
                x = s-width/2+.05+(width-.1)*i/cols
                w.panel(x, z, .1 if i in (0, cols) else .07, top-z, frame, .1)
            for i in range(rows+1):
                w.panel(s, z+(top-z-.09)*i/rows, width, .09, frame, .12)

    def railing(w, s, width, z, out, step=.55):
        w.box(s, z+1, width, .07, .07, IRON, out)
        if fine:
            w.box(s, z+.12, width, .05, .05, IRON, out)
            n = max(2, round(width/step))
            for i in range(n):
                a, b = s-width/2+width*i/n, s-width/2+width*(i+1)/n
                for p, q in ((a, b), (b, a)):
                    m.wire(w.pt(p, z+.14, out), w.pt(q, z+1, out), .018, IRON)

    # Geary Street: two four-bay halves over tall shopfronts.
    south, at = front((W, S), (X9, S), W, 1)
    south.panel((X9-W)/2, -.6, X9-W, 26.35, SAND, .02)
    lamps = {(0, 2), (1, 5), (1, 6), (2, 1), (3, 4)}
    levels = ((11.15, 13.8), (14.95, 17.45), (18.6, 21.1), (22.3, 24.25))
    for r, (z, top) in enumerate(levels):
        for i, span in enumerate(GEARY):
            s, width = at(*span)
            opening(south, s, width, z, top, window("6e7f86") if (r, i) in lamps else PANE,
                    "ece4d2", 2, 3 if i > 3 else 2)
            if fine:
                south.box(s, z-.3, width+.24, .22, .22, TRIM, .11)
    for x0, x1 in ((W, -17.95), (-15.3, -14.6), (-12.05, -11.35), (-8.8, -8.15), (-5.6, -3.85),
                   (-1.4, -.6), (1.75, 2.5), (4.85, 5.6), (8, X9)):
        s, width = at(x0, x1)
        south.box(s, 11.05, width, .24, 10.75, SAND, .12)
        if fine:
            south.box(s, 21.35, width+.16, .4, .4, TRIM, .2)
            south.box(s, 11.05, width+.12, .34, .45, TRIM, .17)
            south.box(s, 22.2, width, .2, 2.15, SAND, .1)
    for i, (x0, x1) in enumerate(((-18, -5.35), (-4.25, 8.35))):
        s, width = at(x0, x1)
        south.panel(s, 7.05, width, 3.35, PANE, .05)
        south.panel(s, .45, width, 5.35, SHOP, .05)
        # Lit rooms stay separate, behind the iron mullions.
        south.panel(s-width*3/8, 7.05, width/4-.2, 3.35, window("71838a"), .07)
        for k in range(4):
            if k != 2-i:
                south.panel(s+width*(k-1.5)/4, .75, width/4-.5, 3.3, warm("caa36b"), .07)
        south.box(s, 4.25, width, .16, .3, BRONZE, .08)
        for k in range(9 if fine else 0):
            thick = .2 if k % 2 == 0 else .08
            south.panel(s+(width-thick)*(k/8-.5), .45, thick, 5.35, BRONZE, .12)
            south.panel(s+(width-thick)*(k/8-.5), 7.05, thick, 3.35, IRON, .12)
        if fine:
            south.panel(s, 8.9, width, .1, IRON, .14)
    mid = (X9-W)/2
    south.box(mid, 5.95, X9-W, .4, .9, TRIM, .2)
    south.box(mid, 10.55, X9-W, .6, .5, TRIM, .3)
    south.box(at(W, -4.7)[0], 21.8, -4.7-W, .6, .35, TRIM, .3)
    south.box(at(-4.7, X9)[0], 21.8, X9+4.7, .36, .3, TRIM, .18)
    south.box(mid, 24.6, X9-W, .4, 1.2, SAND, .2)
    south.box(mid, 25.8, X9-W+.2, 1.05, .45, TRIM, .525)
    south.box(mid, 26.25, X9-W+.2, .7, .75, TRIM, .35)
    if fine:
        south.row(38, 25.35, .42, .36, TRIM, .2, .62)
        for i in range(38):
            south.box(.2+(X9-W-.4)*(i+.5)/38, 25.4, .3, .5, .4, TRIM, .62)

    # Grant Avenue: five bays in a broad stone frame.
    east, at = front((E, NOTCH), (E, N), NOTCH, 1)
    length = N-NOTCH
    for r, (z, top) in enumerate(((6.75, 9.35), (11.15, 13.7))):
        for i, span in enumerate(GRANT):
            s, width = at(*span)
            on = (r, i) in ((0, 1), (0, 2), (0, 4), (1, 3))
            opening(east, s, width, z, top, warm("a98a63") if on and not r else
                    window("61788a") if on else glass("405a70"), IRON, 4, 4)
            if fine:
                east.box(s, 10.9, width, .16, .22, TRIM, .08)
    for x0, x1 in ((-.95, -.4), (1.6, 2.5), (4.5, 5.4), (7.4, 8.35), (10.35, 11.2), (13.2, 13.75)):
        s, width = at(x0, x1)
        east.box(s, 6.6, width, .2, 7.35, STONE, .1)
        if fine:
            east.box(s, 13.55, width+.12, .3, .4, TRIM, .15)
    s, width = at(-1, 13.8)
    east.box(s, 13.95, width, .5, .3, TRIM, .25)
    east.box(length/2+.13, 6.15, length+.26, .26, .3, TRIM, .13)
    s, width = at(-1.15, 14)
    east.box(s, 6.3, width, .95, .22, TRIM, .475)
    railing(east, s, width, 6.52, .9)
    for i, span in enumerate(SHOPS):
        s, width = at(*span)
        east.panel(s, .55, width, 2.95, IRON, .05)
        east.panel(s, .7, width-.3, 2.65, warm("c08c58"), .08)
        east.box(s, 3.05, width+.1, .55, .36, "eee9dd", .275)
    s, width = at(5.95, 9.75)
    east.panel(s, 0, width+1, 4, TRIM, .06)
    east.panel(s, .1, width, 3.45, IRON, .1)
    for k in (-1, 0, 1):
        east.panel(s+k*width/3, .2, width/3-.2, 3.1, warm("9c6239"), .13)
    for k in (-1, 1):
        east.box(s+k*(width/2+.35), 0, .4, .3, 3.9, TRIM, .15)
    east.box(s, 3.9, 5.2, .5, .28, TRIM, .25)
    a, b, c = east.pt(s-2.6, 4.18, .42), east.pt(s+2.6, 4.18, .42), east.pt(s, 5.3, .42)
    d, e, f = east.pt(s-2.6, 4.18, 0), east.pt(s+2.6, 4.18, 0), east.pt(s, 5.3, 0)
    m.tri(a, b, c, STONE)
    m.quad(a, c, f, d, TRIM)
    m.quad(b, e, f, c, TRIM)
    if fine:
        m.beam(east.pt(s-2.6, 4.2, .46), east.pt(s, 5.32, .46), .1, TRIM, 4)
        m.beam(east.pt(s+2.6, 4.2, .46), east.pt(s, 5.32, .46), .1, TRIM, 4)

    # Maiden Lane: the same stone order returns, then the plain grey wing.
    north, at = front((E, N), (T0, N), E, -1)
    length = E-T0
    for r, (z, top) in enumerate(((6.75, 9.35), (11.15, 13.7))):
        for i, span in enumerate(MAIDEN):
            s, width = at(*span)
            on = (r, i) in ((0, 0), (0, 3), (1, 1), (1, 5))
            opening(north, s, width, z, top, window("61788a") if on else glass("405a70"), IRON, 4, 4)
    for x0, x1 in ((17.1, 17.65), (14.05, 14.95), (10.95, 11.95), (7.8, 8.9), (4.7, 5.75), (1.7, 2.65)):
        s, width = at(x0, x1)
        north.box(s, 6.6, width, .2, 7.35, STONE, .1)
        if fine:
            north.box(s, 13.55, width+.12, .3, .4, TRIM, .15)
    s, width = at(-.9, 17.7)
    north.box(s, 13.95, width, .5, .3, TRIM, .25)
    north.box(length/2, 6.15, length, .26, .3, TRIM, .13)
    # The west bay of this front carries two iron fire balconies.
    s, width = at(-1.6, 2.8)
    for z in (6.45, 10.75):
        north.box(s, z, width, 1.1, .12, IRON, .55)
        railing(north, s, width, z+.12, 1.06)
    for i, (x0, x1) in enumerate(((18, 20.3), (14.2, 17), (10.6, 13.4), (7, 9.8), (3.2, 6), (-.8, 2.2))):
        s, width = at(x0, x1)
        north.panel(s, 1, width, 3.3, IRON, .05)
        north.panel(s, 1.15, width-.3, 3, SHOP if i in (2, 4) else warm("b98d5b"), .08)
        if fine:
            north.panel(s, 1.15, .09, 3, IRON, .12)
            north.panel(s, 3.35, width-.3, .09, IRON, .12)
        if not i:
            north.box(s, 3.55, width+.1, .55, .36, "eee9dd", .275)
    s, width = at(-4.4, -1.9)
    north.panel(s, 1, width, 3.1, IRON, .05)
    north.panel(s, 1.1, width-.4, 2.8, warm("c79d64"), .08)
    north.box(s, 4.1, width+.1, 1.0, .16, metal("747b7b"), .5)

    # Cornice courses wrap the stone corner at one level.
    for w, run, turn in ((east, N-NOTCH, 1), (north, E-T0, 0)):
        w.box(run/2+.15*turn, 15.85, run+.3*turn, .3, .24, TRIM, .15)
        w.box(run/2+.11*turn, 16.93, run+.22*turn, .22, .22, TRIM, .11)

    west, at = front((T0, N), (NW, N), T0, -1)
    run = T0-NW
    for r, z in enumerate((7.65, 11.05, 14.55)):
        for i, span in enumerate(WEST):
            s, width = at(*span)
            on = (r, i) in ((0, 1), (0, 2), (0, 3), (1, 0), (2, 2))
            opening(west, s, width, z, z+2.2, warm("a3895e") if on and not r else
                    window("758a8d") if on else PANE, metal("4d5653"), 2, 1 if not r else 2)
    west.box(run/2, 6.45, run, .24, .3, GREY, .12)
    west.box(run/2, 17, run, .18, .16, "a2aaa3", .09)
    west.panel(run/2, 1, run-.5, 5.3, IRON, .05)
    for i in range(8):
        s = .55+(run-1.1)*(i+.5)/8
        west.panel(s, 1.45, (run-1.1)/8-.12, 2.9, warm("c29352") if i in (0, 1, 3, 4, 6) else SHOP, .08)
        west.panel(s, 4.5, (run-1.1)/8-.12, 1.6, warm("a98655") if i in (0, 1) else SHOP, .08)
    if fine:
        west.box(run*.36, 1, .22, .3, 5.3, BRONZE, .15)
