"""The Galleria: granite atrium portal on 57th Street, brown banded tower behind.

Local south is 57th Street, local north is 58th Street.
"""
from art import glass, metal, warm, water, window

PLACE = dict(name="The Galleria", at=[-73.9697572, 40.7617109], angle=-29,
             group="building", view=[0, 2, 88, 17.45, 60, 12], detail=105,
             replace=[[1.7, 0, 16, 58], [-1.65, 15.7, 33, 20]])

granite, soffit, joint = "aaa49c", "8b847d", "837d76"
brick, panel, frame = "594840", "8f8077", metal("3b3432")
slab, under = "b3a596", "5a4f49"
deck, tile, hedge = "c6b6a3", "a5775f", "5d7752"
pane = glass("6f8790")
tints = [glass(c) for c in ("8ba0a5", "5a707a", "9aa9a8")]
ribbon = glass("39434a")
sky = glass("64808a")
rooms = [window("a39a83"), window("899295")]

TOP = 153
FLATS = 41                       # first apartment floor, above the plant level
STOREY = (TOP-FLATS)/38


def runs(pattern):
    """Consecutive glazed bays become one vertical strip."""
    start = None
    for i, c in enumerate(pattern+"P"):
        if c == "W" and start is None:
            start = i
        elif c != "W" and start is not None:
            yield start, i
            start = None


def skin(m, wall, pattern, z, top, rows, seed, band=.95, edge=brick, chance=11):
    """Stacked windows and taupe panels behind continuous brick floor bands."""
    w, n = wall.length, len(pattern)
    step, rise = w/n, (top-z)/rows
    for a, b in runs(pattern):
        wall.panel((a+b)*step/2, z, (b-a)*step-.16, top-z, pane, .06)
    for i in range(rows):
        level = z+i*rise
        wall.panel(w/2, level, w, band, edge, .22)
        for j, c in enumerate(pattern):
            if c != "W":
                continue
            k = (i*37 + j*71 + seed*17 + i*j*3 + i*i*7) % 101
            if k < chance:
                wall.panel((j+.5)*step, level+band, step-.2, rise-band, rooms[k % 2], .11)
            elif m.detail and k < 42:
                wall.panel((j+.5)*step, level+band, step-.2, rise-band, tints[k % 3], .11)
        if m.detail:
            wall.panel(w/2, level+band+(rise-band)*.3, w, .07, frame, .165)
    if m.detail:
        for j in range(n+1):
            wall.panel(min(max(j*step, .06), w-.06), z, .12, top-z, frame, .165)


def across(m, x0, x1, a, b, paint):
    """A surface facing south, from its lower edge a=(y,z) to its upper edge b."""
    m.quad((x0, *a), (x1, *a), (x1, *b), (x0, *b), paint)


def ribs(m, x0, x1, a, b, n, paint, r=.07):
    for i in range(n+1):
        x = x0+(x1-x0)*i/n
        m.beam((x, a[0], a[1]+.05), (x, b[0], b[1]+.05), r, paint, 4)


def rail(m, path, z):
    for a, b in zip(path, path[1:]):
        m.wall(a, b).panel(m.wall(a, b).length/2, z, m.wall(a, b).length, .95, glass("9db0b2"), 0)
        m.wall(b, a).panel(m.wall(a, b).length/2, z, m.wall(a, b).length, .95, glass("9db0b2"), .03)
        m.beam((*a, z+1), (*b, z+1), .05, frame, 4)


