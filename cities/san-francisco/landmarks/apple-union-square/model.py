"""Apple Union Square and its Stockton Street plaza. Metres, see source.json.

+X runs east along Post Street and +Y north along Stockton Street. Z is
measured from the map's ground at the marker, 24.66 m above sea level.
"""
from art import clear_glass, glass, lit, metal, rectangle, washed, water

PLACE = {'name': 'Apple Union Square',
 'at': [-122.4071662, 37.7887481],
 'angle': 9,
 'group': 'building',
 'order': 84,
 'view': [0, -7, 5.5, 19.1, 57, -44],
 'detail': 62,
 'anchor': [1.5, -9, 13.5],
 'replace': [[[-16.5, -21], [17, -21], [17, 17], [-16.5, 17]]],
 'clear': [[-1.4, -2, 30.4, 40], [0, -25.5, 30, 7]],
 'cut': [[[-14.6, -22.1], [17.6, -22.1], [17.6, 3.5], [-14.6, 3.5]]]}

W, E, S, N = -14.6, 17.6, -22.1, 3.55   # roof edge
IW, IE, GS, GN = -13.75, 16.75, -19.75, 1.35   # glass line
ROOF, HEAD = 11.92, 10.85
STREET, UPPER, YARD = -.9, 3.27, 2.07   # floors and plaza
SLOT = (-6.85, -4.3)   # Stockton window, continued as a trough in the roof
BASE = -2.3

STEEL = "b1aea8"
PALE = "d2d0ca"
FRAME = metal("5d5c5a")
SOFFIT = "8b8a87"
JOINT = "7f7d79"
PANE = clear_glass("a9c3c4")
PANEL = glass("35414f")
CEILING = lit("e9e0cf")
TERRAZZO = washed("cdbfa8")
STONE = "d8d2c6"
CONCRETE = "bdb9b0"
OAK = "ad8658"
HEDGE = "557a3d"


def shell(m):
    """Thin-edged metal frame that tapers back to the glass on both fronts."""
    lo, hi = SLOT
    for x, ix, s in ((E, IE, 1), (W, IW, -1)):
        def face(px, a, b, z0, z1, paint, flip=1):
            p = [(px, a, z0), (px, b, z0), (px, b, z1), (px, a, z1)]
            m.quad(*(p if s*flip > 0 else p[::-1]), paint)
        runs = [(S, lo), (hi, N)] if s > 0 else [(S, N)]
        for a, b in runs:
            face(x, a, b, BASE, ROOF, STEEL)
        for a, b in ([(GS, lo), (hi, GN)] if s > 0 else [(GS, GN)]):
            face(ix, a, b, STREET, HEAD, washed("aba396"), -1)
        # Chamfered returns beside each front.
        for y, gy, front in ((S, GS, 1), (N, GN, -1)):
            tip = x-s*.22
            edge = [(x, y, BASE), (tip, y, BASE), (tip, y, ROOF-.3), (x, y, ROOF-.3)]
            cheek = [(tip, y, BASE), (ix, gy, BASE), (ix, gy, HEAD), (tip, y, ROOF-.3)]
            if s*front > 0:
                edge, cheek = edge[::-1], cheek[::-1]
            m.quad(*edge, PALE)
            m.quad(*cheek, STEEL)
    for y, gy, front in ((S, GS, 1), (N, GN, -1)):
        a, b = W, E
        fascia = [(a, y, ROOF-.3), (b, y, ROOF-.3), (b, y, ROOF), (a, y, ROOF)]
        under = [(IW, gy, HEAD), (IE, gy, HEAD), (E-.22, y, ROOF-.3), (W+.22, y, ROOF-.3)]
        if front < 0:
            fascia, under = fascia[::-1], under[::-1]
        m.quad(*fascia, PALE)
        m.quad(*under, SOFFIT)
    # The inset Stockton bay.
    m.quad((E-.3, lo, STREET), (E-.3, hi, STREET), (E-.3, hi, ROOF-.95), (E-.3, lo, ROOF-.95), PANE)
    m.quad((E-.3, lo, BASE), (E, lo, BASE), (E, lo, ROOF), (E-.3, lo, ROOF), STEEL)
    m.quad((E, hi, BASE), (E-.3, hi, BASE), (E-.3, hi, ROOF), (E, hi, ROOF), STEEL)
    m.box(E-.2, (lo+hi)/2, BASE, .4, hi-lo, STREET-BASE, FRAME)
    if m.detail:
        # Fine joints between the tall panels, with one horizontal break.
        for a, b, n in ((S, lo, 9), (hi, N, 5)):
            for i in range(1, n):
                m.box(E+.004, a+(b-a)*i/n, BASE, .03, .045, ROOF-BASE-.02, JOINT, bottom=False)
            m.box(E+.004, (a+b)/2, 5.6, .03, b-a, .045, JOINT)
        for i in range(1, 9):
            x = W+(E-W)*i/9
            for y in (S-.004, N+.004):
                m.box(x, y, ROOF-.3, .045, .03, .29, JOINT, bottom=False)


