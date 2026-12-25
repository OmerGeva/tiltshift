"""830 Brickell, an office tower beside the Metromover in Miami.

Local metres from the survey origin: +X east, +Y north, zero at street grade.
"""
from math import atan2, cos, sin
from art import (ashlar, clear_glass, edges, glass, metal, mirror, pavers, turf, warm,
                 washed)

# Wall lines measured from the laser survey.
EAST, UP = (6.78, -17.8), (.2295, .9733)       # southeast corner, bearing of the long wall
NORTH, ACROSS = (-10.6, 45.75), (.99917, .0408)  # northwest corner, bearing of the short wall
R = 5.9
LEAN = -.2316


def on_east(s, d=0):
    return EAST[0]+s*UP[0]-d*UP[1], EAST[1]+s*UP[1]+d*UP[0]


def on_north(t, d=0):
    return NORTH[0]+t*ACROSS[0]+d*ACROSS[1], NORTH[1]+t*ACROSS[1]-d*ACROSS[0]


def _centre():
    (x, y), (u, v) = on_east(0, R), on_north(0, R)
    det = UP[1]*ACROSS[0]-UP[0]*ACROSS[1]
    s = ((v-y)*ACROSS[0]-(u-x)*ACROSS[1])/det
    return x+s*UP[0], y+s*UP[1]


CX, CY = _centre()


def corner(d=0, n=8):
    """The round northeast corner, d metres inside the main wall."""
    a, b = atan2(-UP[0], UP[1]), atan2(ACROSS[0], -ACROSS[1])
    return [(CX+(R-d)*cos(a+(b-a)*i/n), CY+(R-d)*sin(a+(b-a)*i/n)) for i in range(n+1)]


SW_LOW, NW_LOW = (-18.5, -19.05), on_north(7.65)
CORE = [(-7.25, 27.7), (-14.35, -1.75)]
WEST = [(-9.7, 27.2), *CORE, (-19.7, -.2), (-24.4, -19.3)]
LOWER = [EAST, *corner(), NW_LOW, SW_LOW]
UPPER = [EAST, *corner(), NORTH, *WEST]
PODIUM = [on_east(-6.6), *corner(), (-17.3, 45.45), (-16, 35.5), (-16, 20.8), (-20.8, 20.5),
          (-21, 5.4), (-36, 5.2), (-35.9, -25.5)]
ANNEX = [(-32.1, -40.6), (-.5, -39.9), (2.5, -38.9), (4.7, -36.8), (6, -33.8), (7.9, -27.4),
         (6.6, -25.3), (5.2, -24.35), (-32.2, -25.4)]
WELL = [(1.7, 9.2), (10.6, 7.1), (5.7, -15), (-3.5, -12.9)]
STAIR = [(-6.3, 25.2), (1.6, 23.2), (-1.3, 11.6), (-8.9, 13.5)]

PLACE = dict(name="830 Brickell", at=[-80.1924, 25.7659], angle=0, group="building",
             view=[-2, 8, 100, 17.45, 58, -132], detail=80, anchor=[0, 12, 223],
             replace=[PODIUM, ANNEX],
             lot=dict(ground=[(-33.1, -41.6), (-.3, -40.9), (3.2, -39.8), (5.6, -37.4), (7, -34),
                              (8.9, -27.6), (6.6, -23.6), (21.4, 39.2), (20.4, 43.6), (17.2, 46.7),
                              (13.6, 47.8), (-18.3, 46.5), (-17, 35.5), (-17, 21.8), (-21.8, 21.5),
                              (-22, 6.4), (-37, 6.2), (-36.9, -26.5), (-33.2, -26.5)],
                      surface="plaza"))

# Floors land on a four metre module, which the mirror finish shares.
DECK, SOFFIT, FRAME, BAND, SKY = 35.2, 41, 44, 92.9, 100.7
CLUB, RAIL, PLANT, LIP, ROOF, TOP = 200.9, 203, 203.4, 213, 218, 219.2
CUT = 28.05                                   # end of the louvred plant wall