def portal(m):
    # Granite frame, one bay wide across the entire frontage. The cheeks splay inward.
    m.prism([(-7.5, -34.4), (-5.9, -34.4), (-4.9, -26.4), (-7.5, -26.4)], 0, 18.4, granite)
    m.prism([(9.3, -34.4), (10.9, -34.4), (10.9, -26.4), (8.3, -26.4)], 0, 18.4, granite)
    m.box(1.7, -15, 0, 18.4, 22.8, 18.4, granite, top=deck, bottom=False)
    l, r = -5.9, 9.3
    m.quad((l, -34.4, 18.4), (r, -34.4, 18.4), (r, -26.4, 18.4), (l, -26.4, 18.4), deck)
    across(m, l, r, (-34.4, 17.1), (-34.4, 18.4), granite)
    across(m, l, r, (-34.05, 14.9), (-34.05, 17.1), frame)
    across(m, l, r, (-34.4, 12.7), (-34.4, 14.9), granite)
    m.quad((l, -34.4, 14.9), (r, -34.4, 14.9), (r, -34.05, 14.9), (l, -34.05, 14.9), granite)
    # Three ribbons of offices step back between the 45 degree soffits.
    y, z = -34.25, 12.7
    for drop, slope in ((1.35, 3.0), (1.0, 2.6), (.8, 0)):
        across(m, l, r, (y, z-drop), (y, z), ribbon)
        z -= drop
        if slope:
            across(m, l, r, (y+slope, z-slope), (y, z), soffit)
            y, z = y+slope, z-slope
    m.quad((l, -26.3, z), (r, -26.3, z), (r, y, z), (l, y, z), soffit)
    for i, tone in ((2, 0), (3, 0), (7, 1)):
        across(m, l+(i+.06)*(r-l)/9, l+(i+.94)*(r-l)/9, (-34.28, 11.45), (-34.28, 12.6), rooms[tone])
    back = m.wall((-4.9, -26.4), (8.3, -26.4))
    back.panel(6.6, .9, 13.2, z-.9, ribbon, .05)
    for s in (1.7, 4.1, 9.4, 11.6):
        back.panel(s, 1.1, 1.6, 2, warm("b58a5c"), .1)
    # The angled greenhouse divides the lobby stairs from the way down to the atrium.
    m.prism([(.2, -31.4), (3.2, -31.4), (3.2, -28.2), (.2, -28.2)], 0, 5.2, sky,
            roof=[(.8, -29.8), (2.6, -29.8), (2.6, -28.2), (.8, -28.2)])
    for x in (-4, 7.4):
        m.box(x, -32.6, 3.2, 3.4, 6.8, .45, metal("4c403a"))
        if m.detail:
            for q in (-1.5, 1.5):
                m.box(x+q, -35.6, 0, .22, .22, 3.2, frame)
    m.light(1.7, -30, 3.4, 9, "ffd9a0")
    if m.detail:
        for i in range(6):
            m.box(6.0, -27.0-i*.42, 0, 4.2, .42, 1.05-i*.17, "bdb5aa", bottom=False)
        for i in range(9):
            across(m, l, r, (-34.12, 15.02+i*.23), (-34.12, 15.12+i*.23), "6d6863")
        front = m.wall((-7.5, -34.4), (10.9, -34.4))
        for i in range(1, 7):
            for s in (.8, 17.6):
                front.panel(s, i*2.6, 1.6, .06, joint, .03)
        for i in range(1, 9):
            x = l+(r-l)*i/9
            across(m, x-.03, x+.03, (-34.43, 12.7), (-34.43, 14.9), joint)
            across(m, x-.03, x+.03, (-31.4, 8.4), (-34.2, 11.2), joint)
            across(m, x-.03, x+.03, (-28.8, 4.8), (-31.2, 7.2), joint)
        for i in range(10):
            x = l+(r-l)*i/9
            across(m, x-.05, x+.05, (-34.3, 11.35), (-34.3, 12.7), frame)
        for y, z, q in ((-32.75, 9.75, .24), (-29.95, 5.95, .6)):
            across(m, l+q, r-q, (y-.03, z-.03), (y+.03, z-.09), joint)
        side = m.wall((10.9, -34.4), (10.9, -10.4))
        for i in range(1, 7):
            side.panel(12, i*2.6, 24, .06, joint, .03)
        for s in (4.8, 9.6, 14.4, 19.2):
            side.panel(s, 0, .06, 18.4, joint, .03)
        for i in range(4):
            m.beam((.25+i*.967, -31.42, 0), (.83+i*.58, -29.82, 5.22), .05, frame, 4)