def roof(m):
    lo, hi = SLOT
    # Two solar fields, split by the glazed trough above the Stockton bay.
    south = (W+.55, S+.75, E-.6, lo-.12)
    north = (W+.55, hi+.12, E-.6, N-.75)
    for (x0, y0, x1, y1), a, b in ((south, S, lo), (north, hi, N)):
        field = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.cap([(W, a), (E, a), (E, b), (W, b)], ROOF, PALE, [field])
        m.cap(field, ROOF, PANEL)
    deep = ROOF-.95
    m.quad((W, lo, deep), (10, lo, deep), (10, hi, deep), (W, hi, deep), "4b555f")
    m.quad((10, lo, deep), (E-.3, lo, deep), (E-.3, hi, deep), (10, hi, deep), PANE)
    m.quad((E, lo, deep), (W, lo, deep), (W, lo, ROOF), (E, lo, ROOF), STEEL)
    m.quad((W, hi, deep), (E, hi, deep), (E, hi, ROOF), (W, hi, ROOF), STEEL)
    m.quad((W, lo, deep), (W, hi, deep), (W, hi, ROOF), (W, lo, ROOF), STEEL)
    # Flush pale hatches seen on the roof.
    for x, y, w, d in ((13.5, -12, 3.3, 1.8), (14.4, -16.4, 3.1, 1.8), (9.3, 1.5, 3.2, 1.5)):
        m.box(x, y, ROOF+.05, w, d, .1, "d9dbd8", bottom=False)
    if not m.detail:
        return
    top = ROOF
    for x0, y0, x1, y1 in (south, north):
        n = round((y1-y0)/1.62)
        for i in range(1, n):
            y = y0+(y1-y0)*i/n
            m.box((x0+x1)/2, y, top, x1-x0, .05, .018, "4d5a68", bottom=False)
    # A narrow light line follows the edge of the array.
    for y in (S+2.1, N-1.75):
        m.box(.4, y, top, 26.8, .09, .03, "8d969d", bottom=False)
    for a, b in ((S+2.1, lo-.3), (hi+.3, N-1.75)):
        m.box(13.8, (a+b)/2, top, .09, b-a, .03, "8d969d", bottom=False)
    # Shallow access well, then low equipment in the trough.
    m.box(-9, -2.1, top, 3, 1.7, .03, "252d36", bottom=False)
    for x in (-10.5, -7.5):
        m.box(x, -2.1, top, .1, 1.8, .07, PALE, bottom=False)
    for i in range(8):
        m.box(-11.5+2.8*i, sum(SLOT)/2, deep+.01, .1, hi-lo, .06, STEEL, bottom=False)