GLASS = mirror("4f88bd")
ROOM = warm("79a8cf")
DARK = glass("26313b")
SPANDREL = metal("8fb0ca")
MULLION = metal("4a6077")
LOUVRE = metal("9b9891")
LINE = metal("7d7b76")
WHITE = washed("e6e7e4")
PANEL = metal("b4b8ba")
WALL = ashlar("adb0b0")
SCREEN = metal("a6a8ae")
TILES = [metal(c) for c in ("c9cbd0", "8d8f97", "dcdde0", "777a83")]
MEMBRANE = "c4c8c8"
RAILING = clear_glass("a4c4c8")


def run(m, path):
    return [m.wall(a, b) for a, b in zip(path, path[1:])]


def skin(m, path, z, top, surface=GLASS):
    """Reflective glazing with floor bands and slender mullions."""
    walls = run(m, path)
    for w in walls:
        w.panel(w.length/2, z, w.length, top-z, surface, 0)
    # The same occupied rooms stay lit in both versions.
    for w in walls:
        n = max(1, round(w.length/3.04))
        for i in range(n):
            for f in range(int(z/4)+1, int(top/4)):
                seed = round(abs(w.a[0]*7+w.a[1]*13))
                if (i*71+f*113+(i*f % 17)*29+seed*31) % 211 < 15:
                    w.panel(w.length*(i+.5)/n, 4*f+.95, w.length/n*.88, 2.7, ROOM, .05)
    if not m.detail:
        return
    for w in walls:
        level = 4*(int(z/4)+1)
        while level < top-.5:
            w.panel(w.length/2, level-.09, w.length, .18, MULLION, .07)
            w.panel(w.length/2, level+.78, w.length, .1, SPANDREL, .06)
            level += 4
        n = max(1, round(w.length/1.52))
        for i in range(n):
            w.panel(w.length*(i+.5)/n if n > 1 else .06, z, .1, top-z, MULLION, .085)


def louvres(m, path, z, top, out=0, gap=.82, tint=LOUVRE, line=LINE):
    for w in run(m, path):
        w.panel(w.length/2, z, w.length, top-z, tint, out)
        if m.detail:
            n = round((top-z)/gap)
            for i in range(1, n):
                w.panel(w.length/2, z+(top-z)*i/n, w.length, .13, line, out+.05)


def band(m, path, z, top, tint, out):
    """A projecting closed course with its own top and underside."""
    for w in run(m, path):
        w.panel(w.length/2, z, w.length, top-z, tint, out)
        for h in (z, top):
            a, b, c, d = w.pt(0, h), w.pt(w.length, h), w.pt(w.length, h, out), w.pt(0, h, out)
            m.quad(*((d, c, b, a) if h == top else (a, b, c, d)), tint)


def lined(m, ring, z, tint, down=False):
    m.cap(ring[::-1] if down else ring, z, tint)


