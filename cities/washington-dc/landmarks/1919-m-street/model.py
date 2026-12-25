"""1919 M Street NW. Granite piers, paired bays and a flared corner cornice."""
from math import cos, pi, sin, tau
from art import ashlar, circle, clear_glass, glass, metal, rectangle, warm

PLACE = dict(
    name="1919 M Street",
    at=[-77.0444781, 38.9061034],
    angle=0,
    group="building",
    detail=58,
    replace=[[0.8, 1, 8, 8]],
    view=[-1, -4, 13, 18.25, 57, 38],
)

STONE = ashlar("cdbcb2")
SPANDREL = "a3a8b9"
STEEL = "a9afb9"
SILVER = "c3c7c9"
GRAVEL = "77716c"
CURB = "b9b1a4"
DARK = glass("34474f")
PANE = glass("4a6a69")
SHOP = glass("2f3d44")
ROOMS = [warm("5b5a4c"), warm("555850"), warm("625c4b")]

# Wall faces sit inside the surveyed roof line, which follows the cornice.
W, E, S, N = -22.15, 18.75, -34.7, 37.65
TOWER_S, TOWER_E, TOWER_N = -35.15, 19.05, -20.5
G, ROOF = 4.75, 27.34
FLOORS = 7
STOREY = (ROOF-.35-G)/FLOORS


def room(face, floor, bay):
    """A stable set of occupied rooms, shared by both detail levels."""
    n = (face*37+floor*53+bay*29+floor*bay*17+face*bay*7) % 23
    return ROOMS[n % 3] if n in (2, 5, 7, 11, 18, 21) else None


def windows(m, w, face, start, end, count, slim=(), lights=3, floors=FLOORS):
    """Seven rows of wide panes between continuous spandrel bands."""
    step = (end-start)/count
    size = step-1.0
    for f in range(floors):
        z = G+STOREY*f+.72
        h = STOREY-.98
        if not m.detail:
            w.panel((start+end)/2, z, end-start-.8, h, DARK, .05)
        for k in range(count):
            s = start+step*(k+.5)
            tint = room(face, f, k)
            # Only one light of an occupied bay glows, at either distance.
            lit_at = s+size*((k+f) % lights-(lights-1)/2)/lights
            if tint:
                w.panel(lit_at, z+.09, size/lights, h-.09, tint, .13 if not m.detail else .075)
            if not m.detail:
                continue
            w.panel(s, z, size, h, PANE if (k+f) % 3 else DARK, .05)
            for j in range(1, lights):
                w.panel(s-size/2+size*j/lights, z, .1, h, STEEL, .1)
            w.panel(s, z+.62, size, .09, STEEL, .11)
        if m.detail:
            w.panel((start+end)/2, z-.2, end-start, .13, STEEL, .12)
    for k in slim:
        x, y = w.xy(start+step*k, .12)
        m.column(x, y, 0, .24, ROOF-1.3, STEEL, 8 if m.detail else 4, cap=False)
        if m.detail:
            # The pale top bracket reaches out to the cornice.
            m.beam((x, y, ROOF-3), w.pt(start+step*k, ROOF-.5, .75), .17, SILVER, 4)


def pier(m, w, s, width=1.35, depth=.42):
    w.box(s, -3, width, depth, ROOF-.45+3, STONE, depth/2)
    if m.detail:
        for f in range(FLOORS):
            w.panel(s, G+f*STOREY+.02, width, .055, "a79990", depth+.025)


def shopfront(m, w, start, end, count):
    step = (end-start)/count
    w.panel((start+end)/2, .45, end-start-.3, 3.35, SHOP, .05)
    for k in range(count):
        s = start+step*(k+.5)
        if k % 5 in (1, 3):
            w.panel(s, .6, step*.52, 2.35, ROOMS[k % 3], .09)
        if m.detail:
            for j in (-1, 0, 1):
                w.panel(s+j*step*.29, .45, .1, 3.35, STEEL, .13)
            w.panel(s, 3.02, step, .12, STEEL, .14)


def cornice(m, low, high, inner):
    """Canted metal eave. Matching rings put the outer lip on the roof line."""
    m.prism(low, ROOF-.42, ROOF+.62, STEEL, cap=False, roof=high)
    m.prism(high, ROOF+.62, ROOF+.86, SILVER)
    if m.detail:
        for a, b in inner:
            m.beam((*a, ROOF+.89), (*b, ROOF+.89), .045, "a89e92", 4)


def dish(m, x, y, z, r, yaw):
    """Shallow reflector on a stub mast, open toward the southern sky."""
    ux, uy, uz = cos(yaw)*.72, sin(yaw)*.72, .69
    vx, vy = -sin(yaw), cos(yaw)
    px, py, pz = -cos(yaw)*.69, -sin(yaw)*.69, .72
    m.column(x, y, ROOF, .11, z-ROOF, STEEL, 6)
    rim = []
    for i in range(12):
        a = tau*i/12
        rim.append((x+r*(cos(a)*vx+sin(a)*px)+ux*.45, y+r*(cos(a)*vy+sin(a)*py)+uy*.45,
                    z+r*sin(a)*pz+uz*.45))
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.tri((x, y, z), a, b, "e4e4df")
        m.tri((x-ux*.05, y-uy*.05, z-uz*.05), b, a, "b8bcba")
    m.beam((x, y, z), (x+ux*1.4, y+uy*1.4, z+uz*1.4), .05, STEEL, 4)