def front(m, y, sill, side):
    """Three tall panes, two 6.25 m sliding doors, then three more panes."""
    door, post = 6.25, .42
    mid = (IW+IE)/2
    a, b = mid-door-post, mid+door+post
    q = [(IW, y, sill), (IE, y, sill), (IE, y, HEAD), (IW, y, HEAD)]
    m.quad(*(q if side < 0 else q[::-1]), PANE)
    out = y+side*.12
    for x in (a+post/2, mid, b-post/2):
        m.box(x, out, sill, post, .42, HEAD-sill, FRAME)
    for x in (mid-door/2-post/4, mid+door/2+post/4):
        for z, h in ((sill, .62), (HEAD-.55, .55)):
            m.box(x, out, z, door-post/2, .24, h, FRAME)
        if m.detail:
            m.box(x, y+side*.04, sill+.6, .055, .07, HEAD-sill-1.1, FRAME)
    for x0, x1 in ((IW, a), (b, IE)):
        m.box((x0+x1)/2, y, HEAD-.16, x1-x0, .16, .16, FRAME)
        m.box((x0+x1)/2, y, sill, x1-x0, .16, .1, FRAME)
        if m.detail:
            for i in (1, 2):
                m.box(x0+(x1-x0)*i/3, y+side*.03, sill, .06, .08, HEAD-sill, FRAME)
    # Everyday doors sit at the far end of each front.
    if m.detail:
        for x in (IW+1.25, IE-1.25):
            for t in (-1.05, 0, 1.05):
                m.box(x+t, y+side*.1, sill, .08, .14, 2.95, STEEL)
            m.box(x, y+side*.12, sill+2.95, 2.3, .22, .14, STEEL)


def table(m, x, y, z, length=4.1, turn=False):
    w, d = (1.25, length) if turn else (length, 1.25)
    m.box(x, y, z+.8, w, d, .13, OAK)
    for i in (-1, 1):
        if turn:
            m.box(x, y+i*(d/2-.12), z, w, .2, .8, OAK, top=False, bottom=False)
        else:
            m.box(x+i*(w/2-.12), y, z, .2, d, .8, OAK, top=False, bottom=False)


def planter(m, x, y, z, height, r=.82):
    n = 14 if m.detail else 7
    m.lathe(x, y, [(r*.84, z), (r, z+.17), (r, z+.57), (r*.87, z+.71)], "ece9e2", n)
    m.column(x, y, z+.66, r*.87, .05, "5a5145", n)
    m.tree(x, y, z+.55, height, "ficus")


def ceiling(m, x0, x1, y0, y1, z0, z1, count):
    """Stretched luminous panels with dark service slots running north."""
    gap = .17
    m.quad((x0, y0, z0+.05), (x0, y1, z1+.05), (x1, y1, z1+.05), (x1, y0, z0+.05), "3b3a38")
    for i in range(count):
        a, b = (x0+(x1-x0)*(i+t)/count for t in (0, 1))
        m.quad((a+gap/2, y0, z0), (a+gap/2, y1, z1), (b-gap/2, y1, z1), (b-gap/2, y0, z0), CEILING)