def terrace(m):
    # A glazed storey and roof garden are set back over the eastern two thirds.
    x0, x1, y0, y1 = -1.4, 10.9, -31, -13.6
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 18.4, 25.4, brick, cap=tile)
    for i, wall in enumerate(m.walls(ring)):
        w = wall.length
        wall.panel(w/2, 24.3, w, 1.1, granite, .1)
        if i != 2:
            wall.panel(w/2, 20.6, w-.5, 3.2, ribbon, .07)
            if m.detail:
                for j in range(1, int(w/1.8)):
                    wall.panel(j*1.8, 20.6, .1, 3.2, frame, .12)
    across(m, x0, x1, (-33.7, 18.45), (y0-.12, 22.4), sky)
    for x, flip in ((x0, 0), (x1, 1)):
        a, b, c = (x, -33.7, 18.45), (x, y0, 18.45), (x, y0, 22.4)
        m.tri(*((a, b, c) if flip else (a, c, b)), sky)
    m.box(9.5, -10.9, 18.4, 2.8, 5.4, 7, brick, top=deck, bottom=False)
    # The central atrium skylight tilts up from the podium to the tower.
    low, high = (-13.6, 18.4), (-3.7, 28)
    across(m, -7.5, 8.1, low, high, sky)
    m.tri((-7.5, *low), (-7.5, *high), (-7.5, -3.7, 18.4), granite)
    m.tri((8.1, *low), (8.1, -3.7, 18.4), (8.1, *high), granite)
    m.box(1.75, -2.6, 27.4, 9.5, 2.2, .6, slab, bottom=False)
    if m.detail:
        ribs(m, -7.4, 8, low, high, 10, frame, .06)
        for i in range(1, 6):
            y, z = (p+(q-p)*i/6 for p, q in zip(low, high))
            m.beam((-7.4, y, z+.05), (8, y, z+.05), .05, frame, 4)
        ribs(m, x0+.1, x1-.1, (-33.7, 18.45), (y0-.12, 22.4), 9, frame, .05)
        rail(m, [(x0+.2, y1), (x0+.2, y0+.2), (x1-.2, y0+.2), (x1-.2, y1)], 25.4)
        for x in (5.4, 10.4):
            for y in (-30, -23, -16):
                m.box(x, y, 25.4, .16, .16, 2.5, frame)
        for i in range(15):
            m.box(7.9, -30.2+i, 27.9, 5.8, .12, .14, frame)
        for x, y, w, d in ((.2, -22, .9, 13), (3.6, -30, 6, .9)):
            m.box(x, y, 25.4, w, d, .55, brick)
            m.box(x, y, 25.95, w-.15, d-.15, .6, hedge, bottom=False)


def tower(m):
    plan = [(-7.5, -3.6), (-3, -3.6), (-3, -1.5), (6.5, -1.5),
            (6.5, -3.6), (10.9, -3.6), (10.9, 5.1), (15.3, 5.1),
            (15.3, 26.35), (-18.6, 26.35), (-18.6, 5.1), (-7.5, 5.1)]
    m.prism(plan, 0, TOP, panel, cap=deck)
    patterns = {0: "WWP", 2: "WWWWWW", 4: "PWW", 5: "PWWWP", 6: "WWP",
                7: "PWWPWWPWWPPWWP", 8: "PWWPWWPWWPPWWPWWPWWP",
                9: "PWWPPWWPWWPWWP", 10: "PWWPWWP", 11: "PWWWP"}
    for side, wall in enumerate(m.walls(plan)):
        if side not in patterns:
            continue
        w = wall.length
        skin(m, wall, patterns[side], FLATS, TOP, 38, side)
        low = {0: 28, 2: 28, 4: 28, 5: 25.5, 6: 25.5, 7: 25.5}.get(side, 5.5)
        skin(m, wall, patterns[side], low, 37.5, round((37.5-low)/4), side+5, 1.15)
        # Plant floor over the offices, marked by dark louvres.
        wall.panel(w/2, 37.5, w, 3.5, brick, .22)
        wall.panel(w/2, 38.2, w-.8, 1.9, frame, .27)
        if m.detail:
            for i in range(6):
                wall.panel(w/2, 38.35+i*.3, w-.8, .1, "75655c", .31)
        wall.panel(w/2, TOP-.45, w, .75, slab, .28)
    # 58th Street shops, the north door of the arcade and the garage.
    street = m.wall((15.3, 26.35), (-18.6, 26.35))
    street.panel(street.length/2, 0, street.length, 5.5, granite, .24)
    for i, (s, w) in enumerate(((3.1, 4.4), (8.6, 4.4), (14.1, 4.4), (24.8, 4.4), (30.6, 4.8))):
        street.panel(s, .5 if i < 4 else 0, w, 3.4, ribbon if i < 4 else frame, .3)
        if i in (1, 3):
            street.panel(s-1, .6, 1.8, 2.7, warm("b58a5c"), .34)
        if m.detail and i < 4:
            for q in (-.75, .75):
                street.panel(s+q, .5, .1, 3.4, frame, .37)
    street.panel(19.4, 0, 4.4, 4.3, ribbon, .3)
    street.panel(19.4, .1, 2, 2.8, warm("c09a6c"), .34)
    street.box(19.4, 3.3, 5, 1.6, .35, frame, .95)
    m.light(-4.1, 27.6, 3, 6, "ffd9a0")

    # Winter gardens on alternate floors stand 1.9 m proud of the stem.
    profile = [(-5.5, .7), (-5.5, 1.95), (-5.15, 2.55), (-4.4, 2.95), (-1.5, 3.25)]
    for i in range(19):
        z = FLATS+2*i*STOREY
        garden(m, z, profile, ("91a4a8", "a6b5b5", "b3bfbd", "7c8f94"))
        # A few are occupied after dark, one half at a time.
        if i*7 % 19 < 4:
            x = -.6 if i % 2 else 4.1
            across(m, x-2.2, x+2.2, (-5.53, z+.75), (-5.53, z+1.9), rooms[i % 2])
        if m.detail:
            m.box(1.75, -5.54, z+1.36, 9.5, .12, .10, slab)
            for x in (-2.9, -.57, 1.75, 4.07, 6.4):
                m.box(x, -5.54, z+.7, .08, .12, 1.25, slab, bottom=False)


