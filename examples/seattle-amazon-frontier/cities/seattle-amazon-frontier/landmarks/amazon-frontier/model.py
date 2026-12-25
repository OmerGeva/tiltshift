"""Frontier, 2205 7th Avenue, Seattle.

X follows 7th Avenue from Blanchard Street toward Bell Street, with the
avenue on the negative Y side. Heights are metres above the sidewalk at the
middle of the avenue front. Stacked glass volumes slide past a lit stair.
"""
from art import glass, lit, metal, mirror, pavers, rectangle, turf, warm, washed, window

PLACE = dict(name="Amazon Frontier", at=[-122.34085279, 47.61671915],
             group="building", angle=138.8, view=[6, 0, 36, 17.95, 58, -106],
             detail=70, anchor=[-6, 10, 83],
             replace=[[(-42.2, -17.7), (37.7, -17.7), (37.7, -15.4), (63.1, -15.4),
                       (63.1, 17.0), (-42.2, 17.0)]],
             lot=dict(ground=[-43.6, -18.9, 64.2, 17.2], surface="plaza"))

NAVY = glass("283b52")          # opaque spandrel glass
SKY = mirror("6f93b4")          # clear vision band by day
PALE = glass("7c98aa")          # fritted top storeys and lower NW floors
FRAME = metal("8795a2")
GROOVE = metal("2b3339")
SOFFIT = metal("d3d6d4")
VENT = metal("a9b3ba")
RIM = "d9d7cc"
DECK = pavers("b9b8b0")
MEMBRANE = "c9c7bd"
GREEN = turf("7f9058")
STONE = pavers("a9a399")
CANOPY = glass("a9c4c9")
ROOMS = ("48596a", "52606a", "405468")
STAIR = ("9dbf86", "86b58a", "b3c583")

FRONT, INNER, BACK = -15.3, -12.6, 16.8
BAY = 3.05
FIRST, STOREY = 9.6, 4.1        # floor of level 3, then regular storeys


def hashed(*key):
    """Stable pseudo-random value from 0 to 1 for one room."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k)+17))*16777619) & 0xffffffff
        n ^= n >> 13
        n = (n*0x5bd1e995) & 0xffffffff
        n ^= n >> 15
    return (n & 0xffff)/65536


def curtain_wall(m, wall, z, top, seed, share=.17, tone=None):
    """Floor bands, mullions, vents and a few occupied rooms on one face."""
    if wall.length < 1.2:
        return
    n = max(1, round(wall.length/BAY))
    w = wall.length/n
    for k in range(-1, 18):
        floor = FIRST+k*STOREY
        a, b = max(z+.15, floor+.75), min(top-.15, floor+3.05)
        if b-a < 1:
            continue
        wall.panel(wall.length/2, a, wall.length-.12, b-a, tone or SKY, .04)
        for j in range(n):
            # Neighbouring bays share a room, so lights fall in short runs.
            if hashed(seed, k, j//2) < share and hashed(seed, k, j, 5) < .8:
                wall.panel((j+.5)*w, a, w-.16, b-a, window(ROOMS[(j+k) % 3]), .075)
            if m.detail and hashed(seed, k//2, j, 9) < .42:
                wall.panel((j+.13)*w, a+.08, .34, b-a-.16, VENT, .1)
        if m.detail:
            wall.panel(wall.length/2, floor-.05, wall.length, .1, FRAME, .11)
    if m.detail:
        for j in range(n+1):
            wall.panel(min(max(j*w, .05), wall.length-.05), z, .09, top-z, FRAME, .13)


def volume(m, ring, z, top, seed, cap=False, faces=None, share=.17, tone=None):
    m.prism(ring, z, top, NAVY, cap=cap)
    m.cap(ring[::-1], z, SOFFIT)
    for i, wall in enumerate(m.walls(ring)):
        if faces is None or i in faces:
            curtain_wall(m, wall, z, top, seed*31+i, share, tone)


def block(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def parapet(m, a, b, z, h, tint=RIM, width=.5):
    """A low wall between two roof corners."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, width, h, tint, -width/2)