def street(m):
    """Recessed lobby, planters and the tubular canopy under the screen."""
    inside = [on_east(-6.6, .5), on_east(18, .5), on_east(18, 2.6), *corner(2.6, 5),
              on_north(2, 2.6), on_north(2, .4), (-17.3, 45.1)]
    for i, w in enumerate(run(m, inside)):
        lobby = 2 <= i <= 7
        w.panel(w.length/2, 0, w.length, 8.6, DARK if lobby else PANEL, 0)
        if lobby:
            n = max(1, round(w.length/3.1))
            for j in range(n):
                s = w.length*(j+.5)/n
                if (j*5+i*3) % 4 < 2:
                    w.panel(s, .3, w.length/n-.7, 4.1, warm("5a554c"), .06)
                if m.detail:
                    w.panel(w.length*j/n+.08, 0, .16, 8.6, PANEL, .1)
            if m.detail:
                w.panel(w.length/2, 4.7, w.length, .2, PANEL, .1)
    # Loading and plant doors toward the south end.
    w = m.wall(on_east(-6.6, .5), on_east(18, .5))
    for s, width in ((4.4, 5.8), (12.2, 6.2)):
        for z, h in ((.2, 3.5), (4.7, 3)):
            w.panel(s, z, width, h, metal("70747a"), .08)
            if m.detail:
                for k in range(1, 7):
                    w.panel(s, z+h*k/7, width, .12, metal("9a9ea3"), .13)
    lined(m, PODIUM, 8.6, PANEL, True)
    # Large round corner columns, then rectangular piers.
    for x, y in (on_east(54.3, 1.3), on_north(22.5, 1.3)):
        m.column(x, y, 0, 1.15, 8.6, PANEL, 14 if m.detail else 8, cap=False)
    for s in (24, 33, 42):
        m.box(*on_east(s, 1.1), 0, 1.1, 1.5, 8.6, PANEL, LEAN, top=False, bottom=False)
    for t in (9, 16):
        m.box(*on_north(t, 1.1), 0, 1.5, 1.1, 8.6, PANEL, .04, top=False, bottom=False)
    for s in (28.5, 37.5):
        m.box(*on_east(s, .75), 0, 1.3, 6.6, 1.05, WALL, LEAN, top=turf("69894e"), bottom=False)

    path = [(*on_east(13, .1), 7.2), (*on_east(15, -2.9), 7.2), (*on_east(26, -3.2), 7.2),
            (*on_east(35, -3.4), 5.4), *[(*p, 5.4) for p in corner(-3.4, 7)],
            (*on_north(8, -3), 5.4), (*on_north(6, .1), 5.4)]
    m.rail(path, .5, WHITE, 8 if m.detail else 5)
    for i in range(1, len(path)-1):
        x, y, z = path[i]
        a = path[i]
        if i < 4:
            b = (*on_east((x-EAST[0])*UP[0]+(y-EAST[1])*UP[1], .4), z)
        elif i > 11:
            b = (*on_north(8, .4), z)
        else:
            b = (*corner(.4, 7)[i-4], z)
        m.beam(a, b, .2, WHITE, 4)
        if m.detail:
            c = path[i+1]
            for k in (.3, .52, .74):       # sun slats follow the outer tube
                p = tuple(u+(v-u)*k for u, v in zip(a, b))
                if i < len(path)-2:
                    x, y, z = c
                    if i+1 < 4:
                        e = (*on_east((x-EAST[0])*UP[0]+(y-EAST[1])*UP[1], .4), z)
                    elif i+1 > 11:
                        e = (*on_north(8, .4), z)
                    else:
                        e = (*corner(.4, 7)[i-3], z)
                    m.beam(p, tuple(u+(v-u)*k for u, v in zip(c, e)), .08, WHITE, 4)
    for s in (22, 36, 50):
        m.light(*on_east(s, -.6), 4.6, 9, "ffd09a")
    m.light(*on_north(14, -.6), 4.6, 9, "ffd09a")