def interior(m):
    m.cap(rectangle((W+E)/2, (GS+N)/2, E-W, N-GS), STREET, TERRAZZO)
    m.cap(rectangle((W+E)/2, (S+GS)/2, E-W, GS-S), STREET, "c9c5bc")
    # Riser under the slightly raised Post Street entrance.
    m.quad((W, S, BASE), (E, S, BASE), (E, S, STREET), (W, S, STREET), CONCRETE)
    # The upper floor reaches the plaza. Its south edge tapers to a blade.
    x0, x1, lip = -10.9, 13.9, -16.1
    m.cap([(x0, lip), (x1, lip), (x1, -10.6), (IE, -10.6), (IE, GN), (IW, GN), (IW, -10.6), (x0, -10.6)],
          UPPER, TERRAZZO)
    m.quad((x0, lip, UPPER-.22), (x1, lip, UPPER-.22), (x1, lip, UPPER), (x0, lip, UPPER), STEEL)
    m.quad((x0, -14.2, UPPER-.95), (x1, -14.2, UPPER-.95), (x1, lip, UPPER-.22), (x0, lip, UPPER-.22), STEEL)
    for x, s in ((x0, -1), (x1, 1)):
        p = [(x, lip, UPPER-.22), (x, -14.2, UPPER-.95), (x, -8.2, UPPER-.95), (x, -8.2, UPPER), (x, lip, UPPER)]
        for i in range(1, 4):
            t = (p[0], p[i], p[i+1])
            m.tri(*(t if s > 0 else t[::-1]), STEEL)
    ceiling(m, x0+.1, x1-.1, -14.1, -8.4, UPPER-.97, UPPER-1.0, 7)
    ceiling(m, IW+.4, IE-.4, GS+.35, -7.4, HEAD-.12, HEAD-.75, 9)
    ceiling(m, IW+.4, IE-.4, -3.9, GN-.35, HEAD-.75, HEAD-.12, 9)
    # Display wall below and the freestanding wall between both halves above.
    m.quad((IW, -8.2, STREET), (IE, -8.2, STREET), (IE, -8.2, UPPER), (IW, -8.2, UPPER), washed("aba08f"))
    m.box(1.5, -7.3, UPPER, 19.5, .7, HEAD-UPPER-.7, washed("b3a999"))
    for z, y in ((STREET, -8.3), (UPPER, -7.75)):
        m.box(1.5, y, z+.25, 17.4, .16, 2.05, OAK)
        for x in (-4.3, 1.5, 7.3):
            m.box(x, y-.11, z+.55, 3.4 if x == 1.5 else 2.2, .08, 1.45, washed("cfd3d2"))
    # Glass stairs climb inward along both side walls.
    for x in (IW+1.35, IE-1.35):
        n = 13 if m.detail else 5
        for i in range(n):
            y = -17.6+7*(i+.5)/n
            m.box(x, y, STREET+(UPPER-STREET)*(i+1)/n-.1, 2.1, 7/n, .1, "b9cbc9")
        if m.detail:
            for d in (-1.06, 1.06):
                m.beam((x+d, -17.6, STREET+1), (x+d, -10.6, UPPER+1), .035, STEEL, 4)
    if m.detail:
        m.quad((x0, lip+.1, UPPER), (x1, lip+.1, UPPER), (x1, lip+.1, UPPER+1.05), (x0, lip+.1, UPPER+1.05), PANE)
        m.box((x0+x1)/2, lip+.1, UPPER+1.03, x1-x0, .06, .05, STEEL)
        for i in range(5):
            for y in (-17.2, -12.5):
                table(m, -8.1+4.8*i, y, STREET, turn=True, length=3)
        for i in range(4):
            table(m, -6.9+5.6*i, -13.9, UPPER)
            table(m, -6.9+5.6*i, -10.8, UPPER)
            table(m, -6.9+5.6*i, .1, UPPER, 3.2)
    for i in range(5):
        planter(m, -7.6+4.55*i, -2.25, UPPER, 4.6, .9)
    for x in (-6, 9):
        m.light(x, -16.5, 2.2, 5, "ffc98a")
        m.light(x, -1.4, UPPER+2.5, 5, "ffc98a")


