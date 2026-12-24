"""Two broad retail storeys in taupe brick on the Fulton Mall."""
from art import brick, glass, metal, warm, window

# +X runs along the Fulton Street front, -Y faces the street.
PLACE = dict(name="461 Fulton Street", at=[-73.9867138, 40.6914535], angle=-28.06,
             group="building", order=620, detail=70, view=[0, -5, 5.5, 19.45, 56, 14],
             anchor=[0, -2, 14.6], replace=[[(-8.6, -10.6), (8.8, -10.6), (8.6, 5.8), (-8.6, 5.8)]])

MAIN = [(-9.60, -11.58), (9.81, -11.58), (9.53, 6.21), (8.98, 7.17), (-8.15, 6.87), (-9.66, 6.83)]
REAR = [(-8.15, 6.87), (8.98, 7.17), (5.92, 13.64), (3.22, 12.43), (-8.08, 12.25)]
ROOF, SILL, HEAD, TOP = 11.28, 5.45, 9.95, 12.1

TAUPE = brick("aa9f91")
CHARCOAL = brick("3d3e42")
BLACK = metal("24282d")
COPING = metal("4a4f55")
PARTY = "989289"
MEMBRANE = "a9b1b2"
TEAL = glass("4f8f93")
SKY = glass("7fabb8")
FILM = "dfe5e4"
SHOP = glass("36474f")


def shell(m):
    # Street elevation separately, so the party walls stay plain block.
    for i, w in enumerate(m.walls(MAIN)):
        if i == 0:
            w.panel(w.length/2, -.6, w.length, SILL+.6, CHARCOAL, 0)
            w.panel(w.length/2, SILL, w.length, TOP-SILL, TAUPE, 0)
        else:
            w.panel(w.length/2, -.6, w.length, ROOF+.6, PARTY, 0)
    m.cap(MAIN, ROOF, MEMBRANE)
    front = m.wall(*MAIN[:2])
    front.box(front.length/2, ROOF, front.length, .34, TOP-ROOF, TAUPE, -.171)
    front.box(front.length/2, TOP, front.length+.12, .52, .13, COPING, -.14)
    for w in m.walls(MAIN)[1:]:
        # A low curb around the other three sides.
        if w.length > 3:
            w.box(w.length/2, ROOF, w.length, .3, .42, PARTY, -.15, COPING)
    m.prism(REAR, -.6, 4.7, PARTY, "aeb1ae")


def street(m):
    w = m.wall(*MAIN[:2])
    pier, count = 1.0, 3
    step = (w.length-pier)/count
    wide = step-pier
    for i in range(count):
        s = pier/2+step*(i+.5)
        # Four panes in each upstairs bay, three transoms over tall lights.
        w.panel(s, SILL, wide, HEAD-SILL, BLACK, .03)
        pane = wide/4
        lit = {(0, 2), (2, 1)}
        if m.detail:
            for j in range(4):
                x = s+(j-1.5)*pane
                w.panel(x, SILL+.07, pane-.1, .84, FILM, .06)
                w.panel(x, SILL+.91, pane-.1, 2.12, window("65999a") if (i, j) in lit else TEAL, .06)
                for k in range(3):
                    w.panel(x, SILL+3.12+k*.46, pane-.1, .38, SKY, .06)
        else:
            w.panel(s, SILL+.07, wide-.1, .84, FILM, .06)
            w.panel(s, SILL+.91, wide-.1, 2.12, TEAL, .06)
            w.panel(s, SILL+3.12, wide-.1, 1.3, SKY, .06)
            for j in range(4):
                if (i, j) in lit:
                    w.panel(s+(j-1.5)*pane, SILL+.91, pane-.1, 2.12, window("65999a"), .09)
        # Ground floor glazing between dark brick piers.
        w.panel(s, .12, wide, 4.0, BLACK, .03)
        for j in range(3):
            x, size = s+(j-1)*wide/3, wide/3-.1
            shop = warm("a9a18e") if (i, j) in {(0, 1), (1, 1), (2, 0)} else SHOP
            door = (i, j) in {(1, 1), (2, 2)}
            w.panel(x, .2 if door else .42, size, 2.65 if door else 2.43, shop, .06)
            w.panel(x, 3.0, size, 1.02, SHOP, .06)
            if m.detail and door:
                w.panel(x, .2, .07, 2.65, BLACK, .09)
                for side in (-.17, .17):
                    w.box(x+side, .95, .04, .05, .85, metal("b9bec0"), .12)
    # The dark ledges that divide the elevation.
    w.box(w.length/2, SILL-.2, w.length, .2, .2, BLACK, .1)
    w.box(w.length/2, HEAD, w.length, .2, .17, BLACK, .1)
    if m.detail:
        # Pale control joints continue each pier line up the parapet.
        for i in range(1, count):
            for side in (-1, 1):
                w.panel(pier/2+step*i+side*pier/2, HEAD+.17, .035, TOP-HEAD-.17, "c9c6bf", .012)


