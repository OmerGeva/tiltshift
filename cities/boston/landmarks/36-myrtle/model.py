"""36 Myrtle Street, a five-storey brick apartment house on Beacon Hill.

Local +Y faces Myrtle Street, and Z starts at the front doorstep. The hill
rises behind the door, so the side and rear walls are partly below grade.
"""
from art import brick, glass, metal, window, warm
from details import archway, lamp

PLACE = dict(
    name="36 Myrtle Street", group="building", angle=1.04,
    at=[-71.06584256, 42.35929014], anchor=[0, -9, 19.2],
    view=[-.4, -7, 7.6, 19.78, 51, 122], detail=70,
    # The first record is a plain extrusion of this house. A second survey
    # volume joins it to 28-34 Myrtle Street, so clip that one at the party wall.
    replace=[[0, -9.4, 5, 5]],
    buildingCut=[[-.09, -9.27, 9.82, 21.35]],
    clear=[[1.92, 1.04, 1, 1]],
)

BRICK = brick("cf8468")
SIDE = brick("c57f67")
SHAFT = brick("b88274")
WOOD = "805750"
WOOD_LIGHT = "93695f"
WOOD_DARK = "674641"
TERRA = "b0644f"
GRANITE = "a9a49c"
ROOF = "747a7e"
RIM = "91969a"
DARK = glass("405159")
ROOM = window("8f866f")

W, D, TOP = 4.52, 19.8, 16.12
STOREY, FIRST = 2.82, 4.32
PLAN = [(-W, -D), (W, -D), (W, 0), (-W, 0)]
SHAFT_PLAN = [(-.65, -14.35), (1.5, -14.35), (1.5, -8.65), (-.65, -8.65)]