def penthouse(m):
    x0, x1, y0, y1 = -10.4, 7.6, -22.2, 25.6
    top = ROOF+5
    # An open well occupies the south-west part of the enclosure.
    a, b, c = 2.6, -21.3, -13.4
    shell = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(shell, ROOF, shell, top, "a99f96")
    well = [(x0+.5, b), (a, b), (a, c), (x0+.5, c)]
    m.cap(shell, top, "706a66", holes=[well[::-1]])
    m.sides(well[::-1], top-3.1, well[::-1], top, "8c8580")
    m.cap(well, top-3.1, "4d5051")
    for x, width, fans in ((-7.35, 3.1, 1), (-1.55, 5.9, 2)):
        m.box(x, -17.4, top-3.1, width, 5.6, 3.25, "b0b6b7", bottom=False)
        if m.detail:
            for k in range(fans):
                fx = x+(k-(fans-1)/2)*2.8
                m.column(fx, -17.4, top+.15, 1.22, .32, "8f999b", 14, cap="323c41")
                for j in range(3):
                    m.box(fx, -17.4, top+.49, 2.1, .2, .04, "a7b0b1", j*pi/3, bottom=False)
    if not m.detail:
        return
    for w in m.walls(shell):
        w.panel(w.length/2, top-.3, w.length, .3, STEEL, .06)
        for j in range(1, round(w.length/4)):
            w.panel(j*4, ROOF, .1, 4.7, "918880", .04)
    for x, y, s in ((-4.3, 21, 1.1), (1.5, 21, 1), (-5, 16.7, 1.8), (-.4, 13.8, 1.6), (-2.2, 8, 1.2)):
        m.box(x, y, top, s, s, .28, "c2c5c1", bottom=False)
    pipes = [(-9.6, 24.5), (3.8, 24.5), (3.8, -9.6), (6.2, -12.5), (6.2, -21)]
    m.rail([(*p, top+.22) for p in pipes], .15, SILVER, 4)
    m.rail([(3.8, -9.8, top+.22), (-6.5, -9.8, top+.22)], .15, SILVER, 4)
    for y in (6.6, 3.1, -1.8, -6.7):
        m.box(8.7, y, ROOF, 1.2, 1.5, 1.4, "c9ccc7", bottom=False)


def rooftop(m):
    penthouse(m)
    if m.detail:
        # Red braces carry a long antenna rail south of the plant enclosure.
        m.beam((-14.7, -24.1, ROOF+2.5), (12.2, -24.1, ROOF+2.5), .12, STEEL, 4)
        for x in (-7.2, -1, 5.4, 11):
            for sign in (-1, 1):
                m.beam((x-sign*1.5, -24.1, ROOF+2.5), (x+sign*1.5, -26.6, ROOF+.08), .1, "93564f", 4)
        for x, y in ((-15.3, -30.2), (13.2, -30.2), (-15.2, 32.5), (12, 32.5)):
            m.column(x, y, ROOF, .38, .8, "dddcd5", 8)
        # Pale paver path just inside the parapet.
        for x, y, w, d in ((-18.7, 1.2, .6, 65), (15.8, 1.2, .6, 65),
                           (-1.45, 33.4, 33.9, .6), (-1.45, -31.0, 33.9, .6)):
            m.quad(*[(*p, ROOF+.06) for p in rectangle(x, y, w, d)], CURB)
    dish(m, -13.3, -26.2, ROOF+1.6, 1.85, -1.9)
    dish(m, -2.6, -26.1, ROOF+1.6, 1.6, -.5)
    dish(m, 11.2, -25.2, ROOF+1.6, 1.8, -.1)


def canopy(m):
    """Clear entrance canopy on slim outriggers, below the central bays."""
    x0, x1, y0, y1 = -15.6, 12.2, -37.15, -34.95
    m.quad((x0, y0, 5.15), (x1, y0, 5.15), (x1, y1, 4.8), (x0, y1, 4.8), clear_glass("a9cdc4"))
    m.box((x0+x1)/2, y0, 5.03, x1-x0+1.2, .26, .3, SILVER)
    if m.detail:
        for i in range(6):
            x = x0+(x1-x0)*i/5
            m.beam((x, y1+.3, 4.72), (x, y0, 5.08), .1, SILVER, 4)


