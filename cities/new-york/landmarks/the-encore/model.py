"""The Encore, Amsterdam Avenue at West 60th Street."""
from art import ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="The Encore", at=[-73.98669561, 40.77112453], angle=-28.3,
             group="building", view=[0, 0, 81, 17.42, 61, 61], detail=52,
             replace=[[0, 0, 28.6, 21.7]])

W, D = 28.78, 21.85
stone = ashlar("ddcbb3")
buff = brick("cfb99f")
frame = metal("b3a99b")
bronze = metal("514942")
blue = glass("54748a")
sky = glass("7296ac")
occupied = window("66839a")


def build(m):
    # Two-storey lobby behind stone columns
    m.box(0, 0, -.45, W-1, D-1, 7.95, blue, top=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, W-1, D-1))):
        n = 5 if side % 2 == 0 else 4
        pitch = wall.length/n
        for i in range(n+1):
            wall.box(i*pitch, -.4, 1.12, .64, 7.9, stone, .21)
            if m.detail:
                wall.box(i*pitch, -.4, 1.17, .7, 1.45, metal("877f75"), .21)
        if m.detail:
            wall.panel(wall.length/2, 4.6, wall.length, .13, bronze)
            for i in range(n):
                wall.panel((i+.5)*pitch, 0, .09, 7.4, frame, .06)
    m.box(0, 0, 7.5, W+.52, D+.52, .65, stone, top=False)
    m.box(0, -D/2+.41, 0, 4.3, .23, 4.35, occupied)
    m.column(0, -D/2-.1, 0, 1.23, 3.35, blue, 16)
    m.column(0, -D/2-.1, 3.35, 1.29, .16, bronze, 16)
    if m.detail:
        m.light(0, -D/2-1.7, 3.6, 6, "ffcd91", False)

    start, end = 8.15, 145.4
    step = (end-start)/45
    m.box(0, 0, start, W, D, end-start, blue, top=False, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, W, D))):
        length = wall.length
        n = 6 if side % 2 == 0 else 3
        corner = 3.65 if n == 6 else 4.23
        pitch = (length-2*corner)/n
        # Continuous pale piers frame punched windows between glazed corners.
        for i in range(n+1):
            wall.box(corner+i*pitch, start, 1.04, .33, end-start, buff, .12)
        for row in range(45):
            z = start+row*step
            wall.panel(length/2, z, length-2*corner, .94, buff, .135)
            wall.panel(length/2, z, length, .24, frame, .16)
            for i in range(n+2):
                edge = i in (0, n+1)
                s = (corner/2 if i == 0 else length-corner/2) if edge else corner+(i-.5)*pitch
                width = corner-.52 if edge else pitch-1.04
                if edge:
                    s += -.26 if i == 0 else .26
                low = .24 if edge else .94
                key = (row*67+i*43+side*23+row*i*13+row*row*7+side*row*9) % 101
                if key < 23 or m.detail:
                    tint = occupied if key < 23 else (sky if edge or key > 78 else glass("486477"))
                    wall.panel(s, z+low, width, step-low, tint, .055)
                if m.detail:
                    wall.panel(s, z+low, .085, step-low, frame, .095)
                    wall.panel(s, z+low+.57, width, .065, bronze, .11)
        if m.detail:
            for s in (corner/3, length-corner/3):
                wall.panel(s, start, .075, end-start, frame, .13)

    # Ventilated shoulders, glazed pool level and screened rooftop plant
    m.box(0, 0, end, W, D, 3.25, buff, top=False, bottom=False)
    for wall in m.walls(rectangle(0, 0, W, D)):
        for s in (1.8, wall.length-1.8):
            wall.panel(s, end, 3.6, 3.25, bronze)
            if m.detail:
                for j in range(10):
                    wall.panel(s, end+j*.32, 3.6, .07, frame, .08)
    m.box(0, 0, 148.65, W+.4, D+.4, .42, stone)
    m.box(0, 0, 149.07, W-.6, D-.6, 4.35, sky, top=False, bottom=False)
    for wall in m.walls(rectangle(0, 0, W-.6, D-.6)):
        count = round(wall.length/1.55)
        wall.row(count, 149.07, 4.35, .12, lambda i: frame)
        for i in range(2, count, 5):
            wall.panel((i+.5)*wall.length/count, 149.27, 1.32, 3.84, occupied)
    m.box(0, 0, 153.42, W+.9, D+.9, .48, bronze)
    m.box(0, 0, 153.9, W+1.25, D+1.25, .42, stone, top=metal("928e86"))
    m.box(0, 1, 154.32, 13, 14, 7.74, bronze, top=False, bottom=False)
    for i, wall in enumerate(m.walls(rectangle(0, 1, 13, 14))):
        if i % 2:
            wall.row(4, 154.32, 7.74, .56, lambda j: buff)
        for j in range(16 if m.detail else 8):
            wall.panel(wall.length/2, 154.5+j*(.47 if m.detail else .94),
                       wall.length, .13, frame, .08)
    m.box(0, 1, 162.06, 13.65, 14.65, .4, stone)
    m.box(0, -7.85, 154.32, 11, 2.75, .45, frame, top=sky)
