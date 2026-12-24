"""580 Howard Street, the 1906 Kinney Building with its 1998 roof addition.

Metres. +X runs northeast along Howard Street, +Y runs back into the lot.
Heights and plan breaks come from USGS returns. See source.json.
"""
from art import brick, glass, metal, window

PLACE = dict(name="580 Howard Street", at=[-122.3980287, 37.7872851], angle=45,
             group="building", view=[.6, -2, 9, 19.45, 54, -66], detail=52,
             replace=[[.6, 0, 20, 23]])

W, E, S, N = -10.65, 12.15, -13., 12.95     # outer walls
DECK, PARAPET, CROWN = 17.4, 19.55, 18.8    # terrace, front parapet, cornice

BUFF, SIDE = brick("c6b597"), brick("b3a48c")
COPING, FLOOR = "b9b3a6", "8b8c89"
TIN, SHADE = metal("6d6d6b"), metal("55575a")
FRAME, IRON = "ddd7c8", metal("34383b")
PALE, TRIM = "c9c9c3", "e3e2dc"
WHITE, SLATE = "dfdfda", metal("5d646b")
PANE, SHOP, ROOM = glass("41545f"), glass("56646a"), window("66645c")

COLUMNS = [2.42 + 3.55*i for i in range(6)]  # along Howard from the west end
SILLS = (6.62, 10.25, 13.85)
OCCUPIED = {(1, 0), (4, 0), (2, 1), (0, 2), (5, 2)}
REAR_OCCUPIED = {(3, 0), (0, 1), (4, 1), (2, 2)}


def paired_window(m, w, s, z, wide, high, lit):
    """Two tall wood sashes, each with a transom light and a meeting rail."""
    if m.detail:
        w.panel(s, z, wide, high, FRAME, .03)
        light = wide/2-.17
        for k, side in enumerate((-1, 1)):
            x = s+side*(light/2+.07)
            glow = lit and k == int(s) % 2
            for low, tall in ((.1, .80), (.96, .76), (1.80, high-1.9)):
                w.panel(x, z+low, light, tall, ROOM if glow else PANE, .07)
        w.box(s, z-.16, wide+.3, .2, .14, COPING, .08)
    else:
        w.panel(s, z, wide, high, PANE, .05)
        w.panel(s, z, .16, high, FRAME, .10)
        if lit:
            side = -1 if int(s) % 2 == 0 else 1
            w.panel(s+side*(wide/4+.01), z+.1, wide/2-.17, high-.2, ROOM, .10)


def shopfronts(m, w):
    """Three storefronts under a shared transom band, between brick piers."""
    left, right = 1.05, w.length-1.05
    step = (right-left)/3
    w.panel((left+right)/2, .05, right-left, 4.85, SHADE, .03)
    for bay in range(3):
        a = left+bay*step
        # Door position in each bay. The main entrance is in the east bay.
        door = a+step*(.56 if bay < 2 else .42)
        for lo, hi in ((a+.22, door-.75), (door+.75, a+step-.22)):
            w.panel((lo+hi)/2, .62, hi-lo, 2.68, SHOP, .08)
            if m.detail:
                w.panel((lo+hi)/2, .16, hi-lo, .4, "8f9187", .08)
                count = max(2, round((hi-lo)/.95))
                for i in range(1, count):
                    w.panel(lo+(hi-lo)*i/count, .62, .07, 2.68, FRAME, .12)
        w.panel(door, .1, 1.1, 2.45, glass("2d3538"), .08)
        if bay == 2:
            w.panel(door, 2.62, 1.1, .5, ROOM, .08)
        w.panel(a+step/2, 3.95, step-.4, .82, SHOP, .08)
        if m.detail:
            for i in range(1, 7):
                w.panel(a+.2+(step-.4)*i/7, 3.95, .07, .82, FRAME, .12)
    w.box((left+right)/2, 3.42, right-left, .3, .4, metal("a5a6a2"), .15)
    for i in range(4):
        w.box(left+i*step, .0, .28, .3, 4.9, TIN, .15)
        if m.detail:
            w.box(left+i*step, 3.3, .36, .46, .55, metal("b9bab5"), .23)


