"""Two Penn Center, 1500 John F. Kennedy Boulevard, Philadelphia."""
from art import (ashlar, edges, glass, metal,
                 rectangle, warm)

# Local +Y faces JFK Boulevard and LOVE Park. Local +X faces 15th Street.
ADDITION = [(-11.6, -14.3), (-11.6, -21.1), (-9.4, -22.2), (-5, -22.4), (-.8, -22.1),
            (2.5, -21.1), (4.9, -20), (6.8, -18.9), (8.4, -17.7), (9.6, -16.4), (10.6, -14.3)]
PLACE = dict(name="Two Penn Center", at=[-75.16572093, 39.95341535], angle=-9.25,
             group="attraction", view=[0, 0, 36, 18.05, 57, 214], detail=70,
             replace=[[(-41, -14.6), (-11.6, -14.6), (-11.6, -21.1), (-9.4, -22.2),
                       (-.8, -22.1), (4.9, -20), (8.4, -17.7), (10.6, -14.6),
                       (41, -14.6), (41, 14.6), (-41, 14.6)]],
             lot=dict(ground=[(-42, -15.6), (-12.6, -15.6), (-12.6, -22), (-9.6, -23.2),
                              (-.6, -23.1), (5.4, -20.9), (9.3, -18.3), (11.4, -15.6),
                              (42, -15.6), (42, 15.6), (-42, 15.6)], surface="plaza"))

W, D = 81.6, 28.7              # ordinary spandrel faces
GW, GD = W-.6, D-.6            # ribbon glass set behind them
SILL, STOREY, FLOORS = 6.4, 3.41, 19
WINDOW = 1.74
ROOF, PARAPET, SCREEN = 70.8, 71.3, 83.1

BAND = "ddd8cb"
LEDGE = "efebdf"
TEAL = glass("40706c")
PALE = glass("578279")
BLUE = glass("263f63")
MULLION = metal("c3c8c1")
GRANITE = ashlar("66676a")
PIER = ashlar("55575b")
SHOP = glass("2f4446")
BLANK = metal("b9bbb8")
GRAVEL = "998979"
RIM = "cbc3b5"
WALL = "b9ac9b"
STEEL = metal("a9aaa4")
DARK = metal("51524f")
FAN = metal("c5c6bf")


def shell(m):
    # One glass prism carries every ribbon. Spandrels wrap in front of it.
    m.box(0, 0, SILL-.2, GW, GD, ROOF-SILL, TEAL, top=False, bottom=False)
    m.box(0, 0, 4.7, W, D, SILL-4.7, GRANITE)
    for i in range(1, FLOORS):
        top = SILL+i*STOREY
        m.box(0, 0, top-STOREY+WINDOW, W, D, STOREY-WINDOW, BAND)
    # Alternate storeys step outward at the four corners.
    a, b = 5*GW/56+.7, 4*GD/20+.7
    for i in range(2, FLOORS, 2):
        z = SILL+i*STOREY
        for x in (-1, 1):
            for y in (-1, 1):
                cx, cy = x*(W/2+.2-a/2), y*(D/2+.2-b/2)
                m.box(cx, cy, z-STOREY+WINDOW+.32, a, b, STOREY-WINDOW-.32, BAND, top=LEDGE)
    # Plain top band and shallow parapet around the gravel roof.
    top = SILL+(FLOORS-1)*STOREY+WINDOW
    outer, inner = rectangle(0, 0, W, D), rectangle(0, 0, W-.9, D-.9)
    m.sides(outer, top, outer, PARAPET, BAND)
    m.cap(outer[::-1], top, BAND)
    m.cap(outer, PARAPET, LEDGE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, RIM)
    m.cap(inner, ROOF, GRAVEL)