def stair(m, x0, x1, z0, z1, y, seed):
    """The green stair well with its landings and crossing flights."""
    wall = m.wall((x0, y), (x1, y))
    span = x1-x0
    k = 0
    z = z0
    while z < z1-1:
        h = min(STOREY, z1-z)
        # Landings break the light. Half of each storey stays dark glass.
        wall.panel(span/2, z+.5, span-.5, h-1.15, washed(STAIR[(k+seed) % 3]), .18)
        if m.detail:
            left, right = (.5, span-.5) if k % 2 else (span-.5, .5)
            m.beam(wall.pt(left, z+.3, .34), wall.pt(right, z+h-.3, .34), .1, metal("e6e8e4"), 4)
            wall.panel(span/2, z+h-.3, span, .3, FRAME, .22)
            for s in (span/3, 2*span/3):
                wall.panel(s, z, .1, h, FRAME, .24)
        z += h
        k += 1


def tower(m):
    # Avenue front, Blanchard side. Three boxes with shadow gaps between.
    upper = [(-39.6, FRONT), (-9, FRONT), (-9, -10.8), (-9, BACK), (-39.6, BACK)]
    volume(m, upper, 63.1, 75.9, 1, faces=(0, 1, 3, 4), share=.13)
    volume(m, block(-39.4, FRONT+.1, -3, BACK-.1), 51.7, 62.4, 2, cap=GROOVE, faces=(0, 1, 2, 3))
    m.prism(block(-39.0, FRONT+.7, -9.4, BACK-.7), 50.9, 51.7, GROOVE, cap=False)
    m.prism(block(-39.0, FRONT+.7, -9.4, BACK-.7), 62.4, 63.1, GROOVE, cap=False)
    m.quad((-9, FRONT+.1, 62.45), (-3, FRONT+.1, 62.45), (-3, -10.8, 62.45), (-9, -10.8, 62.45), DECK)
    # The lowest box wraps a terrace at level 9.
    volume(m, block(-39.2, FRONT+.2, -18, BACK-.2), 10.2, 50.9, 3, cap=GROOVE, faces=(0, 2, 3), share=.2)
    volume(m, block(-18, FRONT+.2, -9.4, BACK-.2), 10.2, 35.4, 4, cap=DECK, faces=(0, 1, 2), share=.2)
    volume(m, block(-18, FRONT+.2, -9.4, BACK-.2), 39.5, 50.9, 5, cap=GROOVE, faces=(0, 1, 2), share=.2)
    m.prism(block(-18, -11.2, -9.4, BACK-.2), 35.4, 39.5, NAVY, cap=False)
    curtain_wall(m, m.wall((-18, -11.2), (-9.4, -11.2)), 35.4, 39.5, 6, .7)
    curtain_wall(m, m.wall((-9.4, BACK-.2), (-18, BACK-.2)), 35.4, 39.5, 22)

    # Middle bay, set back behind ledges at two heights.
    middle = block(-9.4, INNER, 7.7, BACK-.2)
    m.prism(middle, 10.2, 67.3, NAVY, cap=False)
    curtain_wall(m, m.wall((-9.4, INNER), (7.7, INNER)), 19.7, 67.3, 7, .5)
    curtain_wall(m, m.wall((7.7, BACK-.2), (-9.4, BACK-.2)), 10.2, 67.3, 8, .17)
    volume(m, block(-9.4, FRONT+.2, 0, INNER), 10.2, 19.5, 9, cap=DECK, faces=(0,), share=.55)
    volume(m, block(0, FRONT+.2, 7.7, INNER), 10.2, 40.5, 10, cap=DECK, faces=(0, 3), share=.45)
    stair(m, -9.2, -4.2, 31.8, 50.6, INNER, 0)
    stair(m, 2.9, 7.6, 44.6, 66.4, INNER, 1)
    stair(m, 3.1, 7.6, 11.2, 31.0, FRONT+.2, 2)
    # A lit room under the shoulder of the top box.
    m.wall((-9, -10.8), (-3, -10.8)).panel(3, 63.4, 5.6, 5.6, warm("c79a50"), .1)

    # The high room looks over the avenue between the two halves.
    crown = [(-9, -10.8), (-3, -10.8), (-3, INNER), (7.3, INNER), (7.3, -11.3),
             (12.3, -11.3), (12.3, BACK), (-9, BACK)]
    volume(m, crown, 67.3, 75.9, 11, faces=(0, 1, 2, 3, 4, 5, 6), share=.5)
    m.prism(block(-9, -10.8, 12.3, BACK-.2), 62.4, 67.3, NAVY, cap=False)

    # Bell Street half, with its terrace at level 13.
    volume(m, block(7.7, FRONT, 37.7, BACK), 56.7, 66.2, 12, faces=(0, 1, 2, 3), share=.15)
    volume(m, block(16.8, FRONT, 37.7, BACK), 50.3, 56.7, 13, faces=(0, 1, 2), share=.15)
    m.prism(block(7.7, -10.6, 16.8, BACK), 50.3, 56.7, NAVY, cap=False)
    curtain_wall(m, m.wall((7.7, -10.6), (16.8, -10.6)), 50.3, 56.7, 14, .4)
    curtain_wall(m, m.wall((16.8, BACK), (7.7, BACK)), 50.3, 56.7, 15)
    volume(m, block(7.7, FRONT, 37.7, BACK), 42.8, 50.3, 16, cap=DECK, faces=(0, 1, 2, 3), share=.18)
    m.prism(block(8.2, FRONT+.6, 37.2, BACK-.6), 42.1, 42.8, GROOVE, cap=False)
    volume(m, block(7.9, FRONT+.15, 37.5, BACK-.15), 26.4, 42.1, 17, cap=GROOVE, faces=(0, 1, 2, 3), share=.18)
    m.prism(block(8.2, FRONT+.6, 37.2, BACK-.6), 25.7, 26.4, GROOVE, cap=False)
    volume(m, block(7.9, FRONT+.15, 37.5, BACK-.15), 10.2, 25.7, 18, cap=GROOVE, faces=(0, 1, 2, 3), share=.3, tone=PALE)
    m.prism(block(12.3, -11.3, 37.7, BACK), 66.2, 70.8, NAVY, cap=False)
    curtain_wall(m, m.wall((12.3, -11.3), (37.7, -11.3)), 66.2, 70.8, 19, .3)
    curtain_wall(m, m.wall((37.7, -11.3), (37.7, BACK)), 66.2, 70.8, 20)
    curtain_wall(m, m.wall((37.7, BACK), (12.3, BACK)), 66.2, 70.8, 21)
    m.cap(block(7.7, FRONT, 37.7, -11.3), 66.2, DECK)


