"""Three Bryant Park and The Cubes, looking across Sixth Avenue."""
from art import curtain, glass, lit, metal, rectangle, warm, window

PLACE = dict(name="Salesforce Tower (Three Bryant Park)", at=[-73.9847972, 40.7546692],
             angle=-29, group="tower", detail=82, view=[-4, 0, 93, 17.18, 54, -32],
             anchor=[0, 0, 196], replace=[[0, 0, 9, 9], [-55.9, 0, 9, 9]])

FRAME = metal("c3d2d0")
SEAM = metal("427374")
BAND = glass("73b7b5")
SLATE = metal("405358")
STONE = "deddd4"
SITE = rectangle(0, 0, 45.6, 59.4)


def street(m, w, bays, entrance):
    step = w.length/bays
    for j in range(bays):
        s = (j+.5)*step
        door = j == entrance
        w.panel(s, .25, step-1.25, 4.4, warm("557078") if door else glass("344c56"), .12)
        w.panel(s, 5.92, step-1.25, 3.95, window("4d676c"), .12)
        if m.detail:
            for i in (-1, 0, 1):
                w.box(s+i*(step-1.25)/4, .25, .11, .18, 4.4, FRAME, .18)
                w.box(s+i*(step-1.25)/4, 5.92, .11, .18, 3.95, FRAME, .18)
            w.box(s, 3.3, step-1.25, .22, .14, FRAME, .18)
            w.box(s, 5.68, step-1.1, .46, .18, FRAME, .2)
        if door:
            w.box(s, 4.6, step+.4, 3.3, .28, FRAME, 1.58)
            w.panel(s, 4.52, step+.25, .13, lit("ffe2ad"), 3.25)
            m.light(*w.xy(s, 1.9), 4.1, 10, "ffd28d")


def office(w, bays, side, detail):
    # A continuous green spandrel above each row of clear glass.
    step = w.length/bays
    pitch = 178/39
    for floor in range(39):
        z = 11+floor*pitch
        if detail:
            for j in range(bays):
                key = (j*73 + floor*43 + side*19 + j*floor*11) % 101
                color = glass(("247279", "317d82", "387e83", "2e6b75")[key % 4])
                if key < 18:
                    color = warm("4c8583") if key < 7 else window("39757e")
                w.panel(step*(j+.5), z, step-.13, 2.85, color, .12)
            w.panel(w.length/2, z+3.76, w.length, .09, SEAM, .18)
        else:
            w.panel(w.length/2, z, w.length, 2.85, window("316f76"), .11)
    for j in range(bays+1):
        w.panel(j*step, 10.65, .15, 180.45, FRAME, .25)
        if detail and j < bays:
            for i in range(1, 4):
                w.panel((j+i/4)*step, 11, .085, 178, SEAM, .21)
    if side in (0, 2):
        w.box(w.length/2, 100, w.length-12, .56, 3.25, SLATE, .21)
        if detail:
            for i in range(6):
                w.panel(w.length/2, 100.25+i*.5, w.length-12, .12, SEAM, .54)


def crown(m):
    # Recessed mechanical enclosure with a slender glass rim.
    m.box(0, 0, 191.1, 34.4, 49.5, 5.3, curtain("478a90"), top="788686", bottom=False)
    for w in m.walls(rectangle(0, 0, 34.4, 49.5)):
        w.box(w.length/2, 196.15, w.length, .36, .25, FRAME)
        if m.detail:
            for j in range(7):
                w.panel(w.length/2, 192+j*.52, w.length-4, .29, SEAM, .12)
    for x in (-8, 8):
        m.box(x, 0, 196.4, 12, 35, .2, SLATE)
        if m.detail:
            for y in (-13, -4.3, 4.3, 13):
                m.box(x, y, 196.6, 9.4, 7.8, .55, FRAME)
                m.column(x, y, 197.15, 3.4, .24, SLATE, 16)
                m.column(x, y, 197.39, .75, .16, FRAME, 8)
    if m.detail:
        for y in (-27, 27):
            m.box(0, y, 191.1, 37, 2.7, .2, "62826b")
        for x in (-20, 20):
            m.box(x, 0, 191.1, 2.8, 51, .2, "62826b")


def cubes(m):
    # Offset glass volumes along the plaza. The tallest stack faces 42nd.
    for x, y, z, width, depth, h, color in (
        (-56.4, 0, 0, 17.8, 59.4, 6.5, warm("768588")),
        (-56.2, -22, 6.5, 18.2, 15.4, 6.1, glass("638585")),
        (-57, -7.5, 6.5, 16.6, 13.6, 4.6, glass("426365")),
        (-56, 6.5, 6.5, 18.6, 13.6, 12.7, curtain("608483")),
        (-55.4, 21.6, 6.5, 17.6, 16.2, 12.7, window("9f4655")),
        (-57.8, 19.8, 19.2, 15, 19.2, 6.7, glass("aac4c5"))):
        m.box(x, y, z, width, depth, h, color, top="819392")
        m.box(x, y, z+h-.23, width+.33, depth+.33, .19, FRAME, top=False)
        if h > 10:
            m.box(x, y, z+h/2, width+.3, depth+.3, .23, FRAME)
        if m.detail:
            for w in m.walls(rectangle(x, y, width, depth)):
                n = round(w.length/2.4)
                for j in range(n+1):
                    w.panel(j*w.length/n, z, .14, h-.25, FRAME, .1)
    if m.detail:
        for y in (-17, -5, 7, 19):
            m.light(-45, y, 4, 8, "ffd69b")
        m.light(-55, 30, 10, 13, "ff728a")


def plaza(m):
    m.box(-34.65, 0, .01, 23.5, 59.3, .16, "c9c5b8", bottom=False)
    for y in (-18, -6, 6, 18):
        x = -36.5 if y in (-18, 6) else -32.8
        m.box(x, y, .17, 6, 8, .52, "8c877c")
        m.box(x, y, .69, 5.55, 7.55, .35, "63814c")
        m.tree(x, y, 1, 7.8)
        if m.detail:
            for sign in (-1, 1):
                m.box(x+sign*3.3, y, .55, .85, 7.5, .18, "996f49")
            m.light(x, y+3.1, 1.3, 5, "ffbc78", True)


def build(m):
    m.prism(SITE, 0, 10.65, STONE, cap=False)
    m.prism(SITE, 10.65, 191.1, BAND, cap="8d9c9c")
    for side, w in enumerate(m.walls(SITE)):
        bays = 6 if side%2 == 0 else 8
        street(m, w, bays, (2, 6, 3, 1)[side])
        office(w, bays, side, m.detail)
    crown(m)
    cubes(m)
    plaza(m)