def ribbons(m):
    for j, face in enumerate(m.walls(rectangle(0, 0, GW, GD))):
        n = 20 if j % 2 else 56
        bay, corner = face.length/n, 4 if j % 2 else 5
        for i in range(FLOORS):
            z = SILL+i*STOREY
            if i == FLOORS-1:
                face.panel(face.length/2, z, face.length, WINDOW, BLUE, .07)
            elif i % 2 == 0:
                for s in (corner*bay/2, face.length-corner*bay/2):
                    face.panel(s, z, corner*bay, WINDOW, BLUE, .07)
            # Offices of two or three panes. The same rooms glow at each scale.
            k = (i*5+j*3) % 4
            room = 0
            while k < n:
                width = min(2+(k+i+j) % 2, n-k)
                h = (i*37+j*101+room*59+i*room*13+(room*room*7)) % 97
                if h < 13:
                    face.panel((k+width/2)*bay, z, width*bay-.08, WINDOW,
                               warm(("929f8a", "839a8c", "a3a388")[h % 3]), .14)
                elif m.detail and h < 29:
                    face.panel((k+.5)*bay, z, bay, WINDOW, PALE, .1)
                k += width
                room += 1
        if m.detail:
            # Continuous metal strips pass behind the opaque bands.
            for k in range(1, n):
                face.panel(k*bay, SILL, .085, ROOF-SILL-1.2, MULLION, .2)


def street(m):
    m.box(0, 0, 0, W-1.5, D-1.5, 4.8, SHOP, top=False, bottom=False)
    for j, face in enumerate(m.walls(rectangle(0, 0, W, D))):
        n = 5 if j % 2 else 14
        step = face.length/n
        for k in range(n+1):
            s = min(max(k*step, .45), face.length-.45)
            face.box(s, 0, .9, .9, 4.7, PIER, -.46, top=False)
        for k in range(n):
            s = (k+.5)*step
            if j == 0 and 5 <= k <= 8:
                continue             # the round addition covers these bays
            if (k*5+j*3) % 7 < 2:
                face.panel(s, .55, step-1.5, 2.55, warm("c8b58c"), -.6)
            if m.detail:
                face.box(s, 3.35, step-.9, .16, .2, STEEL, -.55)
                for t in (-step/6, step/6):
                    face.panel(s+t, .1, .1, 4.5, STEEL, -.55)
                if j == 2 and k in (10, 11):
                    for q in range(5):
                        face.panel(s, 3.62+q*.21, step-1, .1, DARK, -.5)
        # Empty fascia plates on 15th Street. No lettering.
        if j == 1:
            for s in (4, face.length/2, face.length-4):
                face.panel(s, 4.95, 5.7, 1.15, BLANK, .1)
            m.light(*face.xy(face.length/2, 1.4), 2.2, 6, "ffd6a0")
        if j == 2:
            # Glazed entrance bay on the boulevard, flush with the facade.
            s, w = face.length/2+6, 11.6
            face.panel(s, .2, w, 15.8, glass("4c5c5e"), .1)
            if m.detail:
                for q in range(9):
                    face.panel(s-w/2+q*w/8, .2, .09, 15.8, STEEL, .17)
                for q in range(1, 9):
                    face.panel(s, q*1.95, w, .08, STEEL, .16)
                face.box(s, 3.15, 5.4, 1.1, .2, STEEL, .5)
            face.panel(s, .25, 4.2, 2.7, warm("d9c59a"), .22)
            m.light(*face.xy(s, 1.4), 2.4, 6, "ffd6a0")