def fire_escape(m, w):
    a, b, out = 13.0, 17.55, .95
    for z in SILLS[1:]:
        w.box((a+b)/2, z-.17, b-a, out, .07, IRON, out/2+.06)
        if not m.detail:
            continue
        for h in (.48, .92):
            m.rail([w.pt(a, z+h, .06), w.pt(a, z+h, out), w.pt(b, z+h, out),
                    w.pt(b, z+h, .06)], .025, IRON, 4)
        for i in range(13):
            s = a+(b-a)*i/12
            m.beam(w.pt(s, z-.1, out), w.pt(s, z+.92, out), .015, IRON, 3)
        for s in (a+.3, b-.3):
            m.beam(w.pt(s, z-.85, .05), w.pt(s, z-.15, out-.1), .03, IRON, 4)
    if m.detail:
        # Ladder in the brick strip between the fourth and fifth windows.
        for s in (14.62, 15.02):
            m.beam(w.pt(s, 7.2, .5), w.pt(s, 17.2, .5), .025, IRON, 4)
            m.rail([w.pt(s, 17.2, .5), w.pt(s, 17.9, 1.12), w.pt(s, 20.35, 1.12),
                    w.pt(s, 20.35, -.35), w.pt(s, 19.55, -.35)], .025, IRON, 4)
        for i in range(27):
            z = 7.4+i*.37
            m.beam(w.pt(14.62, z, .5), w.pt(15.02, z, .5), .014, IRON, 3)


def howard_front(m):
    w = m.wall((W, S), (E, S))
    middle = w.length/2
    shopfronts(m, w)
    w.box(middle, 5.92, w.length, .34, .34, TIN, .17, metal("b5b4ae"))
    if m.detail:
        w.box(middle, 5.7, w.length-.3, .18, .22, SHADE, .09)
    for f, z in enumerate(SILLS):
        for i, s in enumerate(COLUMNS):
            paired_window(m, w, s, z, 2.12, 2.5, (i, f) in OCCUPIED)
    # Sheet metal entablature: architrave, modillions, projecting crown.
    w.box(middle, 17.1, w.length, .14, .2, TIN, .07)
    w.box(middle, 17.72, w.length, .3, .3, SHADE, .15)
    w.box(middle, 18.36, w.length+.1, .82, .22, TIN, .41)
    w.box(middle, 18.58, w.length+.2, .96, CROWN-18.58, metal("7d7c78"), .48)
    if m.detail:
        for i in range(31):
            w.box(.3+(w.length-.6)*i/30, 18.04, .27, .62, .31, TIN, .31)
    fire_escape(m, w)
    # Projecting sign cabinet, intentionally blank.
    w.box(7.35, 3.78, .3, 2.1, 2.05, metal("b3352c"), 1.45)
    if m.detail:
        for z in (4.1, 5.5):
            m.beam(w.pt(7.35, z, 0), w.pt(7.35, z, .45), .04, IRON, 4)


def rear(m):
    w = m.wall((E, N), (W, N))
    for f, z in enumerate(SILLS):
        for i, s in enumerate(COLUMNS):
            paired_window(m, w, w.length-s, z, 1.9, 2.4, (i, f) in REAR_OCCUPIED)
    for i, s in enumerate(COLUMNS):
        w.panel(w.length-s, 1.1, 1.9, 2.5, PANE, .05)
        if m.detail:
            w.panel(w.length-s, 1.1, .1, 2.5, FRAME, .09)
            w.panel(w.length-s, 2.75, 1.9, .1, FRAME, .09)


def rim(m, x0, x1, y0, y1, z, top, tint, t=.22):
    """Four upstands around a flat roof, butted so no faces overlap."""
    h, mid = top-z, (y0+y1)/2
    for y in (y0+t/2, y1-t/2):
        m.box((x0+x1)/2, y, z, x1-x0, t, h, tint, bottom=False)
    for x in (x0+t/2, x1-t/2):
        m.box(x, mid, z, t, y1-y0-2*t, h, tint, bottom=False)


def block(m, x0, x1, y0, y1, z, top, wall, roof):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, wall, top=roof, bottom=False)


def terrace_glass(m, a, b, count, lit):
    """Tall doors facing a roof terrace."""
    w = m.wall(a, b)
    step = (w.length-.5)/count
    for i in range(count):
        w.panel(.25+step*(i+.5), DECK+.18, step-.16, 2.35,
                ROOM if i == lit else PANE, .05)