def condenser(m, x, y):
    m.box(x, y, ROOF+.35, 1.05, 1.05, 1.25, metal("b3b8b8"), bottom=False)
    if m.detail:
        m.column(x, y, ROOF+1.6, .4, .1, "4c555a", 10)
        for side in (-.4, .4):
            m.box(x+side, y, ROOF, .1, 1.2, .35, "70767a", bottom=False)


def roofscape(m):
    for x, y in ((-.3, -1.9), (-.3, -.4), (1.3, -1.4), (1.3, .5)):
        condenser(m, x, y)
    # The tilted array sits near the rear corner, on an open steel frame.
    panel, frame = glass("2f4266"), metal("aeb6bc")
    x0, x1, y0, y1 = 3.6, 7.6, .4, 5.2
    low, high = ROOF+.75, ROOF+1.55
    m.quad((x0, y0, low), (x1, y0, low), (x1, y1, high), (x0, y1, high), panel)
    m.quad((x0, y1, high-.06), (x1, y1, high-.06), (x1, y0, low-.06), (x0, y0, low-.06), "687078")
    if m.detail:
        def on(x, t):
            return (x, y0+(y1-y0)*t, low+(high-low)*t+.03)
        for x in (x0, (x0+x1)/2, x1):
            m.beam(on(x, 0), on(x, 1), .045, frame, 4)
            for t in (.06, .94):
                p = on(x, t)
                m.box(p[0], p[1], ROOF, .09, .09, p[2]-ROOF-.05, frame, top=False, bottom=False)
        for t in (0, .25, .5, .75, 1):
            m.beam(on(x0, t), on(x1, t), .03, frame, 4)
    # Stair enclosure with a sloping lid beside the west party wall.
    a, b, c, d = -9.1, -5.7, -1.0, 1.7
    lid = metal("8f979a")
    z0, z1 = ROOF+.8, ROOF+2.4
    m.quad((a, c, ROOF), (b, c, ROOF), (b, c, z0), (a, c, z0), PARTY)
    m.quad((b, d, ROOF), (a, d, ROOF), (a, d, z1), (b, d, z1), PARTY)
    m.quad((b, c, ROOF), (b, d, ROOF), (b, d, z1), (b, c, z0), PARTY)
    m.quad((a, d, ROOF), (a, c, ROOF), (a, c, z0), (a, d, z1), PARTY)
    m.quad((a, c, z0), (b, c, z0), (b, d, z1), (a, d, z1), lid)
    m.box(-7.7, 4.9, ROOF, 1.2, 1.5, .7, metal("7b8488"), bottom=False)
    if m.detail:
        m.box(-6.4, -2.4, ROOF, .95, .75, .4, "8d9391", bottom=False)
        for x, y in ((-4.6, -.6), (-2.4, -4.6), (2.2, -6.4), (-1.6, 4.4)):
            m.column(x, y, ROOF, .13, .65, "7c8386", 8)


def build(m):
    shell(m)
    street(m)
    roofscape(m)