def service(m):
    """Slim back-of-house building west of the store and plaza."""
    plan = [(-22.7, -21.6), (-16.95, -21.6), (-16.95, 32.2), (-23.3, 32.2), (-23.15, 17)]
    top, deck = 17.55, 16.58
    m.sides(plan, -3, plan, top, STONE)
    inner = [(-22.35, -21.25), (-17.3, -21.25), (-17.3, 31.85), (-22.95, 31.85), (-22.8, 17)]
    m.cap(plan, top, "ebe6dc", [inner])
    m.sides(inner[::-1], deck, inner[::-1], top, "c9c4b9")
    m.cap(inner, deck, "d9d8d2")
    for x, y, w, d, h, c in ((-20.7, -12.8, 2.6, 4.2, 2.15, "d5d7d5"), (-20.7, -6.7, 2.6, 2.6, 1.95, "c6cac9"),
                             (-20.7, 5.1, 2.3, 1.8, 2.35, "d5d7d5"), (-20.4, 9.8, 2.2, 2.4, 1.2, "c6cac9"),
                             (-20.4, 19.3, 2.5, 5, 1.6, "d5d7d5"), (-20.3, .9, 1.4, 1.2, 1.5, "aeb3b3")):
        m.box(x, y, deck, w, d, h, c, bottom=False)
        if m.detail and d > 2.5:
            for i in range(round(d/1.5)):
                m.column(x, y-d/2+(i+.5)*d/round(d/1.5), deck+h, .46, .13, "66706f", 10)
    if m.detail:
        # Long service runs and a guard rail are visible above the parapet.
        m.beam((-18.6, -17, deck+.35), (-18.6, 16, deck+.35), .17, STEEL, 6)
        m.beam((-19.05, -9, deck+.3), (-19.05, 7, deck+.3), .12, STEEL, 6)
        m.wire((-17.5, -4, top+.75), (-17.5, 17, top+.75), .035, "e9e9e4")
        for i in range(8):
            m.wire((-17.5, -4+3*i, top), (-17.5, -4+3*i, top+.75), .03, "e9e9e4")
        for z in (17.1, 16.72, 16.34, 15.96, 15.58, 12.6, 8.4, 4.2):
            m.box(-19.82, -21.602, z, 5.72, .03, .055, "a9a397")
            if z > 11.5:
                m.box(-16.948, -9, z, .03, 25.2, .055, "a9a397")
        for y in (-17.4, -13.2, -9, -4.8, -.6):
            m.box(-16.946, y, 11.5, .03, .045, 4.05, "a9a397")
    # Solid vehicle gate on Post Street.
    m.box(-19.8, -21.64, -2, 4.7, .12, 6.1, "99968f")
    if m.detail:
        for i in range(1, 6):
            m.box(-22.15+4.7*i/6, -21.71, -2, .05, .05, 6.05, JOINT)
    # Recessed metal louvers join it to the store.
    m.quad((-16.95, -20.7, -2), (W, -20.7, -2), (W, -20.7, 11.45), (-16.95, -20.7, 11.45), "6f6e6b")
    m.quad((W, 2.4, YARD), (-16.95, 2.4, YARD), (-16.95, 2.4, 11.45), (W, 2.4, 11.45), "6f6e6b")
    m.cap([(-16.95, -20.7), (W, -20.7), (W, 2.4), (-16.95, 2.4)], 11.45, "7f8283")
    if m.detail:
        for i in range(26):
            m.box((-16.95+W)/2, -20.72, -.6+.46*i, 2.3, .1, .09, STEEL)
    # Fifteen-metre living wall, parted by a dark water channel.
    for a, b in ((3.85, 12.75), (13.35, 19.1)):
        m.box(-16.8, (a+b)/2, YARD, .34, b-a, 15, "6f9440")
        if m.detail:
            # Offset clumps keep the planting from reading as a flat panel.
            k = 0
            y = a+.6
            while y < b-.5:
                for j in range(7):
                    k = (k*37+17) % 101
                    m.box(-16.74, y+.2*(k % 3-1), YARD+.5+2*j+.012*k, .3, 1.0, 1.35,
                          ("749644", "6a8e3e", "709341", "668a3c")[k % 4])
                y += 1.35
    m.box(-16.82, 13.05, YARD, .3, .6, 14.9, "2f3532")
    m.quad((-16.65, 12.85, YARD+.3), (-16.65, 13.25, YARD+.3), (-16.65, 13.25, 16.6), (-16.65, 12.85, 16.6),
           water("7fa3a4"))


def hedge(m, x0, x1, y0, y1, z, top):
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, z, x1-x0, y1-y0, top-.75-z, CONCRETE, bottom=False)
    m.box(x, y, top-.75, x1-x0-.3, y1-y0-.3, .75, HEDGE, top="678c48", bottom=False)