def podium(m):
    street(m)
    clad = [on_east(-6.6), *corner(), (-17.3, 45.45)]
    party = [*PODIUM[10:], PODIUM[0]]
    for w in run(m, party):
        w.panel(w.length/2, 0, w.length, DECK, WALL, 0)
    for k, w in enumerate(run(m, clad)):
        w.panel(w.length/2, 8.6, w.length, 24.4, SCREEN, 0)
        # Hinged metal tiles catch the wind. Original patches of tone, no copied pattern.
        n = max(1, round(w.length/1.05))
        step = 1 if m.detail else 5
        for i in range(0, n, step):
            for j in range(0, 12, 1 if m.detail else 3):
                v = (i*37+j*59+(i//3)*(j//2)*23+k*41) % 101
                if v < 43:
                    tall = 1.1+(v % 3)*.75
                    w.panel(w.length*(i+.5)/n, 8.9+j*1.98, min(.86*step, w.length*.9), tall, TILES[v % 4], .05)
        if m.detail:
            for j in range(1, 18):
                w.panel(w.length/2, 8.6+j*1.355, w.length, .09, LINE, .1)
    band(m, clad, 8.35, 8.75, WHITE, .35)
    louvres(m, clad, 33, DECK, .06, .4, metal("77766f"), metal("55544f"))
    louvres(m, [on_east(-6.6), on_east(CUT)], 28.5, 33.02, .14, .5, metal("77766f"), metal("55544f"))
    lined(m, PODIUM, DECK, pavers("b9b6ac"))
    for w in run(m, clad):
        w.panel(w.length/2, DECK, w.length, 1.25, RAILING, -.12)
        w.panel(w.length/2, DECK+1.22, w.length, .08, PANEL, -.08)
    # West roof garden.
    for x, y, w, d in ((-28.5, -4, 12, 13), (-28.5, -20.5, 12, 6)):
        m.box(x, y, DECK, w, d, .55, WALL, top=turf("6d8f52"), bottom=False)
    for x, y, h in ((-31, -1, 4), (-26, -6, 3.4), (-32, -8, 3.6), (-30, -20, 3.8), (-25, -21, 3.3)):
        m.tree(x, y, DECK+.5, h, "palm")

    # South annex, a lower roof with a stepped round corner.
    m.prism(ANNEX, 0, 14.7, SCREEN, pavers("a9aaa6"))
    upper = [(-32, -40.2), (-.6, -39.5), (-.6, -34), (5.3, -33.9), (5.9, -25.1), (-32, -25.5)]
    m.prism(upper, 14.7, 19.7, metal("8f9192"), MEMBRANE)
    for i, w in enumerate(m.walls(ANNEX)):
        if i < 5:
            w.panel(w.length/2, .3, w.length-.3, 4.6, metal("5e6266"), .06)
            w.panel(w.length/2, 14.5, w.length, .5, WHITE, .1)
            if m.detail:
                for j in range(1, 9):
                    w.panel(w.length/2, 5.2+j, w.length, .1, LINE, .07)
    n = 11 if m.detail else 4
    for i in range(n):
        m.box(-30.5+i*29/(n-1), -37, 19.7, .3, 6, 2.5, WHITE, bottom=False)
    m.box(-14, -30, 19.7, 17, 3, 1.9, PANEL, bottom=False)


def terrace(m):
    """Open deck below the glass. The south half is a storey taller."""
    core = [on_east(4, 7), on_east(52, 7), (4, 38), (-1.5, 38), (-14.8, -12)]
    m.prism(core, DECK, FRAME, DARK, cap=False)
    for s in (1, 10, 19):
        m.box(*on_east(s, 1.7), DECK, 2.4, 1.3, FRAME-DECK, PANEL, LEAN, top=False, bottom=False)
    for s in (29.5, 38.5, 47.5):
        m.box(*on_east(s, 1.7), DECK, 2.4, 1.3, SOFFIT-DECK, PANEL, LEAN, top=False, bottom=False)
    for x, y in (on_east(54.6, 1.8), on_north(22.4, 1.8)):
        m.column(x, y, DECK, .95, SOFFIT-DECK, PANEL, 12 if m.detail else 8, cap=False)
    for t in (9, 16):
        m.box(*on_north(t, 1.7), DECK, 1.3, 2.4, SOFFIT-DECK, PANEL, .04, top=False, bottom=False)
    for x in (-15.5, -7, 0):
        m.box(x, -17.2, DECK, 1.3, 2.2, FRAME-DECK, PANEL, .04, top=False, bottom=False)

    cut, back = on_east(CUT), (-9.4, 19.2)
    north = [cut, *corner(), NW_LOW, back]
    skin(m, north[:-1], SOFFIT, FRAME)
    m.wall(back, cut).panel(12, SOFFIT, 24, FRAME-SOFFIT, PANEL, 0)
    m.wall(NW_LOW, back).panel(m.wall(NW_LOW, back).length/2, SOFFIT, m.wall(NW_LOW, back).length, 3, PANEL, 0)
    lined(m, north, SOFFIT, "8b8d8c", True)
    # Portal frame around the south terrace, projecting over the west garden.
    hood = [on_east(-.8, -.8), on_east(CUT, -.8), on_east(CUT, .3), (-8.9, 19.1),
            (-13.8, -1.9), (-24.6, -1.9), (-25.6, -20.2)]
    m.prism(hood, 43.2, 44.6, WHITE, bottom=True)
    m.box(*on_east(CUT-.4, -.2), DECK+4.6, 1.2, .9, 3.5, WHITE, LEAN)
    for s in (8, 24, 40, 53):
        m.light(*on_east(s, 3.5), 38.5, 10, "ffd7a5")
    m.light(-9, -15, 38.5, 10, "ffd7a5")


def tower(m):
    skin(m, [SW_LOW, EAST, *corner(), NW_LOW], FRAME, BAND)
    w = m.wall(NW_LOW, SW_LOW)
    # Glass at each end of the west side, with the structural core between.
    ends = [NW_LOW, CORE[0], CORE[1], SW_LOW]
    skin(m, ends[:2], FRAME, 97)
    skin(m, ends[2:], FRAME, 97)
    core = m.wall(*CORE)
    core.panel(core.length/2, DECK, core.length, TOP-DECK, PANEL, 0)
    if m.detail:
        for i in range(1, 23):
            core.panel(core.length/2, DECK+i*8, core.length, .12, LINE, .06)
        for i in range(1, 5):
            core.panel(core.length*i/5, DECK, .1, TOP-DECK, LINE, .06)
        for i in range(9):
            core.panel(core.length*.32, 52+i*16, 1.1, 1.7, DARK, .08)
    # Mechanical belt.
    louvres(m, [SW_LOW, EAST, *corner(), NW_LOW], BAND, SKY, .1, .78)
    band(m, [SW_LOW, EAST, *corner(), NW_LOW], SKY-.12, SKY+.08, WHITE, .2)

    # Upper floors reach farther west on both sides of the core.
    south = [CORE[1], WEST[3], WEST[4], SW_LOW]
    north = [NW_LOW, NORTH, WEST[0], CORE[0]]
    for wing in (south, north):
        lined(m, wing, 97, "9b9e9f", True)
        band(m, wing, 96.9, 97.6, WHITE, .1)
        skin(m, wing, 97.6, SKY)
    skin(m, [NORTH, WEST[0], CORE[0]], SKY, ROOF)
    skin(m, [CORE[1], WEST[3], WEST[4]], SKY, LIP)
    skin(m, [on_east(CUT), *corner(), NORTH], SKY, RAIL)
    skin(m, [EAST, on_east(CUT)], SKY, PLANT)
    front = m.wall(WEST[4], EAST)
    half = front.xy(front.length*.54)
    skin(m, [WEST[4], half], SKY, LIP)
    skin(m, [half, EAST], SKY, PLANT)
    # A pale vertical fin and a shadow slot mark each west corner.
    for w, s, slot in ((front, .4, 1.6), (m.wall(corner()[-1], NORTH), None, None)):
        s = w.length-.4 if s is None else s
        slot = w.length-1.6 if slot is None else slot
        w.box(s, 96.9, 1, 1, TOP-96.9, WHITE, 0)
        w.panel(slot, SKY, 1.4, LIP-SKY, DARK, .11)
    return half


def crown(m, half):
    """Plant louvres to the south, a covered open terrace to the north."""
    cut, back = on_east(CUT), (-10.3, 15.04)
    louvres(m, [half, EAST, cut], PLANT, LIP+.02, .1, .9)
    louvres(m, [half, EAST, cut], LIP, TOP, .1, .9)
    # Closed club wall set back under the roof.
    club = [on_east(CUT, 5.5), on_east(50, 5.5), *corner(5.2, 4)[1:-1], on_north(17, 5.5),
            on_north(1.2, 5.5), (-8.7, 27.4), back]
    for i, w in enumerate(run(m, club[:-2])):
        w.panel(w.length/2, CLUB, w.length, LIP-CLUB+1.4, DARK, 0)
        n = max(1, round(w.length/3))
        for j in range(n):
            if (j*3+i) % 5 < 2:
                w.panel(w.length*(j+.5)/n, CLUB+.2, w.length/n-.5, 3.1, warm("41474b"), .06)
            if m.detail:
                w.panel(w.length*j/n+.06, CLUB, .14, LIP-CLUB+1.4, PANEL, .1)
        if m.detail:
            w.panel(w.length/2, 206.8, w.length, .5, WHITE, .12)
    end = m.wall(back, cut)
    end.panel(end.length/2, CLUB, end.length, LIP-CLUB+2, LOUVRE, 0)
    lined(m, [cut, *corner(), NORTH, WEST[0], CORE[0], back], CLUB, pavers("b3aea3"))
    # Deep canted soffit with a second pale lip, bounded by the roof edge.
    rim = [cut, *corner(), NORTH]
    lip = [on_east(CUT, 2.8), *corner(2.8), on_north(0, 2.8)]
    inner = [on_east(CUT, 5.4), *corner(5.4), on_north(0, 5.4)]
    for (a, b), (c, d), (e, f) in zip(zip(rim, rim[1:]), zip(lip, lip[1:]), zip(inner, inner[1:])):
        m.quad((*a, 215.4), (*c, LIP+.5), (*d, LIP+.5), (*b, 215.4), WHITE)
        m.quad((*c, LIP+.5), (*c, LIP-.2), (*d, LIP-.2), (*d, LIP+.5), PANEL)
        m.quad((*c, LIP-.2), (*e, LIP-.2), (*f, LIP-.2), (*d, LIP-.2), WHITE)
    for w in run(m, rim):
        w.panel(w.length/2, 215.4, w.length, TOP-215.4, WHITE, 0)
    for w in run(m, [CORE[1], WEST[3], WEST[4], half]):
        w.panel(w.length/2, LIP, w.length, TOP-LIP, WHITE, 0)
    for w in run(m, [NORTH, WEST[0], CORE[0]]):
        w.panel(w.length/2, ROOF, w.length, TOP-ROOF, WHITE, 0)
    for s in (33, 42, 51):
        m.light(*on_east(s, 3), 206, 11, "ffd19a")
    m.light(*on_north(8, 3), 206, 11, "ffd19a")
    m.light(*on_north(17, 3), 206, 11, "ffd19a")


def roof(m):
    m.cap(UPPER, ROOF, MEMBRANE, [WELL, STAIR])
    # Back of the parapet and its coping.
    inner = [on_east(.5, .5), *corner(.5), on_north(.5, .5), (-9.2, 27.65), (-6.75, 28.15),
             (-13.95, -2.35), (-19.3, -.75), (-23.8, -18.75)]
    for (a, b), (c, d) in zip(edges(UPPER), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), WHITE)
        m.quad((*d, ROOF), (*c, ROOF), (*c, TOP), (*d, TOP), PANEL)
    for ring, floor, tint in ((WELL, 209.7, "787c7d"), (STAIR, 213.2, "9d9f9d")):
        hole = ring if sum(a[0]*b[1]-a[1]*b[0] for a, b in edges(ring)) > 0 else ring[::-1]
        m.cap(hole, floor, tint)
        for a, b in edges(hole):
            m.quad((*b, floor), (*a, floor), (*a, ROOF), (*b, ROOF), PANEL)
    # Three cooling towers stand in the southeast well.
    for x, y in ((5.4, 3.5), (3.7, -3.8), (2, -10.6)):
        m.box(x, y, 209.7, 7.8, 5, 6.3, metal("a4a9aa"), LEAN, bottom=False)
        m.column(x, y, 216, 2.05, .45, metal("d5d8d7"), 16 if m.detail else 8, cap=glass("343b40"))
        if m.detail:
            for k in range(3):
                m.box(x, y, 216.5, 3.7, .42, .1, metal("dfe2e1"), k*1.047, bottom=False)
    for x, y, w, d in ((-5.4, 21.8, 3, 4), (-3.2, 15.6, 4.6, 3)):
        m.box(x, y, 213.2, w, d, 2.8, PANEL, LEAN, bottom=False)
    m.box(-1.75, -1.5, ROOF, 1.5, 7, 2.7, WHITE, LEAN, bottom=False)
    if m.detail:
        # Rails for the facade access equipment, and small roof units.
        for d in (2.2, 3.4):
            path = [on_east(30, d), *corner(d, 5), on_north(3, d)]
            m.rail([(*p, ROOF+.3) for p in path], .09, metal("e9ebea"), 4)
    for x, y in ((-19, -8), (-17, -14), (-12, -13), (-4, 33), (4, 31)):
        m.box(x, y, ROOF, 1.7, 1.3, .9, PANEL, LEAN, bottom=False)


def build(m):
    podium(m)
    terrace(m)
    crown(m, tower(m))
    roof(m)