def addition(m):
    """Two-storey lobby addition with one straight side and a sweeping front."""
    m.prism(ADDITION, 0, 8.55, glass("49625f"), cap=False)
    m.prism(ADDITION, 0, .5, GRANITE, cap=False)
    center = (-1.5, -16)
    rim = [(x+.22*(1 if x > center[0] else -1), y-.2 if y < -15 else y) for x, y in ADDITION]
    for z, h in ((4.25, .55), (8.55, .75)):
        m.prism(rim, z, z+h, BAND, bottom=True, cap=metal("aab4ab"))
    # Raised seams in the pale green roof.
    for y, a, b in ((-20.4, -11, 3.4), (-18.6, -11, 6.4), (-16.8, -11, 8.4)):
        m.box((a+b)/2, y, 9.3, b-a, .55, .5, metal("bcc5ba"), bottom=False)
    for k, (p, q) in enumerate(edges(ADDITION)):
        if k == len(ADDITION)-1:
            continue
        side = m.wall(p, q)
        if k in (2, 5, 7):
            side.panel(side.length/2, .6, side.length*.8, 3.4, warm("d6c69c"), .06)
        if m.detail:
            side.panel(.06, .5, .12, 8.05, STEEL, .1)
            if side.length > 3:
                side.panel(side.length/2, .5, .1, 8.05, STEEL, .1)


def rooftop(m):
    # Screen wall open over the cooling towers, with a lower roof to the east.
    x0, x1, y0, y1 = -19.2, 19.2, -9.3, 3.7
    cx, cy = 0, (y0+y1)/2
    outer = rectangle(cx, cy, x1-x0, y1-y0)
    inner = rectangle(cx, cy, x1-x0-.8, y1-y0-.8)
    m.sides(outer, ROOF, outer, SCREEN, WALL)
    m.cap(outer, SCREEN, RIM, [inner[::-1]])
    m.sides(inner[::-1], 74.4, inner[::-1], SCREEN, WALL)
    m.cap(rectangle(-7.9, cy, 21.8, 12.2), 74.4, DARK)
    m.box(7.45, cy, 74.4, 8.9, 12.2, 6.4, WALL, top=GRAVEL, bottom=False)
    m.box(15.35, cy, 74.4, 6.9, 12.2, 8.2, WALL, top=metal("b6b1a5"), bottom=False)
    # A pair of cooling towers under diagonal steel.
    m.box(-7.9, -3, 74.4, 14.2, 6.8, 5, FAN, bottom=False)
    for x in (-11.3, -4.5):
        m.column(x, -3, 79.4, 2.5, .75, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            m.column(x, -3, 80.15, .55, .2, FAN, 8)
            for t in range(3):
                m.box(x, -3, 80.16, 4.5, .28, .06, FAN, t*1.047, bottom=False)
    z = 82.35
    n, s = y1-.4, y0+.4
    for a, b in (((-18.8, cy), (-13.4, n)), ((-18.8, cy), (-13.4, s)),
                 ((-13.4, n), (-7.9, s)), ((-13.4, s), (-7.9, n)),
                 ((-7.9, n), (-2.4, s)), ((-7.9, s), (-2.4, n)),
                 ((-2.4, n), (3, cy)), ((-2.4, s), (3, cy))):
        m.beam((*a, z), (*b, z), .17, STEEL, 4 if m.detail else 3)
    # Service gantry along the south side of the screen.
    m.box(0, -10.4, 77.1, 37.5, 1.7, .22, STEEL)
    for k in range(7 if m.detail else 4):
        x = -18+k*(6 if m.detail else 12)
        m.beam((x, -11.2, ROOF), (x, -11.2, 77.1), .11, STEEL, 4)
        m.beam((x, -11.2, 77.1), (x, -9.3, 82.7), .1, STEEL, 4)
    m.box(19.2, 8.8, ROOF, 2.4, .8, 1.6, STEEL, bottom=False)
    if m.detail:
        for x in range(-18, 19, 3):
            m.box(x, y1+.06, ROOF, .22, .22, SCREEN-ROOF-.5, RIM, top=False, bottom=False)
        for q in range(8):
            m.box(15.35, -8+q*1.5, 82.6, 6, .5, .3, FAN, bottom=False)
        m.box(25.2, 0, ROOF, .45, D-.9, .09, RIM, bottom=False)


def build(m):
    shell(m)
    ribbons(m)
    street(m)
    addition(m)
    rooftop(m)
