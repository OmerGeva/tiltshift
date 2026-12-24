"""600 Third Avenue, dark metal slab above a through-block terrace."""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="600 Third Avenue", at=[-73.97591044, 40.74930654],
             angle=-29.05, group="tower", detail=95, replace=[[0, 0, 10, 10]],
             view=[-2, 0, 94, 17.48, 48, -35], anchor=[-2.7, -.6, 181.3])

FRAME = metal("333941")
FIN = metal("59616a")
SILL = metal("848887")
DECK = "999995"
PANE = glass("293e50")
LIGHTS = [warm("685249"), window("455769"), warm("544d47")]


def offices(m, walls, groups, start, end, first, count):
    pitch = (end-start)/count
    for face, wall in enumerate(walls):
        bays = groups[face % 2]
        span = wall.length/bays
        pane = (span-.74)/4
        for row in range(count):
            floor = first+row
            z = start+row*pitch+.65
            wall.panel(wall.length/2, z, wall.length-.5, pitch*.57, PANE, .06)
            if m.detail:
                wall.panel(wall.length/2, z-.09, wall.length-.5, .09, FIN, .09)
            for j in range(bays*2):
                seed = (floor*739 + j*193 + face*47 + floor*j*13 + j*j*11)**2 % 101
                s = (j//2+.5)*span + (1 if j % 2 else -1)*pane
                if seed < 14:
                    tint = LIGHTS[seed % 3]
                elif m.detail and seed < 41:
                    tint = glass("415362" if seed % 2 else "27333e")
                else:
                    continue
                wall.panel(s, z+.05, 2*pane-.11, pitch*.57-.1, tint, .12)

        for j in range(bays+1):
            s = max(.18, min(wall.length-.18, j*span))
            wall.box(s, start, .36 if j in (0, bays) else .74,
                     .26, end-start, FRAME, .1)
            if m.detail and j < bays:
                for k in (1, 2, 3):
                    wall.box(j*span+.37+k*pane, start, .105, .21, end-start, FIN, .14)


def build(m):
    base = (.55, -.75, 27.2, 59.2)
    tower = (-2.7, -.6, 20.7, 47.4)
    podium = m.walls(rectangle(*base))
    slab = m.walls(rectangle(*tower))
    m.box(.55, -.75, 0, 26.3, 58.3, 5.6, glass("202c35"), top=False)
    for face, wall in enumerate(podium):
        n = (4, 9)[face % 2]
        step = wall.length/n
        for j in range(n+1):
            s = min(wall.length-.42, max(.42, j*step))
            wall.box(s, 0, .83, .96, 5.6, FRAME, -.32)
            if j == n:
                continue
            entry = face == 1 and j == 4
            mid = (j+.5)*step
            wall.panel(mid, .18, step-.9, 3.65, warm("80634c") if entry or
                       (face+j) % 3 == 0 else PANE, -.39)
            if m.detail:
                for k in (-1, 0, 1):
                    wall.box(mid+k*(step-.9)/4, .1, .1, .18, 3.85, FIN, -.33)
            if entry:
                wall.box(mid, 4, step+1, 3, .28, SILL, 1)
                if m.detail:
                    m.light(*wall.xy(mid, 1), 3.8, 5, "ffd29c", False)
        wall.box(wall.length/2, 3.9, wall.length, .65, .16, FIN)
    m.box(*base[:2], 5.6, *base[2:], 21.8, metal("45484a"), top=DECK)
    offices(m, podium, (4, 9), 5.6, 27.4, 2, 5)
    for i, wall in enumerate(podium):
        if i != 3:
            wall.box(wall.length/2, 27.4, wall.length, .21, .75, SILL, -.25)
            if m.detail:
                wall.box(wall.length/2, 28.15, wall.length, .23, .09, FRAME, -.25)

    m.box(*tower[:2], 27.4, *tower[2:], 145.4, metal("414852"), top=DECK, bottom=False)
    offices(m, slab, (3, 7), 27.4, 172.8, 7, 36)
    # Open mechanical screen, with the service core against the west side.
    for i, wall in enumerate(slab):
        length = wall.length-(.72 if i % 2 else 0)
        wall.box(wall.length/2, 172.8, length, .36, 8.5, FRAME, -.18, SILL)
        if m.detail:
            for j in range(1, 17):
                wall.panel(wall.length/2, 172.8+j*.48, length-.3, .12, FIN, .06)
        for j in range((3, 7)[i % 2]):
            wall.panel((j+.5)*wall.length/(3, 7)[i % 2], 172.8, .21, 8.5, FIN, .12)
    for x, y, w, d, h in [(-9.6, -12.15, 5.8, 9.9, 8.5),
                           (-9.6, -.45, 5.8, 13.5, 3.5),
                           (-7.7, 8.2, 5.4, 3.8, 3.5),
                           (.65, -10.8, 6.8, 7.5, 3.6)]:
        m.box(x, y, 172.8, w, d, h, FIN, top="b2b2a9", bottom=False)
        if m.detail:
            for dy in (-1.7, 1.7) if d > 7 else (0,):
                m.column(x, y+dy, 172.8+h, 1.25, .13, FRAME, 12)