def pane(seed):
    """A fixed, sparse pattern shared by both levels of detail."""
    return ROOM if (seed*37+seed//5*11) % 17 in (2, 7, 11) else DARK


def opening(w, s, z, width, h, seed, trim=WOOD_DARK, frame=.11, out=.03, sill=True):
    """One double-hung window. Far away only the glass remains."""
    if w.model.detail:
        w.panel(s, z-frame, width+2*frame, h+2*frame, trim, out)
        w.panel(s, z+h*.49, width, .065, trim, out+.07)
        if sill:
            w.box(s, z-frame-.08, width+.36, .17, .1, trim, .07)
    w.panel(s, z, width, h, pane(seed), out+.035)


def bay(side, k=1., grow=0.):
    """Canted plan of an oriel. K scales it towards its middle at the wall."""
    middle, flat, wide, out = 2.28, .92, 1.74, .8
    points = [(side*middle+(wide*k+grow), -.06), (side*middle+(flat*k+grow*.55), out*k+grow),
              (side*middle-(flat*k+grow*.55), out*k+grow), (side*middle-(wide*k+grow), -.06)]
    return points


def oriel(m, side):
    base = FIRST-.12
    m.prism(bay(side, .74), 3.58, base-.2, WOOD_DARK, cap=False, roof=bay(side, 1, .05), bottom=True)
    m.prism(bay(side, 1, .05), base-.2, base, WOOD, WOOD_LIGHT)
    m.prism(bay(side), base, 15.6, WOOD, cap=False)
    faces = m.walls(bay(side))[:3]
    for floor in range(4):
        z = FIRST+floor*STOREY
        for i, w in enumerate(faces):
            front = i == 1
            wide = 1.06 if front else .62
            mid = w.length/2
            seed = 3+floor*7+i+(16 if side > 0 else 0)
            opening(w, mid, z+.94, wide, 1.6, seed, sill=False, frame=.07)
            if not m.detail:
                continue
            # Raised panels below the sash and slender pilasters beside it.
            count = 2 if front else 1
            for j in range(count):
                w.panel(w.length*(j+.5)/count, z+.17, w.length/count-.25, .47, WOOD_LIGHT, .03)
            for j in (-1, 1):
                w.box(mid+j*(w.length/2-.13), z+.88, .13, .09, 1.7, WOOD_LIGHT, .03)
        if m.detail:
            m.prism(bay(side, 1, .09), z+.73, z+.86, WOOD, WOOD_LIGHT)
            m.prism(bay(side, 1, .07), z+2.63, z+2.72, WOOD, WOOD_LIGHT)


def entrance(m, w):
    s, spring, r = W, 2.05, .94
    if m.detail:
        for j in (-1, 1):
            w.box(s+j*(r+.21), 0, .42, .18, spring, BRICK, .07)
            w.box(s+j*(r+.21), spring-.27, .5, .28, .29, TERRA, .1)
        archway(w, s, spring, r, .42, .15, BRICK, BRICK, .16, 12)
        w.box(s, 0, 2.5, .72, .16, GRANITE, .25)
    else:
        w.arch(s, 0, 2.72, 3.41, TERRA, .06, 6)
    w.arch(s, .16, 2*r, spring+r-.16, WOOD_DARK, .09, 10 if m.detail else 6)
    w.panel(s, .16, .92, 2.04, "292d30", .12)
    w.panel(s, 2.29, 1.24, .31, warm("9d8d55"), .12)
    if m.detail:
        for j in (-1, 1):
            w.panel(s+j*.65, .85, .22, 1.3, glass("615242"), .12)
            w.panel(s+j*.65, .2, .22, .55, "8b4f35", .12)
        w.arch(s, 1.55, .62, .42, DARK, .14, 6)
        for z in (.35, 1.0):
            for j in (-1, 1):
                w.panel(s+j*.2, z, .27, .46, "3d4346", .14)


def street_front(m, w):
    entrance(m, w)
    for j in (-1, 1):
        centre = W+j*2.75
        if m.detail:
            w.panel(centre, .86, 2.0, 1.95, WOOD_DARK, .03)
        for k in (-1, 1):
            opening(w, centre+k*.47, .98, .76, 1.7, 41+3*j+k, sill=False, frame=.05, out=.045)
            if m.detail:
                w.box(centre+k*.47, .72, .72, .22, .17, "343b3b", .13)
    if m.detail:
        w.panel(W+2.95, .19, .92, .43, "777273", .03)
        for j in (-1, 1):
            w.box(W+j*2.98, -.4, 3.02, .1, .55, GRANITE, .04)
    for side in (-1, 1):
        oriel(m, side)
    # One cornice follows both bays and the brick recess between them.
    def line(e):
        half = [(.2-e*.4, .14+e), (1.24-e*.4, .84+e), (3.32+e*.4, .84+e), (4.3+e*.7, .1+e)]
        edge = [(min(x, W), y) for x, y in half]
        return [(-W, -.42), (W, -.42)] + edge[::-1] + [(-x, y) for x, y in edge]
    m.prism(line(.02), 15.52, 15.92, WOOD, cap=False)
    m.prism(line(.02), 15.92, 16.12, WOOD_DARK, cap=False, roof=line(.18))
    m.prism(line(.18), 16.12, 16.3, WOOD_LIGHT, ROOF)
    if m.detail:
        for w2 in m.walls(line(.02))[2:-1]:
            n = max(1, round(w2.length/.42))
            for i in range(n):
                w2.box(w2.length*(i+.5)/n, 15.7, .11, .13, .2, WOOD_LIGHT, .06)


def other_walls(m, walls):
    rear, _, _, west = walls
    for floor in range(5):
        z = 1.05 if not floor else FIRST+(floor-1)*STOREY+.9
        # Main rooms look over the playground. Lower rooms stop at the slope.
        for i, (s, width, h) in enumerate([(4.7, .92, 1.62), (7.4, .92, 1.62), (10., .62, 1.15),
                                           (12.2, .92, 1.62), (14.9, .92, 1.62), (17.6, .92, 1.62)]):
            if floor or s < 9:
                opening(west, s, z+(1.62-h), width, h, 61+floor*9+i*4)
        if floor:
            for j in (-1, 1):
                for k in (-1, 1):
                    opening(rear, W+j*2.35+k*.51, z, .88, 1.6, 127+floor*8+j*3+k)


def rooftop(m):
    # Stair head house, sheathed in dark roofing.
    m.box(.14, -18.12, TOP, 2.82, 3.25, 2.1, "887d76", top=False, bottom=False)
    m.box(.14, -18.12, TOP+2.1, 2.98, 3.41, .18, RIM, top=ROOF)
    # Low skylight beside the light shaft.
    m.box(.28, -6.05, TOP, 1.42, 1.9, .16, RIM, bottom=False, top=glass("cbd5d5"))
    # Condenser and small vents found in the roof survey and overhead photo.
    m.box(3.7, -17.75, TOP+.08, .85, .75, .68, "c4c7c4")
    m.box(-4.0, -17.15, TOP, .55, .9, .68, SIDE, bottom=False)
    m.box(-1.25, -8.35, TOP, .8, .55, 1.0, SIDE, bottom=False)
    m.column(-1.08, -8.35, TOP+1, .11, .52, "d6d3cb", 7 if m.detail else 5)
    if m.detail:
        m.column(-1.43, -8.35, TOP+1, .11, .42, "d6d3cb", 7)
        m.column(3.7, -17.75, TOP+.76, .28, .05, "535c60", 10)
        m.box(.14, -16.46, TOP+.08, .86, .07, 1.86, "55595a")
        for x in (-.07, .63):
            m.box(x, -6.05, TOP+.16, .05, 1.8, .04, RIM, bottom=False)


def build(m):
    # The light shaft is open to the paved court near street level.
    shell = m.walls(PLAN)
    for w, paint in zip(shell, (SIDE, SIDE, BRICK, SIDE)):
        m.quad(w.pt(0, -1.2), w.pt(w.length, -1.2), w.pt(w.length, TOP), w.pt(0, TOP), paint)
    m.cap(PLAN, TOP, ROOF, [SHAFT_PLAN[::-1]])
    well = SHAFT_PLAN[::-1]
    m.sides(well, 1.7, well, TOP, SHAFT)
    m.cap(SHAFT_PLAN, 1.7, "77736e")
    for i, w in enumerate(m.walls(well)):
        n = 2 if w.length > 3 else 1
        for floor in range(2, 5):
            for j in range(n):
                opening(w, w.length*(j+.5)/n, FIRST+(floor-1)*STOREY+.9, .8, 1.5,
                        171+i*5+floor*3+j, sill=False)
    # The curb around the shaft and the low roof edge catch the light.
    for w in m.walls(SHAFT_PLAN):
        w.box(w.length/2, TOP, w.length+.18, .16, .13, RIM, .08)
    for i in (0, 3):
        w = shell[i]
        w.box(w.length/2, TOP-.06, w.length, .24, .16, RIM, -.08)
    # Shared wall with 34 Myrtle Street. It closes the clipped survey volume.
    m.box(W+.18, -D/2-.1, -1.2, .36, D-.2, 18.86, SIDE, top=RIM, bottom=False)

    street_front(m, shell[2])
    other_walls(m, shell)
    rooftop(m)

    # Existing street lamp, set just inside the curb so it clears the oriel.
    if m.detail:
        lamp(m, 1.92, 1.33, 0, 4.1)
    else:
        m.column(1.92, 1.33, 0, .09, 3.7, "384a4c", 4)
        m.column(1.92, 1.33, 3.7, .2, .4, "fff0b4", 4)
        m.light(1.92, 1.33, 3.95, 8.4, "ffba63", True)