def roofs(m):
    # Blanchard half. A sunken terrace holds a raised plant room.
    pit = block(-30.1, -11.7, -20.3, 3.3)
    plan = [(-39.6, FRONT), (-9, FRONT), (-9, -10.8), (-3, -10.8), (-3, INNER), (7.3, INNER),
            (7.3, -11.3), (12.3, -11.3), (12.3, BACK), (-39.6, BACK)]
    m.cap(plan, 75.9, MEMBRANE, [pit[::-1]])
    m.sides(pit[::-1], 70.7, pit[::-1], 75.9, SKY)
    m.cap(pit, 70.7, DECK)
    m.box(-25, -7.2, 70.7, 6.6, 6.2, 4.8, GROOVE, top="77828a")
    for a, b in zip(plan, plan[1:]+plan[:1]):
        parapet(m, a, b, 75.9, .4)
    lawn = [(-17.5, -13.2), (-12.6, -13.2), (-10.8, -11.6), (-10.8, -8.8), (5.8, -8.8),
            (8.4, -6.4), (8.4, -2.6), (5.8, -.6), (-17.5, -.6)]
    m.cap(lawn, 75.98, GREEN)

    # Terrace facing Bell Street, planted along its two open sides.
    m.cap(block(12.3, -11.3, 37.7, BACK), 70.8, DECK)
    for a, b in (((12.3, -11.3), (37.7, -11.3)), ((37.7, -11.3), (37.7, BACK)), ((37.7, BACK), (24, BACK))):
        parapet(m, a, b, 70.8, .7, width=.6)
    m.box(25, -9.8, 70.8, 23.4, 1.5, .55, STONE, top=GREEN, bottom=False)
    m.box(36.1, 2.8, 70.8, 1.5, 23.6, .55, STONE, top=GREEN, bottom=False)
    for a, b in (((7.7, FRONT), (37.7, FRONT)), ((37.7, FRONT), (37.7, -11.3))):
        parapet(m, a, b, 66.2, .75, SOFFIT, .25)

    # Plant enclosure along the alley, with an open well and a green cut-out.
    m.prism(block(-24.6, 3.9, 24.1, BACK), 70.8, 81.5, metal("98a6b0"), cap=metal("aab4ba"))
    m.box(9, 11, 81.5, 18.4, 10.6, .4, RIM, bottom=False)
    m.quad((1.6, 7.2, 81.96), (8.6, 7.2, 81.96), (8.6, 13.6, 81.96), (1.6, 13.6, 81.96), GREEN)
    m.quad((12.4, 7.6, 81.96), (16.2, 7.6, 81.96), (16.2, 14.6, 81.96), (12.4, 14.6, 81.96), GREEN)
    m.quad((-21, 10, 81.55), (-6, 10, 81.55), (-6, 15.4, 81.55), (-21, 15.4, 81.55), GROOVE)
    if m.detail:
        for i in range(16):
            m.box(-20.5+i*.95, 12.7, 81.56, .16, 5.4, .22, FRAME, bottom=False)
        for wall in m.walls(block(-24.6, 3.9, 24.1, BACK)):
            for j in range(round(wall.length/1.5)+1):
                wall.panel(min(max(j*1.5, .05), wall.length-.05), 76, .1, 5.5, VENT, .05)
            wall.panel(wall.length/2, 81.2, wall.length, .3, SOFFIT, .09)
        # Terrace furniture stays below the parapets.
        for x, y in ((17, -6), (22, -7), (28, -5.5), (32, -1), (29, 6), (33, 11)):
            m.box(x, y, 70.8, 1.9, .9, .74, metal("d8d4c8"), bottom=False)
        for x in (10, 13.5):
            m.box(x, -13, 50.3, 1.8, .9, .74, metal("d8d4c8"), bottom=False)
        for x in (-16, -12.3):
            m.box(x, -13.2, 35.4, 1.8, .9, .74, metal("d8d4c8"), bottom=False)
    for a, b, z in (((-18, FRONT+.3), (-9.4, FRONT+.3), 35.4), ((7.7, FRONT+.1), (16.8, FRONT+.1), 50.3),
                    ((-9, FRONT+.2), (-3, FRONT+.2), 62.4), ((0, FRONT+.3), (7.7, FRONT+.3), 40.5)):
        parapet(m, a, b, z, 1.05, CANOPY, .08)