def build(m):
    # A recessed street level leaves a shaded arcade behind the piers.
    low = [(W+1.5, S+1), (E-.2, S+1), (E-.2, N-.3), (W+1.5, N-.3)]
    m.prism(low, -3, G, "8e8c90", cap=False)
    shell = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(shell, G-.45, ROOF, SPANDREL, GRAVEL, bottom=True)
    south, east, north, west = m.walls(shell)
    # Corner blocks project a little from the glazed M Street centre.
    sw = [(W-.04, TOWER_S), (-16.3, TOWER_S), (-16.3, S+.5), (W-.04, S+.5)]
    se = [(12.9, TOWER_S), (TOWER_E, TOWER_S), (TOWER_E, TOWER_N), (12.9, TOWER_N)]
    for ring in (sw, se):
        m.prism(ring, G-.45, ROOF-.05, SPANDREL, cap=False, bottom=True)
        foot = [(x*.98, y+.5) for x, y in ring]
        m.prism(foot, -3, G-.4, STONE, cap=False)
        corner = m.wall(*foot[:2])
        shopfront(m, corner, 1.1, corner.length-1.1, 1)

    # Twentieth Street: six double bays, each divided by one round column.
    windows(m, west, 3, .6, west.length-.5, 12, range(1, 12, 2))
    for k in range(7):
        pier(m, west, .7+(west.length-1.4)*k/6)
    # M Street: five narrow bays between the two stone-framed corners.
    a, b = -16.3-W, 12.9-W
    windows(m, south, 0, a, b, 5)
    for x in (-W-16.3, 12.9-W):
        pier(m, south, x, .8, .3)
    for k in range(1, 5):
        x, y = south.xy(a+(b-a)*k/5, .25)
        m.box(x, y, G, .28, .5, ROOF+1.6-G, SILVER, bottom=False)
        m.column(x, y, ROOF+1.6, .17, 7.6, SILVER, 6 if m.detail else 4, .045)
        pier_x = south.xy(a+(b-a)*k/5, .1)
        m.box(*pier_x, -3, .85, .8, G+3, STONE)
    for face, ring in ((4, sw), (5, se)):
        w = m.wall(*ring[:2])
        windows(m, w, face, .7, w.length-.7, 1, lights=3)
        for s in (.6, w.length-.6):
            pier(m, w, s, 1.2, .3)
    side = m.wall(se[1], se[2])
    windows(m, side, 6, .7, side.length-.5, 2)
    for s in (.6, side.length/2, side.length-.5):
        pier(m, side, s, 1.0, .25)
    # Alley sides keep the rhythm with shallower piers.
    start = TOWER_N-S
    windows(m, east, 1, start+.2, east.length-.5, 10)
    for k in range(6):
        pier(m, east, start+.6+(east.length-start-1.2)*k/5, 1.05, .2)
    windows(m, north, 2, .6, north.length-.6, 7)
    for k in range(8):
        pier(m, north, .6+(north.length-1.2)*k/7, 1.0, .2)

    base = m.walls(low)
    shopfront(m, base[0], 5.2, base[0].length-6, 5)
    shopfront(m, base[3], .8, base[3].length-.8, 12)
    # Central doors, left blank.
    m.box(-1.7, S+.55, 0, 4.3, .9, 4.2, metal("606974"), bottom=False)
    m.wall((-3.5, S+.05), (.1, S+.05)).panel(1.8, .15, 3, 3.1, warm("8f8065"), .07)
    m.light(-1.7, S-1.4, 3.8, 6, "ffd6a0")
    canopy(m)

    # Low service deck between the building and its shared alley.
    m.prism([(E-.1, -31.5), (25.12, -31.5), (25.17, 19.43), (21.5, 19.43),
             (21.5, 22.29), (E-.1, 22.3)], -3, 4.2, "a39e9a", "69686a")
    if m.detail:
        dock = m.wall((25.13, -31.5), (25.17, 19.43))
        for s in (7, 14, 32, 39):
            dock.panel(s, .1, 4.3, 3.1, "747b80", .05)

    # Plain metal parapet on the quieter sides, flared eaves at the corners.
    for x, y, w, d in ((E+.02, (TOWER_N+N)/2, .75, N-TOWER_N), ((E-15.4)/2, N, E+15.4, .7),
                       (-1.7, S, 29.2, .7)):
        m.box(x, y, ROOF-.25, w, d, .95, STEEL, top=SILVER)
    i = 1.75
    c = [(W, TOWER_S), (-16.2, TOWER_S), (-16.2, S+3.1), (-18.6, S+3.1), (-18.6, TOWER_S+i),
         (W+i, TOWER_S+i), (W+i, N-i), (-15.4, N-i), (-15.4, N), (W, N)]
    t = list(c)
    t[0], t[1], t[8], t[9] = (-23.48, -36.31), (-16.16, -36.31), (-15.36, 39.02), (-23.41, 39.03)
    cornice(m, c, t, [((-23.48, -36.31), (W+i, TOWER_S+i)), ((-23.41, 39.03), (W+i, N-i))])
    c = [(12.8, TOWER_S), (TOWER_E, TOWER_S), (TOWER_E, TOWER_N), (TOWER_E-i, TOWER_N),
         (TOWER_E-i, TOWER_S+i), (15.2, TOWER_S+i), (15.2, S+3.1), (12.8, S+3.1)]
    t = list(c)
    t[0], t[1], t[2] = (12.76, -36.27), (20.17, -36.28), (20.17, TOWER_N)
    cornice(m, c, t, [((20.17, -36.28), (TOWER_E-i, TOWER_S+i))])
    rooftop(m)