def penthouse(m):
    front, back = -8.35, 8.85
    x0, x1, x2, x3 = W+.12, -2.9, 4.1, E-.04
    # West and east wings. Flat ends carry a low upstand.
    for a, b in ((x0, x1), (x2, x3)):
        block(m, a, b, front, back, DECK, 20.52, PALE, WHITE)
        rim(m, a, b, front, -4.6, 20.52, 21.7, PALE)
        rim(m, a, b, 4.2, back, 20.52, 21.7, PALE)
    # The low cross roof ridge lies over the middle of the west wing.
    y0, y1, e, r = -4.6, 4.2, 20.75, 22.
    m.quad((x0, y0, e), (x1, y0, e), (x1, 0, r), (x0, 0, r), SLATE)
    m.quad((x0, 0, r), (x1, 0, r), (x1, y1, e), (x0, y1, e), SLATE)
    m.quad((x0, y1, 20.52), (x0, y0, 20.52), (x0, y0, e), (x0, y1, e), PALE)
    m.tri((x0, y1, e), (x0, y0, e), (x0, 0, r), PALE)
    # Long central roof, with a square-topped frame at either end.
    c0, c1, ridge, eave, top = -10.3, 5.75, .6, 21.5, 22.2
    m.box((x1+x2)/2, (c0+c1)/2, DECK, x2-x1, c1-c0, eave-DECK, PALE, top=False, bottom=False)
    m.quad((x1, c1, eave), (x1, c0, eave), (ridge, c0, top), (ridge, c1, top), SLATE)
    m.quad((x2, c0, eave), (x2, c1, eave), (ridge, c1, top), (ridge, c0, top), SLATE)
    for y in (c0+.11, c1-.11):
        m.box((x1+x2)/2, y, eave, x2-x1+.1, .3, .85, TRIM)
    # East mechanical roof and the taller stair and lift bulkhead.
    block(m, x2, x3, -4.6, 1.45, 20.52, 22.85, "aeb0ae", "a2a4a2")
    rim(m, x2, x3, -4.6, 1.45, 22.85, 23.45, "b8bab7", .16)
    block(m, 7.15, x3-.18, -1.9, 1.27, 22.85, 25.5, "cbcbc5", "a9aba9")
    m.quad((x2, 1.45, 21.75), (x3, 1.45, 21.75), (x3, 4.2, 20.9), (x2, 4.2, 20.9), SLATE)
    m.quad((x3, 1.45, 20.52), (x3, 4.2, 20.52), (x3, 4.2, 20.9), (x3, 1.45, 21.75), PALE)
    # Glazing toward the front and rear decks.
    terrace_glass(m, (x0, front), (x1, front), 4, 1)
    terrace_glass(m, (x1, c0), (x2, c0), 4, -1)
    terrace_glass(m, (x2, front), (x3, front), 4, 2)
    terrace_glass(m, (x3, back), (x2, back), 4, -1)
    terrace_glass(m, (x2, c1), (x1, c1), 4, 2)
    terrace_glass(m, (x1, back), (x0, back), 4, -1)
    if m.detail:
        m.column(5.55, -2.4, 22.85, .16, 3.3, metal("a8aaa9"), 8)
        for x, y in ((8.3, -3.1), (9.9, -3.1)):
            m.box(x, y, 22.85, 1.15, 1.5, 1.3, metal("8d9393"), bottom=False)
            m.column(x, y, 24.15, .42, .12, metal("50575a"), 10)


def build(m):
    plan = [(W, S), (E, S), (E, N), (W, N)]
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.quad((*a, -1), (*b, -1), (*b, DECK), (*a, DECK), SIDE if i else BUFF)
    m.cap(plan, DECK, FLOOR)
    # Brick parapets around the two roof decks.
    middle, width, t = (W+E)/2, E-W, .5
    m.box(middle, S+t/2, DECK, width, t, PARAPET-DECK, BUFF, top=COPING, bottom=False)
    m.box(middle, N-t/2, DECK, width, t, 18.75-DECK, SIDE, top=COPING, bottom=False)
    for x in (W+.2, E-.2):
        for y0, y1 in ((S+t, -8.35), (8.85, N-t)):
            m.box(x, (y0+y1)/2, DECK, .4, y1-y0, 18.75-DECK, SIDE, top=COPING, bottom=False)
    howard_front(m)
    rear(m)
    penthouse(m)
    if m.detail:
        # Planters and seating on the decks. Positions are illustrative.
        for x, y, w, d in ((-8.9, -11.6, 1.8, .6), (8.4, -11.7, 2.4, .6),
                           (-5.6, 10.6, 1.7, 1.1), (7.6, 11.6, 2.2, .6)):
            m.box(x, y, DECK, w, d, .62, "846b52", top="647651", bottom=False)
