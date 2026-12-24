"""A deep one-storey shop between two Broadway towers, with its working roof."""
from art import brick, glass, metal, warm

PLACE = dict(name="339 Broadway", at=[-74.0047594, 40.7167178], angle=-31.13,
             group="building", detail=48, anchor=[20, -1, 8.2],
             view=[21, -1, 3.2, 20.8, 45, -59], replace=[[0, 0, 5, 4]])

# Local X runs from the rear yard to Broadway. Z is measured from Broadway.
SHOP = [(-24.46, -5.47), (28.85, -5.47), (28.85, 3.46), (-17.56, 3.46),
        (-17.56, .52), (-24.46, .52)]
SHOP_IN = [(-24.11, -5.12), (28.25, -5.12), (28.25, 3.0), (-17.1, 3.0),
           (-17.1, .08), (-24.11, .08)]
WING = [(-31.52, .55), (-23.92, .55), (-23.92, 5.5), (-31.52, 5.5)]
WING_IN = [(-31.17, .9), (-24.27, .9), (-24.27, 5.05), (-31.17, 5.05)]
ROOF, PARAPET = 5.5, 6.65

PARTY = brick("a98f7c")
MEMBRANE = "8f938f"
COPING = "aaa89f"
FRAME = metal("3d454a")
PANEL = "b5b0a4"
CLOTH = "3f5b50"
STEEL = "9fa6a5"
DUCT = "adb3b1"
SHADE = metal("5d6566")


def tub(m, outer, inner):
    m.prism(outer, 0, PARAPET, PARTY, cap=False)
    m.cap(outer, PARAPET, COPING, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, PARTY)
    m.cap(inner, ROOF, MEMBRANE)


