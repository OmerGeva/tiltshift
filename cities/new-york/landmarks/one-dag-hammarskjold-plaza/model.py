from art import brick, glass, metal, window

PLACE = dict(name="One Dag Hammarskjöld Plaza", at=[-73.97003331, 40.75347185],
             angle=-28.96, group="building", replace=[[0, 0, 12, 12]],
             view=[0, 0, 100, 17.28, 61, -26])

FRAME = metal("43434a")
RIB = metal("777578")
DECK = "988f83"
CORE = brick("735044")
PODIUM = [(-17.4, -26.1), (17.7, -26.1), (17.7, 25.5),
          (-14.8, 25.5), (-14.8, 8.9), (-17.4, 8.9)]
SHAFT = [(-15.2, -21.6), (12.1, -21.6), (12.1, 21.1), (-14.8, 21.1),
         (-14.8, 8.9), (-17.4, 8.9), (-17.4, -9.3), (-15.2, -9.3)]


def facade(m, ring, bottom, top, offices, vents):
    for face, w in enumerate(m.walls(ring)):
        length = w.length
        if length < 4 or (ring is SHAFT and face == 5):
            w.panel(length/2, bottom, length, top-bottom, CORE, .08)
            continue
        bays = round(length / 2.95)
        step = length / bays
        for low, high, count in offices:
            pitch = (high-low) / count
            for floor in range(count):
                z = low + pitch*floor
                seed = int(low)*11 + floor*37 + face*97
                w.panel(length/2, z+.55, length, pitch-.98, glass("304253"), .08)
                for bay in range(bays):
                    value = (seed*31 + bay*71 + seed*bay*13 + bay*bay*3) % 101
                    if value < 15 or (m.detail and value < 40):
                        tint = (window("dbc197" if value < 9 else "afbbc2")
                                if value < 15 else glass("495866"))
                        w.panel((bay+.5)*step, z+.64, step-.23, pitch-1.17, tint, .16)
                if m.detail:
                    w.panel(length/2, z+.23, length, .13, RIB, .09)
        for low, high in vents:
            w.panel(length/2, low, length, high-low, metal("292a31"), .08)
            if m.detail:
                for k in range(1, 16):
                    w.panel(length/2, low+(high-low)*k/16, length, .105, FRAME, .15)
        # Narrow paired lights per structural bay, with deeper corner posts.
        for j in range(2*bays+1):
            edge = j in (0, 2*bays)
            if m.detail or j % 2 == 0:
                w.panel(step*j/2, bottom, .45 if edge else .14,
                        top-bottom, RIB, .25)
        w.panel(length/2, top-.48, length, .48, RIB, .32)


def build(m):
    m.box(0, 0, -.6, 29, 47, 8.6, glass("283642"), top=False)
    for wall in m.walls(PODIUM[:3] + [(-14.8, 25.5)]):
        n = round(wall.length/8.5)
        for j in range(n):
            wall.box((j+.5)*wall.length/n, -.5, 1.5, 1.5, 8.5, CORE, -.9)
    for i in range(-3, 4):
        m.box(14.6, i*2.1, .1, .22, 1.88, 5.5,
              window("caa778") if abs(i) == 2 else glass("657881"))
    m.box(16.45, 0, 5.7, 5, 15.5, .45, metal("b0a395"))
    m.prism(PODIUM, 8, 46.3, FRAME, DECK, bottom=True)
    facade(m, PODIUM, 8, 46.3, [(8, 45.5, 9)], [])
    m.prism(SHAFT, 46.3, 188.6, FRAME, "777477")
    # Open crown with recessed mechanical decks.
    for w in m.walls(SHAFT):
        w.box(w.length/2, 188.6, w.length, .42, 9, FRAME, -.21, top=RIB)
    facade(m, SHAFT, 46.3, 197.6, [(54, 119, 17), (127, 188.6, 16)],
           [(46.3, 54), (119, 127), (188.6, 197.6)])
    m.prism([(-16.9, -8.9), (-2.1, -8.9), (-2.1, 7.1), (11.6, 7.1),
             (11.6, 20.6), (-14.3, 20.6), (-14.3, 8.4), (-16.9, 8.4)],
            188.6, 194.3, FRAME, "969595")
    m.box(-12.7, -.35, 194.3, 8.2, 9.1, 3.3, FRAME, top=RIB)
    m.box(-7.2, -1.4, 194.3, 2.8, 7, 6.9, FRAME, top="bbb6aa")
    if m.detail:
        for k in range(5):
            m.box(6, -17+k*4.6, 188.6, 6, 3.4, 1.8, RIB)
            for x in (4.6, 7.4):
                m.column(x, -17+k*4.6, 190.4, 1.12, .22, FRAME, 10)