def plaza(m):
    edge = 9.1
    m.box((-16.95+edge)/2, (N+20)/2, -1, edge+16.95, 20-N, YARD+1, "c2bfb7", bottom=False)
    # Upper terrace in front of the glass and its solid Stockton end.
    m.box((W+16.5)/2, (GN+4.9)/2, BASE, 16.5-W, 4.9-GN, UPPER-BASE, "d1cdc4", bottom=False)
    # Broad central steps to the garden, with a ramp to their west.
    n = 7 if m.detail else 4
    for i in range(n):
        m.box(.7, 4.9+3*(i+.5)/n, YARD, 8.2, 3/n, (UPPER-YARD)*(1-(i+1)/(n+1)), "cbc7be", bottom=False)
    for y0, y1, za, zb in ((4.9, 6.35, UPPER, 2.72), (6.35, 7.8, 2.72, YARD+.03)):
        x0, x1 = (-14.4, -3.6)
        l, r = (za, zb) if y0 < 5 else (zb, za)
        m.quad((x0, y0, l), (x1, y0, r), (x1, y1, r), (x0, y1, l), "c8c4bb")
        m.quad((x1, y1, YARD), (x0, y1, YARD), (x0, y1, l), (x1, y1, r), CONCRETE)
    m.box(-3.55, 6.35, YARD, .16, 2.9, 1.1, CONCRETE)
    hedge(m, 4.95, 16.5, 4.95, 7.85, BASE, 3.35)
    hedge(m, -11.9, -2, 17, 18.2, YARD, 3.25)
    hedge(m, 5, 14.8, 17, 18.2, -1, 3.25)
    # Stockton steps. The existing artwork at their centre is not modelled.
    n = 13 if m.detail else 5
    for i in range(n):
        x = edge+4.9*(i+.5)/n
        z = YARD-(YARD-.12)*(i+1)/n
        m.box(x, 12.43, -1, 4.9/n, 9.14, z+1, "cdc9c0" if i % 2 else "c4c0b7", bottom=False)
    for i in range(4):
        for j in range(3):
            planter(m, -3.55+3.3*i, 9+3.1*j, YARD, 4.9)
    if m.detail:
        for i in range(-7, 5):
            m.box(1.83*i, 14, YARD, .035, 11.6, .012, "aaa69d", bottom=False)
        for j in range(5):
            m.box(-3.9, 8.6+2*j, YARD, 25.6, .035, .013, "aaa69d", bottom=False)
        for i in range(3):
            for j in range(2):
                table(m, -1.9+3.3*i, 10.55+3.1*j, YARD-.06, 1.25)
                table(m, -13.2+2.7*i, 10.3+3.9*j, YARD-.06, 1.25)
        for i in range(4):
            table(m, 6.4+2.7*i, 3.25, UPPER-.06, 1.2)
        # Clear balustrade and rails.
        m.quad((16.4, 4.75, UPPER), (4.9, 4.75, UPPER), (4.9, 4.75, UPPER+1.05), (16.4, 4.75, UPPER+1.05), PANE)
        m.quad((16.4, GN+.4, UPPER), (16.4, 4.75, UPPER), (16.4, 4.75, UPPER+1.05), (16.4, GN+.4, UPPER+1.05), PANE)
        for y in (8.25, 16.6):
            m.beam((edge, y, YARD+.95), (edge+4.9, y, 1.05), .04, STEEL, 5)
            for t in (0, .5, 1):
                m.beam((edge+4.9*t, y, YARD-(YARD-.12)*t), (edge+4.9*t, y, YARD+.95-1.97*t+.95*t), .03, STEEL, 4)
        for x in (-3.3, 4.7):
            m.beam((x, 4.9, UPPER+.95), (x, 7.9, YARD+.95), .04, STEEL, 5)
    for x, y in ((-12, 13), (-5, 14.5), (2, 8.5), (7.5, 14)):
        m.light(x, y, YARD+1.2, 5.5, "ffd9a6")


def build(m):
    interior(m)
    shell(m)
    roof(m)
    front(m, GS, STREET, -1)
    front(m, GN, UPPER, 1)
    service(m)
    plaza(m)
    # Street trees along Stockton, placed from their surveyed crowns.
    with m.drape():
        for y, h in ((-14.2, 8.6), (-8.2, 8.7), (-1, 11), (5, 9), (12.2, 8.3), (19, 7.5)):
            m.tree(21.9, y, 0, h, "brisbane box")
    # Clipped planters stand at the Post Street kerb.
    with m.drape():
        for i in range(4):
            m.box(1.4+2.9*i, -27.7, .02, 2.2, 1, .5, "77746e")
            m.box(1.4+2.9*i, -27.7, .52, 2.1, .9, .85, HEDGE, top="678c48")