def unit(m, x0, x1, y0, y1, top, fans=0, tint=STEEL):
    """Rooftop unit on low dunnage, with fans set along its long side."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    if m.detail:
        for s in (-1, 1):
            m.box(x, y+s*d*.32, ROOF, w+.3, .16, .24, SHADE)
    base = ROOF+(.24 if m.detail else 0)
    m.box(x, y, base, w, d, top-base, tint)
    if not m.detail:
        return
    for i in range(fans):
        t = (i+.5)/fans-.5
        a, b = (x+t*w, y) if w > d else (x, y+t*d)
        r = min(max(w, d)/fans, min(w, d))*.36
        m.column(a, b, top, r, .1, SHADE, 12)
    # Louvre lines on the faces seen from the street and the rear.
    for i in range(3):
        z = base+(top-base)*(.25+.2*i)
        m.box(x, y, z, w+.05, d+.05, .06, SHADE, top=SHADE)


def shopfront(m):
    # End piers and the shallow projecting head measured in the lidar.
    for y in (-5.23, 3.22):
        m.box(29.175, y, 0, .65, .48, 4.1, PANEL, bottom=False)
    m.box(29.175, -1.005, 4.1, .65, 8.93, 2.05, PANEL, top=COPING)

    # A stone sill closes the gap between the recessed glass and the pavement.
    m.box(29.33, -1.005, 0, .4, 8, .23, "77797a", bottom=False)
    front = m.wall((29.05, -4.99), (29.05, 2.98))
    n, step = 6, front.length/6
    lights = {0: "ffd09a", 2: "ffdba9", 3: "f4c58d"}
    dark = ("37464d", "2f3d44", "3b4a50")
    for i in range(n):
        tint = warm(lights[i]) if i in lights else glass(dark[i % 3])
        low = .08 if i in (2, 3) else .5
        front.panel(step*(i+.5), low, step-.1, 2.55-low, tint, 0)
    front.panel(front.length/2, 2.65, front.length, 1.45, glass("35454d"), 0)
    front.box(front.length/2, 0, front.length, .18, .5 if not m.detail else .27,
              FRAME, .03)

    # The glazed upper band is dark at night. Its division is an estimate.
    head = m.wall((29.5, -5.47), (29.5, 3.46))
    if not m.detail:
        head.panel(head.length/2, 4.5, 8.1, 1.05, glass("40535d"), .04)
    else:
        for i in range(6):
            s = head.length/2+(i-2.5)*1.36
            head.panel(s, 4.5, 1.26, 1.05, glass(("40535d", "384b55")[i % 2]), .04)
        head.box(head.length/2, 4.42, 8.24, .1, .08, FRAME, .05)
        head.box(head.length/2, 5.55, 8.24, .1, .08, FRAME, .05)

        for i in range(n+1):
            front.box(step*i, 0, .1, .16, 4.1, FRAME, .04)
        front.box(front.length/2, 2.55, front.length, .16, .1, FRAME, .04)
        for i in (0, 1, 4, 5):
            front.box(step*(i+.5), .08, step-.1, .14, .42, FRAME, .02)
        for i, side in ((2, 1), (3, -1)):
            front.box(step*(i+.5)+side*step*.3, .95, .05, .07, .7, DUCT, .11)

    # Fabric awning. The projection and both edges follow the 2017 returns.
    y0, y1 = -5.27, 3.26
    a, b = 29.5, 30.3
    top, lip, hem = 4.06, 3.6, 3.32
    m.quad((a, y0, top), (b, y0, lip), (b, y1, lip), (a, y1, top), CLOTH)
    m.quad((b, y0, hem), (b, y1, hem), (b, y1, lip), (b, y0, lip), CLOTH)
    m.quad((a, y0, hem), (a, y1, hem), (b, y1, hem), (b, y0, hem), "34493f")
    m.quad((a, y0, hem), (b, y0, hem), (b, y0, lip), (a, y0, top), CLOTH)
    m.quad((b, y1, hem), (a, y1, hem), (a, y1, top), (b, y1, lip), CLOTH)


def rooftop(m):
    # The large unit and its hood stay in the overview outline.
    unit(m, -18.5, -14.6, -4.0, -1.2, 8.1, 3)
    slope = [(-14.6, -3.7, 7.55), (-12.7, -3.7, 6.05)]
    (ax, y0, az), (bx, _, bz) = slope
    y1 = -1.5
    m.quad((ax, y0, az), (bx, y0, bz), (bx, y1, bz), (ax, y1, az), DUCT)
    m.quad((bx, y0, ROOF), (bx, y1, ROOF), (bx, y1, bz), (bx, y0, bz), DUCT)
    m.quad((ax, y0, ROOF), (bx, y0, ROOF), (bx, y0, bz), (ax, y0, az), DUCT)
    m.quad((bx, y1, ROOF), (ax, y1, ROOF), (ax, y1, az), (bx, y1, bz), DUCT)
    unit(m, -20.7, -19.4, -3.7, -1.7, 6.95, 1, DUCT)
    unit(m, -4.9, -1.8, -3.4, .3, 6.6, 2)
    unit(m, -1.2, 1.1, -2.9, .5, 7.1, 2, DUCT)
    unit(m, 3.7, 5.8, -3.7, .7, 7.05, 2)
    unit(m, 19.4, 21.5, -3.6, .2, 7.0, 2)
    m.box(12.1, 1.7, 5.85, 4.2, .75, .8, DUCT)
    if m.detail:
        for x in (10.4, 13.8):
            m.box(x, 1.7, ROOF, .16, .6, .35, SHADE)
        # Membrane laps, clear of the equipment, and small roof vents.
        for x in (-22.6, -10, -7, 8, 16.2, 23.6, 26):
            m.box(x, -1.06 if x > -17 else -2.52, ROOF, .1, 7.9 if x > -17 else 5, .025, "7f8480")
        for x, y in ((-8.6, 2.2), (7.4, -2.7), (15, -2.9), (24.7, 2.1), (-29.5, 2.6)):
            m.column(x, y, ROOF, .15, .55, STEEL, 8)
            m.column(x, y, ROOF+.55, .25, .09, SHADE, 8)
        m.beam((5.8, -.4, 5.75), (19.4, -.4, 5.75), .06, STEEL, 4)
        m.beam((-12.7, -2, 5.75), (-4.9, -2, 5.75), .06, STEEL, 4)


def build(m):
    tub(m, SHOP, SHOP_IN)
    tub(m, WING, WING_IN)
    # Raised eastern end of the rear wing and the lower strip behind it.
    m.box(-25.15, 2.3, ROOF, 1.7, 2.2, 1.9, PARTY, top=COPING)
    m.box(-27.72, 6.14, 0, 7.58, 1.26, 2.4, PARTY, top=MEMBRANE, bottom=False)
    shopfront(m)
    rooftop(m)
    m.light(31, -1, .3, 5, "ffc58a")