def street_level(m):
    # Double-height lobby behind the overhang.
    lobby = block(-38.4, -12.4, 37.3, BACK-.6)
    m.prism(lobby, 0, 10.2, GROOVE, cap=False)
    front = m.wall((-38.4, -12.4), (37.3, -12.4))
    n = 25
    w = front.length/n
    for j in range(n):
        for z, h in ((.35, 4.5), (5.7, 4.1)):
            busy = 9 <= j <= 14 and j != 12 or hashed(71, j//2, z) < .45
            front.panel((j+.5)*w, z, w-.18, h, window("6d6f68") if busy else SKY, .06)
        if m.detail:
            front.panel(j*w+.06, 0, .12, 10.2, FRAME, .12)
    front.panel(front.length/2, 4.95, front.length, .6, GROOVE, .15)
    for x in range(-36, 38, 9):
        if not 6 < x < 19:
            m.column(x, -13.6, 0, .42, 10.2, SOFFIT, 8, cap=False)
    m.prism(block(8.4, -16.2, 18.2, -12.4), 0, 17.7, glass("5f8f86"), cap=DECK)
    for x0, y0, x1, y1 in ((8.4, -16.2, 18.2, -16.2), (18.2, -16.2, 18.2, -15.4), (8.4, -15.3, 8.4, -16.2)):
        wall = m.wall((x0, y0), (x1, y1))
        k = max(1, round(wall.length/2.45))
        for i, z in enumerate((.5, 6.3, 12.1)):
            for j in range(k):
                if wall.length > 2 and hashed(83, i, j) < .5:
                    wall.panel((j+.5)*wall.length/k, z, wall.length/k-.2, 4.9, washed("7fb594"), .05)
            wall.panel(wall.length/2, z+4.95, wall.length, .3, FRAME, .1)
        if m.detail:
            for j in range(k+1):
                wall.panel(min(max(j*wall.length/k, .06), wall.length-.06), 0, .12, 17.7, FRAME, .11)

    # Stone shops with planted roofs wrap the Blanchard corner.
    shops = [(-42.2, -7), (-40.2, -7), (-40.2, -17.6), (-27, -17.6), (-27, -12.4), (-38.4, -12.4), (-38.4, 15.8), (-42.2, 15.8)]
    m.prism(shops, 0, 4.3, STONE, cap=GREEN)
    for wall in (m.wall((-40.2, -17.6), (-27, -17.6)), m.wall((-42.2, 15.8), (-42.2, -7))):
        k = round((wall.length-2)/2.8)
        for j in range(k):
            s = 1+(j+.5)*(wall.length-2)/k
            wall.panel(s, .3, 2.4, 2.75, window("596a70") if hashed(91, k, j) < .5 else SKY, .05)
        wall.panel(wall.length/2, 3.95, wall.length, .35, SOFFIT, .07)
    m.box(-33.6, -17.95, 3.3, 13, 1.5, .14, CANOPY)
    m.box(-15, -15.6, 4.8, 10.6, 5.4, .2, CANOPY)
    m.box(32.2, -15.6, 3.7, 10.4, 5.2, .2, CANOPY)

    # Planters and benches between the canopies.
    m.box(-1.4, -16.3, 0, 13.4, 1.7, .55, STONE, top=GREEN, bottom=False)
    if m.detail:
        for x in (-8.4, -4, .4, 4.8):
            m.box(x, -17.8, .38, 2.1, .5, .1, "a8743f")
            for d in (-.7, .7):
                m.box(x+d, -17.8, 0, .12, .42, .38, metal("d6a52c"), bottom=False)
        for x in (-17.5, -15.9, -14.3, -12.7):
            front.panel(x+38.4, .15, 1.25, 2.6, metal("c3c8ca"), .16)
            front.panel(x+38.4, .3, .95, 2.3, SKY, .18)
    for x in (-15, 0, 24, 32):
        m.light(x, -14.4, 4.4, 6.5, "ffd9a6")


def wing(m):
    """The low daycare wing on the Bell Street corner."""
    plan = block(37.7, FRONT, 63.1, BACK)
    m.prism(plan, 0, 14.4, NAVY, cap=DECK)
    for i, wall in enumerate(m.walls(plan)[:3]):
        k = round(wall.length/3.1)
        w = wall.length/k
        for f, (z, h) in enumerate(((.4, 3.9), (5.4, 3.3), (9.9, 3.2))):
            for j in range(k):
                on = hashed(101, i, f, j//2) < .32
                wall.panel((j+.5)*w, z, w-.2, h, window(ROOMS[(j+f) % 3]) if on else SKY, .05)
            if m.detail:
                wall.panel(wall.length/2, z+h+.12, wall.length, .22, FRAME, .09)
        if m.detail:
            for j in range(k+1):
                wall.panel(min(max(j*w, .06), wall.length-.06), 0, .12, 14.4, FRAME, .1)
        wall.box(wall.length/2, 14.4, wall.length, .3, .7, SOFFIT, -.15)
    m.box(49.6, -16.8, 3.8, 11.2, 2.9, .2, CANOPY)
    # Stepped rooftop room and planted play terrace.
    m.box(56.9, 5.2, 14.4, 6.6, 10.6, 5.8, metal("bfc4c1"), top=RIM, bottom=False)
    m.quad((54.7, 1.1, 20.26), (59.1, 1.1, 20.26), (59.1, 9.3, 20.26), (54.7, 9.3, 20.26), GREEN)
    m.box(61.2, 8.4, 14.4, 2, 7.4, 3.5, metal("bfc4c1"), top=GREEN, bottom=False)
    m.quad((41, -12.6, 14.47), (51.5, -12.6, 14.47), (51.5, -3, 14.47), (41, -3, 14.47), GREEN)
    if m.detail:
        for x, y in ((42, 3), (46, 5), (49, 1), (55, -9), (58.5, -6)):
            m.column(x, y, 14.4, .9, .5, STONE, 8, cap=GREEN)


def build(m):
    street_level(m)
    wing(m)
    tower(m)
    roofs(m)