def garden(m, z, profile, tones):
    """A dark slab carrying a glass room with a rounded roof and glazed ends."""
    m.box(1.75, -3.5, z, 9.6, 4.1, .7, brick, bottom=False)
    m.quad((-3.05, -1.5, z), (6.55, -1.5, z), (6.55, -5.55, z), (-3.05, -5.55, z), under)
    for tone, a, b in zip(tones, profile, profile[1:]):
        across(m, -2.99, 6.49, (a[0], z+a[1]), (b[0], z+b[1]), glass(tone))
    foot = profile[-1][0], profile[0][1]
    for a, b in zip(profile, profile[1:]):
        for x, tri in ((-2.99, (foot, a, b)), (6.49, (foot, b, a))):
            m.tri(*((x, y, z+h) for y, h in tri), glass(tones[0]))


def stack(m, x0, x1, y0, y1, z, top, rows, sides, roof, seed):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, z, top, panel, cap=roof)
    for i, wall in enumerate(m.walls(ring)):
        if i in sides:
            n = max(3, round(wall.length/1.7))
            skin(m, wall, ("WWP"*n)[:n], z, top-.7, rows, seed+i, .7, slab, 8)
            wall.panel(wall.length/2, top-.7, wall.length, .7, slab, .24)


def penthouse(m):
    # Survey tiers: shoulders at 156 and 159.5, stem roof at 164, north bar at 167.5.
    stack(m, -7.5, 10.9, -3.6, 17.95, TOP, 156, 1, (0, 1, 3), deck, 2)
    stack(m, -5.9, 9.1, -3.6, 17.95, 156, 159.5, 1, (0, 1, 3), deck, 5)
    stack(m, -5, 8, -3.6, 17.95, 159.5, 164, 1, (0, 1, 3), "8b8580", 9)
    # The west nook steps out beside the stem, below a wider part of its roof.
    stack(m, -6.7, -5, 8.7, 17.95, 156, 164, 2, (0, 3), "8b8580", 7)
    m.box(-8.95, 16.05, TOP, 2.9, 3.8, 3, panel, top=deck, bottom=False)
    m.box(-8.1, 10.15, TOP, 1.2, 8, 3, panel, top=deck, bottom=False)
    # Ribbed glass curves up from the topmost winter garden.
    crest = [(-5.5, .7), (-5.5, 3.4), (-5.1, 5.1), (-4.4, 6.3), (-3.6, 6.9)]
    garden(m, TOP, crest, ("7f959b", "91a4a8", "a6b5b5", "b3bfbd"))
    stack(m, -9.4, 12.5, 17.95, 26.35, TOP, 167.5, 4, (0, 2), deck, 12)

    # Sloped glass closes the west end. The east end is an open concrete frame.
    m.box(-10.65, 22.15, TOP, 2.5, 8.4, 6, panel, top=False, bottom=False)
    a, b, c, d = (-11.9, 26.35, 159), (-11.9, 17.95, 159), (-9.4, 17.95, 167.3), (-9.4, 26.35, 167.3)
    m.quad(a, b, c, d, sky)
    m.tri(b, (-9.4, 17.95, 159), c, sky)
    m.tri(a, d, (-9.4, 26.35, 159), sky)
    m.box(13.9, 22.15, TOP, 2.8, 8.4, 4.4, panel, top=deck, bottom=False)
    m.box(13.95, 22.15, 156.7, 2.9, 8.6, .8, slab, top=deck)
    m.wall((12.5, 17.95), (12.5, 26.35)).panel(4.2, 157.5, 8.4, 8.6, "4f4540", .05)
    for y in (18.35, 25.95):
        m.box(14.9, y, 157.5, .75, .75, 8.6, slab, bottom=False)
        m.box(13.95, y, 166.1, 2.9, .8, 1.4, slab)
    m.box(15.0, 22.15, 166.1, .8, 6.8, 1.4, slab)

    # Stem roof: tiled terrace, pool and timber deck below a glazed lean-to.
    m.box(1.5, .75, 164, 11.4, 7.5, .16, tile, bottom=False)
    m.box(1.5, 5.8, 164, 7, 2.3, .3, slab, bottom=False)
    m.box(1.5, 5.8, 164.3, 6.4, 1.7, .05, water("4a8a86"), bottom=False)
    m.box(1.5, 9.7, 164, 7.4, 4.9, .22, "9a7455", bottom=False)
    across(m, -4.6, 7.6, (14.6, 164.05), (17.9, 167.2), sky)
    m.tri((-4.6, 14.6, 164.05), (-4.6, 17.9, 167.2), (-4.6, 17.9, 164.05), sky)
    m.tri((7.6, 14.6, 164.05), (7.6, 17.9, 164.05), (7.6, 17.9, 167.2), sky)
    for x, y in ((-3.9, 6.4), (7.05, 9.8)):
        m.box(x, y, 164, 1.6, 1.9, 2.3, slab, bottom=False)
    m.box(1.5, 18.9, 167.5, 13, 1.2, .7, "d6cfc4", bottom=False)

    # Planted terraces on both shoulders of the tower.
    beds = [(-18, 15.7, .8, 19.5), (-13.2, 5.75, 9.6, .8), (-15.2, 25.7, 4.6, .8),
            (14.7, 11.5, .8, 11.6), (12.6, 5.75, 3, .8), (1.5, 25.7, 17, .8)]
    for x, y, w, d in beds:
        z = 167.5 if x == 1.5 else TOP
        m.box(x, y, z, w, d, .5, "6d4a3b", bottom=False)
        m.box(x, y, z+.5, w-.14, d-.14, .6, hedge, bottom=False)
    if m.detail:
        for a, b in zip(crest, crest[1:]):
            ribs(m, -2.9, 6.4, (a[0], TOP+a[1]), (b[0], TOP+b[1]), 9, slab, .06)
        ribs(m, -4.5, 7.5, (14.6, 164.05), (17.9, 167.2), 11, slab)
        for i in range(8):
            y = 18.2+i*1.13
            m.beam((-11.9, y, 159.05), (-9.4, y, 167.35), .07, slab, 4)
            m.box(13.6, y, 166.9, 2.2, .22, .3, slab)
        for y in (12, 15, 18, 21):
            m.box(-14.6, y, TOP, 2.6, .8, .5, "6d4a3b", bottom=False)
            m.box(-14.6, y, TOP+.5, 2.4, .65, .4, hedge, bottom=False)
        for i in range(9):
            m.box(1.5, 7.6+i*.53, 164.22, 7.3, .06, .02, "7d5b42", bottom=False)
        for path, z in (([(-11.9, 26.3), (-18.55, 26.3), (-18.55, 5.15), (-7.5, 5.15)], TOP),
                        ([(10.9, 5.15), (15.25, 5.15), (15.25, 17.9)], TOP),
                        ([(-6.65, 17.9), (-6.65, 8.75), (-4.95, 8.75), (-4.95, -3.55), (7.95, -3.55), (7.95, 14.5)], 164),
                        ([(12.5, 26.3), (-9.4, 26.3)], 167.5)):
            rail(m, path, z)


def build(m):
    portal(m)
    terrace(m)
    tower(m)
    penthouse(m)
